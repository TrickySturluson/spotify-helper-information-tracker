# Current continuity checkpoint — 2026-12-16 07:32 Eastern

> Verified against current main after the owner moved the dated archive off the active branch. This checkpoint supersedes older current-state claims below where they conflict. The dated archive remains owner-controlled and strictly read-only.

## Current main and CI
- Current main immediately before this final checkpoint publication: `dd750a97424db066d0df52857987e9f962eba556` (documentation-only checkpoint commits after the one-line link repair: `2ea2b407fdad1973fdd6021cd1a608f24e0a219b`, `72418e9e69001ae4c9d15f602e4a555ece74bf59`, `b18eebc6ee8f79f00cfa9883b76c0e2f37dd27fc`).
- Owner's preceding commit `cd90658237f9dcf4293ed15ada32ca73f17d5fc0` ("Move dated preservation archive off active main branch") removed the archive marker from active main. No archive path was read or modified during this session.
- On parent commit `cd90658`, Daily curator tests run [#49794219715](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49794219715) failed 1 of 576 tests. The exact failure was a broken relative link in `project/DOCUMENTATION_RULES.md` line 141: it pointed to `project/CHANGE_AUTHORIZATION_POLICY.md` from within `project/`.
- Fixed only that link to `(CHANGE_AUTHORIZATION_POLICY.md)` in commit `471d31ba0e9a4ef664ab1d13cf8d4bb9a0220c9c`; read-back confirmed the corrected line and blob SHA `bfa4e0722e17426b4c89c18b93e019df3b9992b3`.
- Exact-main CI passed on `b18eebc6ee8f79f00cfa9883b76c0e2f37dd27fc`: Daily curator tests [#49797896330](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49797896330) and public security scan [#49797896451](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49797896451). The subsequent checkpoint commit on `dd750a97424db066d0df52857987e9f962eba556` has new checks #49798515094 (Daily tests) and #49798515105 (security) in progress. This final checkpoint publication will trigger another pair; next session must inspect the newest exact-head results. Earlier failure #49794219715 was corrected by the relative-link repair.
- No other files were changed by the link repair. No Spotify/Last.fm calls, playlist writes, workflow dispatches, deployments, credentials or user data were touched.

## Worker coordination — December 16
- Buddy automation `6aed3a70baf88191ab1dbfaa8f7dba91`: enabled; last completed report-bearing run/result `eea78435-eaa4-8330-82da-19c7bd1c7557` (Dec 15). **Pending today's Eastern run**; scheduled for 09:00 Eastern. Do not attribute the Dec 15 report to Dec 16.
- Boots automation `Automation_2e1357c87e688191829bd2380047f46d`: enabled; last run/result `88698a8f-50ec-8325-bed5-b7cbcbb904ab` completed Dec 15. Previous report was read-only and flagged stale handoff state; new prompt was updated Dec 16, but no run under the updated prompt is yet verified.
- Jockey automation `6af1645551a48191900c77833073fdfd`: enabled; last run/result `c5de716d-b52c-8325-b46c-289b55a866c9` completed Dec 15. Previous report flagged stale references to merged PR #212; new prompt was updated Dec 16, but no run under the updated prompt is yet verified.
- PR #216 and #217 remain open/draft although their Tricky Daily implementation commits are already on main; do not merge them. PR #218 remains open/draft. Issue #219 is the active compliance coordination issue.
- **Policy-documentation mismatch to reconcile:** issue #219's description still contains the former assessment-only ban on runtime/workflow changes, while current `CHANGE_AUTHORIZATION_POLICY.md` and the active queue explicitly authorize necessary compliance implementation. Buddy owns issue/matrix consolidation; reconcile wording without changing the separate ban on live provider/playlist operations, deployments or credentials.



## Additional findings after the initial checkpoint — 2026-12-16 07:38 Eastern

- **Current CI:** latest main `b18eebc6ee8f79f00cfa9883b76c0e2f37dd27fc`; Daily curator tests #49797896330 passed and public security scan #49797896451 passed. The `SHIT — Spotify Helper & Information Tracker` workflow #49798119894 was skipped by its own conditions. No live behavior is implied by CI.
- **Spotify Soloist alternative:** official Spotify Soloist is a headless personal playback client with Spotify Connect, CLI, single-track mode and an optional local WebSocket API. It may preserve playback-device/control utility, but is not a policy workaround for SHIT tracking, metrics, profile generation, persistent history or assistant automation. Its WebSocket has no built-in client authentication/TLS/Origin protections; local integrations should bind loopback. Handoff comment on issue #219: [comment 7770854124](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219#issuecomment-7770854124). Official docs: https://developer.spotify.com/personal/documentation/soloist.
- **Daily credential alert #197:** source-only review found (1) direct execution of `scripts/music/verify_provider_credentials.py` likely causes its `scripts.spotify.broker_access_token` import to fail because the repo root is not on `sys.path`; this was reproduced with a synthetic package-layout test; (2) `verify_lastfm()` uses `chart.getTopArtists`, a read method restricted to Pro API keys from Dec 1, not a valid free-key credential test; (3) the generic exception handler wrongly marks unexpected exceptions as optional. Handoff comment [7770899152](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/197#issuecomment-7770899152). No provider calls or credentials were accessed. **Owner decision required before changing this shared verification path**; no implementation or dispatch was performed.
- **PR/branch reconciliation:** 27 open PRs were returned by the live inventory; `project/LOOSE_ENDS.md` still records 21. PRs #216/#217 (Daily implementation) and #218 (compliance documentation) remain open/draft; their work is not to be merged automatically. PR #209 also remains open/draft and stale. 144 branches were inventoried across two pages; do not bulk-delete or rewrite them.
- **Worker schedules:** Buddy 09:00 Eastern, Jockey 11:00 Eastern, Boots 16:30 Eastern; all enabled. Their latest completed report-bearing runs are still Dec 15 and match their result IDs. No Dec 16 run should be claimed until it occurs and its report is inspected.
- **Next owner/worker actions:** Buddy should reconcile the current feature report, Soloist candidate, issue #219 vs superseded compliance-hold wording, patch notes and stale PR count. Jockey owns the Daily lane survival review. Boots owns Library/playback/playability/analytics/general-discovery review. Shared credential-verifier code fix is held for explicit owner approval; continue other safe work.

## Next executable actions
1. Check exact-head CI for `471d31b`; diagnose only if it fails.
2. On/after Buddy's scheduled Dec 16 run, verify run/result ID match and inspect its report and publication evidence before a full documentation audit.
3. Inspect fresh Boots/Jockey runs against their updated prompts; preserve their lane ownership and do not touch their branches/PRs.
4. Have Buddy reconcile issue #219, PATCH_NOTES and old handoff language with the current authority; keep the Feature Survival & Recovery Report provisional until all lane reports are reviewed.
5. Continue owner-approved work without touching the dated archive or Spotify-derived user records.

---

# Current continuity checkpoint — 2026-12-16 06:45 Eastern

> Governance update published on current main. This checkpoint supersedes older approval/autonomy wording below where they conflict.

## Owner decision — approval first, direct-to-main after approval
- Canonical policy: [CHANGE_AUTHORIZATION_POLICY.md](CHANGE_AUTHORIZATION_POLICY.md).
- Before non-documentation implementation, the responsible worker must ask **"Can we do this work?"** with exact scope, user benefit, impact surface, tests, rollback and policy dependencies, then wait for explicit owner approval.
- Cross-cutting changes (shared interfaces/data, multiple workstreams, auth/security/privacy, workflows/infrastructure, providers/playlists, compatibility, cost or maintenance burden) require an enhanced impact map and explicit approval.
- After approval, direct-to-main is preferred for bounded, tested, documented work. PRs are not default. If branch protection/permissions reject direct publication, stop and ask before creating a PR; never bypass controls.
- Production/provider operations, live playlist changes, deployments, credentials, destructive data changes and irreversible operations require separate explicit authorization.
- Buddy's existing documentation-only allowlist remains autonomous.
- **Issue #219 remains the active override:** no runtime/source/test/workflow changes, provider calls, workflow dispatches, playlist writes, credentials, canonical/generated user-data changes or retention/deletion changes during the compliance hold. This governance update does not lift it.

## Publication evidence
- project/CHANGE_AUTHORIZATION_POLICY.md created in commit c9a130e997996649089459dbee1e9ba13a8b0423.
- AGENTS.md updated in e61f9d16a62480b750d80b33b6b388391783d1f4.
- project/DOCUMENTATION_RULES.md updated in d64eee8955f6c2fcd33699e1e5bfa6d7df174628.
- project/NEXT_WORK.md updated in 8915dccbd7d1eff1d4a0be12918a90f6ca0977f6.
- project/PATCH_NOTES.md updated in 2647069542afecf19765415c9383cf3dad2a5e09.
- Buddy, Jockey and Boots automation prompts updated successfully on 2026-12-16. Schedules unchanged.
- No source/runtime code, tests, workflows, credentials, provider operations, playlist contents or canonical user data changed.

## Buddy daily gate
- Buddy automation latest completed report-bearing run: eea78435-eaa4-8330-82da-19c7bd1c7557, scheduled Dec 15 Eastern; run/result IDs match.
- **Buddy pending today (Dec 16 Eastern).** Next scheduled run is 9:00 AM Eastern. No claim of today's review or publication.

---

# Current continuity checkpoint — 2026-12-14 09:43 Eastern

> Verified against main at 97613c59523ae1ad13b1182002e49bed4100bf85. Older snapshots below remain historical and are superseded wherever their branch, PR, automation, or CI status differs.

## Mainline and open work
- Current main: 97613c59523ae1ad13b1182002e49bed4100bf85.
- Boots #210 merged as b652218c702113a39e2db6d7943d7eac8ef2a7a5; Buddy #211 merged as f1017f5427bf8e5f28ed64e2c5f60bef1c580d9b; Jockey #212 merged as bd7cdba3da9ce09b441195031584ad26b7763d61. Legacy PRs/branches remain preserved.
- PR #209 is open/draft and Jockey-owned: head 3f7eac6a201639abbb56903a9dd55ced9b8e094f, base 32cf680d6c1369eab021d422b0d948d5edef9b01; 4 ahead / 24 behind current main (diverged). PR-head Daily tests #49141991429 and security scan #49141991442 passed. Do not modify or merge it.
- **Open-PR inventory:** live GitHub search returned 21 open PRs: #209, #208, #207, #206, #205, #204, #203, #202, #201, #200, #186, #176, #162, #161, #160, #159, #158, #121, #120, #65, and #60. #204–#208 and #200–#203 are preserved historical/coordination or companion work; all other PRs retain their existing owners. This audit did not modify any PR.

## Successor handoff
- Buddy automation 6aed3a70baf88191ab1dbfaa8f7dba91 is enabled, daily 09:00 Eastern. Current run 01f7a480-efb8-832a-9eb9-bd1b0aff1de0 is in progress (started 2026-12-14 14:43:12Z); prior completed run/result a2b47779-a480-8324-9aa0-dd7fee74d852 match. Environment inherited; details unavailable. This checkpoint is provisional until the current run completes.
- Jockey — BLOCKED: automation 6af1645551a48191900c77833073fdfd enabled, daily 11:00 Eastern, next Dec 14 11:00. Latest run 47a7819b-4b1c-832d-9994-120bd4628ea4 completed, but latest_result is null, so no matching result can be verified. Saved prompt still treats merged #212 as an open draft and refers to #210 as an active dependency. Old branch recovery/jockey-daily-mainline-2026-12-13 is 7 ahead / 24 behind current main; #212 is merged. Environment inherited; details unavailable. Do not modify Jockey-owned resources.
- Boots — BLOCKED fallback: automation Automation_2e1357c87e688191829bd2380047f46d enabled, daily 16:30 Eastern, next Dec 14 16:30. Latest run/result f6d1a142-0adc-8321-80c1-34016766f943 match and completed. Saved prompt still treats merged #210/#212 as open. Old branch recovery/boots-dependency-mainline-2026-12-13 is 4 ahead / 24 behind current main; #210 is merged. Environment inherited; details unavailable. Do not modify Boots-owned resources.

## CI interpretation
- Exact-head PR checks passed before merge: #210 Mobile Auth Broker #49141832015, Daily #49141831973, security #49141832254; #211 Daily #49153514430 and security #49153514420 (Mobile Auth Broker also reported passed in merged PR evidence); #212 Daily #49153455792 and security #49153455844 (Mobile Auth Broker also reported passed in merged PR evidence).
- Post-merge mainline Daily/security runs observed: #210 #49153232108 / #49153232003; #211 #49153514430 / #49153514420; #212 #49153455792 / #49153455844. CI does not prove a live Spotify rotation or production deployment.

## Next safe action
Continue the Babel maintained-file/workflow and technical-guide semantic audit, then perform the repository-only fresh-session simulation. Jockey and Boots must independently refresh their own post-merge prompts and result records. Buddy only detects/documents these blockers. PR #209 remains Jockey-owned.

---

# Policy update — 2026-12-13 (Buddy autonomy)

- **Owner decision:** Buddy is authorized to publish its documentation work directly to `main` without per-change ChatGPT or user approval.
- **Exact direct-write allowlist:** Markdown under `docs/`; Markdown under `project/`; root `AGENTS.md`.
- **Out of scope:** source/runtime code, tests, scripts, workflows, dependencies, configuration, generated/canonical data, provider operations, playlists, credentials/secrets, permissions/security controls, production configuration/deployments, and all non-Markdown files. Those remain PR-only or separately authorized; Buddy cannot approve or merge PRs.
- **Publication safeguards:** fetch current `main` and each target file SHA immediately before writing; make small auditable commits; read every changed file back; verify resulting commit and relevant checks; never bypass branch protection or force-push. If direct write is rejected, stop and report the blocker.
- **Policy implementation:** root `AGENTS.md`, `docs/BABEL_CHATGPT_BUDDY.md`, and Buddy's scheduled automation prompt now carry the same authority. Automation update succeeded for `6aed3a70baf88191ab1dbfaa8f7dba91`.
- **Repository commits:** `1b36f0abd296e35bb0b3ec1fe16eeac74b633e30` (initial AGENTS policy); `f3c2c53fe7fd347bb3401a004e36fd61669fa47d` (Buddy guide); `6b17d150c577220ab2861afbcc975b2b0dbd4a07` (daily gate); `e5370a7096dc1f5d543d9cd2d230ba0d5b08b288` (final Buddy guide daily-gate alignment).
- **Verification:** all four file writes were read back successfully; old proposal-only rule is absent from current AGENTS and Buddy guide. The automation tool confirmed the saved prompt update. No workflow was dispatched and no provider/playlist/production operation occurred.

---

# Verification addendum — 2026-12-13 (recovery PRs merged)

- **Boots #210** merged into `main` as `b652218c702113a39e2db6d7943d7eac8ef2a7a5`: tested broker dependency repair and Boots-specific lockfile workflow allowlist.
- **Jockey #212** merged into `main` as `bd7cdba3da9ce09b441195031584ad26b7763d61`: EST/EDT schedule gate, durable before/after snapshots, owner-confirmed stage recovery, and regression tests.
- **Buddy #211** merged into `main` as `f1017f5427bf8e5f28ed64e2c5f60bef1c580d9b`: Babel documentation, workflow catalogue, continuity overlays, maintainability goal records, and documentation-contract tests.
- All three PRs passed their three required exact-head workflows before merge. Post-merge Daily curator tests and public security scan have started on the new `main` head; GitHub Actions is authoritative for their final result.
- Legacy PRs #204–#208 and their branches remain preserved. PR #209 remains the Daily roadmap companion and was not part of this merge batch.
- No production workflow was dispatched, no production deployment occurred, and no Spotify/Last.fm request, live playlist write, credential change, or playlist-manager state/audit mutation was performed.
- **Operational distinction:** CI does not prove a live Tricky Daily rotation. The last confirmed live rotation remains November 30, 2026; production verification requires a separate owner-authorized action.


---

# Verification addendum — 2026-12-13

At the start of this addendum, Buddy PR #211 was at head `fa4f2b61b75125556963bab3eb8bf006c38c655c`, based on current main `32cf680d6c1369eab021d422b0d948d5edef9b01`, 20 ahead / 0 behind, open/draft/mergeable. Its current-head Mobile Auth Broker Tests run `49145232590` failed at `npm audit` with the same 6 findings (2 moderate, 4 high) present on main; Daily curator tests `49145232516` and public security scan `49145232517` were still in progress. These runs attach to the pre-addendum head; this documentation commit advances the branch and requires fresh exact-head verification. Do not report the trio as healthy until all required current-head checks and a full handoff cycle are verified.

The dependency prerequisite remains Boots PR #210, head `49b92d201ce9a0fef6cf2e12f9c6cd3cf9cc31b3`, whose three checks remain `action_required` pending owner UI approval. Jockey PR #212 remains head `cd55a7db293979550cb26e2bebcc4e581a0895af`; its Daily and security checks passed, while its broker audit failed on the same mainline dependency tree. Daily roadmap PR #209 has Daily and security checks passed on head `3f7eac6a201639abbb56903a9dd55ced9b8e094f`.

---

# Verified continuation overlay — 2026-12-13

## Recovery status and current ownership

Current `main` is `32cf680d6c1369eab021d422b0d948d5edef9b01`. The owner has authorized current-mainline recovery pushes and trio reactivation. The three daily automations are enabled; this is not yet proof that all three workers are healthy.

| Worker | Automation | Active branch / PR | Latest run evidence | Current status |
|---|---|---|---|---|
| Buddy | `6aed3a70baf88191ab1dbfaa8f7dba91` | `recovery/buddy-babel-mainline-2026-12-13` / [#211](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/211) | `a2b47779-a480-8324-9aa0-dd7fee74d852`, completed; result matches | BLOCKED pending exact-head broker audit dependency and full diff review |
| Jockey | `6af1645551a48191900c77833073fdfd` | `recovery/jockey-daily-mainline-2026-12-13` / [#212](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/212) | `47a7819b-4b1c-832d-9994-120bd4628ea4`, completed; no report-bearing latest_result | BLOCKED pending dependency PR #210 and final exact-head checks |
| Boots | `Automation_2e1357c87e688191829bd2380047f46d` | `recovery/boots-dependency-mainline-2026-12-13` / [#210](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/210) | `904dd3c5-f6a4-8325-9d4a-d89b72cca121`, completed Dec 10; result matches | BLOCKED pending GitHub Actions approval for exact-head checks |

All three saved schedules are enabled and retain their approved daily Eastern targets: Buddy 9:00 AM, Jockey 11:00 AM, Boots 4:30 PM. Next scheduled runs: Buddy Dec 14 9:00 AM ET; Jockey Dec 14 11:00 AM ET; Boots Dec 13 4:30 PM ET. Environments are inherited and their live connection state is unavailable/unknown; do not claim they are online.

## Recovery PRs and CI

- **Boots #210** is based on current main, 4 commits ahead / 0 behind, draft, head `49b92d201ce9a0fef6cf2e12f9c6cd3cf9cc31b3`. Its Mobile Auth Broker Tests run [49141832015](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49141832015), Daily tests [49141831973](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49141831973), and security scan [49141832254](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49141832254) all have conclusion `action_required`. The repository owner must use GitHub's **Approve and run workflows** UI; chat authorization does not change that state. No available ChatGPT GitHub action or broker route can approve these runs.
- **Buddy #211** is based on current main, 16 commits ahead / 0 behind, draft, head `063ef4f02455cebb60140fc16e6a19f138ee3284`. Daily curator tests [49144195002](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144195002) and security scan [49144194903](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144194903) passed. Mobile Auth Broker Tests [49144197147](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144197147) failed at `npm audit`: 6 findings (2 moderate, 4 high) in the current-main dependency tree.
- **Jockey #212** is based on current main, 5 commits ahead / 0 behind, draft, head `cd55a7db293979550cb26e2bebcc4e581a0895af`. Daily curator tests [49144200136](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144200136) passed; Mobile Auth Broker Tests [49144200142](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144200142) failed at the same 6-finding dependency audit; security scan [49144200145](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49144200145) passed.

The dependency repair in #210 is the prerequisite for clearing the broker audit failures on #211/#212. Do not duplicate dependency changes. After #210 is owner-approved and merged, refresh #211/#212 against main and require fresh exact-head CI. No PR has been merged.

## Scope, overlap, and side effects

- Buddy owns Babel documentation; Jockey owns Tricky Daily reliability; Boots owns general engineering and the broker dependency repair. Saved prompts were updated to these current recovery branches and PRs.
- Fresh #211 and #212 are based on current main. Legacy PRs #204–#208 and their branches remain preserved; #209 is the active Daily roadmap companion PR. The legacy #205/#206 shared-file overlap remains unresolved on those old PRs; #211 intentionally omits stale `ACTIVE_SESSION_BRIEF.md` and `LOOSE_ENDS.md` snapshots and does not modify #206.
- PR #210 has an automated Cloudflare **preview** deployment for its branch head. This is not a production deployment.
- No workflow was manually dispatched; no workflow approval was performed; no production deployment, Spotify/Last.fm request, live playlist write, playlist-manager state/audit mutation, credential change, or canonical Library write occurred.

## Next executable actions

1. Owner approves the three exact-head #210 Actions runs in GitHub's UI.
2. Boots verifies all three checks on #210 and reports the result; do not merge automatically.
3. After the owner merges #210, refresh #211 and #212 from current main, re-run exact-head CI, and independently review their complete diffs.
4. Buddy finishes the fresh continuity checkpoint and reconciles the legacy #205/#206 overlap without changing either legacy branch.
5. Jockey continues the Daily reliability P0. Do not run a production cycle until a separate explicit owner authorization and the complete safe-cycle gate are satisfied.

---

# Verified continuation overlay — 2026-11-20 08:29 UTC

- PR #198 merged as `fbd1b7a7e245479a73742f007ad6d401152f09b9`; exact-head broker tests #44702575255, Daily curator tests #44702575185, and full-history security scan #44702575262 passed. Cloudflare preview build/deployment succeeded (build `fc47ae95-819f-4b34-b672-c686f582e2c0`, deployment `8cd44007-5fb5-4356-b999-1f9afe5914a7`). The correction preserves ordinary whitespace in opaque Spotify account IDs exactly and retains empty/control/length rejection.
- Production is **not** verified: latest read-only deployment remains `8939dbfc-f607-4891-bcfc-d77abd8b7a72`, version `1783d2bb-4fe8-477a-8b4c-df486d92dcb5`, 100% traffic. Do not equate merged code or preview deployment with production activation or successful Spotify auth.
- Cloudflare secret-binding metadata confirms the GitHub App client secret, GitHub App private key, and Spotify credential encryption keyring exist as `secret_text`. No secret values were read. Keyring independent backup and repository variable `SPOTIFY_CREDENTIAL_KEY_BACKUP_CONFIRMED=true` remain unverified.
- Post-merge mainline tests #44702801378 and security scan #44702801377 were still in progress. Auth-health #44581567494 and Daily preflight #44692745648 remain the latest verified operational failures.
- Owner-controlled next step: confirm independent encryption-key backup and required variable; run Actions → Deploy SHIT Auth Broker. Verify 100% traffic, query redaction, and `/ready`; then owner performs fresh consent. Verify encrypted credential persistence without reading it and two independent read-only health successes.
- Buddy/Jockey/Boots remain disabled until the authentication acceptance gate passes; then resume as background lanes with separate scopes.

---

# Current session overlay — 2026-11-20

## Focus: centralized Spotify authentication

- User explicitly authorized continued work to get SHIT's centralized authentication functioning. Keep authentication the sole focused engineering priority until acceptance is met.
- PR #188 is merged. Current main is `2eecf2592c5dec2977277ba9b8880e7ff57d7fe5`. The remaining immediate identity-validation correction was ported cleanly from stale PR #196 to fresh branch `fix/opaque-spotify-account-identifiers-mainline`, PR #198, head `1146b0cc51d855b438c15fa7b4697186bfecbfad`.
- PR #198 changes only `auth-broker/src/credential-store.js` and `auth-broker/test/credential-store.test.js`. It allows ordinary whitespace in opaque provider IDs without normalization; still rejects empty, control-character, and over-256-character values. Exact account ID is preserved for storage and encryption associated data.
- Exact-head checks #44701998659 (broker), #44701998530 (Daily curator), and #44701998525 (security scan) were running at the time of this update. Do not merge until complete and green.
- Read-only Cloudflare deployment metadata: latest production deployment `8939dbfc-f607-4891-bcfc-d77abd8b7a72`, version `1783d2bb-4fe8-477a-8b4c-df486d92dcb5`, 100% traffic, created 2026-11-10 20:12:11 UTC. Integrated v3 credential-store/OIDC production deployment is not yet verified.
- Auth-health run #44581567494 failed on 2026-11-19 at the broker request. Daily preflight #44692745648 failed on 2026-11-20 while obtaining the central access token. No successful credential persistence or two independent health checks are established.
- Updated auth-recovery monitor task `6af195417fe88191859e30f9958dcc02` to track PR #198 and the full production/credential/health acceptance path. It remains read-only.
- Safety: do not read/expose secrets, rotate or delete credentials, initiate OAuth, deploy production, or write to Spotify/Last.fm. Owner-controlled deployment and owner-consented OAuth remain explicit gates. No playlist writes.
- **Trio transition:** Buddy (Babel), Jockey (priority engineering), and Boots (general engineering) remain disabled during focused auth recovery. After credential persistence and two independent auth-health checks pass, resume the three as background lanes with non-overlapping scopes; do not reactivate them early.

## Next executable action

Inspect exact-head checks for PR #198. If all required checks pass, independently review the complete two-file diff and merge. Then prepare the owner-controlled production deployment handoff, verify 100% traffic/readiness/query redaction, and only then ask the owner to perform fresh Spotify consent.

---

# Active SHIT Session Brief

## Current authentication session overlay — 2026-11-10

### Objective
Complete SHIT-wide centralized Spotify authentication. The Cloudflare broker must own the only long-lived refresh credential, serialize refresh/rotation inside its encrypted Durable Object, and issue short-lived access tokens only to the exact allowlisted GitHub Actions workflows through OIDC. Authentication must never modify playlists.

### Decisions and safety boundaries
- Continue the previously authorized Authentication Management & Recovery workstream. Do not reassign or edit Jockey/Tricky Daily work.
- The target is broker-owned encrypted refresh-token custody. Keep the legacy GitHub Actions `SPOTIFY_REFRESH_TOKEN` secret until the new path is deployed and independently verified; no dual-write or silent fallback.
- Production deployment remains owner-controlled. Never read or expose secret values, start Spotify OAuth on the owner's behalf, delete legacy credentials, or modify playlists.
- Spotify PKCE uses `client_id` in the form body and does not require a Spotify client secret or HTTP Basic authentication.
- PR #187 is superseded by #188. PR #189 is closed as a stale deployment-alignment draft.

### Repository / PR state (checked 2026-11-10)
- PR #185 merged the base broker; PR #190 and #191 merged safe diagnostic follow-ups.
- PR #188 (`feature/oidc-broker-refresh-endpoint`) is the integrated draft containing the encrypted credential store, OIDC refresh endpoint, and all nine workflow migrations. It remains open and draft; not merged or deployed.
- Current PR branch head: `cb25552e4578f4dbf35a7a8d8f9a59d5b7870413`. It includes the rate-limit hardening described below.
- GitHub compare at the preceding refresh reported 450 commits ahead, 14 behind, and 42 changed files, with zero changed-path overlap between mainline and PR #188. Subsequent mainline commits in this session have only refreshed this active-session brief; they do not overlap the PR's 42 files. For the live ahead/behind count, use the PR description. Preserve unrelated mainline changes; do not force-push or rewrite branch history.
- Latest exact-head CI is green: Mobile Auth Broker Tests #42861563408 passed (broker security unit tests, Cloudflare SQLite Durable Object integration tests, broker client/manager tests, dependency audit, Python documentation and Wrangler validation); Daily curator tests #42861563244 passed; Public repository security scan #42861563507 passed.
- Cloudflare Workers Builds independently deployed the exact same branch head to its isolated preview: build `195d4c73-69d1-4020-947f-60be95ea4552`, outcome `success`, commit `cb25552e4578f4dbf35a7a8d8f9a59d5b7870413`. Wrangler reported preview URL `https://feature-oidc-broker-refresh-endpoint-shit-auth-broker.trickysturluson.workers.dev` and unique deployment URL `https://d2d2f501-shit-auth-broker.trickysturluson.workers.dev`. The exact-head GitHub check **Verify deployed auth broker preview** #42861546486 passed both steps: it waited for the Cloudflare build for this exact SHA, then successfully probed the preview's non-secret `/health` endpoint.
- No PR review submissions or inline review threads were present at the preceding inspection.

### Authentication implementation / latest hardening
- The integrated broker uses AES-256-GCM encrypted refresh-token and access-token records in a broker-owned SQLite Durable Object, transactional single-flight refresh, idempotent operation IDs, Retry-After cooldowns, and Spotify `/v1/me` identity verification before rotated-token commit.
- GitHub Actions consumers obtain short-lived access tokens via OIDC; no workflow has a direct Spotify refresh-token call or legacy refresh-token fallback. Nine workflow identities are exact-allowlisted on `refs/heads/main`.
- New hardening isolates broker-refresh rate limiting from browser OAuth limits: a dedicated `BROKER_REFRESH_RATE_LIMITER` uses 60 requests/minute with separate preview and production namespaces. Requests are first limited by Cloudflare's `CF-Connecting-IP` before JWKS verification, then by the verified OIDC `workflow_ref`. This avoids a single shared anonymous bucket starving all nine workflows and allows the broker client's bounded busy retries.
- Broker readiness now fails closed if either rate-limit binding, the encryption keyring, OIDC allowlist, Spotify client ID, or credential-store Durable Object is unavailable.
- The deployment workflow remains owner-only, verifies required secret bindings, deploys with Wrangler, and checks live query-string redaction plus `/ready` afterward.

### Cloudflare production state (read-only checked 2026-11-10)
- Worker: `shit-auth-broker`. Production deployment `cc312856-c717-49a1-a20a-45d3ed7950d2` still sends 100% traffic to legacy version `c166ef6f-d7aa-4b8f-951a-fff565636b17`.
- Live bindings include `OAUTH_STATE` and `SPOTIFY_REFRESH_LEASE`, but not `SPOTIFY_CREDENTIAL_STORE`; production does not yet serve `/internal/spotify/refresh`.
- Cloudflare metadata confirms `GITHUB_APP_CLIENT_SECRET`, `GITHUB_APP_PRIVATE_KEY`, and `SPOTIFY_CREDENTIAL_ENCRYPTION_KEYS` are `secret_text` bindings. Values were not read. The owner provisioned the encryption-key secret; independent secure backup remains unverified.
- Production observability still has `redact_query_string = false`. This blocks OAuth because callback URLs contain one-time `code` and `state` parameters. Do not initiate OAuth until the integrated deployment enables and independently verifies query-string redaction.
- PR config adds Durable Object migration v3 / `SPOTIFY_CREDENTIAL_STORE`, `BROKER_REFRESH_RATE_LIMITER`, and `redact_query_string = true`. Workers Builds remains upload-only (`npx wrangler versions upload`) under root `auth-broker`; production traffic promotion is owner-controlled through GitHub Actions.

### Remaining production gates
1. Confirm the encryption keyring has a secure independent backup. Never paste the key into chat, logs, or Git.
2. Keep PR #188 in draft pending an independent review of the integrated diff and a clean reconciliation plan for its 450-ahead/14-behind history. Exact-head broker, Durable Object, Python, Wrangler, Daily and full-history security checks pass; the exact-head Cloudflare preview deployment and `/health` probe both succeed.
3. Reconcile/merge the auth-only PR while preserving unrelated mainline Daily/Library updates; inspect the final combined diff.
4. Run the owner-only deployment workflow. Verify the new credential-store and broker-rate-limit bindings/migrations, live query-string redaction, and `/ready` before Spotify consent.
5. Complete owner-consented PKCE authorization; verify encrypted credential persistence without reading it back, then pass two independent broker-backed read-only auth-health checks.
6. Verify all nine workflows end-to-end while preserving playlist locks, previews/confirmation, snapshots, audits, rollback, and no-playlist-side-effect boundaries.
7. Only after the new path and rollback are verified, retire the legacy GitHub Actions refresh-token secret and remove obsolete App permissions with explicit owner approval.

### Actions in the current continuation
- Refreshed this session brief on `main` and the PR #188 description with verified repository and production state.
- Added per-IP and verified-workflow rate-limit buckets, a dedicated 60/minute broker limiter with isolated preview/production namespaces, readiness enforcement, and regression tests to the PR branch.
- The first CI attempt exposed missing test fixtures for the new binding; those fixtures were corrected. All three latest exact-head workflows subsequently passed.
- No production deployment, Worker setting change, Spotify OAuth exchange, credential-store initialization, GitHub secret mutation, playlist operation, or Library write was performed.

---

> **Purpose:** This is the curated context bridge between active ChatGPT work, the scheduled ChatGPT Buddy task, and the separate repository-hosted Codex experiment. It is not a raw chat transcript, does not contain private conversation material, and is not a real-time message channel.

## Current policy and session overlay — 2026-11-07

- **Daily live-cycle result (2026-11-07 UTC / 2026-11-06 Eastern; supersedes older Daily status entries below):** production workflow #42316296314 completed a real 60-track replacement; 26 prior tracks rotated out neutrally. Stage and recovery backup were committed before mutation; final Spotify read-back confirmed exact order, 60 unique valid URIs, zero blacklist hits, and description `Today's detour starts here.`. Post-cycle verify-only #42316824364 passed. GET-only snapshot refresh #42316906860 now records 60 accessible/unique tracks, baseline 60, blacklist 58, and zero new manual removals. Trigger is left at `action: verify-only`, `force: true`.
- **Daily operational follow-up:** next scheduled automatic rotation after cooldown persistence fix remains unverified; strict cron-to-DST matching and guided resume/rollback/discard remain open. `--verify-only` now bypasses the same-day completion guard and has a regression test; full suite #42316716912 passed 517 tests. Saved-item lookup now respects Spotify's 40-URI maximum; encoded-query feedback observer #42318532288 recorded current liked status for all 60 tracks. Their `liked_at_add` baseline remains unknown for this cycle due to the pre-fix 50-item request returning 400. The corrected helper is covered by the 519-test run #42317712007.
- **Daily recommendation memory is now an approved product requirement:** persist each recommendation event and connect later outcomes across cycles. Keep Spotify playback and Last.fm scrobbles separate; distinguish likes/saves, manual removal/blacklist, retention, ignored/no observed play, not-yet-observed and unknown coverage. Repeated recommendations remain distinct events linked to a track history. High-play-then-remove differs from unplayed-then-remove; track rejection does not automatically reject the artist. Use idempotent/versioned/recoverable/auditable Daily-scoped storage; never invent historical outcomes from null evidence or override exclusions. Design/implement after operational gate.
- **Current coverage:** Last.fm available; liked-song observations present; Spotify playback tracker unknown because `playback_data/segments.jsonl` is absent. Missing tracker coverage must never be interpreted as zero plays.

- Babel remains active, but ChatGPT may continue other explicitly authorized SHIT workstreams in parallel. Buddy remains a documentation-only worker focused on Babel.
- The current Buddy is the scheduled ChatGPT task using the connected GitHub app; the repository-hosted Codex/API workflow is a separate quota-blocked experiment and must not be retried without explicit user reauthorization.
- Today's Buddy run completed: run `a1354400-ad1c-8320-906e-888d071012ee` (scheduled 2026-11-06 09:00 Eastern; completed 15:04 UTC). It updated draft PR [#163](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/163), head `c8e4a2ad74b8c50868a6806abf9869b9da4b5725`, with 13 documentation files. Independent review outcome: **NEEDS CHANGES**. The draft incorrectly says ChatGPT may publish documentation only through a draft PR and must never write to `main`; current mainline `AGENTS.md` and `project/DOCUMENTATION_RULES.md` explicitly authorize independently verified documentation-only publication directly to `main`. No PR reviews or inline threads were present. Do not merge this contradictory draft.
- PR #163 CI evidence reported and independently rechecked: Daily curator tests run [#42239266411](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42239266411) completed successfully; public security scan [#42239266381](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42239266381) completed successfully. The test run reports 478 passing tests in Buddy's report. These checks do not resolve the policy contradiction or establish Babel completion.
- ChatGPT resumed Tricky Daily work in parallel with Babel after explicit user authorization for the force/idempotency and description-readback fixes, safe verification, and a Daily-only GET snapshot refresh. The runtime guard now bypasses only the clock-window check; the same-Eastern-date completion guard remains active for forced runs. The workflow and source overview comments have been aligned with that behavior.
- The Spotify description read-back helper now HTML-unescapes provider text before comparison. Focused regression coverage exists for encoded apostrophes and duplicate forced dispatches exiting before Spotify client construction.
- **Whitelist contract source/test verified:** only an explicit playlist-local whitelist row matching exact Spotify URI or normalized primary-artist/title identity clears that exact removal. Current playlist membership never clears a removal. It does not whitelist the artist or any other playlist. Current Daily whitelist count is zero. Source: `scripts/spotify/spotify_discovery.py`; tests: `tests/test_spotify_discovery.py` (`test_daily_live_reconciliation_records_only_missing_tracks_and_honors_whitelist`, `test_readded_removed_track_remains_blocked_without_explicit_whitelist`, `test_explicit_playlist_whitelist_overrides_removal`).
- **Current Daily snapshot:** snapshot workflow run #42263830309 captured 29 accessible/unique items at 2026-11-06T17:41:02.779553+00:00; baseline 29; blacklist 55; whitelist 0. The reference catalog reports 29 items and track/artist indexes have zero stale or missing Daily memberships. The prior 37-item snapshot is archived. This was GET-only; no playlist tracks or description were changed.
- **Snapshot workflow:** after fixing compatibility import precedence and Daily catalog/index reconciliation, run #42263830309 passed focused tests, credentials, live GET refresh, and publication. It captured 29 accessible/unique tracks; baseline 29; blacklist 55; whitelist 0; all stale/missing Daily track and artist index memberships were removed while preserving other playlists. Full generated-data audit and 481-test suite passed at that point. Later full safe CI run #42268351897 passed 500 tests.
- **CI status:** full safe run #42268351897 passed 500 tests, including generated-data audit and canonical Library health/confidence checks. It covers Daily force/idempotency, exact staging/hash/commit failure, repository-head concurrency, pre-write live snapshot checks, ambiguous write read-back, exact post-write order/count/uniqueness/blacklist checks, pending-stage retry blocking, and stage-only no-write behavior.
- **Publication safeguards:** implemented immutable SHA-256 staging committed before mutation, committed-blob verification, repository-head check, two live pre-write snapshot/policy checks, ambiguous-write read-back reconciliation, exact post-write order/count/uniqueness/blacklist validation, and a same-date pending-stage guard. Guided resume/rollback/discard remains open.
- **Stage-only attempt:** push-triggered run #42268583897 (event `push`; display title “Trigger safe Daily stage-only durability verification”, not a scheduled midnight cycle) authenticated but Spotify returned HTTP 429 QUOTA_EXCEEDED during candidate search with Retry-After 5781 seconds. It failed before stage creation/commit; the workflow log confirms no playlist changes were attempted. The durable deadline in `.github/spotify_api_cooldown.json` is `2026-11-06T19:49:46+00:00` (14:49:46 Eastern). No Spotify requests were made after that failure.
- **Candidate artifact:** 195 historical Spotify-resolved candidate URIs across 105 artists; 134 Daily-source and 61 Booze-preview-source rows. Do not mix the Booze rows into Daily automatically. Saved listening evidence is null, so this is not a freshly scored 60-track stage.
- **Latest documentation CI:** curator tests #42270239847 and security scan #42270239536 passed on main commit `b278da8f4f81bd8202fda50d6ed457e4ccfcb62e`.
- **Cooldown regression coverage restored:** PR #169 merged as `8d0d2d5e8b0448fde64932aced1014ef944e3312`. Final PR CI #42272711018 passed all 512 tests and security scan #42272711156 passed. Post-merge mainline tests #42272911280 passed all 512 tests and post-merge security scan #42272911119 passed. The three tests now cover Retry-After persistence, active-cooldown blocking, and expired-cooldown allowance under normal unittest discovery.
- **Quota-safety improvement:** PR #170 merged as `397218ebf4e397ec4a8fd3a1d1ec6e23aefe8db2`. It parses delta-seconds and HTTP-date Retry-After values; missing/unusable headers persist `manual_clear_required: true`, blocking all Spotify requests until verified manual clearance. PR test #42273342714 passed 514 tests and security scan #42273342665 passed. Post-merge mainline tests #42273509046 and security scan #42273509063 both passed. Manual-clear procedure is documented in `docs/SPOTIFY_API_OPERATIONS.md`.
- **Buddy review checkpoint:** daily Buddy run `a1354400-ad1c-8320-906e-888d071012ee` completed today; PR #163 remains open/draft at head `c8e4a2ad74b8c50868a6806abf9869b9da4b5725`. Current independent review remains **NEEDS CHANGES**: the full 13-file draft contains policy text forbidding ChatGPT direct documentation publication to `main`, contrary to current mainline `AGENTS.md` and `project/DOCUMENTATION_RULES.md`. Do not merge it. No reviews/inline threads are present; its prior reported checks are green but do not cure the policy contradiction.
- **Feedback nuance under review:** artist-level negative feedback currently increments for any removed track with at least one measured post-add play or Last.fm scrobble, even if that track was played many times or is the artist's only removed track. Exact track blocks remain absolute. Do not change scoring weights until a conservative multiple-removal/engagement rule is designed and tested.
- **Next executable action:** after the persisted cooldown expires, re-check current time and cooldown state, then retry only the protected no-write stage-only verification and confirm the GitHub stage commit/read-back path. Do not run a live track cycle or description mutation without separate user authorization.
## Operating rule

During every active SHIT work session, ChatGPT must maintain this file as work proceeds. Update it after each material user decision, scope change, implementation change, source finding, test/audit result, failure, uncertainty, or blocker—not merely at session end. Update the affected goal `ROADMAP.md` and `ACTIONS.md` in the same session; also update `NEXT_WORK.md`, `LOOSE_ENDS.md`, and `PROJECT_LOG.md` when cross-project state or major decisions change.

Buddy must read this file at the start of every run, then reconcile it against the checked-out source, tests, workflow definitions, current branch, and recorded evidence. This brief is a navigation and context aid, not authority to override newer verified source or evidence. If it conflicts with source or fresh evidence, report and resolve the discrepancy rather than repeating stale claims.

Updating this file does not wake Buddy, alter an already-running job, or deliver a live message. Buddy sees committed updates on its next scheduled or manually dispatched run.

## Identity and roles

- Repository/product: **Spotify Helper & Information Tracker (SHIT)**.
- Documentation system: **SHIT Documentation & Continuity**, internal codename **Babel**.
- Documentation worker: **Buddy** in repository documentation and everyday references. Its OpenAI agent identifier is **SHIT-Buddy**, reserved to distinguish it from possible future agents.
- ChatGPT is responsible for active project work, keeping this brief and project records current, and reviewing Buddy's proposals.
- Buddy is a documentation partner only. It may audit and improve documentation, continuity records, roadmaps, action logs, and narrowly scoped documentation-contract tests. It must not perform SHIT runtime/product development or Spotify/Last.fm operations.
- ChatGPT may independently publish verified documentation-only maintenance directly to `main` under `AGENTS.md` and `project/DOCUMENTATION_RULES.md`. Buddy is separate and proposal-only: it may update its dedicated branch and draft PR, but may not write to `main`, approve, mark ready, close, merge, or self-merge.

## Current priority

**Babel remains active, and explicitly authorized SHIT workstreams may proceed in parallel.** ChatGPT may resume bounded SHIT feature work while Buddy remains focused on Babel. Operational/runtime changes, provider operations, generated data, and playlist writes still require specific user authorization and must follow the relevant workstream safeguards.

Success means a new assistant with no prior chat history can identify the repository's goals, current verified state, constraints, evidence, unresolved risks, and next executable action from repository files alone.

## Deferred post-Babel objective — SHIT-wide integrity, diagnostics and recovery

After Babel is judged as complete and realistically as good as it can be, revisit a dedicated SHIT-wide **Integrity, Diagnostics & Recovery** workstream. This is explicitly deferred; it does not expand the current documentation-only priority or authorize runtime implementation now.

The intended design is a coordinated health system: (1) health monitoring across project data, documentation, tests and workflows; (2) diagnostics that trace symptoms to likely root causes; (3) bounded recovery/repair for deterministic, reversible cases; (4) Buddy as the permanent Documentation & Continuity Guardian, checking documentation drift, roadmaps, handoffs and evidence; and (5) an improvement backlog for recurring failures and systemic weaknesses. Buddy contributes evidence and documentation maintenance but is not the sole health authority and must not approve its own risky repairs.

Safety contract to carry forward: observe and diagnose by default; preserve canonical data and provenance; distinguish authoritative Last.fm scrobbles from optional Spotify playback observations; never invent, silently delete, or silently rewrite uncertain records; only allow explicitly scoped, deterministic, backed-up, reversible repairs with audit trail and post-repair verification; require user approval for consequential or ambiguous changes. Revisit and formalize scope, ownership, autonomy levels, health dimensions, audit records and acceptance criteria only after Babel's completion gate and cold-start simulation pass.

## Historical repository-hosted Codex/API experiment (not the current Buddy path)

- Workflow: `.github/workflows/babel-ai-continuation.yml`.
- Instructions: `.github/babel/CONTINUATION_PROMPT.md`.
- Durable worker state: `project/BABEL_AGENT_STATE.md`.
- Proposal branch: `babel/agent-progress`.
- The user has reported adding the OpenAI API key to GitHub repository Actions secrets under the exact name `OPENAI_API_KEY`. Secret values must never be read, printed, copied, or documented.
- The first dispatch run is now verified: run [#42181953313](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42181953313) completed with failure. Preflight passed; Codex failed before prompt execution; validation and publisher were skipped. Do not claim activation.
- The user has now confirmed **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests** is enabled.
- Workflow trigger enhancement: `.github/workflows/babel-ai-continuation.yml` listens for a push to a `babel/dispatch-*` branch when `.github/babel/dispatch.json` changes. On 2026-11-06, ChatGPT successfully created `babel/dispatch-20261106-01` from `main` and committed `.github/babel/dispatch.json` in commit `7c1abce763d293992872699146eb7f13d10f9b87`. This is the first successful ChatGPT-initiated GitHub write intended to dispatch Buddy. The dispatch branch is only a trigger; preflight/agent/validation/publisher continue to use `main` or `babel/agent-progress` as before. Manual dispatch and the six-hour schedule remain available.
- The marker push successfully triggered run [#42181953313](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42181953313) on commit `7c1abce763d293992872699146eb7f13d10f9b87`. Preflight passed. Codex failed before prompt execution because `ubuntu-latest` resolved to Ubuntu 26.04 and the action's `drop-sudo` D-Bus socket restriction failed (`runner is not a member of the sudo group` / `Could not restrict access`). This matches upstream [openai/codex-action issue #188](https://github.com/openai/codex-action/issues/188). Validation and publisher were skipped; no Buddy PR was created. The workflow's Codex agent job is pinned to `ubuntu-24.04` as a workaround, retaining `drop-sudo` and all existing permission boundaries.
- Retry marker `75d3102e80ffe4158214114fa90c5979edda14e6` on `babel/dispatch-20261106-02` triggered [run #42183337573](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42183337573). Preflight passed; the Ubuntu 24.04 Codex job completed `drop-sudo` isolation; Codex then returned `Quota exceeded. Check your plan and billing details.` Validation and publisher were skipped; no patch or PR was created. The runner fix is verified; the remaining blocker is API quota/billing. Do not retry until the user confirms quota is available.
- Continuity rule is now propagated into `AGENTS.md`, `project/DOCUMENTATION_RULES.md`, `docs/BABEL_AGENT.md`, `project/BABEL_AGENT_STATE.md`, the Buddy continuation prompt, the Maintainability & Documentation roadmap/action log, `project/NEXT_WORK.md`, and `project/PROJECT_LOG.md`. Latest supporting commits include `675351e` (worker state) and `7770474` (project log).
- Post-quota verification must confirm the Codex job succeeds, independent validation passes path/deletion checks and full unittest discovery, and the publisher creates or updates the isolated proposal branch/PR. No automatic merge.

## Current repository findings and evidence to reconcile

Read `project/NEXT_WORK.md`, `project/LOOSE_ENDS.md`, `project/PROJECT_LOG.md`, and `project/goals/maintainability-documentation/{ROADMAP.md,README.md,ACTIONS.md}` for the full current audit history and evidence. The following are high-priority carry-forward items from the current handoff; re-check them against current source and live GitHub state before relying on them:

1. Finish source-to-document semantic review of maintained implementation modules, compatibility launchers, test modules, workflows, and technical guides. Prioritize high-risk side effects, credentials, provider access, write boundaries, recovery and evidence semantics.
2. Reconcile all goal roadmaps/action logs, workflow permissions/triggers/publication behavior, open PRs/issues, and the loose-ends register.
3. The Tricky Daily `--force`/same-Eastern-date idempotency discrepancy is corrected and CI-verified: force bypasses the clock gate only. Continue to preserve the same-date completion guard.
4. Preserve the distinction between canonical Last.fm scrobbles and optional Spotify playback-tracker observations. A playlist appearance, recommendation, or saved snapshot is not proof of a play, scrobble, like, or listening.
5. Treat stale snapshots, generated reports, open PR branches, and previous CI runs as historical evidence until freshly checked. Do not merge divergent PR #161 wholesale.
6. Complete a cold-start simulation using only repository documentation and record exact results.

Previously observed test evidence: full unittest discovery passed 478 tests in workflow run #42178656402 on commit `69e72829c6cc9e72837025f8c777b4d846c9ba7b`. This is historical evidence for that commit, not proof that the current HEAD or Buddy workflow has passed. Current mainline Daily curator tests #42270239847 and public security scan #42270239536 both passed on `b278da8f4f81bd8202fda50d6ed457e4ccfcb62e`.

## Required update format

Keep this brief concise and current. Use these headings when updating:

- **Current objective and success criteria**
- **Material decisions and authorization boundaries**
- **Current work / affected files / branch / PR**
- **Findings and verification evidence**
- **Failures, uncertainty, and blockers**
- **Buddy's next documentation/audit task**
- **Next executable action**

For each test or workflow claim, include the exact command or run URL/ID, commit/ref, outcome, and what it does—and does not—prove. Preserve failures and uncertainty. Do not invent timestamps, test outcomes, branch state, or completed work.

## Privacy and security

This is a curated project brief, not a chat dump. Include only SHIT project context needed for continuation. Exclude unrelated personal conversations, personal or sensitive details, private messages, API keys, secret values, tokens, credentials, and unnecessary account information. Refer to credentials by variable/secret name only.


## 2026-12-16 — Autonomous delivery and Spotify compliance mandate

- Owner direction: contained, reversible features may be autonomously implemented and pushed directly to main within each worker's lane; any change that may affect other features/shared processes requires an explicit "Can we do this work?" approval with impact map.
- Owner grants standing authority for all workers to research, design, implement, test and publish repository/code/workflow changes reasonably necessary to achieve Spotify Developer Policy/Terms compliance, including cross-cutting compliance fixes. Separate live provider operations, playlist writes, deployments, credentials and external side effects remain separately authorized.
- Canonical policy: project/CHANGE_AUTHORIZATION_POLICY.md. Updated AGENTS.md, DOCUMENTATION_RULES.md, NEXT_WORK.md, PATCH_NOTES.md, issue #219 and Buddy/Jockey/Boots automation prompts. All three automations remain enabled and their existing daily schedules are unchanged.
- Compliance workspace: project/goals/spotify-policy-compliance/. Initial matrix identifies persistent Spotify snapshots/catalogues, playback-derived analytics, Daily feedback, Library playability observations, playlist-fit analysis, and SHIT's agent/assistant classification as major review areas. Official Spotify policy/terms effective date for existing apps: 2027-01-07.
- Repository is currently public. Maintained source/workflows indicate Spotify-derived snapshots, backups, feedback and linked Library observations are stored in it. No user records were opened. Repository visibility is a cross-cutting decision; issue #219 and PATCH_NOTES ask whether to make it private. No visibility change made.
- Daily current mainline already replaced Last.fm Pro-blocked artist.getSimilar dependency with local genre-weighted discovery and records a verified 60-track rotation; an unintended duplicate same-day rotation was contained by resetting the test trigger to verify-only. Do not repeat the live operation.
- Main at checkpoint: 672e63d69ceb6d941b1d274ceed4cd9b559ea9c4. Documentation read-back passed. CI runs #49790624490 (Daily curator tests) and #49790624304 (public repository security scan) were still in progress at checkpoint.
- No new provider calls, playlist writes, deployments, credential changes, repository visibility changes or data deletions were performed in this session.
