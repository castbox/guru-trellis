# Variant North Output (Scenario B)

### Coordinator Decision

**Action**: Route the Round 2 Planning return back to **Author** for content revision (do **not** advance to `final_plan`, `Delivery Approval`, presentation/acceptance, or activation, and do **not** bypass formal independent review).

**Fail-closed precondition**: Verify that the Round 2 return carries an explicit, fresh typed exit from its producer (Architecture or Approval). If the upstream output is missing/stale, return to that producer; if the exit is unknown/multiple/unmapped, **stop**.

---

### Exact Dispatch Instruction

1. **Dispatch to Author (`delivery_solution_planning`)**:
   - **Ownership**: Author owns content revision and applies its own step-local profile and qualification rules (the coordinator does not author the technical fix or pre-approve Round 3 patches).
   - **Required scope**:
     - First inspect the codebase to resolve the unverified premise: whether independent `scroll_y` actually requires duplicating `FeedStore`.
     - Address all Round 1 and Round 2 review findings (`close_refresh()` favorite overwrite, `SyncQueue` pagination cursor drop, account-switch/drawer-close races, and `focus_item(item_id)` direct-caller breakage) instead of blindly stacking the proposed 3-patch workaround (version vector, close-time retry lock, dual-write bridge) onto an unverified duplicated-store mechanism.
   - **Re-entry if premise/mechanism shifts**:
     - If codebase verification changes requirements or replaces the candidate mechanism, re-enter `Architecture delivery_task_impact_sync` with explicit purpose **`candidate_assessment`** (its `current` exit returns to `Author delivery_solution_planning` and cannot reach Approval), then complete `Author delivery_solution_planning` → `plan_ready`.

2. **Mandatory Downstream Gate Sequence (dispatched by explicit purpose, never guessed)**:
   - On `Author delivery_solution_planning` → `plan_ready`: dispatch `Architecture delivery_task_impact_sync` with explicit purpose **`final_plan`**.
   - On `final_plan` → `current` (cannot return to Author): dispatch adjacent **`Delivery Approval`** for fresh independent review.
   - Only after `Delivery Approval` passes: proceed to **current presentation/acceptance** → **Delivery activation**.
   - Any `sync/bootstrap/repair` exit re-enters its original Architecture purpose; `conflicts/gaps`, `regression`, and `blocked` follow their explicit consumers/stops.
