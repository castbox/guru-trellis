## Planning 3.0

This purpose-specific section retains the Planning 3.0 assessment contract.
For current Delivery Planning, select profile=delivery_task_impact_sync and
schema_version=delivery-1.0 with the exact delivery_key and planning_root. Read
[Delivery Architecture projection](contract.md#delivery-architecture-projection) before
assembling either purpose. Planning 3.0 names the retained purpose semantics;
it does not select the current Delivery input version. Historical Task Planning
3.0 examples are validation assets, not current Delivery inputs.
Use `examples/public-input-delivery-planning-current.json` for the current
Delivery Planning load. Its `delivery-1.0` input uses the Planning branch of
`schemas/public-input-delivery-task-impact-sync-4.0.schema.json` and the result
uses `schemas/semantic-result-delivery-1.0.schema.json`.

Both purposes use the same Architecture semantic owner and independent read
order. Public inputs select purpose and locate the real design object; they
never preselect impact or a decision. The project_contract binds
`guru-maintain-architecture-baseline:planning:3.0`; project descriptors and
check-result contracts remain 2.0. The original Architecture owner integrates shared authority before TaskCommit
using the final-integration contract. Planning does not replace the later
committed independent implementation assessment.

For both purposes, distinguish valid current authority identities, a completed
AI classification round, and the current candidate's eligibility to continue.
`baseline_current` asserts that eligibility under the applicable checks.
Planning's lack of an immediate contribution or promotion obligation does not
waive those checks or turn a candidate failure into current eligibility.
Use the existing conflict, regression, incomplete, sync or blocked route for
the actual judgment; the completed AI gate alone does not select a positive exit.

## Explicit object

After step 1 and before step 2, a receiving Delivery reviewer applies this
Skill's entry for the original purpose. For `delivery_task_impact_sync`,
`stage=planning`, both `candidate_assessment` and `final_plan` use the complete
explicit object as review input. It grants no execution selection. Read the receiving session's
actual current facts first. With no Task binding, or a matching Task/generation
without Delivery selection, validate the explicit object without invoking
Identity/Ensure/Bind/Selection or writing session state. Reuse an exact matching
selection. The original explicit-task entry remains valid when the resolver
confirms no context. A different Task/key, terminal selection, corrupt binding
or query error retains its actual first failure and original owner.

Both Planning paths validate the current TaskId/generation, C4 branch
relationship, unique registered checkout, public Task/Delivery relationship,
supported profile, nonterminal planning phase, accepted_scope/scope_ref,
planning_root and freshness_identity. For candidate_assessment, the preflight
reads only the Delivery prd.md for file access. The formal entry checks the
design_facts and constraint_refs together or the actual design_locator bytes.
For final_plan, both entries require the current design. The package-local entry
reuses the existing explicit projection checks; it does not change shared
`current(key)` behavior. This one-off review writes no business code, planning,
shared baseline, lifecycle, session selection or resource record. The original
formal invoke still validates the AI-authored judgment and returns its typed
result; object validation alone supplies no semantic conclusion.

## Candidate assessment

For candidate_assessment, read current baseline/constitution/change contract,
then call-local design_facts + real source constraint_refs or design_locator,
then affected consumers and current project checks. Candidate facts are the
actual design object without PRD/acceptance narrative. Form the independent
judgment before reading necessary explanations. An impact binds change_path,
actual decision_refs for necessary ADR/contribution writing and applicable
project checks; it omits contribution_locator/identity, promotion_state and
review. No-impact binds a concise reason without path/check/ADR burden. The
current output's purpose, authority identities, impact/reason, path/decisions
and design freshness have direct consumers in the current router and Author.
It makes no future contribution or reviewed_candidate claim.

## Final plan

For final_plan, read current Author design and consumers before explanations
and real contribution/necessary ADR. Apply the existing independent assessment
applicability rule: if candidate facts changed, obtain a fresh independent
conclusion; if the prior independent conclusion remains applicable, this owner
still rereads the final object and personally judges and invokes final current
eligibility. Candidate DTO alone cannot satisfy final input, real contribution,
current binding or final semantic execution. Final impact requires actual
reviewed_candidate or legitimate reviewed_promoted state, selected change_path
and current task-local contribution; no-impact keeps no_change without burden.
Task-local denotes the contribution's ownership, not a required directory.
Use the project's actual isolated contribution locator, including an existing
`docs/architecture/contributions/` file. Review its Task attribution and current
content; the validator checks a safe repository-relative regular file and its
bound identity. Do not copy it into Task planning solely to satisfy a path rule.
The final current router goes only to adjacent Approval.

## Freshness

Freshness binds the exact candidate object or design file as `sha256:<content>`.
When `design_locator` is present at the public input root or under `candidate`,
hash the original bytes of that selected Delivery's `design.md`. Otherwise,
hash the complete `public_input.candidate` object using UTF-8 bytes of
`json.dumps(candidate, ensure_ascii=False, sort_keys=True, separators=(',', ':'))`.
Preserve array order and all candidate fields. Add no newline to the hashed
JSON. Prefix the lowercase hexadecimal SHA-256 with `sha256:`. A Task PRD hash,
the public-input envelope hash, and a reviewed-worktree token are different
identities and cannot supply this Planning field.

This standard-library recipe reads the caller's current public input file and
writes only the Planning freshness token to stdout. Run it from the repository
root; replace the example filename with that actual input. The printed newline
is not part of the digest.

```sh
python3 - planning-input.json <<'PY'
import hashlib
import json
import sys
from pathlib import Path

public = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
locator = public.get('design_locator') or public.get('candidate', {}).get('design_locator')
if locator:
    content = Path(locator).read_bytes()
else:
    content = json.dumps(public['candidate'], ensure_ascii=False, sort_keys=True,
                         separators=(',', ':')).encode('utf-8')
print('sha256:' + hashlib.sha256(content).hexdigest())
PY
```

After changing the candidate or design, reread and review it, then compute its
current token. This recipe does not select facts, repair a stale result, or
provide a semantic judgment.
This token detects local staleness only. It cannot establish semantic authority.

## Re-entry

All six other exits preserve this invocation's planning_purpose and task identity.
Sync/bootstrap/repair return to the original purpose's fresh task impact after maintenance.
Maintenance's 2.0 current DTO cannot stand in for planning 3.0. Conflict/gaps
return to Author's architecture_conflict_resolution via original planning
router; actual scope choice then uses Clarify. Regression uses existing
implementation/check correction; blocked remains a stop.

Historical planning 2.0 and Task-level examples are retired to
[historical-migrations.md](historical-migrations.md). The sync router is only
the thin owner-preserving transition needed to retain purpose across maintenance.
