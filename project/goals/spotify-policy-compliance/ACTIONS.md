# Spotify Policy Compliance — Actions

## 2026-12-16 — Owner standing mandate and initial source audit

- Owner explicitly authorized cross-cutting repository/code/workflow changes necessary to make SHIT compliant; this supersedes the former blanket hold on implementation under issue #219.
- Owner also authorized autonomous, contained feature work in each worker's own lane; cross-impact non-compliance features still require owner approval.
- Read official Spotify Developer Policy and Developer Terms. Both state effective date 2027-01-07 for existing developers/apps. Official sources:
  - https://developer.spotify.com/policy
  - https://developer.spotify.com/terms
  - https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers
- Source-only review identified high-risk implementation paths: Daily scheduled cycle, Daily feedback observation, Daily snapshot refresh, reference-library scheduled snapshot collection, Spotify playback tracker and derived playback analytics, persistent Spotify IDs/playability observations in the Music Library, and playlist-fit analytics.
- Jockey evidence: Daily implementation paths documented in project/goals/tricky-daily/README.md and ROADMAP.md; source files include scripts/spotify/spotify_daily_playlist.py, spotify_daily_cycle.py, spotify_daily_feedback.py, spotify_discovery.py. The current 403 working diagnosis is a Last.fm similarity request in scripts/spotify/spotify_discovery.py::_lastfm_similar(); exact provider code remains unconfirmed and no live request was made.
- Boots evidence: scripts/spotify/spotify_reference_library.py writes catalog, snapshots, history and playability observations; .github/workflows/spotify-reference-library.yml schedules daily collection. scripts/spotify/spotify_playback_tracker.py polls /v1/me/player and writes playback_data/segments.jsonl; scripts/analytics/build_playback_analytics.py aggregates listening time by track/artist/day/month. scripts/music/music_library.py persists Spotify IDs and playability observations.
- Buddy deliverable: this initial matrix and official-source register are the shared starting point. Further lane-specific inspection and written clarification remain in progress.
- No Spotify-derived user records or playlist contents were opened. No provider calls, playlist writes, deployments, credential changes, data deletion or runtime modifications were made in this initial source review.
