# ADR 0001: Modular, Technology-Agnostic Standards Architecture

- **Status:** Accepted
- **Date:** 2026-12-29

## Context

Software projects often accumulate monolithic instruction files (such as `AGENTS.md`) that mix universal engineering discipline, reusable architectural patterns, stack-specific conventions, and project-specific domain rules. Copying those files across repositories causes drift, contradictions, and unnecessary stack coupling.

## Decision

1. **Separate knowledge from composition, project configuration, and distribution:**
   - `standards/` holds canonical, technology-agnostic Markdown standards with YAML frontmatter.
   - `profiles/` holds optional declarative YAML recipes that reference standard IDs and capabilities without duplicating prose.
   - `technologies/` holds optional implementation guides that reference standards; the core never depends on `technologies/`.
   - Consumer repositories declare their own manifest (`standards.yaml`) and local rules (`project-rules.md`), which remain under project control.
   - `tooling/` validates metadata integrity and renders deterministic local outputs for AI agents.

2. **Represent capabilities as declarative tags:**
   - Capabilities (`api`, `authentication`, `payments`, `database`, `async-jobs`, `web-ui`, etc.) are declared in standard metadata and requested by projects, avoiding an extra layer of boilerplate files.

3. **Hybrid local distribution for AI agents:**
   - Rendering generates compact entrypoints (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) containing Level-1 summaries, project-specific rules reference, and a selective-loading map pointing to deterministic copies of selected standards in `.engineering-standards/`.
   - This avoids huge monolithic prompt files and works reliably offline or inside restricted sandboxes.

4. **Explicit YAGNI boundaries for v0.1:**
   - Defer project scaffolding templates (`templates/`), complex multi-level inheritance engines, and remote package publishing until validated across multiple real projects.

## Consequences

- Adding a new language, framework, or database requires zero changes to the core catalog or CLI.
- Updating a standard updates every consumer predictably on their next intentional render.
- Tooling stays small (Python 3 + PyYAML) and easy to audit and test.
