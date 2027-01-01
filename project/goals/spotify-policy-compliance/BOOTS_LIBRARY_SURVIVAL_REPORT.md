# Boots — Library, Playback, Playability & Analytics Survival Report

**Prepared:** 2026-12-16  
**Policy effective date:** 2027-01-07 for existing apps  
**Evidence baseline:** main `db5a36fc6ef8fcaac9931024bd5fafb69831d5c9`  
**Phase:** feature-survival research and workaround design only  
**Data boundary:** source, schema, workflow, endpoint names/field mappings and synthetic logic only. No Spotify-derived user records, playlist contents, listening histories, cover art, snapshots, or canonical generated records were opened or ingested. No provider calls or writes were made.

> This is a technical risk assessment, not legal advice or Spotify permission. “Status” describes the capability under the currently published terms, not a permanent retirement decision.

## 1. Executive conclusion

The user-valued Library, listening-history analysis, metadata enrichment and playlist planning can largely survive, but the Spotify-dependent implementation cannot simply be moved to local code, relabelled, exported, or reconstructed from Last.fm and called compliant.

The strongest survival architecture is:

1. **Listening truth:** keep Last.fm scrobbles as a separately sourced historical listening record, subject to Last.fm's own terms and access limits. Never use it to reconstruct Spotify playback events, saved state, playlist membership or Spotify-derived metrics.
2. **Canonical music identity:** use MusicBrainz recording/release/artist IDs and independently sourced identifiers such as ISRC only where obtained from an independent source. Keep entity identity separate from provider aliases; do not promote Spotify IDs or Spotify metadata into a permanent canonical index.
3. **Independent enrichment:** MusicBrainz and other providers may enrich records only under their own licences, rate limits and field-level provenance. A provider name on a field does not cleanse Spotify-derived input.
4. **Analysis:** calculate listening trends, familiarity and recommendations from independently sourced Last.fm history and independent metadata. Keep Spotify playback-progress analytics out of the replacement.
5. **Spotify interaction:** playlist operations, current playability and catalogue resolution remain a separate, unresolved boundary. A manual Spotify UI handoff is the conservative fallback. Do not assume that private, local, user-triggered or ephemeral operation is automatically exempt.

No data migration, deletion, workflow disabling, provider operation or runtime change is part of this report.

## 2. Official policy anchors and evidence quality

Official sources checked 2026-12-16:

- [Spotify Developer Policy](https://developer.spotify.com/policy), effective 2027-01-07.
- [Spotify Developer Terms](https://developer.spotify.com/terms), version 11, effective 2027-01-07.
- [Spotify announcement of December 8, 2026](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers).

Relevant provisions:

| Provision | Published text / consequence | Evidence class |
|---|---|---|
| Terms IV.2.1 | Prohibits scraping/automated collection and use of Spotify Content to train, improve or otherwise ingest into AI models. | Explicit text |
| Terms IV.3.1 | Generally prohibits persistent copies, storage, aggregation, compilations and databases of Spotify Content; temporary storage is only for immediate SDA operation and must be promptly deleted. | Explicit text |
| Terms IV.3.2 | Local caching is narrowly limited to temporary metadata/cover-art caching or specified conditional downloads. | Explicit text |
| Terms IV.4 | Only Spotify documentation, sample materials and APIs may be input to AI-assisted development tools for SDA development; other Spotify Content must not be input. | Explicit text |
| Terms V.7–8 | Spotify Personal Data may be processed only as necessary for the SDA; disconnection must be available and data deleted/no longer requested or processed within five days after disconnection or an instruction to stop. | Explicit text |
| Policy III.3 | Prohibits creating an agent or assistant, including an AI agent or AI assistant. | Explicit text; applicability to a private owner-operated personal tool is unresolved |
| Policy III.9 | Allows a user to transfer their personal data or metadata of their own playlists to another service. | Explicit narrow exception; interaction with storage clause is unresolved |
| Policy III.13 | Prohibits analysing Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics, user metrics or user profiles. | Explicit text |
| Policy III.14 | Prohibits automated means to view/access/collect information and AI ingestion. | Explicit text; how normal authorized Web API requests fit is unresolved |
| Policy II.4 | Displayed Spotify metadata/cover art needs Spotify attribution and links back; metadata/cover art cannot be offered as a standalone service. | Explicit text |
| Policy VI.3 | “Wrapped” is reserved as Spotify's trademark absent prior written permission. | Explicit text |

No authoritative written Spotify clarification was found in the repository evidence reviewed for this lane. Community posts are not permission. The private/personal-use licence in Terms III.1.1 does not expressly override the restrictions above.

## 3. Feature survival matrix

Each user-visible behavior has exactly one current status.

| Behavior | Status | User-visible survival |
|---|---|---|
| Last.fm historical scrobble archive and independent plays/time trends | **UNAFFECTED** | Preserve as Last.fm-sourced history, with Last.fm terms/access controls and strict provenance separation. |
| Local Last.fm-derived familiarity, artist/track rankings and taste trends | **VIABLE WITH CONDITIONS** | Continue only from Last.fm records and independently sourced metadata; never blend Spotify playback, playlist or saved-state evidence. |
| Independent artist/album/recording metadata enrichment | **VIABLE WITH CONDITIONS** | Keep if source terms permit use, storage and derived fields; record provenance and never pass Spotify Content/identifiers as lookup inputs without a confirmed exception. |
| Canonical song/artist/album Library identity | **RECOVERABLE BY REDESIGN** | Preserve entity model and independent IDs; separate/remove Spotify-only aliases and observations only after an approved, provenance-aware retention plan. |
| Spotify reference-library catalogue of account playlists | **CLARIFICATION REQUIRED** | Playlist metadata transfer exception may apply to the user's own playlist metadata, but broad account-wide collection, item-level content and indefinite archive storage are not clearly authorized. |
| Dated playlist snapshots and change/removal history | **CLARIFICATION REQUIRED** | Exact historical contents are useful for recovery but persistent Spotify Content storage is restricted. Transfer exception and immediate-operation/rollback duration need written interpretation. |
| Spotify playability by market and freshness history | **CLARIFICATION REQUIRED** | Current availability lookup may be useful, but periodic automated requests and persistent market-scoped observations are high-risk under III.14 and IV.3.1. |
| Spotify playback tracker and progress deltas | **NO REALISTIC ROUTE CURRENTLY KNOWN** | The feature's purpose is to analyse Spotify playback state; III.13 directly prohibits derived listenership metrics. Local-only sampling does not remove the source/purpose. |
| Spotify-derived playback analytics by track/artist/day/month | **NO REALISTIC ROUTE CURRENTLY KNOWN** | Exact Spotify-derived listening-time metrics are blocked by III.13. Last.fm analytics remain a different, recoverable capability, not a substitute for reconstructing Spotify playback. |
| Library freshness planner for independent provider fields | **VIABLE WITH CONDITIONS** | Keep only when planning from independently sourced field timestamps and providers; do not schedule Spotify refreshes or persist Spotify availability without clarification. |
| General similar-artist discovery through Last.fm `artist.getSimilar` | **RECOVERABLE BY REDESIGN** | The endpoint is no longer in the free-method set announced by Last.fm for Dec 1; replace with local similarity over existing independent artist profiles and/or independent open data. |
| Playlist-fit scoring using Spotify playlist contents/Spotify Content | **RECOVERABLE BY REDESIGN** | Rebuild scores from independent tags/audio descriptors and explicit user-authored preferences; never train/score on Spotify playlist content under III.13. |
| Spotify candidate search and current catalogue matching | **CLARIFICATION REQUIRED** | Candidate discovery may be useful but normal API search and automated resolution intersect III.14; use manual Spotify UI search as conservative fallback. |
| Playlist sequencing/change planning independent of Spotify content | **RECOVERABLE BY REDESIGN** | Keep sequence algorithms over independent metadata and explicit user instructions; output a proposed plan without ingesting Spotify snapshots. |
| Automated Spotify playlist mutation with persistent before/after backups | **CLARIFICATION REQUIRED** | API write + assistant operation and persistent recovery snapshots intersect III.3, III.14 and IV.3.1. Manual UI execution is fallback pending clarification. |
| Spotify auth/read-only health checks | **CLARIFICATION REQUIRED** | Minimal user-initiated check may be necessary operationally, but scheduled access and SDA/assistant classification need Spotify clarification. |

## 4. Source-level implementation map (content-free)

### A. Reference library, snapshots and playability

**Sources**
- `scripts/spotify/spotify_reference_library.py`
- `scripts/spotify/spotify_playlist_manager.py`
- `scripts/music/music_library.py`
- `scripts/music/metadata_freshness.py`
- `.github/workflows/spotify-reference-library.yml`
- `.github/workflows/library-freshness-review.yml`

**Endpoint/action families found in code**
- Account playlist enumeration through `GET /me/playlists` (wrapper pagination).
- Playlist metadata and item pages through `GET /playlists/{id}` and `GET /playlists/{id}/items`.
- Playlist snapshot identity via Spotify `snapshot_id`.
- Track fields mapped include Spotify track/artist IDs and URIs, names, album context, duration_ms, ISRC/external_ids, playlist position and playlist identity; playability mapping includes is_playable, market, linked_from/requested/returned IDs and observation timestamps.
- The manager also invokes playlist mutation endpoints (PUT/POST/DELETE on `/playlists/{id}/items`, and playlist metadata updates) and records before/after recovery snapshots.

**Persistence and consumers**
- Reference catalogue and per-playlist files under `assistant_data/spotify/`.
- Snapshot/history and playability observation outputs feed discovery, removal baselines, canonical Library sync and freshness planning.
- `music_library.py` maintains Spotify-ID aliases and persistent `spotify_playability` evidence.
- Playlist manager persists recovery snapshots under `playlist_backups/`, state and audit files. Those paths are not opened here.

**Classification rationale**
- Terms IV.3.1 is the direct blocker for long-lived catalogue/snapshot databases.
- Policy III.9 gives a narrow own-playlist metadata transfer allowance, but does not clearly settle all item content, snapshots, backups, cross-playlist catalogues or retention.
- III.14 makes scheduled collection a separate concern.
- The manager's backup design is valuable engineering, but its value does not itself create a policy exception.

### B. Playback sampling and analytics

**Sources**
- `scripts/spotify/spotify_playback_tracker.py`
- `scripts/analytics/build_playback_analytics.py`
- Output contracts named in source: `playback_data/segments.jsonl`; analytics summaries under `assistant_data/playback/`.

**Endpoint and fields**
- Tracker polls `GET https://api.spotify.com/v1/me/player` under `user-read-playback-state`.
- It records track identity (Spotify ID, artist/title context), duration_ms, progress_ms and sampled timestamps, then calculates progress deltas between samples.
- Analytics aggregates measured intervals into track/artist/time summaries.

**Persistence/retention**
- Append-only local JSONL playback segments; derived overview/artist/track summaries.
- No separate scheduled workflow for the local tracker was identified in the source reviewed; it is an invoked local sampler. The analytics builder is a local transformation over its persisted segment file.

**Classification rationale**
- Policy III.13 expressly names derived listenership metrics and user metrics. This is a direct textual blocker for the Spotify-derived analytics purpose.
- Moving the same processing to local-only, user-exported input, a private repo or a one-off run changes location/frequency, not source or analytic purpose. No explicit exception for those patterns was found.
- This report does not inspect the segment file or analytics outputs.

### C. Canonical Music Library and discovery

**Sources**
- `scripts/music/music_library.py`
- `scripts/music/discovery_ingestion.py`
- `scripts/music/metadata_freshness.py`
- `scripts/spotify/spotify_discovery.py`
- `scripts/spotify/spotify_listening_trends.py`
- `assistant_data/music/library/**` (path/schema family only; records not opened)
- `assistant_data/recommendations/**` (path/schema family only; records not opened)

**Observed code contracts**
- Canonical Library supports song/artist/album entities, recording MBIDs, ISRCs, provider source IDs and Spotify ID aliases.
- Spotify discovery intake maps Spotify IDs/URIs, artist/title, duration and ISRC into candidate records.
- Music Library has a Spotify playability evidence merge path and persistent Spotify-ID index.
- General discovery calls Last.fm `artist.getSimilar`; Daily's separate local genre route is owned by Jockey and is not changed here.
- Spotify Search is used for candidate retrieval in the discovery code. Search results include catalogue identity/metadata and popularity where returned; missing popularity is explicitly not treated as zero.
- Local ranking uses Last.fm-derived familiarity plus other candidate/playlist evidence; where Spotify-derived playlist themes, liked state, or catalogue fields are consumed, the combined scoring path needs to be split.

**Downstream consumers**
- Canonical song resolution, artist/album enrichment, freshness plans, playlist candidate ranking and previews.
- Exact record-level consumers and schema migration requirements must be checked before any future implementation; this report does not inspect generated Library records.

**Classification rationale**
- Independent entity model, MBID identity and independently sourced metadata are salvageable.
- Persistent Spotify aliases and playability fields need a field-level retention decision; do not treat a mixed record as wholly independent because some fields came from MusicBrainz.
- Spotify-content-derived scoring is blocked by III.13 even when ranking runs locally.

### D. General discovery and Last.fm

**Source**
- `scripts/spotify/spotify_discovery.py::_lastfm_similar` calls Last.fm `artist.getSimilar`.
- The same module has a separate local Daily genre discovery route; that route is Jockey-owned and outside this report's implementation scope.

Last.fm's published Nov 26 clarification says existing keys retain scrobbling, Now Playing and authentication methods without Pro from Dec 1; other API methods and new keys require Pro. `artist.getSimilar` is not among the listed free methods. This is an external-provider access constraint, not a Spotify policy rule. No paid API is authorized.

## 5. Workaround investigation and recommended replacements

| Candidate | Feasibility / fidelity | Cost, privacy and maintenance | Assessment |
|---|---|---|---|
| Local similarity over existing Last.fm artist profiles, tags and genre vectors | High for broad artist discovery; lower than Last.fm's dedicated similarity graph for obscure/niche relationships. Can use cosine/Jaccard/weighted overlap and popularity-independent diversification. | No API cost; local compute; quality depends on existing independent-source coverage. | **Best immediate replacement** for general `artist.getSimilar` dependency. Keep scrobble-derived familiarity separate from catalogue evidence. |
| MusicBrainz WS/2 | Strong for artist/release/recording identity and relationships; not a taste/recommendation engine. Free non-commercial access, no API key, meaningful User-Agent, max one request/sec. | No paid service; public queries reveal lookup interest; maintenance/rate-limit discipline required. Large-scale bulk work should use permitted database dumps, not hammer WS. | **Recommended canonical identity source**, subject to CC0 database licensing and field-level source labels. |
| MusicBrainz database dumps | Can support local joins, artist/release relationships and identity without recurring API calls. | Free public data, large download/storage and periodic refresh effort. Verify dump terms/CC0 and attribution expectations for any reused datasets. | Good for local identity graph; not a replacement for personalized listening similarity. |
| ListenBrainz | Independent listening-history platform; export API explicitly supports user history exports for local analysis/import. High fidelity only for listens actually submitted to ListenBrainz. | Free/open ecosystem; requires opt-in account and user token for authenticated endpoints; privacy implications of publishing listening history. | Optional new independent source if owner chooses to use it; **never reconstruct Spotify data** and do not assume it mirrors Last.fm. |
| Existing Last.fm scrobbles | Strong historical listening source already established in SHIT; preserves artist/track counts and trends. | Existing archive can be analyzed locally; Last.fm read API changes restrict methods from Dec 1 unless Pro. No paid tier assumed. | Preserve independently; do not call restricted read endpoints for refresh. Local archive is not a source for Spotify playability, liked state, or playback progress. |
| User-authored metadata/preferences | Excellent for explicit include/exclude, tags, custom mood/theme and sequence constraints. | No provider cost; user effort; keep authored provenance distinct from observed listening. | Strong durable source for preference and playlist-fit logic. |
| User-supplied Spotify export / playlist file | Can help user regain a personal inventory, but Policy III.13 still blocks analytics on Spotify Content and Terms IV.3.1 still governs persistent storage. III.9's transfer exception is narrow and unresolved with storage clause. | One-off, local and private does not itself grant permission. | **Not a general workaround**. Ask Spotify whether own-playlist metadata transfer can be retained and exactly which fields/duration. |
| Manual Spotify UI handoff | Preserves ability to search, verify availability and apply playlist edits without SHIT collecting Spotify content through an automated agent. Loses one-click/automatic execution. | No API cost; user effort; manual verification. | Conservative fallback for Spotify catalogue and playlist operations pending clarification. |
| Ephemeral/user-triggered Spotify API operation | Potentially lower exposure than scheduled collection, but still involves API/automated access and may be an assistant; temporary content must be essential for immediate operation and promptly deleted. | No paid service necessarily; requires strict in-memory boundary and no logs/telemetry containing content. | **Clarification required**, not assumed permitted. |
| AcousticBrainz / GetSongBPM / Discogs / other independent metadata | Could provide selected audio descriptors, release/artist facts or identifiers; coverage varies and each has separate terms/limits. | No paid service assumed. GetSongBPM availability may depend on API key/tier; Discogs has rate limits; AcousticBrainz operational availability and dataset terms require a fresh check before reliance. | Use only after per-provider terms, service availability, field provenance and no Spotify-derived lookup input are verified. No blanket safe-provider claim. |
| Local-only computation over Spotify Content | Does not change the source/purpose for III.13 and does not solve IV.3.1 storage. | Low cost, but policy issue remains. | **Ruled out as a compliance workaround** for Spotify analytics. |

### Best replacement architecture

- **Canonical identity:** MusicBrainz MBID first; independent ISRC/other IDs as corroborating aliases with source-specific evidence.
- **Metadata:** independent providers only, queried by independent identifiers; per-field provenance, timestamp, confidence, licence/terms and provider status.
- **Listening analytics:** Last.fm scrobbles only (and optionally ListenBrainz if explicitly adopted); label the source on every report.
- **Taste model:** local features derived from Last.fm scrobbles and independent artist/recording metadata; explicit user-authored preferences; no Spotify playlist or playback-derived feature.
- **Spotify handoff:** present an independent candidate/sequence plan and let the owner search/apply it manually in Spotify until written clarification supports a narrower API workflow.
- **No Spotify Content in AI tools:** only source code, policy text, schema definitions, workflow YAML, public provider documentation and synthetic fixtures may be used in AI-assisted development.

## 6. Retention, provenance and migration implications

No records were read and no retention operation was performed.

Before any cleanup/migration, a non-AI, content-free inventory must establish for each field family: writer, provider provenance, timestamp, consumers, workflow, purpose, retention location and any mixed-source contamination. Use schema/code inspection and aggregate counts only where those counts are not themselves Spotify-derived content exposed to AI.

Potential classes:
- Spotify playlist metadata/items/snapshot IDs and item ordering.
- Spotify track/artist/album IDs, URIs, names, duration and external identifiers sourced from Spotify.
- Spotify playability flags, market, linked-from identity and observation timestamps.
- Spotify playback state/progress samples and derived listening-time analytics.
- Spotify saved/liked observations and playlist feedback.
- Mixed canonical records containing independent metadata plus Spotify aliases/evidence.
- Spotify API request/audit traces if they contain IDs, search terms or content.

Terms V.7–8 require deletion/no further access to Spotify Personal Data within five days after disconnection or instruction to stop; the exact classification of each stored field and current disconnection/deletion implementation needs Buddy's consolidated review. Terms IV.3.1 also prohibits indefinite persistent Spotify Content storage. Do not create a duplicate backup as a workaround. Any future deletion must be narrow, provenance-aware, policy-grounded and separately reviewed; this report phase authorizes none.

## 7. General discovery backlog (deduplicated)

1. **Local Last.fm-profile similarity engine** — replace general `artist.getSimilar` calls with local similarity over independently sourced tags/genres and existing Last.fm-derived profile facts. Synthetic tests: deterministic ranking, missing tags, sparse profiles, duplicate artist aliases, no network access.
2. **Canonical independent-ID resolution** — audit and specify MBID/ISRC identity precedence without reading generated records; tests for collisions, compilation/re-recording identity, unknowns and provenance.
3. **Provider capability registry** — code-level static registry of provider method, licence/source link, rate limit, required credentials and field families; no runtime provider calls.
4. **Spotify-free playlist plan exporter** — generate a plan from independent candidate metadata and user-authored constraints, with no Spotify IDs/content and no playlist writes. Cross-feature impact must be assessed before implementation.
5. **Library provenance validator** — synthetic fixture tests ensuring no Spotify-sourced field can be silently promoted to independent-source evidence.

No contained feature is shipped by this report; these are research/design candidates. The first is the strongest next task after the current owner-directed report/review phase and confirmation that it does not conflict with peer work.

## 8. Test and acceptance plan

For any future independent replacement:
- Unit tests use synthetic artists/tracks only; never actual user records.
- Verify provider provenance is preserved at field level and unknown remains unknown.
- Assert no Spotify API client is imported/called by independent local analytics.
- Assert no Last.fm paid-only read endpoint is invoked by local similarity.
- Assert deterministic output for identical inputs and stable tie-breaking.
- Verify rate-limit guards and meaningful User-Agent for MusicBrainz network tests using mocks.
- Verify Spotify candidate/playlist/playback data is not accepted as input to replacement analytics.
- Verify output contains no Spotify-derived identifiers, metadata or playback metrics.
- Run the relevant unit suite, static checks, dependency/security scan and exact-head CI before publication.
- Do not dispatch production workflows or make provider calls during testing.

## 9. Decisions / clarification questions for Spotify

Buddy owns the consolidated question register. Boots' lane-specific questions:

1. **Policy III.13:** Is any personal, single-user analysis of the account owner's own Spotify playback progress, playlist membership or saved state prohibited when used only to display that same user's private history and not for marketing, targeting, benchmarking or other users? Does the answer differ for progress deltas sampled by the user versus API playback history?
2. **Policy III.14:** Are ordinary, user-authorized Spotify Web API requests from a personal application considered prohibited automated collection, or is the restriction intended to prohibit scraping/crawling outside supported API usage? Does user initiation change the answer?
3. **Policy III.9 + Terms IV.3.1:** May a user transfer metadata of their own playlists to a private local personal archive, including ordered track membership, playlist IDs/names, snapshot identifiers and timestamps? If yes, which exact fields and what retention period are permitted? Does the transfer exception permit recovery snapshots/rollback records?
4. **Terms IV.3.1:** For an authorized playlist edit, may the SDA retain a minimal before/after snapshot in memory or local storage solely long enough to verify or immediately undo that edit? What deletion deadline applies?
5. **Policy III.3:** Does a private, owner-operated, single-user application with deterministic scripts for discovery/playlist management constitute an “agent or assistant” even if the runtime is not generative AI and does not accept voice/gesture control?
6. **Terms V.7–8:** Which fields in playlist snapshots, track/artist IDs, playability observations, saved-state observations and playback progress qualify as Spotify Personal Data, and what exact disconnect/deletion procedure is required for each?

## 10. Verification and boundaries

- Main baseline observed: `db5a36fc6ef8fcaac9931024bd5fafb69831d5c9`.
- Source files and workflow YAML inspected; generated Spotify records and user data were not opened.
- Official Spotify policy/terms checked 2026-12-16; independent provider documentation reviewed for MusicBrainz and ListenBrainz.
- No Spotify or Last.fm API calls; no provider writes; no playlist operations; no deployments; no credential changes; no data deletion/migration; no workflow disabling.
- No runtime behavior changed.
- This report is a technical lane deliverable, not final consolidated policy approval. Buddy should independently review classifications and merge this evidence into the shared feature-survival matrix.

## References

- [Spotify Developer Policy](https://developer.spotify.com/policy)
- [Spotify Developer Terms](https://developer.spotify.com/terms)
- [MusicBrainz Web Service](https://musicbrainz.org/doc/Web_Service)
- [MusicBrainz API rate limits](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting)
- [MusicBrainz API FAQ](https://musicbrainz.org/doc/MusicBrainz_API)
- [ListenBrainz API documentation](https://listenbrainz.readthedocs.io/en/latest/users/api/core.html)
- [ListenBrainz history export API](https://listenbrainz.readthedocs.io/en/latest/users/api/export.html)
- [Last.fm API access update (official support discussion)](https://support.last.fm/t/api-keys-will-require-pro-from-1st-december/121030)


## 2026-12-22 — Boots revalidation checkpoint

**Scope:** Revalidated official policy publication and repository source/workflow contracts. This is a dated supplement; the original field map and status matrix above remain the lane assessment. No Spotify-derived records, snapshots, listening history, cover art, generated Library data, or playback data were opened.

### Current official policy evidence

The current public [Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms) were rechecked on 2026-12-22. Spotify's 8 December 2026 announcement sets 2027-01-07 as the compliance date for existing apps. The relevant constraints remain:

- Policy III.13 expressly bars analysis of Spotify Content/Service for derived listenership metrics, functionality, usage statistics, user metrics, and user profiles. This is the direct basis for the **NO REALISTIC ROUTE CURRENTLY KNOWN** status for Spotify playback-progress analytics. A local-only computation does not change the source or analytical purpose.
- Policy III.14 bars automated means to view/access/collect information and AI ingestion. The boundary between ordinary authorized Web API use and prohibited automated collection remains unresolved for the relevant personal SDA scenarios; do not assume scheduled polling is permitted.
- Terms IV.3.1 restricts persistent copies, storage, aggregation, compilations and databases of Spotify Content, except as strictly necessary for immediate SDA operation with prompt deletion. This continues to make durable catalogue, snapshot and playability-history retention **CLARIFICATION REQUIRED**.
- Policy III.9 permits transfer of the user's own personal data or own-playlist metadata to another service. It does not expressly settle the exact scope, fields, duration, rollback copies, or interaction with IV.3.1. Do not treat it as blanket authorization for an indefinite local archive.
- Policy II.4 attribution/link requirements apply where Spotify metadata or cover art is displayed. Correct attribution does not cure prohibited storage or analysis.

The current public terms page returned in this check identifies the 8 December 2026 update. No SHIT-specific written determination was identified. The policy effective date is prospective (2027-01-07); the date does not itself grant a grace period for otherwise prohibited collection or establish that existing persisted content may remain indefinitely.

### Repository evidence and boundaries

The workflow catalogue still identifies:
- `.github/workflows/spotify-reference-library.yml`: scheduled/manual reference collection, repository writes for Spotify-derived snapshots, Library context and playability observations; it is not a Spotify playlist mutator.
- `.github/workflows/update.yml`: broad scheduled refresh that includes Spotify reference data and writes repository data outputs.
- `.github/workflows/library-freshness-review.yml`: local-only freshness planning; the documented behavior is no provider request/write.
- `scripts/spotify/spotify_reference_library.py`, `scripts/music/music_library.py`, `scripts/spotify/spotify_playback_tracker.py`, and `scripts/analytics/build_playback_analytics.py`: source-level writer/consumer map remains as described above.

The 2026-12-21 mainline retention-risk checkpoint and 2026-12-22 issue activity show that repository data-refresh activity continued after the report's assessment-only baseline. Commit metadata/workflow documentation is not proof of exact record contents or policy permission. This run did not inspect those records, dispatch workflows, or infer that a successful workflow means a compliant retention basis exists.

### Workaround decision refinement

- **Preserve:** Last.fm-origin scrobbles and analytics as a distinct history source; independent MusicBrainz/other independently licensed metadata with per-field provenance; user-authored preferences; local ranking and playlist sequencing over those independent inputs.
- **Do not reconstruct:** Spotify playback progress, saved/liked state, playlist membership, Spotify IDs, market playability, or Spotify-derived listenership metrics from Last.fm or another source. That would change provenance and meaning rather than preserve the original measurement.
- **Do not treat as cleared:** user-supplied Spotify exports, local-only processing, ephemeral API responses, or a manually initiated API call. Each remains subject to III.13/III.14/IV.3.1 and the unresolved III.9 boundary.
- **Best interim user-facing fallback:** independent candidate/sequence plan plus manual Spotify UI search and execution. This retains discovery and planning value but loses automated catalogue matching, live market availability, and transaction rollback.

### Next lane work

1. Finish field-level provenance review using schemas and source code only; specifically identify any Spotify aliases that enter canonical identity or independent analytics joins.
2. Build the local artist-similarity replacement only from demonstrably independent profile fields and synthetic tests; do not call Last.fm endpoints or use Spotify-derived inputs.
3. Keep any Spotify storage/deletion or workflow intervention separate from this report until the precise field classes and policy basis are documented; no existing data is altered by this checkpoint.

**Verification:** documentation/source-only review; no provider calls, playlist operations, workflow dispatches, deployments, credential changes, data reads, migrations, deletions, or runtime changes. No CI result is claimed.


## 2026-12-24 — Boots source/workflow revalidation

**Verified repository head at start:** `247d577db2525efdb989247d580234e05e65c2c7` (main; 2026-12-24 15:47 UTC). This checkpoint is source/schema/workflow inspection only. The current published Policy and Terms remain scheduled to take effect for existing applications on **2027-01-07**; the 2026-12-08 developer announcement confirms that date. No user records, Spotify Content, playlist contents, snapshots, playback rows or generated data were opened. No provider operation, workflow dispatch, data mutation, deployment or credential operation occurred.

### Newly pinned implementation evidence

| Capability | Source / endpoint / fields | Persistence and downstream path | Policy assessment |
|---|---|---|---|
| Reference playlist catalogue + snapshots | `scripts/spotify/spotify_reference_library.py`; reads playlist pages and playlist-item objects, serializes item position, added timestamp/owner, type, Spotify item ID/URI/name, artist names/IDs, album name/ID and duration; reads snapshot identity and market/playability attributes in the same collector. | `assistant_data/spotify/playlists.json`, `playlists/*.json`, `history/`, `reference_index.json`; collector also writes Library observations through `MusicLibrary`. | **CLARIFICATION REQUIRED** — Terms IV.3.1 persistent-copy/storage rule and Policy III.9 own-playlist metadata transfer exception do not clearly establish that this recurring account-wide archive and its item-level history may be retained as an SDA database. |
| Automated snapshot/removal pipeline | `.github/workflows/spotify-reference-library.yml`; daily `13 6 * * *`, manual dispatch and workflow-file push trigger. It obtains broker token, seeds removal baseline from prior snapshots, runs collector, verifies selected snapshot completeness, compares removals, audits and commits `assistant_data/spotify/`, `assistant_data/music/library/` and removal files. | Snapshot-derived removal baseline/history is persisted and consumed by playlist feedback/curation paths. | **CLARIFICATION REQUIRED** — recurring automated collection is explicit in workflow; exact scope of III.14 “automated means” versus normal documented API access is unresolved, while IV.3.1 storage is a separate issue. |
| Playback progress tracker | `scripts/spotify/spotify_playback_tracker.py`; `GET /v1/me/player`, `user-read-playback-state`; samples current item and progress to estimate played intervals. | Appends `playback_data/segments.jsonl`; `scripts/analytics/build_playback_analytics.py` aggregates track/artist/day/month listening milliseconds into `assistant_data/playback/`. | **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived listening-time metrics — Policy III.13 explicitly prohibits analysis of Spotify Content/Service to create derived listenership metrics, functionality, usage statistics or user profiles. Local execution does not change provenance or purpose. |
| Canonical Music Library | `scripts/music/music_library.py`; canonical identity supports MusicBrainz IDs and name-derived keys, but `safe_id()` explicitly accepts `spotify:` identifiers and row ingestion/alias logic can preserve provider identifiers and observations. | `assistant_data/music/library/` artist/album/song records and index; consumed by library health, metadata freshness, discovery and playlist-fit paths. | **RECOVERABLE BY REDESIGN** — independent identity and independently sourced fields can survive. Spotify identifiers/metadata/playability must remain segregated pending clarification; do not infer that a MusicBrainz ID makes Spotify-sourced fields independent. |
| General similar-artist discovery | `scripts/spotify/spotify_discovery.py`; Last.fm API base `https://ws.audioscrobbler.com/2.0/`, with `artist.getSimilar` still present in the general-discovery path; local profiles are a separate input. | Candidate graph feeds discovery ranking before Spotify catalogue search/resolution. | **RECOVERABLE BY REDESIGN** — replace the paid/blocked Last.fm similarity dependency with a local graph computed only from independently sourced artist metadata/genres or permitted open data. Keep Spotify Search resolution a separate unresolved operation; don't allow Spotify-resolved candidates into durable independent taste profiles. |
| Weekly Library freshness review | `.github/workflows/library-freshness-review.yml`; Sundays `09:17 UTC`; health, confidence, maintenance preview and bounded freshness plan. | Read-only JSON reports uploaded as 30-day GitHub Actions artifacts. The workflow explicitly asserts zero provider requests, zero writes, preview mode and no repairs. | **UNAFFECTED** as currently defined — this is a local structural/freshness planner and its asserted provider/write counts are zero. Reassess if future changes add Spotify refresh requests or persist Spotify-derived observations. |

### Additional findings and boundaries

- The two Library workflows are materially different. The weekly freshness review is a local-only, read-only planner; the daily reference-library workflow is an automated Spotify collector with repository write permission and a commit path. Do not conflate them.
- The snapshot collector's “read-only” description refers to not mutating Spotify playlists; it does **not** mean no repository writes or no persistent Spotify Content.
- A user export/transfer route is not assumed to authorize indefinite server-side retention. Policy III.9 is a narrow transfer allowance, while Terms IV.3.1 independently restricts persistent copies/databases. Ask Spotify whether the exception covers this personal-use archive and the minimum temporary state needed to reconcile/rollback an explicitly requested playlist operation.
- Spotify Personal-tier endpoint availability and Spotify Soloist do not themselves grant permission for automated collection, analytics, persistent catalogue databases or an assistant application. Access tier is not a substitute for policy permission.
- Existing committed records were not inspected. Their provenance, completeness, and retention eligibility remain a data-governance review using schemas/manifests only; this checkpoint makes no claim that any existing record is safe to retain or should be deleted.

### Next smallest Boots actions

1. Finish a field-level provenance matrix from schema definitions and writer call sites only, explicitly identifying mixed rows and every consumer without opening stored records.
2. Design and test (synthetic fixtures only) a local similar-artist replacement with a hard source allowlist that rejects Spotify-derived fields/IDs at ingestion.
3. Keep Spotify Search/catalogue resolution and snapshot retention as clarification-gated; do not perform provider calls or data operations.


## Official policy revalidation — 2026-12-25

**Scope:** Re-read the live official Policy and Version 11 Developer Terms on 2026-12-25. This is a source-text delta check, not a legal opinion or Spotify approval. No Spotify Content, user records, playlist contents, listening history, snapshots or generated Library data were opened.

### Exact clauses that sharpen the Library risk assessment

- **Policy III.13 (explicit):** the current policy still prohibits analysing Spotify Content or the Spotify Service for any purpose, expressly including derived listenership metrics, functionality, usage statistics and user profiles. This continues to support **NO REALISTIC ROUTE CURRENTLY KNOWN** for the Spotify playback tracker and its derived track/artist/day/month listening-time analytics. Local execution, private use and one-off invocation do not change the source or analytic purpose.
- **Policy III.14 (explicit automated-means / AI prohibition):** unchanged wording prohibits automated means to view, access or collect information and AI ingestion. The exact boundary between ordinary necessary documented API operation and automated collection remains an interpretive question; do not treat successful API access as permission.
- **Terms IV.2.4.1 (explicit text; application to the collector is an interpretation):** the current Terms expressly include using a robot, spider, site search/retrieval application or other tool to retrieve, duplicate or index any portion of the Spotify Service or Spotify Content, specifically including playlist data. This is more specific than a generic scraping concern. The scheduled reference-library collector's account enumeration, playlist/item retrieval and durable catalogue/snapshot writes are therefore a high-risk automated retrieval/indexing pattern. The report retains **CLARIFICATION REQUIRED** for the user-visible own-playlist transfer/rollback capability, but the current scheduled broad collector must not be described as presumptively permitted merely because it uses documented endpoints or does not mutate Spotify playlists.
- **Terms IV.3.1–IV.3.2 (explicit):** persistent copies, storage, aggregation, compilations and databases of Spotify Content remain generally prohibited except as otherwise provided; temporary storage must be essential to immediate SDA operation and promptly deleted. Local caching is separately narrow. This continues to block any assumption that dated snapshots, reference catalogues or playability histories may be kept indefinitely.
- **Terms V.7–V.8 (explicit for Spotify Personal Data):** process Personal Data only as necessary and consistent with permissions; provide disconnect and delete/no longer request or process it within five days after disconnection or a stop-processing instruction. This is a separate lifecycle from IV.3.1; do not assume every Spotify Content field is Personal Data or that the five-day rule grants a five-day general content cache.
- **Terms IV.4.1–IV.4.4 (explicit AI-assisted development boundary):** only Documentation, Sample Materials and APIs may be supplied to an AI-assisted development tool solely to develop the SDA, subject to immediate-session/no-training/no-further-disclosure controls. Other Spotify Content is excluded. This report's source/schema-only and synthetic-fixture boundary remains mandatory.

### Status and design consequence

No feature status is upgraded. The reference-library collector and persistent snapshots remain **CLARIFICATION REQUIRED** as user-facing capabilities, but their current scheduled collection/indexing implementation has a materially stronger adverse textual basis under Terms IV.2.4.1 and Policy III.14 than the original report's short summary conveyed. Spotify-derived playback analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13. The local-only weekly freshness planner remains **UNAFFECTED** only while it continues to use local structural metadata and make zero provider requests/writes. Independent Last.fm analytics and independent-source Library identity remain viable only with provenance kept separate through joins and candidate resolution.

### Workaround checkpoint

The strongest no-paid replacement remains: Last.fm-only historical listening analysis; independent MusicBrainz identity/metadata; local similarity over independently sourced artist tags/relationships; user-authored preferences; and a manual Spotify UI handoff for catalogue search and playlist edits pending clarification. A Spotify export, user-triggered call, local-only process or short-lived in-memory result is not treated as an exemption. For any proposed minimal transaction buffer, obtain written confirmation of allowed fields and deletion timing before implementation.

### Next Boots work

1. Complete the schema/writer/consumer provenance matrix using source and schema definitions only; identify mixed records without reading stored records.
2. Build a synthetic-only local-similarity prototype whose input contract accepts only allowlisted independent-source fields and rejects Spotify IDs/metadata.
3. Keep the reference collector, snapshot retention and Spotify resolution questions visible to Buddy/owner; no operational containment is performed by this documentation checkpoint.

**Actions not performed:** no provider calls/writes, workflow dispatch/edit/disable, playlist operation, data migration/deletion, deployment, credential operation or runtime change. No CI or live verification is claimed.


## 2026-12-27 — official-policy revalidation and interpretation checkpoint

**Revalidation date:** 2026-12-27. **Repository head observed before this update:** `710da30d1082765935d4efaa531739ca3947001e`. **Policy effective date remains:** 2027-01-07 for existing applications.

### New primary-source confirmation

The live official [Spotify Developer Policy](https://developer.spotify.com/policy) still states an effective date of 7 January 2027 and contains the relevant prohibitions at III.3, III.9, III.13 and III.14. The official [Developer Terms](https://developer.spotify.com/terms), last updated December 8, 2026, define Spotify Content broadly to include data obtained through the Platform, including metadata, playlists and user data (II); the personal-use licence in III.1.1 is expressly conditional on compliance with the Developer Policy; and the grant in III.1.3 permits access only as necessary for the sole purpose of operating the SDA. These clauses reinforce that “personal”, “private”, “owner-operated” or “local-only” are not standalone exceptions to III.13 or IV.3.1.

The current policy text at III.3 expressly prohibits creating an agent or assistant, including an AI agent or AI assistant. That is a separate application-classification risk from the data-processing restrictions. It remains unresolved whether SHIT's current owner-operated automation is within that definition; there is no SHIT-specific written determination in the evidence reviewed. Do not infer that Personal tier, a private deployment, or ordinary user authorization resolves this question.

### Reconfirmed lane statuses — no status changes

| Behavior | Current status | Revalidation result |
|---|---|---|
| Last.fm-origin listening history and independent analytics | **UNAFFECTED** | Remains a separate source and must not be represented as Spotify playback truth. |
| Local ranking/similarity over independently sourced profiles | **VIABLE WITH CONDITIONS** | Keep every input and persisted field independently sourced; prohibit Spotify-resolved enrichment from flowing back into the independent profile. |
| MusicBrainz/other independent identity and metadata enrichment | **VIABLE WITH CONDITIONS** | Source terms, rate limits, licences and field-level lineage still apply; a cross-provider lookup cannot cleanse Spotify-origin inputs. |
| Mixed canonical Library identity and Spotify aliases | **RECOVERABLE BY REDESIGN** | Independent entity core can survive; Spotify aliases/observations must remain segregated pending retention/permission decisions. |
| Playlist catalogue, snapshots, removals and historical membership | **CLARIFICATION REQUIRED** | III.9's own-playlist metadata transfer exception does not expressly resolve item-level content, automated collection, indefinite archival or IV.3.1 retention. |
| Playability observations and freshness history from Spotify | **CLARIFICATION REQUIRED** | One-time current response vs persisted/recurring observation remains unresolved; no automated refresh or durable observation is presumed allowed. |
| Spotify playback-progress and derived listenership analytics | **NO REALISTIC ROUTE CURRENTLY KNOWN** | III.13 explicitly bars analysis of Spotify Content/Service to create derived listenership metrics/functionality/user metrics. Local-only computation, user export and user-triggering do not change that source/purpose. |
| Last.fm `artist.getSimilar` general discovery call | **RECOVERABLE BY REDESIGN** | This is a Last.fm access-tier/provider issue, not a Spotify policy prohibition; use local similarity over independent profiles or independently licensed/open relationships. |
| Local-only Library freshness planner | **UNAFFECTED** | Preserve the zero-provider-request, zero-write, preview-only contract. |

### Candidate workarounds and fidelity

- **Last.fm scrobbles + local computation:** best no-paid route for historical listening trends, familiarity and taste evolution. It retains scrobble counts/timestamps but not Spotify play-state, exact playback duration, playlist membership, saved-state or market availability. Do not infer those missing facts.
- **MusicBrainz and independently licensed open datasets:** best route for recording/release/artist identity and some relationships. No paid service required; API etiquette/rate limits and each dataset's licence must be honoured. It does not provide Spotify catalogue membership, current Spotify playability or account state.
- **User-provided non-Spotify material:** useful for user-authored tags, preferences, candidate lists and manually maintained planning. A Spotify export remains Spotify-origin material; uploading it, processing locally or keeping it ephemeral does not establish an exception to III.13/IV.3.1.
- **Ephemeral Spotify API operation:** not accepted as a blanket workaround. Terms IV.3.1 limits temporary storage to what is essential for immediate SDA operation and prompt deletion, but III.13/III.14/III.3 still apply. Only a written answer could settle the exact narrowly scoped scenario.
- **Manual Spotify UI handoff:** preserves user agency for playlist edits and current availability checks without SHIT collecting/persisting Spotify Content, but loses automated comparison, history and one-click orchestration. It is a practical reduced-scope fallback, not a confirmed policy safe harbour for a prohibited SDA.

### Engineering vs policy blockers

The Last.fm `artist.getSimilar` 403 is an independent provider-access limitation; replacing it with local similarity is engineering/provider redesign, not a Spotify-policy concession. Daily rotation reliability, stale snapshots, API pagination and auth failures are engineering issues and must not be confused with whether the underlying automated feature is permitted. Conversely, passing tests or successful API access cannot cure III.3/III.13/IV.3.1 concerns.

### Tests and implementation estimates (design-only)

- Provenance firewall: synthetic fixtures with source labels; reject Spotify-origin fields from independent Library/profile writers; test mixed-entity joins and alias isolation. Estimate 2–4 engineering days after owner-approved schema plan.
- Local similarity: deterministic synthetic profiles; compare tag/genre overlap and sparse-data fallback; no provider call in tests. Estimate 1–2 days.
- Last.fm-only analytics: fixtures with scrobble timestamps; verify all outputs are labelled Last.fm and never claim Spotify playback duration. Estimate 2–3 days, excluding any migration of existing data.
- Playlist/playability ephemeral boundary: synthetic response fixtures plus tests asserting no durable writes; do not implement production behavior until Spotify clarification and phase approval. Estimate 2–4 days after decision.
- Snapshot and playback data retention: no data read, copied, deleted or migrated in this checkpoint. Existing-data provenance and retention require a separate narrow assessment; no deletion is authorized by this report.

### Precise clarification questions for Spotify

1. **III.3:** Does a single-owner, private, non-distributed personal utility that uses scheduled GitHub Actions and an owner-controlled backend to perform playlist maintenance and data retrieval constitute an “agent or assistant” under III.3, even when no third-party users are served and no AI model controls Spotify? If yes, is there any permitted non-agent personal SDA architecture for these operations?
2. **III.9 + IV.3.1:** May an SDA provide an owner-only, explicitly user-initiated export of the user's own playlist metadata, including playlist IDs/names, snapshot identifiers and item-level track/artist metadata, to that same user's private archive? Which fields qualify as “metadata of the user's own playlists”, and what retention, refresh, deletion and transfer limits apply?
3. **III.14 + IV.3.1:** Are ordinary Web API requests made by a private personal SDA to satisfy an explicit user command distinguished from prohibited automated collection? May any response fields be retained beyond the immediate operation, and if so, for how long and for which exact purposes?
4. **III.13:** Is any analysis of Spotify playback state, saved state, playlist contents or playability prohibited even when it is solely for the connected user's own private display? The text appears categorical; written confirmation is requested rather than assuming a private-use exception.

**Outcome:** This is a policy revalidation and design checkpoint only. No Spotify/Last.fm calls, user-record reads, workflow changes, source/runtime changes, data operations, credential operations, deployments or live tests were performed. No status was upgraded and no Spotify approval or compliance certification is claimed.


## 2026-12-28 — Boots independent-source and policy delta

**Fresh official-source check (2026-12-28):** Spotify's live [Developer Policy](https://developer.spotify.com/policy) states it is effective for existing apps on 2027-01-07. III.13 expressly bars analysis of Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics and user metrics. The live [Developer Terms](https://developer.spotify.com/terms), last updated 2026-12-08, define Spotify Content broadly to include metadata, playlists and user data; IV.3.1 generally bars persistent copies, storage, aggregation and databases, allowing only temporary storage essential to immediate SDA operation with prompt deletion; IV.4 restricts what may be entered into AI-assisted development tools. The private-use licence is expressly conditional on compliance with the Policy. These are explicit text, not merely community interpretation.

**Important evidence-quality correction:** community responses are not Spotify legal/support determinations. A December 25 reply in the public forum was posted by a Spotify Star, not an identified Spotify employee; it must not be represented as authoritative permission or a SHIT-specific ruling. The policy text itself is sufficient to keep III.13-derived Spotify analytics blocked. No SHIT-specific written clarification was located in this run.

**Independent-source verification:**
- [MusicBrainz API documentation](https://musicbrainz.org/doc/MusicBrainz_API) says non-commercial API use is free, no API key is currently required, a meaningful User-Agent is required, and clients must not exceed one request per second. [Rate-limit guidance](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting) warns limits may change and recommends avoiding synchronized bulk polling. [Data licensing](https://musicbrainz.org/doc/About/Data_License) distinguishes CC0 core data from supplementary CC BY-NC-SA 3.0 data; provenance/licence must be recorded per dataset/field rather than assuming every MusicBrainz-associated field is CC0. This supports canonical identity and metadata enrichment, not personalized listening similarity.
- [ListenBrainz Terms of Service](https://listenbrainz.org/terms-of-service/) state user listen data and text are public under CC0; its [API documentation](https://listenbrainz.readthedocs.io/en/latest/users/api/) describes authenticated user-token access and rate-limit/User-Agent requirements. ListenBrainz is an optional separately opted-in listening source only for listens actually submitted there. Public CC0 treatment has privacy consequences; it is not a private mirror of Last.fm or Spotify and must never be used to reconstruct Spotify events.
- Existing Last.fm scrobbles remain a separate historical source. Their local analysis may preserve Last.fm-based rankings/trends, but cannot restore Spotify playback progress, Spotify saved state, Spotify playlist membership, or playability. This is source separation, not a laundering/reconstruction workaround.

**Survival status reaffirmation:** Last.fm-only history/analytics **UNAFFECTED** by the Spotify policy on the facts reviewed (subject to Last.fm's own terms and provenance); independent MusicBrainz metadata **VIABLE WITH CONDITIONS**; optional ListenBrainz opt-in **VIABLE WITH CONDITIONS**; local similarity from independent artist tags/genres **RECOVERABLE BY REDESIGN**; Spotify-derived playback metrics **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; playlist snapshots, playability observations and Spotify API collection remain **CLARIFICATION REQUIRED** under III.9/III.14 and Terms IV.3.1. Do not promote a clarification-gated status based on forum discussion.

**Next technical work:** prototype a standalone deterministic similarity scorer over an explicit allowlist of independently sourced artist tags/genres and synthetic fixtures only. Before integration, inspect shared discovery call sites and peer ownership; shared Library/discovery contracts are not a contained change. Tests must cover sparse/missing tags, alias collisions, stable tie-breaking, source provenance, no network access and rejection of Spotify-origin inputs. No user records or generated Spotify-derived data may be read for this work.

**Boundaries:** This remains the report/design phase. No provider calls, user-record reads, Spotify Content ingestion, workflow/runtime changes, data migration/deletion, playlist operations, credentials or deployments occurred. No tests or CI are claimed by this documentation update.


## 2026-12-31 — Boots official-source and Last.fm access revalidation

**Fresh official-source check (2026-12-31):** Spotify's currently published [Developer Policy](https://developer.spotify.com/policy) still states an effective date of **2027-01-07** for existing applications. The live text explicitly prohibits agents/assistants (III.3), analysis of Spotify Content/Service for derived listenership metrics or user profiles (III.13), and automated collection/scraping or AI ingestion (III.14). The [Developer Terms](https://developer.spotify.com/terms), last updated 2026-12-08, define Spotify Content to include metadata, playlists and user data (II); IV.2.4.1 expressly includes tools that retrieve, duplicate or index Spotify Content including playlist data; IV.3.1 bars persistent copies, storage, aggregation and databases except narrowly temporary immediate-operation storage with prompt deletion; V.7–8 constrain personal-data processing and require deletion within five days after disconnect. These are published text; application of the clauses to SHIT's exact private architecture remains distinct from a formal Spotify determination.

**New material Last.fm cost/access finding:** Last.fm's official account announced on 2026-11-26 that, from 2026-12-01, API methods other than track.scrobble, track.updateNowPlaying, auth.getSession and auth.getToken require a Pro subscription; the earlier announcement was amended after feedback. This is a Last.fm provider-access change, not a Spotify policy restriction. It affects ongoing no-paid-service refreshes using read methods such as user.getRecentTracks, artist.getSimilar and tag/profile lookups. The public API reference still documents those read methods, but that documentation does not override the newer access announcement. Sources: [Last.fm's official-account API update (2026-11-26)](https://www.reddit.com/r/lastfm/comments/1y5yhq8/api_update_pro_will_not_be_required_to_use/), [artist.getSimilar reference](https://www.last.fm/api/show/artist.getSimilar), [Last.fm API introduction](https://www.last.fm/api/intro).

**Status precision / preservation:** Existing Last.fm-origin records already present in SHIT can still be analyzed locally as Last.fm history, subject to their own terms and existing retention decisions. That remains separate from Spotify-derived playback metrics. However, do not describe the ongoing Last.fm API read/refresh pipeline as cost-free or unaffected: without Pro, new read-method ingestion is not a supported free route under the 2026-11-26 announcement. Free scrobbling methods remain available, but they do not provide historical read-back. Potential no-paid replacements are (a) preserve and analyze the independently sourced local Last.fm archive already held, (b) accept a user-supplied Last.fm export if a supported export is available and its provenance is recorded, and (c) continue only the free scrobbling methods for new events where SHIT's own scrobble path is authorized. None restores complete API-based historical refresh. Do not use ListenBrainz or another source to reconstruct Spotify playback or Last.fm events that were never independently recorded.

**Similarity consequence:** The existing artist.getSimilar call in scripts/spotify/spotify_discovery.py::_lastfm_similar is now doubly unsuitable as a no-paid baseline: the current method is outside Last.fm's stated free-method exception and the earlier 403 is consistent with the access restriction. The isolated local scorer remains the best no-paid replacement candidate, but only with explicitly allowlisted independent fields. Last.fm tags already stored locally can be used only as Last.fm-origin data under applicable terms; new Last.fm tag API lookups are also read methods and should not be assumed free. MusicBrainz core data remains CC0; supplementary tags/statistics have separate CC BY-NC-SA obligations, so the scorer's source allowlist must distinguish dataset component/licence, not just provider name. MusicBrainz API is free for non-commercial use, no key is currently required, and clients must identify themselves and stay at or below one request per second. Sources: [MusicBrainz API](https://musicbrainz.org/doc/MusicBrainz_API), [rate limits](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting), [data licensing](https://musicbrainz.org/doc/About/Data_License).

**Next technical action:** keep the scorer standalone and synthetic-only until the current-main profile schema and field-level source labels are reconciled. Add tests proving that provider allowlisting is not enough by itself: each field needs a source record and licence/terms reference; Spotify IDs/URIs and Spotify-derived derivations are rejected; Last.fm read-method access assumptions are not encoded as free; and deterministic rankings never claim Spotify catalogue/playability state. Do not wire into shared discovery or canonical Library contracts without the required impact review. No provider calls, user-record reads, workflow/runtime changes, playlist operations, data migration/deletion, credentials or deployment occurred in this checkpoint. Documentation only; no tests, CI or live verification are claimed.


## 2027-01-01 — Boots policy and endpoint-availability revalidation

**Official-source check (2027-01-01):** Spotify's current [Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms) both identify **2027-01-07** as the effective date for existing applications; the Terms page says it was last updated 2026-12-08 and identifies Version 11. The policy text remains categorical on III.13 (no analysis of Spotify Content/Service, including derived listenership metrics, functionality, usage statistics or user metrics) and III.14 (no automated collection/scraping or AI ingestion). Terms IV.3.1 continues to prohibit persistent Spotify Content copies, storage, aggregation and databases except narrowly temporary storage essential to immediate SDA operation with prompt deletion. No material relaxation relevant to this lane was found in this check. Sources: [Policy](https://developer.spotify.com/policy), [Terms](https://developer.spotify.com/terms), [Spotify's 2026-12-08 announcement](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers).

**Important endpoint-availability distinction:** Spotify's [December 2026 Web API changelog](https://developer.spotify.com/documentation/web-api/references/changes/december-2026) records restored Personal-tier access to Get Playlist Items and Get Several Tracks, and corrected playlist visibility restrictions. This is an access-surface change only. It does **not** amend the separately published Policy III.13/III.14 or Terms IV.2.4.1/IV.3.1. Therefore endpoint availability must not be treated as permission for automated playlist indexing, persistent snapshots/catalogues, long-term playability histories, or Spotify-derived analytics. This reinforces the existing statuses rather than upgrading them.

**Lane status check:** Spotify-derived playback metrics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13. Playlist snapshots, Spotify playability observation history, automated catalogue collection and Spotify candidate resolution remain **CLARIFICATION REQUIRED** (with conservative manual Spotify UI handoff as the current fallback). Last.fm-origin history remains separate and locally analyzable subject to Last.fm terms, but new Last.fm read-method refresh is not a free route under the 2026-11-26 Last.fm API access update effective 2026-12-01. Independent-source identity/enrichment remains **VIABLE WITH CONDITIONS**; independent local similarity remains **RECOVERABLE BY REDESIGN**.

**Next executable work:** continue the isolated, synthetic-only independent-profile similarity prototype and source/field provenance validation. Before any shared discovery or Library integration, reconcile current main call sites, peer ownership and the documented cross-impact approval boundary. Test missing/sparse tags, alias collisions, deterministic tie-breaking, field-level source/licence allowlisting, rejection of Spotify-origin identifiers/derivations, no-network behavior, and the rule that Last.fm read APIs are not assumed free. Do not inspect generated records or user data.

**Boundaries and verification:** documentation-only revalidation. No Spotify/Last.fm calls, Spotify Content or user-record reads, workflow/runtime changes, playlist operations, data migration/deletion, credential operations or deployments occurred. No tests, CI or live operational verification are claimed. The effective date is six days after this checkpoint; this report is not Spotify approval or a compliance certification.
