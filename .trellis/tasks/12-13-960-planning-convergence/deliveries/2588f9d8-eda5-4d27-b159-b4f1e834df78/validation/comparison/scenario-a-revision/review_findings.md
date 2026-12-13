# Independent Review Findings on Candidate v1

1. **Finding 1 (State overwrite on close)**: When a user adds a favorite in `PrimaryView` and loads a page in `DrawerView`, `close_refresh()` overwrites `primary_store` with `drawer_store`'s snapshot and loses the favorite added in `PrimaryView`.
2. **Finding 2 (Pagination cursor drop)**: When `DrawerView` closes while `SyncQueue` still has pending page updates, the pagination cursor drops and subsequent `load_next_page()` repeats page 2.
3. **Finding 3 (Broken legacy caller)**: Existing callers invoke `FeedApp.focus_item(item_id)` with one argument. Changing its signature to `focus_item(view_id, item_id)` breaks existing callers without a compatibility path.
