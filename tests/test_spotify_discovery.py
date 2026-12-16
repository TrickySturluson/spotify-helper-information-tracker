import json
from io import BytesIO
import tempfile
import unittest
from contextlib import ExitStack
from datetime import date
from pathlib import Path
from unittest.mock import Mock, patch

import spotify_discovery as discovery


class DiscoveryScoringTests(unittest.TestCase):
    def test_artist_diversity_selector_keeps_only_one_track_per_artist(self):
        candidates = [
            {"artist": "Artist A", "track": "Lower score", "score": 0.7},
            {"artist": "Artist B", "track": "Track B", "score": 0.8},
            {"artist": " artist   a ", "track": "Higher score", "score": 0.9},
            {"artist": "Artist C", "track": "Track C", "score": 0.6},
        ]
        selected = discovery.select_unique_artist_candidates(candidates, target_size=3)
        self.assertEqual(len(selected), 3)
        self.assertEqual(selected[0]["track"], "Higher score")
        self.assertEqual(len({discovery.norm(row["artist"]) for row in selected}), 3)

    def test_two_per_artist_is_only_a_fallback_selection_ceiling(self):
        candidates = [
            {"artist": "Artist A", "track": "A1", "score": 1.0},
            {"artist": "Artist A", "track": "A2", "score": 0.9},
            {"artist": "Artist A", "track": "A3", "score": 0.8},
            {"artist": "Artist B", "track": "B1", "score": 0.7},
            {"artist": "Artist B", "track": "B2", "score": 0.6},
            {"artist": "Artist C", "track": "C1", "score": 0.5},
        ]
        strict = discovery.select_unique_artist_candidates(candidates, target_size=6)
        fallback = discovery.select_unique_artist_candidates(candidates, target_size=6, max_per_artist=2)
        self.assertEqual(len(strict), 3)
        self.assertEqual(len(fallback), 5)
        counts = {}
        for row in fallback:
            key = discovery.norm(row["artist"])
            counts[key] = counts.get(key, 0) + 1
        self.assertLessEqual(max(counts.values()), 2)
        self.assertEqual(fallback[0]["track"], "A1")

    def test_daily_artist_search_expands_cumulatively_only_when_needed(self):
        artists = [{"artist": f"Artist {index}"} for index in range(300)]
        batches = list(discovery.iter_daily_artist_batches(artists))
        self.assertEqual([len(batch) for batch in batches], [80, 80, 140])
        flattened = [row for batch in batches for row in batch]
        self.assertEqual(flattened, artists)

    def test_daily_artist_search_uses_single_bounded_batch_when_pool_is_small(self):
        artists = [{"artist": f"Artist {index}"} for index in range(45)]
        batches = list(discovery.iter_daily_artist_batches(artists))
        self.assertEqual(batches, [artists])

    def test_spotify_artist_search_supports_alternate_result_page(self):
        sp = Mock()
        sp.call.return_value = {"tracks": {"items": []}}
        discovery.spotify_artist_tracks(sp, "Artist", offset=10)
        self.assertIn("offset=10", sp.call.call_args.args[1])

    def test_spotify_artist_search_retries_transient_server_errors(self):
        sp = Mock()
        sp.call.side_effect = [
            RuntimeError("Spotify API GET /search: HTTP 503"),
            {"tracks": {"items": [{"uri": "spotify:track:ok"}]}},
        ]
        with patch.object(discovery.time, "sleep"):
            rows = discovery.spotify_artist_tracks(sp, "Artist")
        self.assertEqual(rows[0]["uri"], "spotify:track:ok")
        self.assertEqual(sp.call.call_count, 2)

    def test_spotify_artist_search_does_not_retry_rate_limits(self):
        sp = Mock()
        sp.call.side_effect = RuntimeError("Spotify API quota/rate limit reached (HTTP 429)")
        with patch.object(discovery.time, "sleep") as sleep:
            with self.assertRaisesRegex(RuntimeError, "429"):
                discovery.spotify_artist_tracks(sp, "Artist")
        self.assertEqual(sp.call.call_count, 1)
        sleep.assert_not_called()

    def test_general_discovery_defaults_remain_unchanged_and_artist_pool_is_expanded(self):
        self.assertEqual(discovery.TARGET_SIZE, 30)
        self.assertEqual(discovery.MIN_MATCHES, 20)
        self.assertGreaterEqual(discovery.DISCOVERY_ARTISTS, 60)

    def test_lastfm_http_error_is_provider_specific_and_does_not_expose_api_key(self):
        body = json.dumps({"error": 29, "message": "Rate limit exceeded"}).encode("utf-8")
        error = discovery.urllib.error.HTTPError(
            discovery.LASTFM_URL, 403, "Forbidden", {}, BytesIO(body)
        )
        with patch.object(discovery.urllib.request, "urlopen", side_effect=error):
            with self.assertRaisesRegex(
                RuntimeError,
                r"Last.fm similar-artist lookup failed \(HTTP 403; Last.fm error 29: Rate limit exceeded\)",
            ) as raised:
                discovery._lastfm_similar({"artist": "Example Artist"}, "test-secret-api-key")
        self.assertNotIn("test-secret-api-key", str(raised.exception))
        self.assertNotIn("api_key=", str(raised.exception))

    def test_lastfm_similar_artist_requests_are_spaced_to_avoid_bursts(self):
        profiles = {
            "a": {"artist": "Seed A", "plays": 100, "status": "matched", "genres": ["rock"]},
            "b": {"artist": "Seed B", "plays": 80, "status": "matched", "genres": ["pop"]},
        }
        with patch.object(discovery, "_lastfm_similar", return_value=[]) as lookup:
            with patch.object(discovery.time, "sleep") as sleep:
                discovery.discover_similar_artists(
                    profiles, "test-key", today=date(2026, 10, 30), seed_limit=2
                )
        self.assertEqual(lookup.call_count, 2)
        self.assertEqual(sleep.call_count, 2)
        self.assertTrue(all(call.args == (discovery.LASTFM_REQUEST_INTERVAL_SECONDS,) for call in sleep.call_args_list))
        self.assertGreaterEqual(discovery.LASTFM_REQUEST_INTERVAL_SECONDS, 1.0)

    def test_similar_artists_rank_consensus_above_alphabetical_ties(self):
        profiles = {
            "a": {"artist": "Seed A", "plays": 100, "status": "matched", "genres": ["rock"]},
            "b": {"artist": "Seed B", "plays": 80, "status": "matched", "genres": ["pop"]},
            "c": {"artist": "Seed C", "plays": 60, "status": "matched", "genres": ["indie"]},
        }
        responses = {
            "Seed A": [{"name": "Zulu Artist", "match": "1.0"}, {"name": "Alpha Artist", "match": "1.0"}],
            "Seed B": [{"name": "Zulu Artist", "match": "1.0"}],
            "Seed C": [{"name": "Zulu Artist", "match": "1.0"}],
        }
        with patch.object(discovery, "_lastfm_similar", side_effect=lambda seed, key: responses[seed["artist"]]):
            with patch.object(discovery.time, "sleep"):
                rows = discovery.discover_similar_artists(profiles, "test-key", today=date(2026, 10, 30), seed_limit=3)
        self.assertEqual(rows[0]["artist"], "Zulu Artist")
        self.assertEqual(rows[0]["supporting_seeds"], 3)
        self.assertGreater(rows[0]["similarity"], rows[1]["similarity"])

    def test_daily_genre_queries_are_weighted_and_suppress_near_duplicates(self):
        profiles = {
            "a": {"artist": "Artist A", "status": "matched", "plays": 1000, "genres": ["indie rock", "indie", "shoegaze"]},
            "b": {"artist": "Artist B", "status": "matched", "plays": 500, "genres": ["indie rock", "dream pop"]},
            "c": {"artist": "Artist C", "status": "matched", "plays": 100, "genres": ["jazz"]},
            "d": {"artist": "Ignored", "status": "not_found", "plays": 9999, "genres": ["metal"]},
        }
        rows = discovery.discover_daily_genre_queries(profiles)
        genres = [discovery.norm(row["genre"]) for row in rows]
        self.assertEqual(genres[0], "indie rock")
        self.assertNotIn("indie", genres)
        self.assertNotIn("metal", genres)
        self.assertIn("jazz", genres)
        self.assertGreater(rows[0]["similarity"], 0.5)

    def test_daily_genre_batches_expand_in_bounded_groups(self):
        genres = [{"genre": f"genre {index}"} for index in range(10)]
        batches = list(discovery.iter_daily_genre_batches(genres, batch_size=4))
        self.assertEqual([len(batch) for batch in batches], [4, 4, 2])
        self.assertEqual([row for batch in batches for row in batch], genres)

    def test_spotify_genre_search_uses_documented_filter_and_retries_transient_errors(self):
        sp = Mock()
        sp.call.side_effect = [
            RuntimeError("Spotify API GET /search: HTTP 503"),
            {"tracks": {"items": [{"uri": "spotify:track:ok"}]}},
        ]
        with patch.object(discovery.time, "sleep"):
            rows = discovery.spotify_genre_tracks(sp, "indie rock", offset=50)
        self.assertEqual(rows[0]["uri"], "spotify:track:ok")
        endpoint = sp.call.call_args.args[1]
        self.assertIn("genre%3A%22indie+rock%22", endpoint)
        self.assertIn("limit=10", endpoint)
        self.assertIn("offset=50", endpoint)
        self.assertEqual(sp.call.call_count, 2)

    def test_daily_discovery_uses_local_genres_without_lastfm_credentials_or_calls(self):
        with tempfile.TemporaryDirectory() as directory:
            profiles_path = Path(directory) / "profiles.json"
            features_path = Path(directory) / "features.json"
            profiles_path.write_text(json.dumps({
                "seed": {"artist": "Seed Artist", "status": "matched", "plays": 100, "genres": ["indie rock"]}
            }), encoding="utf-8")
            features_path.write_text("[]", encoding="utf-8")
            tracks = [
                {
                    "name": f"Track {index}",
                    "uri": f"spotify:track:{index}",
                    "artists": [{"name": f"Candidate Artist {index}"}],
                    "popularity": 50,
                }
                for index in range(60)
            ]
            with ExitStack() as stack:
                genre_search = stack.enter_context(patch.object(discovery, "spotify_genre_tracks", return_value=tracks))
                stack.enter_context(patch.object(
                    discovery, "discover_similar_artists",
                    side_effect=AssertionError("Last.fm must not be called"),
                ))
                stack.enter_context(patch.object(discovery, "load_playlist_feedback", return_value={
                    "negative_keys": set(), "negative_uris": set(), "negative_artists": {},
                    "positive_artists": {}, "positive_keys": set(), "positive_uris": set(),
                    "daily_evidence": {},
                }))
                stack.enter_context(patch.object(discovery.intelligence, "track_metadata_index", return_value={}))
                stack.enter_context(patch.object(
                    discovery.intelligence, "playlist_track_metadata", return_value={"lyric_themes": []},
                ))
                stack.enter_context(patch.object(
                    discovery.listening_trends, "candidate_affinity", return_value=(0.0, "low", []),
                ))
                rows, skipped = discovery.build_discovery_recommendations(
                    Mock(), [], profiles_path=profiles_path, features_path=features_path,
                    liked_keys=set(), playlist_id=discovery.DAILY_PLAYLIST_ID, target_size=60,
                )
            self.assertEqual(len(rows), 60)
            self.assertEqual(len({row["uri"] for row in rows}), 60)
            self.assertEqual(genre_search.call_count, 1)
            self.assertTrue(all(row["discovery_genres"] == ["indie rock"] for row in rows))
            self.assertTrue(all(row["supporting_seeds"] == 0 for row in rows))
            self.assertTrue(all(row["supporting_genres"] == 1 for row in rows))

    def test_normalization_collapses_whitespace(self):
        self.assertEqual(discovery.norm("  Two   Words  "), "two words")

    def test_unheard_tracks_have_no_familiarity_penalty(self):
        self.assertEqual(discovery.familiarity_penalty(0, None, date(2026, 10, 30)), 0)

    def test_repeated_and_recent_plays_are_penalized_more(self):
        today = date(2026, 10, 30)
        one_play = discovery.familiarity_penalty(1, "2024-01-01", today)
        many_recent = discovery.familiarity_penalty(30, "2026-10-20", today)
        self.assertGreater(many_recent, one_play)

    def test_one_or_two_plays_remain_eligible(self):
        today = date(2026, 10, 30)
        penalty = discovery.familiarity_penalty(2, "2026-10-25", today)
        self.assertLess(penalty, 0.9)

    def test_missing_spotify_popularity_does_not_change_score(self):
        today = date(2026, 10, 30)
        base = {"name": "Track", "artists": [{"name": "Artist"}], "uri": "spotify:track:1"}
        without_field, *_ = discovery.candidate_score(base, 0.8, {}, set(), today)
        with_zero, *_ = discovery.candidate_score({**base, "popularity": 0}, 0.8, {}, set(), today)
        with_hundred, *_ = discovery.candidate_score({**base, "popularity": 100}, 0.8, {}, set(), today)
        self.assertEqual(without_field, with_zero)
        self.assertEqual(without_field, with_hundred)

    def test_liked_tracks_are_deprioritized_not_excluded(self):
        track = {"name": "Known", "artists": [{"name": "Artist"}], "uri": "spotify:track:1", "popularity": 50}
        normal, *_ = discovery.candidate_score(track, 0.8, {}, set(), date(2026, 10, 30))
        liked, *_ = discovery.candidate_score(track, 0.8, {}, {"artist|known"}, date(2026, 10, 30))
        self.assertLess(liked, normal)

    def test_liked_library_paginates(self):
        sp = Mock()
        sp.call.side_effect = [
            {"items": [{"track": {"name": "A", "artists": [{"name": "X"}], "uri": "spotify:track:a"}}],
             "next": "https://api.spotify.com/v1/me/tracks?limit=50&offset=50"},
            {"items": [{"track": {"name": "B", "artists": [{"name": "Y"}], "uri": "spotify:track:b"}}],
             "next": None},
        ]
        liked = discovery.liked_track_keys(sp)
        self.assertIn("x|a", liked)
        self.assertIn("spotify:track:b", liked)
        self.assertEqual(sp.call.call_count, 2)

    def test_daily_live_reconciliation_records_only_missing_tracks_and_honors_whitelist(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            baseline = root / "baseline.json"
            blacklist = root / "removed.json"
            keep_uri = "spotify:track:keep"
            removed_uri = "spotify:track:removed"
            baseline.write_text(json.dumps({
                "version": 1,
                "daily_cycle_marker": "cycle-1",
                "playlists": {discovery.DAILY_PLAYLIST_ID: [
                    {"uri": keep_uri, "name": "Keep", "artists": ["Artist"]},
                    {"uri": removed_uri, "name": "Removed", "artists": ["Artist"]},
                ]},
            }), encoding="utf-8")
            blacklist.write_text(json.dumps({
                "version": 1,
                "playlists": {discovery.DAILY_PLAYLIST_ID: {
                    "name": "Tricky Daily", "removed": [],
                    "whitelisted": [{"uri": keep_uri, "name": "Keep", "artists": ["Artist"]}],
                }},
            }), encoding="utf-8")
            result = discovery.reconcile_daily_manual_removals(
                [{"uri": keep_uri, "name": "Keep", "artists": ["Artist"]}],
                "cycle-1", baseline, blacklist, detected_at="2026-11-05T00:00:00Z",
            )
            saved = json.loads(blacklist.read_text(encoding="utf-8"))
            removed_rows = saved["playlists"][discovery.DAILY_PLAYLIST_ID]["removed"]
            self.assertEqual(result["newly_removed"], 1)
            self.assertEqual([row["uri"] for row in removed_rows], [removed_uri])
            feedback = discovery.load_playlist_feedback([], discovery.DAILY_PLAYLIST_ID, blacklist)
            self.assertTrue(discovery.is_playlist_candidate_blocked(
                "Artist", "Removed", removed_uri, feedback
            ))
            self.assertFalse(discovery.is_playlist_candidate_blocked(
                "Artist", "Keep", keep_uri, feedback
            ))

    def test_daily_live_reconciliation_skips_unaligned_stale_baseline(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            baseline = root / "baseline.json"
            blacklist = root / "removed.json"
            baseline.write_text(json.dumps({
                "version": 1, "daily_cycle_marker": "old-cycle",
                "playlists": {discovery.DAILY_PLAYLIST_ID: [
                    {"uri": "spotify:track:stale", "name": "Stale", "artists": ["Artist"]},
                ]},
            }), encoding="utf-8")
            blacklist.write_text(json.dumps({"version": 1, "playlists": {}}), encoding="utf-8")
            result = discovery.reconcile_daily_manual_removals(
                [], "new-cycle", baseline, blacklist,
            )
            self.assertEqual(result["status"], "skipped")
            self.assertEqual(result["reason"], "baseline_not_aligned")
            saved = json.loads(blacklist.read_text(encoding="utf-8"))
            self.assertEqual(saved["playlists"], {})

    def test_playlist_removed_track_is_blocked_but_artist_removal_is_soft(self):
        feedback = {
            "negative_keys": {"artist|removed song"},
            "negative_uris": {"spotify:track:removed"},
            "negative_artists": {"artist": 1},
        }
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Artist", "Removed Song", "spotify:track:other", feedback
        ))
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Artist", "Different Song", "spotify:track:removed", feedback
        ))
        self.assertFalse(discovery.is_playlist_candidate_blocked(
            "Artist", "Different Song", "spotify:track:other", feedback
        ))

    def test_readded_removed_track_remains_blocked_without_explicit_whitelist(self):
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "removed.json"
            history.write_text(
                '{"playlists":{"playlist":{"removed":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}]}}}',
                encoding="utf-8",
            )
            feedback = discovery.load_playlist_feedback(
                [{"name": "Song", "artists": [{"name": "Artist"}], "uri": "spotify:track:song"}],
                "playlist",
                history,
            )
        self.assertEqual(feedback["whitelisted_count"], 0)
        self.assertEqual(feedback["removed_count"], 1)
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Artist", "Song", "spotify:track:song", feedback
        ))

    def test_new_booze_removals_are_loaded_as_permanent_playlist_local_blocks(self):
        feedback = discovery.load_playlist_feedback([], "4diIlnF8BlgoJrwUfejf49")
        self.assertGreaterEqual(feedback["removed_count"], 8)
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Creature Feature", "The Greatest Show Unearthed",
            "spotify:track:5YEkxfNMTHkfoYlh4d1Y7b", feedback
        ))
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Creature Feature", "The Netherworld",
            "spotify:track:62EKjHgJEMoBkL2uhCVHKr", feedback
        ))

    def test_where_eagles_dare_is_loaded_from_booze_removal_history(self):
        feedback = discovery.load_playlist_feedback([], "4diIlnF8BlgoJrwUfejf49")
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Misfits", "Where Eagles Dare",
            "spotify:track:5LgiqEgpK54OfXC6947wbU", feedback
        ))

    def test_explicit_playlist_whitelist_overrides_removal(self):
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "removed.json"
            history.write_text(
                '{"playlists":{"playlist":{"removed":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}],'
                '"whitelisted":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}]}}}',
                encoding="utf-8",
            )
            feedback = discovery.load_playlist_feedback([], "playlist", history)
        self.assertEqual(feedback["whitelisted_count"], 1)
        self.assertEqual(feedback["removed_count"], 0)
        self.assertFalse(discovery.is_playlist_candidate_blocked(
            "Artist", "Song", "spotify:track:song", feedback
        ))

    def test_removed_track_stays_blocked_when_not_in_current_playlist(self):
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "removed.json"
            history.write_text(
                '{"playlists":{"playlist":{"removed":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}]}}}',
                encoding="utf-8",
            )
            feedback = discovery.load_playlist_feedback([], "playlist", history)
        self.assertEqual(feedback["removed_count"], 1)
        self.assertTrue(discovery.is_playlist_candidate_blocked(
            "Artist", "Song", "spotify:track:song", feedback
        ))

    def test_lyric_theme_affinity_rewards_playlist_theme_overlap(self):
        playlist_themes = {"vampire": 3, "murder_slasher": 2, "nightlife_clubbing": 1}
        aligned = {"themes": {"vampire": {"count": 1}, "nightlife_clubbing": {"count": 2}}}
        unrelated = {"themes": {"love_romance": {"count": 4}}}
        self.assertAlmostEqual(discovery.lyric_theme_affinity(aligned, playlist_themes), 4 / 6, places=3)
        self.assertEqual(discovery.lyric_theme_affinity(unrelated, playlist_themes), 0.0)
        self.assertEqual(discovery.lyric_theme_affinity({}, playlist_themes), 0.0)

    def test_explicit_whitelist_is_positive_track_level_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "removed.json"
            history.write_text(
                '{"playlists":{"playlist":{"removed":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}],'
                '"whitelisted":[{"artist":"Artist","name":"Song","uri":"spotify:track:song"}]}}}',
                encoding="utf-8",
            )
            feedback = discovery.load_playlist_feedback([], "playlist", history)
        track = {"name": "Song", "artists": [{"name": "Artist"}], "uri": "spotify:track:song"}
        plain, *_ = discovery.candidate_score(track, 0.8, {}, set(), date(2026, 10, 30), {})
        approved, *_ = discovery.candidate_score(track, 0.8, {}, set(), date(2026, 10, 30), feedback)
        self.assertIn("artist|song", feedback["positive_keys"])
        self.assertIn("spotify:track:song", feedback["positive_uris"])
        self.assertGreater(approved, plain)

    def test_corrupt_removal_feedback_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "removed.json"
            history.write_text("{not valid json", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "recommendation generation stopped"):
                discovery.load_playlist_feedback([], "playlist", history)

    def test_general_discovery_never_recommends_exactly_removed_track(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            profiles = Path(directory) / "profiles.json"
            features = Path(directory) / "features.json"
            profiles.write_text(json.dumps({"seed": {"artist": "Seed", "status": "matched", "genres": ["rock"]}}), encoding="utf-8")
            features.write_text("[]", encoding="utf-8")
            blocked_feedback = {
                "negative_keys": {"candidate artist|rejected song"},
                "negative_uris": {"spotify:track:rejected"},
                "negative_artists": {},
                "positive_artists": {},
                "positive_keys": set(),
                "positive_uris": set(),
                "daily_evidence": {},
            }
            track = {"name": "Rejected Song", "uri": "spotify:track:rejected",
                     "artists": [{"name": "Candidate Artist"}]}
            with patch.object(discovery, "load_playlist_feedback", return_value=blocked_feedback), \
                 patch.object(discovery, "spotify_artist_tracks", return_value=[track]), \
                 patch.object(discovery.intelligence, "track_metadata_index", return_value={}), \
                 patch.object(discovery.intelligence, "playlist_track_metadata", return_value={"lyric_themes": []}):
                with self.assertRaisesRegex(RuntimeError, "Only 0 discovery candidates"):
                    discovery.build_discovery_recommendations(
                        Mock(), [], profiles_path=profiles, features_path=features,
                        similar_artist_rows=[{"artist": "Candidate Artist", "similarity": 1.0, "supporting_seeds": 5}],
                        liked_keys=set(), playlist_id="playlist", target_size=1,
                    )


if __name__ == "__main__":
    unittest.main()


# -----------------------------------------------------------------------------
# FILE OVERVIEW
# Purpose: Protect local Daily genre discovery, Spotify candidate resolution and playlist-local feedback rules.
# Scope: Local genre ranking/search, artist diversity/fallback caps, legacy non-Daily similarity, retry behavior, familiarity and
#        liked-track penalties, exact removal blocks, explicit re-add whitelists and corrupt-state failure.
# Run: python -m unittest tests.test_spotify_discovery -v
# Related: scripts/spotify/spotify_discovery.py; scripts/spotify/spotify_daily_cycle.py;
#          docs/TRICKY_DAILY_CYCLE.md; project/goals/discovery-recommendations/ROADMAP.md.
# -----------------------------------------------------------------------------
