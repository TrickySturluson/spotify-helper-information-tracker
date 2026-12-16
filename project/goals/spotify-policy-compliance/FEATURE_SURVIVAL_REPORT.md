# SHIT Feature Survival & Recovery Report

**Status:** Initial owner-facing report — provisional; Jockey and Boots lane evidence/review still pending  
**Prepared:** 2026-12-16  
**Policy effective date:** 2027-01-07 for existing applications  
**Scope:** Source code, workflow definitions, schemas, project documentation and official policy text only. No Spotify-derived user records, playlist contents, listening histories, cover art or snapshots were opened or ingested.

> **Purpose:** Preserve as much of SHIT's utility and accumulated work as possible. A Spotify-dependent implementation being blocked does not mean the underlying user capability is lost. This report distinguishes the capability from its current implementation.

## 1. Executive assessment

**SHIT is not wholly or automatically dead.** Several valuable foundations are independent of Spotify and should remain useful: the local Last.fm scrobble archive, independent music metadata/enrichment, canonical song identity work based on independent identifiers, local analysis, tests, documentation, and much of the recommendation logic.

The most serious risks are concentrated in features that depend on Spotify as a persistent data source or use Spotify Content/Service to derive analytics, profiles, or functionality. A separate, project-wide uncertainty is whether Spotify considers SHIT's automated playlist-curation and management system an "agent or assistant" under Developer Policy III.3. The wording is broad, and the published policy does not state a clear private-single-user exception to that prohibition.

**No feature is classified as permanently unrecoverable in this initial report.** That is deliberate: the trio must complete the workaround search before making that claim. Some exact Spotify-specific capabilities may have no realistic compliant replacement, while the user-facing job they served may still be reproducible using independent data or a manual handoff.

## 2. Status vocabulary

- **UNAFFECTED** — no material Spotify policy blocker identified for the independently sourced capability.
- **VIABLE WITH CONDITIONS** — can remain if specified limits, provenance and lifecycle controls are met.
- **RECOVERABLE BY REDESIGN** — current Spotify-dependent implementation is blocked or high risk, but a practical alternative exists.
- **CLARIFICATION REQUIRED** — the outcome depends on a material interpretation that Spotify must answer.
- **NO REALISTIC ROUTE CURRENTLY KNOWN** — only after documented alternatives have been investigated and ruled out. This is not a claim that a capability can never return.

## 3. Provisional feature-survival matrix

| SHIT capability | Initial status | What is at risk | Best recovery direction | What may be lost |
|---|---|---|---|---|
| Last.fm historical scrobble archive and analytics | **UNAFFECTED** by Spotify policy; Last.fm terms still apply | Conflating this independent source with Spotify playback observations, or using it to reconstruct Spotify-derived data | Preserve as the historical listening source of truth; keep provenance and pipelines separate | Nothing identified from Spotify's policy alone |
| Independent music metadata and enrichment (MusicBrainz, Discogs, AcousticBrainz, GetSongBPM, etc.) | **VIABLE WITH CONDITIONS** | Passing Spotify Content/identifiers into providers or retaining Spotify-derived fields in otherwise independent records | Build and enrich canonical song/artist/album records from independent identifiers and sources; audit each provider's own terms | Spotify-only identifiers, fields or availability evidence |
| Canonical Music Library | **RECOVERABLE BY REDESIGN** | Persistent Spotify IDs and Spotify playability observations are stored alongside independent metadata | Make MBID/ISRC and independent source IDs the canonical identity; isolate Spotify lookup as ephemeral and only if permitted | Direct Spotify-ID lookup and long-term Spotify availability history |
| Local recommendation and discovery logic | **RECOVERABLE BY REDESIGN** | Spotify-derived candidates or profiles; API-assisted discovery may also encounter the agent/automated-access rules | Use local Last.fm history, independent tags/genres and free independent catalogue sources; emit candidate lists independently of Spotify | Exact Spotify catalogue coverage and automated one-click handoff if the assistant restriction applies |
| Tricky Daily artist/track selection | **CLARIFICATION REQUIRED** | Spotify Search candidate retrieval, scheduled curation, and the overall agent/assistant classification | Preserve the taste model and selection engine on independent data; produce a reviewable playlist plan; ask Spotify whether a private owner-operated curator is permitted | Potentially automated Spotify-side candidate resolution and unattended curation |
| Tricky Daily playlist publication/update | **CLARIFICATION REQUIRED** | Automated Spotify API writes and possible agent/assistant classification | If permitted, restrict to explicit owner-triggered operations and immediate in-memory data; otherwise export a playlist plan for manual creation/update in Spotify | Direct unattended writes, automatic replacement and zero-touch daily rotation |
| Daily snapshots, removal baselines and playlist history | **NO REALISTIC ROUTE CURRENTLY KNOWN** for an indefinite archive of Spotify Content under the published storage rule; overall transfer exception needs clarification | Persistent copies/compilations/databases of playlist contents and snapshots | Keep removal intent as user-authored data where separable; use a temporary immediate-operation diff only if Spotify confirms it; otherwise maintain manual exclusions outside Spotify-derived records | Historical Spotify membership snapshots and exact automated removal reconciliation |
| Spotify Reference Library | **RECOVERABLE BY REDESIGN** for the general library function; Spotify-content archive itself has no clear route | Scheduled playlist crawling/collection, persistent snapshots, catalogue and playability indexes | Replace the catalogue core with independent music metadata and Last.fm history; use user-supplied playlist exports/metadata only after checking the transfer exception and storage terms | Automatically refreshed full Spotify playlist catalogue |
| Spotify playback tracker and derived playback analytics | **RECOVERABLE BY REDESIGN** for listening analytics; **NO REALISTIC ROUTE CURRENTLY KNOWN** for Spotify-derived listenership analytics under III.13 | Spotify playback progress, track-level observations, and metrics derived from Spotify Content/Service | Use the independent Last.fm scrobble archive for historical plays, artist/album/track rankings and trends; keep its measurement semantics distinct | Exact Spotify progress deltas, partial-play timing and Spotify-only listening metrics |
| Daily feedback observation (Liked Songs, post-add playback, removal outcomes) | **RECOVERABLE BY REDESIGN** | Automated observation and persistent Spotify-derived per-track feedback | Preserve explicit user-authored include/exclude preferences separately; use Last.fm only for independent listening outcomes; make no inference that a scrobble equals a Spotify play | Automatic liked-state polling and Spotify playback outcome attribution |
| Playlist-fit scoring and playlist intelligence | **RECOVERABLE BY REDESIGN** | Analysis of Spotify playlist contents/Spotify Service to create derived scores or functionality | Rebuild fit profiles from independent metadata, independently sourced audio descriptors/tags and explicit user-authored ratings; do not train on Spotify Content | Fit scores whose evidence depends on Spotify-only fields or archived playlist contents |
| Spotify playability/market freshness | **CLARIFICATION REQUIRED** | Periodic automated lookups and persistent market-scoped availability observations | Prefer independent IDs and metadata; let the user open a Spotify link to check current availability manually; use a no-retention immediate lookup only if Spotify confirms it is allowed | Reliable historical market-availability tracking |
| Playlist manager and Spotify playlist sequencing | **CLARIFICATION REQUIRED** | The assistant/agent rule, API automation, and persistent before/after backups | Preserve sequencing and change-planning logic locally; generate a proposed diff; perform changes manually in Spotify unless a compliant API workflow is confirmed | Automatic playlist writes, rollback from stored Spotify snapshots, and unattended sequencing |
| Spotify auth health/preflight | **CLARIFICATION REQUIRED** | Scheduled API checks may be interpreted as automated access; account identity and auth state are user-linked data | Make checks user-triggered, minimal, and non-persistent unless Spotify confirms scheduled checks are allowed | Scheduled unattended auth monitoring |
| SHIT year-in-review / proposed Spotify Wrapped | **RECOVERABLE BY REDESIGN** if built from Last.fm data | Spotify-derived listening metrics are prohibited by III.13; "Wrapped" is expressly restricted branding | Build a year-in-music report from Last.fm scrobbles and independent metadata, under a distinct name | Spotify-specific rankings and the "Wrapped" name/branding |

These classifications are **provisional engineering/policy assessments**, not written permission from Spotify. Jockey must validate the Daily rows; Boots must validate the Library/playback/playability/analytics rows; Buddy must challenge and consolidate the full matrix.

## 4. Why the major blockers matter

### A. Agent or assistant classification — Policy III.3

Spotify's new policy says not to create an agent or assistant, including an AI agent or AI assistant. SHIT contains automation that selects, curates and manages Spotify playlists. The rule does not clearly explain whether a private, single-user, non-generative automation is included.

The Developer Terms license private personal use only when the application also complies with the Developer Policy. Therefore, "it's private" or "it's only for me" is not a safe exemption by itself.

**Recovery path:** obtain a written Spotify answer describing SHIT precisely: one owner, personal/non-commercial, local/cloud automation, scheduled curation, user-approved playlist writes, no third-party users, and whether any generative AI is in the runtime. Until answered, do not assume the API-driven agent workflow is safe. In parallel, preserve the independent selection engine and design a playlist-plan export/manual Spotify handoff.

### B. Persistent Spotify Content — Terms IV.3.1

Spotify Content is defined broadly and includes metadata, playlists and user data. The Terms prohibit persistent copies, storage, aggregation, compilations and databases, with only narrow temporary storage for immediate operation/performance/delivery and prompt deletion once that need ends. Spotify Personal Data has additional purpose, consent, disconnect and five-day deletion requirements.

**Recovery path:** separate independent music records from Spotify-derived fields. Use MusicBrainz/ISRC/Discogs and Last.fm for the canonical library and historical listening. Do not assume a private Git repository, local disk, a backup, or a user-owned playlist archive is exempt. The playlist-metadata transfer exception in Policy III.9 is not, on its face, a blanket exception to the storage restriction; ask Spotify how it applies to a personal export/transfer workflow.

### C. Spotify-derived analytics and profiles — Policy III.13

The policy prohibits analyzing Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, benchmarking, functionality, usage statistics, user metrics and user profiles.

**Recovery path:** retain the analytics capability but change the evidence source. SHIT's Last.fm scrobble archive can continue to power historical plays, trends, top artists, albums and tracks as Last.fm-derived facts. It cannot be used to reconstruct Spotify playback observations or claim exact Spotify playback progress. The difference must remain visible in data models and reports.

### D. Automated access/collection and AI ingestion — Policy III.14 and Terms IV.4

The policy restricts automated means used to view, access or collect Spotify information, and separately prohibits ingesting Spotify Content into AI models. The Terms allow Spotify documentation, sample materials and APIs in AI-assisted development tools, but not other Spotify Content. This audit therefore uses source code, schemas, workflow definitions, policy text and synthetic fixtures only.

**Recovery path:** do not disguise scraping/collection as synchronization or move Spotify data through another provider. Ask Spotify whether normal, user-authorized API calls needed for a specific SDA operation are permitted and how the automation wording applies. Keep Spotify Content out of AI tools entirely.

## 5. Recovery architecture to investigate

1. **Independent Music Brain:** canonical songs/artists/albums keyed by MusicBrainz IDs, ISRCs and other independent identifiers; metadata from independent providers; Last.fm scrobbles as historical listening truth.
2. **Local intelligence:** recommendation, artist similarity, playlist sequencing, playlist-fit and year-in-review logic operate only on independent-source evidence and explicit user-authored preferences.
3. **Playlist-plan output:** SHIT produces an ordered plan, diff, exclusions and export file (for example CSV/M3U or a human-readable track list). This preserves curation even if automated Spotify writes are unavailable.
4. **Spotify bridge (conditional):** only if Spotify confirms it is allowed, use the minimum necessary user-authorized API operation, avoid persistent Spotify Content, and delete transient data promptly. Otherwise, the user applies the plan manually in Spotify.
5. **No silent provenance mixing:** Spotify IDs, metadata, playback observations and playlist contents must never be relabelled as independent data. Last.fm scrobbles remain Last.fm facts.

This architecture is a candidate, not an implementation decision. It must be checked against each provider's terms, Spotify's written answers, and actual source dependencies.

## 6. Written clarification questions for Spotify

1. Does Policy III.3 prohibit a private, single-user, personal/non-commercial application that uses deterministic code and scheduled automation to curate and manage the owner's own Spotify playlists, without third-party users? Does the answer change if each playlist write is explicitly initiated/approved by the owner?
2. Does Policy III.14 prohibit normal Web API requests made by a user-authorized SDA as part of its intended operation, or is it directed at crawling/scraping and automated collection outside ordinary API operations? How should scheduled auth/preflight checks be treated?
3. May a user export or transfer metadata of their own Spotify playlists to a local personal music-management application under Policy III.9? If so, what data fields, storage duration, refresh behavior and deletion requirements apply alongside Terms IV.3.1?
4. Is short-lived before/after playlist state permitted when strictly necessary to perform and verify one owner-requested playlist operation or rollback, and what does "promptly delete" mean in that scenario?
5. Does Policy III.13 prohibit all analytics derived from Spotify playback observations, including private single-user reports, and does it prohibit functionality such as playlist-fit scoring based on Spotify playlist/catalogue content?
6. Can an SDA make a user-triggered, immediate Spotify availability lookup and display the result without retaining it? Are automated or recurring availability checks prohibited?
7. Does the Personal tier or private personal-use license provide any exception to Policy III.3, III.13, III.14 or Terms IV.3.1? The published text does not currently state such an exception.

## 7. Explicitly not concluded

- No finding that all Spotify API access is prohibited.
- No finding that every user-triggered playlist operation is prohibited.
- No finding that private/local use exempts SHIT from the new rules.
- No finding that existing archives must all be deleted immediately; provenance and exact retention obligations require a separate, evidence-backed decision.
- No finding that the entire Music Library, Daily curator, playlist manager or analytics capability is unrecoverable.
- No Spotify-derived user records were opened to prepare this report.

## 8. Work still required from the trio

- **Jockey:** source-level Daily map, per-behavior survival classification, Daily-specific workaround comparison, and separation of policy issues from reliability bugs.
- **Boots:** field-level provenance map for Library/playback/playability/snapshots/analytics, downstream consumers, independent-source alternatives and fidelity gaps.
- **Buddy:** verify every row, add omitted features/workflows, challenge weak workarounds, integrate written clarification questions and publish the final owner-facing decision register.

A row may only be promoted to **NO REALISTIC ROUTE CURRENTLY KNOWN** after its alternatives have been explicitly researched and ruled out. Do not delete, migrate, disable or retire anything merely because this initial report identifies risk.
