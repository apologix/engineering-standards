# Engineering Standards

A modular, versioned, technology-agnostic catalog of software engineering standards with explicit project composition and reproducible instruction generation for AI coding agents (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`).

Designed to keep the **universal core** stack-agnostic while letting you lock in your personal workflow and UI conventions (`personal-default` and `personal-ui` profiles) across projects with zero copy-pasting.

## Core Design Principles

1. **Technology-agnostic universal core:** `standards/universal/` does not assume any language, framework, database, cloud provider, or AI agent.
2. **Optional profiles and technology guides:** Any project can consume the universal baseline directly and declare any stack (even one without an official guide) without modifying the core.
3. **Personal defaults without polluting the core:** Opinionated workflow rules (Ponytail, Context7, MCP hygiene) and UI authority rules (UIArc → shadcn/ui → custom) live in opt-in standards (`ENG-TOOL-001`, `ENG-UI-001`) and ready-to-use profiles (`personal-default`, `personal-ui`).
4. **Single source of truth:** Each standard exists once in `standards/`. Profiles and consumer manifests only reference standard IDs and capabilities.
5. **Selective loading for agents:** Generated agent entrypoints stay compact and link to deterministic local copies of only the selected standards inside `.engineering-standards/`.
6. **Project authority preserved:** Project-specific decisions live in `project-rules.md` inside the consumer repository and are never overwritten by the generator.

## Repository Layout

```text
engineering-standards/
├── VERSION                      # Catalog SemVer version
├── CHANGELOG.md                 # Release history
├── docs/adr/                    # Architecture Decision Records
├── standards/
│   ├── universal/               # Stack-agnostic baseline (UNI-001..UNI-007)
│   ├── engineering/             # Specialized standards (security, API, data, payments, UX, UIArc, AI workflow)
│   └── architecture/            # Optional architectural patterns (outbox, interfaces, cache)
├── technologies/                # Optional implementation guides (never required by the core)
├── profiles/                    # Optional declarative presets (api-backend, personal-default, personal-ui)
├── tooling/                     # Lightweight Python CLI (validate & render)
├── examples/                    # Consumer project examples for validation
└── tests/                       # Automated verification suite
```

## How to Reproduce & Use in Any Project

### 1. Prerequisites

- **Python 3.11+**
- **PyYAML** (`pip install pyyaml` or `pip install -e .`)

Clone this repository locally:

```bash
git clone git@github.com:apologix/engineering-standards.git
cd engineering-standards
```

Verify the catalog and automated tests:

```bash
python3 -m tooling validate
python3 -m unittest discover -s tests -v
```

### 2. Optional Tools, MCPs & Skills (for `personal-default` & `personal-ui`)

If you adopt `personal-default` (`ENG-TOOL-001`) or `personal-ui` (`ENG-UI-001`), configure the corresponding MCPs/Skills in your AI agent environment (Antigravity, Claude Code, Codex, Gemini CLI, OpenCode, etc.):

- **Ponytail skills:** `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt` (minimal-change discipline and quality review).
- **Context7 MCP:** `resolve-library-id` + `query-docs` (live official docs lookup for frameworks and libraries).
- **UIArc MCP & Arc skills:** `uiarc` MCP (`search_components`, `list_components`, `get_component`, `get_install_command`) and `.agents/skills/arc/` (`https://uiarc.dev/docs/ai`).
- **shadcn/ui MCP (fallback only):** `https://ui.shadcn.com/docs/mcp` and `https://ui.shadcn.com/docs/skills`.

> **Note for collaborators:** If you do not use UIArc or Ponytail, simply omit `personal-default` and `personal-ui` from your project's `standards.yaml`—the universal core and architectural standards work independently of these tools.

### 3. Configure a Consumer Project

In your target project repository (e.g. `~/projects/my-app`), create two small files:

1. **`standards.yaml`** — declares your stack, profiles, capabilities, and target AI agents:

```yaml
project:
  name: my-app
  description: Short description of the project.

catalog_version: 0.1.0
include_universal: true

profiles:
  - personal-default   # Ponytail + Context7 + MCP hygiene (ENG-TOOL-001)
  - personal-ui        # UIArc -> shadcn/ui -> custom + error views (ENG-UI-001, ENG-UX-001)
  - api-backend        # Uniform API errors & request traceability (ENG-API-001)

capabilities:
  - authentication
  - database

technologies:
  - name: typescript
    framework: react
  - name: go
    framework: chi

project_rules: project-rules.md

agents:
  - agents             # Generates AGENTS.md
  - claude             # Generates CLAUDE.md
  - gemini             # Generates GEMINI.md
```

2. **`project-rules.md`** — your project's domain and architecture decisions (never overwritten by the generator).

### 4. Generate Reproducible Agent Instructions

From the `engineering-standards` directory, run:

```bash
python3 -m tooling render /path/to/my-app/standards.yaml --output /path/to/my-app
```

This deterministically generates inside `/path/to/my-app`:
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` (compact Level-1 summaries + selective-loading map + link to `project-rules.md`).
- `.engineering-standards/standards/*.md` (local offline/sandbox-safe copies of **only** the selected standards).

Re-running the same command with the same catalog version and manifest produces byte-for-byte identical files.

### 5. Try the Included Examples

```bash
# Minimal project with a stack that has no official guide (Elixir/Phoenix + SQLite)
python3 -m tooling render examples/unknown-tech-project/standards.yaml --output /tmp/demo-unknown

# Fullstack project with profiles, capabilities, and a documented exclusion
python3 -m tooling render examples/fullstack-project/standards.yaml --output /tmp/demo-fullstack
```
