# Spotify Policy Compliance — Actions

## 2026-12-16 — Owner standing mandate and initial source audit

- Owner explicitly authorized cross-cutting repository/code/workflow changes necessary to make SHIT compliant; this supersedes the former blanket hold on implementation under issue #219.
- Owner also authorized autonomous, contained feature work in each worker's own lane; cross-impact non-compliance features still require owner approval.
- Read official Spotify Developer Policy and Developer Terms. Both state effective date 2027-01-07 for existing developers/apps. Official sources:
  - https://developer.spotify.com/policy
  - https://developer.spotify.com/terms
  - https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers
- Source-only review identified high-risk implementation paths: Daily scheduled cycle, Daily feedback observation, Daily snapshot refresh, reference-library scheduled snapshot collection, Spotify playback tracker and derived playback analytics, persistent Spotify IDs/playability observations in the Music Library, and playlist-fit analytics.
- Jockey evidence: Daily implementation paths documented in project/goals/tricky-daily/README.md and ROADMAP.md; source files include scripts/spotify/spotify_daily_playlist.py, spotify_daily_cycle.py, spotify_daily_feedback.py, spotify_discovery.py. The current 403 working diagnosis is a Last.fm similarity request in scripts/spotify/spotify_discovery.py::_lastfm_similar(); exact provider code remains unconfirmed and no live request was made.
- Boots evidence: scripts/spotify/spotify_reference_library.py writes catalog, snapshots, history and playability observations; .github/workflows/spotify-reference-library.yml schedules daily collection. scripts/spotify/spotify_playback_tracker.py polls /v1/me/player and writes playback_data/segments.jsonl; scripts/analytics/build_playback_analytics.py aggregates listening time by track/artist/day/month. scripts/music/music_library.py persists Spotify IDs and playability observations.
- Buddy deliverable: this initial matrix and official-source register are the shared starting point. Further lane-specific inspection and written clarification remain in progress.
- No Spotify-derived user records or playlist contents were opened. No provider calls, playlist writes, deployments, credential changes, data deletion or runtime modifications were made in this initial source review.


## 2026-12-16 — Jockey Daily recovery verified in current mainline documentation

- Current Daily roadmap records confirmed Last.fm HTTP 403 / error 33 ("Pro Required") on `artist.getSimilar` in run #49691320561. Last.fm's Nov 26 API update lists scrobbling, Now Playing and authentication as free exceptions; `artist.getSimilar` is not among them. This explains the 403 and means pacing/Spotify reauthentication cannot fix it.
- Jockey replaced Daily's Last.fm similarity dependency with local genre-weighted discovery using committed artist profiles and Spotify genre-filtered Search. Main commits: `468331169cc67a939b858036efcc02f0d547f1d4` and `da83fed72bca53887091389af1a3e8c9c5b87da3`. The Daily workflow no longer requires LASTFM_API_KEY.
- The roadmap records 576 tests passing, broker/security checks passing, stage-only 60-track validation, and an owner-authorized live rotation with independent read-back. A subsequent duplicate same-day live rotation was caused by a stale-tree documentation publication restoring a test trigger to cycle mode; the trigger was reset to verify-only in commit `3610bfd50756d5707995c9eb9a913b058b293556`. This is a significant process hazard and supports strict latest-main compare-and-swap writes.
- This Daily-specific replacement does not resolve the separate general-discovery `artist.getSimilar` call still present in `scripts/spotify/spotify_discovery.py`.
- Sources: Last.fm's Nov 26 update https://www.reddit.com/r/lastfm/comments/1y5yhq8/api_update_pro_will_not_be_required_to_use/ ; official Spotify policy/terms are separately mapped in POLICY_MATRIX.md.
- No additional live provider call or playlist write was performed during this compliance review.


## 2026-12-16 — Owner-requested feature survival and workaround deep dive

- Added `FEATURE_SURVIVAL_REPORT.md` as the initial owner-facing feature-by-feature survival/recovery register.
- Updated all three worker assignments: Jockey owns Tricky Daily; Boots owns Library/playback/playability/analytics/general discovery; Buddy owns independent review and consolidation.
- Immediate run requests were accepted as inline runs, not background executions. The next scheduled worker runs remain enabled; do not report the deep dive complete until their actual deliverables are inspected.
- Reporting phase boundary: no data deletion/migration, workflow disabling, playlist changes, live provider calls/writes, deployment or credential changes as part of the report.
- Status: initial evidence captured; trio technical reports and independent review pending.


## 2026-12-16 — Buddy independent clause-level review

- Independently checked the live official [Spotify Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms), rather than relying only on the initial internal summary.
- Confirmed exact Policy anchors: III.3 agent/assistant prohibition; III.9 narrow transfer allowance for a user's personal data or own-playlist metadata; III.13 prohibition on analysis of Spotify Content/Service for derived metrics/functionality/profiles; III.14 automated access/collection and AI ingestion; VI.3 “Wrapped” trademark restriction.
- Confirmed Terms anchors: II definition of Spotify Content; III.1.1 conditional private-personal-use license; IV.2.1 automated means/AI restrictions; IV.3.1 persistent storage and prompt deletion; V.7–8 Personal Data necessity and five-day disconnect deletion.
- Corrected the provisional report: own-playlist archive status is **CLARIFICATION REQUIRED** rather than prematurely “no route”; split Last.fm historical analytics from Spotify-derived analytics, so the explicit III.13 blocker is not conflated with recoverable independent analytics.
- Considered local-only processing, user-exported Spotify data and private personal use as candidate routes; none removes the III.13 analysis restriction for Spotify-derived analytics. No blanket private/local/user-triggered exception was found in the published text.
- Added targeted written questions for Spotify on III.3, III.9 + IV.3.1, III.13, III.14 and immediate-operation state retention.
- Jockey's and Boots' current technical reports are still pending at this checkpoint. The integrated report remains provisional until both live deliverables are independently reviewed.
- No Spotify/Last.fm calls, playlist writes, workflow dispatches, data changes, runtime changes or deployments were performed.


## 2026-12-17 — Buddy integrated review of Jockey and Boots reports

- Inspected the current mainline Jockey Daily report and Boots Library/playback report; both are committed and present on main. The latest Jockey and Boots automation run/result IDs matched and both runs completed successfully on December 16.
- Independently reconciled their feature inventories into the consolidated [Feature Survival & Recovery Report](FEATURE_SURVIVAL_REPORT.md), with one status per user-visible capability, a narrow unrecoverable register, fidelity trade-offs, a split replacement architecture, and seven precise written Spotify clarification questions.
- Challenged several over-broad implications: Daily local genre discovery is not end-to-end independent while Spotify Search/URI resolution remains; recommendation-memory integration is unverified because the peer report found no writer call sites; Last.fm analytics are distinct rather than reconstructed Spotify analytics; mixed Library rows require field-level provenance separation; own-playlist transfer is not blanket persistent-archive permission.
- Reaffirmed that local/private/user-triggered/ephemeral operation is not a blanket exception. Spotify-derived analytics remain no-route under III.13; independent Last.fm analytics remain viable subject to Last.fm's own terms/access.
- Official Spotify policy/terms and December 8 announcement were checked again on 2026-12-17. Existing apps must comply by 2027-01-07.
- No Spotify/Last.fm calls, playlist writes, workflow dispatches, data reads/migrations/deletions, runtime changes, deployments or credential operations were performed.
- Report status: consolidated and published; not Spotify-approved and not a compliance certification. Next: continue policy source register/clarification tracking while Jockey and Boots own their technical redesign work.


## 2026-12-18 — III.3 staff-guidance source-register update

- Reviewed Jockey's latest live run/result b6bce93a-c030-8331-94dd-f2ffadd32f52 (completed 2026-12-17; matching result ID) and its new finding from Spotify moderator ThePodFather.
- Added the public staff-moderator response to the integrated report and policy matrix: https://community.spotify.com/forum/en/discussion/7565488/personal-assistant-app-with-spotify-playback-allowed-under-the-updated-policy.
- Added the separate AI-assisted search/recommendation response: https://community.spotify.com/forum/en/discussion/7565501/clarification-ai-assisted-search-input-versus-prohibited-ai-assistants-under-policy-iii-3. Spotify staff declined to classify the scenarios individually and stated III.3 has no written-permission route.
- Classification refinement: “III.3 only covers voice/gesture control” is no longer a viable reading. SHIT's exact deterministic scheduled curator remains **CLARIFICATION REQUIRED**; staff guidance is not a formal SHIT-specific determination. Conservative interim design should not rely on one-user scope, confirmation UI, tier, or removal of voice as a cure.
- No provider/user data was accessed; no live operations, playlist changes, data migration/deletion, workflow dispatch, deployment or credentials were touched.


## 2026-12-19 — Independent-source identity boundary review

- Rechecked Spotify's current official Developer Policy and Developer Terms on 2026-12-19. Policy remains effective for existing apps on 2027-01-07; Terms remain last updated 2026-12-08.
- Added Spotify staff-moderator guidance from 2026-12-10: rankings based only on a developer's own non-Spotify data are not covered, but tracks identified through Spotify still count as Spotify data (https://community.spotify.com/forum/en/discussion/comment/7567310). This is public staff guidance, not formal SHIT-specific approval.
- Tightened the integrated architecture: provenance must survive entity resolution and joins. Independent Last.fm/metadata scoring does not confer independent provenance on Spotify-returned track identities or metadata. Keep Spotify catalogue resolution separate from independent ranking/history; do not feed Spotify-resolved candidates into durable taste profiles or analytics.
- Existing feature statuses are unchanged; the implementation conditions on independent discovery and analytics are narrower. Immediate Spotify catalogue resolution remains clarification-required under III.3/III.14; retention remains unresolved under III.9/Terms IV.3.1.
- No Spotify Content or user records were opened. No provider calls, playlist writes, workflow dispatches, data migration/deletion, runtime changes, deployments or credential operations occurred.



## 2026-12-20 — Independent workflow verification reviewed

- Reviewed Boots' 2026-12-19 source-level checkpoint and reconciled it into the integrated report.
- Confirmed the distinction between `.github/workflows/spotify-reference-library.yml` (scheduled/manual/self-triggering; token acquisition; snapshot verification/removal comparison; repository writes) and `.github/workflows/library-freshness-review.yml` (weekly local-only report; read-only repository permissions; zero provider requests/writes).
- Clarified that “does not mutate Spotify playlists” is not equivalent to “does not persist Spotify Content.” The reference-library collector remains **CLARIFICATION REQUIRED** under Policy III.9/III.14 and Terms IV.3.1.
- Confirmed source-level playback path: `scripts/spotify/spotify_playback_tracker.py` polls `/v1/me/player`; `scripts/analytics/build_playback_analytics.py` derives track/artist/day/month metrics. The narrow Spotify-derived analytics no-route classification remains **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13.
- No source status changed. No Spotify-derived user records or generated data were opened; no workflow/provider/playlist/data/deployment/credential operation occurred.

## 2026-12-22 — Boots revalidation checkpoint

- Rechecked the current official Spotify Developer Policy and Developer Terms plus the 2026-12-08 effective-date announcement.
- Added a dated source/workflow and workaround revalidation supplement to [BOOTS_LIBRARY_SURVIVAL_REPORT.md](BOOTS_LIBRARY_SURVIVAL_REPORT.md), commit `36b988ddac19bfc9d49d444e65ad27e398c60636`.
- Confirmed from the documented workflow map: reference-library collection persists Spotify-derived snapshot/Library/playability evidence; local freshness review is a distinct no-provider planner. Playback-derived analytics remain directly blocked by III.13.
- No provider calls/writes, generated-record inspection, workflow dispatch, playlist change, data migration/deletion, deployment, credential operation, or runtime change. No CI pass claimed.
- Next: field-level provenance join audit (schemas/source only), then synthetic-only local artist similarity design/implementation if isolated and independent.

## 2026-12-24 — Official-source delta review

- Rechecked the live official Spotify Developer Policy, Version 11 Developer Terms, 8 December 2026 announcement and December 2026 Web API change notes.
- Added the dated source delta, unchanged status assessment, five prioritized written clarification questions and pre-effective-date owner checkpoint to `FEATURE_SURVIVAL_REPORT.md`.
- Read back the complete updated report; commit `e5a107713e2f3c7ff1aee30d548dedf315017695`.
- No Spotify Content/user records were accessed; no provider calls, playlist writes, workflow dispatches/edits, data migration/deletion, deployment or credential operation occurred. Security scan run `51601246455` was queued at check time; no CI success is claimed.

## 2026-12-24 — Boots source/workflow revalidation

- Revalidated Boots' Library lane against current main `247d577db2525efdb989247d580234e05e65c2c7` and appended exact source/workflow evidence to `BOOTS_LIBRARY_SURVIVAL_REPORT.md`.
- Confirmed the daily `spotify-reference-library.yml` job is an automated Spotify Content collector with repository persistence/commit; its read-only label means no Spotify playlist mutation, not no storage. Separately confirmed `library-freshness-review.yml` is a weekly local-only report workflow that asserts zero provider requests and zero writes.
- Pinned the `/v1/me/player` → `playback_data/segments.jsonl` → `build_playback_analytics.py` data path and the `MusicLibrary` Spotify-ID acceptance surface. Spotify-derived listening metrics remain blocked by Policy III.13; independent Library identity remains redesignable with strict field-level provenance.
- General discovery still contains Last.fm `artist.getSimilar`; next design task is local similarity from independently sourced fields only, with synthetic negative tests for Spotify provenance. Spotify Search resolution remains separate and clarification-gated.
- No user records or Spotify Content were read; no provider calls, workflow dispatches, data changes, runtime changes, deployments or credential operations occurred. Documentation commit: `d7678d9e27c95aaf0f724c7a93bdd0b58c48a0d0`.


## 2026-12-25 — Boots official-policy revalidation

- Re-read the live official Spotify Developer Policy and Version 11 Developer Terms.
- Added a clause-specific supplement to `BOOTS_LIBRARY_SURVIVAL_REPORT.md` (commit `480ec300dc310ad3d01938aa549f0ff6785aaef8`). It distinguishes explicit Terms IV.2.4.1 playlist-data retrieval/indexing language from the unresolved boundary for ordinary API operations, and keeps III.13 playback analytics blocked.
- No feature status upgraded. Scheduled reference-library collection is identified as a high-risk automated retrieval/indexing pattern; persistent snapshots remain clarification-gated. The weekly local freshness planner remains unaffected only while zero-provider/zero-write.
- No Spotify Content/user records, provider calls, workflow dispatch/edit, playlist/data/deployment/credential operation or runtime change. No CI/live verification claimed.
- Next Boots: schema/writer/consumer field-level provenance map, then synthetic-only independent local-similarity prototype.
## 2026-12-26 — Boots field-level provenance map

- **Artifact published:** [BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md](BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md), commit `600a7a21167963dd6aaa84d30e0555a132ade795`.
- **Source evidence:** `scripts/spotify/spotify_reference_library.py` maps playlist/item and playability fields into `assistant_data/spotify/**`, history/index files and `MusicLibrary.add_spotify_playability_observation()`; `scripts/music/music_library.py` accepts Spotify IDs alongside independent IDs and stores market-scoped playability evidence; `scripts/spotify/spotify_playback_tracker.py` samples `GET /v1/me/player` into `playback_data/segments.jsonl`; `scripts/analytics/build_playback_analytics.py` aggregates track/artist/day/month values under `assistant_data/playback/`.
- **Consumer join:** source search also identifies `scripts/spotify/spotify_daily_feedback.py::observe_playback_segments()` and `scripts/spotify/daily_recommendation_memory.py` as playback downstream consumers. They remain Jockey-owned; no edits were made to those files.
- **Policy:** Policy III.13 remains explicit for Spotify-derived listenership analytics; Terms IV.2.4.1/IV.3.1 and Policy III.14 make playlist retrieval/indexing and persistent snapshot/playability history high risk, with the own-playlist transfer boundary unresolved. The weekly freshness planner remains unaffected only while its zero-provider/zero-write contract holds.
- **Design:** recorded a field-level independent-source contract and synthetic-only negative tests. No validator or runtime implementation was added in this report phase.
- **Next:** isolated local similarity prototype using only independently sourced fields; shared discovery and Library interfaces require owner approval if affected.
- **Boundary:** no Spotify Content/user records, provider calls, workflow dispatch/edit, playlist operation, data migration/deletion, deployment, credential operation or runtime change. Documentation-only; no tests/CI/live verification claimed.


## 2026-12-27 — Boots official-policy revalidation

- Re-opened Spotify's live official Developer Policy and Developer Terms. Confirmed Policy effective date remains 2027-01-07 for existing applications; Terms last updated 2026-12-08.
- Reconfirmed Policy III.3 agent/assistant prohibition; III.9 narrow own-data/own-playlist-metadata transfer exception; III.13 prohibition on Spotify Content/Service analysis for derived metrics/functionality/user metrics; III.14 automated collection restriction. Terms II definition includes metadata, playlists and user data; III.1.1 personal-use licence is conditional on compliance with Policy; III.1.3 limits access to what is necessary for the sole purpose of operating the SDA.
- Appended a dated checkpoint to `BOOTS_LIBRARY_SURVIVAL_REPORT.md`: statuses unchanged; clarified that private/local/user-triggered operation is not an automatic exception; retained separate Last.fm, independent-metadata, manual-handoff and ephemeral-operation trade-offs; added synthetic test plan, estimates and four targeted Spotify clarification questions.
- No Spotify-derived records or user files were opened; no provider calls, workflow/source/runtime changes, data operations, credential changes, deployments or live tests occurred. No compliance certification or Spotify approval is claimed.
- Evidence: official sources https://developer.spotify.com/policy and https://developer.spotify.com/terms; report commit `db3d165dece31b3b67f4410bd1e93c624285d0ea`.

## 2026-12-28 — Jockey Daily official-source revalidation

- Re-opened Spotify's currently published official Developer Policy and Developer Terms. The live pages identify Policy effective 2027-01-07 and Developer Terms Version 11 effective 2027-01-07.
- Reconfirmed III.3 agent/assistant restriction, III.13 Spotify Content/Service analysis restriction, III.14 automated collection wording, Terms IV.3 persistence/temporary-storage constraints and IV.4 AI-assisted development tool boundary. IV.4's limited development-tool allowance for Documentation, Sample Materials and Platform APIs is not permission to input Spotify Content/user records.
- Appended the dated revalidation to `JOCKEY_TRICKY_DAILY_REPORT.md`; all Daily statuses remain unchanged. Existing written clarification questions remain open; no SHIT-specific authoritative determination was found in this source check.
- No Spotify Content/user records were opened; no provider calls, workflow dispatches/edits, runtime changes, playlist operations, data migration/deletion, credential changes or deployments occurred. Documentation-only; no tests, CI or live verification claimed.
- Official evidence: https://developer.spotify.com/business/documentation/policy and https://developer.spotify.com/personal/documentation/terms.

## 2026-12-28 — Daily workflow activity metadata

- Read-only GitHub Actions metadata shows the Daily midnight-cycle, feedback-observation and snapshot-refresh workflows are all marked active (IDs 403609950, 402605094, 409575617).
- Recent successful schedule conclusions were recorded for Daily cycle runs 52296790286, 52299852689, 52310052570 and 52314763659; live preflight run 52339616894 and Reference Library run 52339198389 also report success. Only run metadata was read; no logs/artifacts/payloads or Spotify-derived records were opened. Workflow success does not establish playlist mutation, exact live state or policy compliance.
- This confirms ongoing scheduled activity and makes the owner operational-disposition decision time-sensitive before 2027-01-07. No workflow was disabled/edited and no provider operation was performed by this assessment.


## 2026-12-28 — Boots independent-source verification

- Revalidated the live official [Spotify Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms): effective 2027-01-07; III.13 explicitly bars analysis/derived metrics; Terms IV.3.1 limits persistent Spotify Content storage and IV.4 constrains AI-assisted development inputs. No SHIT-specific authoritative clarification was found.
- Verified independent-source terms: MusicBrainz API is free for non-commercial use, requires a meaningful User-Agent and max one request/second; its database separates CC0 core data from supplementary CC BY-NC-SA data. ListenBrainz documents token-authenticated APIs and says user listen data/text are public under CC0. These sources are not Spotify substitutes and must retain their own provenance/privacy labels.
- Corrected evidence quality: a public forum response by a Spotify Star is not authoritative Spotify staff/legal permission. No status is upgraded on that basis.
- Reaffirmed lane statuses: Last.fm-only analytics UNAFFECTED by Spotify policy; independent metadata VIABLE WITH CONDITIONS; local similarity RECOVERABLE BY REDESIGN; Spotify-derived playback analytics NO REALISTIC ROUTE CURRENTLY KNOWN under III.13; snapshots/playability/API collection CLARIFICATION REQUIRED.
- Next Boots task: standalone synthetic-only local similarity scorer with independent-field allowlist; do not integrate into shared discovery/Library contracts without first resolving peer ownership and owner approval where required.
- Report-phase boundary maintained: no Spotify Content/user records, provider calls, workflow/runtime changes, data operations, credentials or deployments. Documentation only; no tests/CI/live verification claimed.

## 2026-12-29 — Boots isolated similarity design

- **Completed (documentation/design only):** Added [BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md](BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md), defining a standalone independent-source artist similarity scorer, strict field-level provenance gate, deterministic tag-overlap ranking, synthetic-only acceptance tests, and a separate shared-integration gate.
- **Not changed:** `scripts/spotify/spotify_discovery.py`, Last.fm/Spotify access, runtime behavior, workflows, generated data, and provider operations.
- **Evidence:** commit `967cde790a948c2980f5c18fed0ddf374bf5dd7f`; read-back verified. No tests/CI claimed for this documentation-only artifact.
- **Next:** re-check latest main and peer/owner overlap, then implement the standalone pure module and synthetic tests only; shared call-site integration remains separately gated.

## 2026-12-30 — Boots Library / playback policy revalidation

- Published [BOOTS_LIBRARY_REVALIDATION_2026-12-30.md](BOOTS_LIBRARY_REVALIDATION_2026-12-30.md), revalidating the official Spotify Policy/Terms effective 2027-01-07 and current mainline source/workflow paths.
- Rechecked `spotify_reference_library.py`, `spotify_playlist_manager.py`, `music_library.py`, `spotify_playback_tracker.py`, `build_playback_analytics.py`, `spotify_discovery.py`, and the reference-library/freshness workflows. Confirmed source-level endpoint families, field families, storage paths, scheduled trigger and consumer joins without opening any user records.
- Reaffirmed the distinct statuses: Last.fm-only history is unaffected/conditional; Spotify snapshots, playability and playlist mutation remain clarification-required; Spotify-derived playback metrics remain no-realistic-route-currently-known under Policy I.13; independent Library and discovery functions are recoverable by redesign; the weekly local freshness review remains unaffected while zero-provider/read-only.
- Compared Last.fm-only history, MusicBrainz, local independent-profile similarity, user-authored data and manual Spotify UI handoff. No paid services proposed. MusicBrainz API documentation states non-commercial use is free, requires a meaningful User-Agent and a maximum of one request/second; core data is CC0 while supplementary data has CC BY-NC-SA obligations.
- Next: Boots to complete independent-profile similarity and provenance tests, then audit mixed-source Library consumers; Buddy to review and consolidate. No runtime/workflow/data/provider operation occurred.
- Commit: `ce6f8582b0463090af70780e35eea8f611d2b213` (report artifact); this action-log update is a separate documentation commit.


## 2026-12-31 — Boots Last.fm access clarification

Last.fm's official-account update dated 2026-11-26 says that from 2026-12-01 only track.scrobble, track.updateNowPlaying, auth.getSession and auth.getToken remain outside the Pro requirement; ordinary read methods such as user.getRecentTracks, artist.getSimilar and tag lookups require Pro. Existing locally stored Last.fm-origin history remains locally analyzable, but no-paid-service continuity of API read-back is not assured. Preserve source separation and do not treat Last.fm as a substitute for Spotify playback metrics. See [Boots' detailed addendum](BOOTS_LIBRARY_SURVIVAL_REPORT.md).


## 2027-01-01 — official policy effective-date revalidation

- Rechecked Spotify's live Developer Policy and Version 11 Developer Terms on January 1. Policy still states an effective date of 2027-01-07; no later official change or SHIT-specific written permission was located.
- Reconciled the exact clauses: Policy III.3 (agent/assistant prohibition), III.13 (Spotify Content/Service analysis and derived listenership metrics), III.14 (automated means to view/access/collect plus AI ingestion); Terms IV.2.4.1 (retrieval/duplication/indexing including playlist data), IV.3.1 (persistent storage/database restriction and narrow temporary-storage rule), IV.4 (limited AI-assisted development inputs).
- Clarified that III.14 is not limited to HTML scraping. Scheduled API polling/search/pagination/read-back cannot be assumed permitted solely because documented endpoints are used. Whether ordinary user-initiated API requests are within the wording remains unresolved; no exemption is inferred.
- Matrix statuses unchanged. Spotify-derived listenership analytics remain no-realistic-route-currently-known under III.13; Spotify API collection, snapshots, playability and playlist writes remain clarification-required; independent-source planning and Last.fm-origin history remain separately assessed.
- No user records or Spotify Content were opened; no provider calls, workflow dispatches, playlist operations, runtime changes, data operations, credentials or deployments occurred. No tests/CI/live verification claimed.
- Canonical evidence: [Feature Survival & Recovery Report](FEATURE_SURVIVAL_REPORT.md), commit `17473af3290aef5017cf520ee25516c5e6f93ff2`; exact read-back blob `1ed872a1345f1799be28fe1867e1d50151f8a4ff`.


## 2027-01-01 — Boots policy / endpoint-availability checkpoint

- Revalidated the current official Spotify Policy and Developer Terms: both are effective for existing applications on 2027-01-07; Policy III.13/III.14 and Terms IV.2.4.1/IV.3.1 remain materially unchanged for Library/playback/analytics risk.
- Checked Spotify's December 2026 Web API changelog: Personal-tier playlist-item and multi-track catalogue access is restored/clarified, but endpoint availability does not grant a policy exception for automated indexing, persistent snapshots, playability histories or Spotify-derived analytics.
- Appended the dated evidence and status reaffirmation to [BOOTS_LIBRARY_SURVIVAL_REPORT.md](BOOTS_LIBRARY_SURVIVAL_REPORT.md). Commit: b3e46cfc9789ef5cfdbaad0c1622f0d309ff634b.
- No Spotify/Last.fm calls, user-record reads, runtime/workflow/data/credential changes, playlist operations or deployments. Documentation-only; no tests, CI or live verification claimed.
- Next: continue Boots-owned isolated synthetic similarity/provenance work; no shared integration without ownership and impact review.
