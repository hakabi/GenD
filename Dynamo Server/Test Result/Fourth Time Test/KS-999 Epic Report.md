# KS-999 — Dynamo MCP Functional E2E Validation · Epic Report (Fourth Time Test)

| Field | Value |
|---|---|
| **Epic** | [KS-999](https://gendvn.atlassian.net/browse/KS-999) — Dynamo MCP — Functional E2E Validation |
| **Cycle** | Fourth Time Test · 2026-11-03 → 2026-11-04 (UTC) · live rechecks 2026-11-09 |
| **Server** | `https://mcp.conceptia.com/dynamo/sse` · build not exposed by the server |
| **Agents** | **A** Claude Code desktop (claude-opus-5-5, claude.ai connector) · **B** Cursor (`mcp-remote --transport sse-only`) · **C** Antigravity — **pending (QA)** |
| **Guide** | `dynamo-mcp-testing-guide_v1.5.md` |
| **Report status** | **Interim — refreshed 2026-11-09.** It will be updated when the Antigravity result is posted on KS-993. |

---

## Verdict

**The Dynamo MCP server is functionally sound on all 10 v1.5 tools. Both agents agree on every result, and no matrix cell fails.** This is the first cycle with zero failing cells: the two May security failures and the May LLM blocker are fixed and verified. Rechecks on 2026-11-09 (KS-980, KS-981, KS-983) found no change.

The epic **cannot close yet**. Four decisions sit with the PO, one with UAT, one bug is open, and the required Antigravity run (QA) has not happened.

| | Count |
|---|---|
| Child stories tested | 8 of 8 |
| Ready for UAT | 3 stories + 1 bug in the epic · 2 related bugs (KS-1000) |
| Waiting on a PO decision | 4 stories |
| Waiting on QA (Antigravity) | 1 story |
| Open bug | 1 (KS-1230) |
| Failing matrix cells | **0** (May: 1 F, 1 B) |

---

## Ticket status (2026-11-09)

| Ticket | Scope | Fourth Test result | Jira status | Assignee | Waiting for |
|---|---|---|---|---|---|
| [KS-977](https://gendvn.atlassian.net/browse/KS-977) | Auth / `get_funds` | PASS S1–S2 · **BLOCKED S3** (F-06) | In Progress | quan | **PO:** low-scope test identity, or descope S3 (comment 21292) |
| [KS-978](https://gendvn.atlassian.net/browse/KS-978) | Fund description | PASS S1–S3 · ratings S (removed) | **Ready for UAT** | BA | UAT |
| [KS-979](https://gendvn.atlassian.net/browse/KS-979) | Documents | PASS S1–S3 | **Ready for UAT** | BA | UAT |
| [KS-980](https://gendvn.atlassian.net/browse/KS-980) | Activity / notes / `analyze_notes` | PASS S1–S3 · N-14, N-15 open | In Progress | quan | **PO:** keyword buckets (N-14, comment 21305) · fix of KS-1230 |
| [KS-981](https://gendvn.atlassian.net/browse/KS-981) | `list_table` / `describe_table` / `read_data` | PASS S1–S3 · VULN-01/02 fixed | In Progress | quan | **PO / security:** allowlist review (N-18, comment 21306) |
| [KS-982](https://gendvn.atlassian.net/browse/KS-982) | `search_aloha_funds` | S (removed) — v1.5 criteria met | **Ready for UAT** | BA | UAT |
| [KS-983](https://gendvn.atlassian.net/browse/KS-983) | `llm_text_analysis` | **Unblocked** — PASS S1–S2, S3 "TBD" | In Progress | quan | **PO:** inferred risks on short text (N-24, comments 21311, 21392) |
| [KS-993](https://gendvn.atlassian.net/browse/KS-993) | Section 6 matrix | PARTIAL PASS, 0 F cells (A + B) | In Progress | QA | **QA:** Antigravity run (guide v2 attached, comment 21313) |
| [KS-1002](https://gendvn.atlassian.net/browse/KS-1002) | Bug — LLM default model | **Fixed** (default path) · OpenAI deferred | **Ready for UAT** | BA | UAT |
| [KS-1006](https://gendvn.atlassian.net/browse/KS-1006) | Bug — rating summary | — | VOID | — | Nothing |
| [KS-1230](https://gendvn.atlassian.net/browse/KS-1230) | Bug — `analyze_notes` wrong `ai` tag | Still reproduces 2026-11-09 | To Do | quan | Dev fix |

**Related bugs outside the epic** (parent KS-1000), verified through KS-981:

| Ticket | Result | Jira status |
|---|---|---|
| [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) VULN-01 join bypass | Not reproduced (recheck 2026-11-09: same) — block is silent (N-19) | **Ready for UAT** — UAT to accept or return (comment 21309) |
| [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) VULN-02 no row cap | Fixed — 500-row cap (recheck 2026-11-09: same) | **Ready for UAT** — vendor to confirm the cap covers `SELECT *` |

---

## Decisions needed

| # | Owner | Decision | Ticket | Recommendation |
|---|---|---|---|---|
| 1 | PO | Provide a test identity with < 5 funds, **or** descope tenant-isolation testing | KS-977 | **Provide it** — it also unblocks the Unauthorized-user cells on rows 5.2–5.5 |
| 2 | PO / security | Confirm token-cache, MSAL and licence tables, and fund account / EIN columns (`AccountNumber`, `EmployerIdentificationNumber(EIN)`, `GSPCustodyAccountNumber`, `GSPAccountNumber`, `GSPNon-USDAccountNumber`, `BNYMAccountID`), should be readable through `read_data` | KS-981 | **Remove them from the allowlist** unless there is a known need |
| 3 | PO | Are `analyze_notes` keyword buckets acceptable as "key themes"? | KS-980 | Decide together with the KS-1230 fix |
| 4 | PO | On very short text, is a disclaimed inferred-risk table acceptable? | KS-983 | Accept it **with a usage rule**: prompts must ask for "only risks the text supports". Same-text evidence in comment 21392 |
| 5 | UAT | Accept the silent empty result for VULN-01, or require `SECURITY_VALIDATION_FAILED` as the bug states | KS-1023 | Request the explicit error — callers cannot tell "blocked" from "empty" |

---

## What changed since the Third Test (May 2026)

| Area | May | Now |
|---|---|---|
| VULN-01 — `sys.tables` via join | ❌ Exploitable | ✅ 0 rows (silent) |
| VULN-02 — unbounded `read_data` | ❌ ~28 MB full table | ✅ 500-row cap, truncation flagged |
| `llm_text_analysis` default call | ❌ Anthropic 404 (retired model) | ✅ `anthropic:claude-sonnet-5-5` |
| Tool inventory | 10 tools | 10 tools — no drift (both transport paths) |
| Live data (59 North) | 979 funds · 151 docs · 41 activities · 19 notes | Same — stable for 5+ months |
| §6 matrix | Some applicable cells wrongly n/a | Corrected to guide v1.5 (N-27) |

---

## Gaps in coverage

| Gap | Impact | Plan |
|---|---|---|
| Antigravity not run | KS-993 "≥ 2 clients incl. Antigravity" not met | QA — guide v2 attached to KS-993 |
| Unauthorized user (F-06) | Tenant isolation unproven on rows 5.2–5.5 | Decision 1 |
| Network drop not re-run | — on every row; last P 2026-05-13 / 21 | Antigravity run (guide §6) |
| Large dataset | P only on 5.5c | Antigravity run (guide §5) |
| Destructive SQL not re-sent | Last blocked 2026-05-21 | Re-test only in a controlled window |
| `SELECT *` under the 500 cap | KS-1024 residual | Vendor confirmation |
| Prompt injection on LLM tools | Not run this cycle | Security epic KS-1000 |
| OpenAI provider | `Missing OPENAI_API_KEY` | Deferred per KS-1002 |

---

## Housekeeping (no decision needed)

- **Guide v1.5 §2.4:** add `--transport sse-only` to the `mcp-remote` config (N-05). Without it, Cursor hung on Connecting.
- **Section numbers:** KS-980 and KS-983 still cite pre-v1.5 numbers (N-23). Fixed on KS-982 only.
- **Third Test report errors:** wrong values in four May reports (N-07, N-08, N-12, N-13). Verdicts are unaffected; annotate the files.
- **Stale labels:** KS-977–KS-993 carry `Single_Manager_Report` and `addin`, which look copied from another workstream. KS-1230 has no `MCP` label.
- **KS-993:** superseded guide v1 (attachment 15734) is still attached next to v2 (15770); delete manually.

---

## Next steps

1. **QA** runs Antigravity on KS-993 with guide v2 and comments using its template.
2. **PO** answers decisions 1–4. **UAT** answers decision 5.
3. **Dev** fixes KS-1230.
4. This report is updated: Antigravity becomes Agent C, and the KS-993 verdict is proposed.

---
---

## Appendix A — Findings register (this cycle)

`F-nn` / `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Ticket | Severity | Finding | Status |
|---|---|---|---|---|
| F-01 | KS-977, 978, 979 | Low | `get_funds` has no fund GUID; use `get_fund_description` | By design |
| F-02 | KS-978, 979, 980 | Low | Not-found returns `success: true` + empty data (no 404) | Known API shape |
| F-03 | KS-980 | Medium | `analyze_notes` embeds full note bodies (5 notes ≈ 67 KB) | Persists; related to KS-1028 (not re-verified) |
| F-06 | KS-977, 979, 980, 981 | Medium | No low-scope test identity | PO decision 1 |
| N-05 | all | Info | `mcp-remote` 0.16.0 needs `--transport sse-only` | Guide update |
| N-07 | KS-977 | Info | Third Test Claude report fund table wrong | Annotate |
| N-08 | KS-978 | Low | Third Test report: 2026 Fund manager wrong (live: Phoenix Equity) | Annotate |
| N-09 | KS-979 | Low | `get_documents` `Size` mixes units; use `FileSize` | New |
| N-10 | KS-979 | Info | One `Documentdate` 4 h before `DateCreated` — possible local time labelled `Z` | Needs confirmation |
| N-11 | KS-979 | Info | Ticket carried only the v1.4 supplement | Fixed (scope note) |
| N-12 | KS-979 | Info | Third Test report: wrong First Test document ID | Annotate |
| N-13 | KS-980 | Low | Third Test scored S3 as "unauthorized user" instead of no-notes | Annotate |
| N-14 | KS-980 | Low | `analyze_notes` highlight buckets do not discriminate | PO decision 3 |
| N-15 | KS-980 | Medium | `analyze_notes` tags `ai` on a note with no AI content | **KS-1230** — reproduces 2026-11-09 |
| N-18 | KS-981 | Medium | Sensitive-sounding tables and columns on the allowlist (not read) | PO decision 2 |
| N-19 | KS-981, KS-1023 | Low | System tables return empty success, not a rejection | UAT decision 5 |
| N-20 | KS-981 | Info | `read_data` now returns `appliedTop` | Informational |
| N-21 | KS-981 | Info | Cursor report date error (14 May called "after" 21 May) | Noted |
| N-22 | KS-982 | Info | Aloha servers expose similarly named search tools — do not score against Dynamo | Noted |
| N-23 | KS-980, 982, 983 | Low | Ticket section numbers predate guide v1.5 | Partly fixed |
| N-24 | KS-983 | Low | Short text → disclaimed inferred-risk table; strict wording → none (same text, 2026-11-09) | PO decision 4 |
| N-25 | KS-983 | Info | `texts: [""]` reaches the LLM; scalar `""` is rejected | New |
| N-26 | KS-993 | Info | Cursor rollup cites KS-1002 as Development Complete; it is Ready for UAT | Noted |
| N-27 | KS-993 | Low | Earlier matrices and guide v1 marked applicable cells n/a | **Fixed** — `KS-993 Result.md` revised; guide v2 |

## Appendix B — Jira changes made this cycle

| Date | Ticket | Change | ID / result |
|---|---|---|---|
| 11-03/04 | KS-977 | Verdict comment, later edited to add the PO decision | 21292 (archive `2026-11-04_ks-977-comment-edit_tickets.md`) |
| 11-04 | KS-978 | Verdict · scope note · → Ready for UAT | 21303 · archive `2026-11-04_ks-978-close_tickets.md` |
| 11-04 | KS-979 | Verdict · scope note · → Ready for UAT | 21304 · archive `2026-11-04_ks-979-uat_tickets.md` |
| 11-04 | KS-980 | Verdict + N-14 PO question | 21305 |
| 11-04 | KS-1230 | **Created** (Bug, parent KS-999) · linked *relates to* KS-980 | Draft `2026-11-04_analyze-notes-ai-theme_tickets.md` |
| 11-04 | KS-981 | Verdict + N-18 question | 21306 |
| 11-04 | KS-1023 | Verification · UAT note · → Ready for UAT | 21307, 21309 |
| 11-04 | KS-1024 | Verification · → Ready for UAT | 21308 |
| 11-04 | KS-982 | Verdict · scope note · → Ready for UAT | 21310 · archive `2026-11-04_ks-982-uat_tickets.md` |
| 11-04 | KS-983 | Verdict + N-24 PO question | 21311 |
| 11-04 | KS-1002 | Verification · → Ready for UAT | 21312 |
| 11-04 | KS-993 | Antigravity guide v1 attached · matrix comment | 15734 · 21313 |
| 11-09 | KS-993 | Comment 21313 edited twice (corrected matrix; guide v2) · guide v2 attached · `KS-993 Result.md` attached | 15770 · archive `2026-11-09_ks-993-comment-edit_tickets.md` |
| 11-09 | KS-981 | `KS-981 Result.md` attached | 15771 |
| 11-09 | KS-980 | Comment 21305 edited: N-15 → KS-1230 | archive `2026-11-09_ks-980-comment-edit_tickets.md` |
| 11-09 | KS-983 | `KS-983 Result.md` attached · same-text N-24 evidence | 15772 · 21392 |
| 11-09 | KS-978, KS-982 | Consolidated result attached | see Jira |
| 11-09 | KS-981, KS-983 | Linked *relates to* KS-1023, KS-1024 / KS-1002 | — |
| 11-09 | KS-999 | Description added · this report attached · status comment | archive `2026-11-09_ks-999-epic-update_tickets.md` |

No ticket was closed, voided or deleted. Every write was made on the BA's instruction and read back.

## Appendix C — Files (`Dynamo Server/Test Result/Fourth Time Test/`)

| Ticket | Claude | Cursor | Consolidated |
|---|---|---|---|
| KS-977 | `KS-977 - Claude Result.md` | `KS-977 - Cursor Result.md` | `KS-977 Result.md` |
| KS-978 | `KS-978 - Claude Result.md` | `KS-978 - Cursor Result.md` | `KS-978 Result.md` |
| KS-979 | `KS-979 - Claude Result.md` | `KS-979 - Cursor Result.md` | `KS-979 Result.md` |
| KS-980 | `KS-980 - Claude Result.md` | `KS-980 - Cursor Result.md` | `KS-980 Result.md` |
| KS-981 | `KS-981 - Claude Result.md` | `KS-981 - Cursor Result.md` | `KS-981 Result.md` |
| KS-982 | `KS-982 - Claude Result.md` | `KS-982 - Cursor Result.md` | `KS-982 Result.md` |
| KS-983 | `KS-983 - Claude Result.md` | `KS-983 - Cursor Result.md` | `KS-983 Result.md` |
| KS-993 | — | `KS-993 - Cursor Result.md` | `KS-993 Result.md` · `KS-993 - Antigravity Test Guide v2.md` · *(pending)* `KS-993 - Antigravity Result.md` |
| KS-999 | — | — | **this file** |

---

*Prepared 2026-11-04 · refreshed 2026-11-09 · Claude Code desktop (claude-opus-5-5) · interim — update after the Antigravity run*
