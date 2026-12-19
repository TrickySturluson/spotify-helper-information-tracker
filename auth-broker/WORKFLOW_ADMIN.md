# SHIT Workflow Administration Bridge

## Purpose

Provide ChatGPT with a free, phone-accessible way to manage GitHub Actions workflows in the SHIT repository using the existing GitHub connector and SHIT Auth Broker. This is an invocation bridge, not a general GitHub API proxy.

## Invocation

ChatGPT creates a GitHub issue using the connected GitHub app:

- Repository: `TrickySturluson/spotify-helper-information-tracker`
- Exact title: `[SHIT workflow control]`
- Body: strict JSON with schema `shit.workflow-control.v1`

Supported request bodies:

```json
{"schema":"shit.workflow-control.v1","operation":"list"}
```

```json
{"schema":"shit.workflow-control.v1","operation":"status","workflow":"babel-ai-continuation.yml"}
```

```json
{"schema":"shit.workflow-control.v1","operation":"enable","workflow":"babel-ai-continuation.yml"}
```

```json
{"schema":"shit.workflow-control.v1","operation":"disable","workflow":"babel-ai-continuation.yml"}
```

The issue number is injected by the workflow and is not supplied by ChatGPT. Successful requests receive a JSON result comment and the issue is closed. Failed requests remain open with a failed Actions run for diagnosis. The SHIT repository is public, so command issues, result comments, and Actions logs are publicly visible; command payloads must contain only workflow operation metadata and must never contain secrets or credentials.

## Trust chain

1. The issue event is accepted only when the issue is created by `TrickySturluson`, in the fixed repository, and has the exact control title. Pull requests and edited issues are not command sources.
2. The default-branch `shit-workflow-control.yml` validates the JSON schema and obtains a GitHub Actions OIDC token for audience `shit-workflow-admin`.
3. The broker validates the signed token against GitHub's JWKS and requires the exact repository, owner ID, default branch, workflow ref, `issues` event, audience, and first run attempt.
4. The broker atomically claims the issue number in the existing transactional OAuth-state Durable Object. A duplicate/replayed issue is rejected.
5. The broker creates a short-lived installation token using the existing GitHub App and its repository-scoped `Actions: write` permission.
6. The broker fetches GitHub's workflow inventory, resolves the requested filename to exactly one workflow, performs the requested operation, and reads the workflow back to verify the result.

## Boundaries

- Fixed repository only.
- Only `list`, `status`, `enable`, and `disable`.
- Only workflow files returned by GitHub's workflow inventory.
- The control workflow itself cannot be disabled.
- No dispatch, cancel, rerun, secrets, repository settings, branch protections, PR merge, Spotify credentials, or playlist operations.
- No GitHub App token, private key, or other credential is returned to ChatGPT.
- State-changing operations are performed only in response to an explicit owner request in the active conversation.
- The issue and Actions run provide the audit record; Cloudflare logs contain only fixed failure classifications and never record successful operation payloads.

## Deployment and acceptance

This implementation is not active until the PR is merged and the updated Worker is deployed through the existing owner-only deployment workflow. The first live invocation must be read-only (`list` or `status`). Then test a non-critical workflow's disable/read-back and enable/read-back before using the bridge for the legacy Babel workflow.

Do not deploy, merge, or disable any workflow as part of code review. The owner must separately approve those production steps.
