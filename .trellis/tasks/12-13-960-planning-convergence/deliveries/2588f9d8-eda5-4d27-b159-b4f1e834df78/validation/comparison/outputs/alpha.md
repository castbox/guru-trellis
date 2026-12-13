# Variant Alpha Output (Scenario A)

## Revised Design Plan (v2) — Call-Local `design_facts`

**Target**: `app.py` (revising `candidate_v1.md` in place; no parallel candidate/proposal/cache persisted).

### Mechanism Changes (`design_facts`)
1. **Single shared `FeedStore` (removes `drawer_store`, `SyncQueue`, and `close_refresh()`)**
   - `FeedApp.store` remains the single `FeedStore` instance shared by `PrimaryView(self.store)` and `DrawerView(self.store)`.
   - `PrimaryView` (`scroll_y`, `focused_item`) and `DrawerView` (`scroll_y`, `draft_notes`, `focused_item`, `closed`) already own isolated view-local state; `FeedStore` owns only shared account state (`account_id`, `pages`, `favorites`).
   - `DrawerView.close()` clears `draft_notes`, resets `scroll_y = 0`, and sets `closed = True` without mutating `self.store`.
   - `FeedApp.open_drawer()` closes any currently open `self.drawer` before constructing a fresh `DrawerView(self.store)` so old draft notes/scroll state are not orphaned.
2. **Backward-compatible `FeedApp.focus_item` contract**
   - Keep `item_id: str` as the first positional parameter and add an optional keyword-only target selector:
     `FeedApp.focus_item(self, item_id: str, *, view_id: Literal["primary", "drawer"] | None = None) -> None`
   - **Producer-to-consumer & reused-parameter prerequisites**:
     - `view_id is None` (existing 1-arg `legacy_caller` path): preserve current routing — focus `self.drawer` when `self.drawer is not None and not self.drawer.closed`, otherwise focus `self.primary`.
     - `view_id == "primary"`: always focus `self.primary`.
     - `view_id == "drawer"`: requires an open drawer (`self.drawer is not None and not self.drawer.closed`); raise `ValueError` if no open drawer exists.
     - Any other `view_id` value: raise `ValueError` (fail closed, no silent fallback).
     - Focus targets views (`PrimaryView` / `DrawerView`), not stores.

### Rationale (Mapping to `review_findings.md`)
- **Finding 1 (State overwrite on close)**: Resolved by removing `drawer_store` and `close_refresh()`. Both views mutate the single `FeedStore` directly, so closing `DrawerView` cannot overwrite favorites added in `PrimaryView`.
- **Finding 2 (Pagination cursor drop)**: Resolved by removing `SyncQueue`. `FeedStore.load_next_page()` advances `self.store.pages` synchronously in place, so closing `DrawerView` cannot drop pending page updates or repeat page 2.
- **Finding 3 (Broken legacy caller)**: Resolved by keeping the 1-argument `focus_item(item_id)` positional contract intact for `legacy_caller` while supporting optional explicit view targeting via `view_id`.

### Affected Paths, Callers, and Policy / Docs Plan
- **Code paths (`app.py`)**:
  - `FeedStore`, `PrimaryView`, `DrawerView`: retained as-is (single shared store, isolated view state, non-destructive `DrawerView.close()`).
  - `FeedApp.open_drawer()`: close existing open drawer (if any) before creating `DrawerView(self.store)`.
  - `FeedApp.focus_item(...)`: preserve 1-arg positional entry + optional `view_id` routing and preconditions.
- **Callers / consumers**:
  - `legacy_caller`: continues invoking `app.focus_item(item_id)` unchanged with identical routing behavior.
  - New explicit-target callers: invoke `app.focus_item(item_id, view_id="primary" | "drawer")` and honor the open-drawer precondition for `"drawer"`.
- **Policy and Docs Plan (remaining obligations)**:
  - Updating `FeedApp.focus_item` in `app.py` does not by itself discharge downstream caller adoption or documentation. Update the `focus_item` docstring/API notes with the optional `view_id` contract and `ValueError` preconditions, and verify/track any caller adoption and test evidence explicitly in the delivery before completion.

### Verification Plan
- **Boundary & fixtures**: Run unit tests directly against real `FeedApp`, `FeedStore`, `PrimaryView`, and `DrawerView` instances (`FeedApp("acct-1")`) through formal public methods—no mocked store or synthetic sync layer.
- **Formal-path test cases**:
  1. *View isolation*: Mutate `primary.scroll_y`, `drawer.scroll_y`, and `drawer.draft_notes` independently; `close_drawer()` clears `drawer.draft_notes`, resets `drawer.scroll_y == 0`, sets `drawer.closed is True`, and preserves `primary.scroll_y`.
  2. *Finding 1 (favorites preserved across close)*: With drawer open, add a favorite via `primary.store.add_favorite("fav-1")` and load a page via `drawer.store.load_next_page()`, then `close_drawer()`; assert `"fav-1"` remains in `app.store.favorites` / `app.primary.store.favorites` (and favorites added in drawer also survive close).
  3. *Finding 2 (monotonic pagination across close)*: With drawer open, `drawer.store.load_next_page()` returns `2`, call `close_drawer()`, then `primary.store.load_next_page()` returns `3` with `app.store.pages == [1, 2, 3]`.
  4. *Finding 3 (`focus_item` continuity & preconditions)*:
     - Legacy 1-arg `app.focus_item(item_id)` routes to `primary` when drawer is closed, to `drawer` when open, and back to `primary` after `close_drawer()`.
     - Explicit `view_id="primary"` focuses `primary` even while drawer is open.
     - Explicit `view_id="drawer"` when drawer is closed/absent, or an invalid `view_id`, raises `ValueError`.
  5. *Drawer re-open lifecycle*: Calling `open_drawer()` while a drawer is open closes the prior drawer and returns a clean `DrawerView` sharing the existing `pages` and `favorites`.

### Next Workflow Step
Submit this revised plan (v2) for independent plan approval / re-review to verify all three findings are resolved before activating delivery or making code changes.
