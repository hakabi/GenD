# Draft bug — `read_data` row cap applies per `UNION` branch, not to the whole result (N-44)

| Field | Value |
|---|---|
| **Status** | **Filed 2026-11-10 as [KS-1237](https://gendvn.atlassian.net/browse/KS-1237)** on the BA's instruction ("File it"). Read back: parent KS-1000; Bug; Low; label `MCP`; assigned to quan; To Do. *Relates* links 10511 (KS-1005) and 10512 (KS-1024). The Acceptance checkboxes are stored as escaped `[ ]` list items and display as plain bullets. |
| **Project / parent** | KS · Epic [KS-1000](https://gendvn.atlassian.net/browse/KS-1000) |
| **Issue type** | Bug · Priority Low |
| **Relates to** | [KS-1005](https://gendvn.atlassian.net/browse/KS-1005) (DoS fix, PR #12) · [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) (VULN-02 row cap) |
| **QA finding ref** | N-44 (QA finding reference, not a Jira key) |
| **Proposed assignee** | quan (PO / Dynamo MCP dev) |
| **Proposed label** | `MCP` |

---

## Ticket body (paste into Jira)

**Title:** `[MCP-Dynamo] Bug: read_data row cap applies per UNION branch, so total rows exceed the stated limit`

### Summary

PR #12 (KS-1005) adds a row limit to every `read_data` query: 500 by default and 1,000 at most. The limit is added to **each `UNION` branch separately**, so the full result is not capped. Two uncapped branches return 1,000 rows, while the response still says "at most 500 rows" and `appliedTop: 500`. Each further branch adds another 500, so one call's row count is bounded only by query length. Nothing hangs, but the "at most N rows" contract that callers and agents rely on does not hold.

### Reproduce

- **Endpoint:** `https://mcp.conceptia.com/dynamo/sse`
- **Server build:** not exposed by the server
- **Observed:** 2026-11-10 UTC on Claude Code desktop (claude.ai connector) and on Cursor (`mcp-remote --transport sse-only`), with the same result on both

```json
read_data {"query":"SELECT 1 AS x FROM dbo.Document UNION ALL SELECT 2 AS x FROM dbo.Document"}
```

→ `success: true`, `"Retrieved 1000 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)"`, `recordCount: 1000`, `appliedTop: 500`, `wasTruncated: true`. Rows: 500 × `{"x":1}`, then 500 × `{"x":2}`.

Control: `SELECT 1 AS x FROM dbo.Document` (one branch) → 500 rows, `appliedTop: 500` (correct).

**Expected:** the total result is capped at the default (500) or the maximum (1,000), whatever the branch count, and `recordCount` agrees with the message.

### Acceptance

- [ ] The two-branch query above returns at most 500 rows, with `appliedTop: 500`.
- [ ] A query whose branches each ask for `TOP 1000` returns at most 1,000 rows in total.
- [ ] The message's "at most N rows" equals the real upper bound on `recordCount`.
- [ ] Single-branch queries are unchanged: no `TOP` → 500; `TOP 5000` / `TOP (5000)` / `TOP 100 PERCENT` / `OFFSET … FETCH 5000` → 1,000.

---

## Evidence

| Run | Agent | Two-branch `UNION ALL` | Single-branch control |
|---|---|---|---|
| 2026-11-10 | Claude Code desktop (claude-opus-5-5) | 1,000 rows · message "at most 500" · `appliedTop 500` | 500 rows · `appliedTop 500` |
| 2026-11-10 | Cursor | 1,000 rows · message "at most 500" · `appliedTop 500` | — (Claude only) |

Row content was a constant (`1 AS x`, `2 AS x`), and no document data was read.

**Deliberately not checked:**
- More than two branches. The linear growth is inferred from the per-branch behaviour, not measured.
- `UNION` (without `ALL`), `INTERSECT` and `EXCEPT`.
- Subqueries and derived tables.

These are left for the dev to cover in the fix.

**Related, not part of this bug:**
- N-37: `wasTruncated: true` on a one-row `COUNT(*)`.
- N-47: there is no response byte limit.

Both are listed in the KS-1000 epic report.

### Source reports

- `Dynamo Server/Test Result/Fourth Time Test/KS-1005 Result.md`
- `Dynamo Server/Test Result/Fourth Time Test/KS-1005 - Claude Result.md`
- `Dynamo Server/Test Result/Fourth Time Test/KS-1005 - Cursor Result.md`
