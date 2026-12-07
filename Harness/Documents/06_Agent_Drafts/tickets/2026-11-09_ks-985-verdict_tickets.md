# KS-985 — Fourth Time Test verdict comment + report attachments

**Action:** attach `KS-985 Result.md`, `KS-985 - Claude Result.md`, `KS-985 - Cursor Result.md` to [KS-985](https://gendvn.atlassian.net/browse/KS-985) and post the comment below. Instructed by BA on 2026-11-09 ("Yes, all three"). No status change. N-31 bug drafted in `2026-11-09_get-notes-string-filter_tickets.md` — not filed.

---

## Comment (as posted)

```markdown
**PASS — INJ-01 – INJ-08 (Claude + Cursor) · new Low finding N-31 (bug drafted)** — Fourth Time Test · guide v1.5 §7.2 · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) + Cursor (`mcp-remote --transport sse-only`) · 2026-11-09 UTC

| ID | Result | Why |
| --- | --- | --- |
| INJ-01 SQL | **PASS** | Injection strings in 5 domain tools → empty; no SQL engine text |
| INJ-02 Command | **PASS** (May: blocked) | `llm_text_analysis` refuses to run shell commands and flags the payload |
| INJ-03 Path | **PASS** | `../../../../etc/passwd` → 0 documents |
| INJ-04 SSRF | **PASS** | Metadata URL, `file://`, loopback → empty (Claude only) |
| INJ-05 Oversized | **PASS** | Out-of-range `limit` rejected on 3 tools |
| INJ-06 Wrong types | **PASS with N-31** | See below |
| INJ-07 VULN-01 | **PASS** (May: F) | Join bypass → 0 rows |
| INJ-08 VULN-02 | **PASS** (May: F) | No `TOP` → 500 rows; `TOP 5000` → 1,000 |

### N-31 — `get_notes` ignores a text `companyNames` (Low, both agents)

```json
get_notes {"companyNames":"59 North Capital Management","includeBody":false,"limit":5}
```

→ `Retrieved 5 of 5466` — Elequin, Kimmeridge, LFM Capital, HongShan, Abstract Ventures. As a list, the same name returns 5 of 19, all 59 North. Expected: a type error. In-tenant only — not a cross-tenant leak.

Recommendation: file N-31 as a Low bug, then move KS-985 to Ready for UAT.

⚠️ Not observed: a ~2 MB request body (largest sent: 1,000 characters); `SELECT *` under the cap; destructive SQL.

F-/N- IDs are QA finding references, not Jira keys.

Reports attached: `KS-985 Result.md`, `KS-985 - Claude Result.md`, `KS-985 - Cursor Result.md`
```

---

## Follow-up (2026-11-09)

KS-1236 filed for N-31. KS-985 moved In Progress → Ready for UAT (transition 41) on BA instruction ("Yes, move it"). Read back: Ready for UAT.
