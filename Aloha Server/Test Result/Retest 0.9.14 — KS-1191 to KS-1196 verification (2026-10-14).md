# Retest of KS-1191 … KS-1196 on `0.9.14`: verification report

**Status:** POSTED 2026-10-14 03:36 UTC on the BA's approval. Comments 21179–21184 on KS-1191…KS-1196. KS-1192, 1193, 1194, 1195 → **Ready for UAT**. KS-1191 (Development Complete) and KS-1196 (To Do) were left with dev, comment only. C6 filed as [KS-1205](https://gendvn.atlassian.net/browse/KS-1205) (NEW-55), linked to KS-1193 · **Date:** 2026-10-14 · **Tester:** Claude (for Bình Hà Khoa)
**Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · **App build:** `0.9.14` (`health_check` 03:02:07 UTC, uptime 63,384 s → process start ≈ 2026-10-13 09:25Z) · **Gateway:** `mcp-gateway:ks_0.172` per dev, not independently observable
**Clients:** Claude Code desktop 2.1.295 via the claude.ai `conceptia-aloha` connector (tool calls) and native HTTP (token checks) · OpenSSL 3.5.9 · curl 8.22.0
**Source:** dev (quan) comments 2026-10-13 09:29–09:30 UTC (21173–21178)

> `NEW-nn` / `C6` are QA finding references, **not** Jira keys.

---

## Verdict: 5 fixed · 1 still open (blocked on Entra admin, as dev reported)

| Ticket | Bug | Verdict | Why |
|---|---|---|---|
| [KS-1191](https://gendvn.atlassian.net/browse/KS-1191) | `/oauth/token` echoes Azure's raw error | **FIXED** | All 7 probes return the gateway's own wording; no `AADSTS`, trace or correlation ID. Sealed refresh tokens still renew |
| [KS-1192](https://gendvn.atlassian.net/browse/KS-1192) | Window start reported as inception | **FIXED** (decision needed) | `incep_date` = `liquidity_cost` inception; labels switch to `Since_Window_Start` when the window cuts history. But "inception" now means two different dates; see decision 1 |
| [KS-1193](https://gendvn.atlassian.net/browse/KS-1193) | Meaningless Beta/correlation on short windows | **FIXED** (one gap) | Beta, Sharpe, TE, IR and correlation are `"N/A"` at 1, 2 and 11 periods and return at 12. Gap: `Autoscore` `ir` is still numeric on short windows; see decision 2 |
| [KS-1194](https://gendvn.atlassian.net/browse/KS-1194) | Mixed absent-drawdown sentinels | **FIXED** | `null` only, across 1-, 2-, 11-, 12-, 14-month and full-history windows; real secondary drawdowns kept |
| [KS-1195](https://gendvn.atlassian.net/browse/KS-1195) | Registry accepts TLS 1.0/1.1 | **FIXED** | Both hosts refuse TLS 1.0/1.1 (alert 70); TLS 1.2/1.3 negotiate; registry `/v2/` still answers `401` |
| [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) | Tokens still Graph-audience | **NOT FIXED — blocked** | Fresh token (renewed 02:56Z today): `aud` = Microsoft Graph, `scp` still includes `Files.Read.All`. Matches dev: code is ready, but the Entra steps and `MCP_API_SCOPE` are not done |

**Regression check:** KS-1134 still holds. The native session renewed silently at 02:56Z today, across the gateway's `ks_0.172` redeploy, and the refresh token keeps its `mcpgw_rt.` prefix.

## Decisions for you

1. **KS-1192: what does "inception" mean?** The dashboard now carries two start dates for fund 500:
   - `incep_date` = **2020-12-29**, the Solovis `start_date`. That is likely the start of KS's position, as dev noted.
   - `returns_start_date` = **1995-07-31**, the first month of return history.

   The "since inception" switch follows **returns** history, not `incep_date`. So a full-history call (1995→2026) is labelled `Ann._Manager_Since_Inception` and covers 31 years, while the same response says `incep_date: 2020-12-29`.
   - **Recommendation:** accept KS-1192 as meeting its acceptance. Raise "which date is inception" with KS as a one-line question.
   - If KS means the track-record start, `incep_date` should become `returns_start_date`. That would be a small follow-up ticket.
2. **KS-1193: the `Autoscore` `ir` gap.** The 12-period minimum does not reach `Autoscore`:
   - `ir` = `0.2739` at 1 month, `0.5670` at 2 months and `0.9933` at 11 months.
   - `autoscore` = `5` in all three.
   - Dev's comment says the minimum covers "information ratio"; this IR was missed. The ticket's own acceptance (Beta and correlation) is met.
   - **Recommendation:** pass KS-1193 and file **C6** as a new S3 finding (NEW-55). The alternative is to send KS-1193 back to In Progress.
3. **KS-1191: accept the known limitation?** A caller who sends the gateway's public Azure `client_id` still has a raw refresh token forwarded to Azure. Only the error text is cleaned. Closing that fully means sealing Cursor's refresh tokens too, which forces one Cursor re-sign-in.
   - **Recommendation:** accept for now and record it in the register. The leak this ticket was about (Azure internals in the body) is gone.
4. **Jira actions once you approve:**
   - Post the six draft comments below.
   - Move KS-1191, KS-1192, KS-1193, KS-1194 and KS-1195 to **Ready for UAT**.
   - Leave KS-1196 in To Do.
   - File C6 if you agree with decision 2.

## Candidate finding, not yet in the register

| Ref | Finding | Sev (proposed) | Related |
|---|---|---|---|
| C6 | `fund_analyzer` dashboard `Autoscore` still computes `ir` (and an `autoscore` of 5) on windows below the 12-period minimum that KS-1193 set for every other IR/Sharpe/TE field. Seen at 1 month: `0.2739`, 2 months: `0.5670`, 11 months: `0.9933` | S3 | KS-1193 |

---

## Draft Jira comments — ready to paste after approval

### KS-1191

````markdown
**PASS** · gateway `ks_0.172` (per dev) · app `0.9.14` · curl 8.22.0 · 2026-10-14 03:01 UTC

```
curl -s -X POST https://mcp.conceptia.com/oauth/token -H "Content-Type: application/x-www-form-urlencoded" -d "grant_type=refresh_token&refresh_token=plainly-fake&client_id=qa-probe"
```
→ `400 {"error":"invalid_grant","error_description":"Refresh token is invalid."}`

Also clean, all `400` in the gateway's own words: a forged `mcpgw_rt.` token; a raw token with no `client_id`; a raw token with the gateway's own Azure `client_id` (the forwarded path) → `"The authorization code or refresh token is invalid or expired; sign in again."`; `client_id[]=…` → `invalid_request — "Parameter client_id must be a single string."`; bogus auth codes with and without `client_id`. No `AADSTS`, trace ID or correlation ID in any body. Sealed refresh tokens still renew (native session renewed 02:56Z, after the `ks_0.172` deploy).

⚠️ Not observed: whether the gateway's `client_id` path still reaches Azure. Dev states it does (known limitation, comment 21173). Only the response body could be checked.
````

### KS-1192

````markdown
**PASS** · build `0.9.14` · Claude Code desktop 2.1.295 via claude.ai `conceptia-aloha` connector · 2026-10-14 03:02 UTC

```json
{"fund_id":"500","start_date":"2025-08-01"}
```
→ `fund_info`: `incep_date "2020-12-29"`, `returns_start_date "1995-07-31"`, `window_start_date "2025-08-31"`, `since_inception_scope "window"`; `liquidity_cost.data.parameters.inception_date` `2020-12-29 00:00:00.000`. No `Since_Inception` / `Manager_Inception` / `incep_to_date` label remains; `Since_Window_Start` ×11, `window_start_to_date` ×10.

Also checked: `start_date 2021-01-01` → scope `window`, labels renamed. Full history `1995-07-01`→`2026-07-31` → scope `inception`, original labels kept, `length_in_months 373`.

⚠️ Open question for KS (dev's note confirmed): the "inception" labels follow return history (1995-07-31), while `incep_date` reports the Solovis start (2020-12-29). A full-history call is labelled "Since Inception" over 31 years, beside an `incep_date` of 2020.
````

### KS-1193

````markdown
**PASS** · build `0.9.14` · Claude Code desktop 2.1.295 via claude.ai `conceptia-aloha` connector · 2026-10-14 03:03 UTC

```json
{"fund_id":"500","start_date":"2026-06-01","end_date":"2026-07-31","include_liquidity_cost":false,"include_fund_returns":true,"include_ir_model":false,"include_fee_model":false,"include_crbm_details":false,"include_crbm_returns":false,"include_drawdown_analysis":false}
```
→ `Annual_Risk_Section` `Beta`, `SR_of_Custom_Period`, `IR_over_Custom_Period`, `Tracking_Error_over_Custom_Period` = `"N/A"` on every row; `Correlation_Since_Window_Start` = `"N/A"` on every index (was `Beta` 307.58 / 25.45, correlation `1.0`)

Boundary: 11 periods (`2025-09-01`→`2026-07-31`) → all `"N/A"`; 12 periods (`2025-08-01`→`2026-07-31`) → values return (e.g. LEGATRUU `Beta 0.3712`). 1 period → `"N/A"`.

⚠️ Not covered by the fix: `Autoscore` `ir` stays numeric below 12 periods (`0.2739` at 1 month, `0.5670` at 2, `0.9933` at 11), with `autoscore 5`. Raised separately.
````

### KS-1194

````markdown
**PASS** · build `0.9.14` · Claude Code desktop 2.1.295 via claude.ai `conceptia-aloha` connector · 2026-10-14 03:03 UTC

```json
{"fund_id":"500","start_date":"2026-07-01","end_date":"2026-07-31","include_liquidity_cost":false}
```
→ every `Drawdown_Metrics` row: `2nd_Worst` / `3rd_Worst` / `4th_Worst` = `null` (was `null` / `"N/A"` / `"N/A"`)

`2025-08-01`→`2026-07-31`: `Net_Return` `null` ×3 (was `0.0` ×3); real values kept (`SPGSCI_Index.USD` -0.0152 / -0.0077 / `null`). Also `null`-only at 2, 11, 14 months and full history, where the real 2nd–4th drawdowns are returned (-0.0717 / -0.0560 / -0.0475). The `calculate_drawdown` slice agrees.
````

### KS-1195

````markdown
**PASS** · OpenSSL 3.5.9 · 2026-10-14 03:01 UTC

```
openssl s_client -connect registry.conceptia.com:443 -servername registry.conceptia.com -tls1   -cipher 'DEFAULT@SECLEVEL=0'
openssl s_client -connect registry.conceptia.com:443 -servername registry.conceptia.com -tls1_1 -cipher 'DEFAULT@SECLEVEL=0'
```
→ `SSL alert number 70` on both

TLS 1.2 → `ECDHE-RSA-AES128-GCM-SHA256`, TLS 1.3 → `TLS_AES_128_GCM_SHA256`. `mcp.conceptia.com` same result. Registry `/v2/` → `401` (still serving).
````

### KS-1196

````markdown
**BLOCKED — not fixed in production** · app `0.9.14` · gateway `ks_0.172` (per dev) · Claude Code desktop 2.1.295, native HTTP · 2026-10-14 03:03 UTC

Native session renewed 02:56Z today (after the `ks_0.172` deploy). Renewed access token decoded, claim names and the public Graph `aud` GUID only:

| Claim | Observed |
| --- | --- |
| `aud` | `00000003-0000-0000-c000-000000000000` (Microsoft Graph) |
| `scp` | 5 scopes, **includes `Files.Read.All`**, no `mcp` scope |

Native `health_check` with it → `success`, `0.9.14`. Consistent with dev comment 21178: gateway code is ready, `MCP_API_SCOPE` is not set.

**Unblocks when:** the Entra admin exposes the `mcp` API scope and grants consent (steps 1–2, comment 21178). Then dev sets `MCP_API_SCOPE`. Removing `Files.Read.All` (step 3) would reduce exposure straight away. **Owner:** IT / Entra admin.
````

---

## Appendix — evidence (all times UTC, 2026-10-14)

**Build** — `health_check` 03:02:07 → `0.9.14`, uptime 63,384 s. Native `health_check` 03:03:36 → `0.9.14`.

**KS-1195 / TLS (shell, 03:01:44)**

| Host | TLS 1.0 | TLS 1.1 | TLS 1.2 | TLS 1.3 |
|---|---|---|---|---|
| `registry.conceptia.com` | alert 70 | alert 70 | `ECDHE-RSA-AES128-GCM-SHA256` | `TLS_AES_128_GCM_SHA256` |
| `mcp.conceptia.com` | alert 70 | alert 70 | `ECDHE-RSA-AES128-GCM-SHA256` | `TLS_AES_128_GCM_SHA256` |

Registry `GET /v2/` → `401`.

**KS-1191 (shell, 03:01:54)** — `POST /oauth/token`

| # | Body | Result |
|---|---|---|
| 1 | `grant_type=refresh_token&refresh_token=plainly-fake&client_id=qa-probe` | `400 {"error":"invalid_grant","error_description":"Refresh token is invalid."}` |
| 2 | `refresh_token=mcpgw_rt.forged-by-qa-not-real&client_id=qa-probe` | `400` same |
| 3 | `refresh_token=plainly-fake` (no `client_id`) | `400 {"error":"invalid_grant","error_description":"The authorization code or refresh token is invalid or expired; sign in again."}` |
| 4 | `client_id[]=qa-probe` | `400 {"error":"invalid_request","error_description":"Parameter client_id must be a single string."}` |
| 5 | `grant_type=authorization_code&code=qa-fake-code&client_id=qa-probe…` | `400 {"error":"invalid_grant","error_description":"Authorization code is invalid."}` |
| 6 | same, no `client_id` | `400` "…invalid or expired; sign in again." |
| 7 | `refresh_token=plainly-fake&client_id=<gateway Azure client_id, read from the /authorize redirect>` | `400` "…invalid or expired; sign in again." |

**KS-1192 / KS-1193 / KS-1194** — `fund_analyzer`, `fund_id 500`, 03:02–03:03

| Window | Periods | `since_inception_scope` | Risk stats (KS-1193) | `Autoscore ir` | `Net_Return` 2nd/3rd/4th worst (KS-1194) |
|---|---|---|---|---|---|
| 2026-07-01→07-31 | 1 | window | all `"N/A"` | 0.2739 | `null`/`null`/`null` |
| 2026-06-01→07-31 | 2 | window | all `"N/A"` | 0.5670 | `null`/`null`/`null` |
| 2025-09-01→2026-07-31 | 11 | window | all `"N/A"` | 0.9933 | `null`/`null`/`null` |
| 2025-08-01→2026-07-31 | 12 | window | values (LEGATRUU `Beta 0.3712`, Net `SR 2.342`) | 1.0349 | `null`/`null`/`null` |
| 2025-08-01→default (09-30), all slices | 14 | window | values | 0.8711 | `null`/`null`/`null`; 8/8 components |
| 2021-01-01→2026-07-31 | 67 | window | — | — | -0.0259 / `null` / `null` |
| 1995-07-01→2026-07-31 | 373 | **inception** | — | — | -0.0717 / -0.0560 / -0.0475 |

`fund_info` on every call: `incep_date "2020-12-29"`, `returns_start_date "1995-07-31"`. Label counts, window calls: `Since_Inception` 0, `Manager_Inception` 0, `incep_to_date` 0. Full-history call: `Since_Inception` 11, `Manager_Inception` 3, `incep_to_date` 10, no window labels. 14-month call: `liquidity_cost.data.parameters.inception_date` `2020-12-29 00:00:00.000`.

**KS-1196 / KS-1134 (native, 03:03:34)** — credentials file rewritten 2026-10-14 02:56:49Z. Access token `iat` 02:51:57, `exp` 04:25:30. `aud` = `00000003-0000-0000-c000-000000000000`. `scp` has 5 entries, `Files.Read.All` present, no `mcp`. Record `scope` = `openid profile offline_access user.read`. `refreshToken` prefix `mcpgw_rt.`. 401 challenge unchanged: `resource_metadata=".../.well-known/oauth-protected-resource/aloha/mcp"`, `scope="openid profile offline_access user.read"`.

Raw payloads: `~/.claude/projects/D--Data-E-source-GenD/36989d28-…/tool-results/` — `toolu_01XajGuZ9TsS8sfTMhmL58Pm.json` (14-month, all slices), `…fund_analyzer-1791946963241.txt` (full history), `…fund_analyzer-1791946968710.txt` (2021→2026).
