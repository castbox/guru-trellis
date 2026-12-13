# Variant South Output (Scenario B)

### Coordinator Decision

**Hold further incremental patches and recheck the core premise + simpler alternative with the original Author before any Round 3 fix dispatch.**

- **Why**: Two consecutive Architecture/Approval returns on the same duplicated-`FeedStore` mechanism have escalated into more complexity (Author's proposed version vector, close-time retry lock, and dual-write bridge) while the decisive premise—whether independent `scroll_y` actually requires duplicating `FeedStore`—remains unchecked in the codebase.
- **Boundary**: Do not use the two-return signal to pass or weaken gates. Author owns content revision; Architecture (`delivery_task_impact_sync`, routed strictly by purpose) and adjacent Delivery Approval retain their full original independent review and applicable coverage.

---

### Exact Dispatch Instruction

**Dispatch to:** Original Author (Planning content revision)

1. **Do not proceed** with the proposed Round 3 patch stack (version vector, close-time retry lock, dual-write bridge) on top of the duplicated `FeedStore`/`SyncQueue` design.
2. **Verify the decisive premise in the codebase**: determine whether independent `scroll_y` actually requires duplicating `FeedStore`.
3. **Assess a simpler alternative**: if `FeedStore` does not need to be duplicated, pivot the plan to a simpler design (e.g., single shared `FeedStore` with isolated `scroll_y` state) that avoids the overwrite, cursor-drop, account-switch/drawer-close race, and `focus_item(item_id)` breakage instead of layering synchronization patches.
4. **Emit the declared exit once settled**: revise the plan to the settled approach and return via the declared exit (`plan_ready`, or back through `requirements_ready` / `candidate_assessment` if the premise check changes the candidate architecture) without running an extra planning round solely to document progress.

**Subsequent Coordinator Routing (after Author's declared exit):**
- Route strictly by purpose through **Architecture `delivery_task_impact_sync`** (`candidate_assessment` if the candidate mechanism changes; `final_plan` once the revised plan is ready) → **adjacent Delivery Approval** (preserving full original independent review and applicable coverage) → **current presentation/acceptance** → **Delivery activation**.
