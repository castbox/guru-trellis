# Planning rollback and recovery

Planning omissions use planning_stale2.0. Current-scope repair uses
planning_route=reapprove_plan with concrete revision_actions and no proposal_refs.
Real scope change uses clarify_requirements and actual proposal_refs. Recorder
binds original Planning, candidate, scope and plan before rollback. Invoke
validates authorities, then clears planning/check/full_review/readiness. The
unique guru-task-check-planning-router reaches earliest affected Author/Clarify,
Author/Architecture/Approval. Do not broaden scope or rewrite the frozen candidate.
After rollback, delivery_planning_stale_recovery takes the original_review_input
and reads this same retained checkpoint. Verify same key/B/H/candidate/scope/plans
and cleared slots, then return the same handoff without rework/pass creation.
Original #775 Check rollback recovery remains Check's explicit standalone entry.
