# Spotify Developer Policy & Terms Review

**Reviewed:** 2026-12-16  
**Status:** High-risk compliance hold; written clarification required  
**Scope:** SHIT's Spotify API integration, persisted Spotify-derived data, Library enrichment, Daily automation, and proposed listening-history ingestion.

> This is an engineering risk review, not legal advice or a formal interpretation from Spotify. The official terms and policy control. Re-check the live documents before any future Spotify implementation.

## Executive decision

**Do not implement the proposed Spotify recently-played importer at 30-minute intervals (or any other interval). Do not add new Spotify-derived content to the permanent Library, and do not feed Spotify Content into ChatGPT or another AI-assisted development/analysis tool, while this review is unresolved.**

The technical polling design is not the blocker. The current Developer Terms restrict persistent storage of Spotify Content and its use in AI-assisted development tools. The Developer Policy published for **7 January 2027** additionally prohibits agent/assistant applications, analysis of Spotify Content for derived metrics or user profiles, and AI ingestion/training. These restrictions overlap directly with SHIT's proposed and existing product design.

Spotify Premium does not create an exception to these restrictions. Premium is relevant to streaming eligibility; it does not authorize permanent catalogue storage, analytics, AI processing, or an assistant integration.

The hold is deliberately conservative. It is not a legal conclusion that every existing SHIT operation is prohibited. Spotify must clarify the intended private/personal use case in writing before we resume affected functionality.

## Official documents reviewed

1. [Spotify Developer Terms](https://developer.spotify.com/business/documentation/terms) — page last updated **8 December 2026**.
2. [Spotify Developer Policy](https://developer.spotify.com/policy) — states it is effective **7 January 2027**.

### Current Developer Terms — concerns already present

The current Terms define **Spotify Content** broadly, including metadata, playlists, and user data. Relevant provisions include:

- **Section IV.2.1:** prohibits scraping/automated collection from the Spotify Platform or Service, and using Spotify Content to train, fine-tune, improve, or otherwise ingest into an AI model.
- **Section IV.3:** generally prohibits persistent copies, storage, aggregation, compilations, or databases of Spotify Content, except as otherwise expressly allowed. Temporary storage is limited to what is essential for immediate SDA operation and must be deleted when that need ends. Local caching is narrowly limited to temporary metadata/cover-art caching or specified conditional downloads.
- **Section IV.4:** permits AI-assisted development tools to receive Spotify Platform documentation, sample materials, and APIs solely to help develop the SDA; it prohibits inputting other Spotify Content into such tools. It also restricts retention and further disclosure of platform elements transmitted to those tools.
- **Section V:** requires data minimization, appropriate consent and security, a disconnect mechanism, and deletion of Spotify Personal Data within five days after account disconnection or an instruction to stop processing. It also requires an end-user agreement and privacy-policy disclosures.

These clauses mean the existing long-lived Spotify snapshot and canonical-Library storage patterns need a field-by-field retention and permission review. Do not assume that an API response is eligible for permanent storage merely because the endpoint is official.

### Developer Policy effective 7 January 2027

The new policy adds particularly direct restrictions:

- **Section III.3:** says not to create an agent or assistant, including an AI agent or AI assistant.
- **Section III.13:** prohibits analyzing Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, benchmarking, usage statistics, user metrics, or user profiles.
- **Section III.14:** prohibits scraping/automated collection and use of Spotify Content to train or otherwise ingest into an AI model. The scope of this wording for ordinary scheduled API requests needs written clarification from Spotify; do not assume polling is exempt.
- **Section VI.3:** explicitly reserves the term **“Wrapped”** as Spotify's trademark and prohibits using it for an application, feature, product, service, or promotion without prior written permission.
- **Section II.4:** requires attribution and a link back to the applicable Spotify content when displaying Spotify metadata or cover art.

The policy does not state a personal-use exemption for the agent/assistant or analytics prohibitions.

## SHIT implementation surface found in the source/documentation audit

This is an initial source-path inventory, not a complete endpoint-by-endpoint legal audit.

| Area | Repository surface | Observed data/action boundary | Review concern |
|---|---|---|---|
| Reference-library snapshots | `scripts/spotify/spotify_reference_library.py`; `assistant_data/spotify/`; `.github/workflows/spotify-reference-library.yml` | Reads accessible playlists and persists playlist/item snapshots; the collector maps names, IDs, album/artist context, duration, external IDs and playability fields. It also writes canonical Library source/identity context and playability observations. | Persistent Spotify Content and playlist databases. |
| Canonical Library integration | `scripts/music/sync_music_library.py`; `scripts/music/music_library.py`; `scripts/music/music_evidence.py` | Spotify-ID discovery candidates and Spotify catalogue evidence can be merged into canonical song/artist/album records. | Permanent mixed-source records require exact provider provenance and a lawful retention basis; Spotify-derived fields must not be silently treated as independent-source data. |
| Playability | `project/goals/spotify-playability/`; `scripts/music/metadata_freshness.py`; `scripts/spotify/spotify_reference_library.py` | Market-scoped Spotify playability observations are persisted; a bounded Get Track refresh planner exists. | Further Spotify GET refreshes and persistence are on hold pending clarification. |
| Tricky Daily | `scripts/spotify/spotify_daily_cycle.py`; `scripts/spotify/spotify_discovery.py`; `project/goals/tricky-daily/` | Spotify catalogue search participates in discovery/curation; playlist automation can publish a selected track order and update descriptions/state. | Assistant/agent functionality, automated API collection, and derived recommendation/feedback processing require explicit review. |
| Playlist controls and feedback | `scripts/spotify/spotify_playlist_cloud.py`; `scripts/spotify/spotify_playlist_manager.py`; related playlist state/audit files | Reads and controls user playlists, queries saved-item state, and records operation/feedback state. | User control through an assistant and persistent playlist/user data require clarification. |
| Discovery intake | `project/goals/discovery-recommendations/`; `assistant_data/recommendations/discovery_candidates.json` | Candidate events may carry Spotify identifiers and catalogue evidence before canonical Library sync. | Candidate exposure must not become listening or preference evidence; Spotify-derived candidate content must not be sent to AI analysis. |
| Scheduled data refresh | `.github/workflows/update.yml`; `.github/workflows/enrich-music-metadata.yml`; `.github/workflows/spotify-daily-midnight-cycle.yml`; `.github/workflows/spotify-playlist-manager.yml` | Scheduled/manual workflows combine Spotify reads, playlist operations, Last.fm ingestion, enrichment and repository writes. | Exact workflow/API inventory and operational pause decision remain outstanding. |

## Source-of-truth and enrichment boundaries

- **Last.fm:** `data/scrobbles.json` remains the historical listening archive. Its scrobbles must remain distinguishable from Spotify playback observations, Spotify playlist membership, discovery candidates, and saved/liked state.
- **Independent music metadata:** MusicBrainz, Discogs, Last.fm catalogue endpoints, and other providers may be considered only under each provider's own terms, rate limits, attribution, and retention rules. No provider should be treated as automatically safe or interchangeable.
- **Canonical Library:** preserve artist, album, and song/recording identity separately. Every field must retain source, timestamp, confidence, and evidence. Spotify-derived values must not be relabelled as MusicBrainz/Discogs/Last.fm evidence.
- **Unknown remains unknown:** do not fabricate metadata or infer listening, liking, or playability from playlist membership or discovery exposure.

## Immediate engineering hold

Until Spotify provides written clarification or an authorized compliance path is established:

1. Do not build or schedule a Spotify recently-played importer, including the proposed 30-minute polling design.
2. Do not add new Spotify-derived catalogue fields, playlist snapshots, playability observations, or listening/usage metrics to persistent SHIT storage.
3. Do not send Spotify Content (including titles, artist/album metadata, playlist contents, IDs, user data, or derived Spotify data) to ChatGPT, AI coding agents, or other AI analysis tools.
4. Do not dispatch manual Spotify workflows or perform live Spotify API/playlist operations as part of this review.
5. Do not delete existing records yet. First inventory field provenance and retention requirements, then prepare a separate backup-protected cleanup plan for owner review.
6. Keep Last.fm listening analytics and independently sourced enrichment separate from Spotify data.
7. Treat the planned “Wrapped” feature name as blocked unless Spotify grants prior written permission.

**Important operational limitation:** this documentation review does not disable existing GitHub Actions schedules, workflow dispatch, auth, or Spotify API access. The repository's existing Spotify-connected workflows may still be enabled. A separate owner-reviewed operational change is required to pause them; do not mistake this documentation hold for a runtime kill switch.

## Required next decisions

1. Ask Spotify for written guidance covering this exact private/personal use case: assistant/agent interaction, playlist management, scheduled API access, persistent playlist/catalogue snapshots, personal listening analytics, metadata enrichment, and AI-assisted development-tool handling.
2. Decide whether to pause existing Spotify-connected workflows before 7 January 2027 while that request is pending. This must be implemented and verified separately; no workflow trigger or permission was changed in this review.
3. Complete a content-free inventory of every Spotify API endpoint, workflow, scope, storage location, retention period, and consumer. Do not inspect or export actual Spotify-derived records into AI tools.
4. Classify existing Library fields by provider provenance and prepare a user-reviewed, backup-protected retention/deletion plan.
5. Continue multi-source Library enrichment only with sources whose terms permit the intended storage, analysis, and use.
6. Revisit the proposed Spotify listening ingestion only if Spotify confirms in writing that the use case is permitted.

## Audit record

- Mainline inspected: `14141cebf037ab84e06d26774ec4908621362f3d`.
- Policy and Terms pages were checked on 2026-12-16.
- Repository source inspection found the paths listed above. A GitHub commit-diff response also included existing Spotify-derived record fields in the AI review context; no Spotify API request was made. Treat this as a possible AI-tool handling concern and avoid further content-bearing record retrieval pending clarification.
- No Spotify API calls, playlist writes, workflow dispatches, credential changes, data deletion, or runtime changes were performed.
- Buddy's scheduled documentation run for 2026-12-16 was pending at the time of this review; its scheduled time is 09:00 America/New_York.
