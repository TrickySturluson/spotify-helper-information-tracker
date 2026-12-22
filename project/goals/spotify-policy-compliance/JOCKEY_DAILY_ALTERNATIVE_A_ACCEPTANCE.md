# Jockey — Daily Alternative A synthetic acceptance specification

**Date:** 2026-12-22  
**Owner:** Jockey  
**Purpose:** Define a testable local-first Daily planner and human-mediated Spotify UI handoff without reading Spotify Content, invoking Spotify APIs, or changing production behavior.

## Scope and safety boundary

Alternative A is a planner for a proposed 60-item discovery queue built exclusively from independently sourced/local inputs. It does not connect to Spotify, resolve Spotify track IDs/URIs, inspect a Spotify playlist, observe likes/playback/removals, or publish changes. A human may separately use Spotify's own UI to search and curate suggestions; this document does not assert that automated or user-triggered Spotify API use is permitted.

Synthetic fixtures below are invented test data. No Spotify-derived user records or Spotify Content are valid planner inputs.

## Data contract

Allowed input classes:

- Independently sourced artist identity and genre/tag evidence, with provider, license/terms reference, retrieval date, and source identifier.
- Last.fm scrobble-derived artist/title evidence only when the source is explicitly marked `lastfm_scrobble`; never relabel it as Spotify playback or Spotify playlist exposure.
- User-authored local preferences: allow/deny artist, normalized artist/title exclusion, explicit whitelist, preferred genre weights, and manual notes.
- Independent track identity where available (e.g. MusicBrainz recording/release identifiers); otherwise normalized artist/title text with an ambiguity flag.
- Synthetic fixtures.

Forbidden input/output fields:

- Spotify URI/ID, Spotify track/artist/album metadata, playlist IDs or item lists, snapshot IDs, descriptions, saved/liked status, Spotify playability/market observations, Spotify playback events, Spotify-derived candidate history, or any Spotify Content copied from an export/API response.
- Fields that claim Last.fm scrobbles are Spotify plays, or infer Spotify preference from Spotify exposure/removal/likes.
- Any payload intended for automatic Spotify API submission.

Every evidence record must carry a source enum, source reference, observed-at timestamp (if applicable), and a provenance note. Unknown provenance fails closed.

## Planner behavior and acceptance criteria

1. **Deterministic 60-item plan:** Given sufficient eligible independent candidates, return exactly 60 unique independent identities. If fewer than 60 exist, return an explicit shortfall; never pad with Spotify lookups.
2. **Identity uniqueness:** Prefer MusicBrainz recording IDs when available. Otherwise use normalized artist/title keys and report ambiguous collisions. Do not use Spotify URI as a durable identity.
3. **Artist diversity:** Attempt one candidate per primary artist before relaxing diversity. Relax only artist-count constraints, never hard exclusions or identity uniqueness. Record each relaxation.
4. **Hard exclusions:** User-authored deny rules always win, including fallback/retry. A whitelist may only clear the exact matching user-authored exclusion if the user explicitly confirms that behavior; no inferred override.
5. **Taste weighting:** Genre/tag affinity and Last.fm scrobble evidence may rank candidates only within their own documented provenance. Do not read or infer Spotify engagement.
6. **Feedback:** Manual user feedback and Last.fm scrobbles may be recorded separately. “No scrobble” is unknown, not a dislike. Playlist presence, non-presence, and removal are not available planner signals.
7. **Handoff:** Export a plain-text/CSV-style artist/title suggestion list with independent IDs and provenance labels. No Spotify URI, playlist payload, or automatic write endpoint.
8. **Auditability:** Emit planner version, input dataset fingerprints (only independent/local files), selection rationale, exclusions, relaxation steps, and timestamp. Do not fingerprint or copy Spotify-derived datasets.
9. **Privacy/retention:** Keep local user-authored preferences and independently sourced data under their own documented retention rules. This spec does not authorize retention or migration of existing Spotify-derived data.
10. **Failure mode:** Missing source/license/provenance, malformed identity, insufficient candidates, or ambiguous collision must be surfaced; never silently fall back to Spotify.

## Synthetic fixture suite

| Fixture | Input | Expected result |
|---|---|---|
| S1 | 75 independent candidates, 65 artists, 10 duplicate recording IDs | 60 unique identities; duplicates removed; artist diversity maximized |
| S2 | 59 eligible candidates after deny rules | Shortfall=1; no prohibited source fallback |
| S3 | Candidate matching a user-authored deny rule | Candidate excluded at every selection stage |
| S4 | One artist has many high-scoring candidates | Other artists selected first; relaxation recorded only if needed |
| S5 | Last.fm scrobble evidence for one artist/title | Evidence remains labelled Last.fm; no Spotify-play claim |
| S6 | Candidate with missing source or license metadata | Rejected with provenance error |
| S7 | Two distinct tracks normalize to same artist/title without MBID | Ambiguity reported; no silent merge |
| S8 | Missing listening evidence | Outcome remains unknown; no negative preference inferred |
| S9 | Input includes a forbidden Spotify field | Schema validation fails before ranking |
| S10 | Export request | Plain text artist/title and independent identity only; no API-ready Spotify payload |

## Non-goals

- No Spotify API access, search, playlist read/write, saved-track observation, playback observation, snapshot, read-back, or automated submission.
- No claim that a user-clicked or one-user Spotify operation is exempt from Policy III.3/III.14.
- No use of Last.fm to reconstruct Spotify-derived records.
- No modification to existing Daily runtime, workflow schedules, playlist state, or stored data.

## Implementation estimate and dependencies

A standalone planner/provenance validator and synthetic test suite is estimated at **2–4 engineering days**, assuming current independent artist-profile data can be safely reused after field-level provenance review. Reusing existing Daily selection code may reduce effort, but only after verifying it has no hidden Spotify-derived inputs or URI dependencies. Independent identity coverage and source licensing may limit 60-item completeness.

## Required test gates before implementation

- Unit tests for all S1–S10 fixtures.
- Static/schema test rejecting every forbidden Spotify field, including nested objects and unknown keys.
- Determinism test for identical inputs and planner version.
- Property tests: exclusions never violated; no duplicate independent identities; output never exceeds available eligible pool.
- Provenance test proving Last.fm and other sources remain distinct.
- Export test proving no Spotify identifiers or API payload fields are emitted.
- Repository search/audit of all planner call sites to prove no Spotify client, token, endpoint, Spotify snapshot, or Spotify-derived persistence dependency.
- No provider calls in CI; all fixtures synthetic.

## Decisions still open

- Spotify written clarification remains necessary for any API-connected or automated Spotify handoff. Alternative A deliberately avoids that question by stopping at independent suggestions.
- Confirm which existing artist-profile fields have independent provenance before implementation; do not assume the current mixed profile store is safe.
- Decide whether the user wants a plain-text list, CSV, or local file export when implementation is proposed; this spec defaults to plain text/CSV-compatible output.
