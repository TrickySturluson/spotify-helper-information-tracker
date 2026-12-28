# Buddy — official-source revalidation (2026-12-28)

**Baseline:** `main` at `569427bab35b7b28f7d02800d40839fa255846b9` (checked before publication).
**Scope:** official Spotify public policy/terms and existing compliance documentation only. No Spotify-derived user records, playlist contents, listening history, cover art, snapshots, or generated data were opened. No Spotify/Last.fm API calls, writes, deployments, workflow dispatches, credential operations, or data changes were performed.

## Current official sources

- [Spotify announcement, 2026-12-08](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-developers): states that existing developers' updated Terms and Policy take effect **2027-01-07** and that existing/new applications must be compliant by then.
- [Spotify Developer Terms, Version 11](https://developer.spotify.com/terms): current page identifies Version 11 and the 2027-01-07 effective date.
- [Spotify Developer Policy](https://developer.spotify.com/policy): current published policy includes the restrictions summarized below.

## Material clauses rechecked

| Clause | Published rule | Assessment for SHIT |
|---|---|---|
| Terms IV.2.1 | Prohibits scraping/automated collection from Spotify Platform/Service and using Spotify Content to train, improve, or otherwise ingest into AI models. | Explicit text. Do not send Spotify Content or derived user records to AI tools. Do not assume ordinary scheduling, private use, or local execution is an exception. |
| Terms IV.3.1–IV.3.2 | Restricts persistent copies, storage, aggregation, compilations and databases; temporary storage is limited to what is essential for immediate SDA operation and must be promptly deleted. Local caching exceptions are narrow. | Explicit text. Historical playlist/catalogue archives and indefinite snapshots remain retention risks; the own-playlist transfer exception does not itself settle retention. |
| Terms IV.4 | Permits only documentation, sample materials and APIs as inputs to AI-assisted development tools for SDA development; other Spotify Content is prohibited. | Explicit text. Code/schema/policy-only review is the safe boundary used here. |
| Terms V.7–V.8 | Spotify Personal Data processing must be necessary for the SDA; disconnection/stop instructions trigger lifecycle obligations, including deletion/no longer requesting or processing within five days. | Explicit text. Exact classification and lifecycle of each persisted field still require provenance mapping. |
| Policy III.3 | Prohibits creating an agent or assistant, including an AI agent or AI assistant. | Explicit text; whether the specific single-owner deterministic scheduled curator is an assistant remains an application question. Public community guidance is not a SHIT-specific written determination. |
| Policy III.9 | Allows transfer of a user's personal data or metadata of the user's own playlists to another service. | Explicit narrow allowance; interaction with persistent storage and account-wide collection remains unresolved. |
| Policy III.13 | Prohibits analysing Spotify Content or Service for any purpose, including derived listenership metrics, benchmarking, functionality, usage statistics, user metrics and user profiles. | Explicit text. Spotify-derived playback/listening analytics remain a narrow no-route finding under current wording. Independent Last.fm analytics remain a separate capability, not a reconstruction of Spotify analytics. |
| Policy III.14 | Prohibits crawling/scraping or otherwise using automated means to view, access or collect information, and AI ingestion. | Explicit text; treatment of normal authorized Web API requests in SHIT's specific workflows is unresolved. |

## Consolidation review checkpoint

The existing integrated report already accounts for Jockey's Daily report and Boots' Library/playback report and records the main capability classes: independent Last.fm analytics, independent metadata and local planning can survive with provenance controls; Spotify catalogue resolution, playlist automation, persistent snapshots, playability refresh and authentication automation remain clarification-gated; Spotify-derived playback metrics and AI ingestion remain the narrow no-route cases.

This revalidation found no published change that would justify upgrading those classifications. Spotify's December 8 announcement also advertises Spotify Soloist as an official headless playback client for Linux, macOS and Windows for personal use. Soloist is a playback client, not evidence of permission for SHIT to automate playlist management, persist Spotify Content, or derive listening analytics; it does not resolve the matrix's blockers.

## Written clarification questions still needed

1. **Policy III.3:** Does a private, single-owner, deterministic application that schedules Spotify playlist curation and invokes Spotify APIs constitute a prohibited agent/assistant, even without generative AI or other end users?
2. **Policy III.14:** Are normal, user-authorized Web API requests by such an application considered prohibited automated access/collection, or is there a distinction for API operations expressly exposed for the requested user action?
3. **Policy III.9 + Terms IV.3.1:** Does the own-playlist metadata transfer allowance permit any temporary or persistent local representation needed to stage and complete a user-requested transfer/management operation? If so, which fields, scope and retention interval?
4. **Terms IV.3.1:** May a short-lived before/after representation be retained solely to support immediate rollback of a user-requested playlist mutation, and what deletion point/interval is required?
5. **Policy III.13:** Is any analysis of Spotify playback-progress state to derive listening intervals, track totals or listening-time metrics permitted? Current text appears to prohibit the purpose; ask only to confirm scope, not to presume a local/personal exemption.
6. **Terms V.7–V.8:** Which SHIT account-linked fields are Spotify Personal Data, and what precise disconnect/stop lifecycle is expected for any permitted operational state?

No authoritative written Spotify answer specific to SHIT was present in the inspected repository materials. Do not treat community statements as permission.

## Next Buddy actions

- Keep the integrated matrix's statuses unchanged until an authoritative answer or materially new source evidence supports a change.
- Continue reviewing new Jockey/Boots artifacts by exact blob/commit and return technical gaps to their authors; do not take over their lanes.
- Revisit the full tracked-directory README inventory separately. The recursive Git tree response currently truncates on this repository's very large generated-data tree; its partial count must not be presented as a complete inventory. Use per-subtree traversal of Git tree objects and exclude the immutable archive before claiming coverage.
- No data migration/deletion, workflow disabling, provider operation, deployment, or credential change is authorized by this report checkpoint.
