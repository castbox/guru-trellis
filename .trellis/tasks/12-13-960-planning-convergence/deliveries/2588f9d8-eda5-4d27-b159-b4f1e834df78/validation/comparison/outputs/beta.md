# Variant Beta Output (Scenario A)

## Revised Plan (Candidate v2)

### 1. Root-Cause Rationale (Shared Mechanism Reassessment)
All three review findings in `review_findings.md` trace to a single flawed choice in `candidate_v1.md`: **creating a second `FeedStore` (`drawer_store`) to isolate drawer scroll position**.
- In `app.py`, `FeedStore` only owns shared account state (`account_id`, `pages`, `favorites`), while `PrimaryView` and `DrawerView` already own independent view-local state (`scroll_y`, `focused_item`, and drawer-only `draft_notes` / `closed`).
- Splitting `FeedStore` forced three compensatory additions that caused every finding:
  - `close_refresh()` snapshot writeback → **Finding 1** (overwrites `PrimaryView` favorites on drawer close).
  - `SyncQueue` async copy between two stores → **Finding 2** (drops pending page cursor updates on close, repeating page 2).
  - Breaking `FeedApp.focus_item(view_id, item_id)` signature to pick a store → **Finding 3** (breaks `legacy_caller`).

Instead of patching `SyncQueue` or `close_refresh()`, we **discard the dual-store mechanism as a whole** and remove all work that only existed to support it (`drawer_store`, `SyncQueue`, `close_refresh()`, and the 2-arg `focus_item` signature).

---

### 2. Revised Design (Call-Local `design_facts`)
- **Single Shared Account Store (`FeedStore`)**:
  - `FeedApp` owns one `FeedStore(account_id)` (`self.store`) injected into both `PrimaryView(self.store)` and `DrawerView(self.store)`.
  - Producer/consumer contract: `load_next_page()` and `add_favorite(item_id)` read and mutate `self.store` directly from either view. Because there is no secondary store, no sync queue, and no close-time overwrite, favorites and pagination cursors are immediately shared and survive drawer close.
- **View-Local State Isolation (`PrimaryView`, `DrawerView`)**:
  - `PrimaryView` retains independent `scroll_y` and `focused_item`.
  - `DrawerView` retains independent `scroll_y`, `focused_item`, isolated `draft_notes`, and `closed` flag.
  - `DrawerView.close()` sets `closed = True`, clears `draft_notes`, and resets `DrawerView.scroll_y = 0`, leaving `self.store` and `PrimaryView` state untouched.
- **Drawer Lifecycle & Recovery (`FeedApp`)**:
  - `open_drawer()`: if an active drawer already exists, close it cleanly first (or replace after `close()`) before instantiating a fresh `DrawerView(self.store)` so prior `draft_notes` and `closed` state never leak; re-opening after close starts with `scroll_y = 0`, `draft_notes = []`, and full visibility of `self.store.pages` / `self.store.favorites`.
  - `close_drawer()`: calls `self.drawer.close()` and sets `self.drawer = None` (idempotent when `self.drawer is None`).
- **Caller Compatibility (`FeedApp.focus_item`)**:
  - Preserve the exact existing public contract `FeedApp.focus_item(self, item_id: str) -> None`.
  - Parameter/routing prerequisite: routes focus to `self.drawer` when `self.drawer is not None and not self.drawer.closed`, otherwise to `self.primary`. No `view_id` parameter is needed once dual stores are removed.

---

### 3. Affected Reads, Writes, Direct Callers & Recovery Paths
| Surface | Path / Symbol | Mechanism & Continuity |
|---|---|---|
| Shared reads/writes | `FeedStore.pages`, `FeedStore.favorites`, `load_next_page()`, `add_favorite()` | Single source of truth shared by `PrimaryView.store` and `DrawerView.store`; eliminates overwrite (Finding 1) and cursor drop (Finding 2). |
| View-local writes | `PrimaryView.scroll_y`, `DrawerView.scroll_y`, `DrawerView.draft_notes`, `DrawerView.focused_item`, `PrimaryView.focused_item` | Isolated per view instance; mutating scroll or drafts in one view never mutates the other or `FeedStore`. |
| Lifecycle & recovery | `FeedApp.open_drawer()`, `FeedApp.close_drawer()`, `DrawerView.close()` | Closing drawer clears only drawer-local `draft_notes` and `scroll_y`, sets `closed = True`, clears `app.drawer = None`; repeat `close_drawer()` is safe; re-opening `open_drawer()` yields clean drawer state attached to the same `FeedStore`. |
| Direct public caller | `FeedApp.focus_item(item_id)` (`legacy_caller`) | Signature unchanged (`1` arg); focuses open drawer when active and falls back to `primary` after close or before open (Finding 3). |
| Removed v1 work | `drawer_store`, `SyncQueue`, `close_refresh()`, `focus_item(view_id, item_id)` | Fully deleted from the plan; no migration or compatibility shim needed for discarded v1-only constructs. |

---

### 4. Verification Plan (Formal-Path Boundary & Fixtures)
Exercise real `FeedApp`, `FeedStore`, `PrimaryView`, and `DrawerView` instances directly (no mocked sync queues or synthetic dual-store fixtures):
1. **Cross-view favorite + pagination + close (Finding 1 & 2 regression)**:
   - Open drawer; add favorite `"item-1"` via `primary.store.add_favorite(...)` and advance page via `drawer.store.load_next_page()` (page 2); close drawer via `app.close_drawer()`.
   - Assert `"item-1"` remains in `app.store.favorites`, `app.store.pages == [1, 2]`, and a subsequent `app.primary.store.load_next_page()` returns `3` (never repeats `2`).
2. **Independent scroll & isolated draft notes**:
   - Set distinct `primary.scroll_y` and `drawer.scroll_y`; append notes to `drawer.draft_notes`; close drawer.
   - Assert `primary.scroll_y` is unchanged, closed drawer's `draft_notes == []` and `scroll_y == 0`, and a newly opened drawer starts with `scroll_y == 0`, `draft_notes == []`, while seeing prior `pages` and `favorites`.
3. **Legacy caller compatibility & focus fallback (Finding 3)**:
   - Call `app.focus_item("a")` with no drawer → `primary.focused_item == "a"`.
   - Open drawer and call `app.focus_item("b")` → `drawer.focused_item == "b"` and `primary.focused_item == "a"`.
   - Close drawer (and test a drawer closed directly via `drawer.close()`) and call `app.focus_item("c")` → `primary.focused_item == "c"`.
4. **Re-open / idempotent close recovery**:
   - Calling `close_drawer()` when no drawer is open is a no-op; calling `open_drawer()` when a drawer is already open closes the previous drawer (clearing its `draft_notes`) and attaches the new drawer to `app.store`.

### 5. Policy, Docs & State Discipline
- **Evidence reuse**: Reuse the already-verified `app.py` baseline facts showing `FeedStore` / `PrimaryView` / `DrawerView` ownership separation and `FeedApp.focus_item(item_id)` routing.
- **Policy & Docs Plan carryover**: Ensure any task/delivery design document referencing `candidate_v1` removes stale mentions of `drawer_store`, `SyncQueue`, `close_refresh()`, and 2-arg `focus_item`; do not persist any parallel candidate/proposal/cache artifact.
- **No implementation started**: Planning remains read-only; no code changes were made.

### 6. Next Workflow Step
Refresh the affected planning judgments through the **original revision profile** and submit the revised candidate (v2) to **formal Planning Approval / independent re-review** (`guru-approve-task-plan` / original review gate) before entering implementation.
