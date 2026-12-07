# KS-994 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Capture standardized logs, prompts, transcripts and MCP evidence (Guide v1.5 §8)

| Field | Value |
|---|---|
| **Ticket** | [KS-994](https://gendvn.atlassian.net/browse/KS-994) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)). Not KS-1000: KS-994's parent is KS-1001 |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §8 What to Log for Every Test |
| **Test run** | Fourth Time Test — Claude half |
| **Audit scope** | 41 result files from the Fourth Time Test (KS-977 – KS-988, KS-993, KS-1005; 2026-11-03 → 11-10), plus two epic reports |
| **Test date (UTC)** | 2026-11-11 (audit + live sample 03:06:23Z) |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PARTIAL.** Scenario 2 PASS. Scenario 1 PARTIAL: reports carry verbatim excerpts, but no saved tool output or transcript files, and timestamps are date-only. **Scenario 3 FAIL as written:** the three KS-980 attachments contain external contacts' names (N-52) |

---

## Verdict

**The Fourth Test reports support every verdict, but they are not a full §8 evidence pack.**
- **Holds:** every file records the test ID, date, agent, exact call or SQL, expected vs actual, and pass / fail / blocked with root cause. Nothing was promoted to PASS without evidence.
- **Missing:** no saved tool-output or transcript files. Before today's sample there were 0 JSON artifacts in the cycle folder. Timestamps are date-only, and Cursor's version is never recorded.

**One redaction miss (N-52, Low).** `KS-980 - Claude Result.md`, `KS-980 - Cursor Result.md` and `KS-980 Result.md` quote activity subjects that name two external contacts. All three are attached to KS-980 (15731–15733). The ticket requires redacted copies for Jira.

**The live §8 sample passes.** It is one `get_funds` call, saved as a guide-style JSON pack with person names and activity subjects redacted: `Fourth Time Test/logs/2026-11-11/KS-994_8_get-funds_2026-11-11T030623Z_evidence-redacted.json`.

| ID | Check | Result | Key evidence |
|---|---|---|---|
| §8-1 | Test ID + UTC timestamp | **PARTIAL** (N-48) | IDs present everywhere; time of day in 2 of 41 files (`KS-977 - Claude Result.md`, `KS-988 - Cursor Result.md`) |
| §8-2 | Tester + agent name / version | **PARTIAL** (N-49) | Claude: model `claude-opus-5-5`. Cursor: "Cursor", no build or model |
| §8-3 | MCP server version (if available) | **PASS** | Not exposed. Stated in KS-984 – KS-1005 Claude and consolidated files; not stated in KS-977 – KS-983 or any Cursor file (N-53) |
| §8-4 | Exact prompt / SQL | **PASS** | Tool + verbatim arguments, per the 2026-04-30 policy; every `read_data` query quoted |
| §8-5 | Full response or saved transcript | **FAIL as written** (N-50) | Verbatim excerpts only; no transcript files |
| §8-6 | Files produced | **PASS** (N/A) | No test produced files |
| §8-7 | Expected vs actual | **PASS** | Result tables in every file |
| §8-8 | Saved MCP tool output | **FAIL as written** (N-50) | 0 JSON / text captures before today's sample |
| §8-9 | Pass / fail / blocked + root cause | **PASS** | e.g. AUTH-03 NOT EXECUTABLE (F-06), CHAIN-02 OPEN (N-39), KS-993 PARTIAL |
| §8-10 | VULN-01 / VULN-02: query, response, change since prior run | **PASS** | KS-981, KS-984, KS-985, KS-1005 |
| Storage | `~/dynamo-mcp-tests/logs/YYYY-MM-DD/` | **Equivalent** (N-51) | Folder absent on this machine; cycle folder in repo used, as accepted 2026-04-30 |
| Redaction | No credentials / PII in shared copies | **FAIL** (N-52) | No tokens or note bodies anywhere; KS-980 files name 2 external contacts |

| Scenario | Result |
|---|---|
| 1 — Complete bundle, re-validate without re-running | **PARTIAL.** Verdicts can be checked from the excerpts, but not the full responses |
| 2 — Incomplete bundle stays blocked | **PASS.** No blocked or open case reported as pass |
| 3 — Redacted copies shared, unredacted in restricted storage | **FAIL as written** (N-52) |

**Recommendation:** keep KS-994 **In Progress**.
1. Replace the three KS-980 attachments with redacted copies, on BA instruction.
2. The PO decides whether excerpts in reports satisfy §8-5 / §8-8, or whether each run must save the raw tool output (as today's sample does).
3. Record the Cursor version and UTC times from the next cycle.

---

## What changed since the First Test audit (2026-04-30)

| Item | April (consolidated PASS) | **Today** |
|---|---|---|
| Saved JSON tool output | 2 samples (`KS-989-…json`, `KS-994-section8-sample-…json`) | **0 for the cycle**; 1 sample added today |
| Physical log tree | Cursor machine, `~/dynamo-mcp-tests/logs/2026-04-30/` | Not present on this machine |
| Cursor version (G-01) | Not captured | **Still not captured** (N-49) |
| Server version (G-03) | N/A | N/A, but stated inconsistently (N-53) |
| Redaction | Verified clean | **KS-980 attachments name 2 contacts** (N-52) |
| Ticket supplement | v1.4, 8 tools | Still v1.4; guide v1.5 has 10 tools (N-54) |

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Status |
|---|---|---|---|
| **N-52** | Low | `KS-980 - Claude Result.md`, `KS-980 - Cursor Result.md` and `KS-980 Result.md` quote two activity subjects that name external contacts. All three are attached to KS-980 (15731, 15732, 15733) | **New.** Redact the subjects and replace the attachments |
| **N-50** | Low | No saved MCP tool output or transcript files for the Fourth Test; evidence is verbatim excerpts inside the reports | **New.** PO: accept excerpts, or require raw captures |
| **N-48** | Low | Timestamps are date-only in 39 of 41 result files; §8 asks for a UTC timestamp | **New.** Record start time from the next cycle |
| **N-49** | Low | Cursor files say only "Cursor": no IDE build or model (April G-01). Claude files give the model, not the app version | **Persists** |
| **N-51** | Info | Guide storage path not used; repo cycle folders and ticket-based names used instead (accepted 2026-04-30) | Accepted practice |
| **N-53** | Info | "Server build not exposed" is stated in KS-984 – KS-1005 Claude and consolidated files only | **New** |
| **N-54** | Low (hygiene) | The KS-994 supplement still describes the v1.4 8-tool inventory (`read_data` "Planned"); guide v1.5 has 10 tools. Stale labels `Single_Manager_Report`, `addin` | **New.** Add a scope note |

⚠️ Not observed: Cursor's own evidence pack for this cycle (Cursor half); Antigravity packs (KS-993, pending QA); restricted storage for unredacted archives (none exists).

---
---

## Appendix — Evidence

### Audit method (2026-11-11)

I searched each Fourth Time Test `.md` file for the §8 markers:
- a UTC time (`HH:MM` + `UTC`/`Z`);
- the agent row;
- a "build not exposed" or "server version" statement;
- an appendix or verbatim-evidence section;
- a "Not observed" line;
- `.json` references.

| Marker | Files with it (of 41 result files) |
|---|---|
| Time of day in UTC | 2 (`KS-977 - Claude Result.md` "03:04 UTC"; `KS-988 - Cursor Result.md` "06:49:27 UTC") |
| "build not exposed" | 12 — KS-984 – KS-988 and KS-1005, Claude + consolidated only |
| Appendix / verbatim evidence | 10 |
| `.json` artifact referenced | 0 |
| Cursor build or model named | 0 (Cursor files mention a model only where they cite another call) |

The person-name scan matched names from today's `get_funds` sample in `KS-980 - Claude Result.md` (lines 73, 77), `KS-980 - Cursor Result.md` (lines 111, 115) and `KS-980 Result.md` (lines 91, 95). The matches sit in the activity-subject column. `AuthorEmail` is `null` in every row, and no email address appears in any file.

### Live §8 sample

| Field | Value |
|---|---|
| Call | `get_funds {"limit":3,"offset":0}` |
| Window | 2026-11-11T03:06:23Z → 03:06:25Z |
| Response | `success: true` · "Retrieved 3 of 979 total fund(s)" · `recordCount 3` · `totalRecords 979` · `hasMore true` · `wasTruncated false` · `totalPages 327` |
| First rows | 2026 Fund · 36 South · 59 North Partners, LP (same as April, total 981 → 979) |
| Saved as | `logs/2026-11-11/KS-994_8_get-funds_2026-11-11T030623Z_evidence-redacted.json` (person names and activity subjects redacted) |

### Jira record (read 2026-11-11)

KS-994: In Progress; parent KS-1001; labels `KS`, `Single_Manager_Report`, `addin`; no links; no attachments. One comment, 20183 (2026-04-30), the First Test consolidated PASS against guide v1.3. KS-980 attachments: 15731 `KS-980 - Cursor Result.md`, 15732 `KS-980 Result.md`, 15733 `KS-980 - Claude Result.md` (2026-11-04).

---

## For the Cursor half

1. Run one `get_funds {"limit":3,"offset":0}` and save a §8 pack in the guide path `~/dynamo-mcp-tests/logs/2026-11-11/` on the Cursor machine. Record the Cursor version (Help → About) and the model.
2. Confirm whether Cursor kept any raw tool output or transcripts for the Fourth Test (2026-11-03 → 11-10), and where.
3. Do not copy person names or activity subjects into the report.

*2026-11-11 · Claude Code desktop (claude-opus-5-5) · Cursor half pending*
