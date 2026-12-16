# Canonical Library Enrichment — Roadmap

**Last reviewed:** 2026-11-05  
**Status:** Ongoing; canonical Library exists, field-level enrichment is incomplete; Spotify-sourced enrichment is on hold pending policy clarification.

## Purpose
Increase useful, trustworthy metadata for recordings, artists, and albums using bounded provider-aware enrichment with exact identity, provenance, timestamps, confidence, and evidence.

## Invariants
- Recording, artist, and album are distinct entities.
- Recording mood/theme must not be inferred from artist identity.
- Unknown is unknown, not negative evidence.
- Preserve source, observation time, confidence, and conflicts.
- Respect provider budgets, cooldowns, caches, and credential availability.
- Last.fm listening frequency prioritizes effort; it does not prove metadata.

## Baseline (historical; refresh before use)
Run #18 reported ~91.1% duration coverage, 1,778 track profiles, 3,998 artist profiles, 400 album profiles, 115 audio profiles, and zero lyric features. Provider issues included MusicBrainz 503/rate limits, Last.fm tag HTTP 400, and unavailable optional Discogs/GetSongBPM credentials.

## Roadmap
1. **Fresh coverage audit — next.** Measure per-field and per-entity coverage, provenance, confidence, freshness, and provider checkpoints on current main.
2. **Recording identity and duration.** Resolve exact recording IDs; preserve verified durations and legacy default estimates distinctly; backfill provenance only when exact evidence matches.
3. **Direct track-level metadata.** Prioritize recording-level genre/tags, mood, lyrics-derived themes, and trustworthy audio/energy features. Do not substitute artist tags for track evidence.
4. **Artist and album enrichment.** Improve profiles, genres, release metadata, and tracklists with source-specific confidence.
5. **Provider-aware bounded execution.** Reuse successful cache entries, skip active cooldowns, classify transient vs definitive failures, cap requests, checkpoint, and resume.
6. **Canonical publication and audit.** Merge through canonical writer; verify identities, relationships, provenance, confidence, and health after every batch.

## Acceptance criteria
No blind repeated lookups; no identity guessing; every promoted field has source and timestamp; failed lookups preserve old evidence; unknown coverage remains explicit; post-write health passes.

## Next action (documentation-only priority)

Continue the documentation audit for this workstream: verify this roadmap, README, ACTIONS, linked technical guides, source overviews, tests, workflow references and evidence claims against the current repository. Record any newly discovered contradictions or stale paths here and in the central handoff. **Do not run provider checks/enrichment, alter generated data, modify playlists, or implement features while the documentation-only priority is active.**

## Next feature action after documentation pause
Run a fresh read-only coverage/provider-checkpoint audit and select a small, high-value batch based on actual gaps and provider eligibility.

## Related records
[README](README.md) · [ACTIONS](ACTIONS.md) · [Retry specification](../../RETRY_QUEUE_SPEC.md)

## Spotify policy gate — 2026-12-16

Spotify-sourced catalogue fields and persistent snapshots are on hold pending written clarification of the current Developer Terms and the Developer Policy effective 2027-01-07. Do not add Spotify-derived metadata, playability observations, or listening history to the canonical Library during this hold. Continue designing multi-source enrichment around independent providers whose own terms permit the intended storage and analysis. Keep Last.fm scrobbles as a distinct historical listening source; never relabel Spotify evidence as another provider's evidence. Existing Spotify-derived records are not deleted by this documentation change; a separate provenance/retention audit and owner-approved backup-protected cleanup plan are required. See [the policy review](../../../docs/SPOTIFY_DEVELOPER_POLICY_REVIEW.md).

