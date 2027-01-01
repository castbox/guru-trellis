# Archived Review

For `delivery_archived_review`, bind the archive Task, delivery_key, HEAD and live PR payload snapshot.
Read the exact archive, current-generation Completion/Closure and selected Delivery planning_root.
It requires committed plans/summary, completely clean checkout, exact registered
branch, selected local/live base, one current Open Ready PR and current payload
snapshot. It does not consume current Check or write active Delivery gates.
Independently review full archived range, requirements, Architecture and tests;
findings or insufficient authority return blocked without repair or mutation.

The independent private schema `guru-review-branch-private-delivery-archived-gate-1.0` (version
`archived-1.0`) binds the current B, A, PR identity and snapshot to the freshly
authored semantic result. Its only outcomes are `archived_review_passed` and
`blocked`. A pass forbids open findings and scope proposals. A blocked result
preserves actual open findings or proposals instead of relabeling them as
external failures, and never routes to restoration or implementation.
Existing recorder/check/invoke commands validate this new variant and retire
it on either successfully projected exit. Ordinary schema 8.0 remains exact
and does not accept this new variant or change its blocked semantics.

The `archived_review_passed` DTO contains task_ref, delivery_key, branch_review_commit A,
pr_payload_snapshot_sha256 and reviewed_base_head B, plus exit_id. Its sole
current consumer is the `legacy-archived-review-disposition-required` stop.
It is read-only historical evidence, not a seed for Delivery, Completion or
Reactivate. The old Publication consumer is available only in a pinned old
graph; it is not invoked from the current graph. Full review bodies, findings,
private checkpoint and the PR number remain private.

Resolve the actual fixed B first. Only for a legacy or stopped candidate
without B, have the range owner select the unique merge base once and pin
it in this checkpoint. Keep the live GitHub target separate. Never fetch,
synchronize or update refs. The workflow invokes fresh read-only Architecture
`delivery_task_impact_sync(stage=branch_review)` with
`source_exit=review_refresh_required` over exact B..A. Missing evidence,
a blocked result or any need for promotion or repair stops here.
Reread live authority and current tests. Keep real findings in the private
result. Never restore a Task, repair content, rewrite history, promote,
update a PR or mutate an Issue. Changed A, B or PR payload, non-Ready state,
dirty archive or mismatched Task/summary identity fails closed.
