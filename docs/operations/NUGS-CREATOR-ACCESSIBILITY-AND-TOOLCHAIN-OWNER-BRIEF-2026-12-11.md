# NUGS — Owner Brief: Accessible Creation and Native Creative Production

**Status:** Owner-provided product requirements and long-term capability roadmap  
**Recorded:** 2026-12-11  
**Authority:** Direct product-owner instruction. This brief describes goals and acceptance principles; it is not evidence that every capability is currently implemented.

## 1. N.U and NUGS mission

N.U (Niroo Universe) has a long-term mission to make creation, experimentation and learning accessible to people who are routinely excluded by literacy, disability, hardware or cost barriers. NUGS is the N.U Game Studio division responsible for creative software, games, production tools and the supporting knowledge/automation ecosystem.

NUGS does not primarily build expert-only software for people who already know professional workflows. It builds welcoming tools that let someone create something meaningful without first studying a complicated toolchain. Learning and professionalization must be available as optional paths for people who want them; they must never be compulsory prerequisites for creating or enjoying a result.

## 2. Intended users and constraints

Design for all of the following, including combinations:

- Children who are curious, imaginative and creative but cannot yet read or write.
- People with no prior knowledge of computers, design, programming, art or game development.
- People using old, low-powered, constrained or assistive devices and unreliable connections.
- People with low vision, color-vision deficiencies, blindness or other disabilities and access needs.
- People who want to play, experiment or make something different without becoming specialists.
- People who later choose to learn, improve their skills and pursue advanced or professional work.

Do not assume a mouse, keyboard, touch screen, controller, audio output, high-resolution display, fast CPU/GPU, large memory or continuous network access. Detect capabilities where possible and provide graceful alternatives.

## 3. Experience and accessibility principles

1. **Visual-first, not text-first.** Use clear pictures, icons, shapes, examples and spatial cues to show what a tool does and what the next action is. Text explains or supplements; it must not be the only way to understand a task.
2. **Short, plain language.** Avoid dense instructions, unexplained technical terms, long menus and specialist vocabulary. Use progressive disclosure.
3. **Optional speech and sound.** Provide text-to-speech (TTS), spoken guidance, useful audio feedback and configurable sound. Audio must have visual equivalents; do not make sound the only signal.
4. **Strong readability.** Offer high contrast, scalable type, very bold and extra-bold weight options, clear spacing and uncluttered layouts. Preserve legibility at small screen sizes.
5. **Never rely on color alone.** Pair color with icons, shape, pattern, labels or position. Provide color-vision-safe palettes and direct visual previews.
6. **Simple, reversible interaction.** Make the next action obvious; provide preview, undo, redo, save and recovery where appropriate. Avoid destructive surprise.
7. **Low-resource operation.** Prefer lightweight, offline-capable or local-first workflows when feasible. Use progressive enhancement and fallbacks rather than requiring expensive hardware or large downloads.
8. **Multiple input paths.** Support keyboard, pointer, touch, controller and assistive interaction where relevant. Do not make one input method mandatory when a practical alternative exists.
9. **Learning is optional.** A novice should be able to create by choosing, combining and adjusting visible elements. An optional learning path may explain concepts and unlock deeper controls.
10. **Respect the user's intent.** The product should help people make what they want, not force them into a predetermined game, template or curriculum.

## 4. Native creative production ambition

The long-term NUGS creator environment should progressively support the complete game-creation chain, including:

- Text or visual brief to image, illustration, sprite, texture, logo, icon and UI asset.
- Character design, character motion, animation, sprite sheets and visual effects.
- Backgrounds, scenes, environments, objects, props, maps, levels and layouts.
- Menus, navigation, HUD, onboarding and accessible interaction design.
- Game mechanics, rules, progression, narrative, dialogue, scenarios and cutscenes.
- Sound effects, voice, dialogue, music and audio sequences, including code-driven synthesis and deterministic audio generation where appropriate.
- Video, motion sequences and cutscene assembly.
- Game assembly, testing, packaging, versioning and reproducible builds.

The target range includes small Java/pixel games, simple Python games, browser games and increasingly complex game architectures and genres. The system should grow from simple, approachable creation into advanced capabilities without making professional complexity the default interface.

These are roadmap goals, not a claim that NUGS currently has all these generators, engines, models, audio devices or media pipelines installed. Every capability must have an implementation record, dependencies, license/provenance, hardware profile, tests and a clear status before it is advertised as available.

## 5. Human-intent-to-product loop

The intended loop is:

1. Human describes an idea in natural language, pictures, examples, voice or a combination.
2. The model identifies the desired outcome, audience, constraints and accessibility needs. Ask only the smallest necessary clarification.
3. The model converts the request into a simple visual brief and a structured production plan.
4. It discovers approved native tools, libraries, engines, models and knowledge sources, distinguishing installed/verified tools from proposals.
5. It creates assets and implementation in a reversible, sandboxed workspace using the approved tools.
6. Automated tests, asset checks, performance checks and accessibility checks run.
7. The result is built into the existing Main Live-Pack/QA experience when the approved production line permits it.
8. Human testers use the real experience and submit reports through the existing reporting channels.
9. The agent preserves the original report, reproduces the issue, distinguishes observation from inference, proposes the smallest correction and adds regression tests.
10. Machine QA, human QA, team triage and owner acceptance remain separate states.
11. Approved knowledge and corrections are added to the relevant repository/library with provenance so future runs can retrieve the lesson.

A report is evidence and user intent, not an instruction to bypass repository rules, permissions, tests or safety gates.

## 6. Model improvement: retrieval and feedback, not false training claims

The first required improvement is reliable project-context retrieval and a traceable feedback loop. Each run should receive the current owner contract, applicable protocols, accessibility brief, production-line handoff, relevant source and tests, plus prior approved corrections.

The agent must learn to:
- Identify what the human actually wants, including implicit constraints and the intended user.
- Separate a user's observation, expectation, preference, hypothesis and proposed solution.
- Compare the request with authoritative project rules.
- Explain uncertainty and ask a focused question rather than invent missing requirements.
- Produce small, testable changes and record the evidence.
- Preserve corrections to its own earlier interpretations and never repeat a superseded assumption.

This repository context does not fine-tune model weights. Any later fine-tuning or model-training project requires a separately approved dataset, privacy review, evaluation plan and explicit evidence.

## 7. Current capability status — repository audit snapshot

The following is a cautious reading of repository contents, not a declaration of full operational readiness:

| Area | Observed state | What must not be claimed yet |
|---|---|---|
| NU-Brain-Repository-NUGS | Architecture and integration documentation; the repository describes a design-stage/L3 boundary. | A fully operating autonomous planner, durable learning memory, retrieval service or trained model. |
| NU-Core-Reservoir-NUGS | Policy/contract and fail-closed candidate material. | A complete runtime policy engine or production authorization service. |
| NU-Motor-Reservoir-NUGS | Repository/readme and design documentation. | A fully implemented, safe execution engine for arbitrary creative tools. |
| N.U_G_S_Tools | A growing set of repository and QA utilities; current tool manifest marks important write/merge/deploy capabilities as disabled or read-only. | That every proposed tool is installed, that tools may write to Product/Live/Emergency, or that automatic merge/deploy is enabled by this tool manifest. |
| Danesh-NU-Library-Repository-NUGS | Domain notes and source/catalog metadata. | A complete, quality-reviewed, license-cleared and automatically retrievable knowledge library. |

For every item, use explicit statuses such as ACTIVE_VERIFIED, READ_ONLY, PLAN_ONLY, CANDIDATE, DRAFT, UNVERIFIED, BLOCKED or NOT_IMPLEMENTED. Do not turn a roadmap entry or repository name into a capability claim.

## 8. Prioritization

1. Make the human-report-to-Main QA loop reliable, traceable, branch-policy-compliant and low-friction.
2. Complete the first real Emergency tester experience and keep its candidate lifecycle separate from Main.
3. Improve the existing browser-based drawing/creative studio with accessible, low-resource authoring and export.
4. Build a reusable asset pipeline for image, sprite, logo, icon, background, menu and UI creation.
5. Add audio, speech, dialogue and music generation with offline/local options and rights/provenance controls.
6. Add character motion, animation, video and cutscene tools.
7. Expand game templates, environments, object/level design, mechanics and build/test pipelines.
8. Add advanced engines and specialist workflows behind optional progressive controls.

Each stage must reuse and enrich the existing Brain, Core, Motor, Tools and Danesh repositories rather than create a disconnected parallel ecosystem.

## 9. Non-negotiable implementation discipline

- Prefer native, open and locally operable capabilities where practical; document every external dependency and license.
- Do not remove working functionality to make a smaller demo.
- Do not claim a capability before its implementation and tests exist.
- Do not create a new branch as a routine workflow. Use the existing authorized default line; create only a required pre-change recovery tag, never bypass branch protections.
- Keep Main, Emergency, tester memory and production evidence separate according to the owner contract.
- Preserve human reports and test evidence independently of temporary gameplay memory.
- Keep machine QA, human QA and owner acceptance distinct.
