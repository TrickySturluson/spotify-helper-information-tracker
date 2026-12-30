# Boots — 2026-12-30 Library / Playback Compliance Revalidation

**Reviewed:** 2026-12-30  
**Current main evidence:** repository main had new owner-authored compliance/activity commit `8f78f6210d286e43e7fe5010540173f60619abeb` and same-day Daily staging/after-snapshot/cycle commits. This note does not modify or evaluate Daily behavior; that lane remains Jockey-owned.  
**Scope:** source, schemas, workflow definitions, documentation and official public policy only. No Spotify-derived user records, playlist items, snapshots, playback rows, cover art, credentials or provider responses were opened. No Spotify/Last.fm calls, workflow dispatches, playlist writes, deployments, data migration/deletion or runtime changes were performed.

## 1. Current policy revalidation

Spotify's official 2026-12-08 announcement says the updated Developer Terms and Policy apply to existing developers from **2027-01-07**, and all existing/new apps must comply by then. Personal tier permits up to five users; this is an access tier, not a waiver of the substantive restrictions. The official policy page currently states an effective date of 2027-01-07.

Relevant explicit text in the current official documents:

- **Policy I.13:** do not analyse Spotify Content or the Spotify Service for any purpose, including creating derived listenership metrics, benchmarking, functionality, usage statistics, user metrics or user profiles.
- **Policy I.14:** do not crawl/scrape or otherwise use automated means to view, access or collect information; also prohibits use of Spotify Content/Platform for AI training or ingestion.
- **Terms IV.2.1:** prohibits scraping/automated retrieval and AI ingestion.
- **Terms IV.2.4.1:** prohibits tools that retrieve, duplicate or index portions of Spotify Service/Content, expressly including playlist data.
- **Terms IV.3.1:** generally prohibits persistent copies, storage, aggregation, compilations and databases of Spotify Content; permits temporary storage only to the extent essential for immediate SDA operation/performance/delivery and requires prompt deletion once that need ends.
- **Terms IV.3.2:** narrowly limits local caching to temporary metadata/cover-art caching for strict performance/functionality needs or Conditional Downloads.
- **Terms IV.4:** permits only Spotify Documentation, Sample Materials and APIs as inputs to AI-assisted development tools for SDA development; other Spotify Content must not be input.
- **Policy I.9:** allows transfer of a user's personal data or metadata of the user's own playlists to another service. This narrow exception does not expressly resolve recurring collection, item-level snapshots, persistent backups, broad catalogue indexing or assistant classification.
- **Terms V.7–8:** Spotify Personal Data processing and deletion/disconnection obligations apply independently of the general Content-storage rule.

The policy does not say that private, local-only, user-triggered or non-commercial analysis is exempt. The exception for personal data transfer is not a general archive permission. No written Spotify answer specific to SHIT was found in the reviewed repository evidence.

Official sources:
- https://developer.spotify.com/policy
- https://developer.spotify.com/terms
- https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers

## 2. Rechecked source and workflow map (code only)

| Surface | Current source evidence | Data / persistence path | Current status |
|---|---|---|---|
| Reference playlist catalogue and snapshots | `scripts/spotify/spotify_reference_library.py`; `scripts/spotify/spotify_playlist_manager.py`; `.github/workflows/spotify-reference-library.yml` | `GET /me/playlists`, `GET /playlists/{id}`, `GET /playlists/{id}/items`; snapshot IDs, playlist/track/artist/album IDs and names, URIs, positions, duration and added-at context. Workflow schedules daily at 06:13 UTC and permits manual dispatch; commits `assistant_data/spotify/` and `assistant_data/music/library/`. | **CLARIFICATION REQUIRED** — Policy I.9's own-playlist metadata transfer exception vs Terms IV.2.4.1/IV.3.1 and Policy I.14 for recurring item retrieval/indexing and persistent snapshots. |
| Playlist manager backups and mutations | `scripts/spotify/spotify_playlist_manager.py` | `playlist_backups/`; manager reads playlist/items, uses snapshot ID preconditions, and includes POST/PUT/DELETE playlist item operations and playlist creation/metadata updates. | **CLARIFICATION REQUIRED** — persistent before/after copies and automation/assistant role. API write capability is not policy permission. Manual UI handoff is conservative fallback pending answer. |
| Playability | `scripts/spotify/spotify_reference_library.py`; `scripts/music/music_library.py` | Fields include requested/returned Spotify IDs, linked-from ID/URI, `is_playable`, restriction reason, market, checked-at, playlist snapshot reference. Persisted under Music Library song evidence as `spotify_playability`, including latest-by-market/history. Bounded refresh function and snapshot backfill exist. | **CLARIFICATION REQUIRED** — current answer vs recurring refresh and persistent market history under Policy I.14 and Terms IV.3.1/IV.3.2. |
| Canonical Library | `scripts/music/music_library.py` | `assistant_data/music/library/`; independent MBIDs/ISRC/source IDs coexist with Spotify IDs/URIs and playability evidence. | **RECOVERABLE BY REDESIGN** — retain independent entity core; strictly segregate Spotify aliases/observations and do not treat mixed rows as independent. |
| Spotify playback tracker | `scripts/spotify/spotify_playback_tracker.py` | Polls `GET /v1/me/player`; appends track/artist/album identity, progress/duration and observation timing to `playback_data/segments.jsonl`. | **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived listening metrics — Policy I.13 expressly bars derived listenership metrics/usage statistics. Local processing does not change the source or purpose. |
| Playback analytics | `scripts/analytics/build_playback_analytics.py` | Reads `playback_data/segments.jsonl`; writes overview, artist, track, monthly/daily summaries and manifest under `assistant_data/playback/`. | **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived analytics under Policy I.13. Preserve separate Last.fm history analytics, never label them as Spotify playback duration. |
| General similar-artist discovery | `scripts/spotify/spotify_discovery.py::_lastfm_similar` | Calls Last.fm `artist.getSimilar`; local profile and candidate logic then feeds discovery. Any later Spotify resolver output is a distinct provenance stage. | **RECOVERABLE BY REDESIGN** — this is a Last.fm access/cost issue, not a Spotify policy permission. Replace with local similarity over independent profiles/tags/genres and independent open data. Do not use Spotify lookup results as independent profile inputs. |
| Playlist-fit / recommendation scoring | `scripts/spotify/spotify_discovery.py` and downstream recommendation data | Local scoring consumes artist profiles, track features, familiarity and feedback; source mix must be checked per field. Spotify-derived playlist/feedback/playback inputs are not independently clean. | **RECOVERABLE BY REDESIGN** — score only independently sourced metadata, Last.fm-derived history, and explicit user-authored preferences. Do not use Spotify Content to build or validate metrics. |
| Library freshness review | `.github/workflows/library-freshness-review.yml` | Weekly Sunday 09:17 UTC; documented as local structural health/confidence/freshness review, no Spotify calls or playlist writes. | **UNAFFECTED** while it remains a zero-provider, read-only local review. Any Spotify refresh addition changes this status. |

### Field-lineage caution

The same playlist response feeds both canonical-looking song ingestion and explicit playability observation. A MusicBrainz key on a row does not cleanse Spotify-sourced name/album/duration/alias fields. Likewise, a Last.fm discovery seed resolved later through Spotify must not be written back as independent metadata. Keep provenance at field level, not just row/provider level.

## 3. Workaround comparison

| Candidate | What it can preserve | What it cannot preserve / caveat | Cost and maintenance |
|---|---|---|---|
| Last.fm scrobble history | Historical plays, artist/track frequency and date trends sourced from Last.fm; local familiarity and listening profiles. | Not exact Spotify playback progress/duration, playlist membership, saved state, or a reconstruction of Spotify events. Last.fm API key/method access is independently constrained; do not assume every read method remains free. | No paid service if existing permitted access remains available; maintain separate provenance and respect Last.fm terms/rate limits. |
| MusicBrainz core data | Independent artist/release/recording identity, relationships and selected metadata. Core data is CC0; supplementary data has CC BY-NC-SA obligations. | Not a playability or Spotify catalogue source; coverage and matching ambiguity vary. Never seed it with prohibited Spotify-derived records and call the output independent. | Free non-commercial API; no API key, meaningful User-Agent, maximum one request/second. Bulk replication has separate licensing and operations constraints. |
| Local independent-profile similarity | Similar artists from co-occurrence/genre/tag/relationship signals in independently sourced profiles and Last.fm history. | Less global coverage/novelty than a hosted similarity graph; quality depends on independent seed corpus. | No paid API; compute locally; add deterministic synthetic tests and provenance assertions. |
| User-authored lists and files | Preferences, manually curated seed artists, local library inventory, explicitly supplied non-Spotify data. | User export of Spotify Content is not a blanket permission to ingest/archive/reprocess it; Policy I.9 only addresses a narrow transfer purpose. | No API cost; manual effort and clear origin tracking. |
| Manual Spotify UI handoff | User can search, check current availability and make playlist edits directly in Spotify without SHIT collecting content. | No automated validation, exact recovery snapshots or one-click automation. This is a conservative product fallback, not a confirmed blanket exemption for any assistant. | No service cost; user effort. |
| One-off Spotify API operation | Potentially useful for an immediate operation strictly necessary to deliver a permitted SDA. | Policy I.14 and Terms IV.2.4.1 leave automated access/collection and agent/assistant applicability unresolved; user-triggered/ephemeral does not itself establish permission. | No paid API assumed; do not implement as a workaround until written clarification. |

MusicBrainz evidence:
- API: https://musicbrainz.org/doc/MusicBrainz_API
- Rate limiting: https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting
- Data licence: https://musicbrainz.org/doc/About/Data_License

## 4. Implementation boundary and acceptance plan

This revalidation is **documentation-only**. It does not change runtime behavior, workflows, data, retention or provider access. No new protective code was necessary to produce this report, and this report does not imply existing persistent data is approved for indefinite retention.

Recommended next technical sequence (after report/design sign-off within the standing mandate):
1. Build/extend synthetic field-provenance tests for independent-core vs Spotify-only aliases and mixed-source contamination.
2. Audit every consumer of `spotify_playability`, Spotify aliases and playback summaries before any schema/runtime separation; do not migrate existing records in this report phase.
3. Implement local similarity from independent artist profiles with deterministic fixtures, and remove the general-discovery Last.fm read dependency only as an authorized compliance redesign after verifying its current source/terms.
4. Keep Spotify snapshot, playability, search, write and assistant classification as explicit Spotify clarification questions; do not claim ephemeral/manual operation is automatically permitted.
5. Keep Last.fm-only listening reports separately named and tested against synthetic Last.fm fixtures. Explicitly assert that no Spotify playback rows are used.

**Unresolved Spotify questions:** (a) Does Policy I.9 permit a user's own playlist metadata to be collected through authorized API requests and stored as a local change-history/rollback snapshot, and for what exact duration/fields? (b) Does Policy I.14 prohibit scheduled authorized Web API requests that only refresh an existing user's playlist metadata/playability, or is this ordinary SDA operation rather than automated collection? (c) Does Policy I.3's agent/assistant prohibition apply to a private, single-owner, deterministic personal tool that proposes or executes playlist changes? (d) Are single user-initiated, ephemeral catalogue/playability checks permitted when no content is retained or analysed? Please answer for exact clauses and scenarios, not merely tier eligibility.

## 5. Next action and evidence status

**Boots next:** finish the independent-profile similarity replacement design and tests, then audit remaining playability and mixed-source Library consumers using source/schema/tests only. Do not edit Jockey-owned Daily files.  
**Buddy next:** review this addendum and incorporate only supported conclusions into the consolidated matrix; preserve unresolved questions rather than silently converting them into permissions.

This is a source-level report, not a legal opinion, Spotify approval, compliance certification, production verification or statement that existing data can be retained indefinitely.
