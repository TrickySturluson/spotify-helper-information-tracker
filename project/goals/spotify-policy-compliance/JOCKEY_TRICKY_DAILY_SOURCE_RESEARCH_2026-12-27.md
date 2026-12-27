# Jockey — Daily independent-source feasibility research

**Date:** 2026-12-27  
**Purpose:** Extend the 2026-12-26 provenance audit with current official source terms and a practical source-separated architecture.  
**Scope:** Public policy/licensing documentation and existing source/schema reports only. No Spotify/Last.fm provider calls; no Spotify-derived records, playlist contents, snapshots, playback history or cover art opened; no workflow dispatch, playlist write, data migration/deletion, deployment or credential operation.

## Result

Daily can preserve most of its *discovery-planning* function without Spotify catalogue data. The best no-paid design is a local planner whose inputs are (a) Last.fm-origin scrobble history already held independently, (b) independently licensed catalogue identity/metadata, and (c) explicitly user-authored preferences. It produces an ordered 60-item suggestion document for human review and manual entry in Spotify's own UI. This does not restore unattended rotation.

The 2026-12-26 provenance audit identified two concrete blockers in the current source boundary: `spotify_daily_playlist.py` consumes generic `plays` / `last_scrobble` fields without per-field provenance validation, and `scripts/music/discovery_ingestion.py::append_candidates()` durably stores Spotify-origin identifiers and metadata. The present implementation is therefore not yet a source-separated planner. This report does not alter either path or any stored data.

## Candidate A — Last.fm-first, independent identity, manual Spotify UI handoff (preferred)

### Data and source terms

- **Listening history:** existing Last.fm scrobbles, kept as Last.fm observations only. The official [Last.fm API documentation](https://www.last.fm/api) describes its API as open to developers with an API account; its official [API introduction](https://www.last.fm/api/intro) asks clients to avoid excessive calls. Last.fm's official [terms](https://www.last.fm/legal/terms) and [API terms](https://www.last.fm/legal/api) must govern any continued retrieval/display. Current access is not assumed: the recent Daily `artist.getSimilar` Pro restriction remains a distinct endpoint entitlement, not evidence that historical scrobble data or every API method is unavailable. Do not retry Pro-blocked methods or rotate keys to evade restrictions.
- **Catalogue identity:** MusicBrainz core database data is CC0; supplementary data is CC BY-NC-SA 3.0. The official [data license](https://musicbrainz.org/doc/About/Data_License) distinguishes those classes, so the implementation must consume only fields explicitly documented as core or otherwise honor attribution/non-commercial/share-alike obligations. Its [API documentation](https://musicbrainz.org/doc/MusicBrainz_API) says non-commercial API use is free, no API key is currently needed, and clients must not exceed one request per second. Its [rate-limit guidance](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting) requires an identifiable User-Agent and discourages synchronized scheduled polling. This is feasible without paid APIs but requires request pacing and license-aware field selection.
- **Optional second listening source:** ListenBrainz documents a public API at `https://api.listenbrainz.org`, with user-token authentication for private user data ([API docs](https://listenbrainz.readthedocs.io/en/latest/users/api/index.html)). Its terms page points to MetaBrainz social contract/privacy policy and says user listen data/text is CC0 ([terms](https://listenbrainz.org/terms-of-service/)). It is an optional opt-in source, not a substitute for or reconstruction of Spotify playback.

### Architecture

1. Import existing Last.fm scrobbles into an explicitly Last.fm-only feature table; each evidence field carries provider, method/export, observed-at date and provenance.
2. Resolve artist/recording identities to MusicBrainz IDs only where matching is unambiguous. Keep source URI, retrieval time, license class and attribution with each metadata field. Do not ingest Cover Art Archive images.
3. Rank familiarity, recency, artist rotation and discovery candidates locally. Use Last.fm play counts as Last.fm familiarity, never as Spotify plays. Do not derive a Spotify play/skip/like/removal signal.
4. Apply only explicit local allow/deny rules authored by the owner. Do not import automated Spotify removal/liked-state observations into these rules.
5. Enforce independent-identity deduplication and artist diversity; relax artist diversity only under the existing deterministic fallback policy. Fail closed if fewer than 60 valid independent identities are available.
6. Emit a plain 60-item plan (artist, title, independent ID, provenance, rationale) for owner review. The owner manually searches/selects/adds tracks and edits the playlist/description in Spotify's own interface. No Spotify API token, Spotify URI, playlist read, API write or unattended provider step is part of this planner.

### Trigger and retention boundary

- Local plan generation may be invoked manually. A scheduled local-only report is technically possible, but the recommended first implementation is manual/on-demand to avoid confusion with the prohibited/uncertain Spotify-connected agent.
- Retain Last.fm-origin scrobble data only under Last.fm's applicable terms and the user's own data controls. Retain independent MusicBrainz IDs/metadata according to the selected field license and attribution requirements.
- Do not retain Spotify IDs, URI, playlist snapshots, Spotify descriptions, likes, removals, playback observations or Spotify-derived scores in this architecture.
- Do not copy current mixed-provenance Daily feedback/candidate files into the new planner. Existing records are out of scope for this design and must remain untouched pending the owner/Buddy retention decision.

### Fidelity and cost

Preserves taste familiarity, rediscovery, genre/artist affinity where independently sourced, 60-item planning, artist diversity, local exclusions and manual curation. Loses exact Spotify catalogue availability/playability resolution, automatic playlist mutation, automatic description rotation, automated removals reconciliation, Spotify feedback learning and unattended schedule delivery. MusicBrainz API is free for non-commercial use within its one-request-per-second policy; no paid service is required.

### Effort and tests

Estimated 2–4 engineering days for a bounded synthetic-only prototype and tests; more if existing profile inputs cannot be proven independent. Tests must reject missing/unknown/mixed provenance; reject any Spotify-origin plays/likes/playlist exposure/removal/playback field; accept Last.fm-only scrobble counts; verify MusicBrainz core-vs-supplementary license tags; test identity ambiguity; preserve deterministic 60-item uniqueness/diversity and hard user-authored exclusions; prove no Spotify client/token/network dependency. Use fabricated artists, titles and counts only.

## Candidate B — MusicBrainz-first catalogue + opt-in ListenBrainz familiarity

This is a more independent fallback if Last.fm API access or local provenance is inadequate.

- Use MusicBrainz core CC0 identities/metadata as the primary catalogue. Supplementary fields require CC BY-NC-SA 3.0 compliance and should be excluded from a minimal prototype unless attribution and share-alike obligations are intentionally handled.
- Optionally use ListenBrainz user-authorized listen history and recommendations. User listen data/text is documented as CC0, but account tokens are private credentials and must remain outside logs and AI tools. User must opt in; no Spotify playback is inferred.
- Keep the same local ranking and manual Spotify UI handoff. Do not automatically export or push a ListenBrainz-generated playlist into Spotify; policy III.9's transfer exception is narrow and does not establish permission for this architecture or durable retention.
- This route has weaker continuity with the existing Last.fm baseline and requires more identity resolution. It is a viable no-paid alternative, but optional ListenBrainz onboarding and token custody add complexity.

Estimated 3–5 engineering days for a prototype including opt-in import, identity matching and provenance tests. Test token redaction, opt-in/withdrawal behavior, CC0-only default metadata, request pacing, duplicate/ambiguous recordings and the same synthetic ranking invariants.

## Alternatives rejected or limited

- **Spotify Search as catalogue resolver:** not a safe substitute. The current policy's III.3/III.14 application to ordinary API calls is unresolved, and Terms IV.3.1 restricts persistent Spotify Content. Keeping results ephemeral does not resolve the agent/automated-access question.
- **Spotify export / user-provided Spotify JSON:** does not change provenance; the data remains Spotify Content and III.13/IV.3.1 concerns remain. A user export is not blanket permission to build a durable derived recommendation profile.
- **Local-only processing of Spotify records:** location of computation does not alter data source or III.13/IV.3.1. Not recommended.
- **ListenBrainz as automatic Spotify bridge:** rejected for now. Independent data is useful for planning, but transferring a playlist to Spotify requires a separate reading of Policy III.9 and III.11 and should remain human-mediated.
- **Last.fm similar-artist endpoint:** not suitable for Daily because the documented current failure is error 33 (Pro Required). No key rotation or retry workaround.

## Clarification questions for Spotify

Request a written response from Spotify Developer Support on these exact scenarios:

1. **III.3 / III.14:** Is a single-user, deterministic, non-AI application that runs only when its owner presses a button, reads the owner's playlist through documented Web API endpoints, computes a 60-track candidate list, and proposes a playlist update an “agent or assistant” or “automated means” prohibited by III.3/III.14? Does the answer change if the same computation runs on a schedule, with no user present?
2. **IV.3.1:** May an SDA temporarily hold the minimum playlist IDs/URIs and metadata required to complete one user-requested playlist replacement, then delete the response and transient staging data immediately after success/failure? Which exact fields and maximum duration are acceptable?
3. **III.13:** Does the prohibition cover use of Spotify liked-state, playlist retention/removal outcomes or playback observations to rank future recommendations for that same user, even when the result is never shared? Is any non-analytic, user-directed display-back use permitted?
4. **III.11 / III.9:** Is a standalone discovery planner that generates independent artist/title suggestions and asks the user to manually recreate the playlist in Spotify UI considered a replacement for Spotify's core experience or a permitted independent-value companion? Does an explicit user action transferring their own playlist metadata alter the answer?

Do not presume silence or generic documentation examples are approval. Record the exact written response and scope before reconsidering any Spotify API path.

## Next step

Jockey should build a non-production, synthetic-only provenance validator/planner contract in a clearly isolated prototype after confirming the exact MusicBrainz core fields used. Do not connect it to the existing feature loader, shared ingestion helper, scheduled workflows or playlist writer yet. Keep retention of existing Spotify-origin records as a separate owner/Buddy decision.

## Evidence links

- [Spotify Developer Policy](https://developer.spotify.com/policy) — III.3, III.9, III.11, III.13, III.14; effective 2027-01-07.
- [Spotify Developer Terms](https://developer.spotify.com/terms) — IV.3.1, V.7–8.
- [Last.fm API](https://www.last.fm/api), [API introduction](https://www.last.fm/api/intro), [terms](https://www.last.fm/legal/terms), [API terms](https://www.last.fm/legal/api).
- [MusicBrainz API](https://musicbrainz.org/doc/MusicBrainz_API), [rate limits](https://musicbrainz.org/doc/MusicBrainz_API/Rate_Limiting), [data license](https://musicbrainz.org/doc/About/Data_License).
- [ListenBrainz API](https://listenbrainz.readthedocs.io/en/latest/users/api/index.html), [terms](https://listenbrainz.org/terms-of-service/).
