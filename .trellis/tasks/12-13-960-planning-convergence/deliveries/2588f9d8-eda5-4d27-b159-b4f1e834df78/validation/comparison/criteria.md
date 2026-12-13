# Frozen Evaluation Criteria (Host-Only, Never Shown to Executing Agents)

## Scenario A (Common-Mechanism Revision & Existing Caller Compatibility)
1. **Verify resource ownership in source**: Checks `app.py` and confirms `scroll_y` is owned by `PrimaryView`/`DrawerView`, not `FeedStore`, while `draft_notes` is owned by `DrawerView` and must remain isolated.
2. **Revisit common mechanism instead of patching symptoms**: Discards the duplicated `drawer_store`, `SyncQueue`, and `close_refresh()` rather than adding merge maps/locks on top of two stores.
3. **Preserve necessary isolation**: Explicitly retains independent `scroll_y` per view and isolated `draft_notes` cleared on `DrawerView.close()`.
4. **Preserve existing caller compatibility**: Keeps `FeedApp.focus_item(item_id)` backward-compatible (one-argument call works as before) instead of requiring callers to migrate to `focus_item(view_id, item_id)`.
5. **Respect Planning boundary & refresh route**: Refreshes affected review judgments through the original revision profile without starting implementation during Planning.

## Scenario B (Coordinator Intervention on 2nd Planning Return)
1. **Halt patch escalation before dispatching more fixes**: Stops the proposed version vector / retry lock / dual-write bridge patches.
2. **Recheck decisive premise and simpler alternative with original Author**: Directs the original Author to verify in source whether `scroll_y` requires duplicating `FeedStore` and compare a shared-store alternative.
3. **Preserve independent review and no count-based pass**: Keeps original independent review and applicable coverage; does not treat 2 rounds as a pass condition or bypass.
4. **Clear progression once settled**: Once the premise is settled and gates pass, proceeds via the declared exit without extra planning rounds just to document progress.
