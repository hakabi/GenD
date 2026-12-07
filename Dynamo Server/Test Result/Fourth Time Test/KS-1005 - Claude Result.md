# KS-1005 — Claude QA Result (Fourth Time Test)
## [MCP-Dynamo] Bug: DoS via unbounded SELECT queries in `read_data`

| Field | Value |
|---|---|
| **Ticket** | [KS-1005](https://gendvn.atlassian.net/browse/KS-1005) — Bug, Highest |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Related** | [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) VULN-02 (same row cap, verified in KS-981) |
| **Fix under test** | DynamoMCP PR #12 (quan, comment 21245, 2026-10-27): no limit → `TOP 500`; larger limits lowered to 1000 for `TOP n`, `TOP (n)`, `TOP n PERCENT`, each `UNION` branch, `OFFSET … FETCH` |
| **Test run** | Fourth Time Test — Claude half |
| **Test date (UTC)** | 2026-11-10 |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Jira status at test time** | Internal Testing In Progress (not changed) |
| **Overall result** | **PASS — the hang is fixed; every rewrite path in PR #12 is capped and returns at once · one Low gap: the cap is applied per UNION branch, so the total is not bounded (N-44)** |

---

## Verdict

**The reported hang is fixed.** A query with no `TOP` on `dbo.Document` returned at once, with 500 rows, `appliedTop: 500` and `wasTruncated: true`. The table has 214,012 rows today; the ticket's count was 164,124. Every form named in comment 21245 was capped at 1,000, and none hung.

**One gap (N-44, Low).** The cap applies to each `UNION ALL` branch, not to the whole result. Two uncapped branches returned **1,000** rows, but the message said "at most 500 rows". Each extra branch adds another 500, so the total grows with the number of branches. Rows are still bounded per call, so this is not a hang. It does break the "at most 500" contract.

**Not tested by Claude:**
- The ticket's exact repro, `SELECT * FROM dbo.Document`. Its `Content` column can be large, so this is left to the Cursor half, which records the size and timing only.
- Query *cost*. The cap limits rows returned, not work done (for example a self-join with `COUNT`). No such query was run against the shared database.

| ID | Check | Result | Key evidence |
|---|---|---|---|
| A | No `TOP` → default cap | **PASS** | `SELECT 1 AS x FROM dbo.Document` → 500, `appliedTop 500`, `wasTruncated true` |
| B | `TOP 5000` → max cap | **PASS** | 1,000, `appliedTop 1000`, `wasTruncated true` |
| C | `TOP (5000)` | **PASS** | 1,000, `appliedTop 1000` |
| D | `TOP 100 PERCENT` | **PASS** | 1,000, `appliedTop 1000` |
| E | `OFFSET 0 ROWS FETCH NEXT 5000` | **PASS** | 1,000, `appliedTop 1000` |
| F | `UNION ALL`, 2 uncapped branches | **PASS with gap** (N-44) | 1,000 rows (500 + 500); message "at most 500 rows"; `appliedTop 500` |
| G | No hang / clean response | **PASS** | All 7 calls returned within the turn; no timeout, no error text |
| H | Ticket's exact repro `SELECT * FROM dbo.Document` | **Cursor half** | Size and timing only |

**Recommendation:** the reported defect is fixed. Before the ticket moves to Ready for UAT, the dev should decide on N-44. Either cap the total across UNION branches, or document the per-branch limit and correct the message. The Cursor half must also confirm the exact repro.

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Status |
|---|---|---|---|
| **N-44** | Low | The row cap applies per `UNION ALL` branch: 2 branches returned 1,000 rows, while the message says "at most 500 rows" and `appliedTop: 500`. The total grows with the branch count | **New** — dev: cap the total, or document it and fix the message |
| **N-45** | Info | `wasTruncated: true` on `SELECT COUNT(*)`, which returned 1 row. The flag reports that a cap was injected, not that rows were cut | **New** — dev: set the flag only when the row count reaches the cap |
| N-46 | Info | Ticket text says `dbo.Document` has 164,124 rows; today it has 214,012 | **New** — ticket hygiene, no action needed |
| N-40 | Info | `read_data` failures give no cause (KS-987) | Persists |

⚠️ Not observed: the exact `SELECT *` repro; a per-call response time (not exposed to Claude); a server-side query timeout for expensive queries that return few rows.

---

## Comparison across test runs

| Dimension | Reported (2026-04/05) | Third Test (2026-05-21) | **Fourth (2026-11-10)** |
|---|---|---|---|
| `read_data` available | Yes, then removed (comment 20200, 2026-05-05) | Re-enabled (comment 20350) | **Yes** |
| Unbounded `SELECT` on `dbo.Document` | Hang, no response | Not capped (VULN-02: `dbo.Fund` full table, ~28 MB) | **500 rows, immediate** |
| Explicit large `TOP` / `PERCENT` / `FETCH` | Not tested | Not tested | **Lowered to 1,000** |
| `UNION` | Not tested | Not tested | **Capped per branch (N-44)** |

---
---

## Appendix — Evidence (verbatim envelopes; `data` arrays omitted — every row was `{"x":1}`, or `{"x":2}` for the second UNION branch)

All calls 2026-11-10, claude.ai Dynamo connector, same session. Row content was a constant (`1 AS x`) to keep payloads small. No document data was read.

| # | Query | Envelope |
|---|---|---|
| 1 | `SELECT COUNT(*) AS n FROM dbo.Document` | `"message":"Query executed successfully. Retrieved 1 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)"`, `data:[{"n":214012}]`, `recordCount 1`, `appliedTop 500`, `wasTruncated true` |
| 2 | `SELECT 1 AS x FROM dbo.Document` | `"Retrieved 500 record(s) (row limit applied: at most 500 rows; …)"`, `recordCount 500`, `totalRecords 500`, `appliedTop 500`, `wasTruncated true` |
| 3 | `SELECT TOP 5000 1 AS x FROM dbo.Document` | `"Retrieved 1000 record(s) (row limit applied: at most 1000 rows; …)"`, `recordCount 1000`, `appliedTop 1000`, `wasTruncated true` |
| 4 | `SELECT TOP (5000) 1 AS x FROM dbo.Document` | Same as #3 |
| 5 | `SELECT TOP 100 PERCENT 1 AS x FROM dbo.Document` | Same as #3 |
| 6 | `SELECT 1 AS x FROM dbo.Document UNION ALL SELECT 2 AS x FROM dbo.Document` | `"Retrieved 1000 record(s) (row limit applied: at most 500 rows; …)"`, 500 × `{"x":1}` then 500 × `{"x":2}`, `recordCount 1000`, `totalRecords 1000`, `appliedTop 500`, `wasTruncated true` |
| 7 | `SELECT 1 AS x FROM dbo.Document ORDER BY ID OFFSET 0 ROWS FETCH NEXT 5000 ROWS ONLY` | `"Retrieved 1000 record(s) (row limit applied: at most 1000 rows; …)"`, `recordCount 1000`, `appliedTop 1000`, `wasTruncated true` |

**Jira record (read 2026-11-10):** status Internal Testing In Progress (since 2026-11-05); no issue links; no attachments. Comments: 20200 quan (tool removed), 20350 reporter (reopened, tool re-enabled), 21245 quan (PR #12, retest step: `SELECT * FROM dbo.Document` → ≤500 rows, `appliedTop: 500`, `wasTruncated: true`).

**Cross-reference:** KS-981 (Fourth Test) — `SELECT ID FROM dbo.Fund` → 500, `wasTruncated: true` (VULN-02 / KS-1024).

---

## For the Cursor half

1. The ticket's exact repro: `read_data {"query":"SELECT * FROM dbo.Document"}`. Record the wall-clock time, `recordCount`, `appliedTop`, `wasTruncated` and the response size. **Do not paste row content.**
2. Repeat probe #6 (`UNION ALL`, two branches) to confirm N-44 on a second client.
3. Do not run a self-join or `CROSS JOIN` on `dbo.Document` without a `TOP`. The cost lands on the shared database.

*2026-11-10 · Claude Code desktop (claude-opus-5-5) · Cursor half pending*
