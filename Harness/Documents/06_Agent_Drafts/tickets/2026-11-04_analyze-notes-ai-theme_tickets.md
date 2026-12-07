# Draft bug — `analyze_notes` tags theme `ai` on a note with no AI content (N-15)

| Field | Value |
|---|---|
| **Status** | **Filed 2026-11-04 as [KS-1230](https://gendvn.atlassian.net/browse/KS-1230)** (BA instruction "File it"). Parent KS-999; linked *Relates* to KS-980. Jira auto-assigned the project default assignee — BA to reassign. |
| **Project / parent** | KS · Epic [KS-999](https://gendvn.atlassian.net/browse/KS-999) |
| **Issue type** | Bug |
| **Relates to** | [KS-980](https://gendvn.atlassian.net/browse/KS-980) (§5.4) |
| **QA finding ref** | N-15 (QA finding reference, not a Jira key) |
| **Proposed assignee** | PO (also the dev for the Dynamo MCP server) |

---

## Ticket body (paste into Jira)

**Title:** `[MCP-Dynamo] Bug: analyze_notes tags theme "ai" on notes with no AI content`

### Summary

`analyze_notes` puts a 36 South note under the `ai` highlight bucket. The note has no AI content. Users reading the highlights would believe the manager discussed AI. Likely cause (unconfirmed): theme keywords are matched as substrings, so `ai` matches inside ordinary words such as "uncert**ai**nly" and "rem**ai**n".

### Reproduce

- **Endpoint:** `https://mcp.conceptia.com/dynamo/sse`
- **Server build:** not exposed by the server
- **Observed:** 2026-11-04 UTC, two calls, same result
- **Call:** `analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}`
- **Observed:** `"highlights":{"strategy":[...],"macro":[...],"performance":[...],"ai":["36 South2016Q4 — 2017-04-04"]}`
- **Expected:** `ai` bucket absent for this note. Its body discusses long-volatility strategy, swaptions and S&P 500 calls only.

### Acceptance

- [ ] A note is tagged with a theme only when the theme keyword appears as a **whole word** (or an agreed synonym list), not as a substring
- [ ] The repro call above returns no `ai` highlight for note `D947440D-4B5E-4316-BCFC-5A568971824A`
- [ ] `analyze_notes {"companyNames":["59 North Capital Management"],"limit":5}` still tags `ai` (those notes discuss an AI basket) and `defense` on the July 2025 note only

---

## Evidence

### Note under test

| Field | Value |
|---|---|
| ID | `D947440D-4B5E-4316-BCFC-5A568971824A` |
| Subject | 36 South2016Q4 |
| Date | 2017-04-04T00:00:00.000Z |
| Company / Fund | 36 South Capital Advisors · 36 South |
| Topics in body (paraphrased, not quoted) | investor redemptions and AUM; long-vol strategy under pressure from falling volatility; 2016 returns; receiver swaptions; buying S&P 500 calls and rolling short-dated puts |
| Words containing the letters `ai` | "uncertainly", "remain" |
| Words "AI", "artificial", "machine learning" | none |

### Repeatability

| Run | Agent | Result |
|---|---|---|
| 2026-11-04 #1 | Claude Code desktop (claude-opus-5-5), claude.ai Dynamo connector | `highlights.ai` = `["36 South2016Q4 — 2017-04-04"]` |
| 2026-11-04 #2 | Same | Same |
| — | Cursor (`mcp-remote --transport sse-only`) | **Not run** — single-agent finding so far |

### Related observation (N-14, separate PO question — not part of this bug)

For 59 North (`limit: 5`), 6 of 7 highlight buckets (`strategy`, `macro`, `risk`, `performance`, `ai`, `energy`) list all five notes; only `defense` lists one. Both agents observed this. Whether keyword buckets satisfy "summarize the key themes" (KS-980 Scenario 1) is a PO decision, asked on KS-980.

### Source reports

- `Dynamo Server/Test Result/Fourth Time Test/KS-980 - Claude Result.md`
- `Dynamo Server/Test Result/Fourth Time Test/KS-980 Result.md`
