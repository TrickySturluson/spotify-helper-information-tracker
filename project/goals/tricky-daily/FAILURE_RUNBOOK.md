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

### Working diagnosis (not yet conclusively confirmed)

The maintained Spotify client in `scripts/spotify/spotify_playlist_manager.py` catches Spotify `urllib.error.HTTPError` responses and converts them into provider/method-specific `ManagerError` messages. By contrast, `scripts/spotify/spotify_discovery.py::_lastfm_similar()` calls Last.fm directly with `urllib.request.urlopen()` and, on current main at the time of this investigation, allowed raw `HTTPError` exceptions to escape. The Daily recommendation builder calls this similarity lookup.

Therefore the generic raw urllib 403 strongly points to the direct Last.fm similarity request, rather than the broker token step or a normal Spotify API request. The actual Last.fm response body/code was not captured in the failed runs, so this is a strong working diagnosis, not proof of the exact Last.fm cause. Do not assume the 403 means an invalid API key, rate limit, IP block, or any particular Last.fm error code.

The original diagnostic branch `fix/daily-lastfm-http-diagnostics-2026-12-16` / draft PR [#213](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/213) is preserved but stale. The diagnostic and pacing implementation was published directly to main in commit [6eb0077f8eab46c5ddec5f8c965279a2fae2944b](https://github.com/TrickySturluson/spotify-helper-information-tracker/commit/6eb0077f8eab46c5ddec5f8c965279a2fae2944b). Main read-back confirmed both source and test files. The exact same contents passed PR-head CI on commit `36dd983f0843aedf45dfa36cc59141e4a52e3e32`: Daily curator tests #49769868373, Mobile Auth Broker Tests #49769868292, and public security scan #49769868278 all passed. Post-push mainline Daily curator tests #49770385455 passed on commit `6eb0077f8eab46c5ddec5f8c965279a2fae2944b`; the corresponding public security scan #49770385311 was still in progress at the latest check. Do not claim the security scan passed until its final conclusion is observed. PR #214 remains open/draft as an audit trail and was not merged; PR #213 remains preserved as stale historical draft. No live cycle was dispatched.

### Request-rate finding

The current-main discovery loop makes up to 24 Last.fm similar-artist calls and previously slept only 0.18 seconds between calls. Last.fm's own [API introduction](https://www.last.fm/api/intro) asks clients not to make excessive calls and warns that continuous requests several times per second can result in application suspension. Its [official API error-code reference](https://www.last.fm/fr/api/errorcodes) identifies error 26 as a suspended API key and error 29 as a rate-limit violation. A separate community-maintained reference describes error 29 as rate limiting, but the exact response body from these incidents was not captured.

This makes request pacing a credible contributing factor, not a confirmed explanation. A conservative 1.1-second inter-request delay plus a regression test has been added to the diagnostic branch (latest known commit `35b3d33e8db732ba0648c1145f8161d2cb725b53`). That branch change has not yet been verified by fresh CI at its latest head or published to main. Slowing future calls cannot automatically reinstate an API key if Last.fm has already suspended it.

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

- Current Daily recommendation generation requires Last.fm similarity data unless an explicit similar-artist result set is supplied. Do not simply swallow a Last.fm 403 and continue with an empty candidate pool.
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
