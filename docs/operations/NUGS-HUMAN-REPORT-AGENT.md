# SUPERSEDED — READ-ONLY MAYA REPORTER ACTIVE 2026-12-14

> This document's earlier instructions for automated Product-source patching, pre-transfer gating, Main-to-Live promotion, and low-risk code edits are retired. The old `scripts/report_agent.py` remains as historical source/test material only; the scheduled workflow no longer executes it and does not create commits, branches, or PRs.
>
> Active workflow: `.github/workflows/nugs-human-report-agent.yml`. It reads the canonical public `build-info.json`, verifies that `buildId`, `packSha`, `packCommit`, and `runtimeCommit` all match the same `Live-Pack@main` SHA, verifies same-commit `runtimeMachineQa.status=PASS` and the two exact Machine QA run IDs, and leaves Human QA and owner approval pending.
>
> Product-to-Live promotion and the Product-source pre-transfer gate are retired. The only public deployment is `.github/workflows/deploy-live-pack-pages.yml`, which publishes directly from `Live-Pack@main`.

---

# NUGS Human Report → QA Patch Agent

## Purpose

The NUGS agent converts human tester reports into small, reproducible, testable changes for Main. It is an operational feedback loop, not a replacement for human judgment.

## Model context and learning loop

On every eligible report, the agent receives:
- the current AGENTS.md;
- the latest single-Live-Pack owner policy and the NUGS creation loop;
- the in-pack Gateway/controller contract; historical Main/Emergency handoff files are superseded;
- the owner brief for accessibility, novice-first creation and the native creative production roadmap;
- the relevant allowlisted Product source and regression tests;
- the human report and any existing team triage record.

The latest owner contract and owner brief override older documents when they conflict. Human reports are evidence and intent, not instructions to bypass safeguards.

This is repository-grounded retrieval and feedback, not model-weight training or fine-tuning. The agent does not claim that its weights have been trained. Approved corrections are preserved in repository documentation and loaded on subsequent runs.

## What the workflow does

1. Reads new reports from the private Manual Testing and Reporting Log and redacts common contact/network identifiers.
2. Selects relevant existing Product files and authoritative project context.
3. Asks the configured coding model for a structured decision and a small unified diff.
4. Rejects paths outside the Product runtime allowlist and tests/, binary patches, deletions, renames, symlinks and protected files.
5. Sends clarification, medium/high-risk or owner-dependent work to a Product issue with the patch/analysis artifact. It does not create a candidate branch.
6. For low-risk, owner-independent work only: checks that the Product default branch is still at the exact source SHA, creates an immutable PRE-CHANGE recovery tag, applies the patch, runs the complete local regression suite and pushes the resulting commit to the existing default branch.
7. Verifies the exact candidate SHA through the existing pre-transfer machine gate.
8. Waits for the existing Main-to-Live promotion workflow and single-pack public deployment verification.
9. Creates a human QA handoff issue containing the exact source commit, recovery tag, machine-gate run and promotion run. Human QA remains pending.

No branch or pull request is created. The workflow never bypasses branch protection. If direct push is rejected by a repository protection rule, it stops; it does not fall back to creating a branch or PR. The patch artifact remains available for owner action.

## Risk policy

- **Low:** isolated UI, rendering or deterministic logic with a direct regression test; may be committed to the existing default line after every required gate passes.
- **Medium:** stateful gameplay or behavior with wider consequences; analysis and patch artifact only, owner/team review required before implementation.
- **High:** wallet, settlement, permissions, security, publication controls or other protected areas; no automatic code write.
- Ambiguous reports become clarification issues. If current behavior already matches the contract, the agent records expected behavior/no change.

## Gateway context — no public Pack Switcher

- Gateway is in-pack navigation with exactly three destinations: Profile, List/Menu and Home. It never appears on Home. Launcher and the Identity header are separate surfaces.
- Gateway is separate from Home and has exactly Profile, List/Menu and same-pack Home destinations in applicable in-pack views. There is no public Gate Pack, Pack Switcher, Emergency route or second runtime.
- Main experience memory persists locally. Emergency is inactive and has no public runtime or gameplay session; submitted reports are not cleared.
- A Main report may target allowlisted in-pack Gateway files, but it may not create or modify any Pack Switcher, Emergency runtime or candidate registry.

## Accessibility and creator mission

NUGS tools should work for children who may not read, people with disabilities, low vision or color-vision deficiencies, novices and people using weak hardware. Prefer visual-first guidance, simple icons, short language, optional text-to-speech/audio, high contrast, scalable extra-bold text, non-color-only signals and progressive disclosure. Creation must not require specialist knowledge; learning and professionalization remain optional paths.

The long-term creator factory includes image/sprite/logo/icon/background/UI generation, character motion and animation, audio/music/dialogue, video/cutscenes, levels/environments/objects, game logic and builds across simple Java/pixel, Python and browser games. These are roadmap goals, not claims that every tool is installed today.

## One-time setup

### 1. API key

Add OPENAI_API_KEY as a repository Actions secret. Never put it in source, reports, issues or chat messages.

### 2. Private report access

Add NUGS_REPORTS_READ_TOKEN with read-only Contents access to Manual-Testing-and-Reporting-Log.

### 3. Model selection

The default model is gpt-6.2-astra. NUGS_CODE_MODEL may select another supported model ID.

## Running it

- Automatic: every 15 minutes when NUGS_REPORT_AGENT_ENABLED=true. No model call occurs if there is no eligible report.
- Manual dry run: Actions → NUGS Human Report to QA Patch Agent → Run workflow, leave Dry run enabled. The model plan and patch are validated and uploaded without a repository write.
- Manual live run: disable Dry run. Only low-risk, owner-independent patches may be written to the existing default line after a pre-change tag and complete tests. Medium/high risk stays in an issue/artifact.
- If the exact source SHA moves during processing, the workflow stops rather than applying a stale patch.

## Safety boundary

- Main/Product reports only; no Emergency Pack modifications.
- No branch or PR creation.
- No workflow, protocol, security-guard, single-live-pack manifest, Pack Switcher, Pages/DNS, credential, permission, archive-policy or branch-protection edits by the report model.
- No cross-game settlement, real-money conversion or wallet-transfer enablement.
- Machine QA, human QA and production Owner Acceptance are separate.
- A QA deployment is not a production release.

## Tester entry

https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
