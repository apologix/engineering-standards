---
id: ENG-SEC-005
title: Data Privacy, PII Hygiene, and Encryption in Transit
category: engineering
status: active
normativity: required
scope: Personal data handling, transport security, logging, and retention
applies_when: When collecting, transmitting, logging, or storing user or personal data (PII)
capabilities:
  - security
  - database
depends_on:
  - UNI-003
conflicts_with: []
summary: Enforce TLS in transit, minimize and protect PII, never log sensitive personal data, and define explicit retention/anonymization rules.
---

## Rule

Encrypt all external and sensitive internal network traffic in transit using modern TLS. Minimize collected personal data (PII), never emit raw sensitive personal data or credentials into application logs or error payloads, and define explicit retention, archival, or anonymization policies for user data.

## Rationale

Unencrypted traffic and verbose logs containing PII turn routine log access or network interception into reportable data breaches and compliance violations.

## Guidance

- Enforce HTTPS/TLS for all external endpoints and third-party API calls; reject insecure plaintext fallbacks in production.
- Redact or omit emails, phone numbers, addresses, tokens, and full request bodies containing PII from structured logs.
- Distinguish between historical business records that must be retained (e.g., invoices, audit logs) and personal identifiers that can be anonymized when erasure is requested.

## Verification

- Inspect log output from representative user flows (registration, profile update, checkout, error paths) to confirm no raw PII or secrets are logged.
- Verify production transport endpoints enforce TLS and reject plaintext or insecure redirects.

## Exceptions

- Strictly local loopback development traffic where TLS is terminated externally or not applicable locally.
