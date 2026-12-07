# Retest of the 9 dev fixes (KS-1066) on `0.9.13`: verification report

**Status:** POSTED 2026-10-12 08:53–08:54 UTC (comments 21162–21169 on KS-1132, 1133, 1135, 1181, 1182, 1183, 1187, 1188). KS-1133 → Ready for UAT. C1–C5 + KS-1133 split filed as KS-1191…KS-1196 (NEW-49…NEW-54), assigned to quan. **KS-1134:** PASS on the stored token, silent renewal likely but not proven (comment 21171, 10:39 UTC). Fresh-token evidence added to KS-1196 (comment 21170) · **Date:** 2026-10-12 · **Tester:** Claude (for Bình Hà Khoa) · **Client:** Claude Code desktop 2.1.295

| Ref | NEW-nn | Jira |
|---|---|---|
| C1 | NEW-49 | [KS-1191](https://gendvn.atlassian.net/browse/KS-1191) |
| C2 | NEW-50 | [KS-1192](https://gendvn.atlassian.net/browse/KS-1192) |
| C3 | NEW-51 | [KS-1193](https://gendvn.atlassian.net/browse/KS-1193) |
| C4 | NEW-52 | [KS-1194](https://gendvn.atlassian.net/browse/KS-1194) |
| C5 | NEW-53 | [KS-1195](https://gendvn.atlassian.net/browse/KS-1195) |
| KS-1133 headline split | NEW-54 | [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) |
**Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · **App build:** `0.9.13` (`health_check` 02:45:09 UTC, uptime 341,457 s → process start ≈ 2026-10-08 03:54Z) · **Gateway:** `mcp-gateway:ks_0.170` per dev, not independently observable
**Client path:** Claude Code desktop via the claude.ai `conceptia-aloha` connector · shell probes OpenSSL 3.5.9, curl 8.22.0
**Source:** dev (quan) comments 2026-10-08 01:29–01:37 UTC, incl. [KS-1182 comment 21158](https://gendvn.atlassian.net/browse/KS-1182?focusedCommentId=21158)

> `NEW-nn` / `C1…C5` are QA finding references, **not** Jira keys.

---

## Verdict: 7 fixed · 1 partly fixed · 1 not yet verifiable

| Ticket | Bug | Verdict | Why |
|---|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | TLS 1.0/1.1 accepted | **FIXED** | TLS 1.0 and 1.1 refused with alert 70; TLS 1.2 and 1.3 negotiate |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | Graph-audience token accepted | **PARTIAL** | 4 of 5 checks pass. Headline still open: dev confirms tokens are still Graph-audience (`MCP_API_SCOPE` not enabled) |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | No refresh token, session dies | **NOT VERIFIED** | Gateway side checks out. The Claude Code leg that failed twice needs your interactive sign-in |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | `smpublic_dashboard` fails | **FIXED** | 1-, 2- and 12-period windows succeed on V2; all-defaults call 8/8 on V3 |
| [KS-1181](https://gendvn.atlassian.net/browse/KS-1181) | `filter_cond` subquery bypass | **FIXED** | Original repro blocked; 2 quote-escape bypass attempts also blocked; legit predicate still works |
| [KS-1182](https://gendvn.atlassian.net/browse/KS-1182) | Cambridge timeout as success | **FIXED** | Both repros return real rows within ~2 s |
| [KS-1183](https://gendvn.atlassian.net/browse/KS-1183) | Server unresponsive after Cambridge | **FIXED** (this trigger) | 45/45 probes `200`, max 0.61 s, during both trigger calls |
| [KS-1187](https://gendvn.atlassian.net/browse/KS-1187) | Catalog doc/defaults | **FIXED** | 15 required params match the description; both `default` keys present |
| [KS-1188](https://gendvn.atlassian.net/browse/KS-1188) | `calculate_drawdown` quality | **FIXED** | No gains in loss slots; gross gives a clean domain error; one `null` sentinel on both funds |

**Same result as the 2026-10-09 draft** (`Retest 0.9.13 — Jira comment drafts (2026-10-09).md`). That is expected: the server process has not restarted since 2026-10-08 03:54Z, so it is the same build. Those 10-09 comments were **never posted**. The newest comment on each ticket is still dev's from 10-08.

New since 10-09:
- **KS-1181:** the string-literal false-positive case is now observed (passes). This closes that draft's ⚠️.
- **KS-1134:** the native `conceptia-aloha` server is currently in *needs authentication*. That fits the old failure, but it proves nothing about the fix, because that session's last sign-in was on 09-29, before the fix.
- **C5 (new):** `registry.conceptia.com` still completes **TLS 1.0 and TLS 1.1** handshakes. This is outside KS-1132, which covers `mcp.conceptia.com`. Dev flagged it on 10-08.

## Decisions for you

1. **KS-1134: run the sign-in test?** You sign in to the native `conceptia-aloha` server (`/mcp` in an interactive `claude` terminal). I then read `~/.claude/.credentials.json` and report **field names only**, i.e. whether `refreshToken` is present. No token values are printed. For behavioural proof, I call `health_check` again after the token's expiry (~80–90 min). **I need your OK before I read the credentials file.**
2. **KS-1133: split or hold?** Recommendation: **split** audience isolation (`MCP_API_SCOPE` + Entra "Expose an API" + admin consent) into its own ticket, then close KS-1133. The remaining work has a different owner and timeline. The same sign-in from decision 1 would also let me check whether `Files.Read.All` is still in a fresh token's `scp` (claim names and the `aud` GUID only).
3. **File C1–C5?** C1–C4 come from the 10-09 draft and are still pending. C5 is new. Next free register ID is **NEW-49**.
4. **Post comments?** Either the 10-09 drafts with today's date and build line, or a short re-confirmation. Nothing goes to Jira until you say so.

## Candidate findings, not yet in the register

| Ref | Finding | Sev (proposed) | Related |
|---|---|---|---|
| C1 | `/oauth/token` passes a non-`mcpgw_rt.` refresh token through to Azure and returns Azure's raw `AADSTS…` error body (10-09) | S3 | KS-1134 |
| C2 | Dashboard `fund_info.incep_date` = window start (`2026-07-31` on a 1-month window), so "Since Inception" metrics are window-scoped. **Re-seen today** | S3 | KS-1135 |
| C3 | Short windows return meaningless stats instead of `N/A`. Today, on the 2-month window: `Beta` 307.58 (SBMMTB3) and 25.45 (LEGATRUU); `Correlation_Since_Inception` 1.0 for every index. **Re-seen today** | S3 | KS-1135 |
| C4 | Dashboard `Drawdown_Metrics` mixes `0.0`, `null` and `"N/A"` for absent drawdowns (12-period window: `2nd_Worst: 0.0`; 1-period window: `2nd_Worst: null`, `3rd_Worst: "N/A"`). This is the KS-1188 item-3 defect on a second surface. **Re-seen today** | S4 | KS-1188 |
| C5 | `registry.conceptia.com` accepts TLS 1.0 and TLS 1.1 (`ECDHE-RSA-AES128-SHA`). Its Traefik router lacks the `mcp-tls12` option | S2 (security) | KS-1132 |

Not filed as findings, but worth knowing:
- The `fund_analyzer` `fee_model` slice reports `status: success` with `result: null` and the note *"FeeModel.calculate_fees is not implemented"*.
- With every `include_*` slice set to false, `fund_analyzer` returns `success_rate: 0` on `total_components: 0`. This is the same misleading signal family as KS-1148.

---

## Appendix — evidence (all times UTC, 2026-10-12)

**KS-1132 (shell, ~02:45)**

| Flag | `mcp.conceptia.com` | `registry.conceptia.com` (C5) |
|---|---|---|
| `-tls1 -cipher 'DEFAULT@SECLEVEL=0'` | `tlsv1 alert protocol version … SSL alert number 70`, `Cipher is (NONE)` | `Protocol: TLSv1`, `ECDHE-RSA-AES128-SHA` — **accepted** |
| `-tls1_1 …` | alert 70, `Cipher is (NONE)` | `Protocol: TLSv1.1`, `ECDHE-RSA-AES128-SHA` — **accepted** |
| `-tls1_2` | `TLSv1.2, ECDHE-RSA-AES128-GCM-SHA256` | — |
| `-tls1_3` | `TLSv1.3, TLS_AES_128_GCM_SHA256` | — |

**KS-1133 (shell, ~02:45)**

| Probe | Result | Check |
|---|---|---|
| `POST /aloha/mcp`, no token | `401` · `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp", scope="openid profile offline_access user.read"` | Resource-id mismatch: **pass** |
| `GET /.well-known/oauth-protected-resource/aloha/mcp` | `"resource":"https://mcp.conceptia.com/aloha/mcp"` | **pass** |
| `POST /aloha/mcp`, `Bearer abc.def.ghi` | `401` · `error="invalid_token", error_description="Token was not issued to this gateway application."` | Error path only; does not prove the `appid` check |
| `GET /authorize`, `code_challenge_method=plain` | `400 {"error":"invalid_request","error_description":"Only the S256 code_challenge_method is supported."}` | PKCE: **pass** |
| `GET /authorize`, `scope=openid profile Files.Read.All offline_access&prompt=consent` | `302`, Azure redirect `scope=openid profile user.read offline_access`, no `prompt` | Scope allow-list: **pass** |
| AS metadata | `code_challenge_methods_supported:["S256"]`, `scopes_supported:[openid, profile, user.read, offline_access]`, `grant_types_supported:[authorization_code, refresh_token]` | — |
| Headline: token `aud` | Not re-observed (no fresh token). Dev 10-08: *"Tokens are still Graph-audience (`aud 00000003-…`)"* | **open** |

`/register` rate limit was not re-run, to avoid leaving more probe clients on prod. 12 are already there (comment 21033).

**KS-1134 (native `conceptia-aloha`, after the BA's sign-in)**

| Time (UTC) | Observation |
|---|---|
| 08:56:42 | Fresh native sign-in; token TTL 90.1 min, `scope=openid profile offline_access user.read` |
| 09:02 | Record fields `accessToken, clientId, discoveryState, expiresAt, issuer, redirectUri, refreshToken, scope, serverName, serverUrl`; `refreshToken` present with `mcpgw_rt.` prefix. Token claims: `aud` = Graph, `scp` includes `Files.Read.All` (→ KS-1196) |
| 09:03 | Native `health_check` → `success`, `0.9.13`. Baseline fingerprints recorded (sha256 first 8 chars, no values) |
| 09:47 | Fingerprints unchanged (token still valid) |
| 10:26:48 | First access token expires |
| 10:37:21 | Credentials file rewritten; access and refresh tokens both replaced (new access-token `iat` 10:32:27, `exp` 11:49:39) |
| 10:38:15 | Native `health_check` → `success`, `0.9.13` |

Caveat on the 10:37 renewal: the BA could not confirm whether they re-signed in between 08:56 and 10:37.

**Controlled re-check (closes the caveat):**

| Time (UTC) | Observation |
|---|---|
| 11:49:39 | Second access token expires |
| 12:54:32 | Fingerprints unchanged since 10:37 (`rt ef0486f0`, `at b90bf9bd`), so no sign-in happened in between |
| 12:54:39 | Credentials file rewritten when the native call was made; new `rt 8c138c08`, `at c8333813`, `mcpgw_rt.` prefix kept, new `exp` 14:21:37 |
| 12:54:46 | Native `health_check` → `success`, `0.9.13`, no sign-in prompt |

**KS-1134: PASS.** Silent renewal proven (comment posted 2026-10-12 ~12:55 UTC).

**Status changes (2026-10-12, on the BA's approval):** KS-1134, KS-1135, KS-1181, KS-1182, KS-1183, KS-1187, KS-1188 → **Ready for UAT**. KS-1132 and KS-1133 were already there. All 9 dev fixes are now in Ready for UAT; open work continues in KS-1191…KS-1196.

**KS-1181 (02:45:38–02:45:54)** — `db_name: solovis`, `table_name: fund_ror`, every probe ends `AND 1=0` (no rows returned)

| `filter_cond` | Result |
|---|---|
| `fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` (original repro) | `error` — `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).` |
| `EXISTS (select 1 from rating_detail) AND 1=0` | `error` — same |
| `fund_id IN (sElEcT fund_id FROM gend_ks_db.rating_detail) AND 1=0` | `error` — same |
| `fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0` | `error` — `filter_cond is not allowed to contain a subquery (SELECT). …` |
| `fund_id = 'a''' AND fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0` (`''` escape trick) | `error` — subquery rejected |
| `fund_id = 'a\' AND fund_id IN (SELECT … fund_manager) AND 1=0 AND 'b' = 'b'` (backslash trick) | `error` — subquery rejected |
| `fund_id = '500' AND 'Select Fund' <> 'x' AND 1=0` (keyword in literal) | `success`, `row_count 0` — no false positive |
| *(direct)* `table_name: rating_detail` | `error` — block message |

**KS-1182 / KS-1183 (02:45:21–02:47:17)**

| Call | Server timestamp | Result |
|---|---|---|
| Buyout / US / `limit 2` | 02:45:30 | `success`, `row_count 2`, `truncated: true`, vintage 1983 @ 2024-03-31 and 2024-09-30. No error row |
| Venture / US / `limit 3` | 02:45:32 | `success`, `row_count 3`, vintage 1981 @ 2021-03-31 / 06-30 / 09-30, IRR/TVPI/DPI populated |
| Poll of `/.well-known/oauth-authorization-server` every 2 s | 02:45:21 → 02:47:17 | 45 probes, 45 × `200`, latency 0.557–0.609 s |

Not observed: the timeout → `status: error` path, which cannot be triggered without a slow backend. Also no load test, per the original report. Dev's datalake timeout is 240 s, which is longer than the ~30 s client timeouts seen in cycle 3. A genuinely slow query may still surface to the client as a hang, not as `status: error`.

**KS-1187** — schemas as served at session load:
- `fee_model.required` = `fund_id, benchmark, translation, mgt_fee, mgt_fee_freq, perf_fee, hwm_status, hurdle_status, ramp_type, hurdle_fixed, hurdle_type, perf_return, catch_up, catch_up_perc_soft, crystialized_paid` (15). Description: *"its fee_parameters cover all 15 required parameters here (fund_id plus 14 fee inputs)"*.
- `get_liquidity_parameters.include_all_funds` → `"default": false`.
- `list_rating_details_by_user.limit` → `"default": 1000`, `minimum 1`, `maximum 1000`.

**KS-1188 (02:45:56–02:46:02)**

| Call | Result |
|---|---|
| 500, 2024-01-01→2024-06-30, net | `largest_loss -0.0075200543910852735`, `second_largest_loss null`, `third_largest_loss null`; `additional_drawdowns` 2nd/3rd/4th `null` |
| 500, 2024-01-01→2025-12-31, gross | `error` — `No gross return data for fund 500 in the specified period (2024-01-01 to 2025-12-31); the source does not populate gross returns for this fund.` |
| 36813, same, gross | `error` — same message for 36813 |
| 500, 2024-01-01→2025-12-31, net | 3 genuine losses; `fourth_worst_drawdown: null` |
| 36813, same, net | 3 genuine losses; `fourth_worst_drawdown: null` |

**KS-1135 (02:46:07–02:47:01)** — `fund_id 500`

| Window | Slices | Result |
|---|---|---|
| 2026-07-01→07-31 (1 period) | defaults, `include_liquidity_cost: false` | dashboard `success`, V2, 15 sections; 7/7, `success_rate 100.0` |
| 2026-06-01→ default | all `include_*` false | dashboard `omitted`, *"optional include_* slices are all false"*. Default end is now 2026-09-30 (4 periods), so the next row pins `end_date` instead |
| 2026-06-01→07-31 (2 periods) | `fund_returns` only, V2 | dashboard `success`, V2; 2/2 |
| 2025-08-01→2026-07-31 (12 periods) | `fund_returns` only, V2 | dashboard `success`, V2; 2/2. `'str' object has no attribute 'loc'` gone |
| 2025-08-01→ default (2026-09-30) | all defaults | V3; `smpublic_dashboard, ir_model, fund_returns, fee_model, liquidity_cost, crbm_details, crbm_returns, drawdown_analysis` all `success`; 8/8, `success_rate 100.0`, dashboard 25.5 KB |

Raw all-defaults payload (68 KB): `~/.claude/projects/D--Data-E-source-GenD/36989d28-…/tool-results/toolu_01GW8S72ZydavWvzLJ5DvLJz.json`.
