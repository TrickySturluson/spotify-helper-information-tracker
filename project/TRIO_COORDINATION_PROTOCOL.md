# SHIT Trio Coordination Protocol

**Status:** Phase 2 — bounded cross-repair authorized by the project owner on 2026-12-09.  
**Workers:** Buddy (Babel documentation), Jockey (priority engineering), Boots (general engineering).  
**Handoff order:** Buddy → Jockey → Boots → Buddy.

## Purpose

The trio must remain operational during extended periods when the user is away. A scheduled task being enabled is not proof that it can start, access the repository, select safe work, or complete its next run. Each worker checks the next worker's readiness before handing off.

This protocol is a coordination layer, not a fourth worker and not a replacement for the workers' existing scopes.

## Active recovery targets

| Worker | Exclusive remit | Active branch | Active draft PR |
|---|---|---|---|
| Buddy | Babel documentation and continuity | `recovery/buddy-babel-2026-12-09` | [#205](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/205) |
| Jockey | Tricky Daily priority engineering | `recovery/jockey-daily-2026-12-09` | [#204](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/204) |
| Boots | General engineering outside Daily and Babel | `recovery/boots-general-2026-12-09` | [#207](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/207) |
| Coordination | Shared protocol and goal workspace | `recovery/trio-coordination-2026-12-09` | [#206](https://github.com/TrickySturluson/spotify-helper-information-tracker/pull/206) |

Legacy branches and PRs #200–203 remain preserved for audit. Do not write to the legacy branches. The active branches above were created from current main; exact-head CI and review are still required.

## Handoff cycle

| Outgoing worker | Next worker | Expected next window (Eastern) |
|---|---|---|
| Buddy | Jockey | 11:00 AM daily |
| Jockey | Boots | 4:30 PM daily |
| Boots | Buddy | 9:00 AM daily |

The automation service's current task configuration is authoritative for actual schedules. Times above are intended order, not a substitute for checking the live schedule. Flexible schedules may run later than their nominal target.

Each outgoing worker checks the next worker's current automation record and latest result, then inspects the repository state needed by that worker. It must not infer readiness from an enabled toggle, a prior green run, or a scheduled timestamp alone.

## Readiness checklist

For the next worker, inspect:

1. **Automation:** task exists, is enabled, has a valid recurring schedule, and has a future next-run time.
2. **Execution history:** latest run status/result; identify repeated failures, stale runs, or a run that never started. Distinguish a completed task from a successful task.
3. **Instructions:** saved prompt identifies the correct repository, role, scope, safety rules, active recovery branch/PR, and successor mapping.
4. **Environment and access:** selected/inherited environment is not known disconnected; GitHub can read the relevant repository state. Never test access by touching secrets or performing a write.
5. **Repository readiness:** current main, open PRs, expected branch, ancestry, changed files, and exact-head checks are consistent with instructions.
6. **Dependencies:** required handoff files, roadmaps, runbooks, tests, and workflows exist and are readable.
7. **Scope separation:** next task does not collide with another active PR or priority assignment.
8. **Recovery safety:** identify user-only gates, secret/configuration dependencies, provider restrictions, or production boundaries.

Record one status:

- **READY:** required checks pass and the next run has a clear safe starting point.
- **READY WITH WARNINGS:** safe to proceed, but a bounded non-blocking issue should be visible.
- **BLOCKED:** a required prerequisite is absent, task disabled, access unavailable, branch/PR unsafe, exact-head checks missing/failed, or task selection would conflict or cross an authorization boundary.

## Broken-chain fallback

If the immediate successor is disabled, its latest run is failed/incomplete/missing, it has not produced a report after its expected window, or its active branch/PR is blocked (for example, diverged, missing, or failing required exact-head checks), also perform a lightweight readiness check of the following worker. For example, if Jockey is disabled or blocked by branch/PR recovery, Buddy checks both Jockey and Boots. Record the original successor as BLOCKED; fallback does not silently reassign its work. This is detection redundancy, not permission to transfer implementation ownership.

The next worker must also perform its own startup checks. A predecessor's READY result never substitutes for its own preflight.

## Phase 2 authority: bounded cross-repair

The project owner explicitly authorized the following bounded Phase 2 actions on 2026-12-09. This supersedes the earlier Phase-1-only restriction on cross-worker branch/prompt repair, but grants no general repository, production, or provider authority.

Allowed repairs:

1. **Readiness diagnosis:** inspect another worker's live automation, saved prompt, latest run/result, environment status, branch, PR, and exact-head CI.
2. **Branch recovery:** if a legacy branch is diverged, preserve it unchanged. Use a fresh branch based on current main and port only the affected worker's owned changes after file-level review. Exclude stale handoff snapshots, generated data, playlist state/audit, secrets, and code/docs owned by another worker. Never resolve semantic conflicts by blindly choosing one side.
3. **Prompt pointer repair:** update another worker's prompt only to point to its approved recovered branch/PR and maintain the agreed successor mapping and this protocol. Preserve mission, safeguards, schedule, model, timezone, and environment.
4. **Automation restoration:** re-enable a worker only if its saved schedule was previously approved and the disablement was solely a self-protective response to branch drift. If the disablement appears owner-directed or provenance is unclear, stop and report. Do not change cadence or timing.
5. **Handoff repair:** repair non-sensitive readiness metadata only within the repairing worker's remit. If a file belongs to another worker, hand off the exact change rather than editing it.
6. **Verification:** allow PR checks to trigger naturally and inspect exact-head results. Do not manually dispatch production workflows or claim success before checks complete.

Hard boundaries remain absolute:

- Never merge, approve, mark ready, close, delete, force-push, or rewrite a legacy branch.
- Never write directly to main or bypass branch protections.
- Never change schedules, environments, models, access, permissions, secrets, OAuth credentials, external account settings, production configuration, Cloudflare secrets, or deployments.
- Never write to Spotify/Last.fm, modify live playlists, playlist-manager state/audit, or canonical generated Library data.
- Never weaken tests, security scans, workflow permissions, or safeguards.
- Never take over another worker's implementation scope. Cross-repair is operational recovery, not ownership transfer.

Each repair must preserve a recoverable before-state, make at most one attempt per blocker in a handoff cycle, and verify the successor's resulting readiness. If checks fail or conflicts are unsafe, preserve state and report BLOCKED.

## Loop and conflict prevention

- One readiness pass per outgoing run.
- At most one repair attempt for a specific blocker during a handoff cycle.
- Do not retry an unchanged failure every cycle; require new evidence or a changed prerequisite.
- If the same blocker appears in two consecutive handoffs, escalate it rather than attempting a third automatic repair.
- Never let two workers edit the same branch, PR, or file concurrently.
- Each worker continues to own its own branch and draft PR. Buddy remains documentation-only; Jockey owns the single priority implementation; Boots owns independent general engineering.
- Shared handoff files are reconciled by Buddy on its own branch. Other workers must report conflicts rather than edit Buddy's files.
- If Jockey's priority is unclear, Boots must not guess or overlap. It should report the conflict and choose only clearly independent work.

## Handoff report format

Every outgoing run reports:

- outgoing worker and next worker;
- next task's enabled state, schedule and next-run timestamp;
- latest run ID, recorded status and concise evidence;
- expected branch/PR and current head/base/ancestry;
- exact-head CI status;
- environment/access status (connected, offline, unknown, or unavailable);
- readiness status: READY / READY WITH WARNINGS / BLOCKED;
- blocker, safe repair attempted, verification result, and owner action;
- next worker's safest first action.

Do not include secrets, token values, OAuth codes, private keys, or sensitive account data.

## Acceptance criteria

Phase 2 is operational only when:

- all three saved task prompts contain the same bounded cross-repair policy and correct successor mapping;
- all active worker branches are based on current main and have one matching draft PR where work exists;
- every recovery PR has a complete changed-file review and exact-head CI;
- a full Buddy → Jockey → Boots → Buddy cycle is observed without overlapping writes or scope violations;
- simulated disabled-task, failed-run, stale-branch, and unavailable-environment conditions are handled truthfully and fail closed;
- no worker merges, bypasses checks, touches production/provider state, or expands its assigned remit.
