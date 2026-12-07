# Claude Code Session Handoff — Aloha MCP dev-fix re-tests (KS-1066)

> **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · **Session dates:** 2026-10-12 → 2026-10-14 · **Tester:** Bình Hà Khoa via Claude Code desktop 2.1.295
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · **Builds seen:** app `0.9.13` (10-12) → `0.9.14` (10-14); gateway `ks_0.170` → `ks_0.172` (per dev)
> **Purpose:** let the next session pick up without re-deriving anything.

> `NEW-nn` and `C1…C6` are QA finding references, **not** Jira keys.

---

## 1. State at handoff

**Round 1 — the 9 dev fixes from 2026-10-08:** all 9 are in **Ready for UAT**.

| Ticket | Bug | Result | Status |
|---|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | TLS 1.0/1.1 on `mcp.conceptia.com` | PASS | Ready for UAT |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | Graph-audience token | 4/5 PASS; headline split to KS-1196 | Ready for UAT |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | No refresh token / 75-min session death | PASS. Silent renewal proven 65 min past expiry; still renews after the `ks_0.172` redeploy | Ready for UAT |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | `smpublic_dashboard` fails | PASS | Ready for UAT |
| [KS-1181](https://gendvn.atlassian.net/browse/KS-1181) | `filter_cond` subquery SQLi | PASS (incl. quote-escape bypass attempts) | Ready for UAT |
| [KS-1182](https://gendvn.atlassian.net/browse/KS-1182) | Cambridge timeout as success | PASS | Ready for UAT |
| [KS-1183](https://gendvn.atlassian.net/browse/KS-1183) | Server stall after Cambridge | PASS for this trigger (no load test) | Ready for UAT |
| [KS-1187](https://gendvn.atlassian.net/browse/KS-1187) | Catalog doc/defaults | PASS | Ready for UAT |
| [KS-1188](https://gendvn.atlassian.net/browse/KS-1188) | `calculate_drawdown` quality | PASS | Ready for UAT |

**Round 2 — 6 findings filed by this session (NEW-49…54), re-tested after the 2026-10-13 dev fixes:**

| Ticket | Finding | Result | Status |
|---|---|---|---|
| [KS-1191](https://gendvn.atlassian.net/browse/KS-1191) | `/oauth/token` echoed Azure `AADSTS` errors | PASS on the leak. Known limitation remains: a raw token sent with the gateway's own `client_id` is still forwarded to Azure | **Development Complete — left with dev on purpose** |
| [KS-1192](https://gendvn.atlassian.net/browse/KS-1192) | Window start shown as inception | PASS; KS question open (§2) | Ready for UAT |
| [KS-1193](https://gendvn.atlassian.net/browse/KS-1193) | Meaningless Beta/correlation on short windows | PASS; gap filed as KS-1205 | Ready for UAT |
| [KS-1194](https://gendvn.atlassian.net/browse/KS-1194) | Mixed absent-drawdown sentinels | PASS | Ready for UAT |
| [KS-1195](https://gendvn.atlassian.net/browse/KS-1195) | Registry accepts TLS 1.0/1.1 | PASS | Ready for UAT |
| [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) | Tokens still Graph-audience | **Not fixed in prod.** Gateway code ready, Entra steps not done | **To Do — left with dev on purpose** |

**Open, filed 2026-10-14:** [KS-1205](https://gendvn.atlassian.net/browse/KS-1205) (NEW-55, S3) — the dashboard `Autoscore` still computes `ir` and `autoscore 5` below the 12-period minimum. To Do, assigned to quan, not yet fixed.

## 2. Open items for the next session

| # | Item | Owner | Next step |
|---|---|---|---|
| 1 | **KS-1196** — tokens still `aud` = Microsoft Graph with `Files.Read.All` | IT / Entra admin, then dev | After Entra "Expose an API" + consent and `MCP_API_SCOPE` is set: sign in again natively, decode the token (claim names + `aud` only), and expect a Graph-audience token → `401` |
| 2 | **KS-1205** — `Autoscore` gap | dev (quan) | When fixed, re-run the 1 / 2 / 11 / 12-month `fund_analyzer` calls in the ticket |
| 3 | **KS-1192 inception definition** — fund 500 `incep_date` 2020-12-29 (Solovis start) vs `returns_start_date` 1995-07-31. The "since inception" labels follow the 1995 date | **BA → ask KS** | If KS means the track-record start, file a small follow-up so `incep_date` = `returns_start_date` |
| 4 | **KS-1191 known limitation** — seal Cursor's refresh tokens too (forces one Cursor re-sign-in) | dev decides | Re-test only if dev changes it; ticket stays Development Complete until then |
| 5 | `mcp.ksbeimc.com` still runs the unpatched gateway (KS-1133 comment 21017, KS-1134 comment 21018) | dev | Planned upgrade after UAT on `mcp.conceptia.com`; re-run the KS-1133/1134 checks there afterwards |
| 6 | NEW-43 shared `client_id` from `/register`; 12 QA probe clients left on prod (`GenD-QA-KS1133-probe` ×10, `GenD-QA-NEW43-probe-A/-B`) | dev ruling | Still Draft in the register; no cleanup endpoint exists |
| 7 | KS-1189 (Cambridge duplicates) is Ready for UAT; UAT recommended Done (Ha Khoa Dinh, 10-08) | BA | Datalake-side de-dup of `ks_model.cambridge_benchmark` is still a separate data task |

**Not touched this session (still open under KS-1066):** KS-1095 (In Progress), KS-1136 (Development Complete), KS-1100, KS-1184, KS-1185, KS-1186 (To Do).

## 3. Gotchas — read before testing

- **Two transports, one URL.** The `mcp__a2d5960c…` tools are the **claude.ai connector** and always connected. `mcp__conceptia-aloha__*` is the **native** server; it needs a BA sign-in via `/mcp` in an interactive `claude` terminal. Name the path used in every comment (NEW-42).
- **Atlassian:** the `atlassian-rovo` server failed to connect all session. The other Atlassian connector works with `cloudId: gendvn.atlassian.net`.
- **Workflow has no Done status.** The precedent is that a QA pass moves the ticket to **Ready for UAT** (transition id `41`). `VOID` is the only done-category status. Move tickets only on the BA's say-so; KS-1191 and KS-1196 were held back on instruction.
- **Credential checks:** read `~/.claude/.credentials.json` → `mcpOAuth["conceptia-aloha|…"]` only with the BA's OK. Print **field names, claim names and the public Graph `aud` GUID only**. For renewal tests, compare sha256 fingerprints (first 8 chars), never values.
- **Renewal tests:** the client renews on demand, not at expiry. The test is to wait past `exp`, confirm the fingerprints are unchanged, then call native `health_check`. The BA must **not** sign in again in between. Background timers die when the session ends or the laptop sleeps.
- **`fund_analyzer`:**
  - Default `end_date` moves with new data, so always pin `end_date` to reproduce a period count.
  - All `include_*` false → the dashboard is `omitted`; keep one cheap slice (`fund_returns`) on.
  - Long windows return >100 KB, which persists to `tool-results/`; parse it with `python -I`.
- **TLS probes:** use `-cipher 'DEFAULT@SECLEVEL=0'`. Without it, OpenSSL 3.x refuses TLS 1.0/1.1 client-side, which looks like a server refusal. Windows `curl` (Schannel) can't test legacy TLS at all.
- **Gateway public Azure `client_id`** can be read from the `/authorize` 302 redirect. It is used for KS-1191 limitation probes; don't paste it into Jira.
- **Client version:** `claude` is not on PATH. The version comes from the folder name `%APPDATA%\Claude\claude-code\2.1.295`.
- **KS-1182 residual:** the datalake timeout is 240 s, longer than typical client timeouts (~30 s). A slow query may surface as a client hang rather than `status: error`. Noted in the KS-1182 comment; not filed.

## 4. Files

| File | What |
|---|---|
| `Retest 0.9.13 — verification report (2026-10-12).md` | Round 1: verdicts, KS-1134 renewal timeline, evidence, Jira mapping |
| `Retest 0.9.14 — KS-1191 to KS-1196 verification (2026-10-14).md` | Round 2: verdicts, posted comment text, evidence |
| `Retest 0.9.13 — Jira comment drafts (2026-10-09).md` | Earlier session's drafts; superseded by the 10-12 report, never posted |
| `../Test Guide/03_Aloha_MCP_Findings.md` | Register updated: NEW-49…NEW-55 rows, 10-12 and 10-14 headers. **Next free ID: NEW-56** |

## 5. Jira trail

| Date (UTC) | Action |
|---|---|
| 10-12 08:5x | Created KS-1191…KS-1196 (NEW-49…54), assigned to quan, labels `MCP-Aloha` · `S#` · `retest-2026-10` (+`security`), each linked *Relates* to its source ticket |
| 10-12 08:53–08:54 | Comments 21162–21169 (KS-1132, 1133, 1135, 1181, 1182, 1183, 1187, 1188); KS-1133 → Ready for UAT |
| 10-12 09:03 | Comment 21170 on KS-1196 (fresh-token evidence) |
| 10-12 10:39, 12:55 | Comments 21171, 21172 on KS-1134 (artifact PASS, then renewal proven) |
| 10-12 ~13:00 | KS-1134, 1135, 1181, 1182, 1183, 1187, 1188 → Ready for UAT |
| 10-14 ~03:35 | Created [KS-1205](https://gendvn.atlassian.net/browse/KS-1205) (NEW-55), linked to KS-1193 |
| 10-14 03:36 | Comments 21179–21184 (KS-1191…1196); KS-1192, 1193, 1194, 1195 → Ready for UAT |
