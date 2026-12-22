# SHIT Project Documentation Rules

**This file is mandatory operating guidance for every future assistant, contributor, and automation session working in this repository.** It exists so work can be resumed accurately without access to previous chat history. The repository documentation—not chat memory—is the durable source of truth.

## Documentation system identity

The documentation system's public-facing name is **SHIT Documentation & Continuity**. Its internal codename is **Babel**. Use the descriptive name in first-contact navigation, headings, and explanations; after defining the relationship, “Babel” is an acceptable concise reference. Never assume a fresh contributor or assistant knows what Babel means. The canonical explanation and scope live in [docs/BABEL.md](../docs/BABEL.md).

## Non-negotiable rule

Every substantial project/workstream must have a maintained roadmap. Every meaningful implementation, test, failure, decision, blocker, or change of direction must be reflected in the documentation during the same work session. Do not leave important project knowledge only in chat.

## Active-session brief and Buddy synchronization — mandatory

- At the start of every active SHIT work session, read and maintain [ACTIVE_SESSION_BRIEF.md](ACTIVE_SESSION_BRIEF.md).
- ChatGPT must update the brief throughout the session after every material decision, scope change, implementation/source finding, test or audit result, failure, uncertainty, or blocker. Do not wait until session end.
- Update the affected goal ROADMAP.md and ACTIONS.md in the same session; update NEXT_WORK.md, LOOSE_ENDS.md, and PROJECT_LOG.md when cross-project state or major decisions change.
- Buddy must read ACTIVE_SESSION_BRIEF.md at the start of every run, then reconcile it against checked-out source, tests, workflows, branches, and evidence. The brief never overrides newer verified evidence.
- The brief is a curated project-context bridge, not a raw chat transcript or live message channel. It must exclude unrelated personal conversations, sensitive personal details, credentials, tokens, and secret values. Buddy sees updates only after they are committed and a later run begins; updating the file does not wake or message an already-running job.

## Required reading before work

At the start of a new task or resumed session:

1. Read [project/NEXT_WORK.md](NEXT_WORK.md).
2. Read [project/LOOSE_ENDS.md](LOOSE_ENDS.md) for cross-workstream blockers and unresolved verification.
3. Identify the relevant goal folder in [project/goals/](goals/README.md).
4. Read that goal's `ROADMAP.md`, `README.md`, and `ACTIONS.md`.
5. Read any linked technical contracts, runbooks, workflow documentation, and the relevant source/tests.
6. Inspect the current branch, open PRs/issues, and latest relevant workflow runs before assuming a documented status is still current.

For a focused component with its own dedicated roadmap (for example Tricky Daily), read that roadmap too. Do not assume a prior assistant's summary is more current than the repository.

## Required documentation structure

Each major goal/workstream must have:

- `ROADMAP.md` — durable plan: purpose, user requirements, non-negotiable constraints, current verified state, milestones, outstanding tasks, acceptance criteria, blockers, and next concrete action.
- `README.md` — scope, architecture, design decisions, invariants, component links, and how to resume.
- `ACTIONS.md` — dated chronological record of meaningful work, implementation changes, tests, failures, decisions, and evidence.

The repository-level control centre must retain:

- `NEXT_WORK.md` — authoritative current handoff and next action across the whole repository.
- `LOOSE_ENDS.md` — cross-workstream unresolved items, dependencies, and verification blockers.
- `PROJECT_LOG.md` — chronological record of major project milestones and cross-cutting decisions.
- This file — the mandatory documentation process.

A small task may use an existing workstream roadmap rather than creating a new folder. A genuinely independent new project must get its own goal folder and the three required files before or as implementation begins.

## Update requirements — do this as part of the work

Update documentation whenever any of these happens:

- A task starts and changes the active priority or next action.
- Code, tests, workflows, schemas, configuration, or data contracts change.
- A test, audit, workflow, preview, live operation, or deployment is run.
- A test fails, a provider/API blocks work, a workflow is cancelled, or an assumption is disproved.
- A feature becomes implemented, partially implemented, merged, deployed, verified, deferred, or abandoned.
- A user states a new requirement, preference, constraint, or authorization boundary.
- A dependency, risk, blocker, or next step changes.

At minimum, update the relevant `ROADMAP.md` and `ACTIONS.md`. Also update `README.md` if scope, architecture, decisions, commands, or resume instructions changed. Update `NEXT_WORK.md` and `LOOSE_ENDS.md` when cross-project priority, blockers, dependencies, or status change. Add a `PROJECT_LOG.md` entry for significant milestones or cross-cutting decisions.

Do not defer these updates to a later chat. Documentation is part of completing the task, not optional cleanup.

## How to write it so a fresh assistant can continue

Use plain, explicit language. Spell out project-specific names and paths. Record:

- What the user is trying to achieve and what success looks like.
- Exact user requirements and hard constraints; distinguish preferences from invariants.
- What is implemented, where it lives, and how it is invoked.
- What is only proposed, prototyped, in a branch, in a PR, in an artifact, merged, deployed, or independently verified.
- Exact tests/audits/workflow runs and their results, including failures.
- Known gaps, risks, provider limits, credentials/configuration dependencies (never credential values), and data coverage limitations.
- The next action in executable terms, including prerequisites and what result to inspect.
- Links to source files, tests, PRs, commits, issues, and workflow runs.

Never describe a plan as implemented. Never describe a branch or artifact as published. Never call something verified without naming the evidence. Put dates and timestamps on changing measurements. Label stale measurements as historical. Record failed attempts because they prevent repeated wasted work.

## Roadmap status vocabulary

Use explicit states such as: `not started`, `planned`, `in progress`, `implemented`, `merged`, `deployed`, `verified`, `blocked`, `deferred`, and `retired`. These are not interchangeable. A merged change is not necessarily operationally verified. A successful preview is not a live write.

Use checkboxes for actionable tasks. Mark an item complete only after its acceptance criteria are met and evidence is recorded. If the implementation already exists, verify it before checking the item off.

## Completion / handoff checklist

Before ending a meaningful work session:

- [ ] Relevant roadmap reflects the current state and next action.
- [ ] Relevant action log records files, decisions, tests, exact results, failures, and links.
- [ ] README/design docs updated if the architecture or operating instructions changed.
- [ ] Cross-project handoff and loose-ends register updated if priorities/blockers changed.
- [ ] No plan is presented as completed without evidence.
- [ ] A fresh assistant can resume by reading the documented next action without asking the user to reconstruct the conversation.

## Rule for future assistants

If documentation is missing, incomplete, contradictory, or stale, repair it before or while proceeding. Do not silently ignore this standard. When the user gives a new requirement, preserve it in the appropriate roadmap and related contract. The user's explicit direction overrides an older plan; record the change and its implications.

**This standard applies to every current and future workstream in SHIT, including Tricky Daily, playlist intelligence/sorting, playlist management and safety, discovery/recommendations, playback tracking, Last.fm analytics, Library migration/enrichment, metadata retries/freshness, playability, health/maintenance, confidence verification, and documentation/maintainability.**

## Mandatory daily Buddy verification gate

Every SHIT-related ChatGPT conversation must begin with a lightweight check of the scheduled SHIT Buddy automation and its latest run result. Use `America/New_York` to determine the current date.

- If no successful, report-bearing run has completed for the current Eastern date, report **Buddy pending today** (or the exact failure/blocker). Repeat only a lightweight status check on subsequent SHIT conversations until today's run completes.
- After a successful run appears, inspect its report and publication commit(s), confirm they landed on current `main`, and verify any reported checks. Do not require a PR or per-run approval for allowlisted documentation commits. Perform periodic independent audits and investigate suspicious, out-of-scope, or materially consequential changes.
- Record the Eastern date, run ID, publication commit SHA(s) (or no-write result), report outcome, audit status if sampled, and remaining blocker in `ACTIVE_SESSION_BRIEF.md`.
- On later SHIT conversations that day, skip repeated full inspection when the run ID matches the recorded checkpoint. Investigate new commits or material check/failure changes when an anomaly or out-of-scope path is indicated; routine commits do not require per-change approval.
- Failed or incomplete runs do not count. This is conversation-triggered checking, not continuous background monitoring.

## Autonomous documentation publication authority — ChatGPT and Buddy

The user has authorized both ChatGPT and Buddy to publish routine, verified documentation-only maintenance without per-change user review. Buddy's direct-write authority is limited to Markdown under `docs/`, Markdown under `project/`, and root `AGENTS.md`; it does not grant general repository or product authority.

**Within scope after independent review:** Markdown documentation; workstream roadmaps, READMEs, and ACTIONS; project handoffs, indexes, logs, and source/operational explanations; and narrowly scoped documentation-contract tests needed to enforce a documentation invariant.

Before publishing, ChatGPT and Buddy must inspect the complete proposed change; verify claims against current source, tests, workflows, and GitHub evidence; check links, indexes, and cross-document consistency; run relevant safe checks; read every changed file back; and record exact evidence and remaining uncertainty. Buddy normally publishes allowlisted Markdown directly to `main` using fresh file SHAs and small auditable commits. If GitHub rejects a direct write, stop and report the blocker; do not bypass branch protection. ChatGPT must not impersonate Buddy.

**Outside scope; separate user authorization required:** runtime/product code or behavior; Spotify, Last.fm, or other provider operations; playlist changes; canonical or generated user data; workflow logic or triggers; repository permissions; secrets or credentials; security controls; dependency manifests; irreversible or ambiguous side effects; and changes whose scope cannot confidently be classified as documentation-only. When uncertain, hold the change and ask for the specific authorization needed.

Buddy is an autonomous documentation publisher within the exact allowlist above. It may not directly change tests, source/scripts, workflows, dependencies, configuration, generated/canonical data, or any non-Markdown file. Out-of-scope code may be proposed in a PR, but Buddy must not approve, mark ready, close, merge, or self-merge it.

ChatGPT may continue other explicitly authorized SHIT workstreams while Babel proceeds in parallel. Buddy remains focused on Babel. Every active workstream must maintain its roadmap and action log in the same session and obey its own safety and authorization boundaries. Routine documentation updates do not require user review; report material publications and blockers. The user retains authority over operational changes and any expansion of this policy.


## Owner-approved implementation handshake and direct-to-main publication

For non-documentation implementation, follow [the Change Authorization & Direct-to-Main Policy](CHANGE_AUTHORIZATION_POLICY.md). The responsible worker must first ask **"Can we do this work?"** with the concrete scope, user benefit, impact surface, risks, tests, rollback, and policy dependencies, then wait for explicit owner approval. Cross-workstream or shared-contract changes require an enhanced impact map. Approval is task- and scope-specific; stop and ask again if the impact expands.

After approval, direct-to-main is preferred for bounded, tested, documented work when repository controls permit it; a PR is not the default. Serialize writes, verify current main and file SHAs, run relevant checks, publish an atomic commit, read it back, inspect CI, and update workstream docs and patch notes. If direct publication is blocked, stop and ask before choosing a PR. Never bypass branch protections or required checks. Documentation-only work remains autonomous only within its established allowlist.

Separate production/provider actions, playlist writes, deployments, credentials, destructive changes and irreversible data operations still need separate explicit authorization. Stricter workstream holds override this policy. Issue #219's current compliance hold continues to prohibit runtime/source/test/workflow changes and provider/playlist operations until resolved; this policy does not lift it.


## Latest owner mandate — autonomous features and compliance implementation (2026-12-16)

This section supersedes all conflicting earlier approval-tier and compliance-hold wording in this file. The full current policy is [the Change Authorization Policy](CHANGE_AUTHORIZATION_POLICY.md).

- **Contained features:** workers may autonomously design, implement, test, document and commit useful, reversible, self-contained features in their own lanes without asking for each one, provided they do not affect other features, shared processes/contracts, security, provider behavior, user data, or production operations. Direct-to-main is the default when controls permit. Test, read back, inspect CI, and update docs/patch notes.
- **Cross-impact:** ask the owner "Can we do this work?" before implementing anything that may materially affect other features or shared processes. Include the affected areas, dependencies, compatibility, tests, rollout and rollback. Research and design may continue while awaiting approval.
- **Spotify compliance mandate:** the owner explicitly authorizes all workers to research, design, implement, test and publish changes reasonably necessary to make SHIT compliant with Spotify Developer Policy/Terms, including cross-cutting code, tests, workflows, schedules, storage/retention safeguards and compliant feature replacements. Do not wait for another approval merely because a necessary compliance change spans multiple features. Research each blocker and distinguish policy text, authoritative clarification, interpretation and uncertainty. Preserve data only where demonstrably compliant; any policy-required deletion must be narrow and have its exact basis documented. Do not feed Spotify Content or Spotify-derived user records into AI tools.
- **Operational boundary:** this compliance mandate authorizes repository/code/workflow changes needed for compliance, but not live provider calls/writes, playlist writes, deployments, credential operations, purchases or other external side effects; those still require separate explicit operational authorization. No bypass of platform policy or repository controls.
- **Issue #219:** its former blanket ban on source/test/workflow changes is superseded for work necessary to achieve compliance. It remains the coordinating audit and research issue. Unrelated features may proceed autonomously only when contained and not dependent on prohibited behavior.


## Universal tracked-directory README requirement — owner mandate 2026-12-16

Every directory represented in the active `main` Git tree must contain its own folder-specific `README.md`, including nested source, test, workflow, compatibility, documentation, project, and data-family directories. A parent README does not substitute for a child directory's landing page. The sole excluded location is the owner-controlled dated preservation archive under `project/archive/**`; it is read-only and must never receive a README or any other write. Do not inventory other branches as publication targets, and do not include untracked runtime/cache directories.

Maintain a machine-checkable inventory derived from the active tracked Git tree, recording each directory and whether its direct child `README.md` exists. A full audit must enumerate subtrees without relying on a truncated recursive-tree response. The documentation contract must fail for any tracked non-archive directory lacking its own README. For generated-data families, inspect generator and cleanup behavior before adding documentation; never alter generated records or assume a README is safe from cleanup. Folder READMEs describe schemas, owners, code paths and provenance only—never copy Spotify Content or Spotify-derived user records into them.
