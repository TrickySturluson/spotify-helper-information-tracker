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


## 2026-12-16 — Jockey Daily recovery verified in current mainline documentation

- Current Daily roadmap records confirmed Last.fm HTTP 403 / error 33 ("Pro Required") on `artist.getSimilar` in run #49691320561. Last.fm's Nov 26 API update lists scrobbling, Now Playing and authentication as free exceptions; `artist.getSimilar` is not among them. This explains the 403 and means pacing/Spotify reauthentication cannot fix it.
- Jockey replaced Daily's Last.fm similarity dependency with local genre-weighted discovery using committed artist profiles and Spotify genre-filtered Search. Main commits: `468331169cc67a939b858036efcc02f0d547f1d4` and `da83fed72bca53887091389af1a3e8c9c5b87da3`. The Daily workflow no longer requires LASTFM_API_KEY.
- The roadmap records 576 tests passing, broker/security checks passing, stage-only 60-track validation, and an owner-authorized live rotation with independent read-back. A subsequent duplicate same-day live rotation was caused by a stale-tree documentation publication restoring a test trigger to cycle mode; the trigger was reset to verify-only in commit `3610bfd50756d5707995c9eb9a913b058b293556`. This is a significant process hazard and supports strict latest-main compare-and-swap writes.
- This Daily-specific replacement does not resolve the separate general-discovery `artist.getSimilar` call still present in `scripts/spotify/spotify_discovery.py`.
- Sources: Last.fm's Nov 26 update https://www.reddit.com/r/lastfm/comments/1y5yhq8/api_update_pro_will_not_be_required_to_use/ ; official Spotify policy/terms are separately mapped in POLICY_MATRIX.md.
- No additional live provider call or playlist write was performed during this compliance review.


## 2026-12-16 — Owner-requested feature survival and workaround deep dive

- Added `FEATURE_SURVIVAL_REPORT.md` as the initial owner-facing feature-by-feature survival/recovery register.
- Updated all three worker assignments: Jockey owns Tricky Daily; Boots owns Library/playback/playability/analytics/general discovery; Buddy owns independent review and consolidation.
- Immediate run requests were accepted as inline runs, not background executions. The next scheduled worker runs remain enabled; do not report the deep dive complete until their actual deliverables are inspected.
- Reporting phase boundary: no data deletion/migration, workflow disabling, playlist changes, live provider calls/writes, deployment or credential changes as part of the report.
- Status: initial evidence captured; trio technical reports and independent review pending.
