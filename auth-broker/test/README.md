# Auth broker tests

This directory contains automated tests for the Cloudflare Worker authentication broker.

## Test families

- Credential-store unit and integration coverage exercises encrypted persistence behavior and its Durable Object integration boundary.
- Refresh-lock tests cover serialized refresh coordination.
- Security tests cover request authorization and security invariants.
- Workflow-inventory tests validate the repository's workflow identity inventory.
- `network.js` and `worker-setup.js` provide test-only network and Worker setup support.

## Source of truth and maintenance

The implementation under [../src/](../src/) and the package/test configuration at the `auth-broker/` root define the behavior under test. Update tests alongside approved implementation changes; use synthetic credentials and fixtures only.

## Safety

Tests must not require real Spotify credentials, expose secret values, mutate a production account, deploy the Worker, or perform live provider writes. A passing test suite is not proof of production deployment or live Spotify operation.
