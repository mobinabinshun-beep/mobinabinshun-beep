# MAYA_NUGS Temporary Multi-Repository Chat Runtime

- Status: TEMPORARY DEVELOPMENT SPACE
- Date: 2026-12-26
- Branch: `temp/maya-multirepo-chat-lab-2026-12-26`
- Purpose: reserve a reversible runtime workspace while the repository is a candidate for later restructuring/deletion.
- This is not a production release and does not change the default branch.

## What was added
- `maya-chat/index.html`: single-page Persian RTL chat shell.
- This UI deliberately does not fabricate MAYA answers. It only sends messages when an explicitly configured gateway endpoint exists.
- Optional endpoint: query parameter `?endpoint=https://...` or browser localStorage key `maya_api_endpoint`.
- Request: POST JSON `{ message, agent, conversation_id, source }`.
- Expected response: JSON with a text field `reply`, `answer`, or `message`; optional `conversation_id`.

## Current verified state
- The default branch points to an empty Git tree (commit `cf190c9...`).
- The temporary branch is based on preserved commit `6521b63...` (tree `634dcb9...`) so prior runtime assets are retained in this isolated workspace.
- No live MAYA/NU-Brain gateway endpoint has been identified or verified in this change.
- Therefore the page is a runnable UI shell, NOT a working connection to the multi-repository brain.

## Required next integration
Implement/identify a secured gateway that routes through the shared registry to NU-Brain, knowledge, memory/cases/archive, NUGS Map, agents, AI collaborators, and tools. Do not expose provider API keys in browser code. Add auth, permission scopes, provenance, audit events, and human approval for writes.

## Reversibility
Delete this temporary branch or close its PR to discard the workspace. Do not merge into the default branch until owner review and live end-to-end tests pass.
