# SHIT Change Authorization & Direct-to-Main Policy

**Owner direction:** 2026-12-16  
**Status:** Active governance policy; subordinate to repository security controls and any stricter workstream hold.

## Purpose

Reduce branch and pull-request overhead without giving workers open-ended authority. Workers should prepare a clear, bounded request, ask **"Can we do this work?"**, wait for the owner's approval, then carry out the approved task efficiently—preferably as a small, tested direct commit to `main`.

The owner approves the work before implementation, not every individual command or commit. Approval is scoped to the proposal and its stated boundaries.

## 1. The authorization handshake

Before starting any non-documentation implementation that changes source code, tests, runtime behavior, data contracts, dependencies, workflows, configuration, or user-visible behavior, the responsible worker must publish a concise authorization request.

Use this format:

> **Can we do this work?**
> - **Task / user benefit:** what problem it solves and why it matters.
> - **Proposed scope:** exact components/files and intended behavior.
> - **Impact surface:** what other workstreams, interfaces, data, workflows, users, or services could be affected; explicitly say "none identified" only after checking.
> - **Risk / approval tier:** contained or cross-cutting, with rationale.
> - **Validation:** tests/checks and success criteria.
> - **Recovery:** rollback/revert approach and any irreversible effects.
> - **Policy / authorization dependencies:** providers, privacy, security, credentials, production operations, costs, or external permissions.
> - **Estimated size:** small / medium / large and dependencies.

Then wait. A clear affirmative response from the repository owner authorizes only the stated task and scope. Silence, a worker's own recommendation, a green CI run, or a prior approval for a different task is not authorization. If implementation reveals a materially wider impact or changes the proposed scope, stop and ask again.

Workers may continue independent research, documentation, test design with isolated fixtures, and other explicitly permitted preparation while approval is pending. They must not begin the gated implementation.

## 2. Impact classification

### Contained change — standard "Can we do this work?" request

A change is contained only when it has a narrow owner/workstream, limited files and dependencies, no shared contract or data semantics change, no external side effects, a clear test strategy, and a straightforward rollback.

Examples may include a bounded bug fix, a local reliability improvement, or an isolated internal refactor. Even these implementation changes require the task-level owner approval described above unless they are documentation-only work within an existing explicit allowlist.

### Cross-cutting / materially impactful — enhanced request

Ask explicitly before any work likely to affect other areas. Treat as cross-cutting if it touches or could alter:
- shared APIs, interfaces, schemas, canonical data, data provenance, migrations or retention;
- authentication, credentials, security, privacy, permissions or trust boundaries;
- workflow triggers, schedules, deployment, infrastructure or dependencies;
- Spotify/Last.fm/other provider behavior, playlist selection/publication or user-feedback semantics;
- more than one goal/workstream, shared libraries, common automation, or downstream consumers;
- cost, ongoing maintenance burden, reliability guarantees, or backwards compatibility.

The enhanced request must include an impact map: affected components and owners, compatibility risks, migration/rollout stages, test coverage, monitoring/verification, rollback, and what is deliberately out of scope. Prefer breaking the work into independently testable milestones. Do not treat approval of a design discussion as approval to implement it.

### Documentation-only exception

Buddy (and ChatGPT where explicitly authorized) may continue routine, verified Markdown documentation maintenance within the existing exact allowlist without asking for every edit. This does not authorize product behavior, code, workflow, data, or operational changes.

## 3. After approval: direct-to-main by default

For an approved, bounded implementation:
1. Re-read the current `main` head and target files immediately before editing; serialize writes and check for concurrent worker commits.
2. Work only within the approved scope. Keep the change small and atomic.
3. Run the relevant tests, lint/type/security checks and documentation updates. Do not publish code if required checks fail or cannot be run; report the blocker.
4. Commit directly to `main` when repository permissions and branch protections permit. Use a descriptive commit message and preserve history.
5. Read the changed files back, verify the exact commit/diff, and inspect applicable CI. Report test names/results and any uncertainty.
6. Update the workstream `ACTIONS.md` / `ROADMAP.md`, `NEXT_WORK.md` as needed, and the owner-facing `PATCH_NOTES.md`.

Direct-to-main is the preferred publication route after approval; a pull request is not the default for routine implementation. Do not create a branch or PR merely out of habit.

Never bypass branch protection, required checks, reviews, permissions or rulesets. Never force-push, rewrite history, amend another worker's commit, or overwrite concurrent work. If direct publication is rejected, stop and report the exact blocker. Do not automatically fall back to a PR; ask the owner whether to use a reviewable PR or another permitted route. A PR may still be appropriate where a specific technical safeguard or review requirement genuinely calls for it, but explain why before creating it.

## 4. Work that still needs separate, specific authorization

A task approval does not automatically authorize live or irreversible operations. The following always need a separate, explicit approval naming the operation and its scope, even if related code work was approved:
- production/provider API calls or writes, live playlist changes, data export/transfer or scheduled collection;
- deployments, credential/secret creation or mutation, OAuth/consent actions;
- destructive/irreversible data changes, migrations, retention/deletion, or changes to canonical/generated user data;
- paid services, purchases, or new recurring costs.

Some actions may remain prohibited by provider policy or platform rules even if requested. No approval authorizes policy circumvention, secret disclosure, security bypass, branch-protection bypass, or worker self-merging/closing/approving PRs.

## 5. Active holds override this policy

A workstream's stricter hold takes precedence. In particular, issue [#219 — Audit SHIT features and design compliant replacements](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219) currently prohibits provider calls, scraping, workflow dispatches, playlist writes, new scheduled collection, runtime/source/test/workflow changes, credential changes, canonical/generated user-data changes, and retention/deletion changes during the compliance assessment.

Therefore this policy does **not** currently authorize Jockey or Boots to resume implementation. They may continue only the read-only assessment, design and documentation explicitly permitted by issue #219. Once the hold is resolved, the owner must authorize the next implementation phase; workers must not infer that the end of an investigation is blanket approval.

## 6. Continuous task pickup and patch notes

After completing an authorized task, each worker must:
- record the evidence and update its own canonical documentation;
- update the ordered queue and select the next highest-priority task in its own lane;
- if that task requires implementation approval, prepare the "Can we do this work?" request and then continue independent permitted preparation rather than silently starting it;
- avoid duplicate work and respect single-owner assignments;
- add a concise patch-note entry with honest status.

Buddy reviews documentation, checks impact classification and queue consistency, and prepares a digest for the owner. Patch notes must distinguish:
- **Shipped:** committed to `main`, with commit and checks.
- **In progress:** approved work underway.
- **Needs approval:** request waiting for owner decision.
- **Blocked / deferred:** exact blocker and unblocking condition.

A direct commit is not proof of production behavior. A passing test is not proof of live provider acceptance. No worker may mark a proposal as shipped before the evidence supports it.
