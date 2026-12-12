# N.U Implementation & Calibration Protocol

**Protocol ID:** NU-OPS-IMPLEMENT-01  
**Status:** Active — mandatory for all project implementation and maintenance  
**Effective:** 2026-11-16  
**Owner:** Project owner (human product direction and final human QA)  
**Execution:** Assistant (implementation, machine verification, backup, deployment, reporting)

## 1. Roles and authority

- **Project owner:** directs ideas and priorities, clarifies product intent, performs or coordinates human QA on the public demo, and decides acceptance/locks.
- **Assistant:** executes scoped work, reads project documentation, inspects dependencies, implements one change at a time, runs machine checks, creates recoverable backups, deploys eligible candidates to the public demo, tests the deployed build with available automated/runtime checks, and reports evidence and limitations.
- Machine checks establish technical readiness only. They never impersonate the owner's human acceptance.
- The assistant must not claim human approval, human visual verification, or successful device testing unless a human report explicitly supplies that result.

## 2. Standard implementation-to-demo cycle

For every direct implementation request (implement, fix, debug, calibrate, optimize, document, etc.):

1. **Inspect:** read AGENTS.md, this protocol, relevant architecture/feature/QA/lock records, current source, tests, current deployed/default commit, and dependencies. Identify the exact requested scope and any cross-system effects.
2. **Plan:** state the intended change and affected files/systems. Keep work one scoped change at a time. Do not expand into unrelated cleanup.
3. **Implement:** work on an isolated candidate branch. Preserve approved/locked areas and existing game rules, visual identity, save formats, wallet semantics, navigation and responsive behavior unless the owner explicitly requests a change.
4. **Machine verify:** run syntax/static checks and all relevant automated regression/build/CI workflows. Review the full diff and check for regressions, unrelated changes, dependency effects, security/privacy issues and documentation drift.
5. **Machine backup:** after the candidate is technically ready and before public deployment, create a named immutable/recoverable backup reference of the exact candidate and preserve the pre-change checkpoint. Record commit SHA, branch/ref, archive paths and rollback steps. A backup must be verified to point to the intended commit.
6. **Deploy to public demo:** once relevant machine checks pass and the backup is verified, apply the candidate to the public demo. **No prior human approval is required for this demo deployment.** Use the configured public-demo deployment path; verify the public URL and deployed commit/build. If deployment is technically blocked, do not pretend it happened: report the exact blocker and continue only with non-destructive setup/engineering that is within the owner's authorization.
7. **Test the deployed demo:** run available post-deploy smoke/regression checks against the public URL/build. Check that the intended commit is actually served. Report machine results separately from unperformed human/device checks.
8. **Human QA:** provide the owner and testers the public demo URL, deployed build/commit, concise test scope, known limitations and a report template. The owner and their testers perform real human visual, interaction, accessibility and device testing.
9. **Record outcome:** record each human finding against its exact build. If accepted, lock the approved scope. If rejected, record defects, reopen only the affected scope under the rules in Section 4, fix, machine-test, back up, redeploy and repeat public-demo QA.
10. **Promotion:** a successful demo deployment is not human acceptance and is not a production promotion. Do not promote beyond the public demo, or perform a separate release/promotion action, without the owner's explicit approval when such promotion is required.

## 3. Machine status and human status are separate

Use these statuses accurately and independently:

- **IMPLEMENTED** — code change exists.
- **MACHINE-TEST-PASSED / MACHINE-TEST-FAILED** — named automated checks and exact commit.
- **BACKUP-VERIFIED** — backup ref and target SHA are recorded and verified.
- **DEMO-DEPLOYED / DEMO-DEPLOYMENT-BLOCKED** — public demo URL, deployed SHA/build and timestamp, or exact blocker.
- **POST-DEPLOY-SMOKE-PASSED / FAILED / NOT-RUN** — checks against the deployed demo.
- **HUMAN-QA-PENDING / PARTIAL / PASSED / FAILED** — only from human testing and report.
- **OWNER-APPROVED / OWNER-REJECTED** — explicit owner decision.
- **SCOPE-LOCKED** — exact approved item/section/pack and acceptance record.
- **PROMOTED** — separate release action, never implied by demo deployment.

Never write “verified” without identifying whether it means machine, post-deploy smoke, or human verification.

## 4. Approval, scope locks and explicit reopening

- The owner may approve and lock a single item, a section, or an entire pack. Record the exact scope and build/commit accepted.
- An approval locks only the stated scope. It does not silently lock neighboring or dependent systems.
- A locked scope stays unchanged unless the owner directly and explicitly requests a change to that specific scope.
- A direct request such as “reopen HP Capsule … and change …” opens only the named HP Capsule scope; all other locks remain in force.
- Treat a scoped reopen as temporary authorization for that requested correction, not as a permanent unlock. After correction, repeat the standard machine-test → backup → public-demo deployment → post-deploy test → human QA cycle. On owner acceptance, relock the corrected scope.
- If the requested correction may affect another locked or approved area, stop before changing the connected area. Explain the dependency and ask how to proceed.
- When cross-system impact exists, provide **three practical implementation options**, grounded in project documentation, goals and scenarios. Identify the best candidate and explain why. Wait for the owner's explanation or selection before implementing the cross-system part.
- After the owner clarifies/selects, implement only the authorized solution, then repeat the full cycle and report both the corrected scope and any dependent effects.

## 5. Change isolation, backups and rollback

- Never edit the public default branch directly as a development workspace.
- Keep changes narrow and isolated; do not bundle unrelated requests unless the owner explicitly requests a pack.
- Before deployment, preserve the exact pre-change state and a verified backup of the deployment candidate/current production state as appropriate.
- Record backup branch/tag, SHA, archive manifest, changed paths and rollback procedure.
- Rollback must restore a known verified commit or revert the scoped change. Never force-push a public branch as a routine rollback.
- If a backup cannot be verified or relevant machine checks fail, do not deploy.

## 6. Protected areas and existing locks

- Read `docs/operations/LOCKED-AREAS.md` before touching the classic LV / XP / Mana HUD.
- Existing feature locks remain effective. This protocol changes the deployment/acceptance sequence; it does not implicitly unlock any feature.
- Only an explicit owner request naming the locked scope opens that scope.
- Respect the UI layer safety contract, archived features, Exchange eligibility rules, virtual-only economy boundaries and all documented data/privacy constraints.

## 7. Public demo human acceptance gate (revised 2026-11-16)

This section supersedes any earlier rule that required human approval **before** a public demo deployment.

- Human testing must happen on the public demo, not a branch preview, screenshot or PR diff.
- The assistant is authorized to deploy a candidate to the public demo after relevant machine checks pass and a verified backup exists. No additional pre-deployment human confirmation is required for that demo deployment.
- The public demo is the human QA surface. Provide its URL and exact deployed commit/build.
- Human acceptance is still mandatory before a scope is recorded as owner-approved and locked.
- A candidate may be publicly deployed and remain **HUMAN-QA-PENDING**. Deployment does not imply acceptance.
- A rejection triggers a scoped correction and a new deployment/test cycle. It does not authorize unrelated redesign.
- No PR preview may substitute for the public demo.

## 8. Cross-system clarification template

When a requested edit may affect a connected system, pause and present:

1. **Option A — minimal isolated correction:** preserve the neighboring system and use a narrow adapter/compatibility change.
2. **Option B — coordinated correction:** update the requested feature and the directly dependent component together, with paired regression coverage.
3. **Option C — structural correction:** revise the shared contract/architecture, update all affected modules and migration/rollback documentation.

These are option categories, not automatic prescriptions. Adapt the three options to the actual repository dependencies and documented product scenarios, recommend one candidate, and wait for owner direction.

## 9. Verification and reporting checklist

- [ ] Owner request and scope recorded.
- [ ] Relevant project instructions, docs, locks and dependencies inspected.
- [ ] Exact files/systems and observable behavior listed.
- [ ] Minimal implementation completed on candidate branch.
- [ ] Relevant machine tests and CI checks passed.
- [ ] Full diff reviewed; unrelated changes excluded.
- [ ] Pre-change checkpoint and candidate/deployment backup verified.
- [ ] Public demo deployment confirmed by URL and deployed SHA/build.
- [ ] Post-deploy smoke checks run and results recorded.
- [ ] Human QA status clearly marked pending/partial/pass/fail.
- [ ] Owner approval and exact lock scope recorded when supplied.
- [ ] Rollback path and implementation record updated.

## 10. Canonical record

Every substantive change must have a dated implementation record with request, scope, design decisions, affected files, tests, backup refs, deployment evidence, human report/acceptance state, lock state, dependencies and rollback. This document is the canonical execution protocol; older documents that conflict with it are superseded for deployment sequencing and must be corrected when next touched.


## 11. Binding owner clarification — public demo is the human test laboratory (2026-11-17)

The owner explicitly confirms that the **public Generation 1 demo is the project's shared test laboratory and the required surface for human testing, observation, feedback and reporting**. It is not merely a showcase, optional preview, or a production-release gate.

- For every explicitly authorized, unlocked, demo-eligible implementation, the execution path is: inspect and scope → implement on an isolated candidate → machine tests/debugging → verified backup → deploy the candidate to the public demo → verify the live URL/build identity → perform available post-deploy machine smoke checks → hand the exact public build to the owner/testers for human QA → record the human report and decision.
- Do not ask the owner to reconfirm that a normal eligible candidate should be placed on the public demo. This permission is part of the standing protocol. Ask only when the target, scope, deployment path, risk, protected dependency, irreversible effect, or required authority is genuinely ambiguous or outside the recorded authorization.
- A branch preview, PR diff, screenshot, local build, or CI result is not a substitute for the public demo. Human findings must identify the exact public URL and deployed commit/build.
- The public demo may intentionally contain a candidate that is **HUMAN-QA-PENDING**. That status is expected and is not equivalent to acceptance, approval, locking, or production promotion.
- Keep the demo safe and reversible: do not deploy if relevant machine checks fail, the backup is not verified, or the change crosses a protected/locked boundary without authorization. If deployment cannot be verified, report **DEMO-DEPLOYMENT-BLOCKED** or **DEPLOYMENT-UNVERIFIED**; never imply that source changes are live.
- Human QA and owner acceptance remain real, separate gates. Only the owner (or explicitly delegated tester within scope) can supply human findings; only the owner can approve/lock scope unless authority is explicitly delegated.
- This clarification does not authorize direct edits to the default branch, bypass of PR/review protections, Generation 2 activation, or production promotion.

This section records the owner's clarification of the existing Section 7 demo-QA rule; it makes the operational meaning explicit and does not weaken any safety, backup, machine-test, protected-area or human-acceptance requirement.


---

## 10. Owner IP — surgical correction and traceable recovery protocol (2026-12-12)

**Authority:** direct instruction from the Product/IP owner. This section adds mandatory granularity and traceability to the standard cycle above; it does not weaken existing locks, safety gates, backup requirements, or human acceptance.

### 10.1 Operation hierarchy

An operation may contain one or more packages. Each package may contain one or more stages. Each stage may contain one or more steps. A step may itself be decomposed into smaller steps. Every level must have a stable identifier and a traceable parent. Progress is recorded at the smallest completed level; do not restart unrelated completed work because one leaf step failed.

### 10.2 Twelve mandatory steps for each correction point

1. **Understand and preserve the human report.** Record the original wording, source, date, reporter authority, tested product/build/environment if supplied, and expected versus actual behavior. Do not silently rewrite the report as a technical diagnosis.
2. **Locate the exact correction point.** Identify the specific page, component, DOM node, function, selector, file, asset, data contract, and line range. Record exact current source SHA/blob SHA.
3. **Map dependencies and blast radius.** Trace direct and transitive dependencies, shared state, event listeners, DOM ownership, CSS cascade, build/promotion allow-lists, runtime manifests, save/wallet contracts, and adjacent tests. Identify locked/protected areas explicitly.
4. **Create or update one durable point dossier.** One dossier per correction point, not one file per attempt. Append dates, original reports, evidence, source refs, dependency maps, changes, tests, archive refs, deployments, and human outcomes to that dossier. Preserve the original report unchanged.
5. **Extract and archive the previous code.** Save the exact relevant pre-change source in neutral plain-text code blocks with source SHA/blob SHA, path, line range, encoding, and archive commit. Link the extract to the report, feature specification, and point dossier.
6. **Engineer the replacement and archive it in the same dossier.** Record the complete replacement code, rationale, expected behavior, explicit non-goals, compatibility assumptions, and exact files/lines. Do not create a second dossier for a later correction to the same point.
7. **Validate documentation and references.** Read back all report/spec/test/source/archive links. Verify identifiers, paths, SHAs, references, and that both previous and replacement code are recoverable. Correct broken links before proceeding.
8. **Re-check the change identity and scope.** Confirm the correction point's canonical issue, exact target, allowed-file list, deny-list, source-of-truth document, and rollback target. Do not infer identity from a similar page or component.
9. **Apply the replacement on an authorized candidate line.** Replace only the named correction point. Keep neighboring behavior byte-for-byte unchanged where possible. If the patch requires a protected or shared dependency, pause and use Section 10.4.
10. **Test safety and compatibility.** Run syntax, focused behavior, regression, browser/device, accessibility, responsive, security/privacy, and build/publication checks appropriate to the dependency map. Review the full diff and fail closed on unrelated file changes, unsafe behavior, hidden data, or unexplained failures.
11. **Archive, deploy, and record Machine QA.** Verify a recoverable pre-change checkpoint and exact candidate backup; record the exact tested SHA, test names/results, archive read-back, deployment workflow, served URL/build identity, and post-deploy smoke. Never equate machine PASS with human approval.
12. **Hand off for human testing.** Publish the exact demo URL, pack identity/SHA, focused test instructions and report route. Set HUMAN-QA-PENDING until an actual human result arrives. On rejection, reopen only the affected correction point, append the new evidence to its existing dossier, restore the previous code if needed, and repeat only the affected package/stage/step.

### 10.3 Explicit exception rule

No additional approval is required when the requested correction is explicitly specified and one of the following is demonstrably true:
- the request names the exact correction point and behavior;
- the change is confined to that point and has no external dependency;
- the intended behavior is unambiguously specified by an authoritative project record;
- the change is a reversible, isolated operation with a verified recovery point.

The exception rule never overrides a separate active lock, a security/privacy boundary, a required human approval, a missing destructive-operation safeguard, or an unresolved cross-system dependency.

### 10.4 Cross-system dependency gate

If the target depends on or would alter a shared/locked subsystem, stop before changing that dependency. Record:
- exact dependent component and source path;
- how the requested correction uses it;
- what changes if it is modified;
- what remains broken or unavailable if it is not modified;
- three implementation options: minimal isolated, narrow coordinated, and structural;
- the recommended option and why.

Wait for the owner to select or clarify the cross-system option. Continue all independent, non-conflicting packages while that decision is pending. Do not treat silence or a general request to “fix reports” as authorization to unlock a separately protected subsystem.

### 10.5 Minimal-diff and non-regression rule

The correction's allowed-file list is the positive scope. Every other file and behavior is protected by default. If a necessary dependency expands the list, document the reason and the observable consequence before editing it. The final diff must be reviewed against the original report and dossier. No cleanup, formatting, refactoring, dependency upgrade, visual polish, or adjacent feature adjustment may be bundled into a surgical correction.

### 10.6 Recovery rule

Recovery is point-scoped. Restore the exact previous code for the affected file/function/selector from the point dossier or verified snapshot. Do not reset the whole repository, pack, or unrelated modules. After restoration, run the focused regression and append the recovery SHA/result to the same dossier.

### 10.7 Current operation tracking

The consolidated owner-report triage index is Product Issue #187. Every active correction point must link from that index to its own existing issue and single durable dossier. Closed historical reports remain closed unless the owner explicitly reopens them.
