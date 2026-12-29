# Technology Guides (Optional Extensions)

Technology guides explain **how** to satisfy core standards in a specific language, framework, or database.

## Core Contract

1. **Optional by design:** The `engineering-standards` core does not depend on any file in `technologies/`. A project using any language or stack (e.g., Elixir, Go, Kotlin, Zig, Rust, Python) works out of the box without needing an official guide here.
2. **One-way dependency:** Guides in `technologies/` may reference standard IDs from `standards/`. Core standards in `standards/` must **never** reference `technologies/`.
3. **Declarative discovery:** Adding a new technology guide requires only adding a Markdown file here—never modifying `tooling/` or core standards.

## Format

```markdown
---
id: TECH-EXAMPLE-001
title: Example Technology Guide
technology: example-lang
status: active
implements:
  - UNI-002
  - ENG-API-001
summary: Practical guidance for applying core standards in ExampleLang.
---

## Implementation Notes
...
```
