# `guru-sync-base` Contract

GitHub platform facts follow the single CLI-only, repo-bound contract in
`.trellis/spec/workflow/workflow-contract.md`; this Skill keeps `git` ownership
of fetch, revision and transport facts.

## Ownership And Modes

The global workflow owns caller-side tool-free route classification, mandatory
invocation, typed-exit consumers, transitions and fail-closed stops. This package
declares `judgment_mode=deterministic` and owns the complete step-local loop:

```text
forward_behavior -> recorder_validator -> typed_exit
```

The Skill accepts normalized mode/route inputs and performs no scope,
sufficiency, finding, revision, user-choice or route-intent judgment. Workflow
and standalone modes use identical Git and runtime preconditions. Workflow may
use `skipped` only for a caller-classified non-repository route. Standalone
requires caller-recognized explicit refresh/verify intent and never returns
`skipped`.

## Read-Only Baseline Profile

The caller chooses `operation=read` for content discovery and review. Supply
`repo_root` and `base_ref`; the latter can name a branch, tag, or fixed commit.
`base_commit`, when supplied, asserts the commit at selection time. A mismatch
returns `stale_identity` at `base_commit`; correct the ref/commit through this
same public invocation. Omitted `base_ref` uses the original base selection
precedence below. Runtime never infers read versus sync intent.

The output is `baseline_ready` with `base_current` 2.0. Its independent
`kind=git_object` base contains only `source`, `selected_ref`, `commit`, and
`identity_sha256`. The repository locator belongs to the transition. Discovery
checks the object and selection token, then reads that fixed tree. A later ref
advance does not change the adopted commit. There is no checkout/head/remote
equality claim, fetch, or fast-forward. No Task, branch, clean checkout, or
registered base worktree is required for this profile.

Only actual synchronization uses `operation=sync`. Omission retains sync for
existing direct callers. The remaining synchronization sections preserve that
profile's complete original behavior and result schema. Current workflow
Intake explicitly supplies `operation=read`.

## Qualification confirmation refresh

An actual Clarify `refresh_context` for either qualification confirmation
profile enters this owner's dedicated confirmation-refresh read input.
Its normalized route is `repo_change`, operation is `read`, and base_ref is
the original selected commit. Retain mode/repository and the exact
`return_identity`: confirmation profile, target, candidate_refs, continuation,
resume consumer and Task-bound task_ref/DeliveryKey. Do not carry an old
context, authority duplicate snapshot or private Clarify result through Sync.

The current deterministic invocation envelope 2.0 selects that input or the
ordinary existing input branch. After the original Git-object read, output
baseline-ready 2.0 selects `handoff_profile=context_request` for this branch,
keeps the original continuation and return_identity, and projects actual
base_current to Discovery context-request 3.0. Ordinary read still selects
pre_task/stage0-current; sync, skipped and blocked retain their original
meanings. This owner makes no source, scope or route-intent judgment and adds
no semantic Gate, Task/session writer or checkpoint.

The Interface 1.10 `call_local.public_input` declares this package's
`.trellis/guru-team/skills/packages/guru-sync-base/schemas/public-input-current-2.0.schema.json` aggregate and its public example.
Clarify's `skill_call_local_input` consumer references this target Interface;
discovery resolves the target-owned declaration. The producer does not choose
another schema. The ordinary scalar CLI remains available for scalar inputs;
confirmation return_identity is structured call-local input.

The versioned envelope is the canonical structured confirmation carrier.
Ordinary calls retain the original command's accepted public_input envelope
or bare public object, field defaults and field-level diagnostics. The new
confirmation-envelope validation does not narrow those ordinary calls.
The return_identity confirmation branch must use its closed current envelope
and dedicated read input; it does not inherit ordinary omissions.

After baseline_ready, the receiving caller uses the declared
`skill_input_authoring_seed` profile selector over actual handoff_profile.
For pre_task, project source_exit/profile/mode/continuation_id and let the
original AI supply change_input/clarify_profile; reviewed-plan alternate also
requires source_locators. For context_request, the seed additionally contains
actual return_identity and the AI supplies change_input. The original synced
fixed pre_task seed remains unchanged. Seed and authoring fields are disjoint;
the completed input must validate against Discovery's selected schema.
The base_current transition is handed over separately. Missing or unknown
profile is an error, and ordinary pre_task never gains an invented identity.
These are caller-side authoring duties outside Sync's deterministic boundary.

Discovery rereads the changed authority and duplicate facts; Clarify then
judges the current confirmation and its actual clear. Missing or mismatched
normalized input fails at its declared field and returns to the original
caller/producer. Sync never rewrites a previous context or supplies semantic
approval. Matching adoption, pending input reassembly and fixed old-provider
recovery follow `MIGRATION-811.md`; old published envelope/output bytes remain
validation assets without a current confirmation fallback.

## Forward Behavior (Sync Profile)

The caller invokes only the public `scripts/invoke.sh --invocation -` wrapper.
Inside that one authoritative invocation, the runtime first executes the
`sync_executor` component in resolve-only mode with the reviewed mode,
repository root, remote and optional explicit base. Resolution uses this strict
order and never consults current branch as a fallback:

1. explicit `--base`;
2. non-empty scalar `base_branch`;
3. first existing exact local or remote-tracking branch in configured
   `base_branch_candidates` order, defaulting to `dev`, `develop`, `main`,
   `master`;
4. remote default branch from `git ls-remote --symref <remote> HEAD` when no
   configured candidate exists.

Every entered branch value passes `git check-ref-format --branch`. Lower
priority sources are not evaluated after a source selects a branch.
Multiple existing candidates are not ambiguous: configured order is the
priority. Current branch and worktree availability never participate in this
selection stage. If no source selects a branch, resolution returns `blocked`.

After selection is complete, runtime reads `git worktree list --porcelain -z`
and binds only the unique registered worktree in the same Git common-dir whose
branch field is exactly `refs/heads/<selected-base>`. The invocation checkout
may be detached. The bound authority must be an exact repository root, remain
symbolically attached to the selected branch, have registered HEAD == checkout
HEAD == local selected-base ref, and be clean. Missing, ambiguous, dirty, or
identity-mismatched authority returns stable `blocked`; runtime never reselects
a lower-priority base and never creates, checks out, or switches a worktree.
Resolve-only CLI receipt `result` contains source, selected base, remote,
candidates, authority checkout branch and HEAD as the existing
`decision_checkout`, plus `resolution_sha256`, on stdout only. The authority
path remains invocation-local routing state and is not added to the closed
result schema.

For sync, `decision_checkout.clean`, `clean_before` and `clean_after` allow
only unstaged changes to exact tracked files listed in the authority checkout's
`.trellis/guru-team/config.yml` under `preserved_worktree_paths`. Missing or
empty lists grant no exception. Resolve, execution and result validation
reject staged changes and any unlisted changes.

## Digest-Bound Execution

Within the same public invocation, the runtime executes the `sync_executor`
component with the same resolution inputs and exact expected pre-sync
resolution digest. The executor recomputes the complete resolution object and
authority binding before its first fetch and rejects any mismatch. Fetch and
any fast-forward run with the authority checkout as their working directory.
After synchronization, it
emits the full `post_sync_resolution` identity and
`post_sync_resolution_sha256`. Already-equal execution may keep the same digest;
fast-forward execution must produce a new digest bound to the synchronized HEAD.

The internal result validator receives the pre-sync digest, validates both
resolution identities, and projects the complete eight-field `base_current`
provenance to Discovery. The old `prepare-task --reviewed-base-provenance
'<JSON>'` consumer belongs to pinned-old complete installations. It is absent
from the fixed implementation baseline and current registry/command inventory;
it is not a current entry or fallback. Its historical
`missing_reviewed_base_provenance` and query-only contract remain in the old
installation, without receiving the new Git-object variant.

Execution performs only an explicit remote-tracking refspec fetch. An already
equal local base is unchanged. A behind local base can fast-forward only when it
is an ancestor of the fetched remote and the authority checkout is clean and
currently on the selected base; then it uses `git merge --ff-only --no-autostash`. It never
uses `git branch -f`, reset, checkout, stash, rebase, force, or implicit current
branch selection.

If the fast-forward would overwrite a local preserved change or restore a
locally deleted file, stop before the merge. Keep the file and index state.
Public invocation returns `blocked` on stdout and reports the affected paths
and choices on stderr. Save the changes separately and reconcile them with
upstream, or explicitly revise the policy and scope before retrying.

Success requires the checkout to remain clean and these full commit ids to be
equal after synchronization:

```text
decision checkout HEAD == local selected-base HEAD == remote-tracking HEAD
```

Here `decision checkout` is the selected-base authority checkout, not the
possibly detached invocation checkout.

The executor returns a closed `guru-base-sync-result-1.0` object with
`post_sync_resolution_sha256` and `facts_sha256`; its intermediate CLI stdout
wraps that object in receipt `result`. This deterministic Skill has no selected-base AI
confirmation, post-execution AI Review Gate or conditional human confirmation.

## Objective Validation And Exits

The public wrapper internally runs `result_validator` against executor stdout
and the expected pre-sync digest. The validator checks objective schema
identity, closed field shape, facts digest, pre/post resolution identities,
selected refs, clean state, and live three-way equality. It never fetches or
mutates Git. Its internal return may carry the resolved authority locator to the
public wrapper, but that field never enters `guru-base-sync-result-1.0`.

- `baseline_ready`: the read-only fixed object is available; its sole consumer
  is `guru-discover-change-context`.
- `synced`: the digest-bound executor and live Git validator passed; the typed
  result carries `post_sync_resolution_sha256` and workflow enters
  `guru-discover-change-context`.
- `skipped`: caller-side workflow route classification completed and
  `result_validator --mode workflow --record-skipped original-request-route`
  returned validated stdout facts.
- `blocked`: resolution, Git, digest or validator facts cannot prove the
  contract; stop at `base-sync-blocked`.

If the Skill later needs scope, sufficiency, finding, revision, user-choice or
route-intent judgment, its interface must migrate to `judgment_mode=semantic`;
the deterministic profile cannot absorb that behavior.

## Runtime Dependency

All package wrappers locate only the installed `run-skill-command` dispatcher
and pass a fixed validator id. The dispatcher validates the registry-selected Interface, installed
manifest/runtime API, declared runtime command, managed package inventory and
selected discovery copy before execution. The package is not self-contained or
portable. Missing or drifted runtime and unresolved `.new`/`.bak` sidecars fail
before fetch and require complete Guru Team preset install/upgrade plus source
and installed Skill validation.

## Interface 1.10 Public Handoff

The public wrapper is `scripts/invoke.sh` and its validator id is
`public_invocation`. Normal workflow invocation is the closed call-local
`scripts/invoke.sh --invocation -` envelope; the declared scalar arguments
remain the compatibility CLI. Direct compatibility entry supplies repository
root and route explicitly; a typed re-entry may omit them, in which case the
owner derives the current repository (`.`) and the only valid re-entry route
(`repo_change`). Runtime
performs the formal resolver, executor, and checker sequence, derives live Git
facts, and serializes one per-exit DTO. The optional `--base-branch` value is the
caller-owned explicit selected-base scalar when present; when omitted, the
wrapper passes the unspecified state to the same shared resolver, which retains
configured scalar/candidate/remote-default fallback ownership. The
private `guru-base-sync-result-1.0` stdout artifact is not projected to consumers.
The existing `handoff_repo_locator` and `transition.repo_locator` fields point
to the authority checkout so Discovery reads only the validator-passed base.

## Contract Locations And Public Call

Interface path values retain their existing roots:

| Interface path prefix | Installed root | Complete source root |
| --- | --- | --- |
| `schemas/` or `examples/` | `.trellis/guru-team/skills/packages/guru-sync-base/` | `trellis/skills/guru-team/packages/guru-sync-base/` |
| `consumers/` | `.trellis/guru-team/skills/` | `trellis/skills/guru-team/` |

A platform projection exposes only `SKILL.md`, `references/`, `templates/`,
`agents/`, and the declared public `scripts/<wrapper>`. Read package schemas and
examples from `.trellis/guru-team/skills/packages/guru-sync-base/` and shared
`consumers/` schemas from `.trellis/guru-team/skills/consumers/`; do not copy
them into `.agents/skills/guru-sync-base/` or other platform directories.

For `public_contracts.invocation.call_local.envelope`, read the actual installed
schema from the repository root:

```sh
cat .trellis/guru-team/skills/consumers/workflow/stage0/invocations/deterministic-sync-2.0.schema.json
```

Its closed envelope has `schema_version: "1.0"` and `public_input`. For a current
caller-classified repository change, the original public call is:

```sh
bash .trellis/guru-team/skills/packages/guru-sync-base/scripts/invoke.sh --invocation - <<'JSON'
{"schema_version":"1.0","public_input":{"source_exit":"start","mode":"workflow","repo_root":".","route":"repo_change"}}
JSON
```

Use the actual invocation mode, repository locator and caller-classified route.
Add `base_branch` only for an explicit selected base; omission preserves the
original resolver. The same `--invocation` also accepts inline JSON or a regular
UTF-8 file. Read the package-local error example at
`.trellis/guru-team/skills/packages/guru-sync-base/examples/public-invocation-error.json`
and output schemas under that package's `schemas/` directory. Consume only the
formal stdout DTO; this call does not require an `owner_result` field.

For qualification refresh, the dedicated public input is
`.trellis/guru-team/skills/packages/guru-sync-base/schemas/public-confirmation-refresh-read-input-1.0.schema.json`: supply
`source_exit=refresh_context`, mode, repo_root, `route=repo_change`,
`operation=read`, original commit as base_ref and exact return_identity.
The envelope's schema path advances to 2.0 while its transport field
schema_version remains 1.0. The old envelope path is a published validation
asset; the current Interface selects the matching successor.
