# Current checkpoint — 2026-12-16

The repository's active mainline is being reconciled after the owner moved the dated archive off the active branch. The archive remains strictly read-only. A documentation-contract CI failure on `cd90658237f9dcf4293ed15ada32ca73f17d5fc0` was traced to a same-directory Markdown link in `project/DOCUMENTATION_RULES.md` line 141 incorrectly using a root-prefixed path. The link was corrected in commit `471d31ba0e9a4ef664ab1d13cf8d4bb9a0220c9c` and read back successfully. Follow-up Daily curator tests [#49797691645](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49797691645) and security scan [#49797691619](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/49797691619) were in progress at the time of the checkpoint; no green result is assumed.

Buddy's Dec 16 report-bearing run is pending (last completed run/result was Dec 15). Do not treat the prior handoff or stale branch state as current. After today's Buddy report, continue the maintained-file/workflow and technical-guide semantic audit, reconcile the policy issue and patch-note wording, and complete the repository-only fresh-session simulation. See [ACTIVE_SESSION_BRIEF.md](../../ACTIVE_SESSION_BRIEF.md) and [ACTIONS.md](ACTIONS.md) for exact evidence.

---

## 2026-12-14 — Post-merge continuity and successor reconciliation

Current main is 97613c59523ae1ad13b1182002e49bed4100bf85. Recovery PRs #210, #211 and #212 are merged. PR #209 remains open/draft and Jockey-owned; its head is 4 ahead / 24 behind current main, although recorded PR-head Daily and security checks (#49141991429, #49141991442) passed. Do not edit or merge it.

The live successor audit finds Jockey BLOCKED: latest run 47a7819b-4b1c-832d-9994-120bd4628ea4 completed but latest_result is missing, and its saved prompt still describes merged #212/#210 as active. Boots is BLOCKED fallback: matching run/result f6d1a142-0adc-8321-80c1-34016766f943 completed, but its saved prompt also describes merged PRs as active. Their old branches are respectively 7/24 and 4/24 ahead/behind current main. Environment details are inherited and unavailable. Buddy's current run 01f7a480-efb8-832a-9eb9-bd1b0aff1de0 is in progress; its prior result is not a substitute for this run.

Next Babel work remains the maintained-file/workflow and technical-guide semantic audit, followed by the repository-only fresh-session simulation. CI does not establish live Daily operation.

---

## 2026-12-13 — Buddy autonomy authorized

The owner has authorized Buddy to publish qualifying documentation directly to `main`, without per-change approval. Exact allowlist: Markdown under `docs/`, Markdown under `project/`, and root `AGENTS.md`. All other file types and operational areas remain outside direct-write authority. Buddy must use current file SHAs, small auditable commits, complete read-back, and relevant check verification; it must never bypass branch protection. See the current [Buddy operating guide](../../../docs/BABEL_CHATGPT_BUDDY.md) and [repository policy](../../../AGENTS.md).

# Current status — 2026-12-13

Babel's current-main recovery was merged through PR #211 as `f1017f5427bf8e5f28ed64e2c5f60bef1c580d9b`. The merge includes the Buddy guide, documentation index/workflow catalogue, historical Codex experiment records, maintainability goal artifacts, documentation-contract tests, and current continuity overlays. Legacy PR #205 and all other legacy branches remain preserved.

The broker dependency repair from Boots #210 (`b652218c702113a39e2db6d7943d7eac8ef2a7a5`) and Tricky Daily reliability work from Jockey #212 (`bd7cdba3da9ce09b441195031584ad26b7763d61`) are also merged. All three PRs passed their required exact-head workflows before merge. Post-merge Daily curator tests and public security scan have started on `main`; consult the live Actions results for final conclusions.

The next work is to continue Babel's maintained-file/workflow audit, guide/index/link checks, operational safety-contract audit, and fresh-session simulation. Tricky Daily's live rotation remains a separate operational verification; passing CI does not prove a production playlist update.


---

## 2026-12-10 — Recovered Buddy branch and live successor checkpoint (09:36 Eastern)

> Older roadmap checkpoints below are historical and superseded wherever their branch, automation, PR, or priority state conflicts with this live-evidence overlay.

- **Current main:** `915a84ff80d3d711716a963e25a8e467578727fe`. Active Buddy recovery branch `recovery/buddy-babel-2026-12-09`, PR #205 current head `41edd9a0bb4b20adc1be509b6e7083d6eb75f5cc`, 15 ahead / 0 behind, open/draft. No exact-head workflow runs or combined status checks have yet appeared for this head.
- **Selected task:** restore and reconcile the Buddy guide/index prerequisites and create fresh source-grounded handoff overlays on Buddy's branch. The docs index already contains the exact historical Codex/API phrase, Trio Start here entry, Daily recommendation-memory guide, and 22-workflow catalogue count; it was read back and left unchanged. The Buddy guide now points at the recovered branch/PR #205 and preserves the old #201 branch as historical.
- **Shared merge gate:** #205 and legacy #202 overlap on the Buddy guide, docs index, active-session brief, and loose-ends register. #202 remains 68 ahead / 94 behind on `coordination/trio-readiness-handoffs`; #206 is the fresh protocol PR, 11 ahead / 0 behind. PR #200 also overlaps the handoff files. Do not merge #205/#202 until shared-file reconciliation and merge order are approved.
- **Exact-head CI for #205:** Daily curator tests #48434015022 passed; public repository security scan #48434014962 passed; Mobile Auth Broker Tests #48434014954 failed. This is not a clean exact-head CI set; diagnose and revalidate. #206 Daily #48470824216 and security #48470824211 passed.
- **Successor readiness:** Jockey BLOCKED (enabled but latest matching run/result #033cfef5-9bf8-8331-b179-a3632dca5fe2 completed Nov 27; subsequent daily windows missed; environment unknown; PR #204 8/0; Daily/security pass, broker #48434259421 fails). Boots fallback BLOCKED (enabled but latest matching run/result #183a1311-bac4-832d-b8a7-21afa10020d3 completed Nov 25; subsequent daily windows missed; environment unknown; PR #207 3/0; all exact-head checks action_required). Both saved prompts still match their role/safety contracts. No peer settings or branches were changed.
- **Next:** independent full-diff review of #205; diagnose broker failure; preserve #205 draft; obtain explicit merge order for shared handoffs; re-check exact-head CI after any commit. Babel remains in progress.

---

## 2026-12-04 — Buddy / Trio overlap and successor checkpoint (09:15 Eastern)

- **Main baseline:** `main` at `04c2a078d3db0f5ded71af90f30b868c278e514f`. Buddy PR #201 remains open/draft on `babel/chatgpt-buddy-v2`, head `db52e0293d0b381d81e09e0ed617a480744ebd9d`, **122 ahead / 70 behind**, diverged. The PR has 12 changed paths (11 Markdown and one documentation-contract test).
- **Exact-head CI for #201:** Daily curator tests [#46906752597](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/46906752597) passed; Mobile Auth Broker Tests [#46906752518](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/46906752518) failed in the dependency audit (six findings: two moderate, four high; broker unit/integration steps skipped); public repository security scan [#46906752797](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/46906752797) passed. No current-head Workers preview run was returned in the commit-associated run list. CI needs attention; no manual workflow dispatch or local test is claimed.
- **Shared-file decision:** #201 and #202 still overlap on `docs/BABEL_CHATGPT_BUDDY.md`, `docs/README.md`, `project/ACTIVE_SESSION_BRIEF.md`, and `project/LOOSE_ENDS.md`. On #201, the Buddy guide already contains the v2 branch/PR rules, historical Codex/API quota status, and Buddy → Jockey → Boots → Buddy readiness responsibility/link. Its docs index already includes the Trio Start here entry, Daily recommendation-memory guide, and 22-workflow catalogue count. Those two files were read back and need no content change. The two shared handoff files are **not changed in this batch**: #202 also modifies them, and #200 overlaps them; competing prepended checkpoints and stale historical snapshots need an owner-approved merge/reconciliation plan before a safe edit/merge order can be asserted.
- **PR #202:** open/draft, head `8d4a25e2516d404610fdf6cd9e1e9c55f062b6e0`, **68 ahead / 70 behind**. Its exact-head commit-associated Daily tests #45097778095, broker tests #45097778021, and security scan #45097778028 passed (historical 2026-11-23); its PR description's branch/main counts and related #201 head are stale. Its protocol fallback trigger differs from #201's broader Buddy guide conditions (disabled Jockey and blocked branch/PR also trigger Boots fallback). Buddy did not modify #202 or its branch.
- **Jockey — BLOCKED:** automation `6af1645551a48191900c77833073fdfd` exists but is disabled; daily 11:00 Eastern, next recorded occurrence 2026-12-04 11:00 Eastern. Last run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2` match; completed 2026-11-27, with result created after run start and a non-truncated report. Prompt still assigns Daily priority and Phase 1 read-only fallback. Environment inherited with no details (**unknown**). Branch `engineering/priority`, PR [#200](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/200) open/draft, head `4f0291b8990987ca5bb84bdea06d6d6bad1113fe`, **67 ahead / 64 behind**. Exact-head Daily #44928121273, broker #44928121259, and security #44928121262 passed, but are historical; divergence and disabled state block readiness. Next step: owner-directed branch recovery and re-enablement decision.
- **Boots fallback — BLOCKED:** automation `Automation_2e1357c87e688191829bd2380047f46d` exists but is disabled; daily 16:30 Eastern, next recorded occurrence 2026-12-04 16:30 Eastern. Last run/result `183a1311-bac4-832d-b8a7-21afa10020d3` match; completed 2026-11-25 and result was created after run start, but the result is truncated. Prompt still assigns general engineering outside Jockey/Babel and Phase 1 read-only Buddy fallback. Environment inherited with no details (**unknown**). Branch `engineering/general` is **14 ahead / 141 behind**, diverged; no matching open PR was found. On head `a58e6b7d953428adf9932499a79234fc2ed06150`, Daily #42578252673 and security #42578252818 failed; broker #42578252704 passed. Next step: owner-approved branch recovery and fresh reviewable PR/check baseline before re-enablement.
- **Merge gate:** PR #201 and #202 must not be merged until the four shared files and merge order are reconciled, including #200's handoff overlap and wider shared-path dependencies. Neither branch is being rebased or force-pushed; no worker task, prompt, schedule, environment, branch, or PR was changed.
- **Next:** keep #201 draft; obtain an owner-approved reconciliation/merge order; align fallback wording on #202's branch under its owner; then refresh the two shared handoff files and run/check the resulting exact-head CI. Continue Babel acceptance work; it remains in progress.

---

# Maintainability & Documentation — Roadmap

## 2026-12-02 — Current Buddy / successor / shared-PR checkpoint (09:39 Eastern)

- **Source baseline:** main `9988063ef4be2a791c72194e7b00d3a5535ba9ab`. Buddy PR #201 is open/draft on `babel/chatgpt-buddy-v2`, audit-start head `d1d47aa401deec29742dcdd96400fc904d590912`, 121 ahead / 66 behind, 12 files, diverged.
- **Selected task:** reconcile the Buddy-owned side of the four-file #201/#202 overlap and refresh the live successor handoff. The Buddy guide and docs index already preserve the v2 branch/PR policy, historical Codex/API status, Trio responsibility/link, Daily recommendation-memory entry, and 22-workflow count; they were re-read and left unchanged. Mainline contains 22 workflow YAML files. The Buddy-owned active-session and loose-ends files are refreshed in this batch.
- **Pre-update exact-head CI:** on `d1d47aa401deec29742dcdd96400fc904d590912`, Daily #46669219083, broker #46669219208, security #46669219093, and Cloudflare Workers Builds preview #142720032168 passed; `commit-lockfile` was skipped. These checks do not transfer to the new commit.
- **Successor readiness:** Jockey is BLOCKED (automation disabled; run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2`; PR #200 67/60, exact-head checks passed November 21 but are historical). Boots fallback is BLOCKED (automation disabled; matching but truncated run/result `183a1311-bac4-832d-b8a7-21afa10020d3`; branch 14/137, no PR, Daily/security/Workers Builds failed). Both environments unknown; no configuration or branch was changed.
- **Shared-file gate:** #201/#202 share the Buddy guide, docs index, active-session brief, and loose-ends register. The #201 guide/index already satisfy the requested content. #202's handoff snapshots remain dated November 23 and its PR description still says #201 lacks Trio additions. Its protocol fallback trigger omits disabled-task and blocked-branch/PR conditions present in the #201 guide. PR #200 also overlaps both handoffs; #200/#203 overlap Daily ROADMAP/ACTIONS. Wider path overlaps remain open.
- **Priority conflict:** mainline NEXT_WORK/top of goals README still say authentication is the sole focused priority; a later goals-index section says Babel plus authentication proceed in parallel; Jockey's live prompt and PR #200 assign Tricky Daily. Do not infer a priority change from unmerged #202.
- **Next:** read back all four changed files, refresh PR #201's complete changed-file list and description, verify exact-head CI on the new commit, and keep #201 draft. Obtain an owner-approved merge order and keep Jockey/Boots blocked pending owner-directed recovery. Babel remains in progress.

> The 2026-12-01 09:34 checkpoint below is retained as history and superseded by this 2026-12-02 checkpoint.

## 2026-12-01 — Post-publication Buddy checkpoint (09:34 Eastern)

- **Buddy PR:** #201 remains open/draft on `babel/chatgpt-buddy-v2` at verified head `a62faf091968bf46fc7b8713706dc565551f33cf`, 120 ahead / 62 behind current main `07acf9087d48f40d9d8ab66a742752494f0b66fc`, 12 files, diverged. The PR description and full file list were refreshed/read back.
- **Exact-head CI:** Daily #46668326734, Mobile Auth Broker Tests #46668326531, security #46668326619, and Cloudflare Workers Builds preview all passed on the exact `a62faf` head; `commit-lockfile` was skipped. This follow-up checkpoint commit creates a new head and requires fresh exact-head CI.
- **Successor readiness:** Jockey remains BLOCKED (disabled automation; run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2`; PR #200 67/56, historical exact-head CI pass). Boots remains BLOCKED (disabled automation; truncated matching run/result `183a1311-bac4-832d-b8a7-21afa10020d3`; branch 14/133, no PR, Daily/security/Workers Builds fail). Both environments unknown; no configuration or branch changes were made.
- **Merge gate:** #201/#202 still share four documentation files; #202's handoff snapshots/PR description remain stale and its fallback-trigger wording is narrower than #201's guide. PR #200 overlaps both handoffs; #200/#203 overlap Daily ROADMAP/ACTIONS. Do not merge #201/#202 until shared files and order are reconciled; keep all affected PRs draft.
- **Next:** verify CI on this follow-up checkpoint, then keep #201 draft and obtain owner-approved merge/recovery decisions. Babel remains incomplete.

> The 09:25 checkpoint below is retained as history and superseded for post-publication Buddy head/CI by this 09:34 checkpoint.

## Superseded checkpoint — 2026-12-01 — Successor readiness and shared-handoff state refreshed (09:25 Eastern)

- **Repository baseline:** current main `07acf9087d48f40d9d8ab66a742752494f0b66fc`. Buddy PR #201 is open/draft on `babel/chatgpt-buddy-v2` at `9422c56de3d8489c427432ce5e3d65f4ddf97bc7`, 119 ahead / 62 behind, 12 changed files; compare status is diverged.
- **Buddy daily gate:** automation `6aed3a70baf88191ab1dbfaa8f7dba91` is enabled, daily 09:00 Eastern. Current run `763f0fe7-fa04-832b-b0d5-0dfabbe8a1c4` was in progress at 09:25:24.953 Eastern; latest result `735aba19-a87c-8320-b25d-e56b6d3211a8` is from November 29 and does not match. No completed report-bearing result for December 1 was available. Environment unknown.
- **Successor readiness:** Jockey is BLOCKED (automation `6af1645551a48191900c77833073fdfd` disabled; matching run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2`; PR #200 67/56 with exact-head tests, broker, security, and Workers Builds preview passing on November 21). Boots fallback is BLOCKED (automation `Automation_2e1357c87e688191829bd2380047f46d` disabled; matching but truncated run/result `183a1311-bac4-832d-b8a7-21afa10020d3`; branch 14/133, no PR, Daily/security/Workers Builds failed while broker passed). Both environments unknown; Phase 2 remains unauthorized.
- **Buddy pre-update exact-head CI:** Daily #46278947897, Mobile Auth Broker Tests #46278947919, security #46278947905, and Cloudflare Workers Builds preview all passed on `9422c56de3d8489c427432ce5e3d65f4ddf97bc7`; `commit-lockfile` was skipped. These checks do not transfer to the next commit.
- **Four-file gate:** #201/#202 overlap on `docs/BABEL_CHATGPT_BUDDY.md`, `docs/README.md`, `project/ACTIVE_SESSION_BRIEF.md`, and `project/LOOSE_ENDS.md`. The Buddy guide/index already satisfy the v2 policy, historical Codex/API status, Trio handoff, Daily-memory, and 22-workflow requirements. #202's handoff snapshots remain dated November 23; its PR description still claims #201 lacks Trio additions. #200 also overlaps both handoff files. The #202 protocol's Boots-fallback trigger is narrower than #201's guide (failed/incomplete/missing/late versus also disabled/blocked branch/PR); align on #202's branch before merge.
- **Additional merge dependencies:** #186/#176 share docs index/workflow and both handoff files; #161 shares docs index/workflow, loose ends, Maintainability and Tricky Daily goal files; #121/#120 share loose ends. #200/#203 overlap the Tricky Daily ROADMAP/ACTIONS pair. The current #161 file list does not include `tests/test_documentation_contract.py`.
- **Workspace/index evidence:** main has 14 goal directories; the documentation-contract test in the Buddy branch requires ROADMAP/README/ACTIONS in every goal. #202 adds a 15th Trio workspace. Main has 22 workflow YAML files and the catalogue lists 22. The #201 README count of 14 remains accurate against main until #202 is approved and merged.
- **Cross-project priority conflict:** mainline NEXT_WORK and the top of goals README still call authentication the sole focused priority, while a later goals-index section says Babel remains active with authentication in parallel and the live Jockey prompt/PR #200 assign Tricky Daily. PR #202's proposed handoff remains unmerged; no priority change is inferred.
- **Next:** keep #201 draft; refresh its PR description and exact-head CI after this batch; obtain owner-approved merge order across #201/#202/#200 and wider path-sharing PRs. Keep Jockey/Boots blocked pending owner-directed recovery. Continue Babel semantic/safety audits and fresh-session simulation; Babel remains incomplete.

> The November 29 checkpoint below is retained as history and superseded for current worker, branch, PR, and CI status by this December 1 audit.

## Superseded checkpoint — 2026-11-29 — Shared-handoff and successor evidence refreshed (10:18 Eastern)

- **Current main:** b1c8b7cdd2d99ee9255cd35612979c0499b66593. Buddy PR #201 is open/draft on babel/chatgpt-buddy-v2 at audit-start head a53aa0631f34f3a7168cd9916a4461cff46850a2, 118 ahead / 52 behind, 12 changed files; compare is diverged.
- **Pre-update exact-head CI:** Daily curator tests #46275860016, Mobile Auth Broker Tests #46275859674, public security scan #46275859693, and Workers Builds preview 141387113623 all passed on a53aa0631f34f3a7168cd9916a4461cff46850a2; commit-lockfile was skipped. This documentation batch advances the Buddy branch, so those checks do not transfer to its new head.
- **Buddy daily gate:** automation 6aed3a70baf88191ab1dbfaa8f7dba91 is enabled, daily 09:00 Eastern. Run 735aba19-a87c-8320-b25d-e56b6d3211a8 was in_progress, scheduled 09:00 and started 10:18:14.242 Eastern; latest result 2f7e6607-213c-832e-b018-449250e32d2c is from November 28 and does not match. Environment unknown.
- **Successor readiness:** Jockey is BLOCKED (automation 6af1645551a48191900c77833073fdfd disabled; matching run/result 033cfef5-9bf8-8331-b179-a3632dca5fe2; PR #200 67/46 with historical exact-head checks passing). Boots fallback is BLOCKED (automation Automation_2e1357c87e688191829bd2380047f46d disabled; matching but truncated run/result 183a1311-bac4-832d-b8a7-21afa10020d3; branch 14/123, no PR, Daily/security/Workers Builds failed). Both environments unknown; Phase 2 remains unauthorized.
- **Four-file gate:** #201/#202 overlap on docs/BABEL_CHATGPT_BUDDY.md, docs/README.md, project/ACTIVE_SESSION_BRIEF.md, and project/LOOSE_ENDS.md. #201's guide/index already satisfy the Buddy v2, historical Codex/API, Trio, Daily-memory, and 22-workflow requirements; the protocol is on #202's branch, not main. #202's handoff snapshots are dated November 23 and its PR description still falsely says #201 lacks Trio additions. #200 also overlaps both handoff files. The #202 protocol's Boots-fallback trigger is narrower than #201's guide (failed/incomplete/missing/late versus also disabled/blocked branch/PR); align on #202's branch before merge.
- **Additional merge dependencies:** #186/#176 share docs README/WORKFLOWS and both handoff files; #161 shares docs README/WORKFLOWS/LOOSE_ENDS plus this goal's README/ROADMAP/ACTIONS and Tricky Daily ROADMAP/ACTIONS; #121/#120 share LOOSE_ENDS. The current #161 changed-file list does not include tests/test_documentation_contract.py; the prior 09:34 claim that it did is superseded. #200/#203 overlap the Tricky Daily ROADMAP/ACTIONS.
- **Cross-project priority conflict:** mainline NEXT_WORK and the top of goals README still call authentication the sole focused priority, while a later goals-index section says Babel remains active with authentication in parallel and the live Jockey prompt/PR #200 assign Tricky Daily. PR #202's proposed handoff remains unmerged; no priority change is inferred.
- **Workspace/index checks:** main has 14 goal directories and each has ROADMAP/README/ACTIONS. The #202 branch adds a 15th Trio workspace; the #201 README count of 14 remains accurate until an approved #202 merge. Main has 22 workflow YAML files and docs/WORKFLOWS.md catalogs 22; #201's docs index preserves the Daily recommendation-memory and Trio entries but lacks the Codespaces/Mobile Cloud guide entries on #186/#176.
- **Next:** keep #201 draft; refresh its PR description and exact-head CI after this batch; obtain owner-approved merge order across #201/#202/#200 and wider path-sharing PRs. Keep Jockey/Boots blocked pending owner-directed recovery. Continue Babel semantic/safety audits and fresh-session simulation; Babel remains incomplete.

> The 09:34 checkpoint below is retained as history and superseded for current worker, branch, and CI status by this 10:18 audit.

## Superseded checkpoint — 2026-11-29 (09:34 Eastern)

- **Current main:** `b1c8b7cdd2d99ee9255cd35612979c0499b66593`. Buddy PR #201 is open/draft on `babel/chatgpt-buddy-v2`, audit-start head `a7d11fa8e310d0fa89c873a03817cdc5ba6c79b7`, 113 ahead / 52 behind, 12 changed files. Compare status is diverged despite GitHub reporting mergeable=true.
- **Exact-head CI at audit start:** Daily #46273283729, broker #46273283737, security #46273283713, and the Cloudflare Workers Builds preview all passed on `a7d11fa8e310d0fa89c873a03817cdc5ba6c79b7`; `commit-lockfile` was skipped. This is a preview, not a production deployment. The current documentation commit requires its own exact-head checks.
- **Successor readiness:** Jockey is BLOCKED (automation disabled; matching run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2`; PR #200 67/46 with historical exact-head checks passing). Boots fallback is BLOCKED (automation disabled; matching but truncated run/result `183a1311-bac4-832d-b8a7-21afa10020d3`; branch 14/123, no PR, Daily/security/Workers Builds failed). All worker environment statuses are unknown. Phase 2 cross-repair remains disabled.
- **Shared-file state:** #201's Buddy guide and docs index already preserve the v2 policy, historical Codex/API status, Trio handoff, Daily recommendation-memory entry, and 22-workflow count; the two Buddy-owned handoff files are refreshed in this batch. #202's handoff snapshots remain dated November 23, and its PR-description claim that #201 lacks Trio additions is stale. PR #200 overlaps both handoff files. The protocol remains on #202's branch, not main.
- **Fallback-trigger discrepancy:** #202's protocol/guide explicitly name failed, incomplete, missing, or late runs for the Boots fallback; #201's Buddy guide additionally names a disabled Jockey task or blocked branch/PR. Align the canonical protocol and guide on #202's branch before merge; Buddy did not edit it.
- **Additional merge dependencies:** main has 14 goal workspaces, each with ROADMAP/README/ACTIONS; PR #202 adds a 15th Trio workspace, so the #201 Maintainability README's count of 14 needs refresh after #202 reaches main. PR #200 and #203 overlap on the Tricky Daily ROADMAP/ACTIONS pair. Mainline NEXT_WORK/goals-index priority statements also conflict with the live Jockey Daily assignment.
- **Broader path-overlap inventory:** #186 and #176 also change `docs/README.md`, `project/ACTIVE_SESSION_BRIEF.md`, and `project/LOOSE_ENDS.md`; #161 overlaps those index/handoff paths plus this goal's ROADMAP/ACTIONS and Tricky Daily ROADMAP/ACTIONS; #121 and #120 also change LOOSE_ENDS. #176 is open/non-draft; the others are open/draft. Their branches are divergent and their available exact-head checks are stale or failed. Reconcile all path-sharing PRs before merging these records; no other branch/PR was modified.
- **Index/test conflicts:** #186 and #176 also overlap `docs/WORKFLOWS.md`; #161 overlaps `docs/WORKFLOWS.md`, this goal's README, and `tests/test_documentation_contract.py`. #186's docs README says 21 workflows while its catalogue has 22 rows; #176's README/catalogue say 21; #161's README/catalogue say 17 and omit the Daily-memory/Trio entries. #201's index has 22 and preserves Daily-memory/Trio but does not yet include Codespaces or Mobile Cloud guide entries present on #186/#176. Reconcile all of these before integration; do not modify those PRs.
- **Next:** keep #201 draft; obtain an owner-approved merge order across #201/#202/#200 and resolve the #200/#203 Daily roadmap overlap before any merge. Keep Jockey and Boots blocked pending owner-directed recovery. Continue Babel semantic/safety audits and the fresh-session simulation; Babel remains in progress.

> The preceding 09:24 checkpoint is retained below as history and superseded for current branch, automation, and CI status by this 09:34 audit.


## Superseded checkpoint — 2026-11-29 (09:24 Eastern)

- The preceding Buddy-owned handoff batch committed as `b75abf9047f1a404728ff353570cf6fd297dca0d` on `babel/chatgpt-buddy-v2`; PR #201 remained open/draft, 112 ahead / 52 behind current main `b1c8b7cdd2d99ee9255cd35612979c0499b66593`, with 12 changed files. Compare status is diverged despite GitHub reporting mergeable=true.
- Exact-head CI on `b75abf9047f1a404728ff353570cf6fd297dca0d` completed successfully: Daily curator tests #46272550302; Mobile Auth Broker Tests #46272550300; public repository security scan #46272550301; Cloudflare Workers Builds preview check success. `commit-lockfile` was skipped. This is a non-production preview, not a deployment.
- Jockey remains BLOCKED (automation disabled; last run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2`; PR #200 67/46, historical exact-head checks pass). Boots fallback remains BLOCKED (automation disabled; last run/result `183a1311-bac4-832d-b8a7-21afa10020d3` truncated; branch 14/123, no PR, Daily/security/Workers Builds fail).
- The four #201/#202 shared files remain reconciled on the Buddy branch: guide/index content is already correct; the active-session/loose-ends snapshots now reflect live November 29 evidence. PR #202's handoff snapshots and its claim that #201 lacks the Trio additions remain stale. PR #200 still overlaps both handoff files. The merge gate remains unchanged.
- **Next:** keep PR #201 draft; obtain owner-approved merge order across #201/#202/#200; do not merge until all shared files and #200's overlap are reconciled; continue the remaining Babel semantic and cold-start acceptance work.

> The 09:07 audit-start checkpoint below is retained as history and superseded for current Buddy head/CI by this 09:24 post-publication verification.

## 2026-11-29 — Current verified shared-handoff and successor checkpoint (09:07 Eastern)

- **Current main:** `b1c8b7cdd2d99ee9255cd35612979c0499b66593`. PR #201 remains open/draft on `babel/chatgpt-buddy-v2`; audit-start head `848724f47333afea460845620b8485d4f87bb901`, 111 ahead / 52 behind, 12 changed files. The compare is diverged despite GitHub reporting mergeable=true. This batch advances the branch; re-fetch its final head and exact-head CI before treating checks as current.
- **Buddy daily gate:** automation `6aed3a70baf88191ab1dbfaa8f7dba91` is enabled. Current run `735aba19-a87c-8320-b25d-e56b6d3211a8` is in progress; latest result `2f7e6607-213c-832e-b018-449250e32d2c` is from November 28 and does not match. Buddy is pending today at audit time. Environment unknown.
- **Jockey — BLOCKED:** automation `6af1645551a48191900c77833073fdfd` is disabled; daily 11:00 Eastern. Last run/result `033cfef5-9bf8-8331-b179-a3632dca5fe2` match and completed with no repository changes because the branch was divergent. PR #200 is open/draft at `4f0291b8990987ca5bb84bdea06d6d6bad1113fe`, 67/46, 14 files; exact-head Daily, broker, security, and Workers Builds checks passed November 21. Environment unknown. Owner review and an approved branch-recovery/re-enablement decision are required.
- **Boots fallback — BLOCKED:** automation `Automation_2e1357c87e688191829bd2380047f46d` is disabled; daily 16:30 Eastern. Last run/result `183a1311-bac4-832d-b8a7-21afa10020d3` match, but the completed result is truncated and its available excerpt reports a safe stop on the divergent branch. `engineering/general` is 14/123 with no PR; exact-head Daily/security/Workers Builds failed while broker tests passed. Environment unknown. Owner-approved recovery and a fresh PR/check baseline are required before re-enablement.
- **Shared-file gate:** #201/#202 overlap on the Buddy guide, docs index, active-session brief, and loose-ends register. The guide/index content on both branches already preserves the v2 Buddy policy, historical Codex/API status, Trio handoff, Daily recommendation-memory guide, and 22-workflow count. The protocol is on #202's branch but absent from main. PR #202's handoff snapshots and its claim that #201 lacks the Trio additions are stale. PR #200 also overlaps both handoff files.
- **Cross-project priority conflict:** mainline NEXT_WORK and the top of the goals index say authentication is the sole priority, while a later goals-index section says Babel remains active with authentication in parallel and the live Jockey prompt/PR #200 assign Tricky Daily. PR #202's proposed handoff changes are unmerged; do not infer a priority change.
- **Next:** keep #201 draft; obtain an owner-approved merge order across #201/#202/#200 before any merge; keep Jockey and Boots blocked pending owner decisions; then continue the maintained-file/technical-guide semantic audit, safety-contract audit, and fresh-session simulation.

> The 2026-11-28 checkpoint below is retained as history and superseded for current worker, branch, PR, and CI status by this 2026-11-29 checkpoint.

---


## 2026-11-28 — Current shared-handoff and successor checkpoint (09:24 Eastern)

- **Current main:** `ce0f634673832b84eeb2263aea33b93ea9b49d81`. PR #201 is open/draft on `babel/chatgpt-buddy-v2`, pre-update head `9858e0e1076352263462eb036d2e773fa6f0f47f`, 107 ahead / 46 behind, 12 changed files. The compare is diverged even though GitHub reports mergeable=true.
- **Buddy daily gate:** automation 6aed3a70baf88191ab1dbfaa8f7dba91 is enabled. Current run 2f7e6607-213c-832e-b018-449250e32d2c is in_progress, scheduled for November 28 at 09:00 and started at 09:24:17 Eastern. Latest result 0d06f2cf-c66c-8328-bb52-ba6067422c9d is from November 27 and does not match. Environment unknown.
- **Jockey — BLOCKED:** automation 6af1645551a48191900c77833073fdfd is disabled; daily 11:00 Eastern, next recorded time November 28 at 11:00. Last run/result 033cfef5-9bf8-8331-b179-a3632dca5fe2 match and completed; the result is non-truncated and reports no repository changes because the branch was divergent. PR #200 is open/draft at 4f0291b8990987ca5bb84bdea06d6d6bad1113fe, 67/40, 14 files; exact-head Daily, broker, security, and Workers Builds checks passed on November 21. Environment unknown. Owner review and an approved branch-recovery/re-enablement decision are required.
- **Boots fallback — BLOCKED:** automation Automation_2e1357c87e688191829bd2380047f46d is disabled; daily 16:30 Eastern, next recorded time November 28 at 16:30. Last run/result 183a1311-bac4-832d-b8a7-21afa10020d3 match; the completed result is truncated and its available excerpt reports a safe stop on the divergent branch and task disablement. engineering/general head a58e6b7d953428adf9932499a79234fc2ed06150 is 14/117, with no PR; its exact-head Daily, security, and Workers Builds checks fail while broker tests pass. Environment unknown.
- **Shared PRs:** #201/#202 overlap on the Buddy guide, docs index, active-session brief, and loose-ends register. The guide and index on both branches already preserve the v2 rules, Codex/API history, Trio handoff, Daily recommendation-memory entry, and 22-workflow count. #202's handoff snapshots remain dated November 23; its PR description's claim that #201 lacks the Trio additions is contradicted by #201's live files. PR #200 additionally overlaps both handoff files. The protocol is absent from main, so #201's direct branch URL remains necessary.
- **Exact-head evidence:** #201 Daily #46024355754, broker #46024355411, security #46024355617, and Workers Builds 140592338134 passed on pre-update head `9858e0e1076352263462eb036d2e773fa6f0f47f`. #202 Daily #45097778095, broker #45097778021, security #45097778028, and Workers Builds 137441608988 passed on head 8d4a25e. #200 Daily #44928121273, broker #44928121259, security #44928121262, and Workers Builds 136918835209 passed on head 4f0291b. Boots Daily #42578252673, security #42578252818, and Workers Builds 129030859800 failed; broker test #42578252704 passed. All checks are attached to the stated heads; the PR #201 batch requires fresh exact-head CI.
- **Cross-project handoff:** mainline NEXT_WORK and the top of goals README still say authentication is the sole focused priority, while the live Jockey prompt/PR #200 assign Tricky Daily. The later goals-index section says Babel remains active and authentication proceeds in parallel. PR #202's proposed handoff changes remain unmerged.
- **Merge gate:** do not merge #201 or #202 until all four shared files and their merge order are reconciled. Any sequence must also account for #200's overlap on both handoff files. The suggested #202-first order is not authorization. Keep #201/#202/#200 draft.
- **Next:** verify the final post-batch #201 head, complete changed-file list, and exact-head CI; obtain an owner-approved merge order; then continue maintained-file/guide semantic audit, all-goal review, operational safety-contract audit, and fresh-session simulation. No complete runtime Trio cycle is verified; Phase 2 cross-repair remains unauthorized.

---

> The 2026-11-27 checkpoint and earlier live-status snapshots below are retained as history and superseded for current worker, branch, PR, and CI status by this 2026-11-28 checkpoint.

## 2026-11-27 — Successor readiness and shared-PR checkpoint (10:07 Eastern)

- **Current main:** 43038585488960107d348a5167062d0cad34e11f. Buddy PR #201 remains open/draft on babel/chatgpt-buddy-v2 at pre-update head 0467ab8972acad3facf1901daf5b0edec25ce250, 101 ahead / 40 behind, 12 changed files. GitHub reports mergeable=true, but the compare is diverged.
- **Buddy daily gate:** automation 6aed3a70baf88191ab1dbfaa8f7dba91 is enabled; run 0d06f2cf-c66c-8328-bb52-ba6067422c9d was in_progress at 10:07:55 Eastern. Latest completed result ddd00db7-bf40-8322-ad5a-947d8a3a4816 is from November 26 and does not match. No completed November 27 report was visible at audit time. Environment unknown.
- **Jockey — BLOCKED:** automation 6af1645551a48191900c77833073fdfd is enabled, daily 11:00 Eastern, next run November 27 at 11:00. Last run/result 7d3aa94e-0b30-832b-82f4-e42858841f23 match and completed on November 26; its non-truncated report says no changes were made because the persistent branch was divergent. PR #200 head 4f0291b8990987ca5bb84bdea06d6d6bad1113fe is 67/34, open/draft, 14 files. Existing exact-head Daily #44928121273, broker #44928121259, and security #44928121262 passed on November 21; the branch remains diverged and 34 behind. Environment unknown. Owner review and approved branch-reconciliation/re-enablement decision required.
- **Boots fallback — BLOCKED:** automation Automation_2e1357c87e688191829bd2380047f46d is disabled; next recorded time November 27 at 16:30 while disabled. Last run/result 183a1311-bac4-832d-b8a7-21afa10020d3 match; the completed report is truncated and its available excerpt reports a safe stop on the divergent branch. engineering/general head a58e6b7d953428adf9932499a79234fc2ed06150 is 14/111, has no PR, and its Daily/security checks fail while broker passes. Environment unknown.
- **Shared PRs:** #201/#202 overlap on the Buddy guide, docs index, active-session brief, and loose-ends register. #200 additionally overlaps the two handoff files. #202's handoff snapshots are dated November 23 and its PR description's claim that #201 lacks the Trio additions is contradicted by the current #201 guide/index. The protocol remains absent from main; #201's direct branch URL is therefore still necessary.
- **Exact-head evidence:** #201 Daily #45844831517, broker #45844831502, security #45844831967 all passed on pre-update head 0467ab8. #202 broker #45097778021, Daily #45097778095, security #45097778028 passed on head 8d4a25e. #200 broker #44928121259, Daily #44928121273, security #44928121262 passed on head 4f0291b. Boots Daily #42578252673/security #42578252818 failed and broker #42578252704 passed. These checks are attached to the stated heads; the branch comparisons remain diverged.
- **Cross-project handoff:** mainline NEXT_WORK and the top of goals README still say authentication is the sole focused priority, while the live Jockey prompt/PR #200 assign Tricky Daily. PR #202's proposed handoff changes remain unmerged.
- **Merge gate:** do not merge #201 or #202 until all four shared files and the merge order are reconciled. Any sequence must also account for #200's two-file overlap. The suggested #202-first sequence is not authorization. Keep #201/#202/#200 draft.
- **Next:** verify the final post-batch #201 head, changed-file list, and exact-head CI; obtain an owner-approved merge order; then continue the maintained-file/guide semantic audit, all-goal review, operational safety-contract audit, and fresh-session simulation. No complete runtime Trio cycle is verified; Phase 2 cross-repair remains unauthorized.

---

> The 2026-11-26 checkpoint and earlier live-status snapshots below are retained as history and superseded for current worker, branch, PR, and CI status by this 2026-11-27 checkpoint.


## 2026-11-26 — Refreshed shared handoff and successor evidence (09:54 Eastern)

- **Current main:** 015e75e07df7667750760ce5e8b557e3eee16bc3. At audit start, Buddy PR #201 was open/draft on babel/chatgpt-buddy-v2 at 2ad67a7b027cfcc7fbe8d571ce9b5df8ea911a3d, 95 ahead / 34 behind, 12 changed files, GitHub mergeable=false. The handoff refresh below advances that branch; its final head and exact-head checks must be re-fetched.
- **Buddy:** automation 6aed3a70baf88191ab1dbfaa8f7dba91 is enabled. Current run ddd00db7-bf40-8322-ad5a-947d8a3a4816 was in_progress at 09:54 Eastern; latest result 24a0e222-8970-8330-83d8-3a407f7821cb is from November 25 and does not match. No completed report for November 26 was visible. Environment unknown.
- **Jockey — BLOCKED:** automation 6af1645551a48191900c77833073fdfd is currently enabled (daily 11:00 Eastern; next run Nov 26 at 11:00), but its last completed run/result ae49786b-46e0-8321-949d-9f139020df47 is from Nov 21; the Nov 22–25 windows were missed. Its full report discloses two accidental direct-to-main writes followed by a safe stop. PR #200 is open/draft, head 4f0291b8990987ca5bb84bdea06d6d6bad1113fe, 67/28, 14 files, mergeable=false; exact-head broker #44928121259, Daily #44928121273, and security #44928121262 passed. Environment unknown. Owner review and an approved branch-reconciliation/re-enablement decision are required.
- **Boots fallback — BLOCKED:** automation Automation_2e1357c87e688191829bd2380047f46d is disabled (daily 16:30 Eastern; next recorded Nov 26 at 16:30). Last run/result 183a1311-bac4-832d-b8a7-21afa10020d3 match; the completed report is truncated and its available excerpt says the worker stopped on a divergent branch and disabled itself. Branch engineering/general head a58e6b7d953428adf9932499a79234fc2ed06150 is 14/105 with no PR; Daily #42578252673 and security #42578252818 failed, broker #42578252704 passed. Environment unknown. Owner-approved recovery and a fresh PR/check baseline are required before re-enablement.
- **Shared-file audit:** #201 and #202 overlap on the Buddy guide, docs index, active-session brief, and loose-ends register. Both guide/index versions already preserve the Buddy v2 rules, historical Codex/API status, Trio handoff, Daily recommendation-memory entry, and 22-workflow count; the current .github/workflows directory contains 22 YAML files. #201's guide has the more complete fallback/read-only wording and its temporary protocol URL correctly targets #202's branch because the protocol file is not on main. The two Buddy-owned handoff files were refreshed and read back; the guide/index were read and left unchanged because their requirements already pass. #202's handoff snapshots remain dated Nov 23; its PR description's claim that #201 lacks the Trio additions is stale. PR #200 also overlaps both handoff files.
- **Exact-head checks at audit start:** #201 Daily #45636185404, broker #45636185408, and security #45636185405 passed on the pre-update head. #202 broker #45097778021, Daily #45097778095, and security #45097778028 passed on its current head. #200 broker #44928121259, Daily #44928121273, and security #44928121262 passed on its current head. Boots' exact-head Daily/security checks failed and broker passed. The new Buddy commits require fresh exact-head CI; do not transfer the pre-update passes.
- **Cross-project handoff:** mainline NEXT_WORK still says authentication is the sole focused priority, while the live Jockey prompt/PR #200 assign Tricky Daily. The goals index has conflicting top and later priority statements. PR #202 proposes handoff/log updates, but they remain unmerged; Buddy did not edit its branch.
- **Merge gate:** do not merge #201 or #202 until all four shared files and the merge order are reconciled. Any sequence must also account for #200's overlap on both handoff files. The suggested #202-first order is not authorization. Keep #201/#202/#200 draft.
- **Next:** verify the post-batch #201 head, complete changed-file list, and exact-head CI; obtain an owner-approved merge order across #201/#202/#200; then continue maintained-file/guide semantic coverage, all-goal review, operational safety-contract audit, and the fresh-session simulation. No complete runtime Trio cycle is verified; Phase 2 cross-repair remains unauthorized.

---

> The 2026-11-25 checkpoint and older live-status snapshots below are retained as history and are superseded by this 2026-11-26 overlay.

## 2026-11-25 — Refreshed Buddy handoff and successor-readiness evidence (09:23 Eastern)

- **Current main:** `98d5a4b1c1e9906073ba23b1e16979e1c4a23316`. The live branch comparison is 90 ahead / 28 behind for Buddy PR #201.
- **Buddy daily gate:** automation `6aed3a70baf88191ab1dbfaa8f7dba91` is enabled. Current run `24a0e222-8970-8330-83d8-3a407f7821cb` is `in_progress`; latest result `bbd06c35-1e78-832a-9d0f-ab71ba014848` is from Nov 24 and does not match. Buddy is pending today; environment unknown.
- **Jockey — BLOCKED:** automation `6af1645551a48191900c77833073fdfd` is disabled. Last run/result `ae49786b-46e0-8321-949d-9f139020df47` match and the non-truncated report discloses two accidental direct-to-main writes. PR #200 head `4f0291b8990987ca5bb84bdea06d6d6bad1113fe` is 67/22; exact-head Daily #44928121273, broker #44928121259, and security #44928121262 passed. Environment unknown.
- **Boots fallback — BLOCKED:** automation `Automation_2e1357c87e688191829bd2380047f46d` is disabled. Last run/result `a030ee14-e434-832d-a8cc-b462d8e88ed7` match but the result is truncated. `engineering/general` head `a58e6b7d953428adf9932499a79234fc2ed06150` is 14/99 with no PR; Daily/security failed, broker passed. Environment unknown.
- **Other PRs:** Buddy #201 head `b89b83e247de8755fe9741515fa49237c4d1787f`, 90/28, 12 files; exact-head Daily #45418023021, broker #45418022424, security #45418023057 passed. Trio #202 head `8d4a25e2516d404610fdf6cd9e1e9c55f062b6e0`, 68/28, 12 files; exact-head broker #45097778021, Daily #45097778095, security #45097778028 passed. Both remain open/draft and diverged. #201's complete changed-file list remains 12 paths (11 Markdown and one documentation-contract test).
- **Shared-file finding:** both live #201/#202 versions of the Buddy guide and docs index already contain the required v2 branch rules, historical Codex/API status, Trio handoff, Daily recommendation-memory entry, and 22-workflow count. #201's fallback detail is more complete. The #202 active-session/loose-ends snapshots are stale; #200 also overlaps both. The Trio Protocol remains only on #202's branch. #202's PR description incorrectly says #201 lacks the Trio additions; current #201 source contradicts that claim.
- **Cross-project continuity gap:** mainline NEXT_WORK still calls authentication the sole focused engineering priority, while the live Jockey prompt/PR #200 assign Daily; the goals index has contradictory top/later priority statements. PR #202 proposes handoff/log updates but remains unmerged.
- **Merge gate:** no owner-approved merge order exists. Do not merge #201/#202 until the four shared files are reconciled; include PR #200's two-file overlap. #202-first is a proposal, not authorization.
- **Completed in this batch:** refreshed the Buddy-owned active-session brief and loose-ends register, updated this roadmap/action log, and re-read the guide/index without changing them because they already satisfy the requested requirements on Buddy's branch. No other worker's branch/PR or task was modified.
- **Pre-change exact-head CI:** #201 Daily #45418023021, broker #45418022424, and security #45418023057 passed. The documentation batch creates a new head; verify exact-head CI after publication and record the final head/check links in PR #201's description.
- **Next:** keep #201 draft; verify the new head and exact-head checks; obtain an owner-approved merge sequence across #201/#202/#200; continue maintained-file/guide semantic coverage and the fresh-session simulation.

---

> The 2026-11-24 checkpoint below is retained as history and is superseded for live status by the 2026-11-25 checkpoint above.

---

## 2026-11-24 — Reconciled Buddy-owned shared handoff and refreshed successor evidence (09:35 Eastern)

- **Current `main`:** `862e9662a6f2e6b583ef21b5d303134d68205874`.
- **Buddy automation:** `6aed3a70baf88191ab1dbfaa8f7dba91` is enabled. Current run `bbd06c35-1e78-832a-9d0f-ab71ba014848` is `in_progress`, scheduled 09:00 and started 09:35:37 Eastern; latest result `1fc98dce-5084-8324-8cb7-7b32344cc84d` is from Nov 23 and does not match. Environment is unknown.
- **Jockey readiness: BLOCKED.** Automation `6af1645551a48191900c77833073fdfd` is disabled; completed run/result `ae49786b-46e0-8321-949d-9f139020df47` match and the non-truncated report discloses accidental direct-to-main writes followed by a safe stop. PR #200 head `4f0291b8990987ca5bb84bdea06d6d6bad1113fe` is 67 ahead / 16 behind; exact-head Daily #44928121273, broker #44928121259, and security #44928121262 passed. Environment is unknown.
- **Boots fallback readiness: BLOCKED.** Automation `Automation_2e1357c87e688191829bd2380047f46d` is disabled; completed run/result `a030ee14-e434-832d-a8cc-b462d8e88ed7` match but the report is truncated. `engineering/general` head `a58e6b7d953428adf9932499a79234fc2ed06150` is 14 ahead / 93 behind, has no PR, and exact-head Daily #42578252673/security #42578252818 failed while broker #42578252704 passed. Environment is unknown.
- **Buddy PR #201:** pre-change head `045187191d79dbedae48d6735e918512f350a2cd`, 89 ahead / 22 behind; open/draft, 12 changed files. Exact-head Daily #45415263443, broker #45415263474, and security #45415263509 passed on this pre-change head. This documentation batch creates a new head; fresh exact-head CI is required.
- **Trio PR #202:** head `8d4a25e2516d404610fdf6cd9e1e9c55f062b6e0`, 68 ahead / 22 behind; open/draft, 12 changed files. Exact-head broker #45097778021, Daily #45097778095, and security #45097778028 passed.
- **Jockey PR #200:** head `4f0291b8990987ca5bb84bdea06d6d6bad1113fe`, 67 ahead / 16 behind; open/draft, 14 changed files. Exact-head broker #44928121259, Daily #44928121273, and security #44928121262 passed; task/branch recovery remains blocked.
- **Boots:** `engineering/general` is 14 ahead / 93 behind with no matching open PR. Exact-head Daily/security failed and broker passed. Do not reset, rebase, force-push, or enable it.
- **Shared-file reconciliation:** the four #201/#202 paths are the Buddy guide, docs index, active-session brief, and loose-ends register. Both guide versions include v2 branch/PR rules, Codex/API history, and Trio responsibility; #201's fallback/read-only text is more detailed. Both index versions include Trio Start here, Daily recommendation-memory guide, and 22 workflows. The protocol file is on #202's branch but absent from `main`, so #201's direct branch URL is retained. The #202 handoff snapshots are stale; PR #200 also overlaps both handoff files.
- **Merge gate:** no merge order is approved. Do not merge #201 or #202 until all four shared files and the order are reconciled, including #200's two-file overlap. #202-first is a proposal, not authorization.
- **Completed in this batch:** verified the live #201/#202 versions of all four shared paths; retained the already-correct Buddy guide and docs index; refreshed the Buddy-owned active-session brief and loose-ends overlay; independently compared the complete #201 diff and checked source/test claims. All other worker branches, PRs, task settings, prompts, schedules, and environments remained read-only.
- [x] Verify pre-change exact-head CI on Buddy head `045187191d79dbedae48d6735e918512f350a2cd`: Daily #45415263443, broker #45415263474, and security #45415263509 passed.
- [ ] Verify exact-head CI on the new Buddy commit created by this batch; record its final head and checks in PR #201's description without a status-only branch commit.
- [ ] Obtain an owner-approved merge order across #201/#202/#200; keep all PRs draft until the shared-file state and merge order are reconciled.
- [ ] Complete maintained-file/technical-guide semantic coverage, all-goal semantic review, operational safety-contract audit, and fresh-session simulation using repository docs alone.

---

## Historical checkpoint — 2026-11-23 Buddy/Trio shared handoff and successor evidence (superseded by 2026-11-24)

- Current `main` at audit start: `f3387a29ad2a97017a80968ec1a047a97118c618`. The Buddy automation is enabled, but its Nov 23 run `1fc98dce-5084-8324-8cb7-7b32344cc84d` remains `in_progress`; the latest completed result is prior run `e560322d-6ac8-8332-84aa-98b2b5816aeb`. Environment status is unknown.
- Jockey is disabled and **BLOCKED**. Its last run `ae49786b-46e0-8321-949d-9f139020df47` is recorded completed and reports accidental direct-to-main writes followed by a stop. PR #200 head `4f0291b8990987ca5bb84bdea06d6d6bad1113fe` is 67 ahead / 10 behind; exact-head Daily, broker, and security Actions passed. Its branch remains diverged and the task remains disabled.
- Boots is disabled and **BLOCKED**. Its last run `a030ee14-e434-832d-a8cc-b462d8e88ed7` is recorded completed, but its result is truncated. `engineering/general` head `a58e6b7d953428adf9932499a79234fc2ed06150` is 14 ahead / 87 behind, has no matching open PR, and exact-head Daily/security checks failed while broker tests passed. Environment status is unknown.
- Buddy PR #201 was open/draft at pre-update head `cfa7af161d0bf2d27e59f184403663e232c4e0a3`, 80 ahead / 16 behind, with 12 changed files. Exact-head Daily #45207916219, broker #45207915676, and security #45207915681 passed. This shared-handoff commit creates a new head and requires fresh exact-head checks; no separate Workers Builds result was surfaced.
- PR #202 is open/draft at `8d4a25e2516d404610fdf6cd9e1e9c55f062b6e0`, 68 ahead / 16 behind; exact-head full tests, additional tests, and security passed. Its description reports Workers preview job #137441608988 success, not independently re-fetched. PR #201/#202 share four files; PR #200 additionally touches ACTIVE_SESSION_BRIEF.md and LOOSE_ENDS.md.
- The Buddy guide and docs index on this branch already satisfy their side of the four-file reconciliation: v2 branch/PR rules, historical Codex/API status, Buddy → Jockey → Boots → Buddy responsibility, Trio Protocol in Start here, Daily recommendation-memory guide entry, and 22-workflow count. The protocol file remains only on PR #202's branch, so its link remains a temporary direct branch URL.
- [x] Refresh the active-session brief and loose-ends register with current worker/run/branch/PR/CI evidence and explicitly preserve the #201/#202 merge gate.
- [ ] Recheck exact-head CI on the new Buddy PR head created by this checkpoint; the #452079 and earlier checks do not transfer to a later commit.
- [ ] Obtain an owner-approved merge order for PR #201/#202 that also accounts for PR #200's overlap. The #202-first sequence in its description is a proposal, not authorization; keep all PRs draft.
- [ ] Observe a complete Phase 1 Buddy → Jockey → Boots → Buddy runtime cycle. Jockey and Boots are disabled/BLOCKED. Phase 2 cross-repair remains disabled and unauthorized.

## Current operating-policy overlay — 2026-11-06

Babel remains an active workstream, but it is no longer a gate that blocks all other SHIT work. The user explicitly authorized ChatGPT to continue other SHIT workstreams in parallel while Buddy continues documentation maintenance. Each workstream must keep its roadmap and ACTIONS current and preserve its own safety boundaries.

ChatGPT may independently publish routine, verified documentation-only changes directly to `main` when the connected GitHub capability permits. Independent review is mandatory: inspect the complete diff, verify claims against current source/tests/workflows/evidence, check links and cross-document consistency, run relevant safe checks, and read every changed file back. Routine documentation changes do not require per-change user review.

**Superseded 2026-12-13:** Buddy's former proposal-only rule is historical. The owner now authorizes Buddy to publish allowlisted Markdown directly to `main` without per-change approval, under the safeguards in the current [Buddy guide](../../../docs/BABEL_CHATGPT_BUDDY.md). Runtime/product changes, provider operations, playlists, canonical/generated data, workflow logic, permissions, secrets, security controls, dependency manifests, and ambiguous side effects remain outside ChatGPT's documentation authority and require separate user authorization.

See [AGENTS.md](../../../AGENTS.md), [documentation rules](../../DOCUMENTATION_RULES.md), and [the ChatGPT Buddy policy](../../../docs/BABEL_CHATGPT_BUDDY.md). This overlay supersedes older statements below that call documentation the sole active SHIT workstream or require user review/merge for every documentation change.

**Last reviewed:** 2026-11-27 10:07 Eastern
**Status:** In progress. The Buddy guide and docs index already satisfy the shared-file requirements and were retained; the active-session brief and loose-ends register now carry a 2026-11-27 10:07 Eastern overlay. Exact-head Daily, broker, and security checks passed on pre-update Buddy head `0467ab8972acad3facf1901daf5b0edec25ce250` (runs #45844831517, #45844831502, and #45844831967); this batch advances the branch and requires fresh checks. Owner-approved merge order across PRs #201/#202/#200, maintained-file/guide semantic coverage, all-goal review, operational safety-contract audit, and fresh-session simulation remain open.

## Purpose
Make SHIT understandable, maintainable, and recoverable by a contributor or assistant with no access to prior chat history. Repository documentation—not chat memory—is the durable source of truth.

## Established structure
- Public-facing identity: **SHIT Documentation & Continuity**; internal codename: **Babel**. The naming convention and system contract are defined in [docs/BABEL.md](../../../docs/BABEL.md).
- Root [AGENTS.md](../../../AGENTS.md): mandatory instructions for every assistant/contributor session.
- [Documentation rules](../../DOCUMENTATION_RULES.md): required reading, same-session updates, evidence vocabulary and completion checklist.
- [Documentation index](../../../docs/README.md): navigation to technical references and workstreams.
- [Project roadmap](../../ROADMAP.md): cross-workstream priorities and dependencies.
- [NEXT_WORK.md](../../NEXT_WORK.md), [LOOSE_ENDS.md](../../LOOSE_ENDS.md), and [PROJECT_LOG.md](../../PROJECT_LOG.md): current handoff, unresolved work, and chronology.
- [Goal index](../README.md): 14 goal workspaces, each expected to contain ROADMAP, README and ACTIONS.
- [Repository file index](../../../docs/REPOSITORY_FILE_INDEX.md): tracked file and directory inventory.

## Required per-file documentation
Every maintained script/module/workflow should state its purpose, supported goal, inputs/outputs, dependencies/data paths, network and write side effects, safety/rate/mutation boundaries, and how to run/test it. Tests and schemas should have clear scope and ownership. Do not put prose into machine-readable JSON; use adjacent documentation or supported metadata.

## Naming convention
The documentation system is publicly named **SHIT Documentation & Continuity** and internally codenamed **Babel**. The naming contract is documented in [docs/BABEL.md](../../../docs/BABEL.md) and surfaced from the repository's first-contact entry points.

## Roadmap
1. **Mandatory continuity rules and navigation — implemented.** Root instructions, documentation rules, docs index, project roadmap and README links now exist on main.
2. **Verify all goal workspaces.** Confirm every indexed goal has ROADMAP, README and ACTIONS; inspect links and reconcile current status.
3. **Audit file-level coverage.** Compare all tracked scripts, modules, compatibility launchers, tests, workflows, schemas and data contracts with the file index and per-file overview requirements.
4. **Repair high-risk documentation gaps.** Prioritize write-capable tools, scheduled workflows, authentication, shared generated-state writers, safety policies and recovery paths.
5. **Automate checks.** Add maintainable link/path checks and meaningful documentation coverage checks; avoid brittle boilerplate-only checks.
6. **Reconcile cross-project records.** Keep NEXT_WORK, LOOSE_ENDS, PROJECT_LOG, project roadmap and goal roadmaps synchronized with current GitHub evidence.
7. **Fresh-session test.** Verify a new assistant can identify priorities, constraints, exact next actions and verification commands from repository docs alone.

## Active-session continuity bridge

- [x] Create `project/ACTIVE_SESSION_BRIEF.md` as a curated, privacy-safe bridge between active ChatGPT work and Buddy. Created on main in commit `55f1403c8feb614b1b6763ce8873499bdcbe4c86`.
- [x] Update Buddy's continuation prompt to read the active brief first and reconcile it against checked-out source/evidence. Prompt update commit: `bad03f65cbe92690718278440886a84014fd79a1`.
- [x] Make the brief a mandatory same-session operating rule in first-contact and documentation guidance (`AGENTS.md`, `project/DOCUMENTATION_RULES.md`, `docs/BABEL_AGENT.md`, Buddy continuation prompt, roadmap and action history). Commits: `798674d`, `e9339c7`, `991b1ff`, `bad03f6`, `01ee1d2`, `5899053`.
- [ ] Verify Buddy reads the brief in its first successful run and reports reconciliation with live repository state.
- [ ] Perform a cold-start simulation proving the brief and repository docs are sufficient without prior chat history.
- [ ] Confirm privacy boundaries: curated SHIT context only; no raw chat dumps, unrelated personal context, or secret values.

## Scheduled ChatGPT Buddy — current continuation path

- [x] Establish the daily scheduled ChatGPT/GitHub-app task with documentation-only scope and a draft-PR publication boundary.
- [x] Repair the stale Buddy branch safely: retain the former `babel/chatgpt-buddy` branch for reference, close obsolete draft PR #163 without merging, and create `babel/chatgpt-buddy-v2` from current `main`.
- [x] Reconcile the active-worker guides and goal handoff with the scheduled ChatGPT Buddy path; document the Codex/API workflow as a separate quota-blocked experiment, while keeping its repository-level enabled/disabled state explicitly unverified.
- [x] Re-enable the daily Buddy automation and request an immediate run on 2026-11-20.
- [x] Independently reviewed Buddy PR #201 at audit-start head `67df681f8227b04b4cfe6137a7fcfce544fb25cb`; its exact-head test, security, and Workers Builds checks passed. The review found stale Codex/activation wording and workflow counts corrected in this batch.
- [x] Exact-head Daily curator tests, Mobile Auth Broker Tests, and public repository security scan passed on post-checkpoint head `7c7da5c7f6199070161672e1c57f43cb3e29517d` (runs #45207299259, #45207299393, and #45207299147). The final action-log/roadmap checkpoint commits create a new head and require fresh exact-head checks; no separate Workers Builds result was exposed.
- [x] Reconcile the four shared PR #201/#202 files on Buddy's own branch; the protocol link temporarily targets PR #202's branch because the file is not on main.
- [ ] Finalize an owner-approved merge order for #201/#202, also accounting for PR #200's overlap on ACTIVE_SESSION_BRIEF.md and LOOSE_ENDS.md. The #202-first sequence in its description is a proposal, not authorization.
- [ ] Perform the fresh-session simulation using merged repository documentation.

## Legacy Codex/API workflow — execution-state safety

- [x] Reconcile the Codex experiment's documentation with the current workflow source: the YAML still declares a six-hour schedule, manual dispatch, and push trigger.
- [x] Preserve the distinction between the current scheduled ChatGPT Buddy and the separate repository-hosted Codex/API experiment.
- [x] Document that the repository-level workflow enabled/disabled state is not confirmed by the available read-only GitHub access. Do not call the workflow disabled or guaranteed dormant.
- [ ] Repository owner confirms the legacy Codex workflow is disabled in GitHub Actions if no scheduled API execution is wanted, or explicitly reauthorizes a separate workflow change. Buddy must not change workflow logic/settings or dispatch it.
- **Safety invariant:** keep `project/BABEL_AGENT_STATE.md` at `status: active` while Babel acceptance remains open. The workflow's `status: complete` sentinel is not a pause switch and must not be used to suppress API execution; preflight also skips the agent when `OPENAI_API_KEY` is absent, but this audit did not inspect or verify that secret.

## Deferred successor: SHIT-wide Integrity, Diagnostics & Recovery

Once this roadmap's acceptance criteria pass **and** the fresh-session simulation succeeds, revisit a separate cross-project workstream tentatively titled **Integrity, Diagnostics & Recovery**. This is a future design checkpoint only; it is not part of Babel's current implementation scope and must not interrupt documentation completion.

The intended system should monitor integrity and operational health across canonical data, derived data, documentation, tests and workflows; diagnose root causes; maintain a prioritized improvement backlog; and support carefully bounded recovery. Buddy should continue as the permanent **Documentation & Continuity Guardian**, checking documentation drift, roadmap/action-log freshness, handoff accuracy and evidence quality as one contributor to overall health—not as the sole authority over health or repair approval.

Preserve strict safety boundaries: canonical data/provenance remain authoritative; Last.fm scrobbles are not conflated with optional Spotify playback observations; no fabricated or silently discarded records; deterministic repairs only, with explicit scope, backups, reversibility, audit trails and post-repair verification; user approval for consequential or ambiguous mutations. At the revisit, establish a dedicated goal workspace, ownership, severity model, autonomy levels, repair policy, reporting cadence and acceptance tests before implementation.

## Historical Codex/API experiment — first attempt diagnosed

- First ChatGPT-triggered run [#42181953313](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42181953313) was received; preflight passed, but Codex failed before prompt execution on Ubuntu 26.04 during `drop-sudo` D-Bus socket restriction. Validation and publication were skipped.
- The failure matches [upstream openai/codex-action issue #188](https://github.com/openai/codex-action/issues/188). The Codex agent job is pinned to `ubuntu-24.04` as a compatibility workaround, without changing the security strategy or permission separation.
- This historical Codex/API experiment is not the active Buddy path and is not authorized for retry. Its runner compatibility workaround is verified; successful Codex execution, independent validation, and isolated PR publication remain unverified.

## Historical Codex/API experiment — retry reached Codex; API quota blocked

- Retry [#42183337573](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42183337573) ran the Codex job on Ubuntu 24.04. Preflight and `drop-sudo` isolation succeeded, confirming the Ubuntu 26.04 compatibility workaround.
- Codex then returned `Quota exceeded. Check your plan and billing details.` Validation and publication were skipped; no candidate patch or PR was produced. The worker is not yet operationally verified.
- No retry is currently authorized. Do not ask the user to fund API quota or re-enable the experiment. Any future activation requires explicit user reauthorization and owner-controlled GitHub Actions configuration. Preserve the historical runner/sandbox evidence; never weaken `drop-sudo` or workspace restrictions.
- Daily curator run [#42183307146](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42183307146) passed all 478 tests and security scan [#42183307047](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/42183307047) passed on commit `ffc75f5796d422d6f3bcd889465a00f0c613a57e`.

## Acceptance criteria
- Every indexed goal has ROADMAP, README and ACTIONS with current links.
- Every maintained executable file has a useful overview or an explicit adjacent-documentation entry; no file is falsely marked covered.
- File index matches the tracked repository inventory and identifies generated versus canonical data.
- Operational docs identify inputs, outputs, side effects, permissions, safety boundaries, failure/retry behavior and verification.
- A fresh session can resume each active goal without chat history.
- Meaningful work updates relevant documentation in the same session; status claims cite exact evidence.

## Automated guardrails — core checks implemented and CI-verified
- `tests/test_documentation_contract.py` dynamically enforces ROADMAP/README/ACTIONS coverage for every goal workspace, AGENTS continuity requirements, major documentation-domain coverage, Babel identity and local links from primary entry points.
- `tests/test_script_layout.py` checks compatibility delegation, package layout, and bottom `FILE OVERVIEW` presence across maintained Python implementations, compatibility launchers, test modules and workflow YAMLs. Its known-placeholder guard scans those same maintained file families.
- Daily curator run #42168520574 passed all 460 tests on commit `8153028e4123d2be9307983b0eccff47fcaf07f9`; public repository security scan #42168520598 also passed on that commit. The later metadata-enrichment publication is separately validated by run #42166959478 and the post-enrichment integrity audit.

## Repository inventory correction — implemented
- Replaced the stale exhaustive file snapshot with a maintained source and data-family index. The previous snapshot incorrectly implied a small, static `assistant_data` file count despite the expanded per-record canonical music Library.
- The new index distinguishes canonical Last.fm scrobbles, canonical structured music Library records, generated analytics/profiles, optional playback observations, Spotify playlist state/feedback, source code, tests, and GitHub automation.
- It documents commands for retrieving the exact current tracked path inventory instead of embedding a stale generated-record listing.

## Complete committed-tree inventory — verified 2026-11-06

- Snapshot commit: `3d2c1ded8dfb44b92e6e0c086673c69350200edc`.
- A non-recursive root Git Tree plus separate recursive requests for each of the nine top-level directories produced **28,241 file/blob entries**. Every directory-scoped result returned `truncated=false`; the root recursive response was not used because it was truncated.
- Breakdown: root 9; `.github/` 23; `assistant_data/` 27,981; `compat/` 42; `data/` 4; `docs/` 23; `playback_data/` 2; `project/` 50; `scripts/` 61; `tests/` 46.
- Maintained files: 55 Python implementation modules (60 files including five package initializers), 40 compatibility launchers (41 Python files including initializer), 44 test modules (45 Python files including initializer), 17 workflow YAMLs, 21 technical guides and 13 goal workspaces.
- **Outcome:** committed-tree inventory acceptance item is satisfied for this snapshot. Refresh after structural/generated-data changes. See `docs/REPOSITORY_FILE_INDEX.md`.

**Current count note — 2026-11-21:** the current source tree contains 22 workflow YAMLs, and `docs/WORKFLOWS.md` catalogs all 22. The current goal index lists 14 workspaces, and a recursive tree check confirmed every one has `ROADMAP.md`, `README.md`, and `ACTIONS.md`. The `docs/` tree contains 26 Markdown files including `README.md` (25 other Markdown documents). These are structural counts, not proof of semantic completeness. The 2026-11-06 inventory snapshot remains historical; a fresh maintained-file inventory is still required.

## Workflow catalogue and local-link checks — CI-verified

- `docs/WORKFLOWS.md` summarizes all 22 current workflow files, triggers, permissions, credential names, major steps and side effects. The documentation contract fails if a workflow filename is missing from the catalogue.
- The current mainline test validates local links from the primary entry points. A repository-wide all-Markdown local-link check remains a candidate guardrail from draft PR #161 and must be ported/adapted before being treated as implemented.

## 2026-11-06 — Module overview semantic correction

- Replaced generic or underspecified overviews in 28 maintained implementation modules across Spotify operations, music enrichment, Last.fm import, and analytics with module-specific contracts for actual inputs, outputs, providers, limits, provenance, safety boundaries, and invocation.
- The first seven high-risk Spotify modules were committed together; the remaining 17 generic overviews were replaced in two grouped commits. These are documentation/comment-only changes; runtime logic was not changed.
- Added an anti-placeholder regression check in `tests/test_script_layout.py` so known generic fallback phrases cannot silently return to maintained `scripts/` overviews.
- The full 460-test suite passed on commit `da3be75844e3ce28eacd46ce8d87960493402503` (Daily curator run #42167849568), including the anti-placeholder assertion scanning all maintained Python modules under `scripts/` and the explicit Babel identity/link contract. Public repository security scan #42167849588 also passed.
- **Operational side effect:** the source path `scripts/music/enrich_musicbrainz_recording_ids.py` is included in the push filter for Enrich Music Metadata. The documentation-only comment update triggered run #42166959478, which has contents:write and provider-enrichment steps. It completed successfully and published generated metadata as commit `3d2c1ded8dfb44b92e6e0c086673c69350200edc`. The run merged 195 discovery candidates into the canonical Library, audited 13,239 songs, and rebuilt summaries/analytics. Post-enrichment integrity audit: 9 checks, 18 warnings, 0 errors. The warnings were a missing measured-playback capture and 16 Spotify playlist snapshots with inaccessible item contents; preserved snapshot data may be stale. No Spotify playlist write is part of that workflow.
- **Process correction:** future source-overview edits must inspect all matching workflow path filters first, batch related changes into one commit, and record any unavoidable provider/write side effects. Prefer documentation-only paths when the same contract can be maintained adjacent to source without weakening the required in-file overview standard.

## 2026-11-05 repository audit checkpoint

- Confirmed current default branch `main` at `b542ceab2c40f6910a91ea3fcb84c204fc412c2d`.
- Confirmed 13 goal workspaces, each with ROADMAP.md, README.md and ACTIONS.md.
- Confirmed 17 GitHub Actions workflow YAML files and a workflow catalogue that the documentation contract test checks dynamically.
- Confirmed maintained implementation directories: `scripts/analytics/` (7 Python modules), `scripts/lastfm/` (1), `scripts/music/` (24), and `scripts/spotify/` (19); `compat/`, `tests/`, and `.github/workflows/` are included in the FILE OVERVIEW presence check.
- Latest observed full Daily curator test run #42144512658 and full-history public-repository security scan #42144512423 succeeded on the current main SHA. This is evidence for the automated checks on that commit, not semantic correctness of documentation.
- The recursive Git tree API result was truncated by the large generated per-record Library tree. It is explicitly not accepted as a complete inventory. Directory-scoped listings were used for maintained code and goal workspaces.
- Three open Daily PRs were observed (#158, #159, #160); their proposed behavior is not treated as merged implementation.

## Source-audit evidence added — 2026-11-06

- Great Migration `preview` and `prepare-preview` were traced through the workflow, preparation script, CLI dispatcher, and full migrator. The dry-run path returns before resolver construction, backup creation, or canonical Library writes; no provider requests or Spotify playlist writes occur. A regression test now guards this call chain. The new test is pending CI execution.

## Current gaps / uncertainty
- The 2026-11-06 inventory counts (55 implementation modules, 40 compatibility launchers, 44 test modules, 17 workflows, 21 guides, and 13 goal workspaces) are historical. The 2026-11-21 structural check confirms 22 workflow YAMLs, 14 goal workspaces with all required files, and 26 Markdown files under `docs/` including the index; the broader maintained-file inventory still needs a fresh tree-based refresh.
- Semantic accuracy remains under review across maintained implementations, compatibility launchers, tests, all 22 workflow overviews, and 25 non-index Markdown documents. Do not treat the historical module/launcher/test counts as current until the inventory is refreshed.
- All-Markdown local-link validation and comprehensive workflow/goal cross-contract tests are not yet on main; the draft PR #161 contains candidate implementations that must be reconciled rather than blindly merged.
- The current open PR/issue set and domain-specific loose ends must be rechecked against live GitHub state. Buddy PR #201 and the separate trio-coordination PR #202 are both open drafts and overlap on shared index/handoff files; keep ownership separate and reconcile their merge order before changing additional overlapping files.

## Historical repository-hosted Codex/API workflow — source committed; execution quota-blocked

- The source remains committed at `.github/workflows/babel-ai-continuation.yml` with a six-hour schedule, manual dispatch, and a push trigger for `babel/dispatch-*`. This is a separate historical Codex/API experiment, not the current scheduled ChatGPT Buddy.
- The latest observed scheduled runs [#44808721608](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/44808721608) (2026-11-20 20:09 UTC) and [#44878119328](https://github.com/TrickySturluson/spotify-helper-information-tracker/actions/runs/44878119328) (2026-11-21 06:59 UTC) both passed preflight, then failed in the Codex agent with an explicit API quota-exceeded response. Validation and publishing were skipped; no candidate patch or Codex PR was produced. The initial #42181953313/#42183337573 attempts remain historical runner/quota diagnostics. These recent runs prove the schedule triggered at those times; the available read-only API did not expose the workflow's current enabled/disabled setting.
- Workflow preflight stops when `project/BABEL_AGENT_STATE.md` contains the exact `status: complete` sentinel and also skips the agent when `OPENAI_API_KEY` is absent. The state remains `status: active` because Babel acceptance is open. The secret's presence/value was not inspected.
- Repository-level workflow enablement is unverified. Do not describe the workflow as disabled or dormant. Do not dispatch, retry, request API funding, or change workflow settings without explicit user reauthorization. If no scheduled Codex execution is wanted, the repository owner must disable it in GitHub Actions; Buddy must not change workflow logic/settings.
- The historical workflow was designed with a read-only Codex job, isolated validation, and a separate publisher. This is source-configuration evidence, not proof of a successful recent Codex run.
- The current continuation worker is the scheduled ChatGPT Buddy using the connected GitHub app and the `babel/chatgpt-buddy-v2` branch; see [docs/BABEL_CHATGPT_BUDDY.md](../../../docs/BABEL_CHATGPT_BUDDY.md).

## Next action

1. Re-fetch PR #201's live head and exact-head CI after any subsequent documentation commit; the checks recorded above apply to `c741846e84b40c962552f347bf42e7c4d8825d6c` and do not transfer to a later commit.
2. Keep PR #201 draft. Obtain an owner-approved merge order across #201/#202/#200; reconcile the four #201/#202 shared files and #200's additional handoff overlap before any merge.
3. After the Trio Protocol reaches `main`, replace the temporary branch URL in the Buddy guide and docs index with a repository-relative link, then rerun documentation checks.
4. Continue the maintained-file and technical-guide semantic audit, all-goal semantic review, operational safety-contract audit, and fresh-session simulation using repository documentation alone.

## Related records
[README](README.md) · [ACTIONS](ACTIONS.md) · [Documentation rules](../../DOCUMENTATION_RULES.md) · [Documentation index](../../../docs/README.md)


## 2026-12-22 — Universal folder README coverage resumed

**In progress.** Owner mandate requires a folder-specific README in every tracked directory on active main, with only `project/archive/**` excluded and immutable. Four folder guides were added and read back in this batch: `.github/babel/README.md`, `docs/operations/README.md`, `auth-broker/src/README.md`, and `auth-broker/test/README.md`. The governing documentation rules, Buddy guide and repository file index now state the universal requirement and archive boundary. A full directory count is not yet available: a prior recursive tree was truncated, and the current per-subtree inventory remains incomplete. Do not claim 100% coverage. Next: finish complete subtree enumeration, inspect generated-data cleanup behavior before adding any data-family README, then update the machine-checkable inventory and contract with an archive exclusion.
