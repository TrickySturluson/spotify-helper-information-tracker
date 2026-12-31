# Tricky Daily

Tricky Daily is the user's daily rotating 60-track discovery playlist. Its goal is to be reliably refreshed while retaining taste relevance, meaningful variety, and strict protection of explicit user feedback.

## Scope
This workspace owns Tricky Daily candidate generation, playlist publication, cycle scheduling/recovery, Daily-specific feedback and trend context, description rotation, and operational verification. The broader playlist intelligence and safety workstream owns shared playlist-fit scoring and sequencing design.

## Non-negotiable boundaries
- Exactly 60 unique valid tracks for a successful cycle.
- Blacklist and removed-track exclusions are absolute, including forced runs and every retry/fallback.
- Reconcile whitelist/blacklist and live playlist state before each run; a stale snapshot must not reverse user decisions.
- Artist diversity may be relaxed progressively only after retrying alternatives. Never relax uniqueness or exclusions.
- Forced runs bypass the schedule gate only, not safety or verification.
- Update and read back the rotating description on successful forced and scheduled cycles.
- Last.fm scrobbles, measured Spotify playback, likes/saves, playlist exposure and removals are distinct evidence.
- Missing playback coverage and an unplayed exposed track are not automatically negative preference.
- Only the explicitly authorized Tricky Daily playlist may be written under its documented controls.

## Implementation map
| Concern | Maintained implementation / evidence |
|---|---|
| Candidate generation and 60-track assembly | scripts/spotify/spotify_daily_playlist.py |
| Cycle orchestration and recovery state | scripts/spotify/spotify_daily_cycle.py |
| Feedback learning | scripts/spotify/spotify_daily_feedback.py and assistant_data/spotify/daily_feedback.json |
| Read-only live preflight | scripts/spotify/spotify_daily_preflight.py |
| Trend context | scripts/spotify/spotify_listening_trends.py |
| Schedule and operational semantics | [TRICKY_DAILY_CYCLE.md](../../../docs/TRICKY_DAILY_CYCLE.md) |
| Future improvements and P0/P1 backlog | [TRICKY_DAILY_TODO.md](../../../docs/TRICKY_DAILY_TODO.md) |
| Automated workflows | .github/workflows/spotify-daily-*.yml |
| Regression coverage | tests/test_spotify_daily_*.py |

## Operational failure handling

Read [FAILURE_RUNBOOK.md](FAILURE_RUNBOOK.md) whenever a scheduled Daily run fails, before attempting recovery, or when taking over Daily ownership. It records the current HTTP 403 investigation, provider-diagnostic procedure, safe fallback policy, and the evidence required to declare recovery. The runbook is maintained by the current Daily owner and must be updated with every material diagnosis or repair.

## How to resume safely
1. Read the Daily roadmap, action history, and current project handoff.
2. Read the Daily TODO and cycle guide; inspect the current implementation and tests rather than assuming the docs reflect current main.
3. Inspect the latest relevant workflow runs and live preflight. Distinguish successful candidate generation, Spotify write acceptance, read-back verification, description verification and completed cycle state.
4. Inspect current live playlist contents and playlist-manager authorization/lock state before proposing a write.
5. Preview and validate the exact 60-track set, blacklist/whitelist reconciliation, deduplication, artist fallback, and description behavior.
6. Only execute a live write when explicitly authorized and all safety gates pass. Read back the live playlist and record exact evidence.
7. Update this roadmap and ACTIONS in the same session; update the cross-project handoff if priorities or blockers change.

## Evidence standard
A passing unit test does not prove a live Spotify operation. A successful API write does not prove read-back verification. A pending-verification state is not a completed cycle. Record exact commit, workflow run, test results, live snapshot/read-back and any failed step separately.

## Related work
[Playlist Intelligence & Safety](../playlist-intelligence/README.md) owns shared fit-model and sequencing behavior. Daily-specific requirements and acceptance criteria remain in this workspace, even when shared modules implement them.

## Execution and finish-line contract

The current ownership, compliance hold, bounded deliverables, implementation gates and operational acceptance criteria are maintained in [EXECUTION_CONTRACT.md](EXECUTION_CONTRACT.md). Read it before starting or resuming Daily work. It separates policy assessment, technical reliability diagnosis, future implementation and separately authorized live acceptance.

## Spotify policy survival assessment — 2026-12-25

The current automated Spotify cycle, Spotify-derived feedback observer and durable playlist snapshots remain **clarification required** or blocked under the policy effective 2027-01-07. The discovery capability itself is recoverable: see [Jockey's 2026-12-25 revalidation and alternatives](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REVALIDATION_2026-12-25.md). Recommended fallback is a Last.fm-first local planner with independent metadata and manual Spotify UI handoff. This assessment made no runtime, workflow, provider or user-data changes.


## Field-level provenance audit — 2026-12-26

Jockey's [field-provenance audit](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_PROVENANCE_AUDIT_2026-12-26.md) found that the current local curator input does not validate per-field provenance, shared candidate ingestion durably stores Spotify-origin catalogue identifiers/metadata, and the feedback/memory schemas mix independent Last.fm with Spotify-origin observations. This is a source/schema finding only; no user records were opened and no runtime or data was changed.


## 2026-12-31 policy checkpoint

Spotify's published Developer Policy and Developer Terms remain scheduled to take effect for existing applications on 2027-01-07. Jockey's latest [Daily report](../spotify-policy-compliance/JOCKEY_TRICKY_DAILY_REPORT.md) records the fresh clause review, Spotify staff-moderator guidance on III.3 and IV.3.1, and metadata-only evidence that Daily snapshot/feedback commits continued on Dec 31. No Spotify records or commit payloads were inspected, and no runtime or operational behavior was changed.
