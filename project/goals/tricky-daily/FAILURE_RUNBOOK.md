# Tricky Daily — automated-run failure and recovery guide

**Owner:** whichever worker is currently assigned Tricky Daily (currently Jockey).  
**Purpose:** diagnose failed scheduled rotations from evidence, make bounded repairs, and leave the next Daily owner able to repeat the process without chat history.

## Current incident: repeated HTTP 403 during the cycle

Verified GitHub Actions evidence:

- Scheduled runs [#49405133049](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49405133049) and [#49412441579](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49412441579) failed on December 14.
- Scheduled runs [#49688313444](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49688313444) and [#49691320561](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561) failed again on December 16. Both passed the schedule gate and central broker token acquisition, then failed in the cycle with the same raw HTTP 403.
- Earlier December 16 deliveries [#49678606446](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49678606446) and [#49681867115](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49681867115) were green only because the schedule gate rejected the mismatched UTC cron; token acquisition and the cycle step were skipped. They are not successful rotations.
- Both completed the compile/full-test step successfully.
- Both passed Last.fm key presence validation and the schedule gate.
- Both passed central broker access-token acquisition.
- Both failed in the `Cycle Tricky Daily` step with only `HTTP Error 403: Forbidden`.
- Neither failure reached a verified playlist update. Do not count either as a successful cycle.

### Confirmed root cause and remediation

The December 16 retry [#49691320561, attempt 2](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561) captured the provider response:

`Last.fm error 33: Pro Required — The owner of this API key must have an active Pro subscription to call this method.`

This is a permanent product-access restriction, not Spotify authentication, a bad key, or a rate-limit condition. Last.fm's December 2026 API policy now restricts non-scrobbling read methods for non-Pro key owners. The failing method was `artist.getSimilar`. Do not try to evade this restriction by rotating keys or repeatedly retrying.

**Remediation published on main:** Daily is being moved off live Last.fm similar-artist requests. Its discovery candidates will instead come from Spotify's documented Search `genre` filter, with genre affinity derived locally from the committed SHIT artist-profile/listening library. This preserves Spotify as the catalogue/playability resolver and removes the Last.fm Pro dependency from the scheduled Daily workflow. The old Last.fm similarity path remains available only to non-Daily/general discovery callers that explicitly use it.

The fallback must not silently publish low-quality or incomplete results. It still has to produce exactly 60 valid unique Spotify track URIs, respect exact playlist removals/whitelists, preserve artist-diversity behavior, stage and back up before mutation, and pass independent Spotify read-back. If the local genre profile or Spotify search cannot produce a valid 60-track set, fail closed and leave the playlist unchanged.

### Legacy Last.fm request-rate finding (not applicable to Daily)

The current-main discovery loop makes up to 24 Last.fm similar-artist calls and previously slept only 0.18 seconds between calls. Last.fm's own [API introduction](https://www.last.fm/api/intro) asks clients not to make excessive calls and warns that continuous requests several times per second can result in application suspension. Its [official API error-code reference](https://www.last.fm/fr/api/errorcodes) identifies error 26 as a suspended API key and error 29 as a rate-limit violation. A separate community-maintained reference describes error 29 as rate limiting, but the exact response body from these incidents was not captured.

This was a plausible hypothesis before the response body was captured. The confirmed error 33 supersedes it for Tricky Daily: pacing cannot satisfy the Pro subscription requirement. The conservative delay remains relevant only to non-Daily callers that still use Last.fm.

If the captured Last.fm code is:
- **26:** treat the API key as suspended. Stop calls, preserve the diagnostic evidence, and contact Last.fm support for the application's status. Do not create/rotate keys to evade a suspension.
- **29:** treat as rate limiting. Stop repeated attempts, reduce request frequency, add a bounded cooldown/backoff based on documented provider guidance, and retry only after the cooldown.
- **10:** the API key is invalid; request owner-approved credential correction through the normal secret-management process, never print the value.
- **11 or 16:** transient provider/service failure; bounded backoff is appropriate, but do not publish a low-quality fallback set.
- **No JSON code / HTML / empty body:** record HTTP status and body classification only; escalate as an upstream or edge restriction without guessing.

### Independent Spotify preflight evidence

Read-only live preflight [#49730221691](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49730221691) succeeded on December 16 after the repeated 403 cycle failures. Its compile step, central broker token acquisition, live Spotify authentication/Tricky Daily access check, and no-mutation assertion all passed. This is additional evidence against a general broker-token or basic playlist-access failure. It does not test Last.fm and does not prove that every Spotify endpoint used by the full cycle is healthy; it is not a rotation or playlist-write verification.

## Standard diagnostic procedure

1. Open the newest failed run of **SHIT — Tricky Daily Midnight Cycle**. Record run ID, event, schedule cron, commit SHA, job ID, failing step and UTC/Eastern timestamps.
2. Fetch the complete failing job log. Determine whether failure occurred before the schedule gate, during broker token acquisition, or inside the cycle. Do not conflate these layers.
3. If the broker step passed, record only that a broker token was issued. Never print, copy, or inspect the token. This does not prove every Spotify endpoint is healthy.
4. Identify the external request that raised the error. Spotify requests through `spotify_playlist_manager.Spotify.call()` should produce a sanitized Spotify-specific `ManagerError` including method/path/status. A raw urllib `HTTPError` in the discovery path points toward direct Last.fm access, but confirm the call path from source and stack/typed diagnostics.
5. For Last.fm, capture only HTTP status, safe provider error code/message, and a sanitized operation label. Never log the full request URL, query string, API key, authorization header, or raw environment.
6. Distinguish HTTP status from Last.fm's JSON `error` code. If the body is empty, HTML, malformed JSON, or unreadable, say so explicitly; do not invent a provider code.
7. Do not blindly retry 403 responses. Retry only documented transient failures with bounded backoff. If the provider indicates a permanent credential/configuration restriction, stop and report the precise remediation without exposing secret values.
8. If the failure is Spotify-specific, inspect the sanitized endpoint/status and the manager's existing cooldown/auth behavior. Do not request reauthorization solely because a Daily step failed after broker token acquisition.
9. Re-run focused unit tests and the full Daily curator CI on the exact candidate commit. Keep the playlist unchanged during diagnostics.
10. Record diagnosis, exact fix, tests, CI run IDs, and post-fix scheduled-run evidence in this file and the Daily ACTIONS log.

## Safe fallback and fail-closed policy

- Daily recommendation generation must use the local genre-derived Spotify Search path and must not call Last.fm. Non-Daily discovery may retain its explicit legacy Last.fm path. Do not swallow provider errors or continue with an empty candidate pool.
- Any fallback must be deliberately designed and tested (for example, a bounded, freshness-aware cached similarity set with provenance and expiry). It must still satisfy exact 60-track count, valid/unique Spotify track URIs, exclusion/whitelist rules, and minimum quality requirements.
- If a safe fallback cannot produce a valid set, fail closed and leave the live playlist untouched. Never publish a degraded or incomplete set silently.
- Never bypass blacklist/removal controls, artist/track uniqueness, staging, backup, same-day idempotency, lock/authorization, or post-write read-back.
- A passing CI run, a broker token, a candidate preview, or a successful preflight is not proof that the live playlist rotated.

## Publication and live verification

- Routine bounded, tested, reversible Daily source/test/runbook fixes may be committed directly to `main` under the current root `AGENTS.md` controlled direct-to-main policy. Serialize main writes, fetch the live main head immediately before publishing, inspect the complete diff, run relevant tests, read changed files back, and verify exact-head CI.
- If direct publication is blocked or checks fail, use a reviewable PR. Never bypass branch protection, rewrite history, force-push, or merge/approve/mark-ready a PR without separate authorization.
- Do not dispatch a production Daily workflow or make Spotify/Last.fm writes without explicit owner authorization. The December 16 investigation authorization covers read-only diagnosis and safe code/tests/docs, not a live playlist cycle.
- A Daily run is only operationally proven when a scheduled run completes its accepted cycle, verifies exactly 60 unique valid tracks and description, persists matching state/audit, and independent Spotify read-back confirms the result.

## Handoff checklist for every future Daily owner

- [ ] Read this runbook, the Daily ROADMAP, README, ACTIONS, cycle guide and current root AGENTS.md.
- [ ] Confirm current main, current Daily workflow YAML, current source and tests.
- [ ] Inspect latest scheduled run and distinguish schedule gate, broker, provider discovery, Spotify API, staging, write acceptance and read-back.
- [ ] Classify each blocker: safe self-repair, peer-owned handoff, owner approval/credentials, or external provider.
- [ ] Attempt safe in-scope repairs; verify them with tests and exact-head CI.
- [ ] Update this runbook and ACTIONS with the diagnosis and repeatable fix.
- [ ] Keep live playlist writes separately gated until explicitly authorized.
- [ ] Never report the system fixed based only on CI or an automation run completing.


## 2026-12-16 — Last.fm Pro restriction identified; Daily migration to local genre discovery

- Retry [#49691320561 attempt 2](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49691320561) completed with Last.fm error 33 (Pro Required) from `artist.getSimilar`. Spotify broker token and credential validation passed; the cycle failed before playlist mutation.
- Root cause is a Last.fm product-access policy change, not Spotify reauthorization or request pacing.
- Daily replacement design: derive weighted genre queries from committed matched artist profiles; query Spotify Search using its documented `genre` field filter; rank returned tracks with local track familiarity, liked status, playlist-local feedback, lyric/trend context, and artist diversity. No live Last.fm calls or Last.fm API secret are required by the Daily workflow.
- Keep the existing exact 60-track validation, hard exact-removal exclusions, staged write/backup, idempotency, state/audit, and complete Spotify read-back requirements.
- Verification required before considering this complete: focused and full CI on exact commit; a safe production run only with owner authorization; exactly 60 valid unique tracks; persisted state/audit; independent Spotify read-back.


### Published implementation and CI evidence

- Direct-to-main implementation commit: [468331169cc67a939b858036efcc02f0d547f1d4](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/468331169cc67a939b858036efcc02f0d547f1d4). The commit tree is identical to tested PR-head commit `14589cf5645feb5c214ea20f914f0b0dd223c03e`.
- Exact PR-head checks: full repository suite [#49772343183](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343183) passed **576 tests**; broker integration/security workflow [#49772343390](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343390) passed; complete Git-history secret scan [#49772343226](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49772343226) passed.
- The Spotify playlist was not mutated by the code publication. A live genre-search stage and a completed rotation still need verification.


## 2026-12-16 — Spotify Search page-size correction

- Live stage-only run [#49773082475](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49773082475) passed compile/tests, schedule gate, and central Spotify broker authentication, then failed on the first Spotify genre search with HTTP 400 `Invalid limit` because the new adapter requested 50 results.
- Spotify reduced the Search endpoint's maximum `limit` from 50 to 10 in February 2026. See the [official Search reference](https://developer.spotify.com/personal/documentation/web-api/reference/search) and [February 2026 changelog](https://developer.spotify.com/business/documentation/web-api/references/changes/february-2026).
- Correct the Daily genre page size to 10 and use offsets in 10-result increments. Continue expanding genre batches first, then bounded deeper pages; keep exact 60-track validation and fail closed if fewer than 60 unique valid candidates are available.
- No Spotify playlist write occurred in run #49773082475. Re-run stage-only validation after the correction before any production rotation.


## 2026-12-16 — Local genre discovery and live rotation verified

- **Stage-only run:** [#49773939970](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49773939970) passed against live Spotify. It produced 60 valid unique Spotify track URIs from 60 distinct primary artists, with no artist-diversity fallback. The test-only stage was durably committed at `assistant_data/spotify/staging/tricky_daily/tests/2026-12-16-49773939970.json`; no playlist write was attempted.
- **Live cycle:** [#49774290765](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49774290765) completed successfully after the owner-authorized rotation request.
- **Independent Spotify read-back:** the committed after-snapshot `playlist_backups/20261216T102443645832Z_4yUVHSMQySfWeEowfIMcx7.json` contains exactly 60 items and 60 unique URIs. Its ordered URI list matches the production stage target exactly; the before-snapshot differs. It also contains 60 distinct primary artists and no repeated artists.
- **State/audit:** `.github/spotify_playlist_manager_state.json` records `daily_cycle.status=completed` for 2026-12-16 and points to the after-snapshot. Audit event `daily_cycle_completed` records 60 recommendations, 60 neutral rotation removals, the after-snapshot path, and 57 Spotify requests, all HTTP 200 (including successful playlist-item and description writes).
- **Description:** read-back confirmed `Today's detour starts here.`
- **Conclusion:** Daily's local genre discovery path is operational and has completed a full production rotation. Keep the manual trigger file in `verify-only` mode. Do not run another production cycle without a fresh explicit owner request.


## 2026-12-16 — Duplicate same-day cycle and stale-tree containment

A second same-day production rotation occurred in [run #49774955537](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49774955537) after the first successful rotation. This was unintended. A documentation commit was created from an outdated tree and restored the temporary trigger file to `action: cycle`, while also reverting the just-persisted Daily cycle state. The resulting push launched another full cycle. This was a repository-publication process error.

The second cycle also completed successfully. Its stage `assistant_data/spotify/staging/tricky_daily/2026-12-16-49774955537.json` and after-snapshot `playlist_backups/20261216T102818313918Z_4yUVHSMQySfWeEowfIMcx7.json` match exactly in ordered URI list: 60 items, 60 unique URIs, 60 distinct primary artists. The audit records `daily_cycle_completed`, 60 neutral rotation removals, and 57 successful Spotify requests (HTTP 200).

**Containment:** the manual trigger was reset to `verify-only` in commit [3610bfd](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/3610bfd50756d5707995c9eb9a913b058b293556). The current state is completed for 2026-12-16 and points to the latest after-snapshot. The next run associated with this reset is read-only; no further production cycle is authorized without a fresh explicit owner request.

**Prevention:** never create a tree/commit from an outdated base tree. Before any direct-to-main file update, fetch the current main ref and tree, preserve all current workflow-generated state/backups, and update the ref with the exact expected parent. Prefer a file-level update using the current blob SHA for small documentation changes.


### Final read-only verification

After resetting the manual trigger, read-only run [#49775448836](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49775448836) completed successfully. It confirmed exactly 60 unique live tracks, zero blacklisted tracks, and the expected description; no playlist write was attempted. The manual trigger remains `verify-only` in commit `3610bfd50756d5707995c9eb9a913b058b293556`.
