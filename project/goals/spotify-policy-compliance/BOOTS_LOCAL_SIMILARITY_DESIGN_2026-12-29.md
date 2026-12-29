# Boots — isolated independent-source similarity design

**Prepared:** 2026-12-29  
**Baseline reviewed:** current `main` tree at run start (see repository history for exact commit).  
**Scope:** design-only, no runtime integration, no provider calls, no Spotify/Last.fm user records, no generated data, no workflow or production changes.

## Objective

Replace the general-discovery dependency on Last.fm `artist.getSimilar` with a deterministic local scorer that can operate only on independently sourced artist descriptors. This preserves the user-visible capability—finding artists related to known artists—without pretending to reproduce Spotify playback, Spotify catalogue state, or Last.fm's proprietary similarity graph.

## Existing call path and separation

- `scripts/spotify/spotify_discovery.py::_lastfm_similar` calls Last.fm `artist.getSimilar`.
- `discover_similar_artists()` aggregates provider match weights across seed artists and returns a ranked candidate list.
- The module also contains Spotify search, liked-track, and playlist-feedback paths. Those are not part of this design and must not be imported, called, or modified by the independent scorer.
- The Dec 26 Boots provenance map identifies the local similarity scorer as the next isolated task and explicitly says not to wire it into shared discovery/canonical Library interfaces without call-site/ownership review.

## Proposed module boundary

Proposed new pure module: `scripts/music/independent_similarity.py`.

Input is a sequence of independently sourced artist profiles. The scorer accepts only:
- `artist_name`: non-empty display name;
- `provider`: an allowlisted independent source identifier;
- `provider_record_id`: that provider's native artist identifier;
- `tags`: normalized independent genre/style descriptors;
- optional `confidence`: numeric value in [0, 1];
- optional `source_terms_ref`: documentation or licence reference for the provider record.

The scorer rejects records whose provenance is absent, unknown, or marked Spotify-derived; rejects Spotify URI/ID fields and Spotify endpoint/source labels; and rejects mixed derivations. It does not infer independence from a MusicBrainz ID or ISRC alone. Provenance must be established by the adapter that obtained each field.

No Last.fm similarity endpoint is called. Existing Last.fm scrobble counts may later be used as a separately sourced seed-strength signal only if passed as a distinct field/domain and not used to claim Spotify playback. That integration is intentionally out of scope here.

## Ranking proposal

1. Normalize tags with Unicode-safe case folding, whitespace collapse, and deterministic de-duplication.
2. For each candidate, compare its tag set with each seed using Jaccard overlap.
3. Weight seed contributions by a bounded confidence factor and optional independently sourced seed-strength value; do not let one seed dominate.
4. Aggregate best overlap, mean overlap, and number of supporting seeds using a documented bounded formula.
5. Exclude the seed artist itself and duplicate normalized candidate identities.
6. Sort by score, supporting-seed count, then normalized artist name for deterministic ties.
7. Return only candidate name, score, supporting-seed count, and transparent independent-source evidence references. Do not return Spotify IDs, popularity, playability, playlist membership, or catalogue resolution.

This is a broad similarity heuristic, not a claim of equivalence to Last.fm's similarity model. Coverage and quality are limited by the independent provider/tag data actually available.

## Alternatives and fidelity

| Option | Fidelity | Cost / privacy / maintenance | Decision |
|---|---|---|---|
| Local tag/genre overlap over independent profiles | Medium; explainable but weaker on obscure artists and collaborative/scene relationships | No per-query fee; local compute; provider terms and source provenance must be maintained | Best no-paid baseline |
| MusicBrainz artist relations / release credits | Stronger structural relationships where populated; not a personalized similarity score | Free public data; API rate/UA requirements or local dump maintenance; supplementary datasets have separate licences | Optional independent feature inputs after licence review |
| ListenBrainz user history | Personalized only for listens actually submitted to ListenBrainz; does not mirror Spotify or Last.fm automatically | Free; user opt-in/token and privacy choices; distinct data domain | Optional, not a reconstruction source |
| Last.fm `artist.getSimilar` | Formerly high convenience | Current free API method availability does not include this endpoint; paid access is not assumed | Do not depend on it |
| Spotify Search/catalogue similarity | Catalogue-aware but Spotify-derived | III.13/III.14 and Terms IV.3 concerns remain; user-triggered/local execution is not an assumed exemption | Keep outside this scorer and clarification-gated |

## Synthetic-only test plan

- Empty profiles, empty tags, and missing artist names produce no candidates.
- Identical tags produce the expected maximum overlap; disjoint tags produce zero.
- Duplicate tags and case/whitespace variations normalize deterministically.
- Seed self-matches and duplicate candidates are removed.
- Multiple seed support outranks an otherwise equal one-seed candidate.
- Scores remain finite and within [0, 1] for extreme confidence/seed-strength values.
- Unknown providers, missing provenance, Spotify provider labels, Spotify IDs/URIs, and mixed derivation inputs are rejected.
- Candidate output contains no Spotify identifiers or Spotify-derived fields.
- Repeated runs over the same synthetic fixtures produce byte-for-byte deterministic ordering.
- No test imports `spotify_discovery.py`, invokes network code, reads assistant_data, or calls a provider.

## Integration gate

This module must remain standalone until Boots reviews the current consumers and obtains the necessary lane/owner coordination for any shared discovery call-site change. In particular, do not replace `discover_similar_artists()` in place: its downstream contract and Spotify candidate-resolution path are shared with playlist/discovery behavior. No current production behavior is changed by this design.

## Estimate and next action

- Pure scorer + unit tests: 0.5–1 engineering day.
- Independent-provider adapter and field-level provenance validation: 1–2 days, depending on existing profile contract.
- Shared discovery integration: separate impact review; not included in this estimate.
- Next: implement the pure module and synthetic tests only after re-reading current main and confirming no overlapping owner/peer work. Then request a separate integration review before changing shared call sites.

## Policy classification

**RECOVERABLE BY REDESIGN** for the user-visible general similar-artist discovery capability. The current Last.fm `artist.getSimilar` API dependency is unavailable under the documented free-method set; the replacement uses independently sourced descriptors and local computation. This does not authorize Spotify API resolution, persistent Spotify Content, or Spotify-derived analytics. Spotify Policy III.13/III.14 and Terms IV.3 remain applicable to separate Spotify paths.
