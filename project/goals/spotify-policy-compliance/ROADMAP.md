# Spotify Policy Compliance — Roadmap

**Status:** Active — evidence mapping and compliant redesign underway  
**Policy deadline:** 2027-01-07 for existing apps

## Milestones

1. **Source and feature inventory** — map every Spotify endpoint, persisted field, workflow trigger, data writer, downstream consumer and AI exposure without opening user records.
2. **Policy interpretation** — build official source register; separate explicit rules, likely interpretations and unresolved questions; draft Spotify clarification requests.
3. **Immediate safeguards** — identify and stop clearly prohibited new collection/analytics/storage while preserving compliant operations; record each change and test.
4. **Replacement architecture** — preserve Last.fm as historical listening truth; rebuild Library/metadata on independent sources; use Spotify only for immediate, user-authorized operations if permitted; avoid persistent Spotify Content.
5. **Implementation and tests** — implement by workstream with synthetic fixtures and exact provenance; direct-to-main where safe and permitted.
6. **Final verification** — verify workflows, permissions, storage/retention, disconnect behavior, feature availability and all unresolved external decisions. Do not claim compliance until evidence supports it.

## Workstream deliverables

- Buddy: policy source register, consolidated matrix, written Spotify questions, integrated architecture and owner digest.
- Jockey: Daily endpoint/data-flow map, HTTP 403 diagnosis from code/tests only, compliant minimum Daily design, implementation and test acceptance.
- Boots: Library/playback/playability/snapshots/analytics map, independent-source replacement, contained feature backlog and implementation.

## Non-goals / safeguards

- No Spotify-derived user records, playlist contents, listening histories or cover art in AI tools.
- No live provider calls/writes, playlist writes, deployments, credentials or purchases without separate explicit operational authorization.
- No paid APIs or new recurring costs.
- No broad data deletion. Any policy-required deletion must be narrow, provenance-aware and tied to exact official wording.
- No PR as default; use direct-to-main for tested work when repository controls permit. Never bypass branch protection.


## 2026-12-16 — Feature survival report

An initial owner-facing feature survival and recovery report is published at [FEATURE_SURVIVAL_REPORT.md](FEATURE_SURVIVAL_REPORT.md). The report is explicitly provisional until Jockey and Boots complete their source-level workaround deep dives and Buddy independently reviews the results. The current phase is report/design only; no data deletion, migration, workflow disabling or live provider operation is authorized by this report request.
