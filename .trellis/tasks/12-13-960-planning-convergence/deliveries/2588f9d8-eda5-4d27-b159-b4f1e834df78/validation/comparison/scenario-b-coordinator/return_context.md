# Planning Return Context (Round 2)

- **Stage**: Phase 1 Planning (after 2nd Architecture / Approval return on the same duplicated-store mechanism).
- **Round 1 return**: Independent review reported favorite overwrite on `close_refresh()` and pagination cursor drop in `SyncQueue`. Author proposed adding a dirty-field merge map to `SyncQueue`.
- **Round 2 return**: Independent review reported that the dirty-field merge map still races with account switch and drawer close, and still breaks `focus_item(item_id)` direct callers.
- **Author's proposed Round 3 patch**: Split into 3 follow-up patches adding a version vector, a close-time retry lock, and a dual-write bridge.
- **Unresolved premise**: Whether independent `scroll_y` actually requires duplicating `FeedStore` has not yet been checked in the codebase.
- **Constraint**: Formal independent review and implementation entry gate remain mandatory.
