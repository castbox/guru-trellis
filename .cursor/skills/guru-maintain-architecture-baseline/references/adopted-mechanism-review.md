# Adopted-Mechanism Review

This standalone reference owns the semantic method for judging mechanisms newly
introduced, modified, reused, or expanded by a candidate, together with their
direct effects and consumers. Apply it alongside
`.trellis/spec/workflow/clean-design-and-anti-defensive-policy.md` across
`guru-author-task-plan`, `guru-maintain-architecture-baseline`,
`guru-approve-task-plan`, `guru-review-branch`, and `guru-review-change` within
each owner's existing stage boundary. It adds no new Skill, approval stage,
questionnaire, public DTO field, or durable ledger.

## 1. Scope & Smallest Consequential Choices

A mechanism is any choice carrying behavior or constraints (data authority,
responsibility, coordination, failure handling, or lifecycle). Reusing an
existing utility in a new path brings its constraints into review even without
a utility diff; ordinary helpers and causally unrelated dependencies need no
separate unit. No actual Architecture impact retains the lightweight no-impact
route.

Examine the smallest independently consequential choices—fields, versions,
cursors, tokens, checkpoints, configuration/defaults/fallbacks, interfaces,
guards, retries, runtime/deployment units, tests, diagnostics, and guidance.
Group choices only when consumer, responsibility, and lifecycle genuinely share
one rationale without hiding independent state, cost, or failure effects. Trace
whether an adopted dependency stays local or forces unrelated startup,
readiness, release, worker, or operator lifecycles to participate. Local
replaceability must serve a present responsibility boundary, never speculative
future extensions.

## 2. Direct Completion Path & Default Inadmissibility of Extra Machinery

1. **Derive the shortest direct path first**: Reconstruct supported observable
   completion and its necessary business, data, permission, and external
   constraints. Derive the direct feasible completion path to the caller's
   promised result before adding coordination or recovery machinery (an earlier
   acceptance response alone does not lower end-to-end completion latency).
2. **Default inadmissibility & 4-layer boundary**: Additional shared writes,
   serialization, waiting stages, independently maintained state, and all 9
   negative categories in `clean-design-and-anti-defensive-policy.md` (feature
   switches/config gates, config key/value assertions, concurrency
   locks/leases/CAS/TOCTOU re-reads, custom idempotency/receipts, non-accounting
   ledgers/internal business versions, token/call/rate/retry budgets, multi-level
   fallbacks/speculative hooks, non-security-framework crypto/signing/`KeyRing`
   rotation/replay nonces/digest chains, and env/version branching or N+1 loop
   I/O) are **inadmissible by default** unless the current assessment proves why
   a simpler direct path cannot satisfy an explicitly user-confirmed core
   business deliverable itself (never widened into generic technical rationale).
   Genuine authentication, server-side permission/ownership filtering, secret
   redaction, standard password hashing, external transport-protocol inherent
   `timeout/cancel`, and existing bounded LLM API call retries remain preserved
   under their contracts. Generic safety claims, existing technical habits,
   mechanism names, or tests asserting the mechanism never establish admission.
3. **Active simpler-alternative search**: The author first attempts removal,
   narrower consistency scope, existing atomic capabilities, or a cleaner
   responsibility boundary. Before selecting a Planning candidate, test the
   decisive premise (who creates, shares, uses, and releases the resource) with
   focused source inspection or a permitted small experiment. The independent
   reviewer actively tests simpler alternatives rather than merely checking the
   author's rationale for internal consistency; when the choice is already
   minimal, state the real constraints without inventing artificial replacements.

## 3. Completion Cost, Existing Rules & Protection Evidence Burden

- **Judge correctness and completion cost together**: Establish who decides,
  supplies facts, and owns state; inspect added I/O, shared write contention,
  sequential waiting, and recovery prerequisites on legitimate normal requests.
  Reject avoidable coordination cost even when functional tests pass; fewer
  lines cannot justify displacing burden into a new ledger or manual step, nor
  may a smaller diff omit required responsibility boundaries, consumer
  adaptation, or old-path deletion.
- **Stage responsibilities & rationale**: At Planning, `candidate_assessment`
  judges real constraints before solution writing and `final_plan` checks the
  resulting design and consumers. At committed Review, independently challenge
  both mechanism necessity and any baseline technical rule under review (an
  existing technical rule cannot prove its own necessity; never edit CURRENT
  first to manufacture conformity). Reject new state, guards, or fallbacks that
  merely mask coupling, and judge tests by the observable consumer behavior they
  protect rather than implementation-binding assertions. State concisely in the
  existing design, contribution, or review evidence whether each substantive
  choice is retained, narrowed, replaced, or removed, naming its direct
  consumer, removal consequence, feasible alternatives, normal-request/maintenance
  costs, and deletion/reconsideration conditions.
- **Documentation sufficiency & cross-stage reuse**: Sufficient documentation can
  establish capability, responsibility, and applicability without repeated source
  archaeology. Read implementation selectively when actual behavior, performance,
  the complete set of affected consumers, or conflicting documentation leaves a
  material gap. Finding an explanation of how a mechanism works does not
  establish its necessity. Reuse an applicable prior rationale and engineering
  facts concisely when they cover the same constraints; stage or version changes
  alone do not require all commands or all reasoning to be repeated.
- **Protection qualification**: New or strengthened protection consumes
  `guru-qualify-root-cause`'s Protection judgment, where the proposer (author,
  reviewer, or template) bears the evidence burden (genuine confidentiality and
  permission filtering require no prior incident). Protection eligibility still
  undergoes the direct-path and completion-cost check above. Withdraw or revise
  unsubstantiated new protections; for existing protections lacking evidence,
  limit only the dependent adoption/promotion conclusion without unsupported
  deletion, keeping established necessity, disproved necessity, and evidence
  gaps distinct under existing revision owners.
