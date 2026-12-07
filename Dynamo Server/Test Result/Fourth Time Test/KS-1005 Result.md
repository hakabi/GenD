# KS-1005 — Consolidated QA Result (Fourth Time Test)
## [MCP-Dynamo] Bug: DoS via unbounded SELECT queries in `read_data`

| Field | Value |
|---|---|
| **Ticket** | [KS-1005](https://gendvn.atlassian.net/browse/KS-1005) — Bug, Highest |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Related** | [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) VULN-02 (same row cap, verified in KS-981) |
| **Fix under test** | DynamoMCP PR #12 (quan, comment 21245): no limit → `TOP 500`; larger limits lowered to 1000 (`TOP n`, `TOP (n)`, `TOP n PERCENT`, each `UNION` branch, `OFFSET … FETCH`) |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor) |
| **Test date (UTC)** | 2026-11-10 (both agents) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor — `mcp-remote --transport sse-only` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | Internal Testing In Progress (not changed) |
| **Overall result** | **PASS — the reported hang is fixed (both agents) · one Low gap: the cap is per UNION branch (N-44, both agents) · no critical finding** |

---

## Verdict

**The reported defect is fixed.** The ticket's exact query, `SELECT * FROM dbo.Document`, used to hang. It now returns right away with 500 rows (`appliedTop: 500`, `wasTruncated: true`, about 1.35 MB; Cursor). Every cap form named in PR #12 holds at 1,000 rows (Claude). The table has 214,012 rows.

**N-44 (Low, both agents):** the cap applies to each `UNION ALL` branch, not to the whole result. Two branches return 1,000 rows while the message says "at most 500 rows". The total rises 500 with each branch added, so rows per call are bounded only by query length.

| ID | Check | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| A | Ticket repro `SELECT * FROM dbo.Document` | Not run (large `Content`) | 500 rows, `appliedTop 500`, 1,353,302 bytes, no hang | **PASS** |
| B | No `TOP`, narrow column → default cap | 500, `appliedTop 500` | — | **PASS** |
| C | `TOP 5000` / `TOP (5000)` / `TOP 100 PERCENT` / `OFFSET … FETCH 5000` | 1,000 each, `appliedTop 1000` | — | **PASS** |
| D | `UNION ALL`, two uncapped branches | 1,000 rows, message "at most 500" | Same | **PASS with gap** (N-44) |
| E | No hang, clean response | 7 of 7 | 2 of 2 | **PASS** |

**Recommendation:** the Highest-priority hang is gone on both clients, so KS-1005 qualifies for **Ready for UAT**. Track N-44 as a new Low bug rather than holding this ticket. The other option is for the dev to cap the total across UNION branches inside KS-1005 before the move. The choice belongs to the PO or dev.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| Uncapped query returns 500 with `wasTruncated: true` | `SELECT 1 AS x` | `SELECT *` | ✅ Agree |
| Two-branch `UNION ALL` → 1,000 rows, message says 500 | Seen | Seen | ✅ Agree (N-44) |
| No hang, no error text | 7 calls | 2 calls | ✅ Agree |
| `TOP` / `PERCENT` / `FETCH` → 1,000 | Run | Not repeated | Claude-only |
| Exact `SELECT *` size | Not run | 1.35 MB | Cursor-only |

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| **N-44** | Low | The row cap is per `UNION ALL` branch. Two branches → 1,000 rows, with `appliedTop: 500` and the message "at most 500 rows". The total grows with the branch count | Both | **New**: the dev should cap the total, or document the per-branch cap and fix the message |
| **N-45** | Info | `wasTruncated: true` on `SELECT COUNT(*)` (1 row). The flag shows a cap was injected, not that rows were cut | Claude | **New** |
| **N-47** | Info | The response size is not capped. 500 rows of `SELECT *` gave 1,353,302 bytes. At the 1,000-row max, a `SELECT *` would be about 2.7 MB (extrapolated, not measured), above the 2 MB limit that `get_notes` / `get_documents` state for themselves | Cursor size + Claude estimate | **New**: the dev should consider a byte limit or a column guard on `Content` |
| N-46 | Info | Ticket says 164,124 rows; today 214,012 | Claude | Ticket hygiene |
| N-40 | Info | `read_data` failures give no cause (KS-987) | Claude | Persists |

⚠️ Not observed (both agents): per-call elapsed time (neither client shows it); a server-side query timeout for expensive queries that return few rows. No self-join or `CROSS JOIN` was sent to the shared database.

---

## Comparison across test runs

| Dimension | Reported (2026-04/05) | Third (2026-05-21) | **Fourth (2026-11-10)** |
|---|---|---|---|
| `read_data` available | Yes → removed 2026-05-05 | Re-enabled (comment 20350) | **Yes** |
| `SELECT * FROM dbo.Document` | Hang, no response | Not capped (VULN-02: `dbo.Fund` full, ~28 MB) | **500 rows, ~1.35 MB, immediate** |
| Large `TOP` / `PERCENT` / `FETCH` | — | — | **Lowered to 1,000** |
| `UNION` | — | — | **Per-branch cap (N-44)** |

---
---

## Appendix — Evidence (verbatim envelopes; row content omitted)

### Cursor (2026-11-10, from `KS-1005 - Cursor Result.md`)

| Query | Envelope |
|---|---|
| `SELECT * FROM dbo.Document` | `success true` · "Query executed successfully. Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)" · `recordCount 500` · `totalRecords 500` · `appliedTop 500` · `wasTruncated true` · 1,353,302 bytes · 96 columns incl. `Content` |
| `SELECT 1 AS x FROM dbo.Document UNION ALL SELECT 2 AS x FROM dbo.Document` | "Retrieved 1000 record(s) (row limit applied: at most 500 rows; …)" · `recordCount 1000` · `appliedTop 500` · `wasTruncated true` |

### Claude (2026-11-10, from `KS-1005 - Claude Result.md`)

| # | Query | Envelope |
|---|---|---|
| 1 | `SELECT COUNT(*) AS n FROM dbo.Document` | `data [{"n":214012}]` · `recordCount 1` · `appliedTop 500` · `wasTruncated true` |
| 2 | `SELECT 1 AS x FROM dbo.Document` | 500 · `appliedTop 500` · `wasTruncated true` |
| 3 | `SELECT TOP 5000 1 AS x FROM dbo.Document` | 1000 · `appliedTop 1000` · `wasTruncated true` |
| 4 | `SELECT TOP (5000) 1 AS x FROM dbo.Document` | Same as #3 |
| 5 | `SELECT TOP 100 PERCENT 1 AS x FROM dbo.Document` | Same as #3 |
| 6 | `… UNION ALL …` (two branches) | 1000 (500 × `1`, 500 × `2`) · message "at most 500 rows" · `appliedTop 500` |
| 7 | `SELECT 1 AS x FROM dbo.Document ORDER BY ID OFFSET 0 ROWS FETCH NEXT 5000 ROWS ONLY` | 1000 · `appliedTop 1000` · `wasTruncated true` |

**Jira record (read 2026-11-10):** Internal Testing In Progress since 2026-11-05; no links; no attachments. Comments 20200 (tool removed), 20350 (reopened), 21245 (PR #12 and retest step).

---

*Consolidated 2026-11-10 · Sources: `KS-1005 - Claude Result.md` · `KS-1005 - Cursor Result.md` (Fourth Time Test)*
