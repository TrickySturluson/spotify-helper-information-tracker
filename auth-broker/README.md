# SHIT Authentication Management & Recovery Broker

The Cloudflare Worker is SHIT's central, owner-consented Spotify authentication authority. It supports phone and desktop browsers equally and has no dependency on a local PC or Codespace. It is an authentication service only: it never unlocks, edits, snapshots, or otherwise operates Spotify playlists.

## Production cutover runbook

See [KEYRING_BACKUP_AND_CUTOVER.md](./KEYRING_BACKUP_AND_CUTOVER.md) for the owner-only encryption-key backup, deployment, Spotify consent, nine-workflow verification, and rollback sequence. The production workflow is intentionally blocked until the independent key backup is confirmed.

## Central architecture

The intended production path is:

1. The owner completes GitHub identity verification and Spotify PKCE consent in the broker's browser flow.
2. The Worker verifies the Spotify account through `/v1/me`.
3. The Worker passes the refresh token directly to the fixed `SpotifyCredentialStore` Durable Object. The object encrypts it with AES-256-GCM and stores only ciphertext plus account/version metadata.
4. Initial authorization initializes the store. A later owner-consented authorization can recover a blocked credential or an expired refresh reservation only for the same Spotify account. A ready or unexpired in-progress credential cannot be overwritten, and changing Spotify accounts requires separate owner review.
5. The auth-health workflow obtains a short-lived access token using GitHub Actions OIDC. The broker verifies the signed token, exact repository owner ID, repository, main ref, allowed event, audience, workflow file, run identity, and time claims.
6. The Durable Object serializes refresh, verifies the account identity after refresh, commits rotated credentials only after verification, and returns only the short-lived access token.
7. The health workflow independently calls Spotify `/v1/me` and persists a non-secret health status. It never receives or stores the refresh token.

The credential store is keyed to one fixed Durable Object identity (`spotify-primary`); caller-supplied account IDs are not accepted on the refresh route. A verified short-lived access token is also encrypted in the object until expiry so multiple jobs can reuse one refresh result without racing Spotify's rotating refresh token. Concurrent callers wait for the in-flight operation and receive the cached token; a durable Retry-After cooldown prevents repeated requests after a 429. The refresh-token secret path is removed from the broker callback. There is no automatic fallback to GitHub Actions secrets or local token files.

The unauthenticated `GET /health` endpoint is deliberately liveness-only and reveals no configuration. The separate, rate-limited `GET /ready` endpoint checks the canonical HTTPS OAuth base URL and callback URLs, GitHub App identifiers and private-key parseability, Spotify client ID, credential-store binding, encryption keyring, active key version, both rate limiters, and OIDC workflow allowlist, then asks the fixed Durable Object to import and validate its keyring. It does not read, create, or expose a stored credential. Production deployment is two-phase: the first Worker version is published with `SPOTIFY_OAUTH_ENABLED=false`; the workflow verifies Cloudflare query-string redaction; only then does a second deployment set `SPOTIFY_OAUTH_ENABLED=true`, followed by a second redaction check and the readiness probe. If the initial deployment is attempted and any deployment, activation, redaction, or readiness step fails, a final handler attempts to redeploy with OAuth disabled and verifies the public root route returns `503 broker_not_activated`. If the first redaction check fails, all OAuth browser routes and the broker refresh route remain disabled. The owner-only deployment workflow runs this readiness probe after publishing the Worker and fails if the binding, migration, or encryption configuration is not usable.

## Current implementation and rollout boundary

The first broker consumer is `.github/workflows/spotify-auth-health-check.yml`. Its feature-branch implementation requests OIDC with audience `shit-spotify-refresh`, calls the central broker, verifies `/v1/me`, and retains the durable commit-status latch and Retry-After behavior.

All nine inventoried Spotify workflow consumers have now been migrated to the broker client on the stacked feature branch. Each job obtains its own OIDC token; the encrypted access-token cache lets concurrent jobs share one serialized refresh result. The existing playlist locks, snapshots, audits, rollback behavior, and side effects are preserved. The deployed main branch still uses the legacy secret until the stacked PRs are merged and the broker is deployed; do not remove that secret before live end-to-end verification and explicit owner approval.

Production deployment is additionally blocked unless the owner sets the repository Actions variable `SPOTIFY_CREDENTIAL_KEY_BACKUP_CONFIRMED=true` after independently verifying a recoverable backup of the encryption keyring outside Cloudflare. This is an explicit owner attestation; the workflow never reads or exports the secret value.

The central callback, credential-store initialization/recovery, OIDC refresh endpoint, and all nine workflow consumers are implemented on open draft PR #188 (the integrated successor to the earlier credential-store prototype). PR #188 is not merged or deployed. As of 2026-11-10, read-only Cloudflare metadata confirms the owner-provisioned `SPOTIFY_CREDENTIAL_ENCRYPTION_KEYS` binding is present as `secret_text`; its value was not read and its independent backup is not verified. The production Worker still lacks the `SPOTIFY_CREDENTIAL_STORE` Durable Object binding/migration and its deployed source contains neither the broker refresh route nor the credential-store class, so the keyring is not yet in use. The exact OIDC workflow allowlist is generated by the owner-only deployment workflow and has not yet been deployed. Do not claim production centralization until the guarded deployment and end-to-end verification pass.

## Durable Object bindings and configuration

The Worker uses SQLite-backed Durable Objects:

- `OAUTH_STATE`: short-lived GitHub/Spotify PKCE state, sessions, and one-time completion summaries.
- `SPOTIFY_REFRESH_LEASE`: existing cross-workflow refresh lease prototype; retain until its consumers are audited and removed.
- `SPOTIFY_CREDENTIAL_STORE`: encrypted long-lived Spotify credential, refresh reservation, rotation, and recovery.

The deployment workflow owns the runtime variable `SPOTIFY_OAUTH_ENABLED`; it is not manually configured. The initial deployment sets it to `false`, and the second deployment changes it to `true` only after query-string redaction passes. The failure handler restores `false` if any later activation/readiness check fails.

Non-secret GitHub repository Actions variables injected by the deployment workflow:

- `CLOUDFLARE_ACCOUNT_ID`
- `BROKER_BASE_URL` — canonical HTTPS Worker origin
- `BROKER_GH_APP_CLIENT_ID`
- `BROKER_GH_APP_ID`
- `BROKER_GH_APP_REDIRECT_URI` — exact Worker URL plus `/auth/github/callback`
- `SPOTIFY_CLIENT_ID`
- `SPOTIFY_REDIRECT_URI` — exact Worker URL plus `/spotify/callback`
- `SPOTIFY_CREDENTIAL_ACTIVE_KEY_VERSION` — optional positive integer; defaults to `1` for the initial keyring.
- `SPOTIFY_REFRESH_WORKFLOW_REFS` is generated by the owner-only deployment workflow from the exact nine migrated main-branch workflow refs (auth-health, Daily preflight, Daily midnight cycle, Daily feedback observation, Daily snapshot refresh, Reference Library, Playlist Manager, Great Migration, and `update.yml`). It is not a manually maintained repository variable.

The Spotify integration uses Authorization Code with PKCE as a public client. Do not configure or require a Spotify client secret: refresh requests send `client_id` in the form body and do not use HTTP Basic authentication, matching Spotify's PKCE refresh contract.

Cloudflare Worker secrets (never commit or copy into GitHub Actions):

- `GITHUB_APP_CLIENT_SECRET`
- `GITHUB_APP_PRIVATE_KEY`
- `SPOTIFY_CREDENTIAL_ENCRYPTION_KEYS` — JSON map of key-version strings to base64-encoded 32-byte AES keys. Keep old key versions until every credential has been re-encrypted. Loss of the active/historical key can make the stored credential unrecoverable.

The dedicated broker GitHub App is separate from SHIT's existing operational manager App. The broker App now needs only repository-scoped **Actions: Write** permission to inspect active workflow runs; it does not need Secrets, Contents, Administration, Issues, or account-wide permissions. Its client secret/private key remain Cloudflare Worker secrets. The OAuth callback no longer writes GitHub repository secrets.

## Deployment and owner setup

No deployment or external account changes are performed by PR CI. Before the owner-only deployment workflow can run:

1. Confirm the pre-created Cloudflare Worker `shit-auth-broker` and its canonical `workers.dev` HTTPS URL.
2. Install the dedicated broker GitHub App only on this repository with repository-scoped Actions: Write. Enable its user authorization flow and register the exact `/auth/github/callback` URI.
3. Register the exact `/spotify/callback` URI in the Spotify Developer Dashboard.
4. Set the public GitHub repository variables listed above. The deployment workflow validates that the OIDC allowlist exactly matches the nine migrated main-branch workflows.
5. Generate a cryptographically random 32-byte AES key, base64 encode it, and configure `SPOTIFY_CREDENTIAL_ENCRYPTION_KEYS` as a Cloudflare Worker secret, for example a JSON object with key version `1`. Set `SPOTIFY_CREDENTIAL_ACTIVE_KEY_VERSION=1`. Never paste the key into chat, source control, or a workflow log.
6. Add the scoped Cloudflare API token as GitHub Actions secret `CLOUDFLARE_API_TOKEN`. It should update only the existing Worker and its declared Durable Object migration.
7. Run the owner-only `Deploy SHIT Auth Broker` workflow from the repository's Actions tab.
8. Complete the owner-consented GitHub then Spotify browser flow from a phone or desktop. The callback verifies identity and initializes the encrypted credential store; it does not write `SPOTIFY_REFRESH_TOKEN` to GitHub.
9. Verify that the read-only auth-health workflow obtains an OIDC access token, successfully calls `/v1/me`, and records a healthy commit status.
10. Confirm that no playlist lock, playlist, snapshot, Library, or generated repository state changed.
The owner configured the keyring secret on 2026-11-10. Do not regenerate or replace it during cutover. Its secure independent backup has not been verified; confirm that before the first production credential is initialized.

Do not share secret values with ChatGPT or put them in issues, PRs, logs, or workflow artifacts. Verify secret names and configuration without retrieving secret contents.

## Cloudflare Workers Builds and verified production state (2026-11-10)

The following is a read-only reconciliation of the live Cloudflare account. Secret values were not retrieved.

- Workers Builds is connected to this repository's `main` branch with automatic builds and previews enabled.
- Production build configuration: root directory `/auth-broker`, empty build command, deploy command `npx wrangler versions upload`. This uploads a candidate Worker version; it does not promote that version to production traffic.
- Preview build configuration: root directory `/auth-broker`, empty build command, deploy command `npx wrangler preview`. Worker preview URLs are enabled.
- Keep the upload/promotion split. The owner-only `Deploy SHIT Auth Broker` workflow is the intended production promotion path: it checks secret-binding metadata, deploys first with OAuth disabled, verifies query-string redaction, activates OAuth in a second deployment, rechecks redaction and `/ready`, and attempts a disabled redeploy if any step after an initial deployment attempt fails. Do not change the Workers Builds production command to `wrangler deploy`.
- The latest production deployment observed was `cc312856-c717-49a1-a20a-45d3ed7950d2`, serving version `c166ef6f-d7aa-4b8f-951a-fff565636b17` at 100% traffic. The deployed source still contains the legacy GitHub Actions refresh-secret writer and does not contain `/internal/spotify/refresh` or `SpotifyCredentialStore`.
- Production secret metadata confirms `GITHUB_APP_CLIENT_SECRET`, `GITHUB_APP_PRIVATE_KEY`, and `SPOTIFY_CREDENTIAL_ENCRYPTION_KEYS` are all `secret_text` bindings. Their values were not read. The keyring's independent backup is not verified.
- Production Durable Object bindings currently include `OAUTH_STATE` and `SPOTIFY_REFRESH_LEASE`, but not `SPOTIFY_CREDENTIAL_STORE`; the PR's v3 credential-store migration has not been applied.
- Production observability and invocation logs are enabled, but metadata currently reports `redact_query_string = false`. OAuth callback requests contain one-time `code` and `state` query parameters. Treat this as a production release blocker: do not use the production OAuth callback until query-string redaction is active. This PR now sets `redact_query_string = true` in Wrangler and verifies the live setting after deployment.
- The PR #188 preview for exact head `065fbb5f4da6b2e7c5ec4c21bf5fe4e2ad50561f` built successfully. Its exact-head smoke test confirmed `GET /health` returns 200 and the root route returns HTTP 503 `broker_not_activated`; the branch preview is live but OAuth remains disabled by default. Preview success is not production deployment, credential-store readiness, or live OAuth verification.

## Failure and recovery semantics

Worker observability remains enabled for operational diagnosis. Broker logs may contain only fixed diagnostic stage names and error classes; never log exception contents, OAuth codes, tokens, cookies, state values, or credential material.


- OIDC identity, audience, workflow, repository, owner, ref, event, run, and timestamp checks fail closed. Manual and issue-triggered runs require the owner `actor_id`. The broker-dispatched auth-health workflow is the sole manual-dispatch exception for ordinary token retrieval; a forced refresh additionally requires the owner `actor_id`, even on that workflow.
- The credential object reserves a refresh operation transactionally before contacting Spotify. Concurrent callers wait for the result and reuse the encrypted access-token cache rather than starting competing refreshes.
- Concurrent refresh attempts are rejected. The refresh token is never returned to a workflow.
- The Spotify consent start route checks the same credential-store readiness probe as `/ready` before redirecting to Spotify. A missing Durable Object binding, invalid keyring, or incomplete broker configuration stops consent before the owner is sent to Spotify.
- A successful refresh verifies `/v1/me` against the stored account ID before committing the rotated refresh token.
- An explicit Spotify 429 releases the reservation without changing the credential and propagates `Retry-After`; it does not permanently block the credential.
- Ambiguous network/provider outcomes, invalid identity, corrupted ciphertext, or uncertain commits block further refresh and require owner-consented recovery. The old token is never blindly retried.
- Owner reauthorization can initialize an empty store or recover a blocked or expired-refresh credential for the same verified Spotify account; an expired reservation does not require an extra workflow run to become recoverable. A different account cannot silently replace the stored identity. Recovery preserves the last refresh operation ID so a previously issued OIDC operation cannot be replayed after reauthorization.
- Broker outage fails closed. Migrated workflows must not fall back to the old secret or refresh independently.
- OAuth completion never unlocks or edits a playlist.

## Tests and acceptance

Run `npm ci` and `npm test` in this directory. Run the Cloudflare SQLite Durable Object integration suite with `npm run test:durable-objects`. The broker CI also tests the Python OIDC client, manager broker-only mode, auth-health workflow contract, documentation layout, dependency audit, and a non-deploying Wrangler dry run.

Unit tests do not prove production readiness. Required end-to-end evidence includes real Cloudflare Durable Object transactions, owner-consented initial credential handoff, same-account recovery, OIDC verification from the exact main workflow, real Spotify refresh/identity verification, refresh-token rotation persistence, and fail-closed recovery after interrupted operations. All nine migrated workflows must pass CI and end-to-end verification before retiring the legacy secret.

## Current status

Code-bearing PR #188 head `8848b5b07782cb7b316eaf333ed68c3c05c8c946` passed the full Mobile Auth Broker Tests suite and exact-head Cloudflare preview health check on 2026-11-10. The latest branch head `065fbb5f4da6b2e7c5ec4c21bf5fe4e2ad50561f` includes the live preview assertion and the earlier fail-closed activation guard. Its exact-head preview smoke test passed; broker security unit tests and Durable Object integration tests have also passed on this head, with the remaining client/documentation/Wrangler checks still running.

- Cloudflare Workers Builds successfully built the exact code-bearing head `8848b5b07782cb7b316eaf333ed68c3c05c8c946`; the matching preview check confirmed the non-secret `GET /health` response.
- Mobile Auth Broker Tests passed on that code-bearing head: dependency audit, broker security unit tests, Cloudflare SQLite Durable Object integration tests, Python broker-client/manager tests, maintained-script documentation, and non-deploying Wrangler validation.
- Daily curator regression tests and the complete-history secret scan passed.
- Readiness tests verify that the OAuth activation flag, canonical HTTPS origin, callback URLs, GitHub App configuration and parseable private key, rate limiters, OIDC allowlist, encryption keyring, and credential-store Durable Object must all be ready. Missing or malformed configuration fails closed without creating or reading a credential.
- The two-phase production deployment contract is tested: deploy disabled, verify query redaction, activate, reverify redaction and `/ready`, then attempt a disabled redeploy and verify the public route returns `503 broker_not_activated` if an activation/readiness step fails.
- The owner-only deployment workflow performs a read-only `GET /ready` check after activation and fails if the deployed keyring or Durable Object binding/migration is unusable.

Still pending:

- The encryption keyring secret is present as Cloudflare `secret_text`; its value and independent backup have not been verified. Production still lacks the `SPOTIFY_CREDENTIAL_STORE` binding/migration and is running the legacy secret-writing Worker source.
- Production invocation logs are enabled while `redact_query_string` is false. The PR now configures redaction and adds a post-deploy metadata gate; this must be applied before production OAuth is used.
- Owner-consented initial credential handoff and same-account recovery have not been exercised with real credentials.
- Live GitHub OIDC refresh, real Spotify refresh/identity verification, rotation persistence, and interrupted-operation recovery remain untested.
- All nine migrated workflows still require production end-to-end verification.
- The legacy GitHub Actions refresh-token secret remains on deployed main until merge, guarded deployment, two independent broker-backed health checks, and explicit production cutover approval.
- No production deployment, owner-consented OAuth authorization, central credential initialization, or playlist operation has been performed. The owner separately provisioned the encryption keyring secret; no secret value was read.


## Owner-authenticated GitHub Actions control bridge

The workflow-control bridge provides a free invocation path from the connected ChatGPT GitHub app without requiring a custom MCP connection or a paid ChatGPT workspace. ChatGPT creates a one-shot issue with the exact title `[SHIT workflow control]`; the default-branch workflow validates the owner-authored command and obtains a GitHub Actions OIDC token for the dedicated audience `shit-workflow-admin`. The broker verifies the exact repository, owner, workflow identity, event type, and first run attempt before using the existing GitHub App installation to perform a workflow operation.

Supported operations are `list`, `status`, `enable`, and `disable` for workflow files in this repository. The control workflow itself is protected from being disabled. The broker validates the requested filename against GitHub's workflow inventory, uses a short-lived installation token, verifies the resulting state after enable/disable, and claims each issue number in the existing transactional OAuth-state Durable Object to reject replay. The workflow posts the JSON result to the issue and closes it after success. The issue and Actions run provide the audit trail. The SHIT repository is public, so command issues, result comments, and Actions logs are publicly visible; payloads contain only operation metadata and must never contain secrets or credentials. The Worker does not log successful operation payloads.

Command issue body examples:

```json
{"schema":"shit.workflow-control.v1","operation":"list"}
```

```json
{"schema":"shit.workflow-control.v1","operation":"status","workflow":"babel-ai-continuation.yml"}
```

```json
{"schema":"shit.workflow-control.v1","operation":"disable","workflow":"babel-ai-continuation.yml"}
```

Only the exact repository owner may create actionable commands. The broker accepts only the dedicated workflow's OIDC identity and owner-originated `issues` events. No GitHub installation token, private key, Spotify credential, arbitrary API path, playlist operation, secret mutation, PR merge, or repository-protection change is exposed to ChatGPT. The bridge is separate from Spotify OAuth and playlist controls.

**Deployment status:** the implementation is on the review branch/PR and is not yet active in production. The workflow file must be merged to the default branch, then the owner-only broker deployment workflow must deploy the updated Worker. Verify a read-only `list` or `status` command before using `enable` or `disable`. Do not disable the legacy Babel workflow until the owner explicitly requests that action.

The broker never unlocks or edits playlists. Do not merge, deploy, or perform production cutover until the owner has completed the external setup and the remaining acceptance and rollback checks are reviewed.

