# Spotify Policy Compliance — Roadmap

**Status:** Active — three-lane feature-survival assessment consolidated; compliant redesign and implementation remain underway  
**Policy deadline:** 2027-01-07 for existing apps

## Milestones

1. **Source and feature inventory** — map every Spotify endpoint, persisted field, workflow trigger, data writer, downstream consumer and AI exposure without opening user records.
2. **Policy interpretation** — build official source register; separate explicit rules, likely interpretations and unresolved questions; draft Spotify clarification requests.
3. **Immediate safeguards** — identify and stop clearly prohibited new collection/analytics/storage while preserving compliant operations; record each change and test.
4. **Replacement architecture** — preserve Last.fm as historical listening truth; rebuild Library/metadata on independent sources; use Spotify only for immediate, user-authorized operations if permitted; avoid persistent Spotify Content.
5. **Implementation and tests** — implement by workstream with synthetic fixtures and exact provenance; direct-to-main where safe and permitted.
6. **Final verification** — verify workflows, permissions, storage/retention, disconnect behavior, feature availability and all unresolved external decisions. Do not claim compliance until evidence supports it.

## 2026-12-17 — Lane reports consolidated

Jockey's [Daily report](JOCKEY_TRICKY_DAILY_REPORT.md) and Boots' [Library/playback report](BOOTS_LIBRARY_SURVIVAL_REPORT.md) are present on main and have been independently reviewed in [FEATURE_SURVIVAL_REPORT.md](FEATURE_SURVIVAL_REPORT.md). The consolidated matrix distinguishes independent Last.fm capabilities, redesignable local planning, Spotify operations requiring written clarification, and the narrow III.13 analytics/AI-ingestion no-route register. This completes the requested report consolidation, not implementation or compliance verification.

**Next milestone:** preserve the field-level provenance boundaries in the replacement architecture, then review the owner decision on written Spotify clarification. Jockey and Boots retain implementation ownership in their respective lanes.

## Workstream deliverables

- Buddy: policy source register, consolidated matrix, written Spotify questions, integrated architecture and owner digest.
- Jockey: Daily endpoint/data-flow map, HTTP 403 diagnosis from code/tests only, compliant minimum Daily design, implementation and test acceptance.
- Boots: Library/playback/playability/snapshots/analytics map, independent-source replacement, contained feature backlog and implementation.

## Non-goals / safeguards

- No Spotify-derived user records, playlist contents, listening histories or cover art in AI tools.
- No live provider calls/writes, playlist writes, deployments, credentials or purchases without separate explicit operational authorization.
- No paid APIs or new recurring costs.
- No broad data deletion. Any policy-required deletion must be narrow, provenance-aware and tied to exact official wording.
- No PR as default; use direct-to-main for tested work when repository controls permit. Never bypass branch protection.


## 2026-12-16 — Feature survival report

An initial owner-facing feature survival and recovery report is published at [FEATURE_SURVIVAL_REPORT.md](FEATURE_SURVIVAL_REPORT.md). The report is explicitly provisional until Jockey and Boots complete their source-level workaround deep dives and Buddy independently reviews the results. The current phase is report/design only; no data deletion, migration, workflow disabling or live provider operation is authorized by this report request.


## 2026-12-16 — Buddy independent policy review

The initial feature matrix received a clause-level precision pass against Spotify's current official [Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms). The report now distinguishes the Policy III.9 own-playlist metadata transfer allowance from Terms IV.3.1's persistent-storage restriction, and separates independent Last.fm listening analytics from Spotify-derived analytics prohibited by Policy III.13.

**Current next action:** inspect the live Jockey and Boots lane deliverables after their scheduled runs; independently challenge classifications and workaround fidelity, then publish the integrated matrix. Do not claim final consolidation while either technical report is missing.


## 2026-12-18 — III.3 evidence refinement

Jockey's 2026-12-17 run surfaced public Spotify staff-moderator guidance that III.3 applies to an assistant application itself, not only voice/gesture control. A second staff response declined to classify AI-assisted search/recommendation examples individually and stated III.3 has no written-permission route. Buddy incorporated both into POLICY_MATRIX.md and FEATURE_SURVIVAL_REPORT.md. This is staff guidance, not a formal SHIT-specific determination. The deterministic scheduled curator remains **CLARIFICATION REQUIRED**; conservative redesign must not assume confirmation buttons, one-user use, tier changes or removal of voice resolve the issue.

**Next:** maintain a source/decision register, pursue a precise official clarification channel where available, and review Jockey's independent-planner design without taking over its implementation. The separate per-directory README inventory project remains queued; resume it from a fresh full tracked-tree enumeration and exclude the immutable archive.


## 2026-12-19 — Independent-source identity boundary refinement

A 2026-12-10 Spotify staff-moderator response says rankings built only from a developer's own non-Spotify data are not covered by Spotify's terms, but tracks identified through Spotify still count as Spotify data: https://community.spotify.com/forum/en/discussion/comment/7567310. This is public staff guidance, not formal SHIT-specific approval.

Buddy added the finding to the integrated report and policy matrix. The replacement architecture must preserve provenance through entity resolution and joins: independent Last.fm/local scores do not make Spotify-returned identifiers or metadata independent. Keep Spotify catalogue resolution separate from independent ranking and historical analytics; do not feed Spotify-resolved candidates into durable taste profiles. Existing statuses are unchanged; implementation conditions are tightened. III.3/III.14 catalogue access and III.9/Terms IV.3.1 retention remain unresolved.

Official Policy and Terms were rechecked on 2026-12-19; no policy change or SHIT-specific written determination was found. No Spotify Content/user records were accessed, and no provider or production operations were performed.



## 2026-12-20 — Boots workflow evidence integrated

Reviewed Boots' 2026-12-19 source-only verification and added its precise distinctions to FEATURE_SURVIVAL_REPORT.md. The reference-library workflow is a scheduled/manual/self-triggering collector that persists Spotify-derived snapshots even though it does not mutate Spotify playlists; the weekly freshness review is a separate local-only planner with zero provider requests/writes. The playback tracker and analytics builder confirm the narrow III.13 no-route finding. Existing classifications are unchanged. Next: continue source-register maintenance and pursue written clarification for III.3/III.14 and III.9 + IV.3.1. No records or provider operations were accessed or performed.

## 2026-12-22 — Boots revalidation

Boots appended a dated revalidation checkpoint to [BOOTS_LIBRARY_SURVIVAL_REPORT.md](BOOTS_LIBRARY_SURVIVAL_REPORT.md), commit `36b988ddac19bfc9d49d444e65ad27e398c60636`. The checkpoint reconfirms the III.13 analytics boundary, the III.14 automated-collection uncertainty, and the III.9 / Terms IV.3.1 storage/retention uncertainty; it also records the reference-library vs local freshness-review workflow distinction. No runtime or stored data was changed.

**Next Boots tasks:** finish schema/source-only field-level provenance joins, then implement the isolated local similarity replacement only if all inputs are demonstrably independent and synthetic tests can enforce that boundary. Do not take over Jockey's Daily planner or Buddy's consolidated policy register.

## 2026-12-24 — Buddy source revalidation

Buddy appended a current-source addendum to [FEATURE_SURVIVAL_REPORT.md](FEATURE_SURVIVAL_REPORT.md), commit `e5a107713e2f3c7ff1aee30d548dedf315017695`. It rechecks the Jan 7, 2027 effective date, Terms IV.4.1–IV.4.4 AI restrictions, IV.3.1 and V.7–8 lifecycle controls, and clarifies that Personal-tier endpoint availability and Spotify Soloist do not remove the policy blockers. No feature status changed. Next: keep the written Spotify questions visible and reconcile operational schedules/retention before the effective date; do not take over Jockey or Boots implementation lanes.


## 2026-12-25 — Boots policy revalidation

Boots re-read the current official Policy and Version 11 Terms and appended a clause-specific supplement to [the Library survival report](BOOTS_LIBRARY_SURVIVAL_REPORT.md), commit `480ec300dc310ad3d01938aa549f0ff6785aaef8`. Terms IV.2.4.1 explicitly names tools used to retrieve, duplicate or index Spotify Content including playlist data; application to the scheduled reference-library collector is a high-risk interpretation, not a Spotify-specific determination. III.13 remains the explicit blocker for Spotify-derived listening metrics. No status was upgraded and no operational/data changes were made.

**Next Boots tasks:** finish the schema/writer/consumer provenance map without opening stored records; then prototype local artist similarity from allowlisted independent-source fields with synthetic negative tests. Keep Spotify search/resolution and snapshot retention clarification-gated.
## 2026-12-26 — Boots field-level provenance map

Published [BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md](BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md) at commit `600a7a21167963dd6aaa84d30e0555a132ade795`. The map pins the Spotify reference collector's field families and write destinations, playability observation merge path, Spotify-ID alias surface in MusicLibrary, playback segment-to-analytics path, additional Daily consumers, and the separate zero-provider freshness planner. It also specifies an independent-core provenance contract and synthetic acceptance tests. No feature status was upgraded and no runtime/data/provider operation occurred.

**Next Boots task:** prototype a standalone local similarity scorer over an explicit independent-source schema using synthetic fixtures. First verify the discovery module's shared call sites and tests; do not modify shared discovery, canonical Library, or Daily contracts without owner approval. Keep Spotify Search resolution separate and clarification-gated.


## 2026-12-27 — Boots policy revalidation checkpoint

Boots re-opened the official Policy and Terms. Effective date remains 2027-01-07; III.3/III.9/III.13/III.14 and Terms II/III.1.1/III.1.3 were reconfirmed. Lane statuses did not change. The detailed dated checkpoint, fidelity limits, independent-source candidates, test plan, estimates and Spotify clarification questions are recorded in `BOOTS_LIBRARY_SURVIVAL_REPORT.md`. Next: maintain provenance boundary design and prepare synthetic-only tests for the independent Library core/local similarity; do not touch Spotify-backed runtime, snapshots or stored data pending the policy decisions and applicable phase approval.

## 2026-12-28 — Jockey Daily official-source revalidation

Jockey re-opened the currently published official Spotify Developer Policy and Developer Terms. The pages state an effective date of 2027-01-07 for the Policy and Terms Version 11. Daily's status matrix is unchanged: independent-source planning remains recoverable by redesign; Spotify API search/resolution, automated reads/writes, schedules and persistent snapshots/feedback remain clarification-gated; Spotify-derived analytics remain no realistic route currently known under III.13. The lane report contains the exact source map, alternative designs, estimates and clarification questions. No Spotify records/provider operations or runtime/data/workflow changes occurred. Next Jockey action: keep the independent local planner design/test boundary concrete and wait for written interpretation before any Spotify API-dependent Daily scope; do not take over Boots' independent Library scorer or Buddy's policy register.


## 2026-12-28 — Boots independent-source verification

Boots revalidated the live Spotify Policy/Terms and independently checked MusicBrainz and ListenBrainz terms/API constraints. The report now distinguishes MusicBrainz CC0 core data from supplementary CC BY-NC-SA data, records its non-commercial/no-key/one-request-per-second API constraints, and flags ListenBrainz listen data as public CC0 with token-authenticated access and privacy implications. Neither source reconstructs Spotify state. Spotify-derived playback metrics remain blocked under explicit III.13; Last.fm-only analysis remains a distinct unaffected source; playlist snapshots/playability remain clarification-gated. Next: isolated synthetic-only local similarity scorer, with no shared integration until call-site/ownership review.

## 2026-12-29 — Independent similarity scorer design

**Done:** isolated module contract and synthetic test plan documented in [BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md](BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md). The scorer is deliberately separate from Spotify resolution and the existing shared discovery call path.

**Next:** verify current main and lane ownership, then implement pure scoring + synthetic tests without provider access. Do not integrate into shared discovery until a separate impact review confirms consumers and compatibility.

## 2026-12-30 — Boots source and policy revalidation

Boots revalidated current official clauses and current mainline source/workflow evidence in [BOOTS_LIBRARY_REVALIDATION_2026-12-30.md](BOOTS_LIBRARY_REVALIDATION_2026-12-30.md). The update confirms the field-level join risk between Spotify playlist ingestion and canonical Library rows; distinguishes snapshot/backup/playability uncertainty from the explicit Policy I.13 bar on Spotify-derived listenership metrics; and records MusicBrainz/local independent-profile options with cost and licence constraints. No production behavior or data was changed.

**Next:** Boots owns synthetic provenance tests and independent-profile similarity redesign; Buddy owns consolidation and written Spotify clarification tracking. Existing playlist snapshot, playability and assistant-operation uncertainties remain unresolved pending authoritative answers.


## 2026-12-31 — Boots Last.fm access clarification

Last.fm's official-account update dated 2026-11-26 says that from 2026-12-01 only track.scrobble, track.updateNowPlaying, auth.getSession and auth.getToken remain outside the Pro requirement; ordinary read methods such as user.getRecentTracks, artist.getSimilar and tag lookups require Pro. Existing locally stored Last.fm-origin history remains locally analyzable, but no-paid-service continuity of API read-back is not assured. Preserve source separation and do not treat Last.fm as a substitute for Spotify playback metrics. See [Boots' detailed addendum](BOOTS_LIBRARY_SURVIVAL_REPORT.md).
