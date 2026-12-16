# Spotify Policy Compliance

> **Roadmap:** [ROADMAP.md](ROADMAP.md) · **Evidence matrix:** [POLICY_MATRIX.md](POLICY_MATRIX.md) · **Feature survival report:** [FEATURE_SURVIVAL_REPORT.md](FEATURE_SURVIVAL_REPORT.md) · **Action log:** [ACTIONS.md](ACTIONS.md)

## Goal

Make SHIT's Spotify-connected functionality compliant with the Spotify Developer Policy and Developer Terms effective for existing apps on 2027-01-07, while preserving as much independent, user-valued functionality as the rules allow.

## Authority

The owner granted the trio standing authority on 2026-12-16 to research, design, implement, test, document and publish changes reasonably necessary for compliance, including cross-cutting repository/code/workflow/storage safeguards and compliant feature replacements. See [Change Authorization Policy](../../CHANGE_AUTHORIZATION_POLICY.md) and [issue #219](https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219).

This authority does not cover live Spotify/Last.fm API calls or writes, live playlist changes, deployments, credentials, purchases or other external side effects; those require separate explicit operational authorization. No Spotify Content or Spotify-derived user records may be placed into AI tools during development.

## Ownership

- **Buddy:** consolidated policy matrix, official source register, decision log, written clarification questions, cross-workstream architecture, docs review and owner digest.
- **Jockey:** Tricky Daily policy mapping, compliant replacement, and bounded reliability diagnosis.
- **Boots:** Library, playback, playability, playlist snapshots and analytics mapping, plus compliant replacements and independent contained feature backlog.
- Each author owns their technical evidence and maintains their own ROADMAP/ACTIONS in their lane.

## Current status

The assessment is underway. The initial source review identifies high-risk areas: scheduled playlist snapshots and feedback observation, Spotify playback-derived analytics, persistent Spotify playlist/catalogue records, and possible classification of SHIT's automation as an agent/assistant. These are risk findings, not final legal conclusions. The official policy and terms are effective 2027-01-07 for existing apps; they are not yet effective on the date of this review.

## Rules of evidence

Classify every conclusion as:
- **Explicit policy/terms text** — direct wording from Spotify's official policy or terms.
- **Authoritative clarification** — written answer from Spotify.
- **Likely interpretation** — evidence-based interpretation, not a formal Spotify answer.
- **Unresolved** — cannot safely conclude without clarification or additional evidence.

Do not treat community discussion as official permission. Do not claim SHIT is compliant until all affected functionality, data handling, workflows, tests and external dependencies have been verified.


## Feature survival report

The initial owner-facing [Feature Survival & Recovery Report](FEATURE_SURVIVAL_REPORT.md) separates the Spotify-dependent implementation from the user-visible capability and records practical redesign candidates. Its classifications are provisional pending Jockey's and Boots' source-level reports and Buddy's independent review. Do not treat an initial risk classification as permission to delete data, disable a workflow or retire a feature.
