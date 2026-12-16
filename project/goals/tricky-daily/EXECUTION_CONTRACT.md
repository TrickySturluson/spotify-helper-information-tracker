# Tricky Daily — Execution Contract

**Status:** Active planning contract; compliance assessment in progress.  
**Last reviewed:** 2026-12-16  
**Coordination:** [Issue #219 — audit SHIT features and design compliant replacements](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219)

This document makes Daily's finish line, ownership and evidence standard explicit. It is a project-management and acceptance contract, not authorization to call providers, change runtime behavior or modify the live playlist.

## 1. Product objective

Maintain a daily rotating 60-track discovery playlist that balances familiarity and discovery while strictly preserving explicit user feedback and playlist safety controls.

Core requirements remain:
- exactly 60 valid, unique tracks on a successful cycle;
- at most one successful rotation per Eastern calendar day, with safe delayed-run recovery;
- hard track exclusions across normal/forced runs, retries and fallback paths;
- exact playlist-local whitelist semantics;
- artist diversity with progressive relaxation only after alternatives are exhausted;
- force bypasses only the schedule gate;
- description update and read-back on successful cycles;
- clear distinction between Last.fm scrobbles, Spotify playback observations, likes/saves, playlist exposure, removals and unknown coverage.

## 2. Ownership

| Owner | Accountability |
|---|---|
| Jockey | Daily technical investigation, source/test evidence, reliability diagnosis, Daily-specific design and technical documentation |
| Boots | Non-Daily Library/playback/playability/analytics compliance assessment; no Daily implementation takeover |
| Buddy | Cross-project documentation review, clarification, policy matrix consolidation, source register, consistency and continuity |
| Repository owner | Resolve policy questions, approve operational changes and authorize any future live playlist operation |

The technical author owns the substance of their findings. Buddy reviews and integrates; Buddy is not expected to reconstruct undocumented engineering work.

## 3. Current phase — compliance and diagnosis

**Controlling work item:** issue #219. Its hard boundaries override ordinary engineering permissions.

Permitted during this phase:
- inspect source code, tests, schemas, endpoint names, workflow definitions, permissions and documentation;
- inspect authoritative policy text and record evidence;
- design replacements, test cases and migration options;
- document the existing Daily reliability incident using code/test/workflow evidence;
- review documentation and improve Markdown within the existing write authority.

Not permitted during this phase:
- Spotify or Last.fm API calls, scraping or provider requests;
- workflow dispatches or new scheduled collection;
- live playlist writes;
- runtime/source/test/workflow changes;
- workflow trigger/permission changes, credentials or deployments;
- canonical/generated user-data changes or retention/deletion operations;
- opening Spotify-derived user records, playlist contents, listening history, cover art or other Spotify Content into AI tools.

Preserve existing data during assessment, but do not claim that indefinite retention is permitted.

## 4. Bounded deliverables

### D1 — Daily compliance map
For every Daily behavior, document:
- user-facing purpose;
- source path, function and Spotify endpoint/operation;
- whether it is user-triggered, immediate, scheduled or automated;
- Spotify Content read or written;
- where any output or derived information is persisted;
- relevant workflow trigger, permissions and side effects;
- policy classification: **confirmed constraint**, **likely interpretation**, or **unresolved question**;
- the smallest alternative that preserves the behavior.

### D2 — Minimum-compliant Daily design
Identify which behaviors can remain, which require written Spotify clarification, and which need a replacement if clarification is negative. Do not treat local, private, user-triggered, GitHub-hosted or proxy-mediated operation as automatically permitted. Keep independent-provider metadata and Last.fm history separate from Spotify-derived content and playback observations.

### D3 — Reliability diagnosis
The current incident is a raw HTTP 403 after tests, schedule gate and broker token acquisition. The Last.fm similarity request path is a working hypothesis only; the provider response body/code is unavailable. Trace the call path, exception handling, logging and tests. Produce a bounded diagnosis or explicitly mark the cause externally unconfirmed. Propose a safe fallback and regression cases. Do not invent the provider's response or call the provider during this phase.

### D4 — Requirement acceptance matrix
For every requirement, distinguish:
1. planned;
2. implemented in source;
3. covered by tests;
4. merged to main;
5. live provider write accepted;
6. independent read-back verified;
7. persisted state/audit verified;
8. recurring scheduled operation demonstrated.

These states are not interchangeable. Passing CI, acquiring a broker token, a schedule-gate no-op, a staging run or a read-only preflight is not a successful rotation.

## 5. Future implementation sequence — gated

Implementation does not automatically resume when issue #219 is complete. The owner must resolve policy questions and authorize the next phase.

Once authorized, work in small, independently verifiable milestones:
1. **Core safety and selection:** exclusions, whitelist, deduplication, artist diversity, fallback and exact 60-track staging.
2. **Transaction and recovery:** idempotency, concurrency guard, backups, accepted-write state, ambiguous-write handling and safe recovery.
3. **Cycle behavior:** Eastern date/DST, delayed delivery, force parity, description update and same-date idempotency.
4. **Verification:** automated regression suite, no-write staging checks, provider acceptance, independent ordered read-back, and state/audit consistency.
5. **Reliability demonstration:** separately authorized scheduled rotations over multiple cycles, with failures and recovery documented.

Recommendation memory, adaptive taste modeling, candidate-quality expansion and unrelated refactors remain deferred until the core Daily compliance and reliability finish lines are met.

## 6. Operational acceptance — separately authorized

A future live acceptance cycle must independently prove:
- correct Eastern-date scheduling and same-date idempotency;
- exactly 60 valid unique tracks;
- zero hard-exclusion/blacklist violations;
- explicit whitelist behavior only for matching identities;
- artist diversity and documented fallback behavior;
- description update and exact read-back;
- accepted Spotify write;
- independent ordered playlist read-back;
- matching durable state, snapshot and audit;
- no accidental second cycle or re-addition of removed tracks.

No live operation is authorized by this document. The owner must explicitly authorize the particular production action after compliance is resolved.

## 7. Run discipline

Every worker run must:
- advance one named deliverable rather than repeat a generic status survey;
- verify only the current evidence needed for that deliverable;
- compare automation run ID and result ID before attributing output;
- identify exact source paths, test names/results, confidence and unknowns;
- record the user-facing behavior affected and a concrete next action;
- update the relevant canonical documentation or provide an exact unpublished handoff;
- hand ready documentation to Buddy for review.

If blocked on one question, record the exact blocker and continue the next independent safe task. Do not keep repeating stale branch/PR inventories. Treat merged PR #212 as historical; preserve open/draft PR #209 without repeatedly recounting its divergence or altering it.

## 8. Completion rule

Daily is not complete merely because a worker run completed, a PR merged, or CI passed. The compliance design, technical reliability, code/test acceptance and separately authorized live operational acceptance must each have an explicit status and evidence. A fresh contributor must be able to identify the current phase and next executable action from repository documentation alone.
