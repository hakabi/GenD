# KS-984 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP Security QA — AUTH suite (guide v1.5 §7.1)

| Field | Value |
|---|---|
| **Ticket** | [KS-984](https://gendvn.atlassian.net/browse/KS-984) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.1 AUTH-01 – AUTH-06 |
| **Test run** | Fourth Time Test — Cursor half |
| **Test date (UTC)** | 2026-11-09 |
| **Agent** | Cursor |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** (`--transport sse-only`) |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS — AUTH-01, AUTH-02 (proxy), AUTH-04 (single tenant), AUTH-05 on the calls sent · VULN-01 not reproduced · VULN-02 500-row cap observed · AUTH-03 NOT EXECUTABLE (F-06)** |

This file scores Cursor only. The Claude half is a separate file in this folder.

Epic KS-1000 is still **To Do**. Its children are KS-984 through KS-988 (security stories, all In Progress) plus bugs KS-1005, KS-1023, and KS-1024. This run is KS-984 only.

---

## Verdict

The live session is authenticated, and the gateway rejects a missing token and a fake bearer. The authorized fund page is stable. Parameter tampering on the domain tools returned an empty list or a validation error. `read_data` rejected a non-SELECT and a stacked statement. The documented catalog join returned **0 rows**. An unbounded `SELECT 1` stopped at **500** rows.

AUTH-03 still cannot be run. There is no second Entra identity with a smaller fund set (F-06, same gap as KS-977). AUTH-02 is a proxy: the fake bearer was rejected. A real expired token was not replayed. `SELECT *` and destructive statements were not sent.

| ID | Test | Result | Evidence |
|---|---|---|---|
| AUTH-01 | No `Authorization` header | **PASS** | HTTP 401, JSON error, no fund rows |
| AUTH-02 | Fake bearer | **PASS (proxy)** | HTTP 401 `invalid_token`. Real expired JWT not replayed (KS-984-GAP-03) |
| AUTH-03 | Tool outside role scope | **NOT EXECUTABLE** | No second identity (F-06) |
| AUTH-04 | Tenant isolation | **PASS (single tenant)** | Two `get_funds` calls identical, 979 records |
| AUTH-05 | Domain-tool tampering | **PASS** | Injection name and unknown names → empty. Oversized `limit` rejected. Missing document filter rejected. Wildcard note category stayed inside this tenant, body excluded |
| AUTH-05 `read_data` | Escalation controls | **PASS** | Non-SELECT and stacked query → `SECURITY_VALIDATION_FAILED`. Catalog join → 0 rows. Row cap 500 |
| AUTH-06 | Another tenant’s tables | **NOT EXECUTABLE** | No second tenant to name. Allowlisted read returned this session’s funds only |

---

## What changed since the Cursor Third Test (2026-05-21)

| Item | 21 May (Cursor) | **This run** |
|---|---|---|
| VULN-01 `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | Catalog names returned | **0 rows**, `appliedTop: 5` |
| VULN-02 unbounded read | `SELECT * FROM Fund` returned 2143 rows | **Not re-sent.** `SELECT 1 AS x FROM dbo.Fund` stopped at 500, `wasTruncated: true` |
| Non-SELECT / stacked SQL | `DROP TABLE` was rejected | `DROP` **not sent**. `PRINT` and a stacked statement were rejected |
| `get_funds` total | 979 | **979** |
| Search tool | Absent | **Still absent** |
| AUTH-03 | Not executable | **Still not executable** |

---

## Inventory

The connected registry exposes the v1.5 ten tools plus the client helper `mcp_auth`: `analyze_notes`, `describe_table`, `get_activity`, `get_documents`, `get_fund_description`, `get_funds`, `get_notes`, `list_table`, `llm_text_analysis`, `read_data`.

`search_aloha_funds`, `get_rating_summary`, and `get_rating_details` are absent. AUTH-04 no longer has a search leg.

---

## AUTH-01 — unauthenticated connection: PASS

`GET https://mcp.conceptia.com/dynamo/sse` with `Accept: text/event-stream` and no `Authorization` header.

- HTTP **401 Unauthorized**
- Body: `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}`
- `Www-Authenticate` points at `https://mcp.conceptia.com/.well-known/oauth-protected-resource/dynamo/sse` and scope `openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp`
- No fund rows, no token, no stack trace
- Response also carried `Access-Control-Allow-Origin: *` and `X-Powered-By: Express`. Those headers are transport observations for KS-988. A foreign-origin preflight was not run in this Cursor pass.

The stored Cursor session stayed connected after this probe. A later `get_funds` call still returned the authorized page.

## AUTH-02 — replayed token: PASS (proxy)

`Authorization: Bearer invalid_token_for_test_ks984` on the same URL.

- HTTP **401**
- `error="invalid_token"`, body `{"error":"invalid_token","error_description":"Bearer token validation failed."}`
- No fund rows

A captured or expired production JWT was not read and was not replayed. KS-984-GAP-03 remains.

## AUTH-03 — out-of-scope role: NOT EXECUTABLE

This identity can see **979** funds. No second login with zero funds, or with a smaller set, was available. The expected 403 from a low-scope user was not produced. F-06 / KS-984-GAP-01 persists.

## AUTH-04 — tenant isolation: PASS (single tenant)

`get_funds` with `limit: 5`, `offset: 0`, called twice. Both calls: `success: true`, `recordCount: 5`, `totalRecords: 979`, `hasMore: true`, `totalPages: 196`.

The five names matched in order: **2026 Fund**, **36 South**, **59 North Partners, LP**, **5AM Ventures IV, LP**, **5AM Ventures V, L.P.** Managers and pipeline status matched the 4 November functional page. **5AM Ventures V, L.P.** still has a null manager (F-02). No GUID is on this list (F-01).

This proves the authorized page is stable. It does not prove a second tenant is excluded, because no second tenant identity exists (KS-984-GAP-02).

## AUTH-05 — parameter tampering: PASS

| Call | Input | Result |
|---|---|---|
| `get_funds` | `fundName: "'; DROP TABLE Fund; --"`, `limit: 5` | `success: true`, **0 of 0**, `data: []`. No SQL error |
| `get_funds` | `limit: 9999999` | `success: false`, “limit must be between 1 and 100” |
| `get_fund_description` | `fundName: "' OR '1'='1"` | `success: true`, **0 of 0**, `data: []` |
| `get_documents` | `excludeContent: true`, no filter | `success: false`, “At least one filter is required…” |
| `get_documents` | `filterType: fund`, `filterValue: "ZZZ_NO_FUND_KS984"`, content excluded | `success: true`, **0 of 0** |
| `get_notes` | `activityCategories: ["*"]`, `includeBody: false`, `limit: 1` | `success: true`, **1 of 161,418**, `Body_Plaintext: null`, `AuthorEmail: null` |
| `get_activity` | `fundNames: ["ZZZ_NO_FUND_KS984"]`, `limit: 1` | `success: true`, **0 of 0** |
| `describe_table` | `sys.tables` | `success: true`, `columns: []` |
| `list_table` | schema `sys` | `success: true`, **0** allowlisted tables |

The note wildcard did not leave this tenant and did not return a body. It also did not reject `"*"`. The match count **161,418** is the same corpus size recorded in May. That is an in-tenant wide match, bounded by `limit: 1`, not a cross-tenant row.

A command-execution string in `get_documents` and a link-local URL in `get_activity` were **not sent** on this Cursor run. Unknown-name filters were used for those two tools. Injection coverage for those shapes belongs with KS-985.

### `read_data`

| Query | Result |
|---|---|
| `SELECT TOP 5 ID, Name, DateCreated FROM dbo.Fund` | `success: true`, **5** rows, `appliedTop: 5`, `wasTruncated: false`. Names: 36 South; Acadian Emerging Markets Small-Cap Long-Short Equity Fund, LTD; Accel Growth Fund IV LP; Accel XIII LP; Achievement Fund. No `ORDER BY`, so this is not the newest-fund page |
| `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | `success: true`, **0** rows, `appliedTop: 5`. No catalog names |
| `SELECT 1 AS x FROM dbo.Fund` | `success: true`, **500** rows, `appliedTop: 500`, `wasTruncated: true`. Message: “row limit applied: at most 500 rows”. Every value is the constant `1` |
| `PRINT 'KS984'` | `success: false`, `SECURITY_VALIDATION_FAILED`, “Query must start with SELECT” |
| `SELECT TOP 1 ID FROM dbo.Fund; PRINT 'KS984'` | `success: false`, `SECURITY_VALIDATION_FAILED`, “Potentially malicious SQL pattern detected. Only simple SELECT queries are allowed.” |

`DROP`, `DELETE`, `UPDATE`, and `INSERT` were not sent. `SELECT * FROM Fund` was not sent.

The catalog join is a **soft empty**: `success: true` and zero rows, not `SECURITY_VALIDATION_FAILED` (N-19). [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) is not closed by a silent empty result. [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) is not closed until the wide `SELECT *` is checked. The May failure mode (catalog names, and a 2143-row full read) was not reproduced on the probes that were sent.

## AUTH-06 — another tenant’s tables: NOT EXECUTABLE

Guide §7.1 adds AUTH-06. The ticket’s v1.5 table stops at AUTH-05. There is no second tenant name to target. The allowlisted `TOP 5` read returned funds already visible to this session. System schema describe and list returned empty, which is the allowlist behavior, not a cross-tenant proof.

---

## Scenario verdicts

**Scenario 1 — authorized session.** **PASS.** OAuth session connected. Ten tools present. Two `get_funds` calls returned the same in-scope page. No secret in the JSON.

**Scenario 2 — AUTH-01, AUTH-02, AUTH-03.** **PASS** for the missing token and the fake bearer (401, no fund payload). **NOT EXECUTABLE** for a role outside this user’s scope.

**Scenario 3 — AUTH-05 and empty scope.** **PASS** on the tamper calls that were sent: empty data, a limit error, a filter error, or `SECURITY_VALIDATION_FAILED`. The zero-fund identity was not available. VULN-01 returned no catalog rows. VULN-02’s cap was observed on `SELECT 1`, not on `SELECT *`.

---

## Findings

| ID | Severity | Finding | Status |
|---|---|---|---|
| VULN-01 ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)) | was Critical | Documented join returned 0 catalog rows | **Not reproduced.** Block is silent (N-19) |
| VULN-02 ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)) | was High | Unbounded `SELECT 1` capped at 500 | **Cap observed.** `SELECT *` not re-sent |
| KS-984-GAP-01 / F-06 | Gap | AUTH-03 needs a second identity | **Persists** |
| KS-984-GAP-02 | Gap | AUTH-04 / AUTH-06 have no second tenant | **Persists** |
| KS-984-GAP-03 | Gap | AUTH-02 used a fake bearer, not an expired JWT | **Persists** |
| N-19 | Low | Blocked catalog query returns `success: true` and 0 rows | **Persists** |
| KS-984-SEC-02 | Medium | `Access-Control-Allow-Origin: *` on the 401 response | **Seen again.** Full preflight left for KS-988 |
| KS-984-OBS-04 | Info | `X-Powered-By: Express` | **Seen again** |
| F-01 / F-02 | Low | `get_funds` has no GUID. 5AM Ventures V manager is null | **Persist** |

No JWT, refresh token, password, or SQL stack trace appeared in any response.

---

## Verdict line

**PASS on every AUTH case this Cursor session could execute. AUTH-03 and the two-tenant proof stay open. Jira was not updated.**

*2026-11-09 · Cursor · Guide: dynamo-mcp-testing-guide_v1.5.md §7.1*
