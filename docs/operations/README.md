# Operational runbooks

This directory contains task-oriented procedures for owner-operated SHIT workflows.

## Contents

- [mobile-spotify-reauth.md](mobile-spotify-reauth.md) documents the mobile Spotify reauthorization procedure and its safety checks.

## Source of truth and maintenance

The relevant implementation, workflow definitions, and current project authorization remain authoritative; a runbook explains how an approved operation is performed but does not grant permission to perform it. Update procedures when the corresponding implementation or owner-approved operating process changes, and verify every referenced path and control.

## Safety

Treat authentication, credential handling, deployment, and provider operations as owner-controlled. Never include secret values in this directory. Do not run a procedure, contact Spotify, change credentials, or deploy merely because a runbook exists.
