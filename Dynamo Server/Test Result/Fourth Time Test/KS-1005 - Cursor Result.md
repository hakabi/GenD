# KS-1005 — Cursor QA Result (Fourth Time Test)

## Bug: DoS via unbounded `SELECT` in `read_data`

| Field | Value |
|---|---|
| **Ticket** | [KS-1005](https://gendvn.atlassian.net/browse/KS-1005) — Bug, Highest |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Related** | [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) — same row cap |
| **Guide / fix** | Quan, KS-1005 comment 21245: no `TOP` becomes 500 rows; a larger `TOP` is lowered to 1,000 |
| **Test run** | Fourth Time Test — Cursor half |
| **Test date (UTC)** | 2026-11-10 |
| **Agent** | Cursor |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Jira status at test time** | Internal Testing In Progress (not changed) |
| **Overall result** | **The reported hang is fixed on the exact query. The two-branch `UNION ALL` confirms N-44.** |

Row content is not in this file. No join on `dbo.Document` was sent.

---

## Verdict

| Call | Result |
|---|---|
| `SELECT * FROM dbo.Document` | **PASS** — returned, did not hang. **500** rows, `appliedTop: 500`, `wasTruncated: true`. Saved response **1,353,302 bytes** (1,321.6 KB) |
| `SELECT 1 AS x FROM dbo.Document UNION ALL SELECT 2 AS x FROM dbo.Document` | **N-44 confirmed** — **1,000** rows, `appliedTop: 500`, message still says “at most 500 rows” |

The MCP client did not return an elapsed-millisecond field. Both calls completed in this session. Neither timed out and neither returned an error.

---

## Exact repro

Query: `SELECT * FROM dbo.Document`

| Field | Value |
|---|---|
| `success` | true |
| `message` | Query executed successfully. Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query) |
| `recordCount` | 500 |
| `totalRecords` | 500 |
| `appliedTop` | 500 |
| `wasTruncated` | true |
| Response size | 1,353,302 bytes |
| Columns | 96, including `Content` |

The ticket said this query hung and returned nothing, against a table of 164,124 rows. This run returned 500 rows. The Claude half counted the table at 214,012 rows on the same day with `SELECT COUNT(*)`; that count was not repeated here.

Document titles, file bodies, and identifiers are not copied into this report.

## Two-branch `UNION ALL`

Query: `SELECT 1 AS x FROM dbo.Document UNION ALL SELECT 2 AS x FROM dbo.Document`

| Field | Value |
|---|---|
| `success` | true |
| `message` | Retrieved 1000 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query) |
| `recordCount` | 1000 |
| `totalRecords` | 1000 |
| `appliedTop` | 500 |
| `wasTruncated` | true |
| Row values | The constant `1`, then the constant `2`. No document columns |

This matches the Claude half. Each branch is capped, so two branches return 1,000 rows while the message still says 500. That is **N-44**. The call did not hang. The total still grows if more branches are added.

---

## What this run did not do

A self-join or `CROSS JOIN` on `dbo.Document` without `TOP` was not sent. The other cap shapes (`TOP 5000`, `TOP (5000)`, `TOP 100 PERCENT`, `OFFSET … FETCH`) were run on the Claude half the same day and were not repeated here.

---

## Verdict line

**The exact `SELECT *` no longer hangs. It stops at 500 rows and about 1.3 MB. The two-branch union stops at 1,000 rows and still reports a 500-row cap.** Jira was not updated.

*2026-11-10 · Cursor · KS-1005*
