# Integrated consolidation — 2026-12-17

**Review status:** Both lane reports received and independently reviewed. This supersedes the provisional-status statement below, but does not mean Spotify has approved any proposed architecture or that SHIT is compliant.

**Evidence:** Jockey report [JOCKEY_TRICKY_DAILY_REPORT.md](JOCKEY_TRICKY_DAILY_REPORT.md), observed blob 99cd2a5d44f67626047bf5f330b7140da84fe52c; peer run reports commit 1b78aed43fc7bbb9f988a532fd13fee2e0afe412. Boots report [BOOTS_LIBRARY_SURVIVAL_REPORT.md](BOOTS_LIBRARY_SURVIVAL_REPORT.md), blob 0af8931d3fbdc3414358e3e93a112f2ae6902d1b; peer run reports commit 1a1f1f875caea4c96f96ba6dae3946a87de25730. Both reports are present on main. Both peer automations produced matching run/result IDs and successful completed runs on December 16.

## Executive conclusion

**SHIT's capabilities are not all lost.** The best defensible recovery is a provenance-separated architecture: independent Last.fm history where its own access terms permit it; independently sourced metadata and identifiers; local computation over those independent inputs; and a manual Spotify UI handoff for uncertain Spotify catalogue/playlist operations. Private, local, owner-only, user-triggered, ephemeral or non-commercial operation is not a blanket exemption.

The clearest no-route findings are narrow: Spotify-derived listening analytics and playback-progress analytics, because Policy III.13 expressly prohibits analysis of Spotify Content/Service for derived listenership metrics, functionality, usage statistics and user profiles. This does **not** make independent Last.fm analytics unrecoverable.

## Consolidated feature matrix

Each row has exactly one current status. Status describes the capability/implementation under published terms, not a permanent retirement decision.

| Feature or subfeature | Status | What survives / what is blocked |
|---|---|---|
| Last.fm historical scrobbles and independent listening-time analytics | **VIABLE WITH CONDITIONS** | Preserve distinct Last.fm provenance subject to Last.fm terms, access and retention limits. It is not Spotify playback evidence. |
| Local artist/track familiarity, rankings and taste trends from Last.fm | **VIABLE WITH CONDITIONS** | Local computation survives when inputs are genuinely Last.fm-derived or independently sourced. Never blend Spotify likes, playlist exposure or playback samples. |
| Daily genre-weighted candidate discovery | **RECOVERABLE BY REDESIGN** | Local genre/profile ranking, diversity and exclusions can operate over independent profiles. Spotify Search resolution and persisted Spotify URI are separate unresolved operations. |
| Daily Spotify exact-match resolver | **CLARIFICATION REQUIRED** | Jockey identifies returned track name, first artist name and URI as consumed fields. Automated access/collection under III.14 and assistant classification under III.3 need written interpretation. Manual Spotify search is the conservative fallback. |
| Daily unique-track/artist diversity and retry logic | **RECOVERABLE BY REDESIGN** | Retain local selection constraints over independent identities such as MBIDs and independently sourced ISRCs; do not make Spotify URI the durable canonical key without a permitted basis. |
| User-authored whitelist, blacklist and explicit preferences | **VIABLE WITH CONDITIONS** | Independently authored local preferences can remain. Do not infer preferences from automated Spotify removals or liked-state observations while those reads are unresolved. |
| Automatic Liked Songs observation and Spotify-derived feedback | **CLARIFICATION REQUIRED** | Spotify account/liked-state reads, persistence and preference inference engage III.13/III.14 and IV.3.1. Replace with explicit user feedback and independent Last.fm evidence. |
| Daily playlist publish, reorder, append, replace and description mutation | **CLARIFICATION REQUIRED** | Automated assistant-controlled API writes engage III.3/III.14. A user-mediated Spotify UI handoff preserves curation without assuming permission for automation. |
| Daily scheduled cycle, catch-up, idempotency and automatic read-back | **CLARIFICATION REQUIRED** | Local scheduling/planning can survive; scheduled Spotify reads/writes remain uncertain under III.3/III.14. Engineering correctness is not policy permission. |
| Daily before/after snapshots, staging, backups and removal history | **CLARIFICATION REQUIRED** | Rollback value is real, but persistent Spotify Content storage is restricted by IV.3.1. III.9's own-playlist metadata transfer allowance does not clearly authorize indefinite snapshots/backups. |
| Daily description rotation | **CLARIFICATION REQUIRED** | API write/read-back remains in the uncertain automated-management boundary; historical descriptions in snapshots add retention concerns. |
| Daily recommendation memory | **RECOVERABLE BY REDESIGN** | Keep independent candidate identity, explicit feedback and Last.fm outcomes. Spotify URI, liked state, snapshot references and Spotify-derived trend fields are not cleared for durable retention. Jockey found no call sites for record_recommendations or record_publication_verified; integration is unverified. |
| Daily post-cycle feedback observer | **CLARIFICATION REQUIRED** | Spotify liked-state observation/persistence is unresolved/high-risk; Last.fm-only observation and explicit local feedback are separable replacements. |
| Daily snapshot refresh and removal detection | **CLARIFICATION REQUIRED** | Scheduled GET-only collection still faces III.14 and IV.3.1; read-only does not mean permitted. User-authored local removal state is separable. |
| Canonical song/artist/album Library identity | **RECOVERABLE BY REDESIGN** | Preserve entity model, MusicBrainz identities and independently sourced ISRCs. Separate Spotify aliases/observations; mixed rows are not wholly independent. |
| Spotify reference catalogue of account playlists/items | **CLARIFICATION REQUIRED** | III.9 may permit transfer of own-playlist metadata, but account-wide collection, item-level content, snapshots and retention remain unresolved under IV.3.1/III.14. |
| Spotify playability by market and historical availability | **CLARIFICATION REQUIRED** | Current lookup, scheduled refresh and durable market observations are not clearly permitted. Manual UI verification is the conservative fallback. |
| Spotify playback tracker/progress sampling | **NO REALISTIC ROUTE CURRENTLY KNOWN** | Its purpose is to analyze Spotify playback state and derive listening intervals. III.13 directly blocks that purpose; local-only/export processing does not change source or purpose. |
| Spotify-derived track/artist/day/month playback analytics | **NO REALISTIC ROUTE CURRENTLY KNOWN** | Same III.13 blocker. Preserve distinct Last.fm analytics rather than reconstructing Spotify metrics from it. |
| Independent metadata enrichment and freshness planner | **VIABLE WITH CONDITIONS** | Continue only with independently obtained fields, provider terms, rate limits and field-level provenance. Do not use Spotify-derived identifiers/metadata as laundering inputs. |
| General similar-artist discovery via Last.fm artist.getSimilar | **RECOVERABLE BY REDESIGN** | The no-paid route cannot rely on the newly restricted free-key method. Replace with local similarity over independent artist profiles and open/independent metadata. Last.fm data access remains subject to its own terms. |
| Playlist-fit scoring from Spotify playlist contents | **RECOVERABLE BY REDESIGN** | Rebuild from independent tags/descriptors and explicit user preferences. Do not score or train on Spotify playlist content under III.13. |
| Playlist sequencing/change planning | **RECOVERABLE BY REDESIGN** | Keep algorithms over independent metadata and user instructions; output a proposed plan without ingesting Spotify snapshots. |
| Spotify Search/catalogue matching for general discovery | **CLARIFICATION REQUIRED** | Automated catalogue access/collection needs interpretation under III.14; manual Spotify UI lookup is the conservative fallback. |
| Spotify authentication, identity/preflight and scheduled health checks | **CLARIFICATION REQUIRED** | Minimal user-initiated operation may differ from background assistant access, but no blanket exemption is written. Persisted identity data also needs V.7–8 lifecycle controls. |
| AI ingestion of Spotify Content or Spotify-derived user records | **NO REALISTIC ROUTE CURRENTLY KNOWN** | Terms IV.2.1/IV.4 and Policy III.14 restrict AI ingestion. This review uses only source, schemas, policy text, documentation and synthetic fixtures. |
| Spotify metadata/cover-art display | **VIABLE WITH CONDITIONS** | Only for a compliant SDA use and with Policy II.4 attribution/link-back; no standalone metadata service. Persistent local catalogues remain separately restricted. |
| Spotify-branded Wrapped recap | **RECOVERABLE BY REDESIGN** | Use a distinct name and independent Last.fm/local data. Policy VI.3 reserves “Wrapped”; an independent year-in-review is viable. |
| Spotify Soloist as a playback replacement | **UNAFFECTED** | Soloist is a headless playback client, not a replacement for playlist discovery, persistent archives, analytics or playlist management. |

## Independent challenge and reconciliation

1. **Daily is not fully independent end-to-end.** Local genre ranking, deduplication, artist diversity and explicit local preference rules are salvageable; Spotify Search resolution, URI persistence, scheduled API reads/writes, feedback observation and snapshots are not cleared.
2. **Daily recommendation memory is not verified as integrated.** The writer functions exist, but Jockey found no call sites for record_recommendations or record_publication_verified. Design recoverable; operational integration unverified.
3. **Last.fm analytics are a distinct capability, not a Spotify analytics substitute.** Keep provenance at field/entity level and do not reconstruct Spotify likes, playlist membership or playback events from Last.fm.
4. **Canonical Library needs field-level separation, not wholesale abandonment.** MusicBrainz/independent identity can remain; Spotify aliases, Spotify-sourced identifiers/metadata, playability observations and derived fields cannot be presumed independent because they share a row.
5. **Own-playlist transfer is not blanket archive permission.** III.9 is a narrow transfer allowance; IV.3.1 independently restricts persistent copies. Interaction is unresolved.
6. **Personal/private/local/user-triggered/ephemeral are not standalone exemptions.** They may affect the factual analysis but do not erase source/purpose restrictions.
7. **Last.fm free API restrictions are a separate provider constraint**, not a Spotify rule. The no-paid redesign must not rely on a free-key method that is no longer available.

## Genuinely unrecoverable register (narrow)

These labels apply to the exact Spotify-derived capability, not the broader user need:

- **Spotify-derived listening-time/progress metrics and profiles:** III.13. Local and export-based processing were considered and do not change source/purpose. Independent Last.fm analytics remain viable.
- **AI ingestion of Spotify Content/derived records:** Terms IV.2.1/IV.4 and Policy III.14. A private repository, local model or relabeling does not make ingestion permissible under published wording.

No other feature is placed in this register. Playlist history, catalogue matching, playability, Daily curation, Library identity and recommendations remain clarification-required or recoverable by redesign.

## Written Spotify clarification questions

1. **III.3 — private owner-operated tool:** Does a deterministic, single-user, non-public SDA that schedules/performs playlist curation/API operations qualify as an agent or assistant even without conversational/AI decision-making? What interaction boundary would make it permissible?
2. **III.14 — normal Web API calls:** Are ordinary authenticated Web API requests by a user's own SDA—including scheduled polling, search, pagination, identity preflight and read-back—prohibited automated access, or is the rule aimed at scraping/crawling outside documented API operation? Specify allowed request types and triggers.
3. **III.9 + IV.3.1 — own-playlist archive:** May a user transfer metadata/items for playlists they own into a private tool and retain dated snapshots/history/backups for rollback/personal archival use? Define fields, duration, deletion triggers and item-level coverage.
4. **III.13 — analytics:** Does III.13 prohibit all derived metrics/profile computation from Spotify Content, including private calculations on a user's own data? Is any personal analytics permitted?
5. **V.7–8 — lifecycle:** What disconnect/stop-processing and five-day deletion scope applies to caches, logs, backups, derived indexes and provider aliases in a single-user SDA?
6. **II.4/catalogue search:** May a personal SDA perform user-triggered catalogue search and display minimum returned metadata with attribution/link-back without retaining results beyond the immediate interaction?
7. **Soloist:** Does Personal-tier Soloist authorize anything beyond headless playback control, and is it relevant to playlist management/catalogue lookup? Do not infer permission from its existence.

A written answer permitting a scoped playlist workflow could change only that operation and only within stated fields/duration. It would not override III.13 or authorize broader retention. A prohibition on personal API automation would shift affected Daily operations to user-mediated redesign.

## Replacement architecture and fidelity

- **Independent intelligence:** Last.fm history where access is available under its terms, MusicBrainz/independently licensed metadata, local similarity, user-authored preferences and synthetic tests.
- **Canonical identity:** MBIDs and independently sourced ISRCs; field-level provenance; provider aliases isolated from canonical identity.
- **Planning:** candidate selection, diversity, exclusions, playlist-fit and sequencing operate on independent identities/metadata and explicit instructions; output a human-readable plan.
- **Spotify interaction:** until written clarification, owner manually searches/reviews/applies the plan in Spotify UI. No automatic reads, search, writes, snapshots or read-back are assumed permitted.
- **Analytics:** Last.fm-derived metrics remain explicitly Last.fm metrics. Spotify progress/derived listening metrics are not reproduced.
- **AI boundary:** source code, schemas, policy text, docs and synthetic fixtures only; never Spotify Content/user records.

**Fidelity retained:** historical Last.fm trends, independent identity/enrichment, taste ranking, candidate diversity, local preferences, sequencing and human-guided curation.  
**Fidelity lost/reduced:** Spotify playback-progress precision, automatic catalogue matching/playability, unattended publication, exact Spotify playlist-state history and automatic Spotify feedback.  
**Cost:** local code and free independent sources are feasible; Last.fm reads remain subject to its current API access restrictions. No paid API/service is assumed.

## Phase boundary and next actions

This is an assessment/design artifact. No provider calls, workflow dispatches, playlist changes, runtime changes, data deletion/migration, credential changes or deployments were performed. Existing data is not declared compliant merely because it remains untouched.

- **Buddy:** maintain consolidated matrix, source register, decision log, clarification set and cross-lane review.
- **Jockey:** own Daily implementation/design; do not assume local genre discovery resolves Spotify Search/write concerns.
- **Boots:** own Library/playback/playability/analytics redesign; preserve field provenance and isolate Spotify aliases.
- **Owner:** decide whether to submit written Spotify clarification questions and separately authorize any future live operational actions.

**Official sources checked 2026-12-17:** [Spotify Developer Policy](https://developer.spotify.com/policy), [Spotify Developer Terms](https://developer.spotify.com/terms), [Spotify's December 8 announcement](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers). Existing applications must comply from **2027-01-07**. This report is a technical interpretation, not Spotify approval or legal advice.

---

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
| Daily snapshots, removal baselines and playlist history | **CLARIFICATION REQUIRED** | Terms IV.3.1 restricts persistent Spotify Content copies; Policy III.9 separately permits transfer of a user's own playlist metadata, but the interaction between transfer and storage/retention is not expressly resolved for this personal archive use case | Keep user-authored exclusions separate; ask Spotify whether a user-initiated export/transfer can be retained locally and under what fields/duration; absent clarification, do not create new persistent Spotify snapshots | Exact historical Spotify membership and automatic removal reconciliation remain unavailable unless a compliant retention basis is confirmed |
| Spotify Reference Library | **RECOVERABLE BY REDESIGN** for the general library function; Spotify-content archive itself has no clear route | Scheduled playlist crawling/collection, persistent snapshots, catalogue and playability indexes | Replace the catalogue core with independent music metadata and Last.fm history; use user-supplied playlist exports/metadata only after checking the transfer exception and storage terms | Automatically refreshed full Spotify playlist catalogue |
| Historical listening analytics (independent Last.fm source) | **RECOVERABLE BY REDESIGN** | Risk arises only if Last.fm facts are mixed with Spotify observations or used to reconstruct Spotify-derived data | Continue using Last.fm scrobbles for plays, artist/album/track rankings and trends with explicit source labels and provider-specific terms | Spotify-only playback progress and partial-play timing are not reproduced |\n| Spotify playback observation and Spotify-derived listenership analytics | **NO REALISTIC ROUTE CURRENTLY KNOWN** for the Spotify-derived analytics capability | Policy III.13 expressly bars analyzing Spotify Content or the Spotify Service for derived listenership metrics, functionality, usage statistics or user profiles; local/private processing does not appear as an exception in the text | Investigated: retain the Spotify API polling/derived metrics; move the same Spotify observations to local-only processing; use user-exported Spotify records as an analytics input. Each still relies on analyzing Spotify Content/Service. Preserve the distinct Last.fm analytics capability instead; request written clarification only if Spotify identifies a permitted, non-analytic use for progress data | Exact Spotify progress deltas, partial-play timing and Spotify-specific listening metrics |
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


## 9. Buddy independent policy-precision review — 2026-12-16

This is a preliminary independent review of the initial matrix, not the final integration of Jockey's and Boots' lane reports. Their source-level deliverables are not yet available in the current run records; the matrix remains provisional until both are reviewed.

### Official source register and exact anchors

- [Spotify Developer Policy](https://developer.spotify.com/policy), marked effective **7 January 2027** for existing applications:
  - III.3 expressly prohibits creating an agent or assistant, including an AI agent or AI assistant.
  - III.9 allows an SDA to enable transfer to another service for the purpose of enabling a user to transfer their personal data or metadata of their own playlists. This is a narrow transfer allowance, not an express blanket storage exemption.
  - III.13 expressly prohibits analyzing Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics, user metrics and user profiles.
  - III.14 prohibits crawling/scraping or otherwise using automated means to view, access or collect information, and separately prohibits using Spotify Platform/Content to train or ingest into ML/AI models.
  - VI.3 expressly reserves the term “Wrapped” to Spotify absent prior written permission.
- [Spotify Developer Terms](https://developer.spotify.com/terms), last updated **8 December 2026**:
  - II defines Spotify Content broadly, including metadata, playlists and user data.
  - IV.2.1 addresses misuse/automated means and AI ingestion.
  - IV.3.1 prohibits persistent copies, storage, aggregation, compilations or databases of Spotify Content except as otherwise provided; temporary storage is limited to what is essential for immediate SDA operation/performance/delivery and must be promptly deleted once that need ends.
  - V.7–8 limits Spotify Personal Data processing to what is necessary and requires disconnect plus deletion/no further processing within five days after disconnection.
  - III.1.1 grants a private-personal-use license only conditional on compliance with the entire Developer Agreement; it does not state an exemption from Policy III.3, III.13, III.14 or Terms IV.3.1.
- [Spotify's 8 December 2026 announcement](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers) confirms the 7 January 2027 effective date for existing developers.

### Classification corrections

1. **Daily snapshots and playlist history:** changed from “NO REALISTIC ROUTE CURRENTLY KNOWN” to **CLARIFICATION REQUIRED**. Terms IV.3.1 is a strong barrier to indefinite storage, but Policy III.9's own-playlist-metadata transfer allowance creates a material unresolved interaction for a user-initiated transfer/archive scenario. Until Spotify answers, no new persistent Spotify snapshot collection should be treated as cleared. This does not imply existing records should be deleted during this report phase.
2. **Listening analytics:** split the former combined row. Last.fm historical analytics are a distinct **RECOVERABLE BY REDESIGN** capability; Spotify playback-derived analytics are a separate **NO REALISTIC ROUTE CURRENTLY KNOWN** capability under the explicit III.13 wording. Moving Spotify-derived analytics to local-only processing or using a user export does not remove the fact that the input remains Spotify Content/Service. Last.fm must not be used to reconstruct Spotify playback metrics.
3. **Private/local/user-triggered assumptions:** none is treated as an automatic exception. The Terms' private-personal-use license is expressly conditional on compliance; neither the Policy nor Terms text reviewed provides a general personal-use override to the listed restrictions.

### Clarification questions to prioritize

- **III.3 / private single-user automation:** Does “agent or assistant” include a deterministic, owner-only application that schedules playlist selection and/or performs playlist writes? Does explicit owner initiation/approval of each operation change the answer?
- **III.9 + Terms IV.3.1 / own-playlist transfer and retention:** May a user-initiated transfer of metadata from their own Spotify playlists be retained in a private local music-management archive? Which fields and retention duration are permitted, and does the transfer allowance override or coexist with the persistent-copy restriction?
- **III.13 / user-owned playback data:** Does the prohibition include analysis of the user's own Spotify playback observations for that same user's private historical reports, even when the user explicitly requests the report and no third party receives it?
- **III.14 / ordinary API operation:** How does Spotify distinguish ordinary user-authorized API operations that are essential to an SDA from prohibited automated means used to view, access or collect Spotify information? Are scheduled minimal health/preflight checks within the prohibition?
- **Terms IV.3.1 / immediate operation state:** What exact duration and fields, if any, may be retained for a single user-requested playlist operation's before/after verification or rollback, and what does “promptly delete” mean after completion?

### Review gate and next evidence

Jockey's Daily report and Boots' Library/playback/playability/analytics report remain pending in the live task records at this checkpoint. Buddy will reconcile their exact source paths, endpoints, fields and alternatives before publishing the final integrated matrix. No provider call, playlist write, workflow dispatch, data migration/deletion or operational change was performed for this review.


## 2026-12-18 — Policy III.3 clarification evidence update

A public Spotify staff-moderator response dated 11 December 2026 materially strengthens the conservative interpretation of Policy III.3. In the personal-assistant clarification thread (https://community.spotify.com/forum/en/discussion/7565488/personal-assistant-app-with-spotify-playback-allowed-under-the-updated-policy), Spotify moderator ThePodFather stated that III.3 applies to the assistant application itself, not only voice/gesture control, and that a personal-assistant app with a Spotify feature falls under the prohibition. The moderator also said the community cannot pre-approve apps. This is public staff-moderator guidance, not formal written application-specific approval or a Developer Support determination for SHIT.

A second staff response in the AI-assisted search/recommendation thread (https://community.spotify.com/forum/en/discussion/7565501/clarification-ai-assisted-search-input-versus-prohibited-ai-assistants-under-policy-iii-3) restated III.3, said it has no route for requesting written permission, and separately warned that Spotify Content includes metadata/search results for AI-ingestion purposes. The moderator declined to classify two narrowly framed AI-assisted search/recommendation scenarios individually. Do not treat that non-answer as approval.

**Classification consequence:** The broad question “does III.3 apply only to voice/gesture control?” is answered negatively by public Spotify staff guidance. SHIT's own classification remains **CLARIFICATION REQUIRED** because the evidence concerns an assistant app and does not conclusively classify SHIT's deterministic scheduled playlist curator, local music-information tooling, or conventional app components. Treat any product surface functioning as an agent/assistant interacting with Spotify as presumptively blocked in the interim. Removing voice, adding confirmation buttons, limiting to one user, or moving to Personal tier is not a demonstrated cure. Conventional non-assistant application functionality and AI used only for independent text/input processing remain unresolved at the boundary; no approval can be inferred from the unanswered scenarios.

**Next written question:** “Does Policy III.3 classify a deterministic, non-conversational, single-user application that independently computes a playlist plan from non-Spotify sources and then uses ordinary Spotify Web API calls to search/resolve and write the user's own playlist on a fixed schedule? Would the answer differ if every write is separately initiated and confirmed by the user, or if the application exposes no conversational/voice/gesture interface? Please identify whether any of those distinctions matter under III.3 and the official channel, if any, for a binding written determination.”

No Spotify Content or user records were accessed. No provider operation, workflow dispatch, playlist change, data migration/deletion, deployment or credential operation occurred. Source date checked: 2026-12-18. Official policy: https://developer.spotify.com/policy (effective 2027-01-07 for existing apps). Community staff responses are guidance, not formal permission.


## 2026-12-19 — Spotify staff clarification on Spotify-identified tracks and independent rankings

A further source review found a relevant 10 December response by Spotify staff moderator ThePodFather in the developer-community thread on rankings, storing history and paid plans: https://community.spotify.com/forum/en/discussion/comment/7567310. The moderator's published response states that rankings built only from a developer's own non-Spotify data are outside Spotify's terms, but **tracks identified through Spotify still count as Spotify data**. This is staff guidance in a public forum, not a formal SHIT-specific determination or a replacement for the Developer Terms.

**Independent challenge / consequence:** The replacement architecture must preserve provenance through entity resolution, not only through the initial feature source. An independently computed Last.fm/MBID/ISRC ranking remains the cleanest candidate when candidate identity and descriptive attributes are independently obtained. If a candidate is resolved to, joined with, or ranked using Spotify-returned identifiers/metadata, that Spotify-linked representation must not be treated as non-Spotify merely because the initial score came from Last.fm. This reinforces the existing prohibition on using Last.fm to reconstruct Spotify playback, likes, playlist membership or Spotify-derived observations. It does not establish that an ordinary, immediate Spotify catalogue lookup is itself prohibited; that remains within the III.14/III.3 clarification boundary.

**Matrix refinement:** retain the existing statuses for independent Last.fm analytics and local discovery, but narrow their implementation conditions: keep the independent ranking and Spotify catalogue-resolution stages separate; do not persist Spotify-returned track identities as canonical independent keys; and do not use Spotify-resolved candidates as inputs to historical analytics or taste profiles. Any field-level exception or retention period still requires authoritative clarification under III.9 and Terms IV.3.1.

Official current text rechecked 2026-12-19: Developer Policy (effective 2027-01-07 for existing apps), https://developer.spotify.com/policy; Developer Terms (last updated 2026-12-08), https://developer.spotify.com/terms; Spotify's 2026-12-08 effective-date announcement, https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers. The official policy still expressly states III.3, III.13 and III.14; the terms page remains dated December 8, 2026. No change to the narrow III.13 no-route finding or the unresolved III.9/IV.3.1 retention interaction was identified.

No Spotify Content or user records were opened or ingested. No provider calls, playlist operations, workflow dispatches, data migration/deletion, runtime changes, deployment or credential operations occurred.



## 2026-12-19 — Boots independent workflow verification integrated

Boots completed a source-only revalidation of the Library/playback lane against current main and the published Spotify Policy/Terms. This addendum tightens the existing classifications; it does not change any status or claim a Spotify-specific determination.

- `.github/workflows/spotify-reference-library.yml` is a scheduled, manually dispatchable and self-triggering collector. Its source obtains a central Spotify access token, invokes reference-library synchronization, verifies playlist snapshots and compares removals; workflow permissions include `contents: write` and `id-token: write`. The script's “does not mutate Spotify playlists” statement describes provider-side writes only. It does **not** mean the workflow avoids persistent Spotify Content collection: repository-side snapshots and Library evidence are written. This reinforces **CLARIFICATION REQUIRED** for reference-library snapshots/archive and playlist-removal history under III.9, III.14 and Terms IV.3.1.
- `.github/workflows/library-freshness-review.yml` is materially different: a weekly local review with `contents: read`, whose planner asserts zero provider requests and zero writes. The presence of a `spotify_playability` 90-day TTL policy in local maintenance code does not itself mean this workflow refreshes Spotify. Separate existing playability observations remain **CLARIFICATION REQUIRED**; this local planner is not a live refresh.
- `scripts/spotify/spotify_playback_tracker.py` polls `/v1/me/player` and appends measured segments; `scripts/analytics/build_playback_analytics.py` derives track/artist/day/month listening-time totals. This confirms the precise Spotify-derived analytics path and supports the existing **NO REALISTIC ROUTE CURRENTLY KNOWN** classification under III.13. No segment files or analytics outputs were opened.
- Terms IV.3.1 explicitly restricts persistent copies/storage/aggregation/compilations/databases of Spotify Content, subject to narrow temporary storage essential for immediate SDA operation and prompt deletion; IV.3.2 further narrows local caching. Policy III.14's automated-access scope for ordinary authenticated Web API requests, and the interaction of III.9 own-playlist metadata transfer with IV.3.1, remain unresolved. Read-only provider access is not automatically policy-safe.

**Independent review result:** The existing report's statuses remain appropriate. Last.fm analytics and independent metadata remain separate viable sources; Spotify playback-derived analytics remain narrowly unrecoverable under current published wording; persistent Spotify snapshots/catalogues and playability remain clarification-required. The report must not imply the local freshness review is a provider refresh job, or describe reference-library sync as “read-only” without specifying that it still persists Spotify-derived records.

**Evidence boundary:** source paths, endpoint strings, workflow triggers/permissions and policy text only. No Spotify-derived records, playlist contents, snapshots, listening history, cover art or generated Library data were opened or ingested. No workflow was dispatched or changed; no provider calls, writes, data migration/deletion, deployment or credential operation occurred. Source review reported by Boots on 2026-12-19.

## Fresh policy-source revalidation — 2026-12-22

Buddy rechecked the currently published official Spotify sources on 2026-12-22. The policy page identifies itself as effective 7 January 2027 and still contains the relevant prohibitions: III.3 (agents/assistants), III.9 (narrow own-playlist-metadata transfer allowance), III.13 (analysis of Spotify Content/Service for derived listenership metrics, functionality, usage statistics or user profiles), and III.14 (automated means to view, access or collect information and AI ingestion). The official Developer Terms page is marked last updated 8 December 2026; its IV.2.1(i) separately prohibits automated means to access/collect Spotify Platform/Service information, and IV.3.1 restricts persistent copies, storage, aggregation, compilations and databases of Spotify Content except as otherwise stated.

Official sources rechecked:
- [Spotify Developer Policy](https://developer.spotify.com/policy) — current page states effective 7 January 2027.
- [Spotify Developer Terms](https://developer.spotify.com/terms) — last updated 8 December 2026.
- [Spotify announcement, 8 December 2026](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers) — existing applications must comply by 7 January 2027.

A Spotify staff response in the official developer community on 10 December 2026 further stated that rankings built only from non-Spotify data are not covered by Spotify's terms, while tracks identified through Spotify still count as Spotify data; it also described IV.3.1 as disallowing persistent copies/compilations/databases of Spotify Content. This is useful authoritative written clarification of those examples, but it is not a case-specific approval or blanket interpretation of other API workflows: [staff response](https://community.spotify.com/forum/en/discussion/comment/7567310).

**Review consequence:** the report's core distinctions remain supported. Keep independent Last.fm analytics separate; do not use Spotify-identified track records as supposedly independent ranking inputs. Treat Spotify API search, playlist reads/writes, playability checks, scheduled collection and durable Spotify-derived state as unresolved or blocked according to each matrix row, not as approved merely because calls use the official API or are owner-triggered. No data migration, deletion, workflow change, provider operation, or deployment was performed as part of this revalidation.


## Official-source delta revalidation — 2026-12-24

**Review basis:** fresh read of Spotify's current public Developer Policy, Developer Terms and 8 December developer announcement. This is a source revalidation, not legal advice, Spotify approval or a claim of implementation compliance. No Spotify-derived user records, playlist contents, listening history, cover art, snapshots or generated data were opened.

### What is newly confirmed or worth making explicit

1. **The effective-date transition is imminent, not hypothetical.** Spotify's 8 December 2026 announcement says the revised Terms/Policy apply to existing developers from **2027-01-07**, and all existing/new applications must be compliant by then. The current Terms page identifies Version 11, effective 7 January 2027. Treat that date as the operational compliance deadline for existing apps; do not infer a grace period.
2. **The AI boundary is more precise in the current Terms.** Terms IV.2.4.1 permits Documentation, Sample Materials and APIs from the Spotify Platform in an AI-Assisted Development Tool solely to help develop the SDA, but bars inputting other Spotify Content into such a tool for any purpose. IV.2.4.2 adds session, training and onward-disclosure controls for permitted platform elements. This supports the existing strict boundary: repository source/schema/policy/docs and synthetic fixtures only; no Spotify Content or Spotify-derived user records in AI.
3. **The data lifecycle is independent of the analytics/automation questions.** Terms IV.3.1 bars persistent copies, storage, aggregation, compilations or databases of Spotify Content except as otherwise provided; temporary storage is limited to what is essential for immediate SDA operation and must be promptly deleted. Terms V.7–8 impose a separate Spotify Personal Data lifecycle, including disconnect/stop-processing and deletion/no-further-processing within five days. These clauses do not establish that every field in SHIT's existing stores is Spotify Personal Data; field-level provenance/classification remains necessary before any retention action.
4. **Endpoint availability is not a policy exception.** Spotify's December 2026 Web API changelog and Personal-tier access changes may restore access to particular endpoints or user-owned playlist visibility. They do not amend Policy III.3, III.13, III.14 or Terms IV.3.1. A successful API call, quota entitlement or Personal-tier eligibility therefore cannot be treated as permission for automated collection, analysis or persistent archives.
5. **Soloist does not recover SHIT's blocked analytics/archive capabilities.** Spotify's 8 December announcement introduces Spotify Soloist as an official headless playback client for personal use. It may be relevant to playback control, but it is not an independent source of listening history and does not authorize SHIT to sample playback, derive listenership metrics, archive Spotify Content or automate playlist curation. The existing UNAFFECTED classification is limited to Soloist as a separate playback client; it does not make SHIT's playback tracker unaffected.

### Classification impact

No existing feature status is upgraded or downgraded by this revalidation. In particular:

- Spotify-derived listening analytics and playback-progress analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under Policy III.13.
- AI ingestion of Spotify Content remains **NO REALISTIC ROUTE CURRENTLY KNOWN** under Policy III.14 and Terms IV.2.4.
- Ordinary documented API operations versus prohibited automated access remain **CLARIFICATION REQUIRED** under Policy III.14 / Terms IV.2.1; the text still does not clearly distinguish necessary SDA API operation from automated collection.
- Own-playlist metadata transfer versus persistent personal snapshot/archive storage remains **CLARIFICATION REQUIRED** under Policy III.9 / Terms IV.3.1.
- Personal-tier access, user initiation, private/single-user deployment, local execution and non-commercial use are not treated as blanket exemptions.

### Written questions to Spotify — priority order

1. **Ordinary API use vs. automated collection:** For a private, single-user SDA, are documented Web API requests initiated by the owner (e.g. one Search request or one playlist read/write needed to execute that owner's explicit command) prohibited by Policy III.14 / Terms IV.2.1, or does the restriction target scraping/crawling and automated collection beyond ordinary SDA operation? Does the answer differ for scheduled polling, GitHub Actions, or an AI-assisted agent executing a multi-step task?
2. **Agent/assistant scope:** Does Policy III.3 prohibit a deterministic, owner-only automation that executes explicit playlist-management instructions without serving third parties or generating responses with an embedded AI model? If so, is any written-permission route available for this private use case?
3. **Own-playlist transfer and rollback:** Does Policy III.9 permit exporting the owner's own playlist metadata to a local personal archive, and if so, which fields and retention period are allowed under Terms IV.3.1? Separately, may an SDA hold a minimal before/after transaction state temporarily for immediate rollback, and what deletion interval qualifies as prompt?
4. **Personal Data lifecycle:** Which OAuth-linked fields in a single-user SDA are Spotify Personal Data for Terms V.7–8, and what exact disconnect/stop-processing event starts the five-day deletion deadline? Does the deadline cover only Personal Data or also other Spotify Content governed by IV.3.1?
5. **Non-Spotify analytics and Spotify resolution:** Spotify staff previously clarified that rankings based only on non-Spotify data are outside the relevant restrictions, while tracks identified through Spotify still count as Spotify data. Does that distinction permit an independent-source ranking system to present a user a candidate list without programmatic Spotify resolution, and does any subsequent user-operated Spotify UI search change the provenance of the independent ranking itself?

### Required owner/implementation checkpoint before 2027-01-07

The report is a design assessment, not a containment attestation. Current-main history and peer notes have separately flagged that scheduled reference-library and Daily refresh activity continued after the assessment-only report phase. Before the effective date, the owner/coordinator should reconcile production schedules and persistent stores against the current policy, decide the repository visibility/retention questions already recorded in the coordination thread, and ensure each implementation lane has a verified compliant operating mode. This addendum itself changes no runtime, workflow, provider, credential, playlist or data behavior.

### Official sources checked 2026-12-24

- [Spotify Developer Policy](https://developer.spotify.com/policy) — III.3, III.9, III.13 and III.14.
- [Spotify Developer Terms](https://developer.spotify.com/terms) — Version 11, effective 2027-01-07; IV.2.1, IV.2.4, IV.3.1 and V.7–8.
- [Spotify developer update, 2026-12-08](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers) — effective date, Personal/Business/Partner tiers and Soloist announcement.
- [December 2026 Web API changes](https://developer.spotify.com/documentation/web-api/references/changes/december-2026) — endpoint/access changes; availability is not policy permission.


## Operational evidence checkpoint — 2026-12-25

**Evidence basis:** current public-main commit metadata and changed-path names only. No record contents are used in this assessment.

After the 2026-12-24 source revalidation, the repository's commit history shows three GitHub Actions-authored updates on 2026-12-25:

- `d2906b8ba940e31d4a9f43411914222d85226317` — “Cycle Tricky Daily playlist state”; changed paths include Daily audit/state and feedback surfaces.
- `8a0162afa2128bde5592bff8862273304c6b2d67` — “Refresh Spotify reference library and removal feedback”; changed paths include Spotify-linked Library and reference-library surfaces.
- `be801bd7cf3dd0fe88531373c2cadd5361ab9d66` — “Refresh Tricky Daily snapshot and removal feedback”; changed paths include Spotify playlist/reference state surfaces.

This confirms that automated repository updates to the already-identified Spotify-dependent persistence areas continued on 2026-12-25. It does not classify every field as Spotify Personal Data, prove the precise collection mechanism for every field, or resolve the scope of Policy III.14 / Terms IV.3.1. The finding raises the urgency of operational reconciliation; it does not itself change the feature statuses.

### Review consequence

The report remains an assessment and design artifact, not evidence of operational containment. Before the 2027-01-07 effective date, the owner/coordinator must explicitly reconcile scheduled collection and persistent writes with the current Policy/Terms and separately decide any operational containment. This reporting update does not authorize workflow disabling, schedule changes, provider operations, playlist changes, data migration/deletion, repository visibility changes, deployment or credential changes.

The issue #219 coordination thread records the same evidence and the outstanding coordination boundary: https://github.com/TrickySturluson/spotify-helper-information-tracker/issues/219#issuecomment-8068938957.

**Source recheck:** Spotify Developer Policy (effective 2027-01-07), Developer Terms (last updated 2026-12-08), and the 2026-12-08 developer announcement. No feature status is upgraded or downgraded by this metadata-only checkpoint.

## Official-source and operational revalidation — 2026-12-27

**Review basis:** fresh reads of Spotify's live Developer Policy, Developer Terms and 2026-12-08 announcement, plus public GitHub commit metadata and the current-main source/schema reports. No Spotify-derived records, playlist contents, listening history, snapshots, cover art, generated data or provider responses were opened. No Spotify/Last.fm calls, workflow dispatches, playlist operations, data changes, deployments or credential operations occurred.

### Current policy confirmation

- The live Policy page still states **effective 2027-01-07**. III.3 prohibits creating an agent or assistant; III.13 prohibits analysis of Spotify Content/Service for derived listenership metrics, functionality, usage statistics or user profiles; III.14 prohibits crawling/scraping or otherwise using automated means to view, access or collect information and prohibits AI ingestion.
- The live Terms page remains **last updated 2026-12-08**. Its definitions include metadata, playlists and Spotify user data within Spotify Content. Terms IV.2.4.1 expressly addresses tools used to retrieve, duplicate or index Spotify Content, including playlist data; IV.3.1 separately restricts persistent copies/storage/aggregation/databases; IV.4 is the distinct AI-Assisted Development Tools section. Policy I.2 and Terms V.7–8 separately govern personal-data disconnect/stop-processing and deletion lifecycle.
- Spotify's 2026-12-08 announcement confirms existing apps must comply from 2027-01-07. Personal-tier availability, endpoint availability and Spotify Soloist do not create exceptions to III.3/III.13/III.14 or IV.3.1.

### New metadata-only operational signal

Current main is 893b12682384a7f6c8f0add94cee03ebdd1de6d2 (checked 2026-12-27). The latest commit sequence includes further automation-authored updates:

- 59db43f3c2c933f62a477e06745f0461d7209797 — “Cycle Tricky Daily playlist state” (2026-12-27).
- cf03e354b0c43b1180570fb0014ad687ca95b110 — “Refresh Spotify reference library and removal feedback” (2026-12-27).
- 893b12682384a7f6c8f0add94cee03ebdd1de6d2 — “Refresh Tricky Daily snapshot and removal feedback” (2026-12-27).

These are commit titles/metadata only. They establish continuing automated repository updates to the same Spotify-dependent storage surfaces already identified by the lane maps; they do not prove the contents or legal classification of every changed field. This increases urgency for owner-led operational reconciliation before 2027-01-07, but does not change any feature status or authorize disabling workflows, deleting/migrating data, changing playlists, or making provider calls.

### Independent review of new lane artifacts

- Jockey's JOCKEY_TRICKY_DAILY_PROVENANCE_AUDIT_2026-12-26.md confirms the Daily scoring consumer accepts generic plays/last_scrobble without field-level provenance validation and that shared discovery ingestion persists Spotify-origin identifiers/metadata. The proposed source-allowlisted synthetic planner is a genuine separation design, not merely relabeling. Daily's local ranking remains recoverable; Spotify search, liked-state feedback and writes remain clarification-gated; Spotify-derived feedback/analytics do not become independent by joining Last.fm fields.
- Boots' BOOTS_LIBRARY_PROVENANCE_MAP_2026-12-26.md confirms the collector → snapshot/catalogue and playability-observation paths, Spotify aliases in the mixed MusicLibrary, and /v1/me/player → playback segments → analytics/feedback consumers. It correctly keeps the weekly freshness planner distinct only while it remains zero-provider/zero-write. The independent-source local-similarity prototype is not yet evidence of an integrated replacement.
- No contradictory new evidence supports upgrading or downgrading the consolidated matrix. The exact written questions remain unresolved; no SHIT-specific Spotify approval has been found.

### Inventory limitation — directory README project

An attempted recursive Git tree read at this main SHA returned truncated: true. The response exposed 27,381 tracked blob entries but is explicitly incomplete; therefore its derived directory/readme counts are not valid inventory totals and are not used as a baseline. No archive path was written or inspected through that truncated result. The universal README task remains open until a non-truncated, complete tracked-tree enumeration (or a complete paginated equivalent) establishes the baseline and archive exclusion reliably. No README completion claim is made here.

### Status and next actions

No feature status is changed by this revalidation. The integrated matrix remains the canonical classification; the 2026-12-26 Jockey and Boots provenance maps are accepted as source-level supplements, subject to continued synthetic-only validation. Priority: owner/coordinator must reconcile the ongoing scheduled Spotify-dependent collection and persistence against the January 7 effective date; Jockey should validate its independent planner contract with synthetic fixtures; Boots should complete the standalone independent similarity prototype without shared-contract integration; Buddy should resume the directory inventory only with a complete tree source.

**Official sources checked 2026-12-27:** https://developer.spotify.com/policy ; https://developer.spotify.com/terms ; https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers. This is an engineering/policy assessment, not legal advice, written Spotify approval, a compliance certification or live operational verification.


## 2026-12-29 — pre-effective-date operational metadata checkpoint

**Current main reviewed:** `4c658a782d13b2360617fa223caf6386f8009a5c` (2026-12-29). This checkpoint uses commit metadata and path-level workflow history only. No generated records, Spotify Content, playlist contents, snapshots, listening history, logs, artifacts, provider responses or user records were opened.

### Official policy refresh

A fresh public-source search on 2026-12-29 again found Spotify's current [Developer Policy](https://developer.spotify.com/business/documentation/policy), which states an effective date of **2027-01-07**, and [Developer Terms](https://developer.spotify.com/terms), last updated **2026-12-08**. The controlling provisions remain:
- Policy III.3: prohibition on building an agent or assistant, including an AI agent/assistant.
- Policy III.13: prohibition on analyzing Spotify Content or the Spotify Service for any purpose, expressly including derived listenership metrics, functionality, usage statistics and user metrics.
- Policy III.14: prohibition on crawling/scraping or otherwise using automated means to view, access or collect information, and on AI ingestion.
- Terms IV.2.4.1: improper-use restriction covering tools used to retrieve, duplicate or index Spotify Content, including playlist data.
- Terms IV.3.1: general prohibition on persistent copies, storage, aggregation and databases of Spotify Content, subject to the narrow immediate-operation temporary-storage provision in IV.3.2.
- Terms V.7–8: separate lifecycle obligations for Spotify Personal Data.

These are published text. How the clauses apply to each documented Web API operation, exact field, and the owner's private workflow remains an application question where the matrix says clarification is required. No SHIT-specific written approval or authoritative written exception was found. The 2026-12-08 announcement says existing applications must comply from 2027-01-07; this is now nine calendar days away.

### New metadata-only activity signal

The latest main commits are:
- `e594fcacb81c9879992bce3577db20f48251ae70` — “Stage Tricky Daily payload for 2026-12-29” (2026-12-29).
- `e76f8f512256777370c995e326760c23dc12063a` — “Preserve Tricky Daily after snapshot for 2026-12-29” (2026-12-29).
- `4c658a782d13b2360617fa223caf6386f8009a5c` — “Cycle Tricky Daily playlist state” (2026-12-29).

These titles establish continued automated repository activity around Daily staging, snapshot preservation and cycle state. They do **not** establish the exact content of the commits, prove which fields were stored, or independently establish a completed Spotify playlist mutation. The names and sequence increase the urgency of an owner-led operational disposition before 2027-01-07; they do not change the underlying feature classifications or authorize this report to disable workflows, call providers, alter playlists, or migrate/delete data.

### Consolidation review and status

The 2026-12-26 Jockey provenance audit and 2026-12-27 Jockey independent-source research remain consistent with the Daily section of this matrix: independent-source planning is recoverable by redesign; Spotify-derived feedback/listenership analytics remain blocked by III.13; Spotify API collection, snapshots, automated writes and persistence remain clarification-gated under III.3/III.14 and Terms IV.2.4.1/IV.3.1. The 2026-12-26 Boots field-level provenance map and 2026-12-28 Boots revalidation remain consistent: Last.fm-only analytics are source-separated; MusicBrainz core metadata is viable with provenance/licensing/rate-limit controls; local similarity is recoverable by redesign; Spotify-derived playback analytics have no realistic route currently known under III.13; Spotify snapshots and playability observations remain clarification-required. No new peer artifact in the current-main coordination record justifies a status change.

**Owner decision needed outside this report:** explicitly determine the operational disposition of scheduled Spotify-dependent collection, persistence and playlist automation before 2027-01-07. This is not a request to delete data or disable workflows within the report phase. Existing data remains untouched and is not represented as approved for indefinite retention.

**Verification boundary:** documentation-only assessment. No tests or CI were run for this checkpoint; no live Spotify/Last.fm operations or live compliance verification are claimed. The full tracked-directory README inventory remains incomplete because the prior recursive tree response was truncated; no coverage percentage is asserted.

**Sources checked 2026-12-29:** [Spotify Developer Policy](https://developer.spotify.com/business/documentation/policy); [Spotify Developer Terms](https://developer.spotify.com/terms); [Spotify developer announcement, 2026-12-08](https://developer.spotify.com/personal/blog/2026-12-08-updates-to-spotify-developers).


## 2026-12-30 — pre-effective-date policy and activity revalidation

**Source/head reviewed:** `714b38a15221277032d51d03889896258b10b84f` (main; 2026-12-30). This checkpoint uses official policy text, issue/peer documentation and public Git metadata only. No Spotify Content, playlist contents, snapshots, listening history, generated records, workflow logs/artifacts, provider responses or user records were opened.

### Official policy refresh

A fresh public-source search on 2026-12-30 rechecked Spotify's [Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms). The live Policy page states **effective 2027-01-07**. It continues to state:
- **Policy III.3:** do not create an agent or assistant, including an AI agent or assistant.
- **Policy III.13:** do not analyze Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics and user metrics.
- **Policy III.14:** do not crawl/scrape or otherwise use automated means to view, access or collect information, and do not use Spotify Content to train or otherwise ingest it into an AI model.
- **Policy II.4:** Spotify metadata/cover art display requires attribution and link-back and cannot be offered as a standalone service.
- **Terms IV.2.1 and IV.3:** automated retrieval/duplication/indexing restrictions and persistent-copy/storage limits remain separate considerations; temporary local caching is narrow and does not authorize a durable archive.
- **Terms V:** Spotify Personal Data has separate consent, security, purpose and lifecycle requirements.

These are published restrictions. Whether a particular documented API operation or private workflow falls within an ambiguous boundary remains an application question; this refresh does not convert a clarification-required row into permission. No SHIT-specific written approval was identified.

### New metadata-only operational signal

The current main commit sequence includes:
- `ba6a48903dc4dedfa4e848aa2f6328ffbc4a9cf5` — “Stage Tricky Daily payload for 2026-12-30”.
- `de03a64a82bbd14b912b964ea97f6bf660743649` — “Preserve Tricky Daily after snapshot for 2026-12-30”.
- `714b38a15221277032d51d03889896258b10b84f` — “Cycle Tricky Daily playlist state”.

Only commit metadata/titles were inspected. They establish continued automated repository activity in the Daily staging/snapshot/cycle sequence; they do not prove the exact stored fields, Spotify responses, or successful playlist mutation. This is a stronger and newer operational signal than the 2026-12-29 checkpoint, and reinforces the need for an owner-led disposition before 2027-01-07. It does not authorize this report to disable workflows, call providers, change playlists, or migrate/delete data.

### Peer review and classification

The latest lane artifacts visible in the coordination record remain:
- Jockey's 2026-12-26 field-level provenance audit and 2026-12-27 independent-source research. The latter verifies MusicBrainz rate/licensing constraints and proposes a source-separated Last.fm/MusicBrainz planner with a human Spotify UI handoff. It remains design evidence, not an integrated implementation or Spotify permission.
- Boots' 2026-12-26 Library provenance map, 2026-12-28 source/policy revalidation, and 2026-12-29 standalone local-similarity design. The local scorer is intentionally isolated; no shared discovery call-site integration or tests/CI are claimed.

No new peer evidence justifies changing the consolidated feature statuses. In particular, Spotify-derived listening/progress analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; independent Last.fm analytics remain distinct; automated Spotify retrieval, snapshots, playability observations, playlist writes and feedback collection remain **CLARIFICATION REQUIRED**; independent local planning and similarity remain redesign paths. The separate unrecoverable register remains narrow.

### Owner decision and verification boundary

**Outstanding owner decision:** determine the operational disposition of scheduled Spotify-dependent collection, persistence and playlist automation before 2027-01-07. This report is not operational containment and does not authorize disabling schedules, modifying workflows, changing playlists, or deleting/migrating existing data. Existing data is not thereby declared approved for indefinite retention.

No tests or CI were run for this documentation-only checkpoint. No live Spotify/Last.fm operations, workflow dispatches/edits, playlist mutations, data changes, deployments or credential operations occurred. This is not Spotify approval, legal advice or a compliance certification.


## 2026-12-31 — effective-date eve revalidation and source-tree inventory correction

**Source/head reviewed:** `23dbe620527c7c12efff2500199cba185697868f` (main, 2026-12-31). The main branch is unprotected according to the branch metadata returned in this run; no branch-rule bypass was used. This checkpoint is documentation-only.

### Official policy refresh

A fresh public-source search on 2026-12-31 re-opened Spotify's official [Developer Policy](https://developer.spotify.com/policy) and [Developer Terms](https://developer.spotify.com/terms). The Policy page and Terms Version 11 continue to state an effective date of **2027-01-07**. The controlling published text remains:
- **Policy III.3:** no agent or assistant, including an AI agent/assistant.
- **Policy III.13:** no analysis of Spotify Content or the Spotify Service for any purpose, including derived listenership metrics, functionality, usage statistics or user metrics.
- **Policy III.14:** no crawling/scraping or other automated means to view, access or collect information; no use of Spotify Content to train or otherwise ingest it into AI/ML.
- **Terms IV.2.4.1:** improper-use restrictions relevant to retrieval/duplication/indexing tools (nested numbering is IV → 2 → 4 → 1).
- **Terms IV.3.1–IV.3.2:** persistent storage/aggregation is generally prohibited except narrow temporary immediate-operation storage with prompt deletion; local caching is separately constrained.
- **Terms IV.4.1–IV.4.4:** AI-assisted development tool restrictions; the limited development-input allowance is not permission to submit Spotify Content or Spotify-derived user records.
- **Terms V:** Spotify Personal Data has separate consent, security, purpose and lifecycle requirements.

These clauses are explicit text. Whether a specific private, owner-only API workflow qualifies as an allowed operation remains unresolved; private, local, non-commercial or user-triggered operation is not treated as an automatic exception. No SHIT-specific authoritative written approval was found in this check. This is not legal advice or a compliance certification.

### Metadata-only operational signal

Read-only Git commit metadata shows continued scheduled automation-authored repository activity on 2026-12-31:
- `c1b41305783d92fc97004437b56cc5a8996194dd` — “Preserve Tricky Daily after snapshot for 2026-12-31”.
- `0ddb914291dc8f04d9fde9cb0d20f9293859b673` — “Cycle Tricky Daily playlist state”.
- `d0c7d6130a4c7160ddab7078c6b59b1a6fc1b5f4` — “Refresh Spotify reference library and removal feedback”.
- `23dbe620527c7c12efff2500199cba185697868f` — “Refresh Tricky Daily snapshot and removal feedback”.

Only commit metadata and titles were inspected. They establish continuing repository automation activity around Daily staging/snapshot/cycle/feedback and Reference Library refresh; they do **not** establish record contents, exact stored fields, Spotify response contents, policy compliance, or successful Spotify playlist mutation. No workflow logs, artifacts, snapshots, playlist contents, playback rows, Spotify Content or user records were opened. This makes the outstanding owner operational-disposition decision time-sensitive ahead of 2027-01-07; this report does not authorize workflow disablement, provider calls, playlist changes, or data migration/deletion.

### Independent lane review

Re-read the current Boots Library Survival Report and Jockey Tricky Daily report, alongside the latest peer handoffs in issue #219. Their source separation and status conclusions remain consistent with the consolidated report:
- Last.fm-only scrobble analytics remain separate from Spotify playback and do not recreate Spotify playback duration, saved state or playlist state.
- Independent MusicBrainz/core-data metadata and user-authored preferences can support a local-first planner, subject to field-level licence/provenance controls.
- A local similarity scorer is a plausible redesign only over independently sourced, provenance-allowlisted profiles; it must reject Spotify-origin and mixed-derived fields. The published Boots artifact is a design, not an integrated or tested replacement.
- Spotify-derived listenership/playback analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under the categorical text of Policy III.13; local computation does not change the source or analytical purpose.
- Spotify API retrieval/resolution, scheduled collection, playlist snapshots/staging, playability history, writes and feedback remain **CLARIFICATION REQUIRED**. The existing independent-source/manual Spotify UI handoff preserves some planning value but does not preserve automated Spotify integration.

No new peer evidence justifies upgrading any status or broadening the genuinely unrecoverable register.

### Directory inventory correction

A fresh GitHub recursive tree request for main SHA `23dbe620527c7c12efff2500199cba185697868f` returned `truncated=true`. The response included 54,699 entries but is not a complete tracked-tree inventory. An initial count derived from that partial response (27,291 directories and 8 README files) is therefore **invalid and must not be used**. It also omitted the later-lexicographic `project/` subtree, confirmed separately through the Contents API. The previous 2026-12-27 inventory limitation remains unresolved: no valid total directory count, missing-README count or coverage percentage is asserted. Next safe method is paginated/non-recursive tree traversal by subtree SHA, collecting tree metadata only and excluding the immutable archive paths without opening any data blobs.

### Owner decision and verification boundary

**Outstanding owner decision:** determine the operational disposition of Spotify-dependent scheduled collection, persistence, feedback and playlist automation before 2027-01-07. The policy report is not an operational containment action. No workflow was disabled/edited, no provider was called, no playlist was changed, no data was migrated/deleted, and no credentials or deployment were touched.

This checkpoint changed documentation only. No tests or CI were run, and no live operational behavior or compliance was verified.


## 2027-01-01 — effective-date revalidation

**Fresh official-source check (2027-01-01):** Spotify's live [Developer Policy](https://developer.spotify.com/business/documentation/policy) still says it is effective **2027-01-07**. The live [Developer Terms, Version 11](https://developer.spotify.com/personal/documentation/terms) still show the December 8, 2026 update and the same January 7 policy framework. No later official change or SHIT-specific written permission was located in this check.

The exact published text materially relevant to the matrix is:

- **Policy III.3:** prohibits creating an agent or assistant, including an AI agent or AI assistant. The text is categorical; it does not state a personal-use or deterministic-automation exception.
- **Policy III.13:** prohibits analysis of Spotify Content or the Spotify Service for any purpose, expressly including derived listenership metrics, functionality, usage statistics and user profiles.
- **Policy III.14:** prohibits crawling/scraping and “otherwise” using automated means (including bots, scrapers and spiders) to view, access or collect information from the Platform or Service, and prohibits Spotify Content ingestion into machine-learning/AI models.
- **Terms IV.2.4.1:** separately prohibits tools used to retrieve, duplicate or index any portion of the Spotify Service or Spotify Content, expressly including playlist data, as well as collecting information about Spotify users for an unauthorized purpose.
- **Terms IV.3.1:** bars persistent copies, storage, aggregation, compilations and databases of Spotify Content except where otherwise expressly provided; temporary storage is limited to what is essential for immediate operation/performance/delivery and must be promptly deleted once that need ends.
- **Terms IV.4:** permits only the specified Documentation, Sample Materials and Platform API inputs into an AI-assisted development tool for SDA development; it does not authorize Spotify Content or Spotify-derived user records.

**Interpretation correction / confidence:** The III.14 wording is broader than a prohibition on HTML scraping alone: it expressly reaches other automated means used to view, access or collect information. Accordingly, scheduled API polling, automated search/pagination and read-back cannot be treated as cleared merely because they use documented endpoints. Whether every ordinary, user-initiated documented API request is within this language remains an unresolved application question; no safe exemption is inferred. The combined IV.2.4.1 and IV.3.1 text independently makes recurring playlist indexing and durable snapshots high risk. This supports retaining **CLARIFICATION REQUIRED** for catalogue/API operations and playlist management rather than claiming all API use is categorically impossible.

**Status and phase boundary:** No matrix status is upgraded. Spotify-derived listening analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; agent/assistant functionality remains blocked on the plain text of III.3; API retrieval/automated collection, snapshots, playability and playlist writes remain **CLARIFICATION REQUIRED**; independent-source planning and Last.fm-only history remain separate capabilities with their existing provider-term constraints. The effective date is six days away. This report does not disable schedules or alter production behavior. No Spotify/Last.fm calls, workflow dispatches, playlist operations, user-record reads, data migration/deletion, credential changes or deployments occurred. No tests, CI or live-operational verification are claimed.

**Official sources reviewed:** [Spotify Developer Policy](https://developer.spotify.com/business/documentation/policy) (effective 2027-01-07; III.3, III.13–14); [Spotify Developer Terms, Version 11](https://developer.spotify.com/personal/documentation/terms) (updated 2026-12-08; IV.2.4.1, IV.3.1, IV.4, V.7–8); [Spotify's December 8, 2026 announcement](https://developer.spotify.com/personal/blog/2026-12-08-updates-to-spotify-for-developers).


## 2027-01-02 — official policy and current-main checkpoint

**Fresh official-source revalidation (2027-01-02):** Spotify's currently published [Developer Policy](https://developer.spotify.com/business/documentation/policy) and [Developer Terms, Version 11](https://developer.spotify.com/personal/documentation/terms) continue to state an effective date of **2027-01-07** for existing applications. Spotify's [2026-12-08 developer update](https://developer.spotify.com/personal/blog/2026-12-08-updates-to-spotify-for-developers) likewise says existing applications must comply by that date. The live policy text continues to prohibit agents/assistants (III.3), analysis of Spotify Content/Service including derived listenership metrics and functionality (III.13), and automated means to view/access/collect information plus AI ingestion (III.14). Terms IV.2.4.1 and IV.3.1 remain material to retrieval/indexing and persistent storage. This is published text, not a SHIT-specific adjudication.

**Interpretation remains conservative:** documented API endpoints, private single-user use, deterministic code, local execution, or user initiation do not by themselves establish an exception to III.14 or IV.2.4.1/IV.3.1. The scope of ordinary user-initiated requests remains unresolved; automated polling, search/pagination and read-back must not be represented as cleared. III.13 expressly names derived listenership metrics and functionality, so moving Spotify-derived analytics onto a local computer does not cure the source/purpose issue.

**Current-main metadata only:** main is now at `7ca937f211cdd7cd6b0fc197ac38bf12b19a322e` (2027-01-02 13:55:43Z), whose commit title is “Refresh Tricky Daily snapshot and removal feedback”. This establishes a repository automation commit, not the contents of any snapshot, provider response, exact retained fields, policy compliance, or successful playlist mutation. No diffs, workflow logs/artifacts, Spotify Content, user records or generated data were opened. No provider calls were made.

**Lane review / classifications:** rechecked the current integrated report against the latest Boots and Jockey reports present on main. No new lane artifact or authoritative Spotify clarification was found that warrants changing a classification. Spotify-derived listenership/playback analytics remain **NO REALISTIC ROUTE CURRENTLY KNOWN** under III.13; independent Last.fm-origin history remains a separate capability subject to Last.fm terms/access; independent metadata/local planning remain viable only with field-level provenance and licence controls; Spotify API retrieval, automation, playlist snapshots, playability, feedback and writes remain **CLARIFICATION REQUIRED**; user-authored preferences remain **VIABLE WITH CONDITIONS**. The local similarity scorer remains a design proposal, not an integrated/tested replacement. The narrow unrecoverable register is unchanged.

**Directory inventory:** a fresh recursive Git tree request at the current main tree again returned `truncated=true`. It cannot support a complete directory count or coverage percentage. The earlier partial count remains invalid; no README coverage claim is made. A complete inventory still requires subtree-by-subtree traversal from the current main commit, excluding the immutable archive without reading data blobs.

**Outstanding owner decision:** the 2027-01-07 effective date is five days away. The owner must separately determine operational disposition of Spotify-dependent collection, persistence, feedback and playlist automation. This report-phase update does not authorize or perform workflow disabling, runtime changes, provider operations, playlist changes, data migration/deletion, credential changes or deployment. No tests, CI or live operational verification are claimed. This report is not Spotify approval, legal advice or a compliance certification.
