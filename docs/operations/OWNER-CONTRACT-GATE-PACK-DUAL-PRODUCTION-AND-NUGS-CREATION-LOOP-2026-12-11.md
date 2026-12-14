# SUPERSEDED OWNER POLICY — 2026-12-14

> This document is retained only as historical context. Any earlier instructions about a public Gate Pack, dual-pack production, Pack Switcher, Emergency candidate selection, a second Pages route, or parallel runtime are superseded and must not be executed.
>
> Current authority: `NUGS-SINGLE-LIVE-PACK-POLICY-fa.md` and `AGENTS.md`.
>
> Only `mobinabinshun-beep/Live-Pack@main` is an active runtime and the only public demo. Emergency is a temporary inactive slot with an empty working tree. Do not develop, deploy, link, expose, or select it. No third pack, no parallel branch, and no new PR.
>
> Human QA may be requested only after the public runtime identity matches the exact Main artifact that passed Machine QA. Machine QA is not Human QA.

---

# Owner clarification — Gateway, Gate Pack, dual production lines and NUGS creation loop

- Record ID: NUGS-OWNER-CLARIFICATION-2026-12-11-GATE-PACK-AND-CREATION-LOOP
- Date: 2026-12-11
- Status: OWNER-DIRECTED PRODUCT CONTRACT / IMPLEMENTATION REQUIRED
- Authority: Direct product-owner clarification in the project conversation.
- Change class: DOC-ONLY clarification; this record does not claim runtime implementation or deployment.

## 1. Operating constraints

- Follow `AGENTS.md`, `CHANGE-AND-DEMO-PROTOCOL.md`, and the canonical four execution-governance protocols.
- Do not create a new branch for this work. Use the existing authorized project working line and the repository's actual default branch unless an existing explicit project rule names another authorized line.
- Preserve the running public demo as a decomposed, versioned Runtime Baseline Snapshot before the first runtime write. Separately verify PRE-CHANGE and PRE-RELEASE recovery checkpoints as required. Never claim these are complete without evidence.
- Keep moving through independent, authorized work. Record a narrowly scoped BLOCKED item only when a specific safety, permission, lock, missing artifact or technical dependency prevents that item; do not turn it into a project-wide stop.
- Human acceptance remains the owner's authority. Machine PASS is evidence only for the checks run.

## 2. Exact Gateway contract

Gateway is an intra-pack navigation control. It has exactly three destinations:
1. **Profile** — the current user's profile page.
2. **List / Menu** — the list or menu belonging to the current experience.
3. **Home** — the home page belonging to the currently active pack.

Gateway is never displayed on the Home page. It must not be used to switch between packs. The Gateway in Pixel Art Studio must implement the same contract and route within the currently active pack.

The Identity / pack-passport header is a separate identity surface, not a Gateway destination. Launcher is not a Gateway destination. Do not retain earlier assistant-authored interpretations that substituted Launcher or Settings for Profile, or Menu Options for the owner-defined List/Menu.

Gateway and its three options must only be mounted in the applicable in-pack views defined by the current owner-authorized product specifications. Do not widen its mount scope to Home.

## 3. Exact Gate Pack contract and distinction

Gate Pack is the inter-pack transition control. It is not Gateway, not a Gateway option, and not a duplicate Gateway menu.

The first and clearest distinction is placement:
- **Gateway:** never appears on Home.
- **Gate Pack:** appears only on Home, and nowhere else.

Gate Pack exists only while a valid Emergency candidate has been admitted to the active tester circuit. When no eligible active Emergency candidate exists, Gate Pack must not be rendered, initialized, or executable. Do not infer availability merely from the existence of the Emergency repository or stale local state.

Gate Pack should use a related visual language to Gateway but remain visibly and behaviorally distinct. On Home, the tester can continue Main without selecting it. Activating Gate Pack follows the owner-defined hold gesture, neutralizes the background and pauses/stops underlying rendering, then presents a translucent decision surface in English:

- Main → Emergency: **“Do you want to test the Emergency Pack?”**
- Emergency → Main: **“Do you want to return to the Live Pack?”**

Only explicit confirmation changes the pack. Declining/dismissing resumes the same pack and context. Refresh, Gateway, Browser Back/Forward and ordinary in-pack navigation preserve the selected pack. No ordinary Gateway destination changes pack.

## 4. Tester experience and state

### Main
- Main is the default experience at the canonical tester entry URL.
- Main's local user/game memory persists through refresh, all in-pack navigation, and trips into and out of Emergency.
- Gate Pack does not overwrite or clear Main memory.

### Emergency
- Emergency is a focused candidate-testing experience, not a parallel long-term product or replacement for Main.
- It should reproduce the relevant Main experience and mechanisms sufficiently for meaningful comparison, with candidate differences identified from the exact candidate manifest/change list.
- Candidate-specific checklists and reporting must allow testers to record whether changes are correct, broken, incomplete, regressive, useful/harmful, pleasant/frustrating, unexpected, and reproducible. Do not reduce qualitative human feedback to a binary result.
- Emergency test memory is separate, temporary, and pack-scoped. It persists across refresh and ordinary Emergency navigation during the active test session.
- Confirmed exit through Gate Pack clears the temporary Emergency session memory immediately. Main memory and already-submitted reports/evidence must not be cleared.
- Emergency temporary memory also expires after inactivity. The exact duration and definition of activity must be recovered from existing owner documentation if already defined; otherwise record as an explicit unresolved decision and do not invent a value.

## 5. Candidate lifecycle

1. Emergency candidate is prepared and identified by exact commit, manifest and checksums.
2. It passes required integrity, compatibility and machine-QA gates.
3. The existing NUGS candidate-admission/promotion process activates it for testers.
4. Gate Pack appears on Home only while that active candidate exists.
5. Human reports remain linked to the exact candidate identity.
6. Approved changes flow through the existing NUGS automation and the two authorized production lines.
7. After approved integration/consumption into Main, retire the active candidate from tester availability and preserve its complete audit history, manifest, commit, test evidence and reports.
8. No active candidate means no Gate Pack code path is initialized or rendered.
9. Gate Pack reappears only when the next candidate is admitted.

“Empty for the next candidate” means no active tester candidate; it never means deleting repository history or test evidence.

## 6. NUGS human-input → creation → Main → QA loop

NUGS must increasingly convert human intent into usable, testable products rather than merely explaining how a person might build them.

Expected loop:
1. Human input may be a request for a drawing game, a Photoshop-like creative tool, a game mechanic, an accessibility improvement, or another production need.
2. Preserve the raw input and its source; distinguish it from model interpretation and assumptions.
3. The model analyzes intent, user capability/context, desired outcome, constraints and acceptance criteria. If material ambiguity remains, ask the smallest necessary clarification; otherwise proceed with reversible, scoped work.
4. The model maps requirements to existing NUGS brains, cores, motors, tools, libraries, knowledge stores, templates and automation. Reuse → extend → integrate before creating parallel infrastructure.
5. The model creates/updates the product in the authorized Main production line, with source, tests, assets, documentation, build identity and recovery evidence.
6. Automated tests and analysis run; failures produce actionable evidence and scoped corrections.
7. A QA candidate is placed in the Live/Main tester experience through the existing approved pipeline.
8. Human testers experience the actual product, submit reports through existing reporting channels, and explicitly accept/reject the exact candidate.
9. The report agent learns project-specific context by retrieving the relevant owner contracts, report history, product source and previous correction records each run; it must record its interpretation and link it to resulting patches/tests.
10. Approved results proceed through the existing two production lines and candidate lifecycle. Human acceptance and production promotion remain distinct.

This is repository-grounded model context/agent workflow, not a claim that model weights have been fine-tuned. Do not expose credentials or private tester data to the model.

## 7. N.U mission and accessibility/product philosophy

NUGS operates under N.U. Long-term product direction includes tools that enable creative children with little or no literacy, computing or infrastructure background; users with weak devices; disabled users; low-vision users; color-vision differences and other accessibility needs.

Design principles:
- Build for exploration, making and learning, not only for trained specialists.
- Complexity should be optional and progressively discoverable. A beginner should be able to create without learning specialist terminology or navigating expert-only workflows.
- Prefer clear, decisive visual instructions, icons, examples and guided paths over dense text, especially for children and non-readers.
- Provide text-to-speech and audio guidance where useful.
- Support adjustable contrast, very bold/heavy typography, larger text, readable spacing and color-vision-safe cues; never communicate state by color alone.
- Provide visual alternatives to long textual explanations and make controls discoverable and forgiving.
- Low-spec devices and constrained connectivity are first-class constraints. Favor local/offline-capable, lightweight and resilient workflows where feasible.
- Expert capability may exist underneath, but must not burden or confuse the beginner-facing experience. Learning can lead to advanced use and professional skill; professional knowledge must not be a prerequisite for first creation.
- Users may simply want to make something different for fun. Do not assume every user wants a course, credential, or professional workflow.

## 8. Long-term native production capability

The strategic direction is to enrich NUGS-owned brains, cores, motors, tools, libraries and knowledge so the studio can produce and operate as much of its creative pipeline as practical without unnecessary dependence on commercial hosted products or vendor lock-in.

Capability roadmap to inventory and build incrementally:
- text-to-image and visual asset generation;
- logos, app icons, UI icons, backgrounds, menus, layouts and visual identity;
- characters, animation, motion, sprites, objects, environments and scene composition;
- audio, voice, dialogue, sound effects and code-driven/programmable sound;
- music and audio production with clear rights/provenance;
- video, cutscenes and motion sequences;
- game design, mechanics, level/space design, balancing and interaction;
- JavaScript/pixel games, Python games and progression toward complex genres and professional-grade authoring tools;
- accessible export, preview, testing, packaging and distribution workflows.

This is a strategic capability roadmap, not a claim that all capabilities currently exist. For every capability, inventory current local assets/tools/dependencies, licensing, hardware requirements, offline constraints, quality gaps and next smallest useful implementation. Prefer reusable NUGS-native interfaces and modular components. Do not introduce expensive services or new dependencies without an explicit cost/security/availability assessment.

## 9. Model correction and traceability requirements

When a human corrects the model's interpretation:
- retain the original human input verbatim where permitted;
- record the model's previous interpretation and the exact error;
- record the owner's correction as the controlling requirement;
- identify affected decisions, files, commits, candidate builds and tester reports;
- record whether the earlier implementation was deployed or tested;
- preserve a verified recovery checkpoint and restore only the affected scope when recovery is necessary;
- add regression tests and update the agent's retrieved context/allowlist through the governed process;
- never silently erase the prior interpretation or claim the model was fine-tuned.

The known error corrected by this record: earlier assistant work conflated Gateway with Gate Pack, used an incorrect Gateway destination set, and treated a Launcher/hub routing adjustment as if it addressed inter-pack switching. Correct contract is recorded in Sections 2–3.

## 10. Implementation and acceptance backlog

- [ ] Read the canonical project rules and existing owner-authored Gateway/Gate Pack specifications; preserve their history and resolve conflicts using the latest explicit owner clarification.
- [ ] Inspect Product Source, Main Live-Pack, Emergency Live-Pack and the existing dual-pack manifest/build/promotion workflow.
- [ ] Confirm the two existing production lines, their ownership, inputs/outputs, promotion direction and automation; do not invent or replace them.
- [ ] Inventory current Gateway mount points and exact Profile / List-Menu / Home routes, including Pixel Art Studio.
- [ ] Verify Gateway is absent from Home and Gate Pack is absent from all non-Home pages.
- [ ] Implement Gate Pack only against the authoritative active-candidate signal.
- [ ] Verify explicit two-way confirmation, render pause/resume, refresh persistence and pack-local navigation.
- [ ] Verify Main persistent memory and Emergency temporary isolated memory, cleanup and expiry.
- [ ] Provide candidate change summary and a usable human checklist/report flow.
- [ ] Audit NUGS brains/cores/motors/tools/libraries/knowledge for existing creative-production capability and missing prerequisites.
- [ ] Expand the report-to-patch agent's grounded context and safe automation in line with existing governance; do not silently widen its patch permissions.
- [ ] Deliver the first Emergency candidate to the public tester URL as QA-only after baseline snapshot, machine PASS and verified candidate backup; verify the exact live build.
- [ ] Keep owner human QA, acceptance and production promotion explicit and separate.

## 11. Evidence and unresolved decisions

This document records the owner's requirements. It does not assert that runtime code, storage, candidate activation, two-line automation, model context or public deployment already satisfy them.

Resolve by repository evidence:
- exact names and contracts of production line 1 and production line 2;
- authoritative Emergency candidate activation signal and candidate retirement action;
- existing Gate Pack visual asset, hold duration and accessibility alternatives;
- exact Emergency inactivity-expiry duration and activity definition;
- exact storage keys and session/report separation;
- existing creative production capabilities and local tool/dependency inventory.

Where evidence exists, cite its exact file/commit/workflow. Where it does not, mark UNKNOWN and continue independent work without fabricating a contract.


## 11. Owner UI clarification — Gate Pack is a text-free portal (2026-12-11)

The owner's later direct clarification further specifies the Gate Pack presentation:

- The Gate Pack affordance on Home is a **portal-like visual control with no visible words, label, caption, or option list**. Its visual language may relate to Gateway, but it must remain unmistakably distinct from Gateway.
- The Gate Pack is activated by the owner-defined press-and-hold interaction, using the same general hold/dwell interaction family as Gateway while remaining a separate component and state machine.
- On successful hold, the experience behind it is neutralized and rendering is paused/stopped. A translucent floating notice/dialog appears and carries the explanatory text and question. Do not place the question or textual choices on the portal itself.
- The notice asks in English:
  - Main → Emergency: **“Do you want to test the Emergency Pack?”**
  - Emergency → Main: **“Do you want to return to the Live Pack?”**
- The notice surface provides a clear, accessible way to confirm or decline. Declining closes the notice and resumes the same pack/context. Confirming performs the explicit pack transition.
- No text-free portal is rendered, initialized, or executable unless the authoritative registry confirms an eligible active Emergency candidate. The same candidate identity, integrity and machine-QA checks remain mandatory.
- The visual portal is placed only on Home. Gateway remains absent from Home and retains only Profile, List/Menu and same-pack Home as its three destinations in applicable in-pack views.
- This is a presentation clarification, not permission to change Gateway's locked pause/controller semantics, candidate lifecycle, storage isolation, 24-hour Emergency inactivity TTL, reporting retention or promotion rules.

### UI acceptance checks
- [ ] Home shows a text-free portal, not a labelled button or menu.
- [ ] Portal is absent when no eligible Emergency candidate is active.
- [ ] Hold gesture opens the neutralized, paused notice surface.
- [ ] No pack choice is shown as a Gateway destination or as text printed on the portal.
- [ ] Notice contains the correct direction-specific English question and explicit confirm/decline actions.
- [ ] Decline restores the exact same pack and context.
- [ ] Confirm changes pack only after the user explicitly confirms.
- [ ] Refresh, Gateway, browser history and in-pack navigation do not switch packs.
