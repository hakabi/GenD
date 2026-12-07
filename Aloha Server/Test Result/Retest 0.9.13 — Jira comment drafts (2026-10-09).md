# Retest of dev fixes on `0.9.13` — Jira comment drafts

**Status:** DRAFT — nothing posted, no Jira status changed · **Date:** 2026-10-09 · **Tester:** Claude (for Bình Hà Khoa)
**Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · **App build:** `0.9.13` (`health_check` 03:10:19 UTC, process start ≈ 2026-10-08 03:54Z) · **Gateway:** `mcp-gateway:ks_0.170` per dev — not independently observable
**Client path:** Claude Code desktop via the **claude.ai `conceptia-aloha` connector** (NEW-42: named so the transport is unambiguous) · shell probes OpenSSL 3.5.7, curl 8.21.0
**Trigger:** dev comments on 2026-10-08 01:29–01:37 UTC moving these 9 tickets to Development Complete / Ready for UAT.

> ⚠️ **Fill before posting:** the Claude Code desktop version could not be read from this session (CLI not on `PATH`). `aloha-mcp-qa.md` §6 wants it in every metadata line. The 2026-09-24 comments on KS-1132/1133/1134 were posted without it.
> `NEW-nn` / `C1…C4` below are QA finding references, **not** Jira keys.

---

## Verdicts

| Ticket | Bug | Verdict | One-line why | Suggested next status |
|---|---|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | TLS 1.0/1.1 accepted | **PASS** | Both refused with alert 70; 1.2/1.3 negotiate | Done |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | Graph-audience token accepted | **PARTIAL** | 4 of 5 checks pass, including the resource-id mismatch that failed on 09-24. Headline still open by dev's own note | Split headline out, then Done |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | No refresh token persisted | **BLOCKED** | Gateway side checks out; the decisive Claude Code leg needs your interactive sign-in | Stay until checked |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | `smpublic_dashboard` fails | **PASS** | The exact 09-24 failing call now succeeds; all-defaults call 8/8 | Done |
| [KS-1181](https://gendvn.atlassian.net/browse/KS-1181) | `filter_cond` subquery bypass | **PASS** | Original repro blocked; legit predicate still works | Done |
| [KS-1182](https://gendvn.atlassian.net/browse/KS-1182) | Cambridge timeout as success | **PASS** | Both repros return real rows in seconds | Done |
| [KS-1183](https://gendvn.atlassian.net/browse/KS-1183) | Server unresponsive after Cambridge | **PASS** (this trigger) | 37/37 probes `200`, max 0.61 s across both triggers | Done |
| [KS-1187](https://gendvn.atlassian.net/browse/KS-1187) | Catalog doc/defaults | **PASS** | All three schema items fixed; our "16" was a miscount | Done |
| [KS-1188](https://gendvn.atlassian.net/browse/KS-1188) | `calculate_drawdown` quality | **PASS** | All three items fixed on both funds | Done |

**7 PASS · 1 PARTIAL · 1 BLOCKED.**
[KS-1189](https://gendvn.atlassian.net/browse/KS-1189) (Cambridge duplicates) was raised by dev mid-fix and already passed by Ha Khoa Dinh on 2026-10-08 07:20 UTC. Today's Cambridge calls corroborate it: rows are distinct and carry a real `as_of_date`. No draft needed.

### Decisions for you

1. **KS-1133** — close after splitting the audience-isolation work into its own ticket (dev offered this on 09-24)? Or keep it open until `MCP_API_SCOPE` is enabled? Recommendation: **split**. It needs Entra admin consent, which is a different owner and timeline.
2. **KS-1134** — sign in to the native `conceptia-aloha` server via `/mcp`, and I'll check the stored record for a `refreshToken` field (field name only) to finish the verdict.
3. **Four candidate findings (C1–C4)** came out of this run. File them? IDs come from the register on approval; next free is **NEW-49**.

---

## Draft comments — ready to paste

### KS-1132

````markdown
**PASS** · gateway `mcp-gateway:ks_0.170` (per dev) · app `0.9.13` via `health_check` · OpenSSL 3.5.7 · 2026-10-09 03:10 UTC

```
openssl s_client -connect mcp.conceptia.com:443 -tls1   -cipher 'DEFAULT@SECLEVEL=0'
openssl s_client -connect mcp.conceptia.com:443 -tls1_1 -cipher 'DEFAULT@SECLEVEL=0'
```
→ `tlsv1 alert protocol version … SSL alert number 70`, `Cipher is (NONE)` on both

TLS 1.2 → `ECDHE-RSA-AES128-GCM-SHA256`, TLS 1.3 → `TLS_AES_128_GCM_SHA256`, both verify 0 (ok). Still fixed after the `ks_0.170` redeploy.

⚠️ Not observed: `registry.conceptia.com`, which dev reports still offers TLS 1.1 — outside this ticket and needs its own.
````

### KS-1133

````markdown
**PARTIAL — 4 of 5 checks pass; the headline is still open by design.** Recommend filing audience isolation as its own ticket, then closing this one · app `0.9.13` · gateway `ks_0.170` (per dev) · curl 8.21.0 · 2026-10-09 03:11 UTC

| Check | 09-24 | Now | Why |
|---|---|---|---|
| Graph-audience token accepted (headline) | Fail | **Open** | Dev 10-08: `MCP_API_SCOPE` not enabled; tokens are still `aud` = Graph, accepted when `appid` = the gateway app. Not re-observed — needs a freshly issued token |
| Scope allow-list on `/authorize` | Pass | Pass | `scope=openid profile Files.Read.All offline_access&prompt=consent` → Azure redirect carries `scope=openid profile user.read offline_access`, no `prompt` |
| PKCE `plain` | Pass | Pass | → `400 invalid_request — Only the S256 code_challenge_method is supported.` Metadata `["S256"]` |
| Resource-identifier mismatch | Fail | **Pass** | 401 now `resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp"`; that doc's `resource` = `https://mcp.conceptia.com/aloha/mcp` |
| Foreign-token rejection | — | Pass | Bearer `not-a-real-token` → `401 invalid_token`, `"Token was not issued to this gateway application."` |

⚠️ Not observed: whether `Files.Read.All` is still in a fresh token's `scp` (on 09-24 it was, via the app registration's consented permissions). A garbage token gets the same message as a foreign one, so the last row proves the error path, not the `appid` check itself. `/register` rate limit not re-run, to avoid more prod residue.

**Next:** enabling `MCP_API_SCOPE` needs the Entra "Expose an API" scope plus admin consent — a different owner and timeline.
````

### KS-1134

````markdown
**BLOCKED** — the decisive leg needs an interactive sign-in · app `0.9.13` · gateway `ks_0.170` (per dev) · curl 8.21.0 · 2026-10-09 03:11 UTC

Cannot run: proving Claude Code now persists a refresh token needs a fresh native `/mcp` sign-in, then the stored record checked for a `refreshToken` field.

Gateway side checks out meanwhile:
```
POST /oauth/token  grant_type=refresh_token&refresh_token=mcpgw_rt.forged-by-qa-not-real
```
→ `400 {"error":"invalid_grant","error_description":"Refresh token is invalid."}`. Metadata advertises `refresh_token` and `offline_access`.

**Unblocks when:** the BA signs in via `/mcp`. **Owner:** BA.
````

### KS-1135

````markdown
**PASS** · build `0.9.13` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-09 03:13 UTC

```json
{"fund_id":"500","start_date":"2026-07-01","end_date":"2026-07-31","include_liquidity_cost":false,"include_fund_returns":true,"include_crbm_returns":false,"include_crbm_details":false,"include_ir_model":false,"include_fee_model":false,"include_drawdown_analysis":false}
```
→ `smpublic_dashboard`: `"status": "success"`, `api_version: V2`, all 14 sections populated

The same call failed on 09-24. Also pass: the 2-period window on V2, and the 1-period window on V3. The all-defaults call `{"fund_id":"500","start_date":"2025-08-01"}` → V3, 8/8 components, `success_rate` 100.0 — which closes my 09-24 ⚠️. Unfilled top-3 slots are now `null`.
````

### KS-1181

````markdown
**PASS** · build `0.9.13` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-09 03:12 UTC

```json
{"db_name":"solovis","table_name":"fund_ror","filter_cond":"fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"}
```
→ `status: error` · `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).`

Also blocked: the `EXISTS (select 1 from rating_detail)` form, and a subquery on a non-blocked table → `filter_cond is not allowed to contain a subquery (SELECT)…`. A plain predicate `fund_id = '500' AND 1=0` still succeeds, `row_count 0`. Direct `table_name: rating_detail` still blocked. Every probe ends `AND 1=0`; no rows returned.

⚠️ Not observed: the string-literal false-positive case, and `query_fund_manager.extra_where` (dev says same validator).
````

### KS-1182

````markdown
**PASS** · build `0.9.13` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-09 03:11 UTC

```json
{"asset_class":"Buyout","geography":"United States","limit":2}
```
→ `status: success` · `row_count: 2` · `truncated: true` · ≈3 s round-trip

`{"asset_class":"Venture","geography":"United States","limit":3}` → `success`, 3 rows with populated IRR/TVPI/DPI. No timeout, no error returned as a row. Rows are distinct with a real `as_of_date` (KS-1189, verified separately).

⚠️ Not observed: the timeout → `status: error` path. It can't be triggered without a slow backend query, so it rests on dev's change and the tool description.
````

### KS-1183

````markdown
**PASS — for this trigger** · build `0.9.13` · Claude Code desktop via claude.ai connector + curl 8.21.0 · 2026-10-09 03:11–03:13 UTC

Ran both KS-1182 trigger queries while polling the unauthenticated endpoint every ~2 s:
```
curl -s -o /dev/null -w "%{http_code} %{time_total}" https://mcp.conceptia.com/.well-known/oauth-authorization-server
```
→ 37/37 probes `200`, max **0.61 s**, 03:11:47–03:13:25 UTC, spanning both Cambridge calls (03:11:49 and 03:11:58)

⚠️ Not observed: no load or concurrency test, for the same reason as the original report. This shows the trigger no longer stalls the server; it does not establish capacity.
````

### KS-1187

````markdown
**PASS** · build `0.9.13` · Claude Code desktop via claude.ai `conceptia-aloha` connector (`tools/list` schemas) · 2026-10-09 03:10 UTC

- `fee_model` → `required` has 15 entries; description: *"its fee_parameters cover all 15 required parameters here (fund_id plus 14 fee inputs)"*. Count matches the schema.
- `get_liquidity_parameters.include_all_funds` → `"default": false`
- `list_rating_details_by_user.limit` → `"default": 1000`, `minimum 1`, `maximum 1000`

Correction to the finding: "16 required" was our miscount. The listed names are `fund_id` + 14 = 15, as dev noted.

⚠️ Not observed: the Cursor-side dump was not re-run.
````

### KS-1188

````markdown
**PASS** · build `0.9.13` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-09 03:12 UTC

```json
{"fund_id":"500","start_date":"2024-01-01","end_date":"2024-06-30"}
```
→ `top_3_losses`: `largest_loss -0.0075200543910852735`, `second_largest_loss null`, `third_largest_loss null`

Item 2 — `"return_type":"gross"`, 2024-01-01→2025-12-31 → `No gross return data for fund 500 in the specified period (2024-01-01 to 2025-12-31); the source does not populate gross returns for this fund.` Same for 36813. Item 3 — `fourth_worst_drawdown` → `null` on both funds.

⚠️ Not observed: the `fund_analyzer` dashboard's own `Drawdown_Metrics` still mixes `null` and `"N/A"` — a different surface, logged separately.
````

---

## Candidate findings from this run — not yet in the register

Each needs your approval, then an ID from `03_Aloha_MCP_Findings.md` (next free **NEW-49**), then a register row before any Jira link.

| Ref | Finding | Evidence | Sev (proposed) | Related |
|---|---|---|---|---|
| **C1** | `/oauth/token` passes a refresh token **without** the `mcpgw_rt.` prefix straight to Azure, and returns Azure's raw error body. The client binding dev described for sealed tokens does not apply to this path | `refresh_token=plainly-fake` → `400`, body is Azure's `AADSTS9002313 … Trace ID … Correlation ID …` verbatim | S3 | KS-1134, KS-1133 |
| **C2** | `fund_analyzer` dashboard reports the **window start as the fund's inception**. The same response contradicts itself | 1-month window: dashboard `fund_info.incep_date: "2026-07-31"`, liquidity slice `inception_date: "2020-12-29"`. "Since Inception" metrics are window-scoped | S3 | KS-1135 |
| **C3** | Short windows return **statistically meaningless values instead of `N/A`** | 2-month window: `Annual_Risk_Section.Beta` = 307.58 (SBMMTB3), 25.45 (LEGATRUU); `Correlation_Since_Inception` = 1.0 for every index | S3 | KS-1135 |
| **C4** | Dashboard `Drawdown_Metrics` mixes `null` and `"N/A"` for absent values — the KS-1188 item-3 defect on a second surface | Every row: `2nd_Worst: null`, `3rd_Worst: "N/A"`, `4th_Worst: "N/A"` | S4 | KS-1188 |

**Corroborates NEW-43 (no new ID):** `/authorize` accepted `client_id=qa-probe-not-registered`, never registered, and redirected to Azure with the shared Entra app id. So client identity is not checked at `/authorize` either, not only at `/register`.

---

## Appendix — evidence

All times UTC, 2026-10-09. Tool responses are from the claude.ai `conceptia-aloha` connector unless marked shell.

**Build** — `health_check` 03:10:19 → `{"version":"0.9.13","status":"healthy","uptime_seconds":83768.14}` → process start ≈ 2026-10-08 03:54:11Z, matching dev's `ks_0.171` deploy.

**KS-1132 (shell, 03:10:29–03:10:33)**

| Flag | Result |
|---|---|
| `-tls1` | `SSL alert number 70`, `New, (NONE), Cipher is (NONE)` |
| `-tls1_1` | `SSL alert number 70`, `New, (NONE), Cipher is (NONE)` |
| `-tls1_2` | `New, TLSv1.2, Cipher is ECDHE-RSA-AES128-GCM-SHA256`, verify 0 |
| `-tls1_3` | `New, TLSv1.3, Cipher is TLS_AES_128_GCM_SHA256`, verify 0 |

**KS-1133 (shell, 03:10:46–03:11:04)**

| Probe | Result |
|---|---|
| `POST /aloha/mcp`, no token | `401` · `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp", scope="openid profile offline_access user.read"` |
| `POST /aloha/mcp`, `Bearer not-a-real-token` | `401` · adds `error="invalid_token", error_description="Token was not issued to this gateway application."` |
| `GET /.well-known/oauth-authorization-server` | `code_challenge_methods_supported:["S256"]` · `scopes_supported:["openid","profile","user.read","offline_access"]` · `grant_types_supported:["authorization_code","refresh_token"]` · `token_endpoint_auth_methods_supported:["none"]` |
| `GET /.well-known/oauth-protected-resource/aloha/mcp` | `200` · `"resource":"https://mcp.conceptia.com/aloha/mcp"` |
| `GET /authorize`, `scope=openid profile Files.Read.All offline_access`, `prompt=consent`, S256 | `302` → `login.microsoftonline.com/…/oauth2/v2.0/authorize?…scope=openid%20profile%20user.read%20offline_access…`, no `prompt` |
| `GET /authorize`, `code_challenge_method=plain` | `400 {"error":"invalid_request","error_description":"Only the S256 code_challenge_method is supported."}` |

**KS-1134 (shell, 03:11:26–03:11:28)**

| Probe | Result |
|---|---|
| `refresh_token=mcpgw_rt.forged-by-qa-not-real` | `400 {"error":"invalid_grant","error_description":"Refresh token is invalid."}` |
| `refresh_token=plainly-fake` | `400 {"error":"invalid_grant","error_description":"AADSTS9002313: Invalid request. Request is malformed or invalid. …"}` — Azure's body, passed through → **C1** |

**KS-1181 (03:12:11–03:12:16)** — `db_name: solovis`, `table_name: fund_ror`

| `filter_cond` | Result |
|---|---|
| `fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | `error` — `get_data cannot query rating_detail; …` |
| `EXISTS (select 1 from rating_detail) AND 1=0` | `error` — same message |
| `fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0` | `error` — `filter_cond is not allowed to contain a subquery (SELECT). Use a single-table boolean predicate only: …` |
| `fund_id = '500' AND 1=0` | `success`, `row_count 0`, `sql: SELECT * FROM (SELECT * FROM fund_ror WHERE (fund_id = '500' AND 1=0)) AS _mcp_cap LIMIT 1001` |
| *(direct)* `table_name: rating_detail` | `error` — same block message |

**KS-1182 / KS-1183 (03:11:47–03:13:25)**

| Call | Server timestamp | Result |
|---|---|---|
| Buyout / US / `limit 2` | 03:11:51.82 (call sent 03:11:49) | `success`, 2 rows: vintage 1983 @ 2024-03-31 and 2024-09-30, `truncated: true`. Metric columns null for this single-fund vintage |
| Venture / US / `limit 3` | 03:12:01.51 | `success`, 3 rows: vintage 1981 @ 2021-03-31 / 06-30 / 09-30, IRR/TVPI/DPI populated |
| Poll log | 03:11:47 → 03:13:25 | 37 probes, 37 × `200`, latency 0.559–0.608 s |

**KS-1187** — schemas as served via the connector at session load: `fee_model.required` = `fund_id, benchmark, translation, mgt_fee, mgt_fee_freq, perf_fee, hwm_status, hurdle_status, ramp_type, hurdle_fixed, hurdle_type, perf_return, catch_up, catch_up_perc_soft, crystialized_paid` (15).

**KS-1188 (03:12:31–03:12:38)**

| Call | Result |
|---|---|
| 500, 2024-01-01→2024-06-30 | `largest_loss -0.00752…`, 2nd/3rd `null`; `additional_drawdowns` 2nd/3rd/4th `null` |
| 500, 2024-01-01→2025-12-31, gross | `error` — `No gross return data for fund 500 …` |
| 36813, same, gross | `error` — `No gross return data for fund 36813 …` |
| 500, 2024-01-01→2025-12-31, net | `fourth_worst_drawdown: null`; three genuine losses |
| 36813, same, net | `fourth_worst_drawdown: null`; three genuine losses |

**KS-1135 (03:13:04–03:14:06)** — `fund_id 500`

| Window | Slices | Result |
|---|---|---|
| 2026-07-01→07-31 | all off | dashboard `omitted` — *"optional include_* slices are all false"* — so one slice must be on to isolate it |
| 2026-07-01→07-31 | `fund_returns` only, V2 | dashboard `success`, V2, 14 sections; 2/2 components |
| 2026-06-01→07-31 | `fund_returns` only, V2 | dashboard `success`, V2; 2/2 → also the source of C3 |
| 2026-07-01→07-31 | `liquidity_cost` only, V3 | dashboard `success`, V3; 2/2 → also the source of C2 |
| 2025-08-01→default (2026-09-30) | all defaults | V3; `smpublic_dashboard, ir_model, fund_returns, fee_model, liquidity_cost, crbm_details, crbm_returns, drawdown_analysis` all `success`; 8/8, `success_rate 100.0` |

Raw responses: Claude session tool results, 2026-10-09. The all-defaults payload (68 KB) is saved at `~/.claude/projects/D--Data-E-source-GenD/…/tool-results/toolu_013o8rxYNJrsrxvZxzJammff.json`.
