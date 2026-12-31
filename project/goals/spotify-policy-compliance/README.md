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

Both Jockey and Boots have now published lane reports, and Buddy has independently reviewed them in the integrated [Feature Survival & Recovery Report](FEATURE_SURVIVAL_REPORT.md). The matrix is consolidated but remains a technical assessment, not Spotify approval or a compliance certification. High-risk areas include: scheduled playlist snapshots and feedback observation, Spotify playback-derived analytics, persistent Spotify playlist/catalogue records, and possible classification of SHIT's automation as an agent/assistant. These are risk findings, not final legal conclusions. The official policy and terms are effective 2027-01-07 for existing apps; they are not yet effective on the date of this review.

## Rules of evidence

Classify every conclusion as:
- **Explicit policy/terms text** — direct wording from Spotify's official policy or terms.
- **Authoritative clarification** — written answer from Spotify.
- **Likely interpretation** — evidence-based interpretation, not a formal Spotify answer.
- **Unresolved** — cannot safely conclude without clarification or additional evidence.

Do not treat community discussion as official permission. Do not claim SHIT is compliant until all affected functionality, data handling, workflows, tests and external dependencies have been verified.


## Feature survival report

The integrated report now reconciles [Jockey's Daily report](JOCKEY_TRICKY_DAILY_REPORT.md) and [Boots' Library/playback report](BOOTS_LIBRARY_SURVIVAL_REPORT.md), challenges their classifications, separates exact Spotify-derived capabilities from recoverable user needs, and records clarification questions plus a narrow unrecoverable register. No report finding authorizes deletion, migration, workflow disabling or live provider operations.


## 2026-12-22 — Boots lane update

Boots' latest Library/playback revalidation is in [BOOTS_LIBRARY_SURVIVAL_REPORT.md](BOOTS_LIBRARY_SURVIVAL_REPORT.md). It preserves the existing survival classifications and adds current policy/workflow evidence plus the next provenance and local-similarity tasks. No user records or provider operations were accessed.

## 2026-12-24 — official-source revalidation

Buddy revalidated Spotify's current Policy, Version 11 Developer Terms and the 2026-12-08 announcement. The integrated report now records the 2027-01-07 effective date, the detailed AI-assisted-development boundary (Terms IV.4.1–IV.4.4), separate IV.3.1/V.7–8 retention duties, and why Personal-tier endpoint access or Soloist does not clear SHIT's automation/analytics/archive risks. Existing feature statuses are unchanged. No Spotify-derived records, provider operations, workflow changes or data operations occurred.
## 2026-12-26 — Boots field-level provenance map

Boots published [the Library/Playback Field-Level Provenance Map](BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md). It traces the reference collector, playability observations, canonical Library aliases, playback sampler/analytics, general Last.fm similarity and the local-only freshness planner using source and workflow definitions only. It records writer/consumer joins, mixed-source risks, a proposed independent-core provenance contract and synthetic-only acceptance criteria. No user records or Spotify Content were opened; no runtime, workflow or data operations occurred.


## 2026-12-28 — Boots source revalidation

Boots added current official Spotify Policy/Terms evidence and verified MusicBrainz and ListenBrainz source/licensing constraints in [the lane report](BOOTS_LIBRARY_SURVIVAL_REPORT.md). This adds field-level licensing distinctions and warns that ListenBrainz listen data is public CC0, not private history. No Spotify data, provider operations, runtime changes or data operations occurred.

### Boots — latest lane checkpoint (2026-12-29)

Boots' next independent task is the local similar-artist replacement. The isolated design is in [BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md](BOOTS_LOCAL_SIMILARITY_DESIGN_2026-12-29.md). It preserves discovery as a capability using independently sourced artist descriptors, not Spotify-derived data or the unavailable Last.fm similarity endpoint. Implementation and synthetic tests are next; shared discovery integration remains separately gated.

## 2026-12-30 — Boots policy and source revalidation

Boots published [the 2026-12-30 Library/Playback Compliance Revalidation](BOOTS_LIBRARY_REVALIDATION_2026-12-30.md). It rechecks the current official policy/terms and the current source/workflow paths for playlist snapshots, playlist manager backups/mutations, playability, mixed-source Library identity, Spotify playback analytics, general Last.fm similarity, and the zero-provider freshness review. The addendum records exact field families and persistence paths, distinguishes explicit restrictions from unresolved interpretation, and compares independent-source/manual fallbacks. Documentation only; no runtime, workflow, provider, credential, playlist or data operation occurred.


## 2026-12-31 — Boots Last.fm access clarification

Last.fm's official-account update dated 2026-11-26 says that from 2026-12-01 only track.scrobble, track.updateNowPlaying, auth.getSession and auth.getToken remain outside the Pro requirement; ordinary read methods such as user.getRecentTracks, artist.getSimilar and tag lookups require Pro. Existing locally stored Last.fm-origin history remains locally analyzable, but no-paid-service continuity of API read-back is not assured. Preserve source separation and do not treat Last.fm as a substitute for Spotify playback metrics. See [Boots' detailed addendum](BOOTS_LIBRARY_SURVIVAL_REPORT.md).
