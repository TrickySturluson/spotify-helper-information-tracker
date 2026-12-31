## 2026-11-07 UTC / 2026-11-06 Eastern — Liked-song observation limit fixed

- **Audit finding:** successful live cycle #42316296314 exposed HTTP 400 from `GET /me/library/contains` because the code sent 50 URIs in a request. Spotify's current endpoint limit is 40. The cycle still completed and the playlist replacement/read-back succeeded, but `liked_at_add` and immediate post-add liked observation were unavailable for that cycle.
- **Code fix:** `scripts/spotify/spotify_daily_feedback.py` now centralizes `query_liked_status()` with 40-URI batches and exact response-length validation. Both the cycle baseline and `observe_liked_songs()` use it. Errors are preserved in audit text; missing liked status remains unknown.
- **Regression tests:** `tests/test_spotify_daily_feedback_scoring.py` covers 81 URIs split 40/40/1 and a 60-track observation split 40/20. Full Daily curator run #42317712007 passed 519 tests.
- **Post-cycle observation:** feedback workflow [#42317820148](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42317820148) passed. It checked 123 feedback rows, recorded current liked status for all 60 live Daily tracks (all 60 unliked at observation time), kept playback tracker unknown due missing segment file, and confirmed Last.fm available. The current cycle's historical `liked_at_add` baseline remains unknown; do not infer it from this later observation.
- **Encoded-query confirmation:** feedback observer #42318532288 passed 519 tests and successfully checked all 123 rows using percent-encoded 40-URI batches; no 400 response occurred. All 60 live Daily tracks still had current liked status false. Their liked-at-add baseline remains unknown for this cycle.
- **Workflow convenience:** `.github/workflows/spotify-daily-feedback-observation.yml` now has a main-branch push trigger on its own workflow file for immediate post-cycle read-only observation, in addition to schedule/manual dispatch.
- **Next:** next cycle will capture liked-at-add correctly using 40-item batches. Verify the next scheduled cycle, then continue recovery work and Daily recommendation memory.

---

## 2026-11-07 UTC / 2026-11-06 Eastern — First verified live 60-track cycle

- **Stage-only proof:** run [#42316048566](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316048566) completed the no-write path: 60 valid unique candidates, 60 distinct primary artists, zero Daily blacklist overlaps, exact recovery backup committed, and stage SHA/order verified from the committed Git tree. This exposed the ignored-backup issue; `persist_daily_stage()` now force-adds the exact backup file from `playlist_backups/` before commit. Full 516-test suite passed in #42315934572.
- **Production cycle:** run [#42316296314](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316296314) succeeded. It committed stage `assistant_data/spotify/staging/tricky_daily/2026-11-06-42316296314.json` and recovery backup `playlist_backups/20261107T000907379512Z_4yUVHSMQySfWeEowfIMcx7.json` before the Spotify write. Stage commit: `e08baedf6c006322ff31abd4d11bc8169d69a123`; state commit: `d7ce8ec476b59d284d468bb4989ead8b0d109871`. Final output: 60 tracks; 26 previous tracks rotated out neutrally. The script only reports success after description read-back and complete ordered playlist read-back validation.
- **Read-only post-cycle verification:** run [#42316824364](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316824364) passed after a 517-test fix to allow `--verify-only` to bypass the same-day completed-cycle early exit. It independently confirmed 60 unique tracks, zero blacklisted, description `Today's detour starts here.`, snapshot ID `AAAAV+t5mQVmRSxOOjmUuVYsGIqAbzv2`.
- **GET-only snapshot refresh:** run [#42316906860](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42316906860) passed. Snapshot captured at `2026-11-07T00:13:46.604200+00:00`: 60 accessible items, 60 unique URIs, zero new manual removals, 58 total blacklist entries, and 3 removal-feedback events reconciled. Snapshot/catalog/baseline commit: `bae0cb6c435c6c12672b97bde88138ddbd9be0fe`.
- **Trigger safety:** the live-cycle test trigger was reset to `action: verify-only`, `force: true` after the authorized cycle. Do not leave it in `cycle` mode.
- **Next:** verify the next scheduled Eastern-midnight rotation after PR #168's cooldown-persistence fix; then close guided resume/rollback/discard. Recommendation memory remains an approved P1 requirement and must follow the operational gate.
- **Coverage:** Last.fm available; liked-song observations present; playback tracker unknown due missing `playback_data/segments.jsonl`. Never interpret missing coverage as zero plays.

---

## 2026-11-06 — Daily reliability priority and recommendation-memory requirement

- **User decision:** operational reliability comes first. Daily must function as intended before expanding recommendation intelligence; continue safe no-write verification and diagnose actual daily refresh/scheduling behavior before any live playlist replacement.
- **Recommendation memory approved as a product requirement:** Daily must durably remember each recommendation event and connect it to later observed outcomes across cycles. Distinguish measured Spotify playback from Last.fm scrobbles, likes/saves, manual removals/blacklists, later retention, ignored/no observed play, not-yet-observed, and unknown due to coverage gaps. Repeated recommendations remain separate events linked to the same track history. High-play-then-remove differs from unplayed-then-remove. Track-level rejection must not automatically become artist-level rejection. Memory must be idempotent, append-safe, versioned, recoverable, auditable, playlist-scoped, and subordinate to hard exclusions/whitelist policy.
- **No invented backfill:** historical candidate rows with null listening evidence cannot be converted into plays, ignores, or approval. Existing recommendation artifacts are historical candidate evidence only unless their fields explicitly support an outcome.
- **Operational sequence:** P0: confirm cooldown file is not in manual-clear state; confirm current test trigger remains stage-only; complete exact 60-candidate staging, durable commit, hash/order read-back and pre-write checks; then verify schedule/DST, daily delivery, same-date idempotency and snapshot freshness. P1: design schema and implement recommendation memory after the operational gate.
- **Current evidence:** `.github/spotify_api_cooldown.json` records deadline `2026-11-06T19:49:46+00:00`; deadline has passed but is not proof of quota recovery. `.github/test-triggers/tricky-daily-live-cycle.json` currently says `action: stage-only`, `force: true`, and identifies the post-cooldown verification attempt. No new workflow dispatch or Spotify request was made as part of this documentation update.
- **Authorization boundary:** no live playlist track replacement or description mutation is authorized by this roadmap decision. Stage-only is permitted as no-write verification; any live replacement still requires separate authorization.
- **Files updated:** Daily roadmap, backlog, and this action log. This entry adds no runtime code or test claims.

---
## 2026-11-06 — Feedback nuance: high-engagement removals and artist-level penalties

- **Source review:** `load_playlist_feedback()` in `scripts/spotify/spotify_discovery.py` adds one negative artist event whenever a removed track has any positive post-add measured-play or Last.fm-scrobble count. It does not distinguish a single play from many plays or repeated track removals for the same artist.
- **Why this matters:** exact track removals must remain hard exclusions, but a track removed after substantial listening may reflect rotation/freshness rather than dislike of the artist. A single highly played removal currently contributes the same one-count artist-level penalty as a low-exposure removal.
- **Current safeguards:** an unexposed or zero-play removal does not create an artist penalty; measured playback and Last.fm post-add scrobbles remain separate sources; exact URI/key exclusions are preserved independently.
- **Decision needed before runtime change:** design a conservative artist-level aggregation rule (for example, require multiple distinct removed tracks from the same artist, or distinguish low engagement from high engagement) and test the cases explicitly. Do not guess a play-count threshold or let this work weaken exact track blocks. This is a P1 scoring-quality issue, not a current hard-exclusion bypass.
- **Next:** add a regression scenario for a high-play-count single-track removal and multiple distinct removals from one artist; agree on the intended artist-level signal before changing scoring weights.

---

## 2026-11-06 — Retry-After parsing and fail-closed quota recovery merged

- **Merge:** PR [#170](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/170) merged to main as `397218ebf4e397ec4a8fd3a1d1ec6e23aefe8db2`.
- **Behavior:** the manager parses `Retry-After` as either delta-seconds or an HTTP-date and persists a UTC cooldown deadline. If the header is missing or unusable, it writes `manual_clear_required: true` and blocks client initialization and every subsequent API request until an operator verifies the restriction has elapsed and manually clears the state. Timezone-naive persisted cooldown timestamps are rejected.
- **Regression coverage:** added mocked tests for HTTP-date persistence and missing-header fail-closed behavior; the numeric Retry-After test remains active from PR #169.
- **PR verification:** Daily curator tests [#42273342714](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42273342714) passed all 514 tests; public repository security scan [#42273342665](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42273342665) passed.
- **Post-merge:** mainline Daily curator tests [#42273509046](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42273509046) and full-history security scan [#42273509063](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42273509063) both passed.
- **Manual-clear procedure:** when `manual_clear_required` is true, do not delete the file merely to resume work. Verify the 429 restriction has elapsed using authoritative provider/account evidence; then remove `.github/spotify_api_cooldown.json` in a reviewed commit to main. The guard otherwise remains intentionally non-expiring.
- **Safety:** no Spotify/Last.fm/provider request, workflow dispatch, playlist write, description mutation, or generated-data change was performed by this PR.
- **Next:** after the existing cooldown expires, re-check the deadline and run only the protected no-write Daily stage-only verification. A live playlist replacement still requires separate authorization.

---

## 2026-11-06 — Cooldown regression coverage restored and merged

- **Merge:** PR [#169](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/169) merged to main as `8d0d2d5e8b0448fde64932aced1014ef944e3312`. The change is test-only; runtime Spotify manager behavior is unchanged.
- **Defect corrected:** the three existing Retry-After/cooldown tests were previously nested beneath the module-level `if __name__ == "__main__"` guard after `unittest.main()`, so normal unittest discovery did not define them. They now reside in `PlaylistManagerTests` before the entry-point guard.
- **Test fixture corrections:** initialized the `request_metrics` structure on the partially constructed test client and corrected the deterministic formatted duration expectation for 13,060 seconds from 3h 38m to 3h 37m.
- **PR verification:** final PR test run [#42272711018](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272711018) passed all 512 discovered tests; public repository security scan [#42272711156](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272711156) passed.
- **Post-merge verification:** mainline Daily curator tests [#42272911280](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272911280) passed all 512 tests on merge commit `8d0d2d5e8b0448fde64932aced1014ef944e3312`. Mainline full-history security scan [#42272911119](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272911119) also passed.
- **Outcome:** the previously dormant cooldown regressions are now part of normal test discovery and pass in PR and post-merge CI. No Spotify request, workflow dispatch, playlist mutation, description mutation, or generated-data change was performed.
- **Next:** after the recorded Spotify cooldown expires, re-check the saved deadline and perform only the protected no-write Daily stage-only verification. Live playlist replacement still requires separate authorization.

---

## 2026-11-06 — Retry-After regression tests found outside unittest discovery

- **Finding:** source inspection of tests/test_spotify_playlist_manager.py showed that three existing cooldown tests were indented beneath the module-level if __name__ == "__main__" block, after unittest.main(). They were not defined during normal unittest discovery and therefore did not provide CI coverage for Retry-After persistence, active-cooldown client initialization, or expired-cooldown handling.
- **Correction proposed:** PR [#169](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/169) moves the three existing tests into PlaylistManagerTests before the script-entry guard. Branch: daily-cooldown-test-discovery-fix; head: ab21a2f260a3bad8d4f30ec1934ff2bcfde6bb1a.
- **Read-back:** the branch file was fetched after update; all three methods are class-indented at lines 274, 301 and 312, before the module guard at line 323. PR #169 changes one test file only; no runtime code or workflow behavior changes.
- **CI / correction:** first PR test run [#42272223932](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272223932) discovered all three tests and ran 512 tests, but failed because the HTTP 429 test constructed a partial `Spotify` object without initializing `request_metrics`; the test failed in `record_request()` before reaching the cooldown assertions. The security scan [#42272224111](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272224111) passed. The fixture was corrected by initializing the normal metrics structure in commit `2ba8f7423f3c1d28a9ff0f45ccd57902aba57d89`. The next PR test run [#42272539944](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42272539944) again discovered 512 tests but failed because the old assertion expected 3h 38m, while the implementation correctly formats 13,060 seconds as 3h 37m. The assertion was corrected in commit `2417b0a35c3b5887097da5d92e03a371fda4791a`. New PR test/security runs are pending; final pass remains pending.
- **Safety:** no Spotify/Last.fm/provider request, workflow dispatch, playlist write, description mutation, or generated-data change was performed.
- **Next:** inspect PR CI, confirm the cooldown tests are counted and pass, and only then merge the test-only correction. Continue to respect the persisted Spotify cooldown until 2026-11-06T19:49:46Z.

---

## 2026-11-06 — Whitelist contract audit and latest mainline verification

- **Purpose:** close the remaining P0 documentation question around whether a whitelist can accidentally erase unrelated or newer Daily removal decisions.
- **Source review:** inspected current-main `scripts/spotify/spotify_discovery.py`. `reconcile_daily_manual_removals()` honors whitelist URI and normalized primary-artist/title identities when comparing the last accepted-cycle baseline; `load_playlist_feedback()` builds playlist-scoped positive identities and removes only matching removal records from the active negative set; `is_playlist_candidate_blocked()` enforces exact removal identity. Live playlist presence is not approval and does not clear a historical removal.
- **Defined contract:** whitelist is playlist-local and exact-track scoped. URI and normalized primary-artist/title identity are supported match keys. A whitelist does not authorize an artist, another playlist, or unrelated tracks. The current Daily whitelist is empty (0 entries).
- **Regression evidence:** `tests/test_spotify_discovery.py` contains tests for whitelist-aware live reconciliation, re-added removed tracks remaining blocked without explicit whitelist, and explicit whitelist override. These tests support the documented semantics; no runtime behavior was changed.
- **Latest mainline CI:** Daily curator tests [#42270239847](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42270239847) and public repository security scan [#42270239536](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42270239536) both completed successfully on commit `b278da8f4f81bd8202fda50d6ed457e4ccfcb62e`. These runs verify the then-current mainline, including documentation contract and unit tests; they do not verify a live playlist cycle.
- **Latest live state / cooldown:** the last confirmed GET-only Daily snapshot remains 29 accessible unique tracks (workflow #42268795272); baseline 29; blacklist 55; whitelist 0; feedback ledger 60 track rows. Push-triggered stage-only verification run #42268583897 (GitHub event `push`; display title “Trigger safe Daily stage-only durability verification”) failed on Spotify HTTP 429 with Retry-After 5,781 seconds; durable deadline is `2026-11-06T19:49:46+00:00`. It was not a scheduled midnight rotation and no playlist mutation occurred. Do not issue Spotify requests before that deadline.
- **Outcome:** whitelist semantics are implemented and regression-tested; the TODO's P0 whitelist item can be marked complete. No provider call, workflow dispatch, playlist write, or generated-data edit was performed during this audit.
- **Next action:** after the persisted cooldown expires, run the protected no-write stage-only workflow and verify candidate completeness (60), exclusion/deduplication checks, stage commit/push, and committed-blob hash/order read-back. If successful, report readiness and request separate authorization before any live replacement.

---

## 2026-11-06 — Durable Daily staging and publication safeguards

- **Authorization boundary:** all work in this section is code, tests, repository state, and read-only verification. No live Daily track replacement or description mutation was performed or authorized.
- **Pre-write race protection:** the cycle re-reads the exact live playlist immediately before staging and again after the stage commit. It verifies playlist ID/name/owner, description, snapshot ID, complete pagination, ordered pre-write URIs, and unlocked state. Candidate blacklist/whitelist policy is reloaded and rechecked after staging.
- **Immutable staging:** the exact ordered 60-track URI payload, candidate metadata, target description, pre-write snapshot ID/URIs, and recovery backup path are written to a unique JSON stage. The full record is SHA-256 hashed. In GitHub Actions, the stage, backup, audit, candidate/trend/feedback, and removal reconciliation outputs are committed and pushed to main before any Spotify write; the committed blob is read back with git show and re-hashed. A failed commit/push or repository-head advance aborts before Spotify mutation.
- **Same-date recovery guard:** a surviving production stage blocks automatic same-date regeneration/retry. If Spotify's write response is ambiguous, spotify_playlist_cloud.replace_playlist() reads live ordered URIs: exact target means accepted, exact pre-write contents means not applied, and partial/unreadable state raises AmbiguousPlaylistMutationError. The Daily runner persists a same-date idempotency guard for ambiguous/partial outcomes.
- **Post-write verification:** the live read-back must be complete and match the staged ordered URIs exactly, contain 60 unique valid track URIs, valid primary artists, and no current blacklist hits before completion is recorded.
- **Safe stage-only path:** added --stage-only and a test-trigger action that performs the full read-only candidate/pre-write checks, commits and verifies a test-only stage, then exits before any Spotify playlist write or description update. Test stages live under assistant_data/spotify/staging/tricky_daily/tests/ and do not block a production cycle.
- **CI:** full safe run #42268351897 passed 500 tests; generated-data audit and canonical Library health/confidence checks passed. This includes failure-injection coverage for ambiguous write read-back, exact order/blacklist validation, stage hashing/commit failure, repository concurrency, and pending-stage retry blocking.
- **Stage-only attempt:** workflow run #42268583897 authenticated but hit Spotify HTTP 429 QUOTA_EXCEEDED during candidate search (Retry-After: 5781, about 1h36m). It failed before the stage was created or committed. The workflow log explicitly reports that no playlist changes were attempted. Do not retry Spotify reads until the provider cooldown expires.
- **Remaining:** the GitHub Actions stage commit/push has not yet been proven end-to-end because of the quota stop; guided resume/rollback/discard for a surviving stage remains open; no live cycle should run without separate user authorization.

---
## 2026-11-06 — Force guard, description read-back, and Daily-only snapshot refresh

- **Authorization:** user explicitly authorized the Daily runtime/test corrections, safe verification, and a refresh of the Daily snapshot. No live playlist mutation was authorized or performed.
- **Force/idempotency correction:** scripts/spotify/spotify_daily_cycle.py no longer passes args.force to cycle_already_completed(). Force still bypasses the clock gate, but the same-Eastern-date completion guard now applies to forced invocations too. Commit: 18bb798f4df3d2c59c2b4757af2c71cb324490fa.
- **Regression coverage:** tests/test_spotify_daily_cycle_schedule.py now expects the date guard to remain active and adds a forced duplicate-dispatch test that asserts no Spotify client is created. Commit: b38dbe736ed01acaabb223af11265df9e133fd56. Added a test for Spotify HTML-escaped apostrophes in description read-back. Commit: 42a66e99e813ccb7435d1cec50e12f94d8c3374d.
- **Description verification fix:** update_description_and_verify() now HTML-unescapes the Spotify description before comparing it with the expected string. The live snapshot currently contains "Today&#x27;s detour starts here.", while the helper previously compared the encoded value to the literal apostrophe. The Nov 5 audit stops after the replacement was accepted and the state remained replacement_accepted_pending_verification; this mismatch is a concrete likely explanation for the incomplete cycle. Commit: c405757a2528e4e7a6a09e01f9397f3748fea711.
- **Snapshot cadence:** added scripts/spotify/spotify_daily_snapshot.py and .github/workflows/tricky-daily-snapshot-refresh.yml, a Daily-only, GET-only snapshot/reconciliation workflow scheduled for 06:25 UTC. It validates exact playlist identity/ownership and complete item pagination, detects removals against the last accepted-cycle baseline, preserves the old snapshot in history, and advances the baseline only after aligned reconciliation. Commits: dc12dc96fbd1cc9f100edad26666c07beadf60d9 and ffba51873164b431996a90234da8f14d3249b175.
- **Current saved data inspected:** Daily snapshot captured 2026-11-06T14:18:18.958752+00:00; 37 accessible tracks / 37 reported. Removal baseline also has 37 rows and marker 2026-11-05T23:11:08.463502+00:00. Playlist-local blacklist has 47 removed entries and zero whitelisted entries. These are repository snapshot facts, not a new live Spotify request by ChatGPT.
- **Cycle cadence diagnosis:** the last cycle attempt was Nov 5 at 23:11 UTC, replacing 60 tracks; its audit ends immediately after restore_replace_first_page_completed, and persisted state is still pending verification. There is no Nov 6 completed-cycle evidence in the inspected state. Earlier Nov 5 audit shows multiple cycles on the same Eastern date, consistent with the former force/idempotency defect. The new date guard prevents repeat forced rotations on a date already accepted.
- **Verification:** a safe remote regression trigger was updated at commit c1f60aa04e734dc5f79afef50fb79a9941008f1a to run the full test suite and focused schedule tests; the same trigger also starts the read-only Daily preflight. Workflow completion is not yet independently confirmed in this log. The new snapshot workflow was added with a push trigger; its first run/commit is not yet confirmed. Local tests could not be run because this session cannot clone the repository.
- **Outstanding P0:** durable staging, pre-write live snapshot race check, ambiguous-write reconciliation, and exact ordered post-write/blacklist/duplicate validation remain unimplemented. An attempted source update for these safeguards was blocked by the GitHub write safety layer; no claim of completion is made.
- **Next:** confirm remote tests and the first Daily-only snapshot refresh; inspect any newly detected removals; diagnose the next scheduled cycle and keep live track replacement separate until explicitly authorized.

## 2026-11-06 — Resumed parallel SHIT work; Tricky Daily read-only audit

- **Purpose:** begin SHIT feature work while SHIT Documentation & Continuity (Babel) continues in parallel, following the current mainline policy. First candidate workstream: Tricky Daily, whose roadmap identifies force/idempotency as a P0 invariant.
- **Source inspection:** read current-main `scripts/spotify/spotify_daily_cycle.py` (blob `81b0a9c2c8fbd5524ef5991183aa0a2b17ed07fc`) and `tests/test_spotify_daily_cycle_schedule.py` (blob `993ff5c269a45dc39a9eeeee6414da7ac5edb110`). The runner passes `args.force` to both the time-window gate and `cycle_already_completed()`. That function returns `False` when forced, bypassing the same-Eastern-date completion guard. The current test explicitly expects this behavior. It conflicts with the required contract: force bypasses the clock gate only.
- **Other evidence:** the roadmap and cycle guide record a saved 2026-11-06 01:48 UTC snapshot with 58 accessible unique tracks against the 60-track success target. This is historical repository evidence, not a live Spotify read or explanation of the discrepancy.
- **Buddy review:** today's scheduled ChatGPT Buddy run `a1354400-ad1c-8320-906e-888d071012ee` updated draft PR #163 at head `c8e4a2ad74b8c50868a6806abf9869b9da4b5725`. The 13-file diff was inspected. Independent review outcome: NEEDS CHANGES because the draft's AGENTS/Buddy policy language says ChatGPT must never publish directly to `main`, contradicting current mainline documentation-publication authority. No PR reviews or inline threads were present. Daily curator CI #42239266411 and security scan #42239266381 both completed successfully; Buddy reports 478 tests passed.
- **Changes / side effects:** read-only GitHub source/documentation inspection only. No runtime or test files changed; no workflow dispatch, Spotify/provider request, playlist write, generated-data change, secret, or permission change.
- **Authorization boundary:** the runtime/test correction and any live Spotify operation are not performed until separately authorized. Babel remains active in parallel; PR #163 stays draft and must not be merged while its policy contradiction remains.
- **Next action:** obtain user authorization for the smallest Daily force/idempotency correction and regression test, then implement, run focused/full safe tests, and record exact evidence.

# Tricky Daily — Actions & Evidence

Newest entries first. Separate implemented behavior from plans, test evidence, live API acceptance, and independent read-back verification.


## 2026-11-06 — Daily P0 discrepancies and saved-snapshot gap documented

- **Source finding:** `--force` is passed into both `should_run_cycle()` and `cycle_already_completed()`; forced calls bypass the same-Eastern-date completion guard as well as the clock gate. The current schedule test asserts this. This contradicts the intended P0 contract that force bypasses the clock gate only.
- **Saved snapshot:** main's latest Tricky Daily reference snapshot is timestamped `2026-11-06T01:48:00.233040+00:00`, with 58 accessible items and 58 unique URIs. This is below the 60-track success target and is not a live preflight/read-back.
- **Verification boundary:** automatic post-write checks do not yet compare the returned ordered URI list with an immutable staged payload or explicitly recheck blacklist/duplicate invariants against the returned snapshot. The separate verify-only command is stronger but does not prove exact staged-order equality.
- **Disposition:** documented in `docs/TRICKY_DAILY_CYCLE.md`, `docs/TRICKY_DAILY_TODO.md`, `docs/WORKFLOWS.md` and this roadmap. Runtime/test corrections remain deferred until the repository-wide documentation-only pause ends. No playlist or feature changes made.


## 2026-11-06 — Documentation-only pause recorded

- The repository-wide priority remains completion of SHIT Documentation & Continuity (internal codename: Babel).
- The roadmap now separates the current documentation-only next action from the preserved next feature action. Feature plans and acceptance criteria remain intact for later resumption.
- No feature implementation or Spotify playlist operation is part of this documentation update.


## 2026-11-05 — Dedicated Daily workstream documentation created

- **Purpose:** preserve Tricky Daily as an independently resumable active workstream rather than relying only on a long feature backlog nested under Playlist Intelligence.
- **User requirements captured:** exactly 60 unique tracks; absolute removed-track/blacklist protection; whitelist reconciliation; forced-run parity; description refresh on forced runs; bounded retries and artist-diversity relaxation; feedback that distinguishes exposure from preference and handles missing playback coverage neutrally; explicit live verification.
- **Documentation created:** ROADMAP.md defines purpose, invariants, prioritized milestones, acceptance criteria, known verification gaps and next action. README.md maps implementation, workflows, tests and safe resume procedure. Existing docs/TRICKY_DAILY_TODO.md and docs/TRICKY_DAILY_CYCLE.md remain detailed feature references and were not replaced.
- **Implementation status:** documentation references the current maintained Daily modules and workflows. This entry does not claim every P0 item is implemented or that the current live playlist has been verified.
- **Verification:** source documentation and file paths were cross-checked against the repository's Daily cycle guide, TODO, workflow naming and known test modules. Daily curator CI run #42143770161 passed on commit 79af1f93756878d27a40a02c3a2abc4b627643ce after this workspace was added; the full unit-test suite and documentation contract completed successfully. This verifies documentation structure, not live Spotify state.
- **Outcome:** dedicated workspace initialized; runtime behavior unchanged.
- **Next action:** add this goal to the goal index and project roadmap, then let the documentation contract test verify that ROADMAP/README/ACTIONS exist. Audit the latest Daily code and workflow evidence against the P0 checklist.

## Entry template

### YYYY-MM-DD — Action
- **Purpose:**
- **Changes / files:**
- **Execution:** command, workflow run, PR, commit
- **Verification:** exact tests/audits and results, including failures
- **Outcome:** complete / partial / blocked / deferred
- **Failed or abandoned approaches:**
- **Next action:**
- **References:**
## 2026-11-06 — Remote CI findings and live preflight

- **Live preflight:** run #42260095302 passed read-only Spotify authentication and Tricky Daily identity/ownership/access checks. It fetched 29 playlist items across the paginated `sp.items()` reader and reported `playlist_mutation: false`. This is the freshest live item-count evidence currently available.
- **Snapshot mismatch:** saved repository snapshot remains 37 items, captured at 2026-11-06T14:18:18.958752+00:00. It is stale relative to the 29-item live preflight. Do not infer the identity of the eight-item difference. Snapshot-refresh run #42257653420 failed in its focused schedule-test step before credential validation and Spotify GET requests, so it did not refresh the snapshot or removal baseline.
- **CI failures:** remote full-suite and focused verification initially exposed four stale failures (three documentation-contract expectations and one brittle source-count assertion). After updating those, a subsequent run exposed a stale whole-catalogue assertion; the next exposed a stale phrase in the midnight workflow's bottom FILE OVERVIEW. The test and workflow/source comments have now been corrected. Run #42260512826 is the last confirmed failed full-suite run and predates the workflow-comment correction in commit 4cab258d8114571a7fbb49240069a82e74d1335c. A post-fix green run is still required.
- **Snapshot import defect corrected:** run #42261171958 passed its focused schedule tests and credential validation, then failed before any Spotify request because `compat/spotify_listening_trends.py` shadowed the maintained module and caused a circular import. The snapshot script now prioritizes `scripts/spotify/` ahead of `compat/`. New isolated subprocess coverage verifies the actual imported module paths and passed in full suite run #42261959032 (481 tests). The dedicated snapshot workflow's focused gate now includes this regression before Spotify GET refresh. No live snapshot or removal baseline was changed by the failed run.
- **Snapshot refresh and index repair success:** workflow run [#42263830309](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42263830309) passed the focused schedule/import gate, validated credentials, refreshed the live Spotify snapshot, reconciled Daily-only catalog/index memberships, and published the repository state. Current snapshot: 29 accessible/unique tracks, captured `2026-11-06T17:41:02.779553+00:00`; baseline: 29 rows; blacklist: 55 total; whitelist: 0. The earlier 37-item snapshot is retained in history. Reference index now has zero stale or missing Daily track/artist links; the generated-data audit passed in run #42263946943, and the full 481-test suite, remote verification, and read-only preflight passed on the refreshed state. The first reconciliation detected these 8 manual removals: The Best Ever Death Metal Band in Denton (The Mountain Goats), Spanish Sahara (Foals), I Love You, I'm Sorry (Gracie Abrams), Rule #21 - Momento Mori (Fish in a Birdcage), I Turn My Camera On (Spoon), Holly Hobby (Version) (Casiotone For The Painfully Alone), Only You (Ebony Riley), and Maniac (Conan Gray). No Spotify playlist tracks or description were changed.
- **Current safety boundary:** preserve all 55 recorded Daily removals; never restore manually removed tracks merely to reach 60. The GET-only snapshot path is operational. Live replacement remains blocked on durable exact-order staging, pre-write race detection, ambiguous-write read-back, and post-write exact-order/count/uniqueness/blacklist verification, plus separate user authorization.

## 2026-11-06 — Manual-removal outcome feedback and observer repair (current-mainline branch)

- **Implementation:** branch `daily-manual-removal-feedback-current` was created from the latest `main` after the previous attempt exposed unrelated failures caused by its stale base.
- **Feedback:** `spotify_daily_feedback.record_manual_removals()` replays the complete Daily blacklist into feedback history as idempotent `user_removed` events. Existing history is preserved.
- **Snapshot publication:** the GET-only Daily snapshot reconciler calls the feedback reconciler after blacklist reconciliation and publishes `assistant_data/spotify/daily_feedback.json` with snapshot artifacts.
- **Observer repair:** the scheduled feedback observer adds `compat/` to `sys.path` before importing the playlist manager.
- **Regression tests:** cover idempotent event recording, neutral scoring with no observed exposure, negative scoring with measured post-add exposure, and the observer import order.
- **Safety:** no Spotify playlist mutation, no removal whitelist changes, and no conversion of missing playback coverage to zero. The exact blacklist remains independently enforced.
- **Verification:** previous PR #164's full tests and security scan passed, but it was stale; PR #165 exposed two existing Daily stage/repository-head test failures because main advanced after the branch fork. This current-mainline branch requires fresh CI.
- **Next:** inspect fresh CI results, resolve any genuine regressions, and close superseded draft PRs only after this branch is green.

- **Exposure-boundary refinement:** current branch also changes artist-level negative feedback so a manually removed track teaches broader artist dislike only when post-add measured playback or Last.fm scrobbles exist. Exact track blacklist enforcement remains unconditional. Added integration-style tests that load the actual blacklist and feedback JSON: an unexposed removal stays neutral for the artist but remains an exact hard block; measured exposure can inform the artist-level penalty.

- **Unknown exposure-start safety:** adding removal-only rows exposed a Last.fm observer edge case: legacy rows with `first_added_at=null` could raise while comparing scrobble timestamps. The observer now skips post-add attribution when the exposure start is unknown, rather than crashing or inventing a start time. A regression test creates a removal-only row, supplies a matching Last.fm scrobble, and verifies it remains unattributed.

## 2026-11-06 — Quota-aware staged Daily artist discovery

- **Diagnosis:** `spotify_discovery.build_discovery_recommendations()` searched every artist in the 300-artist similar pool on the first Spotify pass. If the pool still failed to yield 60 distinct artists, it then queried deeper pages across all 300 artists. This creates a large Search request burst and is consistent with the observed HTTP 429 quota failure.
- **Change on branch `daily-quota-aware-discovery-current`:** Daily now searches an initial cohort of 80 artists. If fewer than 60 unique candidates are available, it expands cumulative coverage to 160, then 300. Only after exhausting the artist pool does it query deeper result pages and, as a last resort, relax the artist ceiling. General non-Daily discovery is unchanged.
- **Safety:** exact blacklist checks, URI deduplication, the 60-track requirement, and artist-cap fallback semantics remain intact. Candidate generation does not mutate playlists.
- **Tests:** added coverage for the 80 → 160 → 300 cumulative batches and the small-pool single-batch case. Full CI is pending.
- **Next:** verify full CI, inspect Spotify request metrics on the next authorized preview/cycle, and tune the initial cohort only from measured candidate yield. Avoid another large live discovery request until this branch is reviewed.

## 2026-11-06 — Manual-removal feedback merged and exercised by live GET-only snapshot

- **Merge:** PR #166 merged to main as `49d1c61a74a77fb4c7e5d180247f5d8c9eeee7fc`. The branch passed the full 503-test suite and public repository security scan on its final head before merge.
- **Production-path verification:** push-triggered snapshot workflow [#42268795272](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42268795272) passed all steps, including safe regression tests, credential validation, authenticated GET-only snapshot/reconciliation, and publication.
- **Observed result:** snapshot captured `2026-11-06T18:14:16.140845+00:00`; 29 accessible unique tracks; baseline 29; blacklist 55; whitelist 0. The run added 55 manual-removal feedback events; the feedback ledger now contains 60 track rows. Spotify request metrics: 2 GET requests (`/me`, `/playlists/{id}`), 0 playlist mutations.
- **Coverage:** liked-song observation is marked observed and Last.fm coverage available. Playback tracker remains unknown because `playback_data/segments.jsonl` is absent. Do not infer zero plays from this missing tracker file.
- **Outcome:** the new removal feedback path is now merged and has successfully executed in the scheduled snapshot workflow. This does not mean the live playlist is at 60; it remains at 29 accessible tracks. Live replacement remains gated on safe exact-order staging/read-back and quota-aware candidate generation.

## 2026-11-06 — Push-triggered stage-only verification quota failure and candidate preservation

- **Run:** [#42268583897](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42268583897) was triggered by a push (display title: “Trigger safe Daily stage-only durability verification”), not by the schedule. It passed compilation, unit tests, and Spotify credential validation, then failed on its first Spotify artist Search request with HTTP 429 QUOTA_EXCEEDED; Retry-After was 5,781 seconds. The run made no playlist mutations and skipped cycle-state/feedback persistence.
- **Recovery artifact:** the failure-preservation step committed `assistant_data/recommendations/discovery_candidates.json` containing 195 candidate rows / 105 distinct artist names. These are Spotify-resolved rows with 195 unique track URIs across 105 artists: 134 from prior Daily recommendations and 61 from Booze preview runs. Within the Daily-source subset, 55 rows are blacklisted, 29 remain in the current playlist, and 50 are non-current/non-blacklisted. The 61 Booze-source rows have separate playlist context and must not be blindly mixed into Daily. All saved listening-evidence fields are null; this is a historical candidate pool, not a freshly scored or verified 60-track payload.
- **Quota response:** the reported cooldown ended around 2026-11-06 19:49 UTC. Do not retry Search/preview/cycle before the cooldown is confirmed clear.
- **Improvement:** PR #168 implements progressive 80 → 160 → 300 artist search coverage to avoid paying for the full 300-artist Spotify Search burst when the initial cohort can already fill 60 unique tracks.

## 2026-11-06 — Persist Spotify quota cooldown across failed Actions runs

- **Fatal gap found:** the manager correctly wrote Retry-After to `.github/spotify_api_cooldown.json`, but the midnight workflow only committed that file in the accepted-cycle persistence step. When discovery failed before publishing `cycled=true`, that step was skipped. The failure recovery step committed only `discovery_candidates.json`, so the next scheduled workflow could lose the cooldown and retry Spotify while still rate-limited.
- **Fix on branch `daily-quota-aware-discovery-current`:** the always-run recovery step now commits both surfaced candidates and `.github/spotify_api_cooldown.json`, and runs when either file exists. This preserves cooldown state even if discovery fails before producing candidates.
- **Regression:** added a workflow-contract test asserting the cooldown file is persisted under `always()` and included in the step's trigger condition.
- **Safety:** no Spotify request or playlist mutation is performed by the workflow change. It makes the existing fail-closed cooldown durable across scheduled Actions runs.
- **Verification:** full CI pending on PR #168.

## 2026-11-06 — Quota-aware discovery and durable cooldown merged

- **Merge:** PR #168 merged as `232db2e6891b19077843b719cf9cb1cd67bf6356`.
- **Staged discovery:** Daily now searches 80 similar artists initially, doubles cumulative coverage to 160 and then 300 only if the candidate pool cannot fill 60 unique artists. Deeper Spotify result pages are deferred until the available artist pool is exhausted. Other playlist discovery behavior is unchanged.
- **Cooldown persistence:** the midnight workflow's always-run failure recovery now commits `.github/spotify_api_cooldown.json` even when the cycle fails before accepted replacement state. The latest observed 429 from run #42268583897 was also recorded with its 5,781-second Retry-After deadline.
- **Verification:** full 509-test suite passed in run [#42269711590](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42269711590); public repository security scan passed in run [#42269711587](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42269711587). Main-branch post-merge checks are running separately.
- **Safety:** no playlist mutation or Spotify Search request was made by this change. The 60-track target, exact blacklist, whitelist, URI uniqueness, and final artist-cap fallback remain intact.


## 2026-12-16 — Automated Daily HTTP 403 investigation and future-owner runbook

- **Owner priority reaffirmed:** restore reliable scheduled Tricky Daily updates, identify the provider failure, and make future Daily owners capable of diagnosing and repairing the same failure without relying on chat history.
- **Workflow evidence:** scheduled runs [#49405133049](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49405133049) and [#49412441579](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49412441579) both passed compile/full tests, Last.fm key presence validation, schedule gate, and central broker access-token acquisition. Both then failed in the Cycle Tricky Daily step with raw `HTTP Error 403: Forbidden`. Neither reached verified playlist publication.
- **Source diagnosis:** Spotify API errors through `spotify_playlist_manager.Spotify.call()` are converted to Spotify-specific `ManagerError` messages. The direct Last.fm request in `scripts/spotify/spotify_discovery.py::_lastfm_similar()` previously allowed raw urllib HTTPError to escape. Since the recommendation builder calls this path, Last.fm similarity is the strong working diagnosis. The original response body/code was not retained, so the exact Last.fm error and root cause remain unconfirmed. Broker token success is not evidence that all Spotify endpoints are healthy, but it makes broker token acquisition failure an unlikely explanation for these two runs.
- **Diagnostic code proposal:** branch `fix/daily-lastfm-http-diagnostics-2026-12-16` / draft PR #213 adds sanitized Last.fm HTTPError code/message extraction and a redaction regression test. Its test fixture uses a synthetic Last.fm error code 29; this does not establish the production error code. The branch is 2 commits ahead and 2 behind current main at the time of comparison; exact-head CI and ancestry must be checked before reuse. Do not force-push or blindly merge.
- **Durable handoff:** added [FAILURE_RUNBOOK.md](FAILURE_RUNBOOK.md), covering the evidence, working diagnosis, provider identification, safe diagnostic procedure, fallback/fail-closed rules, verification requirements and future-owner checklist. Linked it from the Daily README. The active Daily worker prompt now requires maintaining this runbook and ensuring the current/future Daily owner reads it.
- **Safety:** no production workflow was dispatched; no Spotify/Last.fm write, playlist mutation, credential inspection, or playlist-manager state/audit mutation was performed. No live rotation is claimed.
- **Next:** Jockey must reconcile #213 against current main, validate the diagnostic test and exact-head CI, identify the actual Last.fm response or prove a different failing call, then implement a safe, tested fix/fallback policy. Verify a subsequent scheduled cycle and independent Spotify read-back before calling Daily operational.


## 2026-12-16 — Last.fm request-rate risk identified; diagnostic branch extended

- **Source finding:** `discover_similar_artists()` can issue up to 24 sequential Last.fm `artist.getSimilar` calls with only 0.18 seconds of sleep between requests. Last.fm's own API introduction warns against excessive calls and says sustained several-calls-per-second usage may result in application suspension ([Last.fm API introduction](https://www.last.fm/api/intro)). The API error-code reference distinguishes code 26 (suspended API key) from code 29 (rate-limit violation) ([Last.fm error codes](https://www.last.fm/fr/api/errorcodes)).
- **Interpretation:** this request cadence is a credible contributing risk and may explain a provider restriction, but the failed workflow's actual response body was not captured. Do not assert code 26 or 29, and do not rotate/create keys to evade a suspension.
- **Diagnostic branch update:** extended `fix/daily-lastfm-http-diagnostics-2026-12-16` with a conservative 1.1-second Last.fm request interval and a regression test asserting the pacing. Latest known commit: `35b3d33e8db732ba0648c1145f8161d2cb725b53`. Earlier diagnostic-only head `362b663e68deb8125af6370790f99d01f0f78b58` passed Daily curator tests #49767762724, Mobile Auth Broker Tests #49767762669 and public security scan #49767762736. Fresh CI for the newer pacing commit has not yet been observed; do not treat the newer change as verified or published.
- **Runbook:** updated FAILURE_RUNBOOK.md with official Last.fm guidance, error-code-specific handling, and the distinction between preventing future bursts and recovering an already suspended key.
- **Next:** obtain a sanitized actual Last.fm response code from the updated diagnostics; validate latest-head CI; then decide whether the issue requires rate-limit cooldown, Last.fm support/key-status remediation, or another provider-level fix. Verify a later scheduled rotation and independent Spotify read-back before declaring recovery.


## 2026-12-16 — Diagnostic PR status reconciled after pacing update

- PR [#213](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/213) is confirmed open, draft, not merged, head `35b3d33e8db732ba0648c1145f8161d2cb725b53`, base SHA `b4e3a669f317c4fcfc1a7987d5cb9342cddb9cca`. Its current comparison to main is 4 commits ahead / 8 behind. PR body was updated with the pacing finding and accurate verification caveats; PR state was not changed.
- CI passed on earlier diagnostic-only commit `362b663e68deb8125af6370790f99d01f0f78b58`: Daily curator tests #49767762724, Mobile Auth Broker Tests #49767762669, public security scan #49767762736. The later throttle + pacing-test commits have no observed exact-head CI. Do not treat old checks as covering the latest head.
- The latest runbook now records exact branch/CI state. Reconcile from current main without force-pushing or blindly merging. No PR merge, live workflow dispatch, provider write, or playlist mutation occurred.


## 2026-12-16 — PR #213 current-main divergence correction

- A fresh compare after the additional mainline documentation commits shows branch `fix/daily-lastfm-http-diagnostics-2026-12-16` at 4 ahead / 11 behind current main, diverged from merge base `b4e3a669f317c4fcfc1a7987d5cb9342cddb9cca`. PR #213 is still open/draft and currently not mergeable. Its body and FAILURE_RUNBOOK.md were corrected; no branch history was rewritten.
- The latest-main push triggered Daily curator tests #49769719899 and public repository security scan #49769719651; both were in progress at this checkpoint. These are mainline documentation-commit checks, not checks for the stale PR head.
- Next owner action: start from current main and carry the small diagnostic + pacing patch forward without force-pushing the stale branch; obtain exact-head CI on the current-main continuation. Keep PR #213 intact and draft.


## 2026-12-16 — Fresh current-main Daily diagnostic continuation opened

- Preserved stale PR #213 and its branch; current comparison was 4 ahead / 13 behind and non-mergeable. No force-push or history rewrite.
- Carried the two-file diagnostic + pacing patch to fresh branch `fix/daily-lastfm-diagnostics-mainline-2026-12-16`, created from current main `c2c6586d6435d98e503cea4c05b55d46d62bd5c3`.
- Opened draft PR [#214](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/214), head `36dd983f0843aedf45dfa36cc59141e4a52e3e32`. It includes provider-specific Last.fm HTTPError diagnostics, safe body-code/message parsing, API-key redaction, 1.1-second inter-request pacing, and regression tests.
- Exact-head CI started: Daily curator tests #49769868373, Mobile Auth Broker Tests #49769868292, public repository security scan #49769868278. All three were in progress at this checkpoint; do not report them passed until their conclusions are checked.
- PR #214 remains draft and is the active current-main continuation. PR #213 remains preserved historical draft. No live workflow dispatch, Spotify/Last.fm write, playlist mutation, credential change, or deployment occurred.


## 2026-12-16 — Repeated scheduled-cycle failure confirmed; gate no-ops separated from success

- The latest 100 Actions runs show two additional scheduled Daily failures on December 16: [#49688313444](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49688313444) and [#49691320561](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561). Both passed compile/full tests, Last.fm key-presence validation, schedule gate, and broker token acquisition, then failed in Cycle Tricky Daily with raw `HTTP Error 403: Forbidden`.
- Their schedule cron values were `0 5 * * *` and `15 5 * * *`; the gate accepted them as EST-offset-matching same-date catch-up deliveries. This is the intentional catch-up behavior, not evidence of a schedule-gate bug.
- Earlier scheduled deliveries [#49678606446](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49678606446) and [#49681867115](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49681867115) ended green only because the gate rejected the wrong-offset `0 4` / `15 4` crons; token acquisition and Cycle Tricky Daily were skipped. Do not count them as rotations.
- This confirms the raw 403 persisted on December 16, not just December 14. The strong working diagnosis remains the direct Last.fm similarity lookup, with 0.18-second pacing a plausible contributing risk. Exact provider error code/body remains unavailable.
- Updated FAILURE_RUNBOOK.md with these four classes of scheduled evidence and clarified the distinction between gate no-op and successful cycle. No production workflow was dispatched by this investigation.


## 2026-12-16 — Last.fm diagnostics and pacing published directly to main

- After exact-head CI passed on the fresh current-main PR branch, the bounded two-file implementation was published atomically to main under the controlled direct-to-main authorization.
- Main commit: [6eb0077f8eab46c5ddec5f8c965279a2fae2944b](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/6eb0077f8eab46c5ddec5f8c965279a2fae2944b). It updates `scripts/spotify/spotify_discovery.py` and `tests/test_spotify_discovery.py`.
- Read-back confirmed the main source contains provider-specific Last.fm HTTPError diagnostics and 1.1-second pacing; the main test file contains the diagnostics/redaction and pacing regression tests.
- The exact same source/test contents passed on PR-head commit `36dd983f0843aedf45dfa36cc59141e4a52e3e32`: Daily curator tests #49769868373, Mobile Auth Broker Tests #49769868292, and public security scan #49769868278 all succeeded.
- No new main-push workflow runs were visible for commit #6eb0077 at the time of verification. Do not claim post-push mainline CI passed until observed. PR #214 remains open/draft as an audit trail; PR #213 remains preserved stale history. Neither was merged.
- This improves diagnostics and future request pacing; it does not prove an already-suspended Last.fm key is restored or that the live Daily cycle now succeeds. No production workflow was dispatched and no Spotify/Last.fm write or playlist mutation occurred.


## 2026-12-16 — Post-push mainline Daily test verification

- Mainline Daily curator tests [#49770385455](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49770385455) passed on the direct implementation commit `6eb0077f8eab46c5ddec5f8c965279a2fae2944b`. This is the post-push mainline test result for the exact code/test change.
- The corresponding public repository security scan [#49770385311](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49770385311) remained in progress at the latest check. Do not claim security verification complete until its final result is read.
- The live scheduled Daily cycle has not yet been verified after the fix. The next scheduled cycle's sanitized Last.fm error (if any) will determine whether the API key is suspended, rate-limited, or affected by another upstream issue. No manual production cycle was dispatched.


## 2026-12-16 — Read-only Spotify preflight succeeded after cycle failures

- Read-only live preflight [#49730221691](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49730221691) passed after the repeated Daily cycle HTTP 403 failures. The run passed central broker token acquisition, live Spotify authentication and exact Tricky Daily access checks, and the no-playlist-mutation assertion.
- This further reduces the likelihood of a general broker token or basic Spotify playlist-access problem. It does not exercise Last.fm and does not prove all Spotify endpoints used by the full cycle are healthy.
- The scheduled cycle remains unverified; no live playlist write was initiated by this investigation.


## 2026-12-16 — Mainline security scan completed

- Public repository security scan [#49770385311](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49770385311) passed on direct main implementation commit `6eb0077f8eab46c5ddec5f8c965279a2fae2944b`.
- Together with Daily curator tests [#49770385455](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49770385455), both mainline checks on the exact implementation commit are green. Broker tests also passed on the identical PR-head content in #49769868292.
- This verifies the code/tests/security checks, not the next live scheduled playlist rotation. Await the next scheduled cycle's sanitized provider diagnostics and independent Spotify read-back.


## 2026-12-16 — Confirmed Last.fm Pro restriction; replace Daily similarity dependency

- **Confirmed provider error:** scheduled run [#49691320561, attempt 2](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561) passed compile/tests, credential validation, schedule gate, and central Spotify broker token acquisition. The cycle failed on Last.fm `artist.getSimilar` with HTTP 403 / error 33: Pro Required. No playlist update occurred.
- **Conclusion:** this is a Last.fm API subscription restriction introduced by the December 2026 policy, not a Spotify auth failure or rate-limit issue. Reauth and slower pacing cannot fix it.
- **Implementation direction:** remove the Last.fm call from Daily only. Generate weighted genre queries from local committed artist profiles, search Spotify's catalogue using the documented `genre` filter, and apply existing local familiarity, feedback, lyric/trend, blacklist, and artist-diversity ranking. Non-Daily discovery keeps its existing explicit legacy similarity path.
- **Safety:** no playlist write is authorized by this diagnosis. Preserve all existing staging, backup, exact 60-track, uniqueness, lock, same-day guard, state/audit, and read-back checks.


## 2026-12-16 — Local genre discovery implementation published to main

- **Implementation:** direct-to-main commit [468331169cc67a939b858036efcc02f0d547f1d4](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/468331169cc67a939b858036efcc02f0d547f1d4) replaces Daily's live Last.fm `artist.getSimilar` dependency with local artist-profile genre weighting and Spotify genre-filtered track search. The scheduled workflow no longer validates or passes `LASTFM_API_KEY`.
- **Exact tested tree:** PR-head commit `14589cf5645feb5c214ea20f914f0b0dd223c03e` had the same tree as the main implementation commit. Full suite [#49772343183](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343183) passed 576 tests; broker integration/security [#49772343390](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343390) passed; full Git-history secret scan [#49772343226](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343226) passed.
- **Review trail:** draft PR [#216](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/216) preserves the implementation review trail; it was not merged. Draft PR #215 is superseded and explicitly marked do-not-merge.
- **Remaining verification:** perform a live Daily run using the new Spotify genre search, confirm exactly 60 valid unique candidates, and verify persisted state/audit plus independent Spotify read-back. Do not declare Daily fixed until the live cycle completes and read-back matches.
- **Safety:** no live playlist write was made by the code publication.


## 2026-12-16 — Live stage-only test found Spotify Search limit mismatch

- **Run:** [#49773082475](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49773082475), push-triggered stage-only test of local genre discovery.
- **Passed:** compile/full unit suite, schedule gate, central Spotify broker token acquisition.
- **Failure:** first Spotify Search genre query returned HTTP 400 `Invalid limit`; the adapter requested `limit=50`.
- **Root cause:** Spotify reduced Search's maximum `limit` from 50 to 10 in February 2026. Correct the Daily page size to 10 and paginate in 10-result increments.
- **Safety:** stage-only mode did not call Spotify playlist write endpoints. No playlist track or description changes occurred.
- **Next:** verify the 10-result page-size fix with another stage-only run and confirm a complete 60-track unique candidate set before any live rotation.


## 2026-12-16 — Tricky Daily restored and live rotation verified

- **Root cause 1:** Last.fm error 33 (Pro Required) blocked `artist.getSimilar`. Daily was migrated to local genre-weighted discovery from committed SHIT artist profiles and Spotify Search's `genre` filter. The Daily workflow no longer requires `LASTFM_API_KEY`.
- **Root cause 2:** Spotify reduced Search's maximum `limit` to 10 in February 2026. Daily's genre page size was corrected to 10 and its pagination now advances in 10-result increments.
- **Implementation commits:** local discovery [4683311](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/468331169cc67a939b858036efcc02f0d547f1d4); Spotify page-size correction [da83fed](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/da83fed72bca53887091389af1a3e8c9c5b87da3).
- **CI:** 576 unit tests passed on each relevant implementation tree; broker integration/security checks and complete Git-history secret scans passed.
- **Stage-only live validation:** [#49773939970](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49773939970) built and durably verified 60 unique Spotify tracks from 60 distinct artists without changing Spotify.
- **Live production rotation:** owner-authorized run [#49774290765](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49774290765) completed successfully. Spotify accepted the 60-track replacement and description update; all 57 API requests returned HTTP 200.
- **Independent read-back:** after-snapshot `playlist_backups/20261216T102443645832Z_4yUVHSMQySfWeEowfIMcx7.json` has 60 items, 60 unique URIs, and 60 distinct primary artists. Ordered URIs exactly match the staged production target and differ from the pre-write snapshot. State is `completed`; audit event `daily_cycle_completed` is persisted. All 60 prior tracks were rotated out neutrally; no blacklisted tracks were included.
- **Description:** `Today's detour starts here.` was read back from Spotify.
- **Trigger safety:** the manual test trigger has been restored to `verify-only`. No further production cycle should run without a new explicit owner request.


## 2026-12-16 — Duplicate same-day rotation incident and trigger reset

- **Unexpected second run:** [#49774955537](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49774955537) performed a second full 60-track rotation after the first successful run. This was unintended.
- **Cause:** a documentation commit was constructed from an outdated repository tree and inadvertently restored the manual trigger file to `action: cycle` while also rolling back the just-written Daily state/snapshot files. The resulting push launched another production cycle. This was an operator-side stale-tree publication error, not a defect in the local-genre discovery code.
- **Second-run verification:** its production stage was `assistant_data/spotify/staging/tricky_daily/2026-12-16-49774955537.json`; its after-snapshot was `playlist_backups/20261216T102818313918Z_4yUVHSMQySfWeEowfIMcx7.json`. The after-snapshot contains 60 items, 60 unique URIs, 60 distinct primary artists, and exactly matches the stage target in order. Audit event `daily_cycle_completed` records 60 tracks rotated out neutrally; all 57 Spotify requests returned HTTP 200.
- **Containment:** manual trigger was reset again in commit [3610bfd](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/3610bfd50756d5707995c9eb9a913b058b293556) to `verify-only`. Current main state records `daily_cycle.status=completed` for 2026-12-16 and points to the latest after-snapshot.
- **Policy:** do not create commits from stale tree SHAs. For any further documentation update, fetch the current main ref/tree immediately before editing and use a compare-and-swap update. No more production rotations without a fresh explicit owner request.


- **Final read-only check:** [#49775448836](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49775448836) succeeded after the trigger reset. It confirmed the live playlist still has exactly 60 unique tracks, zero blacklisted tracks, and the expected description. It was verify-only and performed no playlist mutation.
- **Final trigger state:** `.github/test-triggers/tricky-daily-live-cycle.json` is `verify-only` (commit `3610bfd50756d5707995c9eb9a913b058b293556`); do not change it to `cycle` without fresh explicit owner authorization.


## 2026-12-25 — Daily policy revalidation and alternatives

- Re-read current main Daily workspace docs, midnight-cycle and feedback-observation workflow YAML, cycle guide, and the existing Jockey report. Did not open Spotify-derived records, snapshots, playlist contents, cover art or listening records.
- Revalidated Spotify's current policy/terms and 2027-01-07 effective date. Recorded staff-moderator guidance that III.3 applies to the assistant itself, not merely voice/gesture control; this is not SHIT-specific approval.
- Published [JOCKEY_TRICKY_DAILY_REVALIDATION_2026-12-25.md](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REVALIDATION_2026-12-25.md), including behavior status matrix, exact workflow/source/endpoint map, two free replacement architectures, rejected shortcuts, implementation effort, tests and five precise clarification questions.
- No provider calls, workflow dispatch, playlist changes, runtime edits, data migration/deletion, deployment or credential operations. Report is committed documentation only.


## 2026-12-26 — Field-level provenance audit

- Published [Jockey's Daily field-provenance audit](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_PROVENANCE_AUDIT_2026-12-26.md).
- Confirmed by source inspection: `spotify_daily_playlist.py` consumes `plays`/`last_scrobble` without per-field provenance validation; `discovery_ingestion.py` persists Spotify IDs/URIs and catalogue metadata; Daily feedback and recommendation-memory schemas include distinct but mixed-origin evidence.
- No Spotify-derived records were opened. No provider calls, tests, runtime edits, workflow changes, playlist writes, migrations or deletions were performed.
- Next: design and test a synthetic-only independent provenance contract; verify external metadata terms before implementation.


## 2026-12-30 — Compliance activity revalidation (metadata only)

- Reconciled the Daily compliance report against later mainline commit metadata: `a854ea1e5df825b2839fed955d4531870a6965d5` (snapshot/removal-feedback refresh) and `54d6e44503b3ec6239af2f24f5f21ac88d21b175` (feedback-observation refresh). These titles evidence continued automation activity, not payload contents, compliant retention, or successful Spotify mutation.
- Updated `project/goals/spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REPORT.md` and issue #219 with the evidence and unchanged feature classifications.
- No provider calls, workflow edits/dispatches, playlist operations, data migration/deletion, credential changes or deployment. No tests/CI/live verification claimed.


## 2026-12-31 — policy and current-main checkpoint

- Rechecked Spotify's currently published Policy and Terms: both remain effective 2027-01-07. III.3/III.13/III.14 and Terms IV.3.1/IV.4 remain material. Spotify staff-moderator responses dated Dec 11 reinforce that III.3 has no written-permission route and long-term playlist/Liked Songs snapshots do not fit IV.3.1; these are staff guidance, not SHIT-specific approval.
- Metadata-only current-main review found Dec 31 commits for Daily snapshot/removal feedback (`23dbe62`), Daily feedback observations (`12c5227`), and shared music duration/artist-profile enrichment (`afbb427`). No changed file contents or user records were opened; commit metadata does not prove Spotify writes or compliant retention.
- Full evidence and unchanged classifications: [Jockey Daily report](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REPORT.md).
- No provider calls, playlist operations, workflow/runtime changes, data migration/deletion, credentials or deployment. No tests/CI/live verification claimed.
- Next: preserve the report boundary; finish a synthetic-only, strict per-field provenance contract design and test plan without wiring it into shared production consumers. Owner operational disposition of active Spotify-dependent schedules/persistence remains separate and time-sensitive before 2027-01-07.
