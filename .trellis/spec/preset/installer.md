# Preset Installer

The managed Guru Team assets install one current Task Delivery graph. Fresh
install and preset reapply must preserve the Intake, Delivery Review/Publish/
Merge, Completion, Closure, Finish, Cleanup, and Reactivate packages and their
declared consumers across shared and selected platform roots. Retired
Workspace, Publication, Finalizer, old PR Merge/Restore, closeout-plan and old
Issue-classification assets do not enter the active graph. Known historical
managed script bytes are removed on reapply; unknown local edits are preserved
as conflicts. Recursive `.new`/`.bak` scans and canonical/dogfood equality
cover the current managed inventory.

## Boundary

### Existing checkout tools maintenance

Before selecting an installation entry, the AI reads the actual requested
operation and target state. For an existing checkout whose requested change is
limited to tools, workflow, Skills or managed projections while preserving
Task/session state, load the complete source-owned
[`guru-upgrade-tools` contract](../../../trellis/skills/guru-team/packages/guru-upgrade-tools/references/contract.md).
That owner defines the maintenance preconditions, reviewed write set and result.
Ordinary apply/reapply retains its current-only inventory prerequisite; its
`upstream_delivery_migration_required` diagnostic does not decide the user's
maintenance scope or require unrelated historical Task conversion. A requested
full installation/migration keeps its original owner. Scripts report these
facts and available owners; they do not select a route or relax the checks.

### Explicit old-installation migration

`guru-upgrade-installation` owns the independent #495 legacy boundary for
all normal `v0.6.x-guru.*` and `v0.7.0-guru.*` source installations; its complete target-source package owns
inventory, reviewed old provenance conversion, recovery and rollback.
It calls the formal Fork migration and current preset, without making a
non-current manifest acceptable to ordinary apply. Source-lock and successor
validation remain necessary; a local dirty Fork is development evidence only.
Source tag/extension/core, receipt schema, managed ownership and task format are independent. Known schema1/2 receipts normalize only at this upgrade boundary; current tasks and valid controls retain their bytes/state. Missing hashes use verified old source bytes, and local modifications stay explicit conflicts. Group equivalent migration contracts rather than repeating full tests per revision; rollback restores each actual before version. See the package contract and `MIGRATION-495.md`. Historical roots and business
customizations remain outside migration ownership.

Retiring reviewed old Guru-managed files must also retire their empty asset
directories. Remove only empty directories derived from those exact owned
paths; preserve directories containing unknown or retained local content.
Before migration returns `upgraded`, validate the actual target through its
installed runtime after preset activation. A staged file projection cannot
prove that the live target has no retired Skill roots or private `tests/`
directories. Failure remains `resume_required`; the current installed validator
does not accept a legacy allowlist.

`trellis/presets/guru-team/scripts/bash/apply.sh` is a Bash wrapper. The
installer logic lives in
`trellis/presets/guru-team/scripts/python/apply_guru_team_trellis_preset.py`.

The installer copies reusable assets from `trellis/workflows/guru-team/` into
the target repository's `.trellis/guru-team/` directory, installs active
`guru-*` packages into the selected discovery roots, and applies only the
descriptor-selected Guru finish entries from
`trellis/presets/guru-team/overlays/`. It never installs or managed-upgrades an
upstream-owned `trellis-*` path.

It also installs the managed finish-summary schema and materializes top-level
`task_auto_commit: false`. It does not add a legacy workspace ignore, provision
journal merge attributes, or create, scan, translate, index, or rewrite
historical identity/workspace/agent-trace data.

Before `install_assets()` creates the target `.trellis/guru-team/` directory or
performs any other target mutation, it must run the source ownership validator
defined in [upstream-ownership.md](./upstream-ownership.md). The validator is
read-only and source-repository scoped; it is not installed into business
repositories or exposed as a workflow/Skill runtime command. It validates the
current-only ownership schema 4.0, all 22 platform descriptors, de-duplicated derived
managed claims, 22 additive overlay files, and the live registry/package identities
before installer staging. A non-current ownership contract fails closed.


### Codex shared discovery migration

Codex uses the existing shared `.agents/skills` root. Its package applicability
still comes from the target exact platform selection: include Codex-only public
packages and `agents/openai.yaml` only when `codex` is selected. Other selected
platform roots retain their existing projection; shared paths are de-duplicated.
No current install or reapply creates managed `.codex/skills/guru-*/` files.

Existing installations use their original maintenance owner and previous
managed provenance. Complete target public content and executable modes with no
unresolved conflicts before retiring unchanged old managed files. Preserve
edits and unknown-origin files in both roots. An unresolved target conflict
retains predecessors still needed for migration; a retained duplicate or
unresolved conflict cannot report migration success. Continue through the same
owner's conflict/recovery path. Only empty directories derived from exact
removed owned paths may be pruned. Removing `codex` retires only its exclusive
managed projections while preserving other selected shared consumers and user
content. See `trellis/presets/guru-team/MIGRATION-724.md`.

## Managed Assets

Initialization and explicit apply/reapply default to current PATH `python3`;
`--python` overrides that selection, and an invalid selection stops without
fallback. Controlled managed maintenance callers explicitly retain their own
interpreter. CPython3 has no minor allowlist: actual locked installation and
runtime capability decide success. Patch version and interpreter path remain
outside identity. Before replacing any cache target, including same-identity
repair, bootstrap runs the real schema-bound public wrapper in a disposable
view of the matching package assets. Failure preserves the previous environment
and pointer. This runtime check and complete staged installation validation
are separate required checks.

Before staging managed assets, preset apply prepares an immutable Python runtime
under the current OS user's Guru Team cache. It activates only after staged
source/installed validation succeeds. Activation writes a repository-private
default pointer below Git common-dir, not a checkout-local venv. New linked
worktrees inherit that default; an applied linked checkout writes a worktree-gitdir
override so different checkout contracts select their exact coexisting cache
entry. Runtime identity includes dependency-lock,
Python implementation/minor, OS, architecture, ABI/platform tag, runtime API and
layout. Existing checkout-local runtimes are preserved during migration and are
never deleted by normal apply/reapply. A failed cache candidate or staged
activation leaves the previous pointer unchanged.

The complete throwaway verifier has one narrower interpreter-routing contract.
Its canonical `bootstrap.py` invocation is the only shell-level call that may
resolve and execute PATH Python. The returned `source-managed-runtime.json` is
immediately consumed through the canonical source `resolve-python.sh`. Every
later Python subprocess uses either that source runner or the target checkout's
installed `.trellis/guru-team/runtime/resolve-python.sh`; target, linked-worktree,
closeout, update/reapply, and no-developer evidence must never use the source
interpreter as a substitute. Each checkpoint binds the normalized managed
`sys.executable` launch path while preserving the final `venv/bin/python`
symlink, its separately resolved physical interpreter identity, the active
pointer/runtime metadata identity, and the SHA-256 of the selected runtime's
dependency lock.

The eval adapter graph is part of that same routing boundary. Its shell adapter
enters `native_adapter.py` through the checkout-local resolver;
`native_adapter.py` then starts `guru-team-shared-eval` with the current managed
`sys.executable`, never by executable shebang dispatch. The shared evaluator has
no PATH shebang. Source owner staging likewise invokes the canonical Python
preset installer with that same `sys.executable`; it must not execute `apply.sh`
and reopen a PATH-Python second hop.

Verifier-executed workflow, preset, package, and platform shell wrappers are
part of the caller inventory before the checker decides whether they currently
enter Python. Package and platform rows bind the actual invocation path to the
canonical package wrapper, its fixed command in `commands.json`, the installed
`runtime/launch.sh`, and that launcher's exact `resolve-python.sh` hop. A wrapper
that enters Python must use the resolver matching its source or installed
layout. Current package public wrappers, validators, and platform `invoke.sh`
entries therefore cannot invoke PATH
Python before their package-local entry.

The inventory also scans every canonical
`trellis/skills/guru-team/packages/*/runtime/**/*.py` file as the installed
package-runtime closure. A package runtime may start another Python process
only with its current managed `sys.executable`. The checker recognizes the real
`run`, `run_stdout`, `subprocess.run`, and `owner.run` call shapes and explicitly
registers the current dynamic validation helper. Literal PATH Python and PATH
Python shebangs in those supported maintenance paths fail closed. Every accepted
package-runtime second hop remains an explicit inventory row.

The preset also maintains one bounded AI-first principles block in the target
root `AGENTS.md`, delimited by stable start/end markers. Missing `AGENTS.md` is
created; an existing file keeps every byte outside the block; repeated apply is
idempotent; and one well-formed older block is replaced in place. Duplicate,
unbalanced, embedded, or out-of-order markers fail closed before target
activation. The installer reports this operation as `agents_principles` in its
JSON result. `AGENTS.md` remains user-owned and is deliberately absent from
`install.managed_assets`; the bounded block is the only preset-owned region.

Public workflow skill packages are a separate managed-hash domain. The preset
validates `trellis/skills/guru-team/`, installs its registry/schema/active
packages under `.trellis/guru-team/skills/`, and distributes active package
bytes to `.agents/skills/<id>/` plus only the selected descriptor Skill roots.
Planned ids and test fixtures are never installed.

The canonical extension manifest owns one closed
`public_api.platform_capabilities` inventory. It binds the pinned upstream `AI_TOOLS`
registry source/version/digest, all upstream rows, their projection
descriptors, and the four-platform default. Installer selection, source validation, installed
validation, and the compatibility matrix consume that authority and fail
closed when their roots, flags, ownership claims, or platform declarations
drift. Every upstream `cliFlag` is selectable; a truly unknown name fails
argument validation. Directory presence is never platform-support authority.
The target manifest records the exact installed selection. The no-flag default
is Antigravity, Claude, Codex, and Cursor; it does not add a third authority layer.

The descriptor-selected additive platform entries use their own top-level `overlays`
provenance domain in `.trellis/guru-team/extension.json`. Its closed fields are
`schema_version`, `status`, `selected_platforms`, `files`, `removals`,
`conflicts`, and `sidecars`. `files[]` is the complete current selected-entry
inventory and records path, canonical source, managed hash, executable bit, and
install action. This domain, rather than the flat `install.managed_assets`
inventory or an entry marker/text match, is the current ownership authority.

Every existing installed manifest must contain the complete current `overlays`
domain. Missing, malformed, or incomplete provenance fails closed. The
installer does not infer overlay ownership from `install.managed_assets`, entry
markers, or content text, and platform shrink removes only a target whose bytes
match its recorded `previous_managed_sha256`.

Skill files use the exact previous hash recorded in
`.trellis/guru-team/extension.json`. Missing files install; canonical-equal
files stay unchanged; a known managed old version produces `.bak` before the
new canonical bytes replace it; an unknown edit or invalid/missing provenance
is preserved and receives `.new`. This path must not call
`looks_like_trellis_generated_entry()` or any content heuristic. Any conflict,
drift, invalid provenance, or unresolved sidecar blocks installed validation.
The only recoverable conflict provenance is a known managed upgrade with empty
`conflicts[]` and declared `.bak` sidecars adjacent to current managed
`files[]`. Reapply must preserve and continue reporting backups that still
exist; once the user removes all declared backups, the next reapply may promote
the manifest to `status=ok`. Unknown edits, `.new` sidecars, malformed paths,
and semantic conflicts remain invalid previous provenance.

Platform selection may shrink on reapply. A stale platform file whose bytes
equal its previous managed hash is removed and recorded in `removals[]`; empty
skill-owned directories may then be pruned without removing the platform skill
root. A stale unknown edit or invalid-provenance path is preserved, receives a
deterministic `.new` remediation sidecar when its parent is safe, is recorded in
`conflicts[]`, and forces `status=conflict`. `files[]` contains only current
successfully managed files, and installed validation derives the complete
expected inventory independently.

The same previous-manifest hash rule applies when the closed shared-kernel
inventory retires a file below `.trellis/guru-team/runtime/`. An exact managed
copy is removed and recorded; an unknown local edit is preserved with a `.new`
remediation sidecar and blocks activation.

Overlay conflicts participate in the same staged activation gate as package and
current ownership conflicts. Missing selected entries install, canonical-equal
entries remain unchanged, and only an exact previous managed hash may be
upgraded after writing `.bak`. Unknown/invalid provenance preserves the target
and writes `.new`. A transaction with overlay conflicts or unresolved sidecars
does not publish the staged repository; the installed validator independently
checks selected and unselected disk state, hash/mode provenance, removals, and
the exact `.new`/`.bak` inventory.

Before any public skill read/write/remove, validate lexical repo containment
and use `lstat` on every target component. Any target or ancestor symlink,
including dangling, internal, external, and multilevel chains, fails closed.

The atomic current package inventory is derived from the active registry and
each selected Interface, consumer authoring seed, production manifest binding,
and canonical source validation. It includes Completion's Interface 1.7
variants without changing the published 1.4 bytes. Installed, shared, Antigravity, Codex,
Cursor, and Claude copies carry byte-identical public contracts; a partial
old/new handoff graph fails before target mutation.

Installed package validation parses the installed workflow target declarations
as well as invoke/exit markers. Every `skill` consumer must resolve to an active
or planned installed registry id. Active consumers require their complete
installed package; planned consumers have no package and stop at the
missing-Skill gate until promoted. Planned invoke/exit markers are invalid.
Every `workflow` / `stop` consumer must resolve to one matching-kind
`guru-workflow-target` / `guru-stop-target` marker. Missing, unknown, multiple,
kind-mismatched, or dangling targets block installation/runtime use.

The production registry installs the active `guru-create-task-commit` package
to the audited runtime root, shared discovery root, and exact selected
descriptor roots. Its artifact schema and package thin wrappers are part of the installed
managed tree. Its package tests remain canonical source-validation assets and
are not installed into the runtime or platform projections. The companion
`scripts/bash/create-task-commit.sh` is a managed executable asset; source
validation must prove the package test bytes, while installed validation and
the manifest inventory must prove only the public projection bytes and mode.

The production registry also installs active `guru-sync-base` to the audited
runtime root, shared discovery root, and exact selected descriptor roots. Managed
inventory includes its `SKILL.md`, interface, contract, example, result schema,
executable thin wrappers, and excludes its package-private `tests/` tree.
Companion managed assets include executable `sync-base.sh` and `check-base-sync.sh`; the extension manifest
publishes active id `guru-sync-base`, schema id
`guru-base-sync-result-1.0`, and runtime command ids `sync-base` and
`check-base-sync`.

The registry also installs active semantic `guru-discover-change-context` to
the audited runtime root, shared discovery root, and exact selected descriptor
roots. Its installed managed tree includes `SKILL.md`, interface, contract, the
active `guru-stage0-discover-change-context-input-pre-task-2.0` and
`guru-change-context-owner-result-3.0` schemas/examples, retained immutable
legacy input 1.0 / owner-result 2.0 assets, public schemas/examples, executable
dispatcher-only wrappers, and excludes package-private tests. Managed companion assets include
`preview-change-context-history.sh`, `record-context-discovery.sh`, and
`check-context-discovery.sh`; the extension manifest publishes the active id,
owner-result schema id, and all three runtime command ids. Installed validation
must prove exact bytes, executable modes, package/interface/tree digests and
selected-platform inventory before direct discovery may run.
Managed schema/runtime assets must move together when duplicate candidate facts
gain canonical repo/number/identity/URL/open-state/update-time digest and live
freshness checks, or when the `blocked` exit/Gate state matrix changes. Package
tests remain source-only validation assets; a mixed old-schema/new-runtime
installation is drift and fails installed validation.
The active graph supplies Discovery public input independently from actual Sync
`base_current`; no installer fixture may reconstruct or expose the Sync private
result or its facts digest.
Installed and throwaway checks cover stdin/stdout record/check/invoke, zero
repository writes, minimal public DTO projection, live stale restart, and lazy
same-owner recovery checkpoint consume-and-clean. Upgrade/reapply may not leave
an old owner schema/runtime/wrapper combination or any `.new`/`.bak` sidecar.

The registry also installs active semantic `guru-clarify-requirements` to the
same audited runtime and selected discovery roots. Its managed tree includes
`SKILL.md`, interface, contract, deidentified example,
active current-only `guru-requirements-clarification-2.0` schema, tests, and executable
dispatcher-only record/check wrappers. Companion managed assets are exactly
`record-requirements-clarification.sh` and
`check-requirements-clarification.sh`. No GitHub mutation or issue-creation
executor is installed for this Skill. The extension manifest publishes the
active id, artifact schema, and both runtime command ids as one compatible
versioned capability.

The registry additionally installs active semantic
`guru-review-change-request` and the current Intake router for
`guru-create-issue` or `guru-create-task`. The readiness
managed tree includes Skill/interface/contract, deidentified
`issue-review.json` example, `guru-change-request-review-1.0` schema, tests, and
executable dispatcher-only record/check wrappers. Companion managed assets are
`record-change-request-review.sh` and `check-change-request-review.sh`; both are
stdout-only and install no task/workspace mutation executor. Issue creation and
task creation have separate active package interfaces and mutations; Issue
creation returns to fresh Sync/Intake, while only `guru-create-task:created`
enters Planning. Source/installed validation binds their declared exits to
unique current consumers. The retired Workspace package, its command wrappers,
and its DTOs are not installed as current assets.

Guru preset apply, update, and reapply do not read, create, copy, initialize,
restore, or delete `.trellis/.developer` or `.trellis/workspace/**`. A clean
fixture begins from an initialized repository where those official paths are
absent and proves all Guru operations leave them absent. A preservation fixture
begins with existing official identity/journal bytes and proves Guru operations
leave them unchanged. Retired Trellis `0.6.17` command stubs are pinned-old
facts; the source-locked current Fork and Guru runtime do not consume these
historical roots.

The installed task-creation verification uses the exact built, source-locked
Fork and the active `guru-create-task` wrapper in clean and historical-data
fixtures. It proves official `task.py create --no-start` creates a task without
`creator` or `assignee` input or `task.json` fields, establishes the current
TaskId/branch/resource binding, and leaves historical identity bytes exact.
Old personnel-bearing archives are limited to TaskId non-reuse and bounded
read-only rejection diagnosis, never current lifecycle recovery.

Fresh install and update/reapply verification must exercise a selected-platform
standalone wrapper with the full preset runtime. Missing runtime, runtime drift,
or unresolved sidecars must block before fetch. A package-only copy must never
appear to work. The throwaway path also verifies workflow route markers,
stdout-only standalone resolution/result facts, the real workflow
`synced -> guru-discover-change-context -> context_ready ->
guru-clarify-requirements` chain and all six clarification exit consumers,
direct zero/candidate history preview, stdin/stdout record/check/invoke,
pre-task zero-write and exact minimal DTO projection, duplicate projection/digest
recomputation from one search result, live stale restart and base-stale
short-circuit, checkpoint-free active-task normal routing, dirty same-owner
active-task recovery plus consume-and-clean,
bidirectional blocked exit/Gate rejection, clarification workflow/standalone
precondition parity, question/scope/action invariants, zero persisted
authorization fields, stdout-only
pre-task behavior, active-task bindings, the query-only prepare path consuming
the current post-sync digest through the shared resolver/sync core, and the
`guru-create-task`'s task-date, selected-base, and checkout freshness checks at
creation time, `trellis update`,
workflow re-selection, preset reapply, and a final recursive zero-sidecar scan.

The shared `scripts/bash/run-skill-command.sh` dispatcher is also a managed
executable asset and stable companion script id. The canonical extension
manifest publishes `public_api.skill_runtime` with the runtime API version,
dispatcher id, and installed manifest path. Preset apply must install the
dispatcher before package discovery copies are usable, include it in
`MANAGED_ASSET_PATHS`, executable handling and the installed managed-asset
inventory, and preserve the exact capability metadata in
`.trellis/guru-team/extension.json`.

Generated Python `__pycache__` directories and `.pyc` / `.pyo` bytecode are not
public package assets. Package source validation, tree digests, installer
inventory and installed validation exclude them; reapply removes an older
managed cache entry by its recorded previous hash instead of redistributing it.

`MANAGED_ASSET_PATHS` is the authoritative list of companion assets copied from
the workflow source. When adding a companion script, schema, or managed config
template:

1. Add the file under `trellis/workflows/guru-team/`.
2. Add the relative path to `MANAGED_ASSET_PATHS`.
3. Add executable permission handling if it is a script.
4. Update `trellis/presets/guru-team/README.md` installed-file list.
5. Validate a temporary install or upgrade path.

For public Skill runtime changes, the temporary path must invoke a wrapper from
the selected shared discovery root after full preset installation, then repeat
the probe after `trellis update`, workflow re-selection, and preset reapply. A
package-only copy, missing dispatcher/manifest, incompatible API, command drift,
or managed-copy drift must fail before the target companion command with the
documented full-preset install/upgrade remediation.

## Managed Text LF Policy

Canonical Guru workflow, Skill and preset source text uses `text eol=lf` in
root `.gitattributes`. Declared categories are Markdown, Python, shell,
JSON/schema, YAML/config templates, TOML and text files. Dependency locks and
the exact source lock retain raw bytes. Binary files are not normalized.

The preset maintains one bounded root `.gitattributes` block between
`# guru-team-managed-text:start` and `# guru-team-managed-text:end`. It covers
Guru namespaces derived from current installation projections and exact
managed spec/Finish entry paths. It does not cover whole platform roots or
upstream `trellis-*` assets. The installer preserves all bytes outside the
block. `.gitattributes` remains user-owned and does not enter
`install.managed_assets`. Duplicate or incomplete markers stop installation.

Before activation, Git checks the staged rules through the target's real Git
directory and a staged work tree. The view includes the target's ancestor
`.gitattributes` files; Git continues to read real config, global attributes
and `info/attributes`. If an effective rule changes a declared text path away
from `text eol=lf`, installation stops with
`managed_text_attributes_conflict`. Resolve that rule before retrying. The
staged block is not activated on failure.

For an existing declared text asset, the installer can recover a CRLF-only
checkout difference when replacing CRLF with LF gives exactly canonical LF
bytes, or its SHA-256 equals a valid previous-managed hash. The latter proves
only recorded previous content; it does not infer historical source.
Canonical-equal recovery writes LF without a content-upgrade backup. A real
managed version upgrade still writes original pre-recovery bytes to `.bak`
under existing rules. Other content differences remain unknown edits and
receive `.new`. Lock, binary, source-lock and installed-manifest identities
do not use this recovery branch.

Copy/generation writes declared text as LF. Manifest digests still describe
actual installed raw bytes. Installed validators retain their original raw
byte checks, without EOL equivalence or a second digest authority. Reapply
must finish existing conflict/sidecar recovery before it reports success.

Run `test_managed_text_eol.py` for normal Git CRLF checkout recovery, original
backup bytes, local edits, raw locks, user attributes and actual Git rule
precedence. Its real installation case executes apply, normal LF/CRLF clones,
raw installed validation and reapply. The existing-initialized-target fixture
is separate from clean CLI installation and actual Agent evidence.

## Extension Version Manifest

`trellis/guru-team-extension.json` is the canonical source for the Guru Team
extension version. It is separate from the official Trellis CLI version,
`.trellis/.version`, and `trellis/index.json.version`, which is the marketplace
index schema version.

The preset installer must write `.trellis/guru-team/extension.json` into target
repositories on every apply. That installed manifest is an install provenance
record, not user configuration:

- overwrite it with the current deterministic install facts instead of writing
  `.new`;
- only when the current invocation performs no managed install, restore,
  update, removal, sidecar, configuration, or guidance mutation and the stable
  installed state is identical to the valid previous manifest, preserve the
  complete previous manifest bytes. Stable-state comparison then omits
  top-level `installed_at` and `source` plus per-file `installed` / `unchanged`
  action labels in `skill_packages.files` and `overlays.files`; those labels
  describe this invocation, not different installed bytes. This is an effective
  no-op reapply: the previous provenance continues to identify the installation
  that produced the current managed bytes, even when validation runs from a
  later Git commit;
- when any extension, managed asset/hash, selected platform, package, overlay,
  removal, conflict, sidecar, configuration, guidance, restored missing file,
  or other install fact/action changes, write the newly constructed manifest
  with the current apply timestamp and source provenance;
- include extension id, SemVer version, workflow template id, source repo/ref,
  target Trellis CLI, source commit when available, source tree state, selected
  platforms, and install timestamp;
- do not record tokens, GitHub auth details, `.env` contents, signed URLs, or
  unnecessary local-only source paths;
- tolerate source directories that are Git archives or lack `git` by recording
  `archive` / `unknown` provenance instead of failing the install.

A fresh target may omit this file. Once present, only the complete current
installed-manifest schema 2.0 is accepted. Non-current schema versions,
missing/extra top-level fields, or malformed current provenance fail closed
before target mutation.

The canonical `apply.sh` entrypoint and shared managed-Python resolver must
disable Python bytecode writes before starting Python. The setting is inherited
by installer validators, standalone source/installed validators, and their
subprocesses; source and target checkouts must not gain `__pycache__`, `.pyc`,
or `.pyo` residue. Post-run cleanup is not a substitute for this entrypoint
property.

The manifest records current installed extension-source provenance; it is not
a Finalizer transaction or a business task result. Current Delivery and Finish
owners consume only their declared package inputs. The old Finalizer's
pre-PR source reprepare belongs to a pinned-old version, not to this graph.
The manifest never makes a business target an extension source checkout or
transfers standalone verifier ownership.

When adding user-facing version fields, expose them through `check-env --json`
or `version.sh --json`; scripts may record and validate objective facts, but
must not decide whether an upgrade or rollback is semantically safe.

Stable install and upgrade docs must pin workflow marketplace sources to the
repo release tag that combines the target official Trellis CLI version and Guru
Team revision, for example `gh:castbox/guru-trellis/trellis#v0.6.5-guru.9`.
The preset source must use the same immutable release tag as the workflow
marketplace source; mixing a tag-pinned workflow with `main`, an unpinned source,
or another preset tag is not a stable install or upgrade.
Keep `trellis/index.json.version` as the marketplace index schema version; do
not reuse it as the Guru Team extension release number. If validation samples unpinned
`gh:castbox/guru-trellis/trellis`, report it as latest/canary sampling rather
than release-tag verification.

## Config Preservation

`config-template.yml` is managed and may be upgraded with a `.bak`. Existing
target `.trellis/guru-team/config.yml` must not be overwritten. This allows
business repositories to keep local repo names, workspace mode, branch
preferences, labels, and other configuration.

Do not add installer behavior that silently merges unknown local config values
unless the merge is deterministic, covered by tests or validation, and safe for
older configs.

## Language Guidance Normalization

The preset installer may perform deterministic language-rule normalization for
target business repositories after managed assets and overlays are applied. The
allowed scope is limited to:

- `.trellis/spec/**/*.md`
- `.trellis/tasks/00-bootstrap-guidelines/**/*.md`

It must only replace the known Trellis-generated English language-rule
sentences enumerated in the installer's `ENGLISH_LANGUAGE_RULES` constant with
the Guru Team Chinese documentation rule. Do not write those exact source
sentences into source-repo `.trellis/spec/**` guidance, because dogfood
installer apply intentionally scans specs for target-project normalization. It
must not scan ordinary historical task directories, rewrite unknown task
content, or translate business `docs/**`; durable docs language is an AI
workflow contract, not an installer rewrite job.

The CLI JSON success payload must expose a `language_guidance` result block with
checked paths, updated paths, replacement count, and the normalized rule. This
is deterministic install evidence only; the script must not judge whether an
unknown document should be translated.

## Current Ownership Gate

The overlay tree is a Guru-only extension surface. It contains exactly the 22
descriptor-bound `guru-finish-work` entries. The current schema 4.0 inventory
derives the de-duplicated managed claims. Official
`trellis-*` paths are outside both the overlay tree and the managed inventory.

Before installing Guru-owned assets, the installer validates that exact
current inventory, the extension manifest claims, all descriptor entry paths, and
the live registry/package graph. A fresh target may have no installed manifest;
an existing target must provide the complete current installed-manifest schema
2.0. Any non-current ownership or installed manifest, unknown claim, broad
upstream namespace, unexpected overlay, malformed provenance, or sidecar fails
closed before target mutation. The installer consumes only the current closed
ownership fields.

Current managed assets still follow their current provenance: missing assets
install, canonical-equal assets remain unchanged, an exact previous managed
hash creates `.bak` before replacement, and an unknown local edit is preserved
with canonical bytes in `.new` when safe. These rules apply only to current
Guru-owned paths.

Do not overwrite unknown current Guru-owned edits. Throwaway verification must
validate the expected workflow preview `.new`, perform the initial switch, run
the selected current Fork, run `trellis update --dry-run`, then execute
exactly one preserve-mode live update: `trellis update --skip-all`. A supported
old installation first uses the independent #495 migration entry; ordinary
`update --migrate` is not a supported replacement. The current flow then
reapplies the marketplace workflow and preset. Successful completion requires
all current ownership conflicts and recursive `.new`/`.bak` sidecars to be
resolved.

## Platform Overlay Selection

### 1. Scope / Trigger

Changing the preset installer platform flags changes the public install command
contract and the overlay files copied into target repositories.

### 2. Signatures

The supported installer platform flags are:

```bash
trellis/presets/guru-team/scripts/bash/apply.sh --repo <repo> \
  [--platform <upstream-cli-flag>]...
```

### 3. Contracts

- With no `--platform`, select Antigravity, Claude, Codex, and Cursor. Antigravity and Codex share
  `.agents/skills`; Claude and Cursor retain their descriptor-selected roots.
- `--platform <name>` is repeatable and installs shared overlays plus exactly
  the selected platform overlay groups.
- There is no full-inventory convenience flag. Callers that need a larger set
  repeat `--platform` for each exact platform.
- Unknown platform names fail closed; do not silently ignore them.
- Shared `.agents/skills` overlays are always installed because Codex and some
  agentskills-compatible tools depend on the shared skill layer.

### 4. Validation & Error Matrix

| Condition | Expected behavior |
| --- | --- |
| no platform flags | install `.agents/` (shared plus Antigravity Finish entry), `.claude/`, `.codex/`, `.cursor/`; do not create `.opencode/` |
| repeated `--platform codex --platform cursor` | install `.agents/`, `.codex/`, `.cursor/`; do not create `.claude/` |
| `--platform claude` | install `.agents/` and `.claude/`; do not create `.codex/` or `.cursor/` |
| `--platform opencode` | install `.agents/` and `.opencode/`; do not create `.codex/`, `.cursor/`, or `.claude/` |
| `--platform unknown` | argparse exits non-zero |

### 5. Good/Base/Bad Cases

- Good: no-flag new install selects Antigravity/Claude/Codex/Cursor; business upgrades
  replay the target manifest with repeated `--platform` arguments.
- Base: this repository explicitly reapplies
  `--platform antigravity --platform claude --platform codex --platform cursor` for dogfood.
- Bad: Installer recursively copies all platform overlays after a Codex +
  Cursor init and relies on an AI prompt to delete `.claude/` later.

### 6. Tests Required

- Unit tests for default platform selection, repeated platform flags,
  `--platform claude`, `--platform opencode`, and invalid platform names.
- Temporary repo behavior test or throwaway install validation that asserts the
  default four-platform path does not create `.opencode/`.
- OpenCode actual-load validation must use a fresh isolated HOME/XDG state for
  each probe. The default probe may resolve byte-identical Guru Skills through
  OpenCode's native, shared, or Claude-compatible discovery roots; a second
  probe disables external Skill discovery and must resolve every active Skill
  from `.opencode/skills/`. Both probes must discover the exact active registry
  and the installed `guru-finish-work` command bytes.
- Existing-install validation may seed an immutable predecessor with a
  predecessor-supported platform when that predecessor predates the requested
  target platform. The result must record distinct `seed_platform` and
  `target_platform` identities, then validate the current target projection
  with the current strict contract after update/reapply.
- README/preset README command review whenever platform flags change.

### 7. Wrong vs Correct

#### Wrong

```bash
apply.sh --repo "$PWD"
# Then ask the AI to remove .claude/ if it was not selected.
```

#### Correct

```bash
apply.sh --repo "$PWD" --platform codex --platform cursor
```

## Validation

Run the in-memory [Python syntax check](../workflow/quality-guidelines.md#python-syntax-check),
which includes the preset installer, and check other changed Guru Python files
with the same operation. Also run:

```bash
trellis/presets/guru-team/scripts/bash/check-upstream-ownership.sh --repo . --json
bash -n trellis/presets/guru-team/scripts/bash/apply.sh
```

For behavioral changes, run the installer against a temporary Trellis project
or disposable copy and verify:

- a representative clean local workflow sample plus preset installation
  validates the current canonical workflow and installed package graph;
  remote marketplace installation is not part of #434 acceptance
- existing `.trellis/guru-team/config.yml` remains unchanged
- `config-template.yml` remains managed while user-owned `config.yml` is not
  listed in `install.managed_assets`; fresh and repeated apply report the same
  deterministic inventory derived from canonical Guru assets and exactly the
  selected Guru-owned Finish entries
- missing/existing `AGENTS.md` receives exactly one current AI-first marker
  block, preserves all user-owned bytes outside it, refreshes an older block,
  remains byte-identical on reapply, and fails closed on malformed/duplicate
  markers; root `AGENTS.md` never enters `install.managed_assets`
- managed companion assets update and produce `.bak`
- unknown Guru-owned entry edits produce `.new`
- ownership schema 4.0 has exactly 22 descriptors, de-duplicated managed claims,
  and 22 additive overlays; a non-current ownership or installed manifest
  fails current-contract validation before mutation
- scripts remain executable
- `.agents/skills/guru-finish-work/SKILL.md`,
  `.codex/prompts/guru-finish-work.md`,
  `.claude/commands/guru/finish-work.md`, and
  `.cursor/commands/guru-finish-work.md` are installed from canonical bytes,
  are the complete dogfood additive overlay set, and route only through the live
  workflow and three stable Finish Skill ids
- `language_guidance` reports checked/updated `.trellis/spec/**` and bootstrap
  paths without modifying business `docs/**` or `.trellis/workspace/**`
- throwaway validation fails if `.trellis/spec/**` or
  `00-bootstrap-guidelines` still contain known English documentation language
  requirements
- the current Delivery/Completion/Closure/Finish/Cleanup package wrappers and
  selected platform entries load from installed bytes before and after reapply;
  retired `finish-work.sh` and `prepare-task.sh` do not remain executable
- the installed current finish-family integration validates the declared
  terminal exits and private/public boundary without projecting the old
  Publication/Finalizer result into the new graph

## Common Mistakes

- Adding a new companion script but forgetting `MANAGED_ASSET_PATHS`.
- Updating overlays but not the preset README installed-file list.
- Treating `.new` as success without telling the user to review it.
- Copying assets from installed target directories instead of the canonical
  workflow source under `trellis/workflows/guru-team/`.

## Skill Evaluation Assets

Canonical eval corpora (`packages/*/evals/`), top-level `adapters/eval/`,
`schemas/skill-eval*.schema.json`, `runtime/eval_runner.py`, and the
`discover-skill-evals.sh` / `run-skill-evals.sh` wrappers are source-only
assets under `trellis/` and are never installed into target business
repositories. The preset installs each active package's runtime projection
(excluding `tests/` and `evals/`) below `.trellis/guru-team/skills/packages/`
and the closed installed shared kernel (excluding `eval_runner.py`) below
`.trellis/guru-team/runtime/`.

Shared and selected platform discovery roots (`.agents/skills/`,
`.claude/skills/`, `.cursor/skills/`, etc.) receive only the explicit
single-source-of-truth allowlist owned in `runtime/installed.py`: `SKILL.md`,
`references/**`, `templates/**`, `agents/**`, and the `interface.json`-declared
public invocation wrapper `scripts/<wrapper>`. They never receive `schemas/`,
`examples/`, `evals/`, `consumers/`, `interface.json`, `commands.json`,
`runtime/`, `tests/`, `errors/`, or non-public scripts. Existing installations
retire unchanged legacy platform copies, offline eval assets, and legacy
`discover-skill-evals.sh` / `run-skill-evals.sh` wrappers through existing
`previous_manifest` and `LEGACY_MANAGED_ASSET_HASHES` cleanup while preserving
locally edited files as conflicts.

The shared kernel installation inventory is closed. Compatibility facts for
extension version/provenance, workflow environment, and planning-document
resolution install through their owning active packages and declared validator
wrappers; they are not shared-kernel commands. Source validation rejects a
workflow compatibility wrapper that points to an undeclared package wrapper,
and installer tests reject any extra kernel file.

Every installed adapter descriptor names an executable in the same
`adapters/eval/` directory. Apply and installed validation require that file to
be regular and executable; the runner may not bypass the managed executable
with a machine-local hidden environment override. The shared adapter runtime
and all four thin wrappers are therefore part of fresh-install and
update/reapply inventory, not documentation-only descriptors.
`skill-eval-native-trace.schema.json`, the adapter response schema, and the
shared native adapter runtime are one managed protocol version: canonical,
fixture, installed, dogfood, and selected-platform checks must reject a partial
update.
That runtime stages a repo/package-external public-only package projection and
keeps canonical adapter request, corpus locator, and private runtime outside
native execution. Fresh-install and update/reapply tests prove the projection
omits `evals/`/private runtime on all four adapters while exact Skill/wrapper
bytes and the public invocation boundary still execute.

Apply, installed validation, and throwaway update/reapply verify every managed
eval file digest/mode and reject missing, unexpected, drifted, symlink-backed,
or sidecar state. Normal install/update never moves eval corpus into workflow
prompt context or ordinary Skill invocation payloads.

## Current Intake Package Activation

The preset installs the current Intake graph: Sync, Discovery, Clarification,
Wording and Readiness route to the separate `guru-create-issue` and
`guru-create-task` owners, then TaskId, checkout and branch-binding owners
lead to Planning. Current public/consumer schemas, package wrappers, shared
runtime, registry, extension manifest, eval corpora, and selected platform
copies form one validated package activation. Source staging validates the
complete unit before target mutation; installed validation runs after apply.
Failure preserves the prior complete graph and reports conflicts or sidecars.

The installed normal route invokes the `guru-sync-base` public wrapper for
authoritative synchronization, carries `base_current`, `context_current`,
`clarity_current`, `wording_current`, and `readiness_current` call-locally, and
has zero production references to repo-local owner/prerequisite locators.
Compatibility locator assets may be staged only when declared by the current
inventory and must not appear in workflow, production eval, or throwaway happy
path examples.

Published 1.0 Phase 0 schema/example paths remain immutable legacy inventory.
Current Interfaces select new versioned contracts where a required transition
or provenance field was added; staging validates both the selected current graph
and retained legacy bytes. Reapply never rewrites a legacy path into the new
shape, and no migration may synthesize missing current identity from live state.

The transaction includes the executable shared native evaluator and preserves
its mode. Interface 1.4 accepts explicit boolean scalar `required`; the staged
`guru-sync-base` package marks `repo_root`, `base_branch`, and `route` optional,
and fresh/current-update probes execute explicit and omitted paths through the
same resolver.

A fresh target or a complete current installed manifest is the only accepted
input. A non-current installed manifest fails closed before staging. Reapply
replaces the complete current package activation unit. Fresh install, current update,
`trellis update`, and repeated preset apply all end with the same manifest,
registry, extension, package, corpus, and selected-platform bytes and modes.
The verifier scans recursively for `.new` and `.bak` after each transition.
Clean representative installation runs the current actual-stdout Intake transcript; an
isolated package test or handwritten intermediate DTO does not prove activation.
Its Sync-to-Discovery edge invokes the real Sync public wrapper, applies the
declared projection, invokes Discovery with input 2.0 plus actual
`base_current`, and projects actual `context_ready` to Clarify. Product Python
checks use source/installed managed resolvers or those public wrappers; PATH
Python dependency imports are not product-runtime evidence.

## Production Skill Atomic Activation

`production-current-v5` is the sole current planning/check/commit/qualification
contract. The preset stages its schema, manifest, four public package projections, consumer
schemas, registry, extension inventory, installed provenance, and selected
platform copies in one transaction. The transaction validates the complete
current package graph before publishing any destination; only the current
contract manifest and its declared assets are installed. Update/reapply accepts
only the complete current manifest and reproduces
identical canonical, installed, shared, Antigravity, Codex, Cursor, and Claude bytes and
executable modes without `.new` or `.bak` sidecars.

## Branch Review Package Activation

`guru-review-branch` is an additive active package installed in the same preset
transaction as registry, extension inventory, shared consumers, Interface
schema, runtime, workflow and selected platform copies. It extends the active
closure to ten Skills and 39 exits without changing the then-current legacy
production manifest's three-Skill/11-exit membership. The current v5 manifest
includes qualification and the current
committed consumer/projection binding and three authoring-seed edges. Approval
revision now reaches Author through its workflow router.

The current installation routes Branch Review `passed` through its declared
continue entries to Delivery Review. Delivery publication and merge keep the
task active until Completion independently decides Closure, Finish, and
Cleanup. Internal verification and recovery exits have unique current
consumers. Selected `guru-finish-work` platform entries load this graph without
copying retired Finalizer or Workspace semantics.

## Retired Task Publication Package Activation (pinned-old only)

The following historical contract describes the pre-#434 complete old graph.
It is not a current installation requirement. The active graph requires
`guru-review-task-delivery`, `guru-publish-task-delivery`, and
`guru-merge-task-delivery`, followed by the separate terminal family.

`guru-review-task-publication` is installed as an additive active Interface 1.4
package together with its registry row, active `guru-finalize-task` consumer
identity, consumer schemas, runtime commands, extension inventories, canonical
workflow markers, installed shared package, and exact selected descriptor copies.
Fresh install, update, and reapply require byte- and executable-mode identity
for the package's installed Skill, Interface, references, schemas, examples,
wrapper, and canonical eval corpus. Package-private tests are checked in the
canonical source package and are validated there, but are excluded from the
installed package projection.

The historical activation participated in the old package closure of 32 active Skills,
142 external exits, and 102 commands.
`production-current-v4` then covered four Skills and 15 exits; #116 was an
additional complete active Interface 1.4 row outside that manifest. The old Branch Review
`passed` DTO feeds the target-owned `publication_review` authoring seed.

The old preset transaction did not install any `trellis-continue` payload. Initial
PR payload authoring and the integrated `ready -> guru-finalize-task` route are
owned by the Publication package, marketplace workflow, and active public
package graph. The installed asset inventory contains no task-local body/index
template, reader, writer, fixture, or CLI compatibility flag. It distributes
the then-current readiness/ready/Finalizer input 4.0 schemas, transaction 1.0,
and finish-summary 2.0 without a closeout-plan or retired Issue classification asset.

## Current Delivery And Terminal Installation

Clean throwaway install and post-`trellis update` preset reapply both run
source/installed validation, workflow marker and consumer uniqueness checks,
real wrapper/eval smoke, selected-platform byte identity, upstream ownership,
dogfood drift, and recursive zero `.new`/`.bak` checks. Business finish-work has
no extension-verification gate.
Update/reapply tests also reject retained retired Publication/Finalizer assets
and prove legacy DTOs do not enter the current Delivery/Completion graph.

### Pinned-Old Finalizer Recovery

Focused Finalizer recovery validation may project the pinned-old installed package
into an isolated clean Git fixture without running the complete marketplace,
official-update, preset-reapply, or tag-pinned release matrix. It must exercise
the installed package bytes for post-bind recovery and historical tracked-plan
retirement; it is scoped evidence and never substitutes for the cumulative
release verifier.

## Extension Installation Verification Package Activation

`guru-verify-extension-installation` remains the standalone-only active
package with Interface 1.5 and
`workflow_integration_state=standalone_only`. Its current inventory contains one
`source_repository_verification` input, `verified|blocked` outputs, ignored
source-session private state, a two-case corpus, thin wrappers, runtime commands,
and direct standalone stop consumers. It has no global workflow marker or
Finalizer projection.

The installed verifier package also carries execution facts schema 5.0 and the
matrix failure projection contract. Canonical, installed, shared, Antigravity, Codex,
Cursor, and Claude copies must agree on parser/schema/example bytes. Focused
tests may inject bounded failures, but preset activation must not claim the full
release matrix was executed.

The preset installs execute/record/check/invoke companion commands before the
package becomes discoverable. These commands are usable only after source
preflight proves canonical `castbox/guru-trellis` assets, credential-free
`origin`, requested ref resolution, current HEAD, and clean tree. Rejection must
happen before clone, tempdir creation, installer execution, artifact write, or
mutation. No target installed manifest, task path, business changed path, or
Finalizer plan can satisfy this entry contract.

Fresh install, upgrade, `trellis update`, and preset reapply validate canonical,
installed, shared, and descriptor-selected platform package/corpus byte identity,
wrapper executable modes, the package closure and workflow graph derived from
the current registry/interfaces by the declared package and workflow checkers, and current
ownership schema 4.0 with 22 descriptors, de-duplicated managed claims, and 22 overlays.
Unknown edits and sidecars retain the existing managed-hash remediation.

## Retired Task Finalization Package Activation (pinned-old only)

The following Finalizer/Publication/old Merge inventory is historical; it is
not a current installed package, graph, or release prerequisite. Current
terminal owners are Completion, Closure, Finish, Cleanup, and Reactivate.

`guru-finalize-task` is installed as an additive active Interface 1.4 package
with four current public input profiles, six output contracts, current gate
5.0, transaction 2.0, real-wrapper eval corpus, and deterministic runtime
wrappers. Canonical, installed shared, Codex, Cursor, and Claude package/corpus
bytes remain identical and wrappers retain executable mode. Retired aggregate,
gate, transaction, verification re-entry, closeout-plan, and retired Issue classification
assets are absent from current inventories and routes; the current package does
not provide compatibility or migration for them.

Business content push proceeds directly to Draft PR, archive, Ready, and Merge.
Finalizer does not invoke verifier, emit `verification_required`, accept
verification re-entry, read owner state, or archive a task-local verifier result.
The current archive contains exactly six durable files. Publication retains its
own `return_to_task_work` route for actual content drift.

Installed Finalizer provenance reprepare resolves the manifest-bound canonical
extension repo/ref/commit into a separate exact-OID detached clean source
checkout, invokes its preset entry with the business reviewed checkout as
`--repo`, and commits only the binding-aware manifest tail in the business
lineage. Self-hosted targets use the same closed binding contract with source
commit equal to reviewed HEAD. This package-local behavior adds no installed
managed claim, public profile, exit, transaction state, or verifier route.

The complete source/installed package graph contains 32 active Skills, 142 exits,
and 102 commands. The global business workflow projection is 22 invokes, 98 exits,
35 workflow targets, and 24 stop targets. The preset additionally installs the selected Guru-owned
`guru-finish-work` entries and combined integration suite; those entries route
only Publication, Finalizer, and Merge. Upstream `trellis-finish-work` assets
remain under official Trellis ownership.


### Reviewed migration companion preservation

The explicit migration owner may project reviewed `preserve` companion paths
into the existing preset executor. Those exact preimages retain bytes/modes and
leave canonical managed ownership; no persistent parallel state is introduced.
Ordinary reapply preserves these local paths, emits canonical `.new` for
reconciliation, and never chmods a conflicting custom shell file. Runtime
Skill/overlay compatibility still uses the current interface contract. Legacy
`config.yml` claims never authorize retirement of materialized user settings.

## Tools-only target runtime isolation

The standalone tools owner calls the original installer with explicit checkout-local Python activation. Its resolver reads `.trellis/.runtime/guru-team/python/active.json` before the prior Gitdir/common fallback for both primary and linked checkouts. When that override already exists, ordinary activation updates the same effective local pointer; full upgrade also includes the distinct effective pointer in its original backup and restore set. Without an override, the prior Gitdir/common activation remains unchanged. The tools owner verifies peer pointer bytes and actual runtime resolution, preserved Task/session/private controls, managed asset conflicts and real target native/reapply results. Whole-.trellis storage aliases that share peer tool bytes are blocked before mutation.
