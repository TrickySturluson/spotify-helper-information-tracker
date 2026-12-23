import test from "node:test";
import assert from "node:assert/strict";
import { generateKeyPairSync, sign } from "node:crypto";
import { handleRequest, OAuthStateStore } from "../src/index.js";

const REPOSITORY = "TrickySturluson/spotify-helper-information-tracker";
const WORKFLOW_REF = REPOSITORY + "/.github/workflows/shit-workflow-control.yml@refs/heads/main";

function b64url(value) {
  return Buffer.from(value).toString("base64url");
}

function makeJwt(privateKey, claims) {
  const header = b64url(JSON.stringify({ alg: "RS256", typ: "JWT", kid: "workflow-admin-test" }));
  const payload = b64url(JSON.stringify(claims));
  const input = header + "." + payload;
  return input + "." + sign("RSA-SHA256", Buffer.from(input), privateKey).toString("base64url");
}

function request(body, token) {
  return new Request("https://broker.example/internal/workflow-admin", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: "Bearer " + token } : {}),
    },
    body: JSON.stringify(body),
  });
}

test("workflow admin endpoint disables only a known workflow and verifies the new state", async () => {
  const oidcPair = generateKeyPairSync("rsa", { modulusLength: 2048 });
  const appPair = generateKeyPairSync("rsa", { modulusLength: 2048 });
  const now = Math.floor(Date.now() / 1000);
  const claims = {
    iss: "https://token.actions.githubusercontent.com",
    aud: "shit-workflow-admin",
    iat: now - 10,
    nbf: now - 10,
    exp: now + 240,
    repository: REPOSITORY,
    repository_owner_id: "337022631",
    actor_id: "337022631",
    ref: "refs/heads/main",
    event_name: "issues",
    workflow_ref: WORKFLOW_REF,
    run_id: "123456",
    run_attempt: "1",
  };
  const oidcToken = makeJwt(oidcPair.privateKey, claims);
  const jwk = oidcPair.publicKey.export({ format: "jwk" });
  const originalFetch = globalThis.fetch;
  let claimAvailable = true;
  const githubCalls = [];
  globalThis.fetch = async (input, init = {}) => {
    const url = new URL(String(input));
    const method = init.method || "GET";
    if (url.hostname === "token.actions.githubusercontent.com") {
      return Response.json({ keys: [{
        ...jwk, kty: "RSA", use: "sig", alg: "RS256", kid: "workflow-admin-test",
      }] });
    }
    if (url.hostname === "api.github.com") {
      githubCalls.push({ method, path: url.pathname });
      if (url.pathname === "/repos/TrickySturluson/spotify-helper-information-tracker/installation") {
        return Response.json({ id: 4567 });
      }
      if (url.pathname === "/app/installations/4567/access_tokens" && method === "POST") {
        return Response.json({ token: "short-lived-installation-token" });
      }
      if (url.pathname === "/repos/TrickySturluson/spotify-helper-information-tracker/actions/workflows" && method === "GET") {
        return Response.json({
          total_count: 1,
          workflows: [{
            id: 8765,
            name: "Legacy Babel Continuation",
            path: ".github/workflows/babel-ai-continuation.yml",
            state: "active",
          }],
        });
      }
      if (url.pathname === "/repos/TrickySturluson/spotify-helper-information-tracker/actions/workflows/8765/disable" && method === "PUT") {
        return new Response(null, { status: 204 });
      }
      if (url.pathname === "/repos/TrickySturluson/spotify-helper-information-tracker/actions/workflows/8765" && method === "GET") {
        return Response.json({
          id: 8765,
          name: "Legacy Babel Continuation",
          path: ".github/workflows/babel-ai-continuation.yml",
          state: "disabled_manually",
        });
      }
    }
    throw new Error("Unexpected outbound request: " + method + " " + url.href);
  };

  const env = {
    BROKER_BASE_URL: "https://broker.example",
    GITHUB_APP_ID: "123456",
    GITHUB_APP_PRIVATE_KEY: appPair.privateKey.export({ type: "pkcs8", format: "pem" }),
    AUTH_RATE_LIMITER: { limit: async () => ({ success: true }) },
    OAUTH_STATE: {
      idFromName: (name) => name,
      get: () => ({
        fetch: async (url, init) => {
          assert.equal(String(url), "https://oauth-state.internal/claim");
          const input = JSON.parse(init.body);
          assert.equal(input.key, "oauth:workflow-admin:42");
          const claimed = claimAvailable;
          claimAvailable = false;
          return Response.json({ value: claimed });
        },
      }),
    },
  };

  try {
    const body = {
      schema: "shit.workflow-control.v1",
      operation: "disable",
      workflow: "babel-ai-continuation.yml",
      issueNumber: 42,
    };
    const first = await handleRequest(request(body, oidcToken), env);
    assert.equal(first.status, 200);
    assert.deepEqual(await first.json(), {
      ok: true,
      issueNumber: 42,
      operation: "disable",
      workflow: {
        id: 8765,
        name: "Legacy Babel Continuation",
        path: ".github/workflows/babel-ai-continuation.yml",
        state: "disabled_manually",
      },
    });
    assert.ok(githubCalls.some((call) => call.method === "PUT" && call.path.endsWith("/8765/disable")));

    const beforeReplay = githubCalls.length;
    const replay = await handleRequest(request(body, oidcToken), env);
    assert.equal(replay.status, 409);
    assert.deepEqual(await replay.json(), { error: "command_replayed" });
    assert.equal(githubCalls.length, beforeReplay);

    const wrongEventToken = makeJwt(oidcPair.privateKey, { ...claims, event_name: "workflow_dispatch" });
    const wrongEvent = await handleRequest(request({ ...body, issueNumber: 43 }, wrongEventToken), env);
    assert.equal(wrongEvent.status, 401);
    assert.deepEqual(await wrongEvent.json(), { error: "unauthorized" });
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("workflow admin endpoint rejects missing OIDC identity and malformed commands", async () => {
  const env = {
    BROKER_BASE_URL: "https://broker.example",
    AUTH_RATE_LIMITER: { limit: async () => ({ success: true }) },
    OAUTH_STATE: { idFromName: (name) => name, get: () => ({ fetch: async () => Response.json({ value: true }) }) },
  };
  const validBody = {
    schema: "shit.workflow-control.v1",
    operation: "status",
    workflow: "babel-ai-continuation.yml",
    issueNumber: 7,
  };
  const missingToken = await handleRequest(request(validBody), env);
  assert.equal(missingToken.status, 401);
  assert.deepEqual(await missingToken.json(), { error: "unauthorized" });

  const malformed = await handleRequest(request({ ...validBody, workflow: "../secrets.yml" }), env);
  assert.equal(malformed.status, 400);
  assert.deepEqual(await malformed.json(), { error: "invalid_request" });
});

test("OAuth-state workflow command claims are atomic and reject replay", async () => {
  const values = new Map();
  let transactionTail = Promise.resolve();
  let alarm = null;
  const storage = {
    get: async (key) => values.get(key),
    put: async (key, value) => values.set(key, value),
    delete: async (key) => values.delete(key),
    getAlarm: async () => alarm,
    setAlarm: async (value) => { alarm = value; },
    transaction: (callback) => {
      const current = transactionTail.then(() => callback({
        get: async (key) => values.get(key),
        put: async (key, value) => values.set(key, value),
        delete: async (key) => values.delete(key),
      }));
      transactionTail = current.catch(() => {});
      return current;
    },
    list: async ({ prefix }) => new Map([...values].filter(([key]) => key.startsWith(prefix))),
  };
  const store = new OAuthStateStore({ storage });
  const makeClaim = () => new Request("https://oauth-state.internal/claim", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      key: "oauth:workflow-admin:42",
      value: { operation: "disable", workflow: "babel-ai-continuation.yml" },
      ttl: 900,
    }),
  });
  const responses = await Promise.all([store.fetch(makeClaim()), store.fetch(makeClaim())]);
  const results = await Promise.all(responses.map((item) => item.json()));
  assert.deepEqual(results.map((item) => item.value).sort(), [false, true]);
  assert.ok(alarm > Date.now());
});
