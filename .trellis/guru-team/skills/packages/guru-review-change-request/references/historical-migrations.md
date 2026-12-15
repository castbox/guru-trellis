# `guru-review-change-request` — Historical Migrations Reference

This reference retains historical migration notes moved out of routine runtime
reading (`SKILL.md` and `references/contract.md`). Load only when inspecting
pre-envelope legacy fixtures.

## Single-Envelope Cutover (`#386` / `#819` / `#850`)

- Issue `#386` retired legacy `--input`, `--mode`, `--change-request-input`,
  `--prerequisites-input`, `--expected-facts-sha256`, and caller-authored
  `prerequisite_payloads`, unifying full-chain recording, checking, and public
  invocation on `--invocation -` and `guru-change-request-review-2.0`. Old 1.0
  private results and receipts have no dual reader and require fresh review.
- Issues `#819` and `#850` added independent `existing_issue_intake` /
  `issue_review_return` / `standalone_issue_readiness` profiles (documented in
  `references/issue-intake.md`) and retired the standalone default Wording
  object/scanner prerequisite while retaining Clarify `clarity_current` 4.0
  (`source_content_sha256` distinct from `clarity.content_sha256`) on the
  full-chain profiles.
