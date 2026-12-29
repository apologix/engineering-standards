---
id: ENG-PAY-001
title: Separate Payment Events from Confirmed Entitlements
category: engineering
status: active
normativity: required
scope: Payment processing, billing, and paid access provisioning
applies_when: When a system collects payments or grants access based on billing events
capabilities:
  - payments
depends_on:
  - UNI-003
  - ENG-DATA-001
conflicts_with: []
summary: Distinguish received events, cryptographically verified payments, and granted entitlements, and reconcile periodically.
---

## Rule

Model payment lifecycle states explicitly: (1) event received, (2) payment confirmed after cryptographic verification and amount/currency/reference validation, and (3) entitlement granted atomically. Never grant paid access based solely on a browser redirect or an unverified webhook payload.

## Rationale

Browser redirects can be forged or dropped, and duplicate or spoofed webhooks can cause fraudulent access or double provisioning if state transitions are not verified and idempotent.

## Guidance

- Verify webhook signatures and compare amount, currency, and order reference against server-side records before confirming payment.
- Make webhook processing idempotent using provider event or transaction identifiers.
- Maintain periodic reconciliation with the payment provider to detect and resolve missed events or discrepancies.

## Verification

- Test invalid signatures, mismatched amounts/currencies, duplicate webhooks, and browser-redirect-only flows to confirm no entitlement is granted improperly.
- Verify test/sandbox credentials are strictly isolated from production environments.

## Exceptions

- None for real monetary transactions.
