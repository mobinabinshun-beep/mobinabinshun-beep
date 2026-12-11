# Pack Navigation, Gate Pack, and Tester Memory Contract

**Status:** Normative product specification / implementation target  
**Recorded:** 2026-12-11  
**Authority:** Product-owner clarification recorded in the project conversation; reconcile with repository history and owner-authored source documents before implementation.  
**Applies to:** Product Source, Main Live-Pack, Emergency Live-Pack, Launcher, Pixel Art Studio, Pack Hub, NUGS QA/reporting and promotion automation.

> This document records the product owner's clarified intent. It is not evidence that every behavior described here is already implemented or deployed. Any conflict with older code or assistant-authored interpretations must be surfaced, not silently resolved.

## 1. Terminology — do not conflate these systems

### 1.1 Gateway (intra-pack navigation)

Gateway is the navigation mechanism **inside the pack currently being experienced**. It has exactly three destinations:

1. **Profile List**
2. **Home** — the home page belonging to the currently active pack
3. **Launcher**

The Identity / pack-passport header is a separate identity surface, not a fourth Gateway destination. It may identify the exact pack/build currently open, but must not be inserted into the three-item Gateway destination set.

Gateway does not switch Main and Emergency. Gateway navigation must preserve the currently active pack context.

Pixel Art Studio also has a Gateway. Its navigation must follow the same three-destination contract and remain in the active pack context. Studio-specific controls do not silently add destinations to the shared Gateway.

### 1.2 Gate Pack (inter-pack transition)

Gate Pack is a separate, conditional mechanism for changing between Main Live-Pack and an active Emergency candidate. It may share visual language with Gateway, but it must be visibly distinguishable in appearance, semantics, interaction and implementation. It is not a renamed Gateway and must not be implemented as a duplicate Gateway menu.

Gate Pack exists only while a valid Emergency candidate is actively available for tester use. When there is no active candidate, it must not be displayed, rendered, initialized, or executable.

### 1.3 Pack identity

Every opened pack must identify itself using its own authoritative passport/build metadata. Keep distinct:
- pack identity and pack commit;
- upstream Product Source commit;
- candidate identity/version;
- machine QA evidence;
- human QA state;
- publication/deployment state.

Never substitute an upstream source SHA for the pack commit. Never infer human approval from machine tests.

## 2. Canonical tester journey

Canonical entry remains the project-designated Product Source tester URL:

https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html

1. A visitor opens the canonical URL. They may intend only to play a game; do not force a pack-selection workflow on every visit.
2. Main Live-Pack is the default experience.
3. If, and only if, an eligible active Emergency candidate exists, the Home surface presents a distinct Gate Pack affordance.
4. The visitor can ignore it and continue using Main normally.
5. The visitor can intentionally activate it to begin an Emergency test session.
6. The active pack's identity and candidate change summary must be visible to the tester, without confusing the pack identity with upstream source identity.

The exact visual asset, placement and motion details must be validated against owner-authored design references in the repositories. Do not invent a visual design where the repository already contains an authoritative definition.

## 3. Gate Pack transition interaction

### 3.1 Main → Emergency

When an active Emergency candidate is available:

- Gate Pack is visibly distinct from Gateway.
- The defined activation gesture is a **press-and-hold** interaction.
- During activation, the background becomes neutral and the underlying experience's rendering is paused/stopped so the decision surface is legible and interaction cannot continue underneath it.
- A translucent floating dialog asks, in English: **“Do you want to test the Emergency Pack?”**
- The user must make an explicit selection. Merely viewing or opening the page does not switch packs.
- Declining/dismissing leaves the visitor in the same Main context and resumes the Main experience.
- Confirming transitions to the active Emergency candidate.

### 3.2 Emergency → Main

Emergency is a deliberate test context. Refresh, Gateway navigation, and ordinary in-pack operations must not silently return the tester to Main.

To return, the tester activates Gate Pack using the corresponding defined interaction. The background is neutralized and rendering paused; a translucent dialog asks, in English: **“Do you want to return to the Live Pack?”**

- Declining/dismissing keeps the tester in Emergency and resumes that same Emergency context.
- Confirming returns to Main.
- Returning to Main is an explicit Gate Pack transition, not a Gateway destination or a side effect of refresh.

### 3.3 Refresh and route invariants

Within an active test session:
- Refresh preserves the currently selected pack.
- Gateway's Profile List, Home and Launcher routes remain inside that same pack.
- Pixel Art Studio routes and its Gateway remain inside that same pack.
- Browser Back/Forward and internal navigation must not accidentally cross pack boundaries.
- Only an explicit Gate Pack confirmation may switch packs.
- A stale or unavailable Emergency candidate must never be loaded just because an old local selection exists. Resolve the candidate against the current authoritative availability/registry state.

## 4. Pack-scoped memory and storage

### 4.1 Main memory

Main's local experience memory is persistent for the browser profile and must survive:
- refresh;
- navigation among Main's Gateway destinations;
- entry into Emergency;
- exit from Emergency and return to Main.

Gate Pack must not clear, overwrite, migrate, or namespace-collide with Main's saved experience data.

### 4.2 Emergency test memory

Emergency uses a separate, temporary, pack-scoped test memory. It exists to support meaningful evaluation, not to become a parallel long-term play environment.

It must:
- survive refresh and ordinary Emergency navigation during the same test session;
- preserve relevant in-progress test state and tester checklist selections while the tester remains in Emergency;
- remain isolated from Main's storage and progression;
- be short-lived and subject to an inactivity-expiry policy;
- be cleared immediately when the tester confirms the Gate Pack transition out of Emergency;
- never be copied into Main as player progression.

The exact inactivity duration is **not specified in this clarification**. Do not guess it. Record a proposed duration and obtain owner approval before implementation. Define what activity resets the inactivity clock, how expiry is enforced, and what happens if a tab is left open but inactive.

### 4.3 Test evidence versus temporary memory

Tester observations and reports are not the same thing as Emergency gameplay memory. Clearing the temporary Emergency session must not erase a report the tester has deliberately submitted to the project's reporting channel. The reporting path must preserve submitted evidence according to the reporting repository's retention policy.

## 5. Emergency availability and candidate lifecycle

Gate Pack visibility is driven by authoritative candidate availability, not by a hard-coded UI flag or the mere existence of an Emergency repository.

Expected lifecycle:

1. A candidate is prepared in the Emergency repository.
2. It passes the project's required identity, integrity, compatibility and machine-QA gates.
3. The candidate is explicitly admitted to the active tester circuit under the project's promotion/candidate rules.
4. While active, Gate Pack is available and identifies that exact candidate.
5. Testers submit observations through the supported reporting paths. Machine QA and human QA remain distinct.
6. Approved changes are processed through the NUGS workflow and the defined promotion/merge automation.
7. Once the candidate has been successfully consumed/merged into Main by the approved automation, the consumed Emergency candidate is retired/emptied for the next cycle.
8. With no active Emergency candidate, Gate Pack is absent and no Gate Pack code path is initialized or rendered.
9. Gate Pack returns only when a new candidate has passed the required admission gates and is activated.

Important safeguards:
- A merge alone is not sufficient proof that the next Emergency candidate is active.
- Do not delete the Emergency repository or its audit history when retiring a candidate.
- Preserve immutable candidate records, manifests, commit SHAs, checksums, test evidence and promotion records in the appropriate archive.
- “Empty for next candidate” means no active tester candidate; it does not mean destroy historical evidence.
- Emergency remains QA-only unless and until the separately defined owner acceptance and production release gates are satisfied.

## 6. Emergency test experience and checklist

Emergency should reproduce enough of Main's relevant experience and mechanisms for a tester to make a meaningful comparison. It must not be assumed to be a reduced toy page. At the same time, only documented candidate differences should vary.

For each candidate, provide a clear change summary and a test checklist that lets a tester evaluate, as applicable:
- whether the change is correctly applied;
- whether it is broken, incomplete or regressive;
- whether it is useful or harmful;
- whether it is pleasant, confusing, frustrating or otherwise affects experience;
- strengths, weaknesses, unexpected effects and reproducibility.

Do not force all subjective feedback into a binary PASS/FAIL. Preserve free-text observations, optional severity, scenario, expected/actual behavior, reproduction steps and evidence references. Testers may also report through the project's traditional/manual channels and different supported methods.

A candidate-specific checklist is not proof of human QA completion. The tester's submission, machine results, team triage and owner acceptance must remain separately identifiable.

## 7. NUGS traceability, learning and correction protocol

This clarification also records a prior assistant interpretation failure:

**Mistake:** I treated Gateway and the inter-pack switching mechanism as if they were the same navigation surface. I then proposed/implemented Gateway route behavior based on that conflation. That interpretation is incorrect under the owner's definition.

**Correct interpretation:** Gateway is strictly intra-pack navigation with exactly three destinations (Profile List, Home in the same pack, Launcher). Gate Pack is the distinct, conditional, explicit, two-way inter-pack transition, available only while an eligible Emergency candidate is active.

**Required corrective behavior for future work:**
1. Treat this document as a normative product contract, while checking for older owner-authored specifications and linking them as evidence.
2. Before modifying code, map each relevant UI control and route to either Gateway, Gate Pack, Identity, or ordinary in-pack navigation.
3. If a control's role is ambiguous, stop and ask one focused clarification; do not infer a fourth Gateway item or silently reuse Gateway as Gate Pack.
4. Record the incorrect assumption, affected files/commits, observed impact, correction and regression tests in a traceable decision/incident record.
5. Preserve the prior state before correction. Use a revert commit or restore only the specifically affected files from a verified known-good commit. Do not reset a shared branch or roll back unrelated work.
6. Keep the mistaken implementation and its evidence in Git history; do not erase auditability.
7. Add regression tests for the corrected contract and ensure the NUGS report-to-patch context includes this specification and correction record.
8. Do not claim that this documentation fine-tunes or changes model weights. It supplies repository-grounded instructions/context to future NUGS runs; any model integration must be described accurately.

## 8. Acceptance criteria

A release candidate implementing this contract is not accepted until all applicable checks below have evidence tied to exact commit/build identities.

### Gateway
- [ ] Exactly three destinations: Profile List, same-pack Home, Launcher.
- [ ] Identity/passport surface remains separate from Gateway destinations.
- [ ] Gateway never changes pack context.
- [ ] Pixel Art Studio Gateway obeys the same contract.
- [ ] Main and Emergency Gateway behavior is functionally consistent while routes remain pack-local.

### Gate Pack
- [ ] Visibly distinguishable from Gateway.
- [ ] Rendered only when an eligible active Emergency candidate exists.
- [ ] Not initialized or rendered when no candidate is active.
- [ ] Main → Emergency requires the defined press-and-hold and explicit confirmation.
- [ ] Emergency → Main requires the matching explicit confirmation.
- [ ] Decline/dismiss resumes the same pack and context.
- [ ] Refresh and all ordinary routes preserve the current pack.
- [ ] Stale candidate references fail closed and do not load retired Emergency content.

### Memory
- [ ] Main memory persists across refresh and pack transitions.
- [ ] Emergency test memory persists across refresh and in-pack navigation.
- [ ] Main and Emergency storage are isolated.
- [ ] Confirmed exit from Emergency clears only temporary Emergency session memory.
- [ ] Submitted reports/evidence are not deleted by session cleanup.
- [ ] Inactivity expiry is implemented only after the owner approves a precise duration and policy.

### Candidate lifecycle and reporting
- [ ] Candidate identity, manifest, commit and machine-QA evidence are visible and exact.
- [ ] Candidate-specific changes and test checklist are available.
- [ ] Reports can be submitted through the documented reporting channels.
- [ ] Human QA, machine QA, triage and owner acceptance are separate states.
- [ ] Successful promotion retires the active candidate without deleting its audit record.
- [ ] No active candidate means no Gate Pack UI, initialization or rendering.

### Verification
- [ ] Unit/contract tests for navigation and state transitions.
- [ ] Browser tests for desktop and mobile, including press-and-hold, dialog pause/resume and route persistence.
- [ ] Storage tests for refresh, isolation, cleanup and expiry.
- [ ] Candidate-available and candidate-absent builds both tested.
- [ ] Exact built dual-pack browser smoke completed against the generated artifact.
- [ ] Public deployment and production promotion remain separately gated by owner approval.

## 9. Implementation notes and unresolved decisions

The following must be inspected in existing owner-authored repository documentation before implementation:
- existing formal Gate Pack definition, visual reference and press/hold duration;
- current active-candidate registry/manifest and the authoritative signal that controls Gate Pack visibility;
- existing NUGS promotion automation and exact candidate-retirement semantics;
- existing storage keys and migration/backup behavior in Main and Emergency;
- reporting channels, retention and evidence linking;
- exact inactivity expiry duration and definition of activity.

Do not create a competing registry, duplicate candidate lifecycle, new storage scheme, or parallel reporting path until the existing architecture has been mapped.

## 10. Related project records

- Main/Emergency handoff: `docs/operations/LIVE-PACK-MAIN-EMERGENCY-TEAM-HANDOFF-2026-12-03.md`
- NUGS Human Report Agent: `docs/operations/NUGS-HUMAN-REPORT-AGENT.md`
- Human Test Report Template: `docs/operations/HUMAN-TEST-REPORT-TEMPLATE.md`
- Dual-pack builder: `scripts/build_dual_pack_site.py`
- Dual-pack manifest: `dual-pack-manifest.json`

This document should be added to the NUGS agent's repository context/allowlisted read set in a separately reviewed change. Do not broaden its patch permissions as a side effect.
