# Engineering Standards

A modular, versioned, technology-agnostic catalog of software engineering standards with explicit project composition and reproducible instruction generation for AI coding agents.

## Core Design Principles

1. **Technology-agnostic core:** Standards in `standards/` do not assume any language, framework, database, cloud provider, or AI agent.
2. **Optional profiles and technology guides:** A project can consume the universal baseline directly and declare any technology (even one without an official guide) without modifying the core.
3. **Single source of truth:** Each standard exists once in `standards/`. Profiles and consumer manifests only reference standard IDs and capabilities.
4. **Selective loading for agents:** Generated agent entrypoints (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) stay compact and link to deterministic local copies of only the selected standards in `.engineering-standards/`.
5. **Project authority preserved:** Project-specific decisions live in the consumer repository and are never overwritten by the generator.

## Repository Layout

```text
engineering-standards/
├── VERSION                      # Catalog SemVer version
├── CHANGELOG.md                 # Release history
├── docs/adr/                    # Architecture Decision Records
├── standards/
│   ├── universal/               # Baseline standards applicable to any repository (UNI-xxx)
│   ├── engineering/             # Specialized engineering standards (ENG-xxx)
│   └── architecture/            # Optional architectural patterns (ARC-xxx)
├── technologies/                # Optional implementation guides (never required by the core)
├── profiles/                    # Optional declarative recipes referencing standard IDs
├── tooling/                     # Lightweight Python CLI (validate & render)
├── examples/                    # Consumer project examples for validation
└── tests/                       # Automated verification suite
```

## Quick Start

Validate the catalog:

```bash
python3 -m tooling validate
```

Render instructions for a project manifest:

```bash
python3 -m tooling render examples/unknown-tech-project/standards.yaml --output /tmp/demo-out
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```
