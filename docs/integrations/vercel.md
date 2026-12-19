# Vercel and Neon

Recorded: 2026-12-12. Scope: Harry's Vercel account, how agents sign in and work there, the Neon Postgres databases attached through the Vercel Marketplace, and the platform gotchas learned while moving his apps off Coolify.
Status: CLI authenticated and used on the Linux workstation (`omarchybtw`) on 2026-12-12. Inventory below is a snapshot: re-list before relying on it.

## Hosting decision, 2026-12-12

Harry moved his web apps from self-hosted Coolify to Vercel because bot traffic kept taking his home network down and the Coolify VM kept running out of resources. Confirmed choices:

- **Plan: Hobby (free).** None of the apps is commercial (FOSS projects or unlaunched ideas), so Hobby's non-commercial terms fit. Upgrade only on Harry's request.
- **Database: Postgres on Neon, through the Vercel Marketplace.** Harry standardized every app on Postgres; MongoDB code is converted before an app deploys. Start fresh: no data migration, no users assumed.
- **Analytics: Vercel Web Analytics and Speed Insights.** PostHog is abandoned in every app.
- **Beta environments dropped.** Production only. Preview deploys share the production Neon database until Harry creates beta environments.
- **Sky Survey stays off Vercel.** It goes to a VPS because of special deployment needs.

## Sign in

1. **Check the session.** `vercel whoami` prints `harryt04`. Team scope is `harryt04s-projects`; pass `--scope harryt04s-projects` when a command can't infer it.
2. **Credentials live with the CLI.** On Linux, `~/.local/share/com.vercel.cli/auth.json` (mode `0600`) holds an access token and refresh token. The CLI refreshes it; never print, copy or commit it.
3. **If signed out,** run `vercel login` and let Harry finish the browser device flow. Never ask for a token in chat.
4. **No MCP needed.** The `vercel@claude-plugins-official` plugin offers a Vercel MCP server, but Harry chose the CLI on 2026-12-12; the MCP stays unauthenticated.

`vercel api <path>` calls the REST API with the CLI's credentials. A `DELETE` needs `-X DELETE --dangerously-skip-permissions`; without the flag it silently does nothing in a non-interactive shell.

## Authority

The CLI session has full control of the account. Having it does not authorize using it. Creating projects, changing env vars, deploying to production, attaching domains and adding integrations need Harry's request in the current task. Reading (`vercel ls`, `vercel inspect`, `vercel env ls`, `vercel logs`) is always fine.

## Gotchas

- **First deploy must be production.** An explicit preview deploy of a never-deployed project is rejected. Run `vercel deploy --prod --skip-domain` once, then previews work. `--skip-domain` leaves the deployment off the production domains; promote or redeploy before a domain cutover.
- **Deployment Protection** returns 302 to a login page for anonymous requests to `*.vercel.app` URLs. Use `vercel curl <url>` to test them. Production custom domains are not protected.
- **One concurrent build** on Hobby. Merging several repos at once queues their builds; `Queued` is normal.
- **Migrations run only in production builds,** with Neon's unpooled URL, so a preview build can't alter the shared database:
  `if [ "$VERCEL_ENV" = production ]; then DATABASE_URL="${DATABASE_URL_UNPOOLED:-$DATABASE_URL}" pnpm db:migrate || exit 1; fi; pnpm build`
  Put it in `vercel.json` `buildCommand` (or the project setting).
- **Hobby limits:** cron at most once a day, functions up to 300 s, 4.5 MB request bodies, no long-running processes or WebSocket servers. Apps with realtime or job workers (Blockparty, Platter) need a redesign first.
- **Analytics on Hobby:** Web Analytics records page views but no custom events, so PostHog events are dropped rather than converted. Speed Insights is free for 10,000 events per 30 days shared across the whole team; turning on its paid tier returned HTTP 402.
- **Porting env vars from Coolify:** Harry exported every Coolify app's env vars on 2026-12-12 to `~/.jarvis/secrets/coolify-env-export/<coolify-app-name>.json` (machine-local, `0600`). Use `real_value`, fall back to `value`, skip `is_preview` entries, and pipe values straight into `vercel env add` without printing them. Drop Mongo URIs, PostHog, `COOLIFY_*` and `SERVICE_*` vars.

## Neon through the Marketplace

- Neon's terms were accepted for the team on 2026-12-12 (`vercel integration accept-terms neon`). Add a database with `vercel integration add neon`: free plan, region `iad1`, named `<project>-db`, connected to Production, Preview and Development. No separate Neon account or CLI is needed.
- The integration injects `DATABASE_URL` (pooled) and `DATABASE_URL_UNPOOLED` plus `PG*`/`POSTGRES_*` aliases.
- Free tier caps storage and compute hours per project; check [Neon's pricing](https://neon.com/pricing) before promising capacity. Compute scales to zero after 5 minutes idle (not configurable on Free); the first query after that usually waits under half a second.
- The pooled URL doesn't support `LISTEN`/`NOTIFY` or session state. Use the unpooled URL for migrations and anything session-bound.
- `vercel integration list` shows each database and the project it serves.

## Inventory snapshot, 2026-12-12

| Project | Repo | Domain | Neon DB |
| --- | --- | --- | --- |
| kanji-forge | harryt04/kanji-forge | kanjiforge.app, www | kanji-forge-db |
| pantry-iq | harryt04/pantry-iq | pantry-iq.com, www | pantry-iq-db |
| wiki | harryt04/wiki | wiki.harryt.dev | none |
| route-roulette | harryt04/route-roulette | rr.harryt.dev | none |
| rise-above-drone | harryt04/rise-above-drone | riseabovedrone.com, www | none |
| repo-staff | harryt04/repo-staff (root `apps/marketing`) | repostaff.com, www | none |
| hair-n-there | harryt04/hair-n-there | hairnthere.com, www | none |

Migration sessions launched 2026-12-12 were converting MailFlow, portfolio (harryt.dev), VoiceBridge, Tokei, Grub Roulette, Blockparty and Platter; projects and databases for some of them already existed. Their shared brief and launch receipts are machine-local under `~/.dexter/tasks/vercel-mongo-migration/`. Harry called PantryIQ defunct on 2026-12-12. DNS for every domain is on Cloudflare: see [the Cloudflare guide](cloudflare.md).
