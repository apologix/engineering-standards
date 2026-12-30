# Engineering Standards

A modular, versioned, technology-agnostic catalog of software engineering standards with explicit project composition and reproducible instruction generation for AI coding agents (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`).

## Why This Exists & Benefits

When building multiple projects with AI coding agents (Antigravity, Claude Code, Codex, Gemini CLI, OpenCode), teams often copy-paste giant `AGENTS.md` files that mix universal engineering discipline with outdated stack details from previous repositories.

`engineering-standards` solves this by:

- **Eliminating copy-paste drift:** Maintain each rule once in `standards/` and regenerate agent instructions cleanly in any repository.
- **Preventing "vibecoding" and AI hallucinations:** Enforces inspecting the repo first, checking official docs (Context7), minimal-change discipline (Ponytail), and verifying with tests before claiming completion.
- **Security by default:** Built-in opt-in standards for authn/authz separation, strict input validation, path traversal & injection prevention, safe file uploads (magic bytes + size limits), defensive HTTP headers, progressive CSP, dedicated error pages (`404`, `403`, `429`, `500`), and security event auditing.
- **Zero stack lock-in:** The universal core does not assume any language, framework, database, or provider. Unknown stacks work out of the box without touching the core.
- **Selective context loading:** Generates compact entrypoints (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) pointing to deterministic local copies of **only** the selected standards in `.engineering-standards/`.
- **Preserving project authority:** Project-specific domain rules live in `project-rules.md` inside each consumer repo and are never overwritten.

## Standards Catalog (v0.1.0)

### 1. Universal Standards (`standards/universal/`) — apply to any repository
| ID | Title | Summary |
| --- | --- | --- |
| `UNI-001` | Inspect Before Modifying | Inspect existing code, versions, and git/environment state before changing anything. |
| `UNI-002` | Verify APIs and Documentation | Consult official docs; never invent methods, endpoints, flags, or parameters. |
| `UNI-003` | Security by Default & Secret Hygiene | Never commit/log secrets; validate untrusted inputs and fail closed. |
| `UNI-004` | Explicit Boundaries & Minimal Change | Separate responsibilities, prefer the smallest complete fix, avoid speculative abstractions. |
| `UNI-005` | Safe & Non-Destructive Changes | Never overwrite unrelated files or run destructive drops/deletes without authorization. |
| `UNI-006` | Dependency Discipline | Justify new dependencies, avoid duplicates, prefer standard/mature libraries. |
| `UNI-007` | Verification Before Completion | Run tests/checks and confirm real output before claiming work is done. |

### 2. Specialized Engineering Standards (`standards/engineering/`) — opt-in by capability or profile
| ID | Capabilities | Focus |
| --- | --- | --- |
| `ENG-SEC-001` | `authentication`, `authorization` | Separate identity verification from server-side permission resolution. |
| `ENG-SEC-002` | `security`, `api` | Strict server-side input validation, bounds, rate limits, path traversal, injection & SSRF prevention. |
| `ENG-SEC-003` | `file-uploads`, `security` | Safe file uploads: allowlists + magic-byte checks, size limits, opaque filenames, non-executable storage. |
| `ENG-SEC-004` | `security`, `observability`, `api` | Defensive HTTP headers, hidden path blocking, progressive CSP, and structured security event auditing. |
| `ENG-SEC-005` | `security`, `database` | Data privacy, PII hygiene (never log raw PII), encryption in transit (TLS), and retention/anonymization. |
| `ENG-API-001` | `api`, `observability` | Uniform structured API error responses (no stack traces) + `request_id` traceability. |
| `ENG-API-002` | `api`, `database` | Idempotency for retryable writes/webhooks and concurrency safety against race conditions. |
| `ENG-OPS-001` | `ops`, `api` | Strict environment separation, fail-fast startup config validation, health checks, and graceful shutdown. |
| `ENG-TEST-001` | `testing` | Failure-path/security testing alongside happy paths, deterministic offline tests, and regression tests. |
| `ENG-DATA-001` | `database` | Enforce critical domain invariants in the data store and keep migrations incremental/non-destructive. |
| `ENG-PAY-001` | `payments` | Separate received events, cryptographically verified payments, and granted entitlements + reconciliation. |
| `ENG-UX-001` | `web-ui` | Phone-first responsive UX, Nielsen's 10 heuristics, paginated/filterable tables, skeletons, toasts, blurred confirm modals, and `404`/`403`/`429`/`500` views. |
| `ENG-UI-001` | `ui-arc` | Fixed UIArc → shadcn/ui → custom hierarchy, 7-step component protocol, Arc skills, and error views. |
| `ENG-TOOL-001` | `ai-workflow` | Ponytail minimal-change/review discipline, Context7 docs lookup, and session MCP hygiene. |

### 3. Architectural Patterns (`standards/architecture/`) — optional
| ID | Capabilities | Focus |
| --- | --- | --- |
| `ARC-001` | `async-jobs`, `integrations` | Transactional outbox with worker leasing, retries/backoff, DLQ, and idempotent delivery. |
| `ARC-002` | `integrations` | Isolate external vendors behind narrow, domain-owned interfaces/adapters. |
| `ARC-003` | `caching` | Non-authoritative cache and safe degradation on cache failure or staleness. |

### 4. Ready-to-Use Profiles (`profiles/`) — optional presets
- `personal-default`: Ponytail + Context7 + MCP hygiene (`ENG-TOOL-001`).
- `personal-ui`: UIArc → shadcn/ui → custom + accessibility & `404`/`403`/`429`/`500` views (`ENG-UI-001`, `ENG-UX-001`).
- `security-baseline`: Authn/authz separation, input/path-traversal protection, safe file uploads, hardening, security event auditing & PII/TLS privacy (`ENG-SEC-001..005`).
- `api-backend`: API error contract, input validation, defensive headers & traceability (`api`, `observability`).

## Repository Layout

```text
engineering-standards/
├── VERSION                      # Catalog SemVer version
├── CHANGELOG.md                 # Release history
├── docs/adr/                    # Architecture Decision Records
├── standards/
│   ├── universal/               # Stack-agnostic baseline (UNI-001..UNI-007)
│   ├── engineering/             # Specialized standards (ENG-*)
│   └── architecture/            # Optional architectural patterns (ARC-*)
├── technologies/                # Optional implementation guides (never required by the core)
├── profiles/                    # Optional declarative presets
├── tooling/                     # Lightweight Python CLI (validate & render)
├── examples/                    # Consumer project examples for validation
└── tests/                       # Automated verification suite
```

## How to Reproduce & Use in Any Project

### 1. Prerequisites

- **Python 3.11+**
- **PyYAML** (`pip install pyyaml` or `pip install -e .`)

Clone and verify:

```bash
git clone git@github.com:apologix/engineering-standards.git
cd engineering-standards
python3 -m tooling validate
python3 -m unittest discover -s tests -v
```

### 2. Optional MCPs & Skills (for `personal-default` & `personal-ui`)

If you enable `personal-default` or `personal-ui`, configure these tools in your AI agent environment (Antigravity, Claude Code, Codex, Gemini CLI, OpenCode, etc.):

- **Ponytail skills:** `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`.
- **Context7 MCP:** `resolve-library-id` + `query-docs`.
- **UIArc MCP & Arc skills:** `uiarc` MCP (`search_components`, `list_components`, `get_component`, `get_install_command`) and `.agents/skills/arc/` (`https://uiarc.dev/docs/ai`).
- **shadcn/ui MCP (fallback only):** `https://ui.shadcn.com/docs/mcp` and `https://ui.shadcn.com/docs/skills`.

> **Note for collaborators:** If you don't use UIArc or Ponytail, simply omit `personal-default` and `personal-ui` from your `standards.yaml`—the universal core, security baseline, and architectural standards work independently.

### 3. Configure a Consumer Project

In your target repository (e.g. `~/projects/my-app`), create:

1. **`standards.yaml`**:

```yaml
project:
  name: my-app
  description: Short description of the project.

catalog_version: 0.1.0
include_universal: true

profiles:
  - personal-default   # Ponytail + Context7 + MCP hygiene
  - personal-ui        # UIArc -> shadcn/ui -> custom + 404/403/429/500 views
  - security-baseline  # Authn/authz, input/path-traversal, safe uploads, headers & audit logs
  - api-backend        # Uniform API errors & request traceability

capabilities:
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

2. **`project-rules.md`** — your project's own domain and architecture rules (never overwritten).

### 4. Generate Reproducible Agent Instructions

From the `engineering-standards` directory:

```bash
python3 -m tooling render /path/to/my-app/standards.yaml --output /path/to/my-app
```

This deterministically generates inside `/path/to/my-app`:
- `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` (compact Level-1 summaries + selective-loading map + link to `project-rules.md`).
- `.engineering-standards/standards/*.md` (offline/sandbox-safe copies of **only** the selected standards).

### 5. Try the Included Examples

```bash
# Minimal project with a stack that has no official guide (Elixir/Phoenix + SQLite)
python3 -m tooling render examples/unknown-tech-project/standards.yaml --output /tmp/demo-unknown

# Fullstack project with profiles, capabilities, and a documented exclusion
python3 -m tooling render examples/fullstack-project/standards.yaml --output /tmp/demo-fullstack
```

## License

Licensed under the [Apache License 2.0](LICENSE).
