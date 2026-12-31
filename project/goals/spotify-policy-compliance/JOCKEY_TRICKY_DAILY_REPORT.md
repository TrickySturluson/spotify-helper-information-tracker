# Jockey technical report — Tricky Daily feature survival

**Assessment date:** 2026-12-16  
**Owner/lane:** Jockey — Tricky Daily  
**Repository baseline inspected:** `main` at `828ed764c6566927cf88addfa03bd612abf1987b`  
**Phase:** source/policy/workaround assessment only. No provider calls, Spotify Content records, playlist contents, snapshots, playback history, or cover art were opened. No runtime, workflow, credentials, production behavior, or user data were changed.

## Executive finding

Tricky Daily's *discovery and curation value* is not inherently lost. Its current end-to-end unattended Spotify implementation is at material risk under the policy effective **2027-01-07** for existing apps. The strongest blockers are Policy III.3 (agent/assistant), III.14 (automated means to access/collect), and Developer Terms IV.3.1 (persistent Spotify Content copies). The policy does not state a clear exception for private, single-user, non-commercial, deterministic or user-triggered automation. Terms III.1.1's private-personal-use license is conditional on compliance with the full agreement and does not override the prohibitions.

The safest practical fallback is a **local-first Daily planner plus a user-mediated Spotify UI handoff**. It can preserve the 60-track discovery plan, taste relevance, artist diversity, explicit local preferences, and manual curation while dropping automated Spotify catalogue resolution, background reads, API writes, and historical Spotify snapshots. A narrower API-based path remains a **clarification-required** possibility, not an approved workaround.

This report is not a declaration that Daily is dead, nor authorization to change production behavior. The existing live playlist, saved state and snapshots are not assessed for deletion or migration here.

## 1. Policy findings and confidence

Official sources checked on 2026-12-16:

- Spotify Developer Policy: https://developer.spotify.com/policy
- Spotify Developer Terms (last updated 2026-12-08): https://developer.spotify.com/terms
- Spotify announcement (2026-12-08): https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers

| Provision | Exact relevant rule | Application to Daily | Evidence class |
|---|---|---|---|
| Policy III.3 | Do not create an agent or assistant (including AI agents/assistants). | SHIT's scheduled curator selects candidates and can change the user's Spotify playlist. Whether a deterministic, owner-only scheduled curator is an “agent or assistant” is unresolved; the text does not require AI. | Explicit prohibition; application to this architecture unresolved |
| Policy III.14 | Do not crawl/scrape or “otherwise use any automated means” to view, access or collect information from Spotify Platform/Service; also prohibits AI ingestion/training on Spotify Content. | Scheduled playlist reads, catalogue search, liked-state checks, snapshot refresh, and automated read-back all use automated Spotify access. Whether ordinary API operations essential to an SDA are distinguished from prohibited automated collection is not explained. | Explicit broad wording; API-operation boundary unresolved |
| Policy III.13 | Do not analyze Spotify Content or Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics or user profiles. | Spotify-derived playback outcomes, likes, and longitudinal playlist exposure used to learn preferences or score tracks are materially blocked. | Explicit prohibition |
| Policy III.9 | Do not enable transfer of data to another service except a user's personal data or metadata of their own playlists. | A user-directed export/transfer of their own playlist metadata may be permitted. It is not a general archive license and does not settle retention. | Explicit narrow allowance; interaction with storage unresolved |
| Terms II | Spotify Content includes metadata, playlists and user data including Spotify Personal Data. | Track IDs/URIs, titles/artists, playlist item lists, descriptions, snapshot identifiers and saved/liked state obtained from Spotify are within the broad content definition. | Explicit definition |
| Terms IV.3.1 | No persistent copies, storage, aggregation, compilations or databases of Spotify Content except as otherwise stated; temporary storage only as essential for immediate operation/performance/delivery, then promptly delete. | Long-lived snapshots, JSONL event history, stage payloads, recovery backups, candidate records and saved catalogue rows are not automatically justified by their usefulness for reliability. | Explicit restriction; exact immediate-operation scope unresolved |
| Terms V.7–8 | Personal Data only as long as necessary and consistent with permissions; disconnect/objection requires stop-access and deletion within five days. | If the app is an SDA processing Spotify Personal Data, a working disconnect path and deletion lifecycle are mandatory. Current repository persistence architecture is not evidence of compliant lifecycle. | Explicit requirement |
| Policy VI.3 | “Wrapped” is a protected mark without prior written permission. | Do not name a Spotify-connected Daily annual recap “Spotify Wrapped” or use confusingly similar branding. A separately named independent year-in-review can use non-Spotify data. | Explicit prohibition |

**Effective date:** Spotify says existing applications must comply from 2027-01-07. Continuing to use the Platform accepts the updated terms. This is a near-term deadline, not a theoretical future concern.

**Important distinction:** Terms III.1.1 licenses compliant Streaming and Non-Streaming SDAs for private personal use, but expressly conditions the license on compliance with the Developer Agreement. “Only me”, “personal”, “local”, “private”, “non-commercial”, “user-clicked” and “behind an OAuth broker” are not textual exemptions from III.3, III.13, III.14 or IV.3.1.

Spotify's official Soloist is a headless Spotify Connect playback client with a local control API. Its documented purpose is playback/device control, not playlist discovery, durable playlist archives or playlist management. It is not a substitute for Daily's curation/write path. The Personal-tier site also advertises API examples, but those examples do not amend the prohibitions in the policy.

## 2. Daily behavior and implementation map

This inventory is based on source, schemas, workflow YAML and documentation only. It does not inspect the contents of any Spotify-derived files.

| User-visible behavior / subfeature | Current source and data flow | Current status | What breaks / preserved value |
|---|---|---|---|
| Build a taste-relevant 60-track candidate pool | `scripts/spotify/spotify_daily_playlist.py`; `scripts/spotify/spotify_discovery.py` local genre-query helpers; local artist-profile/genre inputs; Spotify `GET /search?type=track&... ` resolves exact artist/title matches and returns track IDs/URIs, names, artist metadata and availability-related fields. | **CLARIFICATION REQUIRED** | Local taste ranking can survive; automated Spotify search and its returned Spotify Content are exposed to III.3/III.14. A local planner can output independent-source artist/title suggestions without Spotify lookup. |
| Genre-weighted discovery replacing Last.fm Pro-only similarity | Daily's genre-query path in `spotify_discovery.py` ranks genre affinity from local profile data; general `_lastfm_similar()` remains a separate non-Daily path. Daily's historical HTTP 403 was Last.fm error 33 (Pro Required), not a Spotify auth failure. | **RECOVERABLE BY REDESIGN** | Daily no longer needs the paid Last.fm similarity method. Keep only independently sourced genre/tag evidence (Last.fm scrobbles, MusicBrainz/other licensed tags) and label provenance. Do not let Spotify playlist-derived fields leak into the independent profile. |
| Avoid duplicate tracks; prefer distinct artists; retry then relax artist diversity | `spotify_daily_playlist.py` candidate ranking/resolution and cycle validation in `spotify_daily_cycle.py`; exact unique URI and artist checks. | **RECOVERABLE BY REDESIGN** | This is ordinary local selection logic. Retain it over independent track identity and metadata. Spotify URI uniqueness cannot be a persistent long-lived key absent a permitted basis; use MusicBrainz recording/release IDs or normalized artist/title plus ISRC where independently sourced. |
| Hard exclusions and explicit whitelist | `spotify_discovery.py` removal reconciliation and candidate-block checks; `playlist_removed_tracks.json`; playlist-local removed/whitelisted identity records. | **VIABLE WITH CONDITIONS** | User-authored local preference rules are independent data and can remain as local exclusions. Preserve explicit provenance and exact matching; do not infer preference from automated Spotify removals while that observation path is unresolved. |
| Automatic Spotify Liked Songs observation | `spotify_discovery.py` reads `GET /me/tracks`; `spotify_daily_feedback.py` reads `GET /me/library/contains` (batches of at most 40) and stores per-track liked observations. | **NO REALISTIC ROUTE CURRENTLY KNOWN** for using Spotify-derived liked state as a durable recommendation signal | The current implementation automatically collects and persists Spotify-derived saved state, then uses it as a per-track recommendation feature. III.13 bars analysis of Spotify Content to build functionality/profiles; III.14 and IV.3.1 add collection/retention concerns. Do not move this computation local or feed it through an export as a workaround. |
| Last.fm scrobble outcomes | `spotify_daily_feedback.py` reads local `data/scrobbles.json` and matches scrobble artist/title to Daily recommendation identities; Last.fm provenance is stored separately from Spotify playback observations. | **RECOVERABLE BY REDESIGN** | Last.fm scrobbles can remain a separately sourced historical signal under Last.fm terms, with exact provenance and no claims that a scrobble equals a Spotify play. Keep the method's entitlement/terms current and do not require Pro-only `artist.getSimilar`. |\n| Spotify playback outcomes / listenership analytics | `spotify_daily_feedback.py` reads local `playback_data/segments.jsonl`; its observations are persisted separately in Daily feedback. | **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived listenership analytics | III.13 expressly bars analysis of Spotify Content/Service for derived listenership metrics, functionality, usage statistics or user profiles. Moving the same computation local or importing a Spotify export does not cure the source restriction. |
| Publish/reorder/replace Daily tracks | `spotify_daily_cycle.py`; `spotify_playlist_manager.py`; `spotify_playlist_cloud.py`; Spotify `GET /me`, `GET /playlists/{id}`, `GET /playlists/{id}/items`, `PUT /playlists/{id}/items` (replacement/reorder semantics), `POST /playlists/{id}/items` (append), plus `PUT /playlists/{id}` description update. | **CLARIFICATION REQUIRED** | Automatic scheduled writes may be the prohibited agent/assistant function under III.3. Whether a one-click owner-approved API operation is permitted must be asked. Manual Spotify UI editing remains a practical user-mediated route. |
| Schedule, catch-up, same-day idempotency | `.github/workflows/spotify-daily-midnight-cycle.yml`: cron 04:00/04:15 and 05:00/05:15 UTC, workflow_dispatch, push trigger on test-trigger JSON; compile/test → provider-free schedule gate → broker token → cycle; GitHub concurrency group; state-based Eastern-date guard. | **CLARIFICATION REQUIRED** | A scheduled process that reads and modifies Spotify is exposed to III.3/III.14 regardless of whether the cron math is correct. Keep the tested date/idempotency logic for local plan generation; do not assume a delayed or manual run is exempt. |
| Preflight / ownership / permission checks | `spotify_daily_preflight.py`; Spotify `GET /me` and `GET /playlists/{id}`; verifies account/playlist identity, ownership, lock and write access. | **CLARIFICATION REQUIRED** | Minimal user-triggered API verification may be normal SDA operation, but automated preflight and saved identity/ownership state need written interpretation under III.14 and IV.3.1. |
| Before/after snapshots, backups, stages, recovery | `spotify_daily_cycle.py`, `daily_stage_recovery.py`, `spotify_playlist_manager.py`; stage under `assistant_data/spotify/staging/tricky_daily/`; backups under `playlist_backups/`; playlist snapshot under `assistant_data/spotify/playlists/{id}.json`; history under `assistant_data/spotify/history/{id}/`; state/audit under `.github/spotify_playlist_manager_state.json` and `.github/spotify_playlist_manager_audit.jsonl`. | **CLARIFICATION REQUIRED** | Safety value is high, but these files can persist Spotify Content. IV.3.1 permits temporary storage only to the extent essential for immediate operation and requires prompt deletion after need. III.9 may permit transfer of own-playlist metadata, but its storage interaction is unanswered. Do not delete or migrate existing data in this report phase. |
| Daily description rotation | `spotify_daily_cycle.py`: `PUT /playlists/{id}` description followed by GET read-back; description is also captured in snapshot/stage state. | **CLARIFICATION REQUIRED** | The edit is a playlist-management operation under the same III.3/III.14 uncertainty; persistent old descriptions in backups also raise IV.3.1. |
| Daily recommendation memory | `scripts/spotify/daily_recommendation_memory.py`; intended ledger `assistant_data/spotify/daily_recommendation_memory.jsonl`, manifest/checkpoint/archive paths; event types include selection/publication/verified publication/outcomes. | **RECOVERABLE BY REDESIGN** | The descriptive ledger can conceptually be rebuilt from independent metadata and explicit user feedback. However its current schema includes Spotify URI/ID, Spotify liked state, Spotify-derived trend and snapshot identifiers; these fields are not cleared for durable storage. It is not proven integrated into the live cycle: repository code search found definitions but no call sites for `record_recommendations` or `record_publication_verified`. Do not treat module presence as a working feature. |
| Post-cycle feedback observer | `.github/workflows/spotify-daily-feedback-observation.yml`; schedule/manual; reads Liked Songs and local Last.fm/playback sources; commits Daily feedback JSON. | **CLARIFICATION REQUIRED** for Spotify reads; **RECOVERABLE BY REDESIGN** for independent Last.fm/user feedback | Last.fm-only observation and local user-entered feedback can continue. Automated Spotify liked-state observation and persistence are unresolved/prohibited-risk. |
| Daily snapshot refresh/removal detection | `.github/workflows/tricky-daily-snapshot-refresh.yml`; scheduled/manual; GET-only Spotify playlist and item pages; writes current snapshot, dated history, catalog/index/health, removal baseline/blacklist and feedback. | **CLARIFICATION REQUIRED** | “Read-only” does not mean policy-exempt. Automated collection is still III.14 exposure and the saved output is Spotify Content under IV.3.1. |
| Spotify-specific annual recap / Wrapped-like label | Policy VI.3; no assumption that a private label is exempt. | **VIABLE WITH CONDITIONS** | An independent Last.fm year-in-review can preserve top artists/albums/tracks and scrobble-based trends under a distinct name. Do not use “Wrapped” or confusingly similar branding without written permission. |

### Persisted data classes (paths only; no records inspected)

- Spotify identity/catalogue: Search response fields actually consumed by the exact-match resolver are `tracks.items[].name`, `tracks.items[].artists[0].name` and `tracks.items[].uri`; it does not test `is_playable` or `available_markets` in this function. It persists the chosen URI alongside independently sourced candidate artist/title, plays, last-scrobble and score. Playlist GET paths use `id`, `name`, `owner.id`, `description`, `snapshot_id`, item totals and ordered item rows/URIs. `GET /me` uses the authenticated account `id` for owner comparison.
- Current playlist snapshot/history: `assistant_data/spotify/playlists/{playlist_id}.json`, `assistant_data/spotify/history/{playlist_id}/`, catalog/index/health files.
- Daily transaction/recovery: `assistant_data/spotify/staging/tricky_daily/*.json`, `playlist_backups/*`, manager state/audit JSON/JSONL.
- Daily feedback: `assistant_data/spotify/daily_feedback.json` with per-track URI keys, addition timestamps, liked observations, playback observations, removal events, Last.fm post-add scrobble counts/timestamps and source-coverage flags.
- Recommendation memory: `assistant_data/spotify/daily_recommendation_memory.jsonl` plus manifest/checkpoint/archive.
- Candidate output: `assistant_data/recommendations/discovery_candidates.json`.
- Independent-source evidence: `data/scrobbles.json` (Last.fm provenance), local artist/track profiles and independently sourced MusicBrainz metadata. Keep these data classes distinct; never reconstruct Spotify-derived metrics from Last.fm.

## 3. Workaround alternatives investigated

### Alternative A — local-first Daily planner + manual Spotify UI handoff (best safe interim)

**Architecture**
1. Build candidates entirely from Last.fm scrobbles, locally computed taste/familiarity and independent artist/recording tags (MusicBrainz and permitted community metadata). No Spotify API, Spotify IDs, Spotify snapshots, playback data, liked-state polling or Spotify-derived feedback enters ranking.
2. Keep explicit user-authored local include/exclude and “already liked / down-rank” preferences. A manual-removal signal is accepted only when the user explicitly records it locally; no automatic Spotify diff is required.
3. Produce a local 60-track plan as a review artifact with independent artist/title identifiers, rationale/provenance, diversity and duplicate checks. Do not persist Spotify metadata in the plan.
4. User searches for the proposed tracks in Spotify's own UI and manually adds/removes them. The tool does not open Spotify, automate browser actions, resolve Spotify IDs, or write playlist changes.

**Sources / terms / cost**
- Last.fm: retain/use the existing local scrobble archive as Last.fm-provenance data; this is not a Spotify data source. The planner need not make Last.fm API requests on each cycle. Last.fm's official API introduction requires an identifiable User-Agent, reasonable request volume and says commercial/research use needs contact with Last.fm; https://www.last.fm/api/intro. The repository's recorded December API change says non-scrobbling read methods such as `artist.getSimilar` return Pro-required error 33 for non-Pro key owners; do not assume free live read access. Existing local data is not a blanket permission to redistribute or ignore Last.fm data-license/retention terms; preserve attribution and non-commercial scope, and seek clarification if storage/derivative use expands.
- MusicBrainz: official API is free for non-commercial use, requires a meaningful User-Agent and no more than one request/second; tags/genres can be sourced with provenance. https://musicbrainz.org/doc/MusicBrainz_API and https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting
- No paid service or always-on PC is required; batch enrichment can be bounded and cached under the independent provider's own terms.

**What survives**
- 60 suggestions, taste weighting, local familiarity, artist diversity, exact local exclusions, user-controlled downranking, explanation/provenance, and daily plan generation.
- Existing Spotify playlist remains available and editable in Spotify itself.

**What is lost**
- Automated matching to currently playable Spotify tracks, exact Spotify URI deduplication, automated playlist mutation, description rotation, automatic snapshot/removal reconciliation, and automatic liked/playback observations.
- The user does a manual Spotify search/add pass; track matching may require judgment for ambiguous titles/versions.

**Retention**
- Persist only independent source identifiers/metadata and user-authored local preferences. Do not add Spotify IDs, titles returned by Spotify, snapshot IDs, descriptions, liked state or playlist contents to the new planner. Existing Spotify-derived records are untouched in this assessment; their permitted retention needs clarification.

**Effort / tests**
- Estimate: 2–4 engineering days for a useful plan exporter and local preference interface; additional 1–2 days for provenance/quality evaluation.
- Synthetic tests: 60-item target, duplicate identities, alternate versions, artist-diversity retry/fallback, blacklist/whitelist, downranking without exclusion, missing Last.fm coverage, MusicBrainz rate-limit handling, no Spotify imports/network calls, and deterministic output.
- This is a genuinely viable replacement for discovery/selection value, but not a replacement for automatic Spotify publication.

### Alternative B — user-mediated playlist operation with ephemeral Spotify API session (conditional, not cleared)

**Architecture**
1. Keep the local independent planner from Alternative A.
2. If Spotify confirms the API workflow is permitted, the owner initiates a single operation from a local UI/CLI, reviews the exact 60-item proposal and explicitly confirms it.
3. A narrowly scoped, short-lived API session reads only the minimum current playlist data needed for that operation, maps the reviewed plan to Spotify catalogue IDs, applies the user's approved diff, verifies the result immediately, and discards all Spotify Content after the immediate operation.
4. No scheduled background polling, automatic liked/playback observation, recommendation training on Spotify Content, persistent snapshots, Spotify-derived recommendation memory or cross-run Spotify cache. User-authored local preferences remain independent.

**Policy status and limits**
- The user-triggered nature does not itself create an exemption from III.3 or III.14. If SHIT remains an “agent or assistant”, one-click approval may not cure the prohibition. If the ordinary API operation is itself “automated means” under III.14, ephemeral handling may not cure it either.
- Terms IV.3.1 allows temporary Spotify Content storage only insofar as essential for immediate operation/performance/delivery, followed by prompt deletion. Whether a transaction's short-lived before/after state is essential and what minimal fields are permitted must be confirmed.
- Policy III.9 may permit transfer of the user's own playlist metadata, but this does not clearly authorize indefinite local snapshots or backups.
- No claim of permission is made. Do not implement or invoke this path until Spotify answers in writing.

**What it could preserve if confirmed**
- Exact Spotify catalogue matching, user-reviewed 60-track plan application, playlist updates and immediate read-back.
- Could preserve much of the old Daily workflow without unattended collection or durable Spotify Content.

**What it would lose**
- Unattended daily refresh; automatic history/removal learning; persistent rollback snapshots; Spotify-derived taste feedback; background preflight and recovery.

**Effort / tests**
- Estimate after written answer: 3–6 days for a bounded interactive adapter and transaction lifecycle; longer if account-linking/disconnect/privacy UI is required.
- Tests: no network before explicit user action; explicit confirmation; least-privilege endpoint allowlist; strict temporary data lifetime; cleanup on success/failure/cancel; no retry after ambiguous write without user reconciliation; no persistent Spotify Content; no Spotify analytics; read-back; disconnect/delete lifecycle; synthetic failure injection.
- Decision gate: written Spotify clarification on III.3, III.14, IV.3.1 and III.9.

### Candidates ruled out as policy workarounds

- **Move Spotify-derived analytics local:** does not change source; III.13 prohibits analyzing Spotify Content/Service, not just cloud analytics.
- **Use Spotify exports as analytics input:** user export does not automatically authorize analysis under III.13; III.9's own-playlist metadata transfer is narrow and does not clearly cover other data or long-term storage.
- **Keep all data “private” or “personal”:** Terms III.1.1 is conditional; no general override of the specific prohibitions.
- **Put the API behind the broker / use a serverless job:** proxying changes architecture, not the fact that an SDA automatically accesses/collects Spotify data.
- **Use Soloist:** official Soloist is a headless playback client and local playback-control interface, not a playlist-management/catalogue snapshot API. It does not replace Daily selection/publication.
- **Keep the existing scheduled workflow but call it a user preference:** no textual exception for unattended API operations; renaming does not alter behavior.

## 4. Reliability is a separate engineering axis

The policy assessment must not obscure ordinary reliability facts:

- Daily's Last.fm Pro-only `artist.getSimilar` failure (error 33 / Pro Required) was addressed by replacing the Daily similarity dependency with local genre-weighted discovery. The generic Last.fm similarity function remains for non-Daily callers; do not route Daily back through it.
- Source and regression tests implement Eastern-time schedule gating, same-date idempotency, 60-track validation, artist diversity fallback, hard exclusions, pre-write snapshot guard, stage/hash verification, before/after snapshots, accepted-write persistence, description read-back and exact ordered post-write read-back.
- Those are code/test properties, not proof that a scheduled rotation currently works or is policy-compliant.
- The latest Daily roadmap still records scheduled failures and a need for operational acceptance evidence. No new live rotation or provider verification was performed for this report. No live success is claimed here.
- The recommendation-memory module is not integrated on evidence currently found: no cycle call sites for `record_recommendations` or `record_publication_verified` were found. The module's existence and tests cannot establish active event capture or an operational feedback-learning loop.

## 5. Clarification requests for Spotify

Please answer for a single owner-operated, private, personal, non-commercial application with no third-party users:

1. **Policy III.3:** Does “agent or assistant” include deterministic code that autonomously selects tracks and schedules/executes changes to the owner's own playlist? Does requiring the owner to initiate and approve every individual playlist operation change the answer? Is the presence or absence of generative AI relevant?
2. **Policy III.14:** Are ordinary, documented Web API requests made by an authorized SDA as part of its intended user-facing operation considered prohibited “automated means” to access or collect Spotify information? Specifically, are scheduled GETs of one owned playlist and its item pages, catalogue Search, immediate write read-back and automated preflight disallowed? If yes, which user-triggered API operations remain permitted?
3. **Terms IV.3.1 + Policy III.9:** May a user-initiated transfer of metadata from the user's own playlist be retained locally? Which exact fields (track IDs/URIs, titles, artist names, playlist description, snapshot ID, ordered item list) and what retention period are permitted? Does the temporary-storage exception allow a transaction-only before/after snapshot needed to recover an immediately initiated playlist edit, and when must each field be deleted?
4. **Terms V.7–8:** For a single-user SDA, what disconnect/delete mechanism and deletion scope are required for Spotify Personal Data? Does deletion include repository history, CI artifacts and third-party backups, and how should the five-day deadline be applied?
5. **Policy III.13:** Is any analysis of Spotify-provided liked status, playlist membership, catalogue metadata or playback observations prohibited even when performed only to render/operate the user's requested playlist-management action, without generating listenership metrics or user profiles? Please distinguish operational validation from preference analytics.

The public Developer Community contains staff guidance that III.3 can apply even when the developer is the only user for a voice assistant, but this is not a written determination for SHIT's deterministic playlist curator. It reinforces the conservative reading; it does not answer the exact questions above.

## 6. Decisions and next steps

1. **Jockey:** retain the local-first/manual-handoff design as the safe fallback; prepare a synthetic-only design/test plan. Do not make live provider calls, change workflows, migrate/delete data or alter playlist behavior as part of this report.
2. **Buddy:** consolidate this technical report with Boots' lane report; preserve the clause distinctions and do not promote uncertain workarounds to “viable” without written support.
3. **Owner:** submit the five questions above through Spotify's official developer support/community route and retain the written response. Decide whether Daily should become local planner + manual Spotify UI, or whether a narrowed interactive API operation is permitted.
4. **Owner/operations:** separately decide the disposition/retention treatment of existing Spotify-derived snapshots, history, stage/backups, feedback and recommendation-memory files after authoritative policy interpretation. This report does not authorize deletion or migration.
5. **After policy resolution:** define a minimum compliant Daily scope, test it with synthetic fixtures, then separately request operational authorization for any live Spotify validation. Do not treat CI, token issuance, preflight or a staged plan as a live rotation.

**Current bottom line:** Daily's independent discovery intelligence and 60-track planning capability are recoverable. Fully automatic Spotify curation, durable Spotify playlist history, and Spotify-derived feedback analytics are not currently cleared. The realistic near-term route is to preserve the independent planner and let the user perform the Spotify-side operation manually while the narrow API and retention questions are answered.

## 2026-12-17 — additional Spotify moderator guidance on Policy III.3

A public Spotify Developer Community thread published December 10 and answered by Spotify moderator **ThePodFather** on December 11 addresses a closely related assistant-classification scenario:

- [Personal assistant app with Spotify playback: allowed under the updated Policy?](https://community.spotify.com/forum/en/discussion/7565488/personal-assistant-app-with-spotify-playback-allowed-under-the-updated-policy)
- The question described a personal assistant app whose Spotify feature was user-initiated search and playback in the user's own account.
- The Spotify moderator replied that Policy III.3 applies to the assistant itself, not only to assistants that control Spotify by voice or gesture, and said a personal assistant app with a Spotify feature would fall under III.3.

**Evidence level:** this is public guidance from a Spotify moderator, not a formal written determination for SHIT, not an application-specific pre-approval, and not a change to the published policy text. It is stronger than community speculation but should not be represented as a binding answer to every deterministic automation scenario.

**Daily implication:** a user-initiated API call or removal of voice/gesture control should not be assumed to cure an III.3 problem if Spotify classifies the surrounding product as an agent or assistant. The moderator's example is an AI/personal assistant app; it does not conclusively decide whether a deterministic, owner-only playlist curator with no conversational interface is itself an "agent or assistant." That exact SHIT classification remains **CLARIFICATION REQUIRED**. Policy III.14 and Terms IV.3.1 remain separate questions even if III.3 does not apply.

**Refined question for Spotify:** "For a private, single-user, non-commercial SDA consisting of deterministic scheduled code that selects tracks and manages only its owner's playlist, with no conversational interface, generative AI, voice/gesture control, or third-party users, is the SDA itself an 'agent or assistant' under Developer Policy III.3? Does requiring the owner to initiate and approve every individual playlist operation change that classification? Separately, does an external AI assistant invoking the SDA make the SDA itself an assistant, or is classification based on the SDA's own user-facing functionality?"

Do not treat this moderator response as permission to resume automated Spotify operations. The conservative interim design remains an independent local planner with manual Spotify UI handoff while written clarification is pending.

## 2026-12-19 — independent identity and Spotify-resolution boundary

The latest policy review adds an important boundary to Alternative A: independent scoring does not make a Spotify-resolved candidate independent. A Spotify Search result's track URI, Spotify-returned title/artist spelling, and any Spotify-sourced availability or catalogue attributes remain Spotify Content by provenance. Joining those values to a Last.fm/MusicBrainz candidate does not cleanse their origin. Do not feed Spotify-resolved identities or metadata back into durable Last.fm/local taste profiles, recommendation memory, training, or independent analytics.

This is consistent with the 2026-12-10 Spotify staff-moderator response that rankings based only on a developer's own non-Spotify data are not covered, while tracks identified through Spotify still count as Spotify data: https://community.spotify.com/forum/en/discussion/comment/7567310. This is staff guidance, not a formal SHIT-specific approval or a replacement for the written policy.

**Daily architecture consequence:** keep the local 60-track plan keyed only by independently sourced identifiers (for example MusicBrainz recording/release IDs or independently obtained ISRCs) and user-authored preferences. A Spotify UI handoff must remain a human operation outside the planner. If Spotify later provides written permission for a bounded API interaction, isolate its transient results from the independent profile and discard them according to the exact permitted scope; do not persist URI aliases or feedback by default.

**Status impact:** no existing status is upgraded. Independent candidate generation remains **RECOVERABLE BY REDESIGN**; Spotify catalogue resolution, API publication, snapshots and automatic feedback remain **CLARIFICATION REQUIRED**; Spotify-derived listenership analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13. This addendum changes no runtime behavior and does not authorize data migration/deletion or provider operations.

## 2026-12-28 — Jockey official-source revalidation

Jockey re-opened Spotify's currently published official [Developer Policy](https://developer.spotify.com/business/documentation/policy) and [Developer Terms](https://developer.spotify.com/personal/documentation/terms) on 2026-12-28. The currently served Policy states it is effective **2027-01-07**; the currently served Terms identify **Version 11, effective 2027-01-07**. This confirms the approaching effective date recorded above; it does not establish an intervening SHIT-specific approval or alter any lane classification.

The live Policy text continues to state in III.3 that an SDA must not create an agent or assistant (including AI agents/assistants), and in III.14 that an SDA must not crawl/scrape or otherwise use automated means to view, access or collect information from Spotify Platform/Service. III.13 continues to prohibit analysis of Spotify Content/Service for any purpose, including functionality and derived listenership metrics. The Terms continue to define Spotify Content broadly (including metadata, playlists and user data), restrict persistent copies/storage/aggregation in IV.3, and separately constrain AI-assisted development tools in IV.4. The IV.4 development-tool allowance is limited to Documentation, Sample Materials and Platform APIs for SDA development; it is not permission to send Spotify Content or Spotify-derived user records to AI tools.

**Jockey status remains unchanged:** independent-source candidate planning and local selection are **RECOVERABLE BY REDESIGN**; Spotify catalogue Search/resolution, automated playlist API reads/writes, scheduled execution, snapshots/staging and automatic Spotify feedback remain **CLARIFICATION REQUIRED** (with the stated conservative interim boundary); Spotify-derived listenership analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; explicit user-authored preferences remain **VIABLE WITH CONDITIONS**. Last.fm history remains a distinct source and must not be used to reconstruct Spotify-derived observations.

**Current-source finding, not a legal conclusion:** the policy's broad “automated means” wording makes it unsafe to presume that documented Web API calls, private single-user use, user initiation, deterministic code, or a broker architecture are exceptions. The existing Spotify questions in section 5 remain the exact unresolved decisions. No written SHIT-specific answer was found in this source check.

**Phase boundary:** documentation-only revalidation. No Spotify Content or user records were opened; no provider calls, workflow dispatches/edits, runtime changes, playlist operations, data migration/deletion, credential changes or deployments occurred. No tests, CI or live behavior were verified by this addendum. The feature-survival alternatives and estimates above remain design proposals, not implemented replacements or approval to operate.

**Official evidence checked 2026-12-28:** Spotify Developer Policy (published page currently labels effective date 2027-01-07): https://developer.spotify.com/business/documentation/policy ; Spotify Developer Terms (Version 11, effective 2027-01-07): https://developer.spotify.com/personal/documentation/terms .

## 2026-12-28 — scheduled workflow activity evidence (metadata only)

A read-only GitHub Actions metadata check confirms that the following Daily-related workflows are currently marked **active** in the repository: `spotify-daily-midnight-cycle.yml` (workflow ID 403609950), `spotify-daily-feedback-observation.yml` (402605094), and `tricky-daily-snapshot-refresh.yml` (409575617). The recent Actions run list reports successful scheduled runs for **Tricky Daily Midnight Cycle** at 2026-12-28 12:39:21Z, 12:58:25Z, 13:58:50Z and 14:25:07Z (run IDs 52296790286, 52299852689, 52310052570 and 52314763659), plus **Tricky Daily Live Preflight** at 16:43:13Z (run 52339616894) and **Spotify Reference Library** at 16:40:50Z (run 52339198389). These are workflow-level status records only. No logs, artifacts, payloads, provider responses, playlist contents or Spotify-derived records were opened. A green workflow conclusion is not proof of a successful playlist mutation, exact live state, or policy compliance.

**Why this matters:** the source-defined schedules are not merely dormant code; GitHub metadata shows scheduled execution continues shortly before the 2027-01-07 effective date. This strengthens the urgency of the owner-level operational disposition decision, but it does not authorize Jockey to disable workflows or change production behavior during the report phase. The three Daily workflow files remain unchanged and active in this assessment. The policy statuses above remain unchanged.

**Evidence links:** [Midnight cycle run 52314763659](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/52314763659), [Live preflight run 52339616894](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/52339616894), [Reference Library run 52339198389](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/52339198389), [Feedback workflow](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/workflows/402605094), [Snapshot refresh workflow](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/workflows/409575617).


## 2026-12-30 — follow-on Daily activity after Buddy checkpoint (metadata only)

A later read-only recent-commit inventory, after the earlier Buddy checkpoint, found two additional Daily-related commits on current main:

- `a854ea1e5df825b2839fed955d4531870a6965d5` — “Refresh Tricky Daily snapshot and removal feedback” (2026-12-30 14:33:36Z).
- `54d6e44503b3ec6239af2f24f5f21ac88d21b175` — “Refresh Tricky Daily feedback observations” (2026-12-30 16:06:23Z).

The commit titles establish continued snapshot/feedback automation activity after the Dec 30 stage/snapshot/cycle sequence already recorded by Buddy. They do **not** establish the exact contents, source fields, policy compliance, or a successful Spotify playlist mutation. No commit diff, generated data, workflow log, artifact, provider response, playlist contents or user record was opened. The push-trigger workflow-run lookup for `54d6e44503b3ec6239af2f24f5f21ac88d21b175` returned no associated runs; this is not evidence that scheduled executions are absent.

**Assessment:** no policy status changes. Daily's independent-source planner remains **RECOVERABLE BY REDESIGN**; Spotify catalogue resolution, automated API publication/reads, scheduled execution, snapshots/staging and automatic Spotify feedback remain **CLARIFICATION REQUIRED** under the conservative interim boundary; Spotify-derived listenership analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; explicit user-authored preferences remain **VIABLE WITH CONDITIONS**. The local planner still needs a field-level provenance allowlist before it can be called source-separated; the Dec 26 audit found the current `track_features.json` consumer accepts generic `plays` / `last_scrobble` fields without verifying source provenance, and shared discovery ingestion persists Spotify-origin catalogue identifiers/metadata.

**Owner decision remains time-sensitive:** determine the operational disposition of the active Spotify-dependent Daily schedules and their persistence/feedback path before the Policy/Terms effective date of 2027-01-07. This is an evidence update only, not authority to disable workflows, alter runtime behavior, call providers, mutate playlists, migrate/delete data, change credentials or deploy. No tests, CI or live behavior are claimed.


## 2026-12-31 — policy-effective-date and current-main activity checkpoint

**Fresh public-source revalidation (2026-12-31):** Spotify's currently published [Developer Policy](https://developer.spotify.com/policy) says it is effective 7 January 2027. The current [Developer Terms](https://developer.spotify.com/terms) are Version 11, effective 7 January 2027. The relevant text remains:
- Policy III.3: do not create an agent or assistant, including an AI agent or AI assistant.
- Policy III.13: do not analyze Spotify Content or the Spotify Service for any purpose, expressly including derived listenership metrics, functionality, usage statistics and user profiles.
- Policy III.14: do not crawl/scrape or otherwise use automated means to view, access or collect information from the Platform/Service; do not ingest Spotify Content into an AI model.
- Terms IV.3.1: no persistent copies, storage, aggregation, compilations or databases of Spotify Content except narrowly permitted temporary storage essential to immediate operation; delete when that need ends.
- Terms IV.4: the AI-assisted development allowance is limited to Documentation, Sample Materials and Platform APIs for SDA development, not Spotify Content or user records.

**Additional public staff guidance found:** a Spotify staff-moderator response dated 11 December 2026 says III.3 has no written-permission route and declines case-by-case pre-approval; another staff response says dated copies of a user's own playlists and Liked Songs do not fit the temporary-storage rule and should not be kept long-term. These are staff statements in the Spotify Community, not formal SHIT-specific legal advice, but materially reinforce the conservative reading of III.3 and IV.3.1. Sources: [III.3 clarification](https://community.spotify.com/forum/en/discussion/comment/7567387), [playlist/liked history retention clarification](https://community.spotify.com/forum/en/discussion/comment/7567367).

**Current-main metadata-only delta:** the latest commit inventory now includes:
- `23dbe620527c7c12efff2500199cba185697868f` — “Refresh Tricky Daily snapshot and removal feedback” (2026-12-31).
- `12c5227920962b3147e4426efa65a6a9535cf938` — “Refresh Tricky Daily feedback observations” (2026-12-31).
- `afbb427040d3e4bb3bd435b0f8bac26fb7b4fca2` — “Enrich music durations and artist profiles” (2026-12-31), with a large file-path inventory across shared assistant/music data, including Spotify-keyed and MusicBrainz-keyed song paths.

Only commit metadata, messages and changed-path names were examined. No diffs, generated files, payloads, records, workflow logs/artifacts, playlist contents or provider responses were opened. These commits prove repository writes occurred, not what values they contain, whether a Spotify playlist was mutated, or whether the operations are compliant. The snapshot/feedback titles show that the same persistence and feedback surfaces identified in the Dec 26 provenance audit remain active on current main.

**Classification remains unchanged:** independent-source candidate generation/local selection **RECOVERABLE BY REDESIGN**; user-authored allow/deny preferences **VIABLE WITH CONDITIONS**; Spotify catalogue Search/resolution, scheduled/API reads and writes, snapshots/staging, and Spotify feedback **CLARIFICATION REQUIRED** (conservative interim position: do not treat these operations as cleared); Spotify-derived listenership analytics **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13. The provenance-blind generic `plays`/`last_scrobble` input and mixed-origin shared ingestion remain unresolved engineering/data-boundary defects, not evidence that Last.fm itself is prohibited.

**Decision significance:** the 7 January date is one week away. Existing repository activity is still occurring, while the report-phase boundary forbids Jockey from disabling schedules, changing production behavior, calling providers, mutating playlists, migrating/deleting data, deploying or changing credentials. The owner must decide operational disposition separately; this note does not silently take that action.

No runtime/workflow changes, provider calls, playlist operations, data migration/deletion, credential changes or deployments were made. No tests, CI or live-operational verification are claimed.
