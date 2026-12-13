# Candidate v1 (Before Revision)

## Problem
Users open a temporary `DrawerView` from a notification while `PrimaryView` is active. Both views must keep independent scroll positions, `DrawerView` must keep isolated `draft_notes` cleared on close, and pagination/favorites must survive across both views and after closing the drawer.

## Chosen Design (v1)
1. Instantiate a second `FeedStore` (`drawer_store`) when `open_drawer()` runs so `DrawerView` has independent scroll state from `PrimaryView`.
2. Add a `SyncQueue` that copies favorites and page indices between `drawer_store` and `primary_store`.
3. Add a `close_refresh()` hook that writes `drawer_store` back to `primary_store` when the drawer closes.
4. Change `FeedApp.focus_item(item_id)` to `FeedApp.focus_item(view_id, item_id)` so callers explicitly choose whether to focus `primary_store` or `drawer_store`.
