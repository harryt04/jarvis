# Coolify MCP connection

Recorded: 2026-11-07. Updated: 2026-11-24. Scope: Harry's Coolify endpoint, credential location, and how agents use it.
**Retired, 2026-12-12.** Harry moved his apps to Vercel and is shutting this server down; see [the Vercel and Neon guide](vercel.md). Before shutdown, every app's env vars were exported to `~/.jarvis/secrets/coolify-env-export/` on the Linux workstation. The rest of this page is history.

Status: authenticated MCP audit and authorized deployment recovery on 2026-11-07. On 2026-11-09 the token was stored at the user level on the Linux workstation (below). No persistent harness MCP configuration is installed.

## Quick start for agents (2026-11-09)

1. **Find the token.** Look for `~/.jarvis/secrets/coolify-mcp-token`, a single-line file (directory `0700`, file `0600`). Harry chose this location on 2026-11-09 for his Linux workstation, which runs agents in the T3 Code harness. If the file is missing on a device, follow step 2. Never print, echo, copy into Git, or log its contents.
2. **If the token is missing, ask for it securely.** In T3, call `request_secret` with `delivery: "file"`, then copy the returned private file into place with `umask 077`, `mkdir -p ~/.jarvis/secrets`, `chmod 700`, and `chmod 600`. Never ask for the token in chat. If the user declines, use non-credentialed evidence such as response headers and say so.
3. **Use the token without exposing it.** Read it into a shell variable in the same command that uses it, `T="$(cat ~/.jarvis/secrets/coolify-mcp-token)"`, and send it as `Authorization: Bearer $T`. Do not enable shell tracing.
4. **Call MCP over HTTP.** POST JSON-RPC to `https://coolify.harryt.dev/mcp` with `Content-Type: application/json` and `Accept: application/json, text/event-stream`. Send `initialize`, then `tools/list` or `tools/call` (`{"name": "<tool>", "arguments": {}}`). On 2026-11-09 the server returned no `Mcp-Session-Id`, and calls worked without one. Responses may be SSE-framed, so parse from the first `{`.
5. **Or call the REST API.** `GET https://coolify.harryt.dev/api/v1/...` accepts the same Bearer token. For example, `/api/v1/applications` includes `git_branch` and `build_pack`; the MCP `list_applications` summary omits those.
6. **Start with read tools:** `coolify_help`, `get_infrastructure_overview`, `list_applications` (each entry includes `environment_name`), `list_deployments`, `get_logs`, and `list_env_keys` (names only).

### Authority boundary

The 2026-11-09 tool inventory shows this token has **full team write scope**. That covers `deploy`, `control` (start/stop/restart), `rollback_application`, create, update, and delete actions (`manage_*`, `create_*`), and `get_env_values`, which returns secret values. Having the token does not authorize using it. Without Harry's explicit request for that action in the current task, agents may use read and list tools only. Never call `get_env_values` unless Harry asked for that value. Changes to a deployed app go through its repository's normal Git/PR flow, and Coolify deploys from the configured branch.

### Deployment queue settings, 2026-11-09

At Harry's request, the server now runs at most **2 concurrent builds** (previously 3). Every application now auto-cancels superseded queued *and* building deployments. See [the burst-failure record](../research/coolify-deployment-burst-2026-11-09.md) for the evidence and the cancellation limits. When triggering deployments yourself, prefer `deploy` with `cancel_previous` over queueing duplicates. Re-check these settings before relying on them.

### Production inventory snapshot, 2026-11-09

All apps are in the Coolify project `web-hosting`. In the `production` environment, apps deploy from `master`, except `hair-n-there` and `repo-staff`, which deploy from `main`. Production apps: VoiceBridge, blockparty-prod, grub-roulette, hair-n-there, harryt.dev (portfolio), kanji-forge prod, mail-flow, pantry-iq prod, platter-prod, repo-staff, riseabovedrone, route roulette, tokei, and wiki. Two use legacy repository names that GitHub redirects: `pantry-iq prod` → `harryt04/pantry-iq-landing` (now `pantry-iq`), and `wiki` → `harryt04/markdown-webserver` (now `wiki`). Beta apps deploy from branch `gnhf`. Sunshine Flower Bar is served by Vercel, not Coolify. This is a snapshot: re-list before relying on it.

## Sky Survey release channels, 2026-11-24

At Harry's request, an agent set up Sky Survey's beta channel and prepared its
production channel, following `docs/pilot/release-channels.md` in
`harryt04/sky-survey`. This is a snapshot: re-list before relying on it.

- **Beta:** application `sky-survey beta` in `web-hosting` / `beta`, serving
  `https://beta.skysurvey.app` from `main` with the Dockerfile build pack and
  a dedicated PostgreSQL 18 resource, `sky-survey-beta-db`, in the `databases`
  project. Auto-deploy and previews are off. GitHub Actions deploys it by
  pinning `git_commit_sha` and calling the deploy API.
- **Production:** `sky-survey prod` still served `https://skysurvey.app` from
  `main` with Railpack and auto-deploy on at the time of writing. Converting
  it to the Dockerfile build, the `production` branch, and a dedicated
  database was planned but not done.
- Sky Survey is an exception to the Railpack default above: its repository
  owns a Dockerfile that runs migrations at startup.

Two API and builder facts observed on Coolify 4.7.5 that apply to other apps:

- `/api/v1/deploy?uuid=...` must be a `POST`. A `GET` returns "This endpoint
  has changed to a POST request."
- For Dockerfile builds, Coolify's own health check runs `curl` or `wget`
  inside the container. An image without either is rolled back as unhealthy
  even when the app is up. Turn the Coolify health check off to make Coolify
  use the image's `HEALTHCHECK` instead; the deploy log then says "Using the
  custom healthcheck from the Dockerfile."

## Railpack standard, 2026-11-11

Harry explicitly requested migrating the remaining beta apps to Railpack so
applications serving the same purpose use a consistent builder. Railpack is
the default automatic builder for his Coolify apps; the broader preference is
recorded in [Harry's context](../../context/harry.md#confirmed-tooling-consistency-preference-2026-11-11).

The live API reported Coolify 4.7.3, with all fourteen production apps already
using Railpack. The four beta apps on `gnhf` still used Nixpacks: Blockparty,
KanjiForge, PantryIQ, and Platter. Builder selection is per application;
the current configuration alone does not establish why they originally differed.

Migration checks preserve each beta branch and its existing commands. Explicit
build-only `RAILPACK_NODE_VERSION` settings select Node 22 for Blockparty and
PantryIQ and Node 24 for KanjiForge and Platter, including preview settings.
KanjiForge additionally needs `RAILPACK_BUILD_APT_PACKAGES="... python3"`
to carry over its native-module build dependency from `nixpacks.toml`.
The older Platter beta branch still has an npm lockfile and npm start override;
this builder migration does not establish package-manager parity with production.

All four beta deployments finished successfully using their existing `gnhf`
commits. A final live inventory showed all eighteen applications using Railpack.
All four beta homepages returned HTTP 200; PantryIQ `/api/health` returned
`{"status":"ok"}` and Platter `/api/v1/health` returned HTTP 200. Platter's
configured container health check passed. The other three apps have container
health checks disabled and report `running:unknown`; their HTTP responses and
startup logs were checked directly. Full authenticated application flows were
not exercised. Obsolete `NIXPACKS_NODE_VERSION` variables were removed from
both normal and preview scopes of the four beta apps. Production applications
were not changed. No application source changes were needed.

Current upstream guidance: [Nixpacks](https://nixpacks.com/docs) is in
maintenance mode and recommends Railpack. [Coolify's Railpack guide](https://coolify.io/docs/applications/builds/railpack)
still labels its integration Beta. Verify builds and runtime behavior when
changing builders; Nixpacks configuration files are not Railpack configuration.

## Confirmed and observed

Harry supplied `https://coolify.harryt.dev/mcp` and said he has an API token
in the Jarvis conversation on 2026-11-07. A token was later supplied through private secret entry for the read-only audit; its value is not recorded here.

Unauthenticated HTTPS probes on that date found:

- GET returned HTTP 405 with `Allow: POST`.
- A JSON-RPC `initialize` POST returned HTTP 401, `Unauthenticated.`, and
  `WWW-Authenticate: Bearer realm="mcp", error="invalid_token"`.

Use this URL as the remote MCP endpoint. The authentication challenge indicates
Bearer authentication (`Authorization: Bearer <token>`). *(Superseded 2026-11-09:
authenticated `initialize` returned HTTP 200 with Coolify MCP server 0.3.0 and
protocol `2025-06-18`. `/api/v1/version` also returned 200. See Quick start for
the tool inventory and authority boundary. Client-native MCP wiring is still unverified.)*

## Recommended token storage on macOS

*Historical recommendation from 2026-11-07. On a device where `~/.jarvis/secrets/coolify-mcp-token` exists, that file is the token location (see Quick start). Keychain remains an option on a Mac that has not been provisioned.*

Store the token in **macOS Keychain**, outside the Jarvis repository. This is a
recommendation, not a claim that a credential has already been installed.

In Keychain Access, choose the login keychain and create a new password item:

- Keychain Item Name (service): `jarvis.coolify.mcp`
- Account Name: your macOS login username (`whoami` shows it)
- Password: paste the Coolify API token

Keep the token out of chat, Git, Markdown, machine TOML, and shell history.
On another device, provision it separately through that device's credential store.
The item name above is a lookup convention, not a second copy of the secret.

## Client wiring, still to configure

Configure the chosen MCP client's remote HTTP connection with the endpoint above
and a Bearer token read from its supported credential mechanism. When the client
supports a token environment variable, use the proposed name `COOLIFY_MCP_TOKEN`.
An environment variable is only a delivery mechanism; Keychain remains the store.

For a local launcher, the Keychain value can be loaded without printing it:

```sh
export COOLIFY_MCP_TOKEN="$(security find-generic-password -s jarvis.coolify.mcp -a "$(whoami)" -w)"
# Start the MCP client from this shell, using its supported token-env setting.
unset COOLIFY_MCP_TOKEN
```

Avoid shell tracing when loading credentials. Do not paste the retrieval command
without command substitution: that would print the token. A GUI client may not
inherit this shell environment; verify its documented secret configuration before
claiming the connection is installed. No client-specific configuration is implied
by this example.

After configuring a client, verify authenticated initialization and inspect its
advertised tools before using them. Record verification date and limits here,
without capturing token values or private infrastructure responses.

Related: [storage boundaries](../setup-plan.md#storage-and-ownership) and
[provider loading](../research/provider-loading.md).

## Deployment and analytics follow-up, 2026-11-07

Harry confirms Coolify hosts his deployments. Authenticated MCP initialization and read tools worked for the audit. See the [recovery plan](../research/coolify-deployment-recovery-2026-11-07.md) for scoped live findings and analytics guidance. The earlier unauthenticated probes remain historical evidence. macOS Keychain storage above is still a recommendation, not a completed credential installation.
