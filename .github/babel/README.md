# Babel continuation prompt

This directory holds the repository-hosted continuation prompt for the SHIT Documentation & Continuity (Babel) workflow.

## Contents and ownership

- `CONTINUATION_PROMPT.md` defines the prompt text consumed by the Babel continuation workflow.
- The workflow definition itself lives in [../workflows/](../workflows/); this folder does not contain executable workflow logic.
- The maintained human-facing operating guide is [../../docs/BABEL.md](../../docs/BABEL.md), with Buddy-specific guidance in [../../docs/BABEL_CHATGPT_BUDDY.md](../../docs/BABEL_CHATGPT_BUDDY.md).

## Maintenance and safety

Keep prompt text aligned with the governing repository rules, worker lanes, authorization boundaries, and current task handoffs. Do not place credentials, tokens, Spotify-derived user records, playlist contents, or listening history in prompt files. Changes here affect automation instructions and should be reviewed against the workflow that consumes them; this README is explanatory and does not authorize workflow dispatches or settings changes.
