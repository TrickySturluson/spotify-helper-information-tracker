# Auth broker runtime source

This directory contains the Cloudflare Worker implementation modules for SHIT's centralized authentication broker.

## Contents

- `index.js` is the Worker entry point and request/router implementation.
- `credential-store.js` implements the encrypted credential persistence boundary.
- `refresh-lock.js` coordinates refresh operations to avoid concurrent token-rotation races.

## Ownership and maintenance

The Worker configuration and deployment workflow are maintained at the `auth-broker/` project root and under `.github/workflows/`. Tests live in [../test/](../test/). Keep security-sensitive behavior covered by the broker test suite and preserve the documented least-privilege, redaction, encryption, and owner-authorization invariants.

## Safety

Do not put credentials, tokens, encryption keys, or production account data in source or documentation. Source changes can affect production authentication; this README is descriptive only and does not authorize deployment, secret changes, OAuth operations, or provider access.
