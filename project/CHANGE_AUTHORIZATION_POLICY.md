# SHIT Autonomous Delivery, Cross-Impact Approval & Spotify Compliance Mandate

**Owner direction:** 2026-12-16  
**Status:** Active. This policy supersedes older approval-tier and compliance-hold wording where they conflict.

## 1. The goal

The workers should deliver useful, self-contained improvements continuously, without requiring the owner to supervise every small feature. Direct commits to `main` are the default publication route when repository controls permit. The owner is brought in when a proposed change could materially affect other features, shared processes, data, security, or operations.

## 2. Autonomous implementation is allowed for contained work

Workers may independently select, design, implement, test, document, and publish **contained, reversible improvements** in their assigned workstream without asking for individual approval, provided all of the following are true:

- The change has a clear user benefit and a narrow, identifiable scope.
- It does not change shared interfaces, shared data contracts, canonical data semantics, or behavior relied on by another feature/workstream.
- It does not materially alter another feature, workflow, schedule, provider integration, security boundary, user data, or production operation.
- It is testable, documented, auditable, and has a straightforward rollback.
- It stays within the worker's assigned ownership and repository permissions.
- It does not conflict with an active compliance, security, or other explicit hold.

Examples include isolated new features, self-contained quality-of-life improvements, local bug fixes, internal refactors with behavior-preserving tests, and isolated tests or diagnostics. "More features" is encouraged when they are useful and genuinely isolated; do not invent filler or ship untested novelty.

Workers should maintain an idea backlog, prioritize by user value/effort, and pick the next ready contained task after finishing work. Do not wait idle for the owner when another safe, independent task is available.

## 3. Ask first when other areas or shared processes may be affected

Before implementing a change that could materially affect another feature or process, the worker must ask the owner **"Can we do this work?"** and wait for explicit approval.

Treat as cross-impact if the change touches or could alter:
- shared libraries, interfaces, APIs, schemas, data models, canonical/generated data, migrations or retention;
- behavior or assumptions used by multiple features/workstreams;
- authentication, credentials, security, privacy, permissions or trust boundaries;
- workflow triggers, schedules, CI, deployments, infrastructure or dependencies;
- Spotify/Last.fm/other provider integrations, playlist selection/publication, feedback semantics or data provenance;
- more than one workstream, downstream consumers, compatibility guarantees, cost or ongoing maintenance burden.

The request must explain user benefit, exact scope, affected features/processes and owners, compatibility/dependency risks, test and rollout plan, monitoring/verification, rollback, and what is excluded. Prefer splitting cross-cutting work into safe independent components. Research, code reading, isolated fixture tests and design may continue while approval is pending; do not implement the gated cross-impact portion.

Approval is task- and scope-specific. If implementation reveals wider impact than expected, stop and ask again. Silence is not approval.

## 4. Direct-to-main delivery

For autonomous contained work and explicitly approved cross-impact work:
1. Re-read the latest `main` head and relevant files immediately before editing.
2. Serialize writes and check for concurrent worker commits.
3. Make small, atomic, descriptive commits directly to `main` when permissions and branch protection allow.
4. Run relevant tests, lint/type/security checks and documentation checks before publishing. Do not publish code when required checks fail or cannot be run; report the blocker.
5. Read changed files back, verify the exact commit/diff, inspect applicable CI, and update the workstream README/ROADMAP/ACTIONS, `project/NEXT_WORK.md` and `project/PATCH_NOTES.md` as appropriate.
6. Report commit, tests, CI evidence and remaining uncertainty.

PRs are not the default. Use a PR only when a real repository safeguard or technical review requirement calls for one, or the owner explicitly chooses one. If direct publication is rejected, stop and ask before choosing another publication route. Never bypass branch protection, required checks, reviews or permissions; never force-push, rewrite history, overwrite concurrent work, or self-merge/close/approve PRs.

## 5. Explicit owner mandate: make SHIT compliant with Spotify policy

The owner grants the workers standing authority to research, design, implement, test, document and publish the changes reasonably necessary to bring SHIT into compliance with applicable Spotify Developer Policy and Developer Terms, and to keep it compliant. This is an explicit exception to the normal ask-first rule for cross-cutting changes: **do not wait for another owner approval merely because a necessary compliance fix touches multiple features or shared processes.**

This mandate includes, when supported by policy research and necessary for compliance:
- auditing all affected features, data flows, endpoints, collection methods, workflows, storage, processing, retention and AI/tool exposure;
- obtaining and recording authoritative policy interpretations and identifying unresolved questions;
- stopping or disabling prohibited collection, scraping, processing, storage, transfer, analytics, or automation;
- changing code, schemas, workflows, schedules, permissions and architecture to prevent prohibited behavior;
- redesigning or replacing affected features while preserving compliant user value where possible;
- implementing compliant retention/deletion controls where policy clearly requires them;
- adding tests, guardrails, documentation, migration plans and compliance verification.

The workers must research their own task-specific policy questions rather than treating uncertainty as a permanent blocker. For each question, distinguish explicit policy text, authoritative written clarification, reasonable interpretation, and unresolved uncertainty. Seek clarification from Spotify where the answer materially changes the design and an appropriate channel exists. Do not represent silence or community speculation as official approval. Where a feature cannot safely operate under the documented rules, disable or constrain the non-compliant behavior and propose a compliant replacement rather than leaving a known violation running.

### Compliance safeguards

- The mandate is to achieve compliance, not to preserve every existing feature at any cost. However, preserve user value and existing data wherever doing so is demonstrably compliant.
- Do not inspect or ingest Spotify-derived user records, playlist contents, listening histories, cover art or other Spotify Content into AI tools during the audit/development process. Use source code, schemas, synthetic fixtures, policy text and permitted documentation.
- Keep Last.fm data and Spotify-derived data clearly separated by provenance. Do not assume Last.fm is covered by Spotify's rules, or use it as a proxy to reconstruct prohibited Spotify data.
- Do not send Spotify Content or Spotify-derived personal data to AI services for analysis, development, enrichment or training.
- A policy-driven retention/deletion change is authorized only when the team records the exact policy basis, affected data classes, provenance, scope, alternatives considered, and why retention is not permitted. Use the narrowest required change; do not perform broad cleanup for convenience. Do not create a backup that would itself violate the same retention restriction.
- No worker may bypass policy, user consent, platform restrictions, repository security or access controls. If policy is genuinely ambiguous, apply a conservative interim safeguard to stop potentially prohibited new processing while researching/asking for clarification.
- Production provider calls, live playlist writes, credential rotation, deployments and other external side effects are not automatically authorized by this mandate. They require separate operational authorization unless an already documented, narrowly scoped operational permission expressly covers the action. Compliance code and workflow changes can be implemented without a live provider call; live validation must be planned separately.
- No purchase, paid API or new recurring cost is authorized.

## 6. Compliance research and work clearance

Every worker must investigate the policy and technical constraints relevant to its own lane. For each blocked task:
1. Identify the exact blocker and the source that created it.
2. Research the applicable official policy/terms and current implementation paths without reading protected user records.
3. Determine whether the task is prohibited, allowed with constraints, or genuinely unresolved.
4. Identify a compliant implementation, a feature-reduced alternative, or a safe disablement.
5. Record evidence, confidence, assumptions, unanswered questions, and any request for authoritative clarification.
6. If the work is covered by the compliance mandate and no external operational approval is required, proceed with implementation and tests.
7. If an action falls outside the mandate or requires separate live operational authorization, isolate that action and continue all independent work.

The old blanket implementation hold under issue #219 is superseded by this mandate. Issue #219 remains the coordinating assessment and audit record, but is no longer a reason to prohibit compliance-related source/test/workflow changes that this mandate expressly authorizes.

## 7. Separate operational authorization still applies

The compliance mandate does not itself authorize live Spotify/Last.fm API calls, playlist writes, data exports/transfers, deployments, credential/secret creation or rotation, purchases, or other external/irreversible operations. Those require separate explicit authorization naming the exact operation and scope, unless an existing explicit permission already covers it. No authorization permits policy circumvention, security bypass, secret disclosure, branch-protection bypass, or unauthorized access.

## 8. Worker ownership, task pickup and patch notes

- Buddy owns documentation standards, cross-project queue coordination, compliance evidence consolidation, policy source register, decision log and owner-facing digest. Buddy may review all work for clarity and documentation quality, but cannot grant owner approval.
- Jockey owns Tricky Daily and its compliance redesign/reliability work.
- Boots owns its assigned general engineering lane and its compliance audit/replacement proposals, plus a deduplicated backlog of self-contained features.
- Each worker documents its own technical work in the relevant README/ROADMAP/ACTIONS and updates the shared queue.
- After a deliverable, pick the next highest-priority ready task in the same lane. Do not take over another worker's active task.
- Patch notes distinguish **Shipped** (committed to main and checks verified), **In progress**, **Needs owner approval** (cross-impact non-compliance work), and **Blocked / deferred**. Tests are not proof of live provider acceptance.

## 9. Current priorities

1. Complete the Spotify policy audit and implement the necessary compliance safeguards/replacements under the standing mandate.
2. Restore Tricky Daily's compliant core and diagnose its reliability failures.
3. Continue other permitted, independent engineering and contained feature work; do not let the compliance investigation prevent unrelated safe improvements.
4. Defer features that rely on prohibited collection, long-term Spotify Content storage, prohibited analytics, or unapproved external operations until a compliant design is proven.
