# Jockey — Tricky Daily policy revalidation and workaround design

**Assessment date:** 2026-12-25  
**Baseline:** current `main` files re-read on 2026-12-25; report-only phase  
**Scope:** source paths, workflow declarations, schemas and policy text only. No Spotify/Last.fm provider calls, no Spotify-derived user records or playlist contents opened, no production workflow dispatch, no playlist write, no data migration/deletion, no credential/deployment operation, and no runtime behavior changed.

## Executive result

Daily's *discovery planning* survives. The current Spotify-connected unattended execution path does not have a demonstrated compliant route under the policy taking effect for existing apps on **2027-01-07**. Spotify's current policy explicitly prohibits agents/assistants (III.3), analysis of Spotify Content/Service (III.13), and automated means to view/access/collect Spotify information (III.14); the Terms restrict durable Spotify Content storage to narrowly temporary immediate-operation needs (IV.3.1). A Spotify staff moderator has separately stated that III.3 applies to the assistant itself, not merely voice/gesture control. That is meaningful official staff guidance, but not a SHIT-specific contractual approval.

The best survival architecture is a **source-separated local Daily planner** using Last.fm-origin scrobbles and local independent artist/genre data, with MusicBrainz as optional identity/metadata enrichment, and a **human-mediated Spotify UI handoff**. It preserves most discovery value and the 60-track plan, but not automatic Spotify catalogue resolution, unattended playlist mutation, Spotify-derived feedback learning, or durable Spotify snapshots. A narrower ordinary-API operation remains clarification-required; do not assume a manual click or private use exempts it.

## 1. Evidence and policy interpretation

Official policy and terms reviewed:

- [Spotify Developer Policy](https://developer.spotify.com/business/documentation/policy), effective 2027-01-07.
- [Spotify Developer Terms](https://developer.spotify.com/terms), last updated 2026-12-08.
- [Spotify's 2026-12-08 developer update](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers).
- [Spotify staff moderator's III.3 explanation](https://community.spotify.com/forum/en/discussion/7565488/personal-assistant-app-with-spotify-playback-allowed-under-the-updated-policy): staff says the prohibition applies to the assistant itself, not only voice/gesture control. This is staff guidance, not an individualized approval or formal amendment.

| Rule | Daily exposure | Evidence class |
|---|---|---|
| Policy III.3 — no agent or assistant, including AI agent/assistant | SHIT's curator is an automated decision-making feature integrated with Spotify; scheduled selection and mutation strongly resemble an assistant/agent. Whether a deterministic, single-owner curator is in scope is unresolved, but staff guidance rejects the narrow “only voice/gesture” reading. | Explicit rule; application strongly implicated; exact product classification not individually adjudicated |
| Policy III.13 — no analysis of Spotify Content/Service for any purpose, including derived listenership metrics, functionality, usage statistics or user profiles | Spotify playback, liked-state, playlist exposure and removals cannot be used to construct recommendation signals/profiles. | Explicit rule |
| Policy III.14 — no crawl/scrape or otherwise automated means to view/access/collect information from Spotify | Scheduled search, playlist reads, liked-state checks, snapshot refresh and read-back are automated collection/access. Whether standard API calls strictly necessary for an otherwise permitted SDA are distinguishable is unclear. | Broad explicit wording; API-operation boundary unresolved |
| Terms IV.3.1 — temporary storage only as essential for immediate operation/performance/delivery, promptly delete after need; no indefinite Spotify Content storage | Long-lived playlist snapshots, stage files, recovery backups, candidate pools, URI/name catalogues, description history and event ledgers are not justified merely by reliability value. | Explicit rule; exact scope of immediate-operation exception unresolved |
| Policy III.9 — limited transfer exception for personal data or metadata of user's own playlists | May support a user-directed transfer of own playlist metadata, but does not establish an archive or retention right. | Narrow explicit allowance; storage interaction unresolved |
| Terms V.7–8 — personal-data necessity, objection/disconnection deletion duties | If Spotify Personal Data is processed, consent/disconnect and deletion lifecycle must be demonstrated. | Explicit requirement; existing architecture not proven to satisfy it |
| Policy III.11 — no mimicking/replacing core Spotify experience without prior written permission | Daily's discovery curation adds value, but a playlist manager/curator could be characterized as replacing a Spotify playlist-discovery/management experience. | Explicit rule; product characterization unresolved |

**Effective date:** Spotify's announcement says existing applications must comply by 2027-01-07. Do not treat Personal tier, OAuth, one-user scope, non-commercial use, local computation, user-triggered invocation, or a broker as an exemption.

## 2. Current implementation inventory

This is a code/workflow inventory, not an inspection of any generated or user-specific Spotify data.

| Behavior | Source / endpoint / persistence | Current status | Practical consequence |
|---|---|---|---|
| Taste/genre candidate discovery | `scripts/spotify/spotify_daily_playlist.py`; `scripts/spotify/spotify_discovery.py`; local artist-profile/genre inputs; Spotify `GET /search?type=track` currently resolves track IDs/URIs, names and artist metadata | **CLARIFICATION REQUIRED** | Local ranking survives; Spotify Search's automated access and returned Spotify Content do not have a safe approval basis. |
| Local genre-weighted replacement for Last.fm Pro-only similarity | Daily genre-query helpers in `scripts/spotify/spotify_discovery.py`; local profile/genre data; Daily path no longer needs `artist.getSimilar` | **RECOVERABLE BY REDESIGN** | Keep the local scoring algorithm but ensure its inputs are independently sourced and provenance-labelled. |
| 60 candidates, uniqueness, distinct-artist preference and fallback relaxation | `scripts/spotify/spotify_daily_playlist.py`, `scripts/spotify/spotify_daily_cycle.py`; currently Spotify URI identity and Spotify Search results participate | **RECOVERABLE BY REDESIGN** | Retain deterministic local ranking and uniqueness. Use MBIDs/recording IDs where available, otherwise normalized artist/title and independently sourced ISRC; never persist Spotify IDs as a workaround. |
| Explicit local whitelist/blacklist | Daily preference logic in `scripts/spotify/spotify_discovery.py`; `playlist_removed_tracks.json` currently also contains playlist-derived identity | **VIABLE WITH CONDITIONS** | User-authored preferences remain viable when stored as independent artist/title/MBID rules. Automatically inferred Spotify removal observations are not equivalent to user-authored preferences. |
| Last.fm historical scrobble feedback | `scripts/spotify/spotify_daily_feedback.py`; local `data/scrobbles.json`; Last.fm-origin artist/title/time observations | **RECOVERABLE BY REDESIGN** | Keep this as Last.fm evidence, separately labelled. It can inform familiar-vs-new artists and post-recommendation scrobble matches, but a scrobble is not proof of a Spotify play. |
| Spotify Liked Songs / saved-state feedback | `scripts/spotify/spotify_discovery.py`, `scripts/spotify/spotify_daily_feedback.py`; `GET /me/tracks`, `GET /me/library/contains`; current feedback JSON | **NO REALISTIC ROUTE CURRENTLY KNOWN** for durable Spotify-derived recommendation scoring | III.13 prohibits using Spotify Content to build recommendation functionality/profiles. Moving scoring to a local machine or importing a Spotify export does not change the data provenance. |
| Spotify playback outcome / exposure analytics | `scripts/spotify/spotify_daily_feedback.py`; local `playback_data/segments.jsonl`; Spotify-origin playback tracker observations | **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived listenership analysis | III.13 directly targets derived listenership metrics and user profiles. Do not reconstruct these metrics from exports or Last.fm. |
| Playlist preflight and identity/ownership checks | `scripts/spotify/spotify_daily_preflight.py`; `GET /me`, `GET /playlists/{id}` | **CLARIFICATION REQUIRED** | Even minimal API access in a user-triggered operation needs a written interpretation of III.3/III.14 and Terms IV.3.1. |
| Publish/replace/append/reorder and description update | `scripts/spotify/spotify_daily_cycle.py`, `scripts/spotify/spotify_playlist_manager.py`, `scripts/spotify/spotify_playlist_cloud.py`; `GET /playlists/{id}`, `GET /playlists/{id}/items`, `PUT /playlists/{id}/items`, `POST /playlists/{id}/items`, `PUT /playlists/{id}` | **CLARIFICATION REQUIRED** | Automatic mutation is especially exposed to III.3; user-mediated Spotify UI editing is the conservative practical handoff. |
| Midnight rotation, catch-up, manual force, concurrency and same-day idempotency | `.github/workflows/spotify-daily-midnight-cycle.yml`; schedule entries 04:00/04:15 and 05:00/05:15 UTC; push test trigger; workflow_dispatch; contents/id-token write permissions; cycle script | **CLARIFICATION REQUIRED** | Cron/date/idempotency logic can be retained for local plan generation. It must not be assumed safe when it authenticates to and changes Spotify. |
| Daily feedback observer — Last.fm/user-authored observations | `.github/workflows/spotify-daily-feedback-observation.yml`; `compat/spotify_daily_feedback.py observe`; Last.fm-local scrobbles and user-authored feedback | **RECOVERABLE BY REDESIGN** | Keep a separate-source observer that never authenticates to Spotify and writes only Last.fm/user-authored feedback. |
| Daily feedback observer — Spotify liked/playback reads | Same workflow and observer; Spotify saved-state/playback endpoints and resulting feedback fields | **CLARIFICATION REQUIRED** | These reads are exposed to III.13/III.14 and IV.3.1; they must not be presumed permissible merely because the workflow is read-only. |
| Staging, backups, snapshots, state and audit | `spotify_daily_cycle.py`, `daily_stage_recovery.py`, `spotify_playlist_manager.py`; `assistant_data/spotify/staging/tricky_daily/`, `playlist_backups/`, `assistant_data/spotify/playlists/{id}.json`, `assistant_data/spotify/history/{id}/`, `.github/spotify_playlist_manager_state.json`, `.github/spotify_playlist_manager_audit.jsonl`; workflow uploads backups with 30-day artifact retention and commits selected state | **CLARIFICATION REQUIRED** | Do not create new durable Spotify Content copies on the assumption that they are “backups.” Existing data is not deleted or migrated in this report. |
| Recommendation-memory ledger | `scripts/spotify/daily_recommendation_memory.py`; intended `assistant_data/spotify/daily_recommendation_memory.jsonl` plus manifest/checkpoint/archive concepts | **RECOVERABLE BY REDESIGN** | Keep event-sourcing concept for independent recommendation identities and user feedback. Current schema's Spotify URI/snapshot/liked/trend fields require redesign; repository report notes no confirmed live call sites for its record functions. |
| Description rotation | `spotify_daily_cycle.py`; Spotify `PUT /playlists/{id}`, GET read-back; descriptions also appear in staged/snapshot records | **CLARIFICATION REQUIRED** | A user can edit description in Spotify UI; automated description changes and historical copies remain in the same policy uncertainty. |
| Manual curation in Spotify UI | Spotify first-party user interface, no SHIT API call required | **UNAFFECTED** as a user capability | User can choose, add, remove and reorder tracks manually; this is the safest publishing boundary, but is not an automated Daily cycle. |

### Downstream and operational dependencies

- Central Spotify auth broker and GitHub OIDC token acquisition are dependencies of the two Spotify workflows; central auth does not change policy classification.
- GitHub Actions commits feedback/state and uploads backup artifacts; GitHub persistence is still persistence, not “local-only.”
- Playlist manager lock, ownership, snapshots, audit and recovery gates are important safety engineering but do not create a policy exception.
- Last.fm scrobbles are an independent source. Do not infer missing playback tracker coverage as zero plays, and do not use Last.fm to recreate prohibited Spotify-derived outcomes.
- Shared artist/album profiles and metadata require field-level provenance checks before Daily can safely consume them; a mixed-origin row is not automatically independent.

## 3. Two viable no-paid-service replacement architectures

### Alternative A — Last.fm-first local planner + manual Spotify handoff (recommended)

**Inputs and provenance**
1. Existing Last.fm scrobble history, explicitly tagged `source=lastfm`, with timestamps/artist/title and Last.fm account provenance. Use the already-local history; no new API access is needed for the initial implementation.
2. Independently sourced artist/genre tags from local project profiles only after verifying each field's provenance; otherwise rebuild from Last.fm artist metadata or MusicBrainz.
3. User-authored allow/deny rules and explicit thumbs-up/down in a Daily-local preference file, stored as artist/title/MBID keys.
4. No Spotify playlist, track, playback, saved-state, snapshot or cover-art input.

**Pipeline**
- Normalize artist/title and resolve MBIDs with MusicBrainz when confidently matched.
- Compute familiar-artist weight from Last.fm scrobbles; compute genre affinity from independently sourced tags; reserve a configurable exploration share for low-history/new artists.
- Rank candidates and enforce 60 unique recording identities, first preferring distinct primary artists, then progressively relaxing artist diversity only. Hard exclusions never relax.
- Emit a dated **local plan** (artist, title, MBID, source evidence, score explanation, confidence) without Spotify IDs/URIs or artwork.
- Present a plain text/CSV handoff. Owner searches and adds tracks in Spotify UI, confirms final selection there, and maintains Spotify's playlist/description manually.

**Boundary and retention**
- Local computation can run on demand or on a schedule because it never contacts Spotify; scheduling must not silently turn into a Spotify API action.
- Last.fm data is retained under Last.fm's applicable API terms and privacy expectations, not reclassified as Spotify data. MusicBrainz core data is CC0; supplementary fields carry CC BY-NC-SA 3.0 attribution/share-alike obligations. Preserve per-field source and license metadata.
- Do not retain a “published to Spotify” event unless it is a user-authored confirmation that contains no Spotify Content. Do not store playlist snapshot IDs, Spotify URI, liked state or API read-back.

**Preserves:** 60-item discovery plan, taste relevance from historical Last.fm activity, genre affinity, artist diversity, novelty, hard user-authored exclusions, deterministic scoring, local auditability and no paid API.

**Loses:** automatic exact Spotify catalogue resolution, availability/market checks, automatic playlist publication/reorder/description update, Spotify likes/playback learning, automatic removal reconciliation, Spotify-side read-back and recovery snapshots.

**Feasibility:** free for personal/non-commercial use, with MusicBrainz API limit of one request/second and meaningful User-Agent. MusicBrainz core data is CC0; supplementary data is CC BY-NC-SA 3.0 and needs separate treatment. Last.fm API is available to developers, but its API terms limit use to non-commercial purposes and require reasonable request volume; existing scrobbles can be used without depending on Pro-only similar-artist calls. Local-only mode avoids recurring provider calls altogether.

**Effort estimate:** 2–4 engineering days for a clean independent-source candidate schema, source validators, local plan exporter and synthetic regression tests; more if mixed-origin artist profiles need a full provenance rebuild.

### Alternative B — MusicBrainz-core catalogue planner + optional ListenBrainz signal

**Inputs and provenance**
- MusicBrainz API `/ws/2/artist`, `/ws/2/recording`, `/ws/2/release` and relationships/search endpoints for independently maintained identity/metadata. Use core fields only unless supplementary fields are separately tagged and licensed.
- Optional user-owned ListenBrainz listen history via documented API `https://api.listenbrainz.org`, with the user token supplied by the user and ListenBrainz as explicit source. ListenBrainz says its user listen data/text is CC0; do not silently merge it with Last.fm scrobbles or Spotify playback.
- User-authored preferences and locally generated genre affinity.

**Pipeline**
- User starts a plan build or enables a local-only scheduled build. Resolve seed artists/tracks to MusicBrainz IDs; generate candidate recordings through MusicBrainz artist/release relationships and local tag/profile joins.
- If ListenBrainz is enabled, fetch only the user's ListenBrainz history/stats through documented user-scoped endpoints; use it as a distinct optional preference signal.
- Apply the same 60-track and artist-diversity constraints over MB recording IDs; emit a review plan for manual Spotify UI search/add.

**Boundary and retention**
- No Spotify platform calls in this architecture. MusicBrainz public API use must respect one request/second and a descriptive User-Agent; avoid fixed-time catalogue polling because MusicBrainz explicitly discourages scheduled polling.
- ListenBrainz API uses HTTPS and user tokens for user data. Keep its imported data in a separate provenance namespace and follow MetaBrainz social contract/privacy terms; CC0 availability does not remove privacy/security obligations for personal listen histories.
- Keep no Spotify URI or snapshot data in the plan. User-mediated Spotify editing is outside the automated planner.

**Preserves:** independent catalogue identity, artist diversity, local candidate scoring, optional listening-history personalization and the manual 60-track plan.

**Loses:** immediate Spotify catalogue availability/playability validation, Spotify-specific liked state, Spotify playback outcome analytics, and automatic publication.

**Feasibility:** MusicBrainz API is free for non-commercial use and needs no API key; one request/second limit. ListenBrainz is free/open-source infrastructure with user-token access; no paid API required. This is a stronger independent catalogue route but needs more mapping/quality work than Alternative A.

**Effort estimate:** 4–7 engineering days for an MBID-first candidate builder, rate-limited metadata cache, optional ListenBrainz adapter, provenance-aware scoring and test fixtures.

### Candidates considered but not selected as a compliance shortcut

- **Spotify user export / downloaded playlist JSON:** rejected as a workaround for Spotify-derived analysis or long-term retention. Export does not change provenance or neutralize III.13/IV.3.1.
- **Spotify API calls only after a button click:** not accepted as safe without written clarification; III.3 applies to the assistant itself and III.14 wording includes automated means. User-triggered timing alone is not a textual exception.
- **Spotify Soloist:** official headless player, but not a replacement for playlist search, discovery, durable cataloguing or playlist mutation.
- **Last.fm similar artists:** not required by Daily's current local genre-weighted path and has had a Pro entitlement blocker. Last.fm scrobble history and independent tags remain useful; do not assume every Last.fm API method is free/available.
- **ListenBrainz recommendations:** potentially useful as a separate independent candidate source, but still require source/licence validation and user opt-in; do not import another service's playlists or Spotify-derived material.
- **Public datasets:** MusicBrainz core data is the best-supported free identity layer found. Supplementary data and third-party tag datasets must be individually licence-filtered; no blanket “open dataset” assumption.

## 4. Ordinary engineering issues — separate from policy

These remain engineering/reliability matters and are not cured by a policy decision:

- The current Daily roadmap records repeated 403 cycle failures in December after compile/tests, schedule gate and broker token acquisition; the strongest diagnosis at that time was an uncaught Last.fm similarity request, but the exact production provider response was not captured. The owner-supplied lane history says the Pro-blocked similarity dependency was subsequently replaced with local genre-weighted discovery. That replacement should be verified in code/tests before calling the operational incident resolved.
- Workflow cron has multiple UTC entries to accommodate DST/catch-up; source documentation and actual workflow YAML should remain synchronized.
- Prior same-day duplicate-cycle incident was contained by restoring the test trigger to verify-only. This is an idempotency/release-process issue, not a policy interpretation.
- Backup/state persistence and quota cooldown recovery are reliability controls, but they increase the amount of Spotify Content retained and therefore require a separate retention decision.

## 5. Clarification questions for Spotify

Request written answers through the developer support channel:

1. **Product classification:** “Is a private, single-user, deterministic application that selects music candidates from non-Spotify data and, after explicit owner action, uses Spotify Web API playlist endpoints to search, add, remove or reorder tracks considered an ‘agent or assistant’ under Developer Policy III.3? Does the answer change if no AI is used, no voice/gesture input exists, and the user manually initiates each individual operation?”
2. **Ordinary API access vs automated collection:** “How should developers reconcile Policy III.14's ban on ‘otherwise use any automated means ... to view, access or collect information’ with ordinary documented Web API operations that an SDA needs to display or modify a user's own playlist? Are user-initiated GET/PUT/POST requests permitted, and what exact distinction separates permitted API functionality from prohibited automated collection?”
3. **Temporary operational data:** “Under Developer Terms IV.3.1, may an SDA temporarily hold a user's own playlist item IDs/URIs and snapshot/version identifiers in memory or encrypted ephemeral storage solely to complete one user-requested playlist edit and verify it, then delete them immediately? What maximum retention and fields are permitted? Are recovery backups or audit logs ever permitted?”
4. **Playlist metadata transfer:** “Does Policy III.9's exception for transfer of a user's own playlist metadata allow an application to export that metadata to the same user's local file for a user-requested backup, or does IV.3.1 still prohibit durable retention outside the immediate operation?”
5. **Independent-data recommendation planner:** “Does III.11 restrict a non-Spotify local discovery planner that uses Last.fm-origin scrobbles and MusicBrainz CC0 metadata, produces artist/title suggestions only, and leaves all Spotify search and playlist edits to the user in Spotify's own UI?”

Until answered, do not treat API-driven Daily automation as cleared.

## 6. Test plan for the replacement

Use synthetic fixtures only; do not read existing Spotify-derived records.

- Provenance contract: reject Spotify-origin fields at planner input; assert every candidate's identity, genre and listening evidence has a source/license tag.
- Last.fm adapter: fixture scrobble timestamps, duplicate artist/title variants, missing artist IDs and timezone boundaries; ensure no call to `artist.getSimilar`.
- MusicBrainz adapter: mock 1 req/s throttling, 503, ambiguous matches, no MBID, supplementary-license fields and cache expiry; no network in unit tests.
- Optional ListenBrainz adapter: mock user-token auth failure, pagination, rate limiting and source separation; never fall back to Spotify.
- Ranking: 60 unique MB recording IDs, distinct-artist first pass, progressive artist relaxation only, exact user-authored exclusions never relaxed, deterministic tie-breaks and exploration quota.
- Export: verify no Spotify URI, playlist ID, snapshot ID, cover-art URL, saved state or playback fields appear in generated plan.
- Manual handoff: human review required; plan file is not a playlist write command.
- Regression: preserve source isolation when Last.fm and ListenBrainz are both present; do not sum them into a fictitious unified “plays” field.

## 7. Decisions and next work

- No owner decision is needed to finish this report; this file does not change runtime behavior.
- Buddy should incorporate the updated 2027-01-07 policy wording and moderator guidance into the consolidated report and clarification queue.
- Jockey next: audit Daily's current candidate/profile field provenance and tests using schemas/source only; prototype the independent planner behind synthetic fixtures in a non-production test module only after confirming no shared contracts are affected.
- Do not disable Daily workflows, migrate/delete existing data, change production playlist behavior, call providers, deploy, or alter credentials in this phase.
- Existing Spotify-derived state/snapshot retention remains unresolved and must be handled in the coordinated repository-wide retention review, not independently deleted by Daily.
