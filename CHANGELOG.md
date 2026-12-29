# Changelog

All notable changes to the `engineering-standards` catalog are documented in this file.

This catalog follows [Semantic Versioning](https://semver.org/):
- **MAJOR:** Breaking changes to required standards, removal/renaming of active standard IDs, or incompatible manifest schema changes.
- **MINOR:** New standards, capabilities, profiles, optional technology guides, or backward-compatible tooling enhancements.
- **PATCH:** Clarifications, typo fixes, verification improvements, and bug fixes that do not alter normativity or semantics.

## [0.1.0] - 2026-12-29

### Added
- Initial technology-agnostic core catalog (`standards/universal/`, `standards/engineering/`, `standards/architecture/`).
- Optional profiles and technology guide contracts (`profiles/`, `technologies/`).
- Lightweight Python CLI (`tooling/`) for catalog validation and deterministic hybrid rendering (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md` + `.engineering-standards/`).
- Extensibility and consumption examples (`examples/unknown-tech-project/`, `examples/fullstack-project/`).
- Automated test suite (`tests/`).
