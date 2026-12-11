# NUGS Human Report → QA Patch Agent

## What it does

The scheduled workflow reads new tester reports from the private Manual Testing and Reporting Log, redacts common contact/network identifiers, gives the report and relevant allowlisted Product source files to the configured coding model, and asks for a small unified diff plus regression tests.

The workflow then:

1. Rejects patches outside the Product runtime allowlist and tests/.
2. Rejects workflow, protocol, security, manifest, Pack Gateway, binary, deletion, symlink, and file-mode changes.
3. Applies the patch on a new AI candidate branch and runs the local regression suite.
4. Opens a Product PR. The exact-head pre-transfer and publication gates run on that PR.
5. Requests protected auto-merge only for low-risk changes with no owner decision required. GitHub branch protection and required reviews are never bypassed.
6. After an eligible merge to the Product default branch, the existing promotion pipeline updates Main Live-Pack and republishes the dual-pack QA hub at the existing tester URL.

Medium-risk patches remain draft PRs. High-risk or owner-dependent items become issues for a human decision. Ambiguous reports become clarification issues rather than speculative code changes.

## This is model integration, not fine-tuning

The current implementation uses the OpenAI Responses API with the configurable model variable `NUGS_CODE_MODEL` (default: `gpt-6.2-astra`). It supplies repository context and project rules for each new report. It does not train model weights or perform fine-tuning. The agent learns project context from the current repository on every run.

## One-time setup

### 1. Create an API key

Complete the secure OpenAI Platform API-key setup opened for the NUGS Report-to-Patch Agent.

### 2. Add the key to GitHub

In the Product repository:

1. Open Settings.
2. Open Secrets and variables → Actions.
3. Select New repository secret.
4. Set the name to `OPENAI_API_KEY`.
5. Paste the API key as the value and save.

Never put the key in a source file, issue, report, or chat message.

### 3. Private report-repository access

The workflow first tries `NUGS_REPORTS_READ_TOKEN`, then the existing `NUGS_ARCHIVE_TOKEN`. If checkout of the private Manual Testing repository fails, create a fine-grained token with read-only Contents access to that repository and add it as the `NUGS_REPORTS_READ_TOKEN` repository secret.

### 4. Model selection (optional)

The default model is `gpt-6.2-astra`. To change it, open Settings → Secrets and variables → Actions → Variables and create `NUGS_CODE_MODEL` with the desired supported model ID.

## Running it

- Automatic: the workflow checks for new untriaged reports every 15 minutes. It does not call the model when there is no new report.
- Manual dry run: Actions → NUGS Human Report to QA Patch Agent → Run workflow. Leave Dry run enabled. The workflow uploads the redacted input, model plan, and candidate patch as artifacts without creating a PR.
- Manual live run: select a report path if needed, disable Dry run, and run. The same guardrails and exact-head checks apply.

The current 2026-12-10 report already has a team triage record and is intentionally skipped to avoid duplicate work. New reports without a triage record are eligible.

## Safety boundary

- Main/Product reports only; this agent does not change Emergency Pack.
- No changes to GitHub workflows, protocols, security guards, release manifests, Pack Gateway, Pages/DNS settings, credentials, permissions, or branch protection.
- No cross-game settlement, real-money conversion, or wallet transfer enablement.
- The model cannot merge directly to the default branch. It can only request protected auto-merge after all required checks pass.
- Human QA and production Owner Acceptance remain separate gates. A QA deployment is not a production release.

## Tester entry

https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
