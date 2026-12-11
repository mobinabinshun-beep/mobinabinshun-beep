# Dual-pack QA handoff optional gate IDs — change record

- Record: NUGS-DUAL-PACK-HANDOFF-OPTIONAL-QA-IDS-20261211-01
- Authority: owner direction to reduce avoidable automation friction while preserving exact evidence
- Working line: existing Product default branch; no branch created
- PRE-CHANGE Product source SHA: `8b06fd39d289e84950b29b8ff47caf0f4749135f`
- Affected workflow: `.github/workflows/promote-live-pack-candidate.yml`
- Regression test: `tests/test_promotion_diff.py`

## Finding

The exact-source pre-transfer gate correctly passed and the dual-pack QA deployment correctly completed, but the promotion workflow ended red while posting the final QA handoff comment. When no Product-to-Main runtime files changed, the exact-SHA Studio/cross-project gate step is intentionally skipped. Its run-ID environment variables are therefore unset, while the final handoff shell used `set -u` and referenced them unconditionally. The actual error was `STUDIO_MATRIX_RUN_ID: unbound variable`.

This is a reporting/closeout defect, not a failed build or failed public deployment. The final comment must represent omitted gates as `NOT_REQUIRED_NO_RUNTIME_CHANGES`, not invent run IDs or mark skipped gates as PASS.

## Verified deployment already completed

- Product source: `8b06fd39d289e84950b29b8ff47caf0f4749135f`
- Main Live-Pack: `2a2ba0a907485fb79f473cf86a62edd47a9e664b`
- Emergency Live-Pack: `b3fff4152d7de3f07c97060b7697ed41de35be82`
- Dual-pack deployment: [run 48759226254](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48759226254), SUCCESS.
- The deployment's local desktop Chromium dual-pack smoke, exact identity checks, pre-deployment archives, served-route verification and post-deployment archive/read-back all passed.
- The public URL is the existing canonical tester URL; this is QA-only, not production release or human acceptance.

## Scoped correction

- Give the optional Studio Matrix, Studio Export, Gateway, Graphics Preview and Arcane Shield/Mana run-ID variables explicit non-runtime-change defaults in the final handoff step.
- Record those values as plain run IDs/status text, not fabricated clickable workflow URLs.
- Keep the existing source-gate evidence and the dual-pack deployment run link intact.
- Add a regression test that fails if the final handoff again references these variables without defaults.

## Exclusions

No product runtime, Main/Emergency pack files, Gateway, Gate Pack, pack registry, candidate lifecycle, credentials, permissions, branch protection, release policy or deployment target changes.

## Recovery

The prior workflow and test files are recoverable from the exact PRE-CHANGE Product commit SHA above. Restore only the affected workflow/test files if the correction regresses unrelated promotion behavior.
