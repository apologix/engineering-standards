---
id: ENG-OPS-001
title: Environment Separation, Fail-Fast Configuration, and Safe Operations
category: engineering
status: active
normativity: required
scope: Runtime configuration, deployment environments, health checks, and lifecycle management
applies_when: When deploying or operating services across development, staging, and production environments
capabilities:
  - ops
  - api
depends_on:
  - UNI-003
conflicts_with: []
summary: Isolate environments strictly, fail fast on missing critical config without insecure defaults, and implement health checks and graceful shutdown.
---

## Rule

Keep development, staging, and production configurations and credentials strictly separated. Validate required runtime configuration at startup and fail fast if critical settings are missing or invalid—never fall back silently to hardcoded development secrets or permissive defaults in production. Expose clear health/readiness signals and handle graceful shutdown for running services.

## Rationale

Silent fallback secrets, mixed staging/production credentials, and abrupt process termination cause severe security breaches, accidental data corruption, and dropped in-flight requests during deployments.

## Guidance

- Validate all required environment variables and configuration schemas during application boot before accepting traffic.
- Maintain a sanitized `.env.example` documenting every required variable without real values.
- Provide lightweight liveness/readiness checks and drain in-flight requests cleanly on termination signals (`SIGTERM`/`SIGINT`).

## Verification

- Start the service with a missing required secret/config variable and confirm it exits immediately with a clear error.
- Confirm `.env.example` matches actual configuration keys and contains no real credentials.

## Exceptions

- Purely client-side static libraries or single-shot local scripts without long-running service lifecycles (environment separation and secret hygiene still apply).
