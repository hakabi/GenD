# KS-1005 — Fourth Time Test verdict comment and report attachments

**Status: POSTED** (instructed by BA 2026-11-10: "Yes, post and attach").

## Posted (read back 2026-11-10)

- Comment **21400** posted; the returned body matches the draft.
- Attachments: 15792 `KS-1005 Result.md`, 15793 `KS-1005 - Claude Result.md`, 15794 `KS-1005 - Cursor Result.md`.
- Status read back: **Internal Testing In Progress** (unchanged).

## Follow-up (2026-11-10)

KS-1005 moved from Internal Testing In Progress to **Ready for UAT** (transition 41) on the BA's instruction ("Yes, move it"), and the read-back confirms Ready for UAT. N-44 has not been filed yet.

Proposed actions:
1. Post the verdict comment below.
2. Attach `KS-1005 Result.md`, `KS-1005 - Claude Result.md` and `KS-1005 - Cursor Result.md`.

No status change unless the BA instructs it. Recommended next status: Ready for UAT (transition 41), with N-44 tracked separately.

---

## Comment (draft)

~~~markdown
**PASS — hang fixed on both clients · one Low gap (N-44) · no critical finding** — Fourth Time Test · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) + Cursor (`mcp-remote --transport sse-only`) · 2026-11-10 UTC

| Check | Result | Evidence |
| --- | --- | --- |
| Ticket repro `SELECT * FROM dbo.Document` | **PASS** | 500 rows, `appliedTop: 500`, `wasTruncated: true`, ~1.35 MB, no hang (Cursor) |
| No `TOP` → 500 | **PASS** | `SELECT 1 AS x FROM dbo.Document` → 500 (Claude) |
| `TOP 5000`, `TOP (5000)`, `TOP 100 PERCENT`, `OFFSET … FETCH 5000` → 1000 | **PASS** | 1,000 each, `appliedTop: 1000` (Claude) |
| `UNION ALL`, 2 branches | **PASS with gap** | 1,000 rows; message says "at most 500 rows" (both) |

N-44 (Low): the cap is per `UNION` branch, so the total grows by 500 per branch. Dev: cap the total, or document it and fix the message.

N-45 / N-47 (Info): `wasTruncated: true` on a 1-row `COUNT(*)`; no byte limit — 1,000 rows of `SELECT *` would be ~2.7 MB (extrapolated).

⚠️ Not observed: per-call elapsed time; a query timeout for costly low-row queries (no join on `dbo.Document` was sent).

Table is now 214,012 rows (ticket: 164,124).

Recommendation: Ready for UAT; track N-44 as a separate Low bug.

F-/N- IDs are QA finding references, not Jira keys.

Reports attached: `KS-1005 Result.md`, `KS-1005 - Claude Result.md`, `KS-1005 - Cursor Result.md`
~~~
