# Spotify Developer Policy Compliance
> **Roadmap:** [ROADMAP.md](ROADMAP.md) is the durable plan and next-action reference. Read it before work; update it and [ACTIONS.md](ACTIONS.md) in the same session as decisions, audits, or verification.

## Goal

Keep Spotify-connected SHIT functionality within the Spotify Developer Terms and Policy while preserving the parts of the music Library and listening analytics that can operate independently of Spotify.

## Scope

- Spotify Web API access, OAuth scopes, scheduled/manual workflows, and playlist-control surfaces.
- Spotify-derived metadata, playlist snapshots, playability observations, discovery candidates, and user data stored in repository files.
- AI-assisted development and analysis-tool data flows.
- Separation of Last.fm listening history from Spotify observations and independent-provider enrichment.
- Written clarification, operational pause decisions, retention review, and any future reactivation gate.

## Non-negotiable boundaries

- Do not implement the proposed Spotify recently-played polling importer at 30-minute intervals or any other cadence while policy review is unresolved.
- Do not add new persistent Spotify Content or use it for derived listening analytics, profiling, or AI processing.
- Do not pass Spotify Content into ChatGPT or AI coding/review tools.
- Do not dispatch Spotify-connected workflows or make live Spotify API/playlist changes as part of this compliance review.
- Do not delete existing repository records without a separate, backup-protected, owner-reviewed retention plan.
- Last.fm scrobbles remain distinct from Spotify playback, playlist membership, saved/liked state, and discovery exposure.
- Existing scheduled workflows have not been disabled by this documentation work; their live enablement and next-run behavior must be audited separately.

## Related documentation

- [Full policy and implementation review](../../../docs/SPOTIFY_DEVELOPER_POLICY_REVIEW.md)
- [Spotify API operations and recovery](../../../docs/SPOTIFY_API_OPERATIONS.md)
- [Canonical Library enrichment](../library-enrichment/README.md)
- [Spotify playability](../spotify-playability/README.md)
- [Discovery and recommendations](../discovery-recommendations/ROADMAP.md)
- [Tricky Daily](../tricky-daily/ROADMAP.md)

## Resume

Start with [ROADMAP.md](ROADMAP.md), then read the full policy review. Verify the current official Terms/Policy pages and current GitHub mainline before changing any status. Never use content-bearing Spotify records as audit input to AI tools.
