# Claude Code Session Handoff — Aloha MCP re-test, 2026-10-21

> **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · **Session date:** 2026-10-21 · **Tester:** Bình Hà Khoa via Claude Code desktop 2.1.295 (+ Claude Code CLI 2.1.306 for the native sign-in)
> **Host tested:** `https://mcp.conceptia.com/aloha/mcp`. **This is staging** (dev's wording, 10-20) · app `0.9.15` · gateway `ks_0.172` per dev
> **Previous handoff:** `Claude Session Handoff 2026-10-14.md`. Read it for the 10-12/10-14 history; this file supersedes its §1–§2 state.

> `NEW-nn` / `C7` are QA finding references, **not** Jira keys.

---

## 1. What this session did

| Ticket | What | Result | Status now |
|---|---|---|---|
| [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | Cambridge `as_of_date` documented optional but required | **PASS (staging)**: omit-path returns 3 real rows in ~2 s (was `KeyError` after ~78 s); exact/nearest honour `limit` | **Ready for UAT** (comment 21204) |
| [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) | Tokens were Graph-audience with `Files.Read.All` | **PASS (staging)**: fresh token `aud` = gateway app `1825a1fd-…`, `scp` = `mcp` only, accepted by staging. The gateway now advertises only `api://1825a1fd-…/mcp` | **Ready for UAT** (comment 21205) |
| [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) | **New, NEW-56, S4**: Cambridge `exact`/`nearest` paths return `YYYY-MM-DD 00:00:00.000`; the `list` path returns `YYYY-MM-DD` | Filed, assigned to quan, linked to KS-1136 and KS-1189 | To Do |

Regression check: KS-1134 still holds under the new Entra app. A `refreshToken` with the `mcpgw_rt.` prefix is persisted. This is artifact-level only; renewal was not re-timed.

## 2. BA rulings this session — keep applying them

1. **Staging only.** The BA has no production access. Test `mcp.conceptia.com` only, write "(staging)" in every verdict, and leave production to QA. Don't probe production hosts as "verification".
2. Earlier rulings still stand: comment only on **KS-1191** (dev's known limitation); nothing goes to Jira without the BA's explicit OK.

## 3. Current state of everything this QA thread touched (2026-10-21)

| Status | Tickets |
|---|---|
| **Ready for UAT** | KS-1132, 1133, 1134, 1135, 1136, 1181, 1182, 1183, 1187, 1188, 1192, 1193, 1194, 1195, 1196 · KS-1189 (since 10-08; UAT recommended Done) |
| **Development Complete** | [KS-1191](https://gendvn.atlassian.net/browse/KS-1191): the leak is fixed; the known limitation is with dev |
| **To Do — open bugs** | [KS-1205](https://gendvn.atlassian.net/browse/KS-1205) (`Autoscore` `ir`/`autoscore 5` below 12 periods, S3; no fix yet) · [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) (Cambridge date format, S4) |
| **Not touched by this thread** | KS-1095 (In Progress) · KS-1100, KS-1184, KS-1185, KS-1186 (To Do) |

## 4. Open items for the next session

| # | Item | Owner | Next step |
|---|---|---|---|
| 1 | KS-1205 and KS-1210 fixes | dev (quan) | When dev comments, re-run the calls in each ticket on staging |
| 2 | Production re-check of every Ready for UAT ticket | **QA** (not the BA) | Out of BA scope |
| 3 | KS-1192 inception definition: `incep_date` 2020-12-29 (Solovis) vs return history from 1995-07-31 | **BA → ask KS** | If KS means the track-record start, file a follow-up |
| 4 | KS-1191 known limitation (raw token forwarded when the gateway's own `client_id` is sent) | dev decides | Re-test only if dev changes it |
| 5 | KS-1196 gap: no *valid* Graph-audience token was available to prove `401` | — | Rests on dev's staging check; mention again only if QA can produce one |
| 6 | NEW-43 shared `client_id` + 12 QA probe clients left on staging `/register` | dev ruling | Still Draft in the register |

## 5. Gotchas — read before testing

- **The gateway switched Entra apps on 10-20.** Any older native `conceptia-aloha` session is dead. On 10-21 the stored record had no `refreshToken` and no decodable token until the BA signed in again.
- **Native sign-in, as done today:**
  - The Claude Code CLI is now installed globally via npm. On this machine run `claude.cmd`, not `claude`, because PowerShell's script policy blocks the `.ps1` shim.
  - If it ever needs reinstalling: `npm.cmd install -g --allow-scripts=@anthropic-ai/claude-code @anthropic-ai/claude-code`. Without `--allow-scripts`, npm 11 skips the postinstall and leaves a stub `claude.exe`.
  - Sign-in flow: `cd "D:\Data E\source\GenD"` → `claude.cmd` → `/mcp` → `conceptia-aloha` → **Authenticate** → work account in the browser → `/exit`.
  - `conceptia-aloha` is defined in the project file `D:\Data E\source\GenD\.mcp.json`. Run the CLI from that folder.
- **Token checks:** read `~/.claude/.credentials.json` → `mcpOAuth["conceptia-aloha|…"]`. Print field names, claim names and booleans only, never values. Confirm a token is accepted by sending it in an `initialize` POST from Python without printing it.
- **Two transports.** `mcp__a2d5960c…` is the claude.ai connector (works without the BA). `mcp__conceptia-aloha__*` is the native server, which needs the sign-in above and may be disconnected in the desktop session even after the CLI sign-in. Use curl/Python for native token checks.
- **Python on this machine:** `python -I` ignores `PYTHONIOENCODING`, so printing non-ASCII to the console fails (cp1252). Write output to a UTF-8 file instead.
- **Atlassian:** `atlassian-rovo` keeps failing to connect. Use the other Atlassian connector with `cloudId: gendvn.atlassian.net`. "Ready for UAT" is transition id `41`; there is no Done status.
- **Finding which tickets dev touched:** JQL `parent = KS-1066 AND updated >= "<date>"`, then read only comments created since that date. A bulk reassignment back to the BA also bumps `updated`, so check for a dev comment before treating a ticket as "fixed".

## 6. Files

| File | What |
|---|---|
| `Retest 0.9.15 — KS-1136 and KS-1196 verification (2026-10-21).md` | Today's report: verdicts, posted comment text, evidence |
| `../Test Guide/03_Aloha_MCP_Findings.md` | Register: 10-21 header, NEW-56 row. **Next free ID: NEW-57** |
| `Claude Session Handoff 2026-10-14.md` | Previous handoff (10-12 and 10-14 rounds) |

## 7. Jira trail — 2026-10-21 (UTC)

| Time | Action |
|---|---|
| ~02:40 | Created [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) (NEW-56), linked *Relates* to KS-1136 and KS-1189 |
| 03:42 | Comment 21204 on KS-1136; comment 21205 on KS-1196 |
| 03:42 | KS-1136, KS-1196 → Ready for UAT |
