---
id: ENG-SEC-003
title: Safe File Uploads and Untrusted Media Handling
category: engineering
status: active
normativity: required
scope: Any feature accepting user-uploaded files, images, documents, or archives
applies_when: When an application allows users or external callers to upload files
capabilities:
  - file-uploads
  - security
depends_on:
  - UNI-003
  - ENG-SEC-002
conflicts_with: []
summary: Enforce strict file type allowlists with magic-byte verification, size limits, server-generated filenames, and isolated non-executable storage.
---

## Rule

Validate every uploaded file on the server against an explicit allowlist of permitted file types, verifying actual file content (magic bytes / parser inspection) rather than trusting client-supplied `Content-Type` headers or filename extensions. Enforce strict size limits, assign server-generated filenames, and store uploads outside executable application roots.

## Rationale

Unrestricted file uploads enable stored XSS (e.g., malicious SVG/HTML), path traversal via crafted filenames, remote code execution if stored in executable paths, and disk exhaustion attacks.

## Guidance

- **Allowlist + content verification:** Define allowed extensions and MIME types per upload use case, and inspect magic bytes or re-encode/parse the file (e.g., image decoding) to confirm its real format.
- **Safe naming & storage:** Replace user-supplied filenames with server-generated opaque identifiers (e.g., UUID) on disk or object storage; store the sanitized display name as metadata only.
- **Safe serving:** Serve untrusted user files with `X-Content-Type-Options: nosniff`, `Content-Disposition: attachment` (or from an isolated domain/proxy), and never execute uploaded files.
- **Active content & archives:** Sanitize or disallow active formats (SVG with scripts, HTML, macros) unless strictly required, and enforce decompression ratio/file-count limits on archives (zip bombs).

## Verification

- Test uploading disallowed extensions, spoofed MIME types (e.g., HTML renamed to `.png`), oversized files, and traversal filenames (`../../evil.txt`), confirming all are rejected.
- Verify stored files are not directly executable and are served with safe response headers.

## Exceptions

- None for user-facing uploads.
