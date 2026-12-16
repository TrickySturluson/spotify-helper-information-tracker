# Canonical Library Enrichment
> **Roadmap:** [ROADMAP.md](ROADMAP.md) is the durable plan and next-action reference. Read it before work; update it and [ACTIONS.md](ACTIONS.md) in the same session as implementation, testing, decisions, or blockers.

## Goal

Maximize useful, trustworthy metadata in the canonical music Library through repeatable, bounded enrichment passes with field-level provenance and confidence.

## Scope, decisions and constraints

Scope: recording identity/MBIDs; duration; audio/acoustic features; track-level mood/theme/tags; album tracklists/descriptions; artist profiles/genres; caching and reconciliation.

Invariants: recording, artist and album entities remain distinct; track mood is recording-level and must not be blindly inherited from artist identity; unknown remains unknown; preserve source, timestamp, confidence and evidence; use provider budgets/cooldowns and cache successes; Last.fm plays prioritize work but do not prove metadata.

**Status: ongoing; field-level enrichment remains incomplete. Spotify-sourced enrichment is on hold pending written policy clarification.** Run #18 reported 91.1% duration coverage (138,515/152,005 scrobbles), 1,778 track profiles, 3,998 artist profiles, 400 album profiles, 115 audio profiles, and zero lyric features. MusicBrainz rate-limited/503'd; Last.fm tag lookups returned HTTP 400; Discogs/GetSongBPM credentials were absent. Treat those as observed provider gaps, not permanent failures. Depends on migration recovery and a read-only coverage report.

**Resume:** audit canonical Library; measure missing fields; resolve trusted recording IDs; enrich high-value fields in bounded passes; reconcile through canonical writer; audit and measure each pass.

## Documentation and resume

Read [ACTIONS.md](ACTIONS.md) for dated work and evidence. After each meaningful action, update it with files changed, execution, exact verification and outcome. Update [the central handoff](../../NEXT_WORK.md) when priority or blockers change.

## Spotify policy gate — 2026-12-16

Spotify-sourced catalogue fields and persistent snapshots are on hold pending written clarification of the current Developer Terms and the Developer Policy effective 2027-01-07. Do not add Spotify-derived metadata, playability observations, or listening history to the canonical Library during this hold. Continue designing multi-source enrichment around independent providers whose own terms permit the intended storage and analysis. Keep Last.fm scrobbles as a distinct historical listening source; never relabel Spotify evidence as another provider's evidence. Existing Spotify-derived records are not deleted by this documentation change; a separate provenance/retention audit and owner-approved backup-protected cleanup plan are required. See [the policy review](../../../docs/SPOTIFY_DEVELOPER_POLICY_REVIEW.md).

