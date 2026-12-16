# Spotify Developer Policy Compliance — Actions & Evidence

Newest entries first.

## 2026-12-16 — Initial Terms/Policy and source-path review

- **Purpose:** assess whether the proposed 30-minute Spotify recently-played importer and existing Spotify-connected SHIT features can proceed.
- **Official sources:** Spotify Developer Terms (page last updated 2026-12-08) and Spotify Developer Policy (effective 2027-01-07); see [the detailed review](../../../docs/SPOTIFY_DEVELOPER_POLICY_REVIEW.md).
- **Repository base:** main commit `14141cebf037ab84e06d26774ec4908621362f3d`.
- **Source-path audit:** identified Spotify reference-library snapshots, canonical Library sync, market-aware playability observations, Tricky Daily catalogue search/playlist automation, playlist controls/feedback, discovery intake, and scheduled workflows. The inventory is initial, not a complete endpoint-by-endpoint audit.
- **Decision:** do not implement any recently-played importer; do not add new Spotify-derived persistent Library content or AI analysis while the policy gate is unresolved. Premium does not override Developer Terms/Policy restrictions.
- **Data handling caution:** a GitHub commit-diff response surfaced existing Spotify-derived record fields in the AI review context. No Spotify API request was made. Treat this as a possible AI-tool handling concern; avoid further content-bearing record retrieval pending written clarification.
- **Operational limitation:** this documentation review did not disable existing workflows, change triggers/permissions, call Spotify, write playlists, rotate credentials, or delete repository data. Existing scheduled workflows may still run; their live state and next execution must be audited separately.
- **Verification:** source/docs were inspected; official Terms/Policy pages were checked. No runtime tests or provider operations were performed because the change is documentation-only.
- **Next:** obtain written Spotify clarification; decide whether to pause existing Spotify-connected workflows before 2027-01-07; complete content-free endpoint/workflow inventory; plan provider-provenance and retention review.
