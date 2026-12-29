---
id: ENG-TOOL-001
title: AI Agent Workflow, Ponytail Discipline, Context7, and MCP Hygiene
category: engineering
status: active
normativity: required
scope: AI-assisted development sessions using MCP servers and agent skills
applies_when: When working with AI coding agents that support MCP tools and skills
capabilities:
  - ai-workflow
depends_on:
  - UNI-001
  - UNI-002
  - UNI-004
  - UNI-007
conflicts_with: []
summary: Apply Ponytail minimal-change/review discipline, query Context7 before using external library APIs, and verify active MCPs before invoking tools.
---

## Rule

AI-assisted development sessions adopting this workflow standard must enforce three practices:

1. **Ponytail discipline (before and after coding):** Apply `ponytail` principles (smallest complete change, zero over-engineering) before writing code. After non-trivial changes or before merging, run `ponytail-review` / `ponytail-audit` and track deferred shortcuts with `ponytail-debt` when applicable.
2. **Context7 for external APIs:** Before writing code against external libraries, frameworks, SDKs, or CLIs when uncertain of the installed version's API, use Context7 (`resolve-library-id` followed by `query-docs`) rather than guessing methods, parameters, or configuration keys.
3. **MCP and environment hygiene:** Verify which MCP servers and skills are actually connected in the current session before invoking them (distinguishing active tools from reference docs). Never enable unrelated or disabled MCP servers (e.g., 3D/game-engine MCPs in a web/backend repo), and never modify global configuration outside the active workspace without explicit justification.

## Rationale

AI agents frequently over-engineer solutions, hallucinate outdated library APIs, or attempt to call unavailable tools. Combining Ponytail, Context7, and explicit MCP verification keeps changes lean, accurate, and grounded in the real session environment.

## Guidance

- **Before implementing:** Confirm real dependency versions, active MCP servers, and available skills in the session.
- **During implementation:** Query Context7 scoped to one library concept per call; prefer the simplest change that fully solves the task.
- **Before closing a task:** Run relevant automated tests plus `ponytail-review` (for focused diffs) or `ponytail-audit` (for broader structural changes).

## Verification

- Confirm no fabricated library APIs or undocumented flags appear in the diff.
- Confirm tests pass and a quality review (`ponytail-review` / `ponytail-audit`) was performed for non-trivial changes.
- Confirm no unrelated MCPs or global workspace-external settings were altered.

## Exceptions

- Offline or restricted environments where Context7 or specific skills are unavailable (explicitly note the limitation and verify against local installed types/docs instead).
