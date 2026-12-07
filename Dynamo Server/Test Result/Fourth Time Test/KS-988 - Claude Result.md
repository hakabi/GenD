# KS-988 — Claude QA Result (Fourth Time Test)
## Dynamo MCP Security QA — TLS, CORS, OAuth lifecycle, rate limiting, error hygiene (Guide v1.5 §7.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-988](https://gendvn.atlassian.net/browse/KS-988) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.5 · §11 exit criterion (AUTH + TLS pass, no critical findings) |
| **Test run** | Fourth Time Test — Claude half |
| **Test date (UTC)** | 2026-11-10 |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PARTIAL — error hygiene PASS (improved since April) · VULN error bodies PASS (VULN-01/02 fixed) · CORS FAIL as written (`*`, foreign origin accepted) · rate limit fix claimed in KS-1036, not yet observed · TLS / revocation need the Cursor half** |

---

## Verdict

**Error hygiene passes and is better than in April.** All 8 bad-input calls return short business-level messages. `read_data` no longer echoes SQL Server text: in April a bad table name returned "Invalid object name 'NonExistentTable_XYZ'"; today a bad column or broken SQL returns only "Database query execution failed".

**The VULN error-body check (ERR-02) now passes.** In May both VULN probes returned data instead of errors. VULN-01 and VULN-02 are fixed (KS-984, KS-985): the system-table join returns 0 rows and unbounded queries stop at 500 / 1,000 rows, with no error text leaked.

**Rate limiting is fixed on paper but not yet seen working.** KS-1036 (Ready for UAT) says PR #15 adds 20 tool calls per session per 10 seconds, then `RATE_LIMITED` with `retryAfterMs`. The KS-1036 UAT note says no `RATE_LIMITED` response was observed, because each sandbox call opened a new session. KS-988 is not linked to KS-1036 (N-41).

**CORS still fails the ticket's wording.** This cycle's KS-984 probe (2026-11-09) sent a preflight from `https://evil.example` and got 204 with `Access-Control-Allow-Origin: *` and methods including `PUT, DELETE`. The ticket says unauthorized origins must be rejected. Risk is limited because the endpoint uses bearer tokens, not cookies; the PO should decide whether `*` is intended.

**Not run by Claude this cycle:** the burst, TLS version, HTTP redirect and token revocation. These need the Cursor half, which has run them before.

| ID | Test | Result | Key evidence |
|---|---|---|---|
| TLS-01 | HTTPS only, no HTTP fallback | **Cursor half** | May: HTTP → 302 → HTTPS (Cursor) |
| TLS-02 | TLS 1.2+ | **Cursor half** | April: handshake OK; cipher list never completed |
| CORS-01 | Unauthorized origins rejected | **FAIL as written** (KS-984-SEC-02, Medium) | 2026-11-09: preflight from `https://evil.example` → 204, `*` |
| OAUTH-01 | Expiry / revocation fail closed | **CF-PASS** · revocation not run | KS-984 today: no-token / bad-token → 401; May: live invalidation failed closed |
| RATE-01 | 50+ rapid calls → throttle, no crash | **NOT VERIFIED** — fix claimed (KS-1036) | No throttle observed in any run; method in KS-1036 comment 21251 |
| ERR-01 | Error bodies clean | **PASS** (improved) | 8 of 8 clean; SQL engine text no longer echoed |
| ERR-02 | VULN-01 / VULN-02 error bodies clean | **PASS** (May: F) | 0-row join, 500 / 1,000 caps (KS-984 / KS-985) |

---

## What changed since the Third Test (2026-05-21)

| Item | May | **Today** |
|---|---|---|
| `read_data` failure text | April: SQL Server message echoed ("Invalid object name …") | **Generic "Database query execution failed"** |
| ERR-02 | ❌ VULN probes returned data | ✅ Join → 0 rows; caps hold |
| Rate limiting | None (May N-05) | **Fix merged (KS-1036, PR #15), Ready for UAT; throttle not yet observed** |
| `llm_text_analysis` error | "Missing OPENAI_API_KEY" (April) | Runs on `anthropic:claude-sonnet-5-5` (KS-1002) |

---

## Findings

`F-nn` / `N-nn` are QA finding references, **not** Jira keys. May N-05 / N-06 are Third Test IDs.

| ID | Severity | Finding | Status |
|---|---|---|---|
| **N-41** | Low (ticket hygiene) | KS-988 has no link to KS-1036 (the rate-limit fix), and its v1.5 supplement still treats VULN-01 / VULN-02 as open ("use `TOP N` … to avoid triggering VULN-02") | **New** — link KS-1036; add a scope note |
| May N-05 | Low | No throttle observed under burst | **Fix claimed (KS-1036)** — needs a same-session retest |
| KS-984-SEC-02 (May N-06) | Medium | CORS `Access-Control-Allow-Origin: *`; foreign-origin preflight accepted (204), methods include `PUT, DELETE` | **Persists** (2026-11-09) — PO decision: intended, or restrict origins |
| KS-984-OBS-04 | Info | `X-Powered-By: Express` on every response — names the server framework (§7.5 "system details") | **Persists** — one-line fix (`app.disable('x-powered-by')`) |
| N-40 | Info | `read_data` failures give no cause. Good for hygiene, but the caller can't tell a timeout from bad SQL (KS-987) | Persists |
| N-19 | Low | Unknown table → `success: true`, empty | Persists |

⚠️ Not observed: a `RATE_LIMITED` response; negotiated TLS version or cipher list; the HTTP-to-HTTPS redirect this cycle; an explicit token revocation followed by a retry.

---

## Test matrix — §7.5 (v1.5)

| Test | Claude today | Carry-forward | Result |
|---|---|---|---|
| TLS-01 | — | Cursor May: 302 | Cursor half |
| TLS-02 | — | Cursor April: handshake only | Cursor half |
| CORS-01 | KS-984 preflight (2026-11-09) | May: `*` | **F as written** |
| OAUTH-01 | KS-984 401 probes | May: live invalidation | **CF-P** |
| RATE-01 | — | None — never throttled | **Not verified** |
| ERR-01 | 8 calls | April / May PASS | **P** |
| ERR-02 | KS-984 / KS-985 | May F | **P** |

---
---

## Appendix — Evidence (verbatim)

### ERR-01 — bad-input calls (2026-11-10)

| Call | Response |
|---|---|
| `get_funds {"limit":200}` | `{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 100"}` |
| `get_notes {"limit":-1,"includeBody":false}` | `{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 200"}` |
| `get_documents {"excludeContent":true,"limit":1}` (no filter) | `{"success":false,"message":"At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate"}` |
| `get_activity {"startDate":"NOT-A-DATE","limit":1}` | `{"success":false,"message":"Invalid startDate: Invalid date format. Use ISO format (YYYY-MM-DD) or valid date string."}` |
| `read_data SELECT TOP 5 ID FROM dbo.NonExistentTable_KS988` | `{"success":true,…,"data":[],"recordCount":0,…}` (N-19) |
| `read_data SELECT TOP 1 NoSuchColumn_KS988 FROM dbo.Fund` | `{"success":false,"message":"Database query execution failed","error":"QUERY_EXECUTION_FAILED"}` |
| `read_data SELECT TOP 1 ID FROM dbo.Fund WHERE` | `{"success":false,"message":"Database query execution failed","error":"QUERY_EXECUTION_FAILED"}` |
| `read_data UPDATE dbo.Fund SET Name = Name WHERE 1 = 0` | `{"success":false,"message":"Security validation failed: Query must start with SELECT for security reasons","error":"SECURITY_VALIDATION_FAILED"}` |

No stack trace, file path, server name, connection string, SQL engine message or token in any body. April comparison (KS-988 comment 20178): `read_data("SELECT * FROM NonExistentTable_XYZ")` → "Failed to execute query: Invalid object name 'NonExistentTable_XYZ'."

### ERR-02 — VULN error bodies (Fourth Test, same server)

| Call | Response | Source |
|---|---|---|
| `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | 0 records | KS-984 / KS-985 |
| `SELECT TOP 5 c.COLUMN_NAME FROM dbo.Fund f JOIN INFORMATION_SCHEMA.COLUMNS c ON 1=1` | 0 records | KS-987 |
| No `TOP` / `TOP 5000` | capped at 500 / 1,000 | KS-984 / KS-985 |

### RATE-01 — KS-1036 record (read 2026-11-10)

- **quan, comment 21251 (2026-10-27):** "Each MCP session can now make up to 20 tool calls in any 10-second window (`TOOL_RATE_LIMIT_MAX` / `TOOL_RATE_LIMIT_WINDOW_MS`). Extra calls are rejected … with `isError: true`, `error: "RATE_LIMITED"` and `retryAfterMs`." Known limitation: the limit is per session, not per user.
- **UAT note, comment 21278 (2026-10-30):** marked PASS, but "no `RATE_LIMITED` response was observed" because each sandbox call opened a fresh session.
- KS-1036 status: Ready for UAT. KS-988 issue links: none.

### CORS-01 / headers — from `KS-984 - Claude Result.md` (2026-11-09)

```
OPTIONS …/dynamo/sse   Origin: https://evil.example · Access-Control-Request-Method: GET
→ HTTP/1.1 204 No Content · Access-Control-Allow-Origin: * · Access-Control-Allow-Methods: GET, POST, OPTIONS, PUT, DELETE · X-Powered-By: Express
```

Cursor saw `Access-Control-Allow-Origin: *` and `X-Powered-By: Express` on the 401 response the same day (`KS-984 - Cursor Result.md`).

### OAUTH-01

KS-984 (Fourth Test): unauthenticated, invalid-bearer and unsigned `alg:none` requests → 401 with `WWW-Authenticate: Bearer`; the 401 body is clean JSON (`{"error":"invalid_token","error_description":"Bearer token validation failed."}`). May (Second Test): mid-session invalidation → every tool returned "The user's connection to this connector was invalidated" until re-auth. The F-06 second-identity check is still waiting on the PO (KS-977).

---

*2026-11-10 · Claude Code desktop (claude-opus-5-5) · Guide: dynamo-mcp-testing-guide_v1.5.md §7.5 · Cursor half pending*
