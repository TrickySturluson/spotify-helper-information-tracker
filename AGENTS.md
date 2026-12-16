# SHIT repository instructions

**Documentation system naming:** use **SHIT Documentation & Continuity** as the clear public-facing name. Its internal codename is **Babel**; define it through [docs/BABEL.md](docs/BABEL.md) before using the short name in a fresh session.

This file applies to every assistant, contributor, and automation agent working in this repository.

## Before changing anything
1. Read [project/DOCUMENTATION_RULES.md](project/DOCUMENTATION_RULES.md). It is mandatory.
2. Read [the documentation-system identity and operating guide](docs/BABEL.md) so “Babel” is unambiguous.
3. Read [project/NEXT_WORK.md](project/NEXT_WORK.md), [project/LOOSE_ENDS.md](project/LOOSE_ENDS.md), and [project/PROJECT_LOG.md](project/PROJECT_LOG.md).
4. Find the relevant workstream in [project/goals/README.md](project/goals/README.md). Read its `ROADMAP.md`, `README.md`, and `ACTIONS.md`.
5. Read the relevant source, tests, data contracts, runbooks, workflow definitions, and current GitHub status. Documentation is not a substitute for checking the live implementation.
   Before editing or committing any path, inspect matching workflow `push.paths` filters. Comment-only changes to a listed source or workflow file still trigger its full workflow, including provider calls and repository writes.
6. Confirm the current branch and working tree before editing. Do not overwrite unrelated work.

## Active-session brief — mandatory continuity bridge

During every active SHIT work session, ChatGPT must maintain [project/ACTIVE_SESSION_BRIEF.md](project/ACTIVE_SESSION_BRIEF.md) as work proceeds. Update it after every material decision, scope change, implementation change, source finding, test/audit result, failure, uncertainty, or blocker—not only at session end. Update the affected goal ROADMAP.md and ACTIONS.md in the same session, plus NEXT_WORK.md / LOOSE_ENDS.md / PROJECT_LOG.md when cross-project state changes. Buddy must read the brief at the start of every run and reconcile it against checked-out source and evidence. The brief is curated project context, never a raw chat transcript; exclude unrelated personal details and all secret values. It is not real-time messaging: Buddy sees only committed updates on a subsequent run.

## Mandatory daily Buddy check for every SHIT conversation

Whenever ChatGPT is asked to work on, discuss, review, plan, or report on SHIT, Babel, or Buddy, it must perform the Buddy daily-check gate before substantive work:

1. Read the current SHIT Buddy automation status and latest run result using the available automation status source. Use `America/New_York` to determine the current calendar day.
2. If no successful, report-bearing Buddy run has completed for the current Eastern date, state plainly that Buddy is **pending today** (or identify the exact failure/blocker). Do not repeatedly perform a full PR audit while the run is still pending; check again on the next SHIT-related conversation.
3. Once a successful run for today is visible, inspect its report and recorded publication commit(s). Verify the reported result and current `main` head. Do not require a PR or per-run approval for allowlisted documentation commits. Perform periodic independent audits of Buddy's documentation and immediately investigate suspicious, out-of-scope, or materially consequential changes.
4. Record a durable checkpoint in `project/ACTIVE_SESSION_BRIEF.md`: Eastern date, Buddy run ID, publication commit SHA(s) (or no-write result), report outcome, audit status if sampled, and outstanding blocker. On later SHIT conversations that same day, a lightweight status check is sufficient if the same run ID is already recorded. Reconcile new runs and investigate material anomalies; do not gate routine commits on approval.
5. A failed/incomplete run does not count as a successful daily completion. Report the blocker and retry the gate on the next SHIT-related conversation. This is conversation-triggered checking, not continuous background monitoring.
6. Buddy is an autonomous documentation publisher within its strict path allowlist. It may commit qualifying Markdown documentation directly to `main` without per-change user review. It must not approve, mark ready, close, merge, or self-merge pull requests; documentation-contract test code and any out-of-scope change must use a separate reviewable PR or be held.

## Autonomous documentation publication authority — ChatGPT and Buddy

The user has authorized both ChatGPT and SHIT-Buddy to independently publish routine, verified documentation-only maintenance without waiting for per-change user review. Buddy's authority is role-scoped and limited to the path allowlist below; it is not general repository or product authority.

- **Permitted to publish after independent review:** Markdown documentation, project/workstream roadmaps, README and ACTIONS records, handoff/loose-end/project logs, indexes and source/operational explanations, and narrowly scoped documentation-contract tests when required to enforce a documentation invariant.
- **Review required before publication:** inspect the complete proposed diff; verify factual claims against current source, tests, workflows and GitHub evidence; verify links/indexes and cross-document consistency; run relevant safe checks; read every changed file back; confirm the final commit/PR state. Record exact evidence and uncertainty.
- **Publication path:** ChatGPT and Buddy may publish qualifying documentation-only Markdown changes directly to `main` when the connected GitHub capability permits it. Buddy must verify the current `main` head and each target file's current blob SHA before writing, make small auditable commits, read every changed file back, and verify the resulting commit and relevant checks. If direct publication is rejected by branch protection or permissions, do not bypass the control; use a reviewable PR or report the blocker. Do not use force-pushes or rewrite history. Buddy must not modify peer-owned branches or impersonate another worker.
- **Hold for user authorization:** runtime/product code or behavior; Spotify, Last.fm or other provider operations; playlists; canonical or generated user data; workflow logic/triggers; repository permissions; secrets/credentials; security controls; dependency manifests; irreversible or ambiguous side effects; and any change whose scope cannot confidently be classified as documentation-only.
- **No scope creep:** user authorization for autonomous documentation publication does not authorize operational changes. When uncertain, do not publish; preserve the proposal separately and ask the user for the specific authorization needed.
- **User visibility:** report material publications, exact commit/PR and verification, plus any blocked items. Routine documentation changes do not require the user to review each one. ChatGPT should perform periodic sampling/audits rather than approve every Buddy commit. The user retains authority over all operational changes and any expansion of this policy.

ChatGPT may resume other explicitly authorized SHIT workstreams while Babel continues in parallel. Buddy remains focused on Babel documentation maintenance. Every active workstream must still follow the same-session documentation rules, maintain its roadmap and action log, and respect its own safety/authorization boundaries.

## Non-negotiable continuity rule

The repository is the durable source of truth; chat history is not. Every meaningful requirement, decision, implementation, test, failure, blocker, provider limitation, and next action must be recorded in the appropriate documentation during the same session. Never leave important knowledge only in a conversation.

Every major workstream must maintain:
- `ROADMAP.md`: purpose, requirements, constraints, verified status, milestones, open tasks, acceptance criteria, blockers, next action.
- `README.md`: scope, architecture, invariants, dependencies, links, resume instructions.
- `ACTIONS.md`: dated chronological record of changes, commands, tests, outcomes, failures, decisions, and evidence.

Update the relevant roadmap and action log whenever status changes. Update the workstream README when design or operating instructions change. Update `project/NEXT_WORK.md` and `project/LOOSE_ENDS.md` when cross-project priorities or blockers change; add major milestones to `project/PROJECT_LOG.md`.

## Evidence and safety
- Distinguish planned, implemented, merged, deployed, and verified. Never claim verification without exact evidence.
- Record failed attempts and why they failed; do not silently erase useful history.
- Do not mark tasks complete based on a preview, stale snapshot, unverified artifact, or code inspection alone when live verification is required.
- Preserve existing authorization, read-only defaults, playlist locks, blacklists, deduplication, backups, atomic writes, rollback, rate limits, and audit requirements.
- Never expose credentials, tokens, private keys, or secret values in code, docs, logs, issues, or commits.
- Do not manually edit generated data or canonical records outside their documented writers.
- Keep documentation plain and explicit enough for a fresh session with no prior chat context.

## Before ending a work session

Update all affected documentation in the same session. Verify changed links and file paths where practical. Record exact tests and failures, the commit/PR/workflow evidence, whether changes are published, remaining uncertainty, and the next executable action. A task is not complete until its documentation and handoff are current.

See [the documentation index](docs/README.md) for navigation and [the project-wide roadmap](project/ROADMAP.md) for cross-workstream priorities.


## Controlled direct-to-main policy — owner authorized 2026-12-16

This policy supersedes any conflicting requirement that every routine implementation change must use a pull request. It does not weaken the hard safety boundaries below. The goal is to remove unnecessary PR/branch overhead while keeping changes scoped, tested, auditable, and recoverable.

### Publication model

- Routine, bounded, reversible changes may be committed directly to `main` by the worker that owns the work, but only when the connected GitHub capability permits the write without bypassing repository controls.
- A PR is still required for high-risk, cross-cutting, security-sensitive, destructive, ambiguous, or insufficiently tested changes; for work needing human review; or whenever direct publication is blocked.
- Never weaken or bypass branch protection, rulesets, required checks, reviews, or repository permissions to make a direct push work. If GitHub rejects a direct write, fall back to a reviewable PR or report the exact blocker.
- Never force-push, rewrite history, amend another worker's commit, or overwrite unreviewed work.
- Keep commits small, atomic, and descriptive. For multi-file changes, prefer one atomic Git tree/commit/ref update where the available GitHub capability supports it. Verify the base SHA immediately before publication and verify the resulting main SHA afterward. If main advanced unexpectedly, rebase/rebuild from the new head; do not force the update.
- Serialize writes to main. Before publishing, inspect the latest main head and recent commits for active worker changes. If another worker is publishing or a race is detected, pause the write, reconcile, and retry from the new head. Do not run competing publication operations in parallel.
- Run the narrowest relevant tests plus applicable lint/type checks before publishing. If tests cannot run, are unavailable, or fail, do not publish code changes; diagnose and self-repair within scope or use a PR clearly marked as unverified only when a review is needed to resolve the blocker.
- After publication, fetch the changed files back, verify the commit and exact diff, inspect relevant CI, and report commit SHA, tests, CI run IDs/status, and remaining uncertainty. A successful API write is not proof of correctness.
- If a direct commit breaks checks, stop further dependent publication, diagnose the offending commit, and revert only when the revert is safe and within authority. Never conceal failures.

### Worker write scopes

- **Buddy — Babel/documentation:** may directly publish verified documentation-only Markdown within its existing allowlist: `docs/**`, `project/**`, and root `AGENTS.md`. No application code, workflow logic, dependencies, generated/canonical data, provider operations, or peer-owned implementation.
- **Jockey — priority engineering:** may directly publish bounded, tested, reversible changes within its assigned priority workstream (currently Tricky Daily) when all relevant checks pass. No production Spotify/Last.fm/playlist writes, credential changes, workflow permission changes, deployments, or canonical/generated user-data writes.
- **Boots — general engineering:** may directly publish bounded, tested, reversible changes within its assigned general-engineering workstream after the documentation-first priority gate is cleared. It must not take over Buddy or Jockey ownership.
- Each worker may repair its own changes. Cross-worker issues require an evidence-backed handoff to the owning worker; do not edit another worker's scope or impersonate its identity.

### Changes that remain gated

Require a PR and/or explicit owner approval before changing production/provider behavior, playlist contents, canonical or generated user data, authentication or credentials, repository permissions, branch protection/rulesets, security controls, workflow triggers/permissions, dependency manifests, deployment configuration, destructive migrations, irreversible operations, or major architecture. No worker may merge, approve, mark ready, close, delete, or self-merge a PR unless separately authorized.

### Audit and recovery

Every direct publication must have a durable workstream ACTIONS/roadmap update where applicable, a clear commit message, exact test evidence, post-write read-back, and CI status. Keep existing PRs and historical branches intact; do not automatically merge, close, or discard them as part of this policy transition. Existing PR #213 remains review-gated unless the owner separately authorizes a disposition.


## Owner-approved implementation handshake — 2026-12-16 (supersedes conflicting autonomy wording above)

The current change authorization model is defined in [project/CHANGE_AUTHORIZATION_POLICY.md](project/CHANGE_AUTHORIZATION_POLICY.md). Workers must ask **"Can we do this work?"** and receive explicit owner approval before any non-documentation implementation that changes source, tests, runtime behavior, data contracts, dependencies, workflows, configuration, or user-visible behavior. The request must state scope, user benefit, affected areas, risk, tests, rollback, and policy/authorization dependencies. Approval applies only to the described scope; materially expanded scope requires renewed approval.

For work likely to affect shared interfaces, schemas/data, auth/security/privacy, workflows/infrastructure, providers/playlists, multiple workstreams, compatibility, costs, or maintenance burden, use the enhanced cross-impact request with affected owners/components, dependencies, migration/rollout, verification and rollback. Do not begin implementation while awaiting approval.

After approval, **direct-to-main is the preferred default** for bounded, tested, documented changes when repository permissions and branch protections allow it. PRs are not required by default. Re-read current main, serialize writes, run required checks, publish small atomic commits, read back the diff, inspect CI, and update canonical docs and patch notes. If direct publication is rejected, stop and ask whether the owner wants a PR; never bypass controls or automatically create a PR as fallback.

Documentation-only maintenance remains autonomous within the exact existing allowlist. A task approval does not authorize separate live provider operations, playlist writes, deployments, credentials, destructive data changes, or other irreversible operations; those need separate explicit authorization. No approval permits policy circumvention, security bypass, or PR self-merging.

**Active override:** issue #219's compliance hold remains stricter and continues to prohibit runtime/source/test/workflow changes, provider calls, workflow dispatches, playlist writes, credentials, canonical/generated data changes and retention/deletion changes. This new handshake does not lift that hold. Workers may continue only the read-only assessment/design/documentation allowed by issue #219 until the owner resolves the hold and authorizes implementation.


## Latest owner mandate — autonomous features and compliance implementation (2026-12-16)

This section supersedes all conflicting earlier approval-tier and compliance-hold wording in this file. The full current policy is [project/CHANGE_AUTHORIZATION_POLICY.md](project/CHANGE_AUTHORIZATION_POLICY.md).

- **Contained features:** workers may autonomously design, implement, test, document and commit useful, reversible, self-contained features in their own lanes without asking for each one, provided they do not affect other features, shared processes/contracts, security, provider behavior, user data, or production operations. Direct-to-main is the default when controls permit. Test, read back, inspect CI, and update docs/patch notes.
- **Cross-impact:** ask the owner "Can we do this work?" before implementing anything that may materially affect other features or shared processes. Include the affected areas, dependencies, compatibility, tests, rollout and rollback. Research and design may continue while awaiting approval.
- **Spotify compliance mandate:** the owner explicitly authorizes all workers to research, design, implement, test and publish changes reasonably necessary to make SHIT compliant with Spotify Developer Policy/Terms, including cross-cutting code, tests, workflows, schedules, storage/retention safeguards and compliant feature replacements. Do not wait for another approval merely because a necessary compliance change spans multiple features. Research each blocker and distinguish policy text, authoritative clarification, interpretation and uncertainty. Preserve data only where demonstrably compliant; any policy-required deletion must be narrow and have its exact basis documented. Do not feed Spotify Content or Spotify-derived user records into AI tools.
- **Operational boundary:** this compliance mandate authorizes repository/code/workflow changes needed for compliance, but not live provider calls/writes, playlist writes, deployments, credential operations, purchases or other external side effects; those still require separate explicit operational authorization. No bypass of platform policy or repository controls.
- **Issue #219:** its former blanket ban on source/test/workflow changes is superseded for work necessary to achieve compliance. It remains the coordinating audit and research issue. Unrelated features may proceed autonomously only when contained and not dependent on prohibited behavior.
