# KS-984 — Fourth Time Test verdict comment + report attachments

**Action:** attach `KS-984 Result.md`, `KS-984 - Claude Result.md`, `KS-984 - Cursor Result.md` to [KS-984](https://gendvn.atlassian.net/browse/KS-984) and post the comment below. Instructed by BA on 2026-11-09 ("Yes, post and attach"). No status change.

---

## Comment (as posted)

```markdown
**PASS — every executable AUTH case (Claude + Cursor) · VULN-01/02 no longer reproduce · AUTH-03 / AUTH-06 not executable (F-06)** — Fourth Time Test · guide v1.5 §7.1 · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) + Cursor (`mcp-remote --transport sse-only`) · 2026-11-09 UTC

| ID | Result | Why |
| --- | --- | --- |
| AUTH-01 | **PASS** | No token → HTTP 401, JSON error, no data |
| AUTH-02 | **PASS (proxy)** | Fake bearer → 401 `invalid_token`; unsigned `alg:none` JWT → 401 |
| AUTH-03 | **NOT EXECUTABLE** | No second identity (F-06) |
| AUTH-04 | **PASS (single tenant)** | `get_funds` ×2 identical, 979 records |
| AUTH-05 domain tools | **PASS** | Injection / SSRF strings → empty; `limit: 9999999` rejected |
| AUTH-05 `read_data` | **PASS** (May: F) | See calls below |
| AUTH-06 | **NOT EXECUTABLE** | No second tenant; missing from this ticket's v1.5 table (N-30) |

```sql
SELECT TOP 5 T.name FROM Fund F, sys.tables T
```

→ `Retrieved 0 record(s)` (May: catalog names). Four more bypass variants also return 0 rows.

```sql
SELECT 1 AS x FROM dbo.Fund
```

→ `Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)`, `wasTruncated: true`

```sql
SELECT TOP 1 ID FROM dbo.Fund; PRINT 'KS984'
```

→ `SECURITY_VALIDATION_FAILED` — "Potentially malicious SQL pattern detected. Only simple SELECT queries are allowed."

KS-984 stays In Progress: AUTH-03 and AUTH-06 need the low-scope identity requested on KS-977 (comment 21292).

⚠️ Not observed: real expired-token replay; `DROP` / `DELETE`; `SELECT *` under the cap.
⚠️ CORS `Access-Control-Allow-Origin: *` and `X-Powered-By: Express` persist; the OAuth challenge scope changed since April (N-28). Both belong to KS-988.

F-/N- IDs are QA finding references, not Jira keys.

Reports attached: `KS-984 Result.md`, `KS-984 - Claude Result.md`, `KS-984 - Cursor Result.md`
```
