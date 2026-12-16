# Spotify Developer Policy Compliance — Roadmap

**Last reviewed:** 2026-12-16  
**Status:** BLOCKED pending written Spotify clarification and an owner decision on existing scheduled workflows.

## Purpose

Audit and constrain SHIT's Spotify-connected functionality so its data collection, storage, analytics, AI-assisted development, and playlist-control behavior are consistent with the current Spotify Developer Terms and the Developer Policy effective 2027-01-07.

## Verified policy gates

1. The Developer Terms page was last updated 2026-12-08. It restricts persistent copies, aggregation and databases of Spotify Content; temporary storage is limited to immediate SDA needs. It also restricts inputting Spotify Content into AI-assisted development tools.
2. The Developer Policy effective 2027-01-07 prohibits agent/assistant SDAs, analysis of Spotify Content for derived metrics/user profiles, and AI ingestion/training.
3. The same policy reserves “Wrapped” as Spotify's trademark without prior written permission.
4. Spotify Premium does not override these restrictions.

See [the detailed policy review](../../../docs/SPOTIFY_DEVELOPER_POLICY_REVIEW.md) for clause references, implementation mapping, and caveats.

## Invariants

- Last.fm scrobbles remain the historical listening source of truth and are not Spotify Content.
- Spotify playlist membership is not a play, scrobble, like, save, or measured playback event.
- Candidate exposure is not preference.
- Every independent-provider field retains its own source, timestamp, confidence, and evidence.
- Spotify-derived values are never relabelled as another provider's data.
- No new Spotify-derived persistent records or AI processing while this gate is unresolved.
- No destructive cleanup without a separately reviewed backup and owner approval.

## Work plan

1. **Written clarification — blocking.** Ask Spotify whether the private/personal SHIT use case may use the Web API for playlist management, scheduled API access, assistant/agent integration, derived analytics, persistent snapshots, and AI-assisted developer tooling.
2. **Content-free endpoint/workflow inventory.** Map endpoint names, scopes, callers, workflow triggers, permissions, and data destinations without reading actual Spotify-derived records into AI tools.
3. **Operational decision.** Decide whether to disable Spotify-connected scheduled workflows before 2027-01-07 while clarification is pending. A docs-only commit does not disable them.
4. **Data provenance and retention review.** Inventory Spotify-derived fields and distinguish them from Last.fm, MusicBrainz, Discogs, and other independent-provider observations. Prepare a backup-protected deletion/retention plan; do not execute it automatically.
5. **Independent enrichment path.** Keep the canonical Library useful through providers whose own terms permit the intended storage and analysis. Preserve multi-source provenance, confidence, conflicts, freshness, and retry state.
6. **Reactivation gate.** Require written permission/clarification, reviewed implementation, updated privacy/retention documentation, owner approval, tests, and exact-head CI before resuming affected Spotify functionality.

## Acceptance criteria

- Written Spotify response or a documented, owner-approved interpretation exists for each affected use case.
- Every Spotify endpoint, scope, workflow, stored field, consumer, and retention period is inventoried.
- Existing Spotify-derived data has a provider-level provenance and retention classification.
- No Spotify Content is sent to AI tools as part of the audit or future development without an explicitly permitted basis.
- Any runtime pause is independently verified; no docs-only change is represented as a pause.
- Independent enrichment remains source-separated and passes canonical Library health/confidence audits.
- Any data cleanup has a backup, dry-run report, explicit owner approval, and post-cleanup verification.

## Current next action

Obtain written clarification from Spotify and make an explicit owner decision about pausing the existing Spotify-connected workflows before 2027-01-07. In parallel, continue only content-free source/workflow inventory and independent-provider Library planning.
