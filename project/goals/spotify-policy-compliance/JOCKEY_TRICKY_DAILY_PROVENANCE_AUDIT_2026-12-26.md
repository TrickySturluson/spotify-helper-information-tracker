# Jockey — Tricky Daily field-provenance audit

**Date:** 2026-12-26  
**Scope:** Current-main source/schema/workflow inspection only. No generated or user-specific records were opened. No Spotify/Last.fm provider calls, workflow dispatches, playlist writes, migrations, deletions, credential operations or runtime changes were made.

## Executive finding

The local planner concept is viable, but the present Daily input boundary is **not yet demonstrably source-separated**. The curator reads `assistant_data/recommendations/track_features.json` and scores generic `plays` and `last_scrobble` fields without requiring a source/provenance declaration. The caller therefore cannot prove from the consumer contract alone that every scoring field came from Last.fm or another independent source.

A second issue is more direct: the shared discovery ingestion helper persists Spotify catalogue identifiers and metadata (Spotify ID/URI, artist, track, album, duration and ISRC) in `assistant_data/recommendations/discovery_candidates.json`. Its comments correctly distinguish discovery from listening evidence, but persistent Spotify-origin metadata remains Spotify Content; labeling it “discovery” does not change its provenance or Terms IV.3.1 analysis.

This is a schema/architecture finding, not evidence that any particular stored row was examined or that every field in the existing feature file is Spotify-derived.

## Exact code evidence

### 1. Daily curator input is provenance-blind

- `scripts/spotify/spotify_daily_playlist.py`
  - `FEATURES = assistant_data/recommendations/track_features.json`.
  - `build_daily_recommendations()` loads the file as a list and passes rows directly to `rank_candidates()`.
  - `score_track()` consumes `plays` and `last_scrobble`; `track_tier()` also consumes `plays`.
  - No source allowlist, per-field provenance check, or rejection of Spotify-origin fields is present in this consumer.
  - `resolve_exact_tracks()` calls Spotify Search and accepts Spotify track URI/artist/title matches. That operation is separate from the local scoring stage.

**Assessment:** the local ranking algorithm can be retained, but its current input contract cannot certify independence. A safe replacement contract needs field-level provenance, not merely a row-level label. Example: `plays` and `last_scrobble` must each declare `source=lastfm`; genres must name their independent source and applicable license; absent or mixed/unknown provenance must be rejected from scoring.

### 2. Shared candidate ingestion persists Spotify-origin catalogue metadata

- `scripts/music/discovery_ingestion.py`
  - `append_candidates()` derives and stores `spotify_id` and `spotify_uri`.
  - It stores artist, track, album, duration and ISRC from the supplied discovery row.
  - It writes durable JSON to `assistant_data/recommendations/discovery_candidates.json`.
  - It initializes separate `discovery_evidence` and unknown `listening_evidence`, which is good semantic separation, but does not make the Spotify catalogue fields independent data.

**Assessment:** the helper's provenance semantics are useful, but persistent Spotify catalogue fields require a retention/legal basis. This audit does not alter the helper or its existing files. Candidate event history should be redesigned around independent identities/sources if used by the replacement planner.

### 3. Feedback observer combines independent and Spotify-origin observations

- `scripts/spotify/spotify_daily_feedback.py`
  - Persists Daily rows keyed by Spotify URI.
  - Tracks additions, removals, liked observations and playback observations.
  - The source code distinguishes observation types, but the Spotify liked/playback-derived observations are still Spotify-origin.
- `.github/workflows/spotify-daily-feedback-observation.yml`
  - Scheduled daily at 08:17 UTC and manually dispatchable.
  - Obtains a Spotify access token, runs the observer and commits `assistant_data/spotify/daily_feedback.json`.
  - Read-only against Spotify does not eliminate automated collection or durable retention concerns.

**Assessment:** a Last.fm-only observer and a user-authored preference ledger are plausible replacements. The current combined observer is not itself source-separated.

### 4. Recommendation memory schema has prohibited-source fields

- `scripts/spotify/daily_recommendation_memory.py`
  - Requires Spotify track URI as identity in `track_identity()`.
  - `_source_provenance()` explicitly models Last.fm familiarity separately from Spotify liked state, Spotify listening trends, Daily playlist feedback and lyric analysis.
  - References Spotify feedback, playback segments and playlist snapshots as inputs.
  - Declares persistent JSONL, manifest, checkpoint and archive paths.

**Assessment:** its explicit provenance map is a useful starting point, but the current Spotify URI requirement and mixed evidence shape are unsuitable for the independent planner. No evidence in this audit establishes that its event-writing functions are active production call sites. Do not activate or migrate this ledger during the report phase.

## Policy mapping

- **Developer Policy III.13 (explicit):** Spotify Content/Service must not be analyzed to create derived listenership metrics, functionality, usage statistics or user profiles. Spotify liked/playback feedback used to tune Daily is directly exposed.
- **Developer Policy III.14 (explicit text; API boundary unresolved):** prohibits crawling/scraping or otherwise automated means to view/access/collect Spotify information. Scheduled Search, playlist reads and liked-state observation are exposed. Whether particular strictly necessary standard API calls for an otherwise permitted SDA are distinguishable requires written clarification.
- **Developer Terms IV.3.1 (explicit):** no persistent copies/databases of Spotify Content except temporary storage essential for immediate operation/performance/delivery, promptly deleted when that need ends. Durable Spotify-keyed discovery candidates, feedback ledgers, snapshots and recovery artifacts need a defensible exception; reliability value alone is not an exception.
- **Developer Policy III.3 (explicit prohibition; product application unresolved):** no agent or assistant. Spotify staff guidance says this applies to the assistant itself, not only voice/gesture control. Daily's automated curator classification remains unresolved for this specific deterministic, single-owner design.
- **Developer Policy III.11 (product characterization unresolved):** no replacement of a core Spotify experience without prior written permission. The independent planner adds separate value, but automated playlist management may still need clarification.

Official source: https://developer.spotify.com/business/documentation/policy  
Terms: https://developer.spotify.com/terms  
Staff clarification context: https://community.spotify.com/forum/en/discussion/7565488/personal-assistant-app-with-spotify-playback-allowed-under-the-updated-policy

## Recommended replacement data contract (design only)

A synthetic-only independent planner should accept rows shaped conceptually as:

- Stable independent identity: MusicBrainz recording/release ID when verified; otherwise normalized artist/title.
- Artist/title: independently sourced, with source URI/provider and retrieval date.
- Last.fm familiarity: play count and last-scrobble timestamp, each explicitly tagged Last.fm; do not represent this as Spotify playback.
- Genre/tag evidence: source/provider and license per value (e.g. MusicBrainz tags only where the applicable dataset/source terms permit; otherwise separately sourced Last.fm tags).
- User preferences: explicit owner-authored allow/deny rules, clearly distinguished from inferred Spotify removals.
- Provenance validation: reject absent, unknown, mixed or Spotify-origin evidence fields before ranking.

The prototype fixture should contain only fabricated artists, titles, IDs and counts. Tests should prove that:
1. valid Last.fm-tagged familiarity fields are accepted;
2. a Spotify-origin `plays`, `liked`, playlist exposure, removal-derived signal or playback field is rejected;
3. missing/unknown source metadata is rejected;
4. independent artist/title uniqueness and diversity remain deterministic;
5. the planner emits independent suggestions only and never calls Spotify or resolves Spotify URIs.

## Alternatives and fidelity

1. **Last.fm-first local planner + manual Spotify UI handoff — preferred.** Reuses historical scrobble evidence already maintained independently, with a strict provenance gate and optional independent MusicBrainz identity enrichment. Preserves familiar/rediscovery/deep-cut ranking, genre affinity where licensed, 60-item planning, uniqueness, artist diversity and explicit user-authored exclusions. Loses automated Spotify catalogue resolution, unattended rotation, Spotify-derived feedback and automatic description changes.
2. **MusicBrainz-first catalogue + optional ListenBrainz.** MusicBrainz supplies independent identifiers and metadata subject to its data/source licensing; ListenBrainz can provide separately sourced listen history. More independent catalogue coverage, but less continuity with the user's existing Last.fm-derived taste baseline and more identity-resolution work. No paid service required. Respect MusicBrainz rate limits and individual dataset licenses; do not assume every field or third-party tag has identical terms.

No new Last.fm or MusicBrainz requests were made. Before implementation, verify current endpoint terms/rate limits and identify exact provenance of the existing local artist/genre fields. Do not read Spotify-derived user data to do that audit.

## Reliability issues kept separate from policy

The Daily roadmap still records the historical HTTP 403 diagnosis as externally unconfirmed at the provider-response level. That is an engineering/provider reliability issue, not proof of a policy violation. Separately, the generic feature-file loader's lack of provenance validation is a design gap for the replacement planner. This report makes no claim that the 403 is resolved or that a live cycle currently works.

## Next decision / implementation boundary

Continue with a synthetic-only provenance validator and planner contract in a separate, non-production prototype after confirming the applicable independent metadata licenses. Do not wire it into production, alter scheduled workflows, change playlist behavior, migrate/delete existing files, or perform provider operations during this report phase. Keep any proposed retention action for existing Spotify-origin records separate for owner/Buddy review.

**Verification:** inspected source text and workflow definitions only. No tests run in this documentation-only audit; no runtime behavior changed.
