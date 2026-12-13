# Cloudflare DNS

Recorded: 2026-12-12. Scope: how agents sign in to Harry's Cloudflare account and change DNS, and the record layout to preserve.
Status: `cf` CLI 1.1.0 (beta) authenticated on the Linux workstation (`omarchybtw`) on 2026-12-12 and used for the Vercel DNS cutover. Record details below are a snapshot: list live records before changing anything.

## Sign in

1. **Check the session.** `cf zones list` returns Harry's zones when signed in.
2. **Credentials live with the CLI.** On Linux, `~/.config/cloudflare/config/default.enc` (mode `0600`) holds an encrypted OAuth session with `zone.read` and `zone.write` scopes. The access token refreshes itself: it kept working past its first stated expiry on 2026-12-12. Never print, copy or commit it.
3. **If signed out,** ask Harry to run `cf auth login` and finish the browser flow. Never ask for a token in chat.
4. **R2, Workers and other products** may need scopes this session lacks. Ask Harry before re-authenticating with broader scopes.

## Finding commands

Discover commands with `cf cli search "<task>"`, then read `<command> --help`. The CLI asks agents to keep search queries anonymous: describe the action and resource type only, never a domain, ID, name or email. DNS work uses `cf dns records list|create|edit|update|delete|export`.

## Authority

The session can rewrite every record in every zone. Having it does not authorize using it. Before a write, show Harry the exact change (host, type, old value, new value) unless his current request already approved that change. Reading is always fine.

## Rules for DNS changes

- **DNS-only.** Every record pointing at Vercel has the proxy off (`proxied: false`, TTL auto), as Vercel recommends.
- **Use Vercel's target.** Get the record from `vercel domains inspect <domain>` after `vercel domains add`; on 2026-12-12 Vercel asked for a per-project CNAME (`<hash>.vercel-dns-017.com`), including for apex domains (Cloudflare flattens apex CNAMEs).
- **Add explicit records rather than editing wildcards.** Wildcards still cover other hosts.
- **Save before changing.** Record the old record's id, type and content (for example in `~/.dexter/tasks/<task>/`) so it can be restored. Roll back if the domain doesn't serve over HTTPS within ~15 minutes.
- **Verify** with `https://dns.google/resolve?name=<host>&type=CNAME` (the workstation has no `dig`) and `curl -sI https://<host>` showing `server: Vercel`.
- **Leave alone:** Tailscale host records under harryt.dev, Clerk CNAMEs, RepoStaff's AWS and ACM records, `beta.*` records, and mail (MX/TXT) records.

## Zone snapshot, 2026-12-12

Zones: hairnthere.com, harryt.dev, itachi.dev, kanjiforge.app, pantry-iq.com, repostaff.com, riseabovedrone.com, skysurvey.app, sunshineflowerbar.com, voicebridge.app.

- **On Vercel:** kanjiforge.app, pantry-iq.com, riseabovedrone.com, repostaff.com and hairnthere.com (apex plus `www`, which redirects to the apex), wiki.harryt.dev and rr.harryt.dev.
- **Still pointing at the retired home server:** the harryt.dev apex, the `*.harryt.dev` wildcard (which CNAMEs to the apex), and the other zones' `*` wildcards. Migration sessions are moving each remaining harryt.dev app to Vercel with its own explicit record. Moving the harryt.dev apex sends every harryt.dev host without its own record along with it.
- **Cleanup still open:** delete the leftover wildcards and the home-server records once Coolify is gone and every app has moved. Harry's home IP address is private: never record it in Jarvis.
