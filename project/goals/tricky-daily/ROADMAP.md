# Current operational incident — 2026-12-16

**Status:** Scheduled automated rotations are currently failing and have not been verified since the previously documented live cycle. Runs [#49405133049](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49405133049) and [#49412441579](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49412441579) on December 14, and [#49688313444](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49688313444) and [#49691320561](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561) on December 16, passed compile/full tests, schedule gate and broker token acquisition, then failed in the Daily cycle with raw HTTP 403. December 16 green runs #49678606446 and #49681867115 were schedule-gate no-ops, not successful rotations. The strong working diagnosis is an uncaught direct Last.fm similarity-request HTTPError in `scripts/spotify/spotify_discovery.py::_lastfm_similar()`; the original provider response body/code is unavailable, so the exact cause remains unconfirmed.

The active Daily owner must read and maintain [FAILURE_RUNBOOK.md](FAILURE_RUNBOOK.md). The bounded Last.fm diagnostic and request-pacing fix was published directly to main in commit [6eb0077f8eab46c5ddec5f8c965279a2fae2944b](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/6eb0077f8eab46c5ddec5f8c965279a2fae2944b). The exact same source/test contents passed Daily curator tests #49769868373, Mobile Auth Broker Tests #49769868292 and security scan #49769868278 on PR-head commit `36dd983f0843aedf45dfa36cc59141e4a52e3e32`; post-push mainline Daily curator tests #49770385455 and public security scan #49770385311 both passed on the direct implementation commit. PR #214 remains open/draft as an audit trail, and original PR #213 remains preserved as stale history. The synthetic error-code fixture does not prove the production Last.fm error code.

**Next P0:** confirm the failing provider and actual error details, repair the underlying cause or add a safe tested fallback, then verify a later scheduled 60-track cycle with state/audit and independent Spotify read-back. CI, broker token issuance, and read-only preflight do not count as a successful rotation. No live cycle is authorized by this investigation.

---

# Tricky Daily — Roadmap

**Last reviewed:** 2026-12-09  
**Status:** Daily's transactional publication, exclusion, feedback, and recent-listening foundations exist, but current operational recovery work remains proposed in draft PR #204 and must be reviewed before use. The append-only recommendation-memory foundation is present on main but is not yet integrated into candidate selection, publication/verification, or the scheduled outcome observer. Recent listening momentum and liked/post-add feedback already exist; repeat-exposure cooldowns, artist saturation control, and outcome-driven scoring remain unfinished. The user has reported recurring artists/tracks and similar ordering (including Sound of Ceres and VIAL); measure this as a quality issue rather than assuming a specific scoring defect.

## P0 priority — restore dependable core Daily operation first (user reaffirmed 2026-12-13)

**Priority decision:** Establishing Tricky Daily's core functionality is the immediate highest-priority Daily objective. Recommendation intelligence, memory enrichment, cooldown tuning, and diversity/scoring improvements must not displace restoring a dependable daily rotation. A clever recommender is not useful if the playlist is not actually updating.

### Current operational concern
- The last confirmed completed Tricky Daily rotation recorded in the recovery audit was November 30, 2026. Later scheduled attempts have not established a successful new rotation; the December 9 attempt returned HTTP 403, while the December 10 live preflight verified Spotify authentication and playlist access without modifying the playlist.
- A passing preflight, snapshot refresh, feedback observation, or green workflow is not a successful rotation. Count a cycle as complete only after the intended workflow has run the full publication path and independent Spotify read-back verifies the result.
- The exact source of the HTTP 403 remains to be identified. Do not assume token expiry or repeatedly retry a live write without identifying the failing endpoint and operation.

### Required order of work
1. **Diagnose and restore the scheduled path:** inspect the exact failing 403 request and response context; verify workflow dispatch, central credential use, permissions/scopes, quota/cooldown handling, and the playlist mutation endpoint separately. Confirm the schedule's Eastern-time behavior and catch-up path.
2. **Prove a safe end-to-end cycle:** use dry-run/stage and read-only verification first. Validate candidate generation, 60 unique playable tracks, exact blacklist/whitelist enforcement, distinct-artist retry/fallback behavior, transactional stage and recovery backup, description update, publication, and independent ordered Spotify read-back. Live publication requires the existing explicit authorization and safeguards; this roadmap does not grant new write permission.
3. **Restore daily observability:** record scheduled invocation, actual start/completion, stage outcome, publication outcome, read-back result, playlist snapshot, and a clear failure reason. Distinguish a true rotation from a no-op, preflight, snapshot refresh, or feedback-only run. Alert/escalate on a missed or failed daily cycle instead of silently reporting workflow success.
4. **Demonstrate reliability:** verify the next scheduled cycle and subsequent daily cycles, including delayed-run recovery and duplicate-dispatch protection. Do not mark core operation restored based on one green check or a manual preflight.
5. **Only then expand recommendation intelligence:** wire the existing recommendation-memory ledger end-to-end, then implement track cooldowns, rolling artist saturation/order penalties, and offline diversity evaluation. These remain important, but follow the core reliability gate.

### Core-functionality acceptance criteria
- A scheduled Eastern-time invocation reliably reaches the intended Daily cycle, with documented catch-up behavior.
- A successful cycle means the playlist was actually updated (or a correctly audited idempotent no-op was proven) and independently read back from Spotify; workflow completion alone is insufficient.
- Successful publication contains exactly 60 unique valid track URIs, respects hard exclusions and explicit whitelist semantics, and has a verified description and order.
- Staging, snapshots, recovery/rollback, audit records, quota cooldowns, and duplicate/concurrency protections remain intact.
- Failures identify the failing stage and endpoint without leaking credentials; no blind retries or safety bypasses.
- A missed scheduled cycle is visible and actionable.
- No recommendation enhancement may weaken the core publication, exclusion, or recovery invariants.

## Purpose
Maintain a reliable daily 60-track discovery playlist that balances familiar taste with fresh discoveries, learns from meaningful feedback, and never overrides explicit user exclusions or playlist safety controls.

## User requirements and invariants
- Publish exactly 60 valid, unique Spotify track URIs on a successful cycle.
- Complete one successful Tricky Daily rotation per Eastern calendar day under the documented schedule, with a recovery delivery for delayed Actions; snapshot refresh alone does not count as playlist rotation.
- Prefer distinct artists; retry for alternate tracks and progressively relax artist diversity only as a last resort. Never relax track uniqueness or exclusions.
- Removed/blacklisted tracks are absolute exclusions in normal runs, forced runs, retries, fallback expansion, and final publication.
- Reconcile whitelist/blacklist and live playlist state on every run, including forced runs. Only an explicit playlist-local whitelist entry matching the Spotify track URI or normalized primary-artist/title identity can clear that exact removal; current playlist presence alone is never approval. A stale or unaligned snapshot must not overwrite newer user decisions.
- Forced runs bypass the clock gate only. They must retain the same reconciliation, safety, staging, validation, description update, audit and read-back requirements as scheduled runs.
- Update the rotating playlist description on a successful forced cycle as well as a scheduled cycle, and verify the returned value.
- Learn from actual listening, likes/saves and explicit removals without confusing playlist exposure or missing tracker coverage with rejection. Liked tracks may be down-ranked, not automatically excluded.
- Last.fm scrobbles remain historical source-of-truth evidence; Spotify playback-tracker observations are optional prospective evidence with explicit coverage gaps.
- Keep Daily's own exposure/feedback model separate from generic playlist-fit calibration. Scheduled rotation is neutral housekeeping, not a negative signal.
- Playlist writes remain scoped to the specifically authorized Tricky Daily exception and documented controls; this does not authorize writes to other personal playlists.

## Force/idempotency correction — 2026-11-06

The P0 invariant is **force bypasses the clock gate only**. This is now implemented: `should_run_cycle()` receives the force flag, while `cycle_already_completed(config, cycle_date)` is evaluated independently and cannot be bypassed by force. A forced duplicate is covered by a regression test that asserts the process exits before creating a Spotify client. The stale contract assertions were corrected. Full safe CI run #42268351897 passed 500 tests, including the forced duplicate-dispatch guard. This correction is CI-verified.


## Additional quota-safety test gap found — 2026-11-06

The three Retry-After/cooldown regression tests were moved into `PlaylistManagerTests` and merged in PR #169 as `8d0d2d5e8b0448fde64932aced1014ef944e3312`; PR and post-merge CI passed 512 tests, and both security scans passed. PR #170 then closed the remaining header-format gap: numeric and HTTP-date Retry-After values are persisted as UTC deadlines; missing/unusable values create a non-expiring `manual_clear_required` state that blocks every Spotify request until manually cleared after provider restriction verification. PR #170 merged as `397218ebf4e397ec4a8fd3a1d1ec6e23aefe8db2`; its PR CI passed 514 tests (#42273342714) and security scan passed (#42273342665). Post-merge mainline tests #42273509046 and security scan #42273509063 both passed.

## Explicit whitelist contract — source/test verified 2026-11-06

The playlist-local `playlist_removed_tracks.json` record has separate `removed` and `whitelisted` lists. A whitelist entry is explicit positive permission for the matching track identity in that playlist only. Matching uses the Spotify track URI and/or normalized primary-artist plus title identity. It clears only the matching removal; it does not whitelist the artist, other playlists, or unrelated tracks. Merely seeing a previously removed track in the live playlist does not clear its removal, because automation could have re-added it. During live-removal reconciliation, a matching whitelist entry prevents that missing baseline row from being newly recorded as a removal. Malformed/unreadable blacklist data fails closed during feedback loading. Source: `scripts/spotify/spotify_discovery.py` (`reconcile_daily_manual_removals`, `load_playlist_feedback`, `is_playlist_candidate_blocked`); regression coverage: `tests/test_spotify_discovery.py` (`test_daily_live_reconciliation_records_only_missing_tracks_and_honors_whitelist`, `test_readded_removed_track_remains_blocked_without_explicit_whitelist`, `test_explicit_playlist_whitelist_overrides_removal`). The current Daily whitelist has zero entries, so no historical removal is presently cleared.

## System map
- Candidate generation and publication: scripts/spotify/spotify_daily_playlist.py, scripts/spotify/spotify_daily_cycle.py
- Feedback and learning: scripts/spotify/spotify_daily_feedback.py, assistant_data/spotify/daily_feedback.json
- Preflight: scripts/spotify/spotify_daily_preflight.py
- Trend context: scripts/spotify/spotify_listening_trends.py, assistant_data/spotify/listening_trends.json
- Cycle guide and schedule semantics: [TRICKY_DAILY_CYCLE.md](../../../docs/TRICKY_DAILY_CYCLE.md)
- Prioritized safety and quality backlog: [TRICKY_DAILY_TODO.md](../../../docs/TRICKY_DAILY_TODO.md)
- Workflows: .github/workflows/spotify-daily-midnight-cycle.yml, spotify-daily-live-preflight.yml, spotify-daily-remote-verification.yml, spotify-daily-feedback-observation.yml
- Regression tests: tests/test_spotify_daily_cycle_schedule.py, test_spotify_daily_feedback_scoring.py, test_spotify_daily_playlist.py, test_spotify_daily_preflight.py

## Recommendation memory — approved product requirement and partial implementation

Daily must maintain durable, playlist-specific history of its own recommendations and later outcomes. This is an explicit product requirement, not an optional enhancement.

Store recommendation events, not merely current playlist membership. Each event should retain stable track identity (Spotify URI plus normalized artist/title fallback), recommendation timestamp, cycle/run ID, strategy/config version, selection rationale, evidence provenance, and exposure/add/remove intervals. Link repeated recommendations to the same track history while preserving each event.

Keep outcomes distinct: measured Spotify playback; Last.fm scrobbles; likes/saves; explicit manual removal/blacklist; later retention; ignored/no observed play; not-yet-observed; and unknown due to incomplete coverage. Store source and observation windows. Missing playback coverage is unknown, never zero. A high-play-then-remove track must remain distinguishable from an unplayed track that was removed. Track-level rejection must not automatically become artist-level rejection.

The `scripts/spotify/daily_recommendation_memory.py` module on main provides an append-only, versioned event-ledger foundation with selection, publication, verification, and outcome-reconciliation functions. It is not yet integrated into `spotify_daily_cycle.py` or the scheduled observation workflow; treat the feature as unfinished. Memory must be append-safe/idempotent, versioned, recoverable, auditable, and scoped only to Tricky Daily. Define migration, retention and compaction before implementation. Test repeated recommendations, duplicate ingestion, delayed scrobbles, high-play-then-remove, unplayed-then-remove, retained-but-unplayed, missing coverage, whitelist behavior and source attribution. Do not invent historical outcomes from candidate rows whose listening fields are null. Memory never overrides blacklist/whitelist policy or publication safety.

## Feedback nuance — high-engagement removals

Exact removed-track exclusions remain hard blocks. However, `load_playlist_feedback()` currently adds an artist-level negative event for any removed track with at least one measured post-add play or Last.fm scrobble, regardless of how many plays occurred or how many distinct tracks by that artist were removed. A highly played track removed for rotation/freshness can therefore penalize its artist. This is a P1 scoring-quality issue: decide a conservative aggregation rule (multiple distinct removed tracks vs low/high engagement) and add tests before changing weights. Never weaken exact track exclusions.

## Recommendation engine upgrade — approved scope, 2026-11-25

The user approved a focused improvement after reporting recurring artists/tracks and very similar ordering across Daily cycles (including Sound of Ceres and VIAL). The goal is better taste prediction with memory and controlled variety, not randomization.

### Existing foundation (extend rather than rebuild)
- `scripts/spotify/spotify_listening_trends.py` produces recent listening windows and confidence-gated artist momentum; Daily already supplies this context during discovery.
- `scripts/spotify/spotify_discovery.py` already scores candidates and incorporates liked status, post-add listening evidence, and playlist-local feedback. Liked tracks are soft-ranked, not hard-excluded.
- `scripts/spotify/spotify_daily_feedback.py` observes liked status and listening feedback.
- `scripts/spotify/daily_recommendation_memory.py` provides an append-only event-ledger foundation, but is not yet wired into the Daily cycle or scheduled observation workflow.
- Last.fm scrobbles and Spotify playback-tracker observations remain distinct evidence sources. Missing playback coverage is unknown, not zero.

### Implementation sequence
1. **Wire memory end-to-end:** record selected candidates, rank/score, confidence, rationale, strategy/config version, cycle/run ID, and evidence provenance. Record publication accepted and independently verified as separate events; close exposure intervals on later cycles/removals. Make retries idempotent and observe outcomes in a reliable read-only workflow. Do not backfill unsupported historical outcomes.
2. **Improve recent-taste learning:** use existing recent windows and confidence-gated momentum to identify rising, returning, and cooling affinities. Reward newly liked after-add tracks; treat pre-liked tracks as familiarity, not proof of recommendation success. Keep Spotify plays and Last.fm scrobbles separate and diminishing-return capped.
3. **Suppress repetition:** add per-track recency/cycle cooldowns and rolling artist exposure/saturation penalties. Penalize consecutive-cycle appearances and repeated placements near the same sequence position. Relax soft artist limits only as needed to fill 60; never relax uniqueness, blacklist/removal exclusions, or publication safeguards.
4. **Recover diversity without losing fit:** balance familiar-artist/new-track discoveries with less predictable taste-compatible tracks. Measure artist, genre, mood, and sound-profile diversity debt; do not inject unrelated tracks or hard-filter genres merely to increase novelty.
5. **Explain outcomes and scoring:** preserve score components, confidence, evidence source/coverage, cooldown/penalty reasons, and concise selection explanations. Distinguish engaged, newly liked, retained, explicitly removed, high-play-then-removed, unplayed-then-removed, not-yet-observed, and unknown-coverage outcomes. A single track rejection must not automatically penalize its artist.
6. **Evaluate offline before weight changes:** build deterministic replay/simulation using historical candidate events and observed outcomes. Compare repeat rate, artist concentration, order similarity, discovery/familiarity mix, engagement, and coverage. Version strategies/configuration and preserve rollback.

### Acceptance criteria
- Duplicate ingestion creates no duplicate recommendation events; repeated recommendations link to one track history while remaining separate exposures.
- Cooldowns represent actual recommendation exposure, not inferred dislike. Neutral curator rotation is not a negative outcome.
- Rolling artist limits measurably reduce consecutive-cycle saturation; any fallback relaxation is explicit and audited.
- Recent listening signals are confidence-gated, time-windowed, and source-attributed; missing data cannot dominate scoring.
- Newly liked after-add tracks are rewarded; tracks liked before addition are not misclassified as newly accepted.
- Spotify playback, Last.fm scrobbles, likes/saves, removals, retention, and unknown coverage remain separate outcomes.
- Exact blacklist/whitelist, URI uniqueness, exactly-60 publication, stage/snapshot/recovery, and no-write-by-default safeguards remain unchanged.
- Offline evaluation demonstrates improved repeat/diversity metrics without materially degrading engagement or taste fit before production weights change.
- Every selected track can be explained by recorded evidence and score components.

## Roadmap

**Execution priority:** restore and demonstrate dependable core Daily operation first (scheduled dispatch → safe staging → authorized publication → independent Spotify read-back → audit/recovery). Recommendation-memory integration and recommendation-quality work follow that operational gate; do not weaken publication safeguards or authorize live playlist writes.

1. **P0 — Exclusion and reconciliation integrity [IMPLEMENTED].** Centralize blacklist/removed-track enforcement and verify it before scoring and immediately before publication. Reconcile whitelist/blacklist and live playlist state on every invocation, including forced runs.
2. **P0 — Transactional publication [IMPLEMENTED WITH RECOVERY GAPS].** Persist exact 60-track staging, make retries idempotent, guard concurrent invocations, preserve known-good state, and verify live ordered contents/count/uniqueness/exclusions before marking complete.
3. **P0 — Forced-run parity [IMPLEMENTED].** Force bypasses only the clock gate; verify the same policy checks, reconciliation, staging, validation, description update/read-back, audit and post-publication checks as scheduled runs.
4. **P0 — API and recovery resilience [AMBIGUOUS-WRITE GUARD IMPLEMENTED; RESUME GAP OPEN].** Respect Retry-After, bounded transient retries, token refresh, ambiguous write timeout read-back, pending-verification state and safe recovery.
5. **P1 — Daily recommendation memory and feedback correctness.** Persist each recommendation event and its later observed outcomes; distinguish exposure, positive engagement, explicit rejection, ignored, not-yet-exposed and unknown due to coverage gaps; preserve track-level vs artist-level preference.
6. **P1 — Candidate quality and diversity.** Improve familiarity/discovery balance, artist saturation, confidence, diminishing returns, diversity recovery and concise selection explanations.
7. **P1 — Operational visibility.** Publish quality, feedback, safety, run and recovery summaries; alert on stale data or failed cycles.
8. **P2 — Evaluation.** Evaluate recommendation changes against engagement, discovery and diversity outcomes with isolated experiments and rollback.

## Acceptance criteria
- Every successful publication has exactly 60 valid unique track URIs and no blacklisted/removed entries.
- A forced run cannot bypass any policy or state-reconciliation check.
- A stale snapshot cannot reintroduce a user-removed track or erase a newer whitelist/blacklist decision.
- Failures at any stage preserve a recoverable state and never report completion prematurely.
- Concurrent invocations cannot race to publish.
- An ambiguous Spotify write timeout triggers live read-back/reconciliation before any retry.
- The live playlist is read back and verified against the approved staging artifact.
- Description changes are verified independently; successful tracks with failed description verification remain distinguishable.
- Feedback reports preserve source and coverage; no-play is not automatically negative.
- CI regression tests pass, and live workflow evidence is recorded separately from unit-test evidence.

## Schedule reliability — configured behavior vs proven behavior

The current workflow declares cron deliveries at `0 4,5 * * *` and `15 4,5 * * *` UTC (midnight coverage plus a 15-minute recovery delivery for both EST and EDT offsets). The runner uses Eastern local time and a same-Eastern-date completion guard; `--force` bypasses only the clock-window check. It currently does not validate the exact scheduled cron string against the active DST offset, so strict cron-to-DST matching remains open.

On 2026-11-06, delayed scheduled runs #42212368912 and #42214834581 both failed with Spotify HTTP 429 `QUOTA_EXCEEDED`. The earlier workflow version did not commit the cooldown file on pre-cycle failure, allowing the second delivery to repeat requests. PR #168 corrected this: the always-run failure-recovery step now commits `.github/spotify_api_cooldown.json`, and the client checks the persisted cooldown before requests. The later successful manual cycle demonstrates recovery after the recorded cooldown, but the next scheduled delivery after this fix has not yet been observed.

The first successful production rotation in this session was a forced/manual push-triggered cycle, not proof of the scheduled cron path. The next scheduled Eastern-midnight delivery must be checked for successful rotation, delayed-run catch-up, same-date duplicate no-op, and cooldown persistence if a provider failure recurs.

**Important distinction:** the GET-only snapshot workflow is separate from playlist rotation. Snapshot refresh #42316906860 ran after the live cycle and confirmed 60 accessible items; that is supporting state reconciliation, not a second rotation.

## Current gaps and verification requirements
- The successful production cycle proves the forced/manual publication path, not the next automatic scheduled delivery. Verify the next scheduled Eastern-midnight run after the durable cooldown-persistence fix.
- Guided resume/rollback/discard from a surviving production stage remains open. A pending or ambiguous stage must continue to block blind regeneration; implement explicit audited recovery before calling the workflow fully self-healing.
- Strict cron-to-DST matching remains open. Current dual cron entries plus Eastern-local gate provide catch-up behavior but do not validate the exact cron event against the active offset.
- Spotify quota can still be exhausted. The workflow now persists Retry-After cooldown state even when discovery fails before staging; do not clear a non-expiring manual-clear state without provider evidence.
- Playback-tracker coverage remains unknown because `playback_data/segments.jsonl` is absent. Last.fm coverage is available and liked-song observations are recorded; missing playback data is not zero plays.
- The recommendation-memory module exists but is not integrated into the Daily selection/publication/verification or scheduled observation path. Historical candidate rows with null listening evidence must not be backfilled as plays, ignores, or approval.
- Verify current mainline state and latest workflow evidence before changing anything. The guide and roadmap are continuity aids, not substitutes for live read-back.

## Current verified state — 2026-11-07 UTC / 2026-11-06 Eastern

Live cycle workflow [#42316296314](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316296314) completed successfully. It committed production stage `assistant_data/spotify/staging/tricky_daily/2026-11-06-42316296314.json` and recovery backup `playlist_backups/20261107T000907379512Z_4yUVHSMQySfWeEowfIMcx7.json` before Spotify mutation. Stage commit: `e08baedf6c006322ff31abd4d11bc8169d69a123`; accepted-cycle state commit: `d7ce8ec476b59d284d468bb4989ead8b0d109871`. The cycle published exactly 60 tracks; 26 previous tracks rotated out neutrally. The cycle's final Spotify read-back confirmed the exact staged order, 60 unique valid tracks, zero blacklist hits, and description `Today's detour starts here.`.

Post-cycle read-only verification [#42316824364](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316824364) passed: 60 unique tracks, zero blacklisted, description matched, snapshot ID `AAAAV+t5mQVmRSxOOjmUuVYsGIqAbzv2`. The separate same-day verification guard bug was fixed and regression-tested; full Daily curator suite #42316716912 passed 517 tests.

GET-only snapshot refresh [#42316906860](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316906860) then published a current Daily snapshot at `2026-11-07T00:13:46.604200+00:00`: 60 accessible items, 60 unique URIs, zero new manual removals, 58 total blacklisted, and 3 idempotent removal-feedback events reconciled. The reference catalog and Daily baseline both report 60 items. Snapshot/catalog/baseline publication commit: `bae0cb6c435c6c12672b97bde88138ddbd9be0fe`.

Feedback observation #42318532288 passed 519 tests, checked 123 Daily feedback rows using percent-encoded 40-URI saved-item batches, and recorded current liked status for all 60 live tracks (all were unliked at observation time). The earlier cycle's `liked_at_add` baseline remains unknown because the old 50-URI request returned HTTP 400; it is not backfilled. Future cycles use the corrected shared 40-URI helper. The feedback observer now supports an immediate workflow-file push trigger and remains read-only with respect to Spotify playlists.

The live-cycle trigger `.github/test-triggers/tricky-daily-live-cycle.json` is now `action: verify-only`, `force: true`; future edits to that trigger cannot silently launch another replacement. The latest feedback coverage reports Last.fm available, liked-song observations present, and playback tracker unknown because the segment file is absent. Daily recommendation memory remains a committed P1 requirement, not yet implemented.

## Next action

1. Verify the next scheduled Eastern-midnight rotation after the cooldown-persistence fix; distinguish a real 60-track publication from a snapshot-only refresh or duplicate no-op.
2. Implement and failure-test guided resume/rollback/discard for a surviving production stage so interrupted publication is recoverable without blind regeneration.
3. Integrate the existing recommendation-memory ledger into selection, staged publication, accepted/verified publication, and read-only outcome observation, preserving separate Spotify playback, Last.fm scrobbles, likes, manual removals, retention, and unknown coverage.
4. Add track cooldowns, rolling artist saturation/order penalties, explainable confidence-aware scoring, and offline replay/rollback before production weight changes.
4. Keep the trigger in read-only `verify-only` mode unless a future live cycle is explicitly authorized.

## Related records
[README](README.md) · [ACTIONS](ACTIONS.md) · [Playlist Intelligence umbrella roadmap](../playlist-intelligence/ROADMAP.md) · [Daily cycle guide](../../../docs/TRICKY_DAILY_CYCLE.md) · [Daily backlog](../../../docs/TRICKY_DAILY_TODO.md)