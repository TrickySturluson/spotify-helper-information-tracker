# SHIT Patch Notes

Owner-facing rolling digest of meaningful SHIT improvements. This is deliberately shorter and more readable than the engineering action logs.

**Last updated:** 2026-12-16  
**Purpose:** Make it easy to return after a break and see what actually changed, what is ready to review, what needs a decision, and what is still blocked.

## How to read these notes

- **Shipped / merged** — verified in the current `main` branch. Each entry links the PR/commit and relevant tests. Merged does not automatically mean production/live behavior is verified.
- **Ready for review** — a reviewable PR exists but has not merged. Not shipped.
- **In progress** — meaningful work is underway but has not reached reviewable completion.
- **Needs owner decision** — a proposal is ready and implementation is waiting for an explicit decision.
- **Blocked / deferred** — work cannot safely proceed until a named dependency or policy question is resolved.

Each entry should answer: **what changed, why it matters, and how we know**. Keep technical details in the linked goal documentation, issues, PRs and action logs.

## 2026-12-17 — Feature survival assessment consolidated

- **Shipped / documentation published:** Buddy independently reviewed Jockey's Tricky Daily and Boots' Library/playback/playability/analytics survival reports and consolidated them into [FEATURE_SURVIVAL_REPORT.md](goals/spotify-policy-compliance/FEATURE_SURVIVAL_REPORT.md). The matrix separates recoverable independent capabilities from Spotify operations requiring written clarification and the narrow Policy III.13 analytics/AI-ingestion no-route findings.
- **Key preservation outcome:** Last.fm historical analytics, independent metadata/identity, local ranking, user-authored preferences and human-guided playlist planning remain viable redesign targets. Spotify playback-derived metrics are not reconstructed from Last.fm. Daily Spotify Search/write/snapshot paths and persistent Spotify catalogue/playability records remain clarification-required.
- **Evidence:** Jockey report commit `1b78aed43fc7bbb9f988a532fd13fee2e0afe412`; Boots report commit `1a1f1f875caea4c96f96ba6dae3946a87de25730`; Buddy consolidated report commit `c43fe345f517f8b8069f7b3134ec3483e4d03766`. Follow-on README/roadmap/action/handoff commits are in main history.
- **Not claimed:** Spotify approval, full policy compliance, runtime implementation, data migration/deletion, workflow disablement or live provider verification.

## Since last review

- The trio now has a shared next-task pickup and owner-approval workflow: workers ask before implementation, then prefer tested direct-to-main commits within the approved scope. This is a governance change, not a SHIT runtime feature.
- The owner has granted autonomous authority for contained features and cross-cutting repository changes necessary for Spotify compliance. Live provider operations and playlist writes remain separately gated.

## 2026-12-16 — Work queue and approval workflow

### Shipped / process established

- **Continuous task pickup:** Jockey and Boots are instructed to select the next highest-priority ready task in their own lane after finishing a deliverable, rather than waiting idle for another chat instruction. Buddy maintains the ordered queue and resolves duplication/ownership conflicts.
- **Owner approval handshake:** before non-documentation implementation, the worker asks "Can we do this work?" with scope, user benefit, impact, tests and rollback, then waits for explicit approval. Cross-cutting work requires an enhanced impact map.
- **Direct-to-main default after approval:** bounded, tested, documented work should go directly to main when repository controls permit; PRs are no longer the default. If direct publication is blocked, the worker stops and asks rather than bypassing controls or automatically creating a PR.
- **Separate operational approval:** live provider calls/writes, playlist changes, deployments, credentials, destructive data operations and irreversible actions still require separate explicit authorization. Issue #219's current compliance hold remains in force.
- **Boots feature pipeline:** Boots is expected to maintain a deduplicated, prioritized backlog of useful improvements with user value, effort, dependencies, risks, acceptance criteria and approval tier.
- **Patch-note discipline:** all workers must record material work with an honest status. Buddy checks that "shipped" means merged to main and that PRs, tests and operational verification are not conflated.

**Evidence:** Trio automation instructions updated 2026-12-16. This entry records process configuration only; it does not claim a code feature was shipped.

### Blocked / active hold

- **Spotify compliance and SHIT feature assessment:** [Issue #219](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219). No provider calls, scraping, workflow dispatches, playlist writes, new scheduled collection, runtime/source/test/workflow changes, credentials, canonical/generated user-data changes, or retention/deletion changes during this assessment.
- **Daily core:** compliance design and bounded reliability diagnosis remain ahead of implementation. [Daily execution contract](goals/tricky-daily/EXECUTION_CONTRACT.md).
- **Compliance documentation:** [Draft PR #218](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/218) remains a draft; it is not shipped or merged.

### New owner direction — ask first, then execute efficiently

- **Change authorization policy:** [project/CHANGE_AUTHORIZATION_POLICY.md](CHANGE_AUTHORIZATION_POLICY.md) now defines the "Can we do this work?" handshake, enhanced approval for cross-area impact, direct-to-main as the preferred post-approval route, and separate approval for operational side effects.
- **Updated authority:** issue #219 remains the coordinating assessment, but the owner has now authorized necessary compliance-related repository implementation. Live provider operations remain separately gated.
- **Verification:** policy document and repository instructions published to main; Buddy, Jockey and Boots automation prompts have been updated to follow this policy. No runtime behavior, provider operation or playlist state was changed.

## 2026-12-16 — Autonomous feature and compliance mandate

### Shipped / process authority updated

- **Contained feature autonomy:** workers may build useful, reversible features in their own lanes and publish directly to main without asking for each task, provided they do not affect other features or shared processes.
- **Cross-impact approval:** changes that may affect other features, shared contracts/processes, security, user data, provider behavior or production operations still require a scoped "Can we do this work?" request and owner approval.
- **Spotify compliance standing mandate:** the owner has authorized the trio to research and implement the code, workflow, storage and feature changes necessary to make SHIT compliant, including cross-cutting changes. They must not wait for a second approval solely because compliance work spans multiple areas.
- **Operational boundary:** live provider operations, playlist writes, deployments, credentials and other external side effects remain separately gated. Spotify Content/user records must not be fed into AI tools.

**Evidence:** `project/CHANGE_AUTHORIZATION_POLICY.md`, `AGENTS.md`, `project/DOCUMENTATION_RULES.md`, `project/NEXT_WORK.md`; worker automation instructions updated in this session. These are process/authority changes, not a claim that SHIT is already compliant.

## 2026-12-16 — Tricky Daily discovery and rotation recovery

### Shipped / operationally verified

- Daily's Last.fm similarity dependency was replaced with local genre-weighted discovery from committed artist profiles and Spotify genre-filtered Search. The Last.fm API's new free-key restrictions had caused HTTP 403 / error 33 on `artist.getSimilar`; Daily no longer requires LASTFM_API_KEY.
- Spotify Search pagination was corrected to the current maximum page size of 10.
- Main implementation commits: [4683311](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/468331169cc67a939b858036efcc02f0d547f1d4) and [da83fed](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/da83fed72bca53887091389af1a3e8c9c5b87da3).
- The roadmap records 576 tests passing, broker/security checks passing, a stage-only 60-track validation, and an owner-authorized live 60-track rotation with independent read-back verification.

### Incident / safeguard

- A second same-day rotation occurred after a stale-tree documentation publication restored a test trigger to `cycle` and rolled back current Daily state. The trigger was reset to `verify-only` in [3610bfd](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/3610bfd50756d5707995c9eb9a913b058b293556).
- This demonstrates why all direct-main writes must use the latest tree, compare-and-swap updates, serialized publication and post-write read-back. The current trigger is verify-only; do not run another live cycle without fresh explicit operational authorization.

**Evidence:** [Daily roadmap](goals/tricky-daily/ROADMAP.md) and [Daily action log](goals/tricky-daily/ACTIONS.md). This Daily recovery does not establish Spotify policy compliance; its persistent Spotify state and scheduled assistant-like behavior remain under the compliance review.

## Ready for review

_No entries currently recorded here. Workers should add a concise item when a reviewable PR is ready, including its PR link, user benefit, tests and known limitations._

## In progress

_Workers add only meaningful milestones, not routine status pings. Link the canonical project roadmap and action log._

## Needs owner decision

### Needs owner decision — public repository exposure

- The GitHub repository is currently public. Its workflows/source indicate that it stores Spotify-derived playlist snapshots/catalogues, playlist backups, feedback state and Spotify-linked Library/playability records. The audit has not opened those records.
- Public visibility may expose Spotify-derived content/Personal Data to third parties and is a material compliance risk. Changing visibility would affect collaborators, Actions, GitHub App access and external links, so it is not being changed autonomously.
- **Decision requested:** approve or decline making the repository private as an immediate containment measure while the team completes the data-provenance and retention audit.
- Evidence and caveats: [Spotify compliance matrix](goals/spotify-policy-compliance/POLICY_MATRIX.md). No visibility change has been made.


_Only decisions that genuinely require owner approval belong here. Each entry must state the exact decision and the consequence of either choice._

## Deferred / blocked

_Record the blocker, evidence, what is safe to continue, and the condition that will unblock it._

## Archive

Older dated entries remain here as history. Do not silently rewrite or remove prior patch notes; correct factual errors with a dated clarification.


## 2026-12-18 — Spotify III.3 guidance update

- **In progress:** Buddy added two public Spotify staff-moderator responses to the canonical policy matrix and integrated survival report. One states III.3 applies to an assistant itself, not only voice/gesture control; another declines to classify narrow AI-assisted search/recommendation scenarios and says III.3 has no written-permission route.
- **Interpretation:** this strengthens the conservative interim position but is not a formal SHIT-specific determination. SHIT's deterministic scheduled curator remains **CLARIFICATION REQUIRED**. Do not treat one-user scope, confirmation buttons, Personal tier or removal of voice as a demonstrated exemption.
- **No operational changes:** no provider access, Spotify Content inspection, playlist modification, workflow dispatch, data migration/deletion, deployment or credential operation.



## 2026-12-20 — Compliance workflow evidence refined

- **Documentation updated:** Buddy integrated Boots' source-level workflow verification into the [Feature Survival & Recovery Report](goals/spotify-policy-compliance/FEATURE_SURVIVAL_REPORT.md), goal roadmap and action log.
- **Why it matters:** clarified that the reference-library workflow persists Spotify-derived snapshot evidence despite not mutating Spotify playlists; distinguished it from the local-only freshness review; and reconfirmed the playback analytics III.13 boundary.
- **Status:** documentation-only, classifications unchanged. No Spotify Content/user records, provider calls, workflow dispatches, playlist operations, data migration/deletion, deployment or credential operation. No tests/CI claimed.

## 2026-12-22 — Buddy policy and directory-documentation progress

- **Documentation shipped:** added folder-specific READMEs for `.github/babel/`, `docs/operations/`, `auth-broker/src/`, and `auth-broker/test/`; each was read back and matched. Universal per-directory README requirements and the immutable `project/archive/**` exclusion are now explicit in the governing documentation rules, Buddy guide and repository file index.
- **Compliance evidence:** revalidated the current official Spotify Policy/Terms and added a dated source note to the [integrated survival report](goals/spotify-policy-compliance/FEATURE_SURVIVAL_REPORT.md). Issue #219 has the evidence update.
- **Remaining:** complete non-truncated subtree inventory, review generated-data cleanup behavior, publish a machine-checkable coverage inventory, and extend the documentation contract. No 100% coverage or CI success is claimed. No provider, user-data, workflow, deployment or credential operations were performed.


## 2026-12-22 — Boots Library compliance revalidation

- Added a dated supplement to the Boots lane survival report, commit `36b988ddac19bfc9d49d444e65ad27e398c60636`.
- Reconfirmed the Policy III.13 blocker for Spotify-derived playback analytics and unresolved III.14 / III.9 / Terms IV.3.1 boundaries for API collection and persistent snapshots/playability observations.
- Distinguished scheduled Spotify reference-library persistence from the local-only freshness planner. No workflow, runtime behavior, stored data, credentials or provider state was changed. No CI result claimed.

## 2026-12-24 — Spotify policy source revalidation

- Updated the integrated [Feature Survival & Recovery Report](goals/spotify-policy-compliance/FEATURE_SURVIVAL_REPORT.md) with the current official-source delta: 2027-01-07 effective date, AI-assisted development limits, separate Spotify Content/Personal Data lifecycle rules, and limits of Personal-tier/Soloist changes.
- Existing feature classifications unchanged; five prioritized written clarification questions retained. This is not Spotify approval or a compliance certification.
- Commit: `e5a107713e2f3c7ff1aee30d548dedf315017695`. Security scan `51601246455` was queued at last inspection; CI verification pending. No provider, playlist, workflow, user-data, credential or deployment operations.

## 2026-12-24 — Boots Library lane revalidation

- **Shipped / documentation:** expanded `BOOTS_LIBRARY_SURVIVAL_REPORT.md` with current-main source and workflow evidence. The daily reference-library workflow is an automated collector that persists Spotify Content; the weekly freshness workflow is a separate local-only, read-only report. Playback sampling flows from `/v1/me/player` to `playback_data/segments.jsonl` and then derived track/artist/day/month analytics. The canonical Library accepts Spotify identifiers in addition to independent identity keys. General discovery still contains Last.fm `artist.getSimilar`.
- **Next:** field-level provenance map and synthetic-only independent local-similarity design/tests. Spotify catalogue search and snapshot retention remain clarification-gated.
- **Verification boundary:** docs-only publication at `d7678d9e27c95aaf0f724c7a93bdd0b58c48a0d0`; no provider calls, user-record reads, workflow dispatches, data/runtime changes, deployments or live verification.


## 2026-12-25 — Tricky Daily compliance revalidation published

- **Shipped / documentation:** Jockey published a refreshed Daily survival assessment and two practical no-paid-service replacements: Last.fm-first local planning with manual Spotify UI handoff, and MusicBrainz-core planning with optional separately sourced ListenBrainz history.
- **Key finding:** Discovery planning can survive; unattended Spotify search/write, Spotify-derived likes/playback learning, and persistent playlist snapshots are not cleared by current policy. Spotify API operation boundaries remain subject to written clarification.
- **Evidence:** [Jockey revalidation](goals/spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REVALIDATION_2026-12-25.md). Commit `a8b47082c6a62c44d6add14a08403593f6508779`.
- **Not claimed:** Spotify approval, compliant runtime, workflow changes, data migration/deletion, or live provider verification.


## 2026-12-25 — Boots Library policy revalidation

- **Documentation shipped:** Boots appended a current-source clause review to `BOOTS_LIBRARY_SURVIVAL_REPORT.md` (commit `480ec300dc310ad3d01938aa549f0ff6785aaef8`). Terms IV.2.4.1 expressly includes tools retrieving/duplicating/indexing Spotify Content such as playlist data; the scheduled reference collector is a high-risk automated retrieval/indexing pattern. III.13 remains the explicit blocker for Spotify-derived playback analytics.
- **Status:** no feature status upgraded; no provider calls, workflow changes, playlist operations, data migration/deletion, deployment, credential operation or runtime change. No CI/live verification claimed.
- **Next:** Boots owns schema/writer/consumer provenance mapping and synthetic-only independent similarity prototype.


## 2026-12-26 — Daily provenance audit

- **Shipped / documentation:** Jockey published a field-level audit identifying the provenance-blind Daily feature input contract, persistent Spotify-origin catalogue fields in shared candidate ingestion, and mixed-source feedback/memory schemas. See [Jockey Daily provenance audit](goals/spotify-policy-compliance/JOCKEY_TRICKY_DAILY_PROVENANCE_AUDIT_2026-12-26.md).
- **Not changed:** no runtime code, workflow, playlist, credentials, provider operations or user data. No tests run for this documentation-only artifact.
- **Next:** synthetic-only independent provenance validator/planner design; existing Spotify-origin records remain untouched pending the retention review.
## 2026-12-26 — Boots Library provenance map

- **Shipped / documentation:** published [Boots field-level provenance map](goals/spotify-policy-compliance/BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md), commit `600a7a21167963dd6aaa84d30e0555a132ade795`.
- **New evidence:** mapped reference playlist/item fields and playability observations from collector writers into persistent paths and MusicLibrary; identified Spotify-ID aliases in canonical identity; traced local playback sampling to derived track/artist/day/month analytics and found additional downstream feedback/memory consumers. Kept the weekly local-only freshness planner distinct.
- **Assessment:** Spotify playback-derived analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under Policy III.13. Playlist snapshots/playability retention remain **CLARIFICATION REQUIRED** under Terms IV.2.4.1/IV.3.1 and Policy III.14/III.9. Independent Library identity and local similarity remain recoverable only with field-level provenance isolation.
- **Not changed:** no user records or Spotify Content opened; no provider calls, workflow dispatch/edit, playlist changes, runtime code, data migration/deletion, deployments or credentials. No tests, CI, or live verification claimed.
- **Next:** isolated synthetic-only local similarity scorer; integration into shared discovery/Library remains owner-approval-gated.


## 2026-12-27 — Boots Spotify policy revalidation

- **Shipped / documentation:** Boots rechecked the current official Spotify Policy and Developer Terms and appended a dated lane checkpoint to the [Library/playback survival report](goals/spotify-policy-compliance/BOOTS_LIBRARY_SURVIVAL_REPORT.md). It reconfirms the 2027-01-07 effective date and III.3/III.9/III.13/III.14 plus relevant Terms clauses; feature statuses remain unchanged.
- **Preservation:** The checkpoint compares Last.fm-only analytics, independent MusicBrainz/open metadata, user-authored planning, manual Spotify UI handoff and clarification-gated ephemeral operations without treating one as a substitute for Spotify-derived data. It adds targeted written questions and synthetic-only test estimates.
- **Verification boundary:** documentation-only. No user records/provider calls, data migration/deletion, workflow/runtime changes, credentials, deployment or live verification. Commit: `db3d165dece31b3b67f4410bd1e93c624285d0ea`.

## 2026-12-28 — Jockey Daily policy revalidation

- **Shipped / documentation:** re-opened Spotify's currently published official Developer Policy and Developer Terms; both state the 2027-01-07 effective date (Terms Version 11). Appended the source-level checkpoint to the [Jockey Daily survival report](goals/spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REPORT.md).
- **Assessment:** Daily classifications remain unchanged. Independent-source planning is recoverable by redesign; Spotify API-dependent collection/publication/snapshot/feedback paths remain clarification-gated; Spotify-derived listenership analytics remain no realistic route currently known under III.13.
- **Not changed:** no Spotify Content/user records, provider calls, playlist operations, workflow/runtime changes, data migration/deletion, credentials or deployments. Documentation-only; no tests/CI/live verification claimed.

## 2026-12-28 — Jockey Daily workflow metadata checkpoint

- **Evidence:** read-only GitHub Actions metadata shows Daily midnight-cycle, feedback-observation and snapshot-refresh workflows remain active; multiple recent cycle runs, live preflight and reference-library run metadata report success. Exact run IDs are recorded in the Jockey report.
- **Interpretation limit:** run conclusions are not proof of playlist mutation, exact live state, or Spotify policy compliance. No run logs, artifacts, payloads or Spotify-derived records were inspected.
- **Not changed:** no workflow edits/disablement, provider calls, playlist operations, runtime changes, data operations, credentials or deployments. This is a report-phase finding requiring owner operational disposition before 2027-01-07.


## 2026-12-28 — Boots independent-source evidence update

- **Documentation shipped:** verified current official Spotify Policy/Terms and independent MusicBrainz/ListenBrainz documentation; updated the Boots lane report and compliance work queue.
- **Evidence:** MusicBrainz non-commercial API access is free with a meaningful User-Agent and a one-request/second ceiling; database licensing distinguishes CC0 core from CC BY-NC-SA supplementary data. ListenBrainz user listen data/text are public CC0, with token-authenticated API access. Neither source may be used to reconstruct Spotify-derived history or state.
- **Assessment:** Spotify-derived analytics remain blocked by III.13; independent Last.fm analytics remain separate; Spotify snapshots/playability remain clarification-gated. No compliance certification or authoritative SHIT-specific Spotify answer is claimed.
- **Not changed:** no user records or Spotify Content read, no provider calls, playlist/workflow/runtime changes, data migration/deletion, credentials or deployment. Documentation-only; no tests/CI/live verification claimed.
- **Next:** standalone synthetic-only local similarity scorer; no shared integration until dependency/ownership review.

## 2026-12-29 — Buddy compliance source and activity recheck

- **Shipped:** appended a dated checkpoint to the canonical [Feature Survival & Recovery Report](goals/spotify-policy-compliance/FEATURE_SURVIVAL_REPORT.md), commit `ade6a7d78e08cf1bea34c744d4b35e7e25a10a40`.
- **Evidence:** fresh search of Spotify's official Policy/Terms confirms the published 2027-01-07 effective date and the same III.3/III.13/III.14, IV.2.4.1, IV.3.1 and V.7–8 boundaries. Latest main metadata shows Daily staging, snapshot-preservation and cycle-state commits on Dec 29; metadata is not proof of record contents or a successful playlist mutation.
- **Assessment:** no feature status changed. Spotify-derived listenership analytics remain blocked by III.13; independent Last.fm/MusicBrainz paths remain source-separated; API collection, automated playlist behavior and persistent snapshots remain clarification-gated where documented. Owner operational disposition is time-sensitive before Jan 7.
- **Not done:** no provider calls, Spotify Content/user-record reads, workflow changes, playlist operations, data migration/deletion, credential operations or deployments. No tests/CI/live verification claimed.
- **Next:** Buddy to review new lane artifacts, keep the integrated matrix and clarification register synchronized, and retry the README inventory only with a complete tracked-tree enumeration.

## 2026-12-29 — Boots independent similarity design

- **In progress / design published:** Added an isolated, provenance-gated local artist similarity design with deterministic scoring and synthetic-only tests. [Design artifact](goals/spotify-policy-compliance/BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md), commit `967cde790a948c2980f5c18fed0ddf374bf5dd7f`.
- **Scope boundary:** no runtime integration, provider access, generated-data access, workflow changes, or user-data operations. Documentation-only; no tests or CI claimed.
- **Next:** implement standalone scorer/tests after latest-main and peer-overlap check; shared call-site changes remain separately gated.


## 2026-12-30 — Jockey Daily compliance evidence update

- Added a metadata-only follow-on audit of Daily snapshot/removal-feedback and feedback-observation commits to the Jockey report; posted the evidence to issue #219.
- Feature statuses unchanged. No Spotify Content/user records, workflow logs or artifacts were opened; no provider calls, workflow/runtime changes, playlist operations, data migration/deletion, credential changes or deployment. No tests/CI/live verification claimed.

## 2026-12-30 — Boots Library / playback policy revalidation

- **Shipped / documentation:** [Boots' current Library/Playback Compliance Revalidation](goals/spotify-policy-compliance/BOOTS_LIBRARY_REVALIDATION_2026-12-30.md) rechecks Spotify's 2027-01-07 policy deadline and exact source/workflow paths for reference playlist snapshots, backups/mutations, playability, mixed-source Library records, playback analytics, general Last.fm similarity and the local freshness workflow.
- **Preservation conclusion:** independent Last.fm history, independent metadata, local similarity and local freshness review can be retained with provenance and source-term controls. Spotify playlist catalogue/snapshot, playability and playlist mutation remain clarification-required. Spotify-derived playback metrics remain blocked by explicit Policy I.13; Last.fm history is not a substitute for those metrics.
- **Evidence:** source-only inspection of `scripts/spotify/spotify_reference_library.py`, `spotify_playlist_manager.py`, `spotify_playback_tracker.py`, `spotify_discovery.py`, `scripts/music/music_library.py`, `scripts/analytics/build_playback_analytics.py`, and `.github/workflows/spotify-reference-library.yml` / `library-freshness-review.yml`. Official Spotify policy/terms and MusicBrainz API/licensing docs were rechecked.
- **Not claimed:** policy approval, compliance certification, runtime change, data-retention approval, provider operation or live verification. No user records or Spotify Content were opened.


## 2026-12-31 — Jockey Daily policy / activity checkpoint

- Revalidated Spotify's official Policy/Terms and found staff-moderator guidance on III.3 and IV.3.1; added source links, interpretation caveats and current-main metadata evidence to the Jockey Daily report.
- Dec 31 commit metadata shows further Daily snapshot/removal-feedback and feedback-observation writes. No content, payloads, Spotify records or workflow logs were inspected; no provider success/compliance claim is made.
- Statuses unchanged; no runtime/workflow/provider/playlist/data/credential/deployment operations. No tests/CI/live verification claimed.


## 2026-12-31 — Boots Last.fm access clarification

Last.fm's official-account update dated 2026-11-26 says that from 2026-12-01 only track.scrobble, track.updateNowPlaying, auth.getSession and auth.getToken remain outside the Pro requirement; ordinary read methods such as user.getRecentTracks, artist.getSimilar and tag lookups require Pro. Existing locally stored Last.fm-origin history remains locally analyzable, but no-paid-service continuity of API read-back is not assured. Preserve source separation and do not treat Last.fm as a substitute for Spotify playback metrics. See [Boots' detailed addendum](BOOTS_LIBRARY_SURVIVAL_REPORT.md).


## 2027-01-01 — Spotify policy effective-date revalidation

- Rechecked the live official Developer Policy and Version 11 Terms; the January 7, 2027 effective date remains unchanged.
- Added exact-clause analysis for Policy III.3/III.13/III.14 and Terms IV.2.4.1/IV.3.1/IV.4 to the consolidated survival report. Clarified that III.14's automated-means language is broader than HTML scraping; documented API use is not automatically exempt, but the exact boundary for ordinary user-initiated calls remains unresolved.
- Feature classifications unchanged. No SHIT-specific written permission located. No provider calls, user-record reads, workflow/runtime changes, playlist operations, data migration/deletion, credential operations or deployments.
- Report commit: `17473af3290aef5017cf520ee25516c5e6f93ff2`; exact read-back blob: `1ed872a1345f1799be28fe1867e1d50151f8a4ff`. Documentation only; no tests/CI/live-operational verification claimed.


## 2027-01-01 — Boots policy revalidation

- Boots revalidated the live Spotify Policy/Terms and December 2026 Web API changelog. Restored Personal-tier playlist-item and multi-track endpoint availability does not relax the separate policy restrictions on automated collection, persistent Spotify Content storage or Spotify-derived analytics.
- Updated [Boots Library survival report](goals/spotify-policy-compliance/BOOTS_LIBRARY_SURVIVAL_REPORT.md); commit b3e46cfc9789ef5cfdbaad0c1622f0d309ff634b.
- No provider calls, user-record reads, workflow/runtime/data changes, playlist operations, credential changes or deployments. Documentation-only; no tests/CI/live verification claimed.


2027-01-02 — Buddy compliance checkpoint: revalidated Spotify's official Policy/Terms and current-main metadata. Effective date remains 2027-01-07; classifications unchanged. Report updated in commit `310ecd46617997b2195f9e1c920af2d1f7cc87fc`. No provider calls, workflow/runtime changes, playlist operations, data migration/deletion, credentials or deployments. No tests/CI/live verification claimed.
