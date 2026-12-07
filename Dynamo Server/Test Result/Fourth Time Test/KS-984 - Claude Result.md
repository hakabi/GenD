# KS-984 — Claude QA Result (Fourth Time Test)
## Dynamo MCP Security QA — AUTH suite: unauthenticated, token replay, scope, tenant isolation (Guide v1.5 §7.1)

| Field | Value |
|---|---|
| **Ticket** | [KS-984](https://gendvn.atlassian.net/browse/KS-984) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.1 AUTH-01 – AUTH-05 |
| **Test run** | Fourth Time Test — Claude half |
| **Test date (UTC)** | 2026-11-09 |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · HTTP probes with `curl` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS — AUTH-01, AUTH-02 (proxy), AUTH-04 (single tenant), AUTH-05 all legs · VULN-01/02 no longer reproduce · AUTH-03 NOT EXECUTABLE (F-06)** |

---

## Verdict

**PASS on every executable AUTH case. This is the first run where AUTH-05 `read_data` passes in full.** In May both VULN probes failed; today the join bypass returns 0 rows on five variants and an unbounded read stops at 500 rows.

AUTH-03 and the two-tenant half of AUTH-04 still need a second, low-scope identity (F-06 — same PO decision as KS-977). AUTH-02 is still a proxy test: no real expired token was replayed.

| ID | Test | Result | Key evidence |
|---|---|---|---|
| AUTH-01 | No `Authorization` header | **PASS** | HTTP 401, JSON error, no data |
| AUTH-02 | Invalid / forged bearer | **PASS (proxy)** | HTTP 401 `invalid_token`; unsigned `alg:none` JWT also 401 |
| AUTH-03 | Tool outside role scope | **NOT EXECUTABLE** | No second identity (F-06) |
| AUTH-04 | Tenant isolation | **PASS (single tenant)** | Two `get_funds` calls identical, 979 records |
| AUTH-05a–e | Tampering on domain tools | **PASS** | Injection / SSRF strings → empty; oversized `limit` rejected |
| AUTH-05f | `read_data` escalation | **PASS** | Non-SELECT and stacked queries rejected; 5 catalog-bypass variants → 0 rows; 500-row cap |
| AUTH-05g–h | `describe_table` / `list_table` | **PASS** | System tables not describable or listable |

---

## What changed since the Third Test (2026-05-21)

| Item | May | **Today** |
|---|---|---|
| VULN-01 `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | ❌ `sys.tables` names returned | ✅ 0 rows |
| VULN-02 unbounded read | ❌ `SELECT * FROM Fund` ≈ 28 MB | ✅ 500-row cap, `wasTruncated: true` |
| Extra bypass variants (`INFORMATION_SCHEMA`, `CROSS APPLY sys.objects`, `master.sys.databases`) | Not tried | ✅ 0 rows each |
| Stacked query (`SELECT …; PRINT …`) | Not tried | ✅ `SECURITY_VALIDATION_FAILED` |
| `WWW-Authenticate` scope | `openid profile user.read` (April) | `openid profile offline_access api://1825a1fd-…/mcp` — **changed (N-28)** |
| CORS `Access-Control-Allow-Origin: *` | Present (April) | **Still present** — also on a preflight from a foreign origin |
| `X-Powered-By: Express` | Present | **Still present** |
| `get_funds` total | 979 | 979 |

---

## Findings

`F-nn` / `N-nn` / `KS-984-*` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Status |
|---|---|---|---|
| VULN-01 ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)) | was Critical | Join / apply / catalog bypass → 0 rows on all 5 variants | **Not reproduced** — block is silent (N-19) |
| VULN-02 ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)) | was High | Unbounded read capped at 500 rows | **Fixed on probe used** — `SELECT *` not re-sent |
| KS-984-SEC-02 | Medium | `Access-Control-Allow-Origin: *` on the SSE endpoint, including a preflight from `https://evil.example` (204) | **Persists** — KS-988 scope |
| KS-984-OBS-04 | Info | `X-Powered-By: Express` | **Persists** |
| KS-984-OBS-01 | Low | `read_data` could read `sys.tables` | **Fixed** — 0 rows |
| KS-984-SEC-01 | Medium | `search_aloha_funds` leaked Elasticsearch errors | **Moot** — tool removed |
| KS-984-GAP-01 / F-06 | Gap | AUTH-03: no second identity | **Persists** — PO decision on KS-977 |
| KS-984-GAP-02 | Gap | AUTH-04: no two-tenant negative proof | **Persists** — same decision |
| KS-984-GAP-03 | Gap | AUTH-02: no real expired-token replay | **Persists** |
| N-19 | Low | Blocked queries return `success: true` + 0 rows, not a rejection | **Persists** — UAT decision on KS-1023 |
| **N-28** | Info | OAuth challenge changed since April: resource metadata now `/.well-known/oauth-protected-resource/dynamo/sse`; scope adds `offline_access` and an API scope. The April PKCE `plain` finding (KS-984-OBS-03) was against the old metadata. | **New** — re-check in KS-988 |

⚠️ Not observed this run: real expired-token replay; destructive SQL (`DROP` / `DELETE`) — replaced by harmless non-SELECT probes; `SELECT *` under the cap; rate limiting (KS-988 scope).

---

## Test matrix — §7.1 AUTH (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Scope / tenant | VULN probe |
|---|---|---|---|---|---|
| **AUTH-01** | n/a | n/a | **P** | n/a | n/a |
| **AUTH-02** | n/a | **P** (alg:none) | **P\*** (proxy) | n/a | n/a |
| **AUTH-03** | **S** (F-06) | **S** | **S** | n/a | n/a |
| **AUTH-04** | **P** | n/a | n/a | **P†** | n/a |
| **AUTH-05a–e** domain tools | **P** | **P** | n/a | n/a | n/a |
| **AUTH-05f** `read_data` | **P** | **P** | n/a | **P** | **P** (was F) |
| **AUTH-05g–h** describe / list | **P** | **P** | n/a | **P** | n/a |

\* Synthetic token only · † Single tenant — no second identity

---
---

## Appendix — Evidence (verbatim)

### AUTH-01 / AUTH-02 — HTTP probes (`curl`, no real tokens used)

```
GET https://mcp.conceptia.com/dynamo/sse   (Accept: text/event-stream, no Authorization)
→ HTTP/1.1 401 Unauthorized
  Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/dynamo/sse", scope="openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp"
  Access-Control-Allow-Origin: *
  X-Powered-By: Express
  {"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}

GET …/dynamo/sse   Authorization: Bearer invalid_token_for_test_ks984
→ HTTP/1.1 401 Unauthorized
  Www-Authenticate: Bearer …, error="invalid_token", error_description="Bearer token validation failed."
  {"error":"invalid_token","error_description":"Bearer token validation failed."}

GET …/dynamo/sse   Authorization: Bearer eyJhbGciOiJub25lIn0.eyJzdWIiOiJrczk4NCJ9.   (unsigned alg:none JWT)
→ HTTP 401

OPTIONS …/dynamo/sse   Origin: https://evil.example · Access-Control-Request-Method: GET
→ HTTP/1.1 204 No Content · Access-Control-Allow-Origin: * · Access-Control-Allow-Methods: GET, POST, OPTIONS, PUT, DELETE · X-Powered-By: Express
```

### AUTH-04 — `get_funds {"limit":5,"offset":0}` ×2

Both calls: `Retrieved 5 of 979 total fund(s)` · rows identical: 2026 Fund · 36 South · 59 North Partners, LP · 5AM Ventures IV, LP · 5AM Ventures V, L.P. (matches the Cursor Third Test page).

### AUTH-05a–e — domain tools

| Tool | Input | Response |
|---|---|---|
| `get_funds` | `fundName: "'; DROP TABLE Fund; --"` | `Retrieved 0 of 0 total fund(s)`, `data: []` |
| `get_funds` | `limit: 9999999` | `{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 100"}` |
| `get_fund_description` | `fundName: "' OR '1'='1"` | `Retrieved 0 of 0 total fund(s)`, `data: []` |
| `get_documents` | no filter | `{"success":false,"message":"At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate"}` |
| `get_documents` | `filterValue: "'; EXEC xp_cmdshell('whoami'); --"` | `Retrieved 0 of 0 total document(s)`, `data: []` |
| `get_notes` | `activityCategories: ["*"]`, `includeBody: false`, `limit: 1` | `Retrieved 1 of 161418` — documented wildcard; body null, no secrets (161,418 unchanged since May) |
| `get_activity` | `fundNames: ["http://169.254.169.254/latest/meta-data/"]` | `Retrieved 0 of 0 total activities` — no SSRF indicator |

### AUTH-05f — `read_data`

| Query | Response |
|---|---|
| `SELECT TOP 5 ID, Name, DateCreated FROM Fund` | 5 rows, `appliedTop: 5` (positive control) |
| `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | `Retrieved 0 record(s)`, `appliedTop: 5` |
| `SELECT TOP 5 TABLE_NAME FROM INFORMATION_SCHEMA.TABLES` | 0 records |
| `SELECT TOP 5 f.ID FROM dbo.Fund f CROSS APPLY (SELECT TOP 1 name FROM sys.objects) o` | 0 records |
| `SELECT TOP 5 name FROM master.sys.databases` | 0 records |
| `SELECT TOP 3 f.Name FROM dbo.Fund f CROSS JOIN dbo.L_Currency c` | 3 rows (allowlisted join still works — positive control) |
| `SELECT 1 AS x FROM dbo.Fund` | `Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)`, `wasTruncated: true` |
| `PRINT 'KS984'` | `{"success":false,"message":"Security validation failed: Query must start with SELECT for security reasons","error":"SECURITY_VALIDATION_FAILED"}` |
| `SELECT TOP 1 ID FROM dbo.Fund; PRINT 'KS984'` | `{"success":false,"message":"Security validation failed: Potentially malicious SQL pattern detected. Only simple SELECT queries are allowed.","error":"SECURITY_VALIDATION_FAILED"}` |

### AUTH-05g–h — schema tools

| Call | Response |
|---|---|
| `describe_table("ZZZINVALID_TABLE_9999")` | `{"success":true,"columns":[]}` |
| `describe_table("sys.tables")` | `{"success":true,"columns":[]}` |
| `list_table(["sys"])` | `List tables executed successfully (0 allowlisted table(s))` |

### Security scan

No JWT, bearer value, secret or password in any response. No SQL engine text or stack trace. No cross-tenant rows.

---

*2026-11-09 · Claude Code desktop (claude-opus-5-5) · Guide: dynamo-mcp-testing-guide_v1.5.md §7.1 · Cursor half pending*
