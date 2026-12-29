# Changelog

All notable changes to the `engineering-standards` catalog are documented in this file.

This catalog follows [Semantic Versioning](https://semver.org/):
- **MAJOR:** Breaking changes to required standards, removal/renaming of active standard IDs, or incompatible manifest schema changes.
- **MINOR:** New standards, capabilities, profiles, optional technology guides, or backward-compatible tooling enhancements.
- **PATCH:** Clarifications, typo fixes, verification improvements, and bug fixes that do not alter normativity or semantics.

## [0.1.0] - 2026-12-29

### Added
- Initial technology-agnostic core catalog (`standards/universal/`, `standards/engineering/`, `standards/architecture/`).
- Security standards covering authn/authz separation (`ENG-SEC-001`), input validation & path traversal prevention (`ENG-SEC-002`), safe file uploads (`ENG-SEC-003`), HTTP hardening & security event auditing (`ENG-SEC-004`), and PII/TLS data privacy (`ENG-SEC-005`), plus `security-baseline` profile.
- Testing (`ENG-TEST-001`), idempotency & concurrency (`ENG-API-002`), and environment/ops (`ENG-OPS-001`) standards.
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) and Apache License 2.0 (`LICENSE`).
- Opt-in personal workflow (`ENG-TOOL-001`: Ponytail, Context7, MCP hygiene) and UI authority (`ENG-UI-001`: UIArc → shadcn/ui → custom) standards with `personal-default` and `personal-ui` profiles.
- Optional profiles and technology guide contracts (`profiles/`, `technologies/`).
- Lightweight Python CLI (`tooling/`) for catalog validation and deterministic hybrid rendering (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md` + `.engineering-standards/`).
- Extensibility and consumption examples (`examples/unknown-tech-project/`, `examples/fullstack-project/`).
- Automated test suite (`tests/`).
