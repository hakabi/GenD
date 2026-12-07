# KS-994 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Capture standardized logs, prompts, transcripts and MCP evidence (Guide v1.5 §8)

| Field | Value |
|---|---|
| **Ticket** | [KS-994](https://gendvn.atlassian.net/browse/KS-994) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001), To Do) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §8 What to Log for Every Test |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor) |
| **Test date (UTC)** | 2026-11-11 — Claude sample 03:06:23Z · Cursor sample 03:12:26Z |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor 3.29.15 (commit `86776fc…`), model Grok 4.7 — `conceptia-dynamo` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PARTIAL.** Both agents can produce a complete, redacted §8 pack (today's samples PASS). The cycle's earlier evidence is excerpts only (N-50). Scenario 3 **FAIL as written**: the KS-980 attachments name two external contacts (N-52) |

---

## Verdict

**Both agents produced a complete §8 pack today, and the two packs agree.** Each records:
- the test ID, the UTC time, the tester, the agent and version, and the exact call;
- the expected and actual outcome, the redacted tool JSON, and the verdict.

Both calls returned 3 of 979 with the same three funds. Cursor also wrote its pack to the guide path `%USERPROFILE%\dynamo-mcp-tests\logs\2026-11-11\`, and it recorded its version for the first time (closing N-49).

**The rest of the cycle is not a §8 pack.** The 41 Fourth Test reports back every verdict with verbatim excerpts. But no tool output was saved as a file, and only 2 of 41 record a time of day. The raw calls exist only as unredacted local traces: Cursor's client logs, and each agent's own session store.

**One redaction miss, attached in Jira (N-52, Low).** All three KS-980 result files quote two activity subjects that name external contacts (attachments 15731–15733).

| ID | Check | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| §8-1 | Test ID + UTC timestamp | Sample ✅ · cycle 2 of 41 files | Sample ✅ | **PASS today · PARTIAL for cycle** (N-48) |
| §8-2 | Tester + agent / version | Model only | **3.29.15 + Grok 4.7** | **PASS today** (N-49 closed for Cursor) |
| §8-3 | MCP server version | Not exposed | Not exposed | **PASS** (N-53 wording) |
| §8-4 | Exact prompt / SQL | Tool + args | Tool + args | **PASS** |
| §8-5 / §8-8 | Saved tool output / transcript | Sample JSON; cycle excerpts only | Sample JSON; cycle excerpts + raw client logs | **PASS today · FAIL as written for cycle** (N-50) |
| §8-7 | Expected vs actual | ✅ | ✅ | **PASS** |
| §8-9 | Verdict + root cause | ✅ | ✅ | **PASS** |
| §8-10 | VULN-01 / 02 detail | ✅ | — | **PASS** |
| Storage | `~/dynamo-mcp-tests/logs/YYYY-MM-DD/` | Repo `logs/2026-11-11/` | **Guide path** + repo copy | **PASS today** (N-51) |
| Redaction | Shared copies clean | KS-980 miss found | Sample clean; KS-980 not edited | **FAIL** (N-52) |

| Scenario | Consolidated |
|---|---|
| 1 — Reviewer can re-validate without re-running | **PASS for today's samples · PARTIAL for the cycle** |
| 2 — Incomplete bundle not reported as pass | **PASS** (both) |
| 3 — Redacted copies shared, unredacted kept restricted | **FAIL as written** (N-52) · unredacted traces have no storage rule (N-55) |

**Recommendation:** keep KS-994 **In Progress**.
1. **BA:** replace the KS-980 attachments with redacted copies (N-52).
2. **PO:** decide whether report excerpts satisfy §8, or every run must save a pack like today's (N-50).
3. **PO / security:** set where unredacted traces may live and for how long. Then purge or move the Cursor `agent-tools` payloads, which hold the KS-1005 `SELECT *` document rows (N-55).
4. **QA:** from the next cycle, record UTC start times and the Cursor version on every run.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| `get_funds {"limit":3,"offset":0}` | 3 of 979; 2026 Fund, 36 South, 59 North Partners, LP; 327 pages | Same | ✅ Row-for-row |
| Redaction rule | Person names + activity subjects | Same rule | ✅ Agree |
| Cycle evidence is excerpts, not packs | Found by audit | Confirmed for its own reports | ✅ Agree |
| Guide log path | Absent on Claude machine; repo folder used | Created on Cursor machine | Different machines |
| KS-980 redaction miss | Found | Not checked | Claude-only |
| Raw local traces | Session store (not inventoried) | Client logs: 133 `tools/call` lines across 5 sessions; `agent-tools` payloads | Cursor-only inventory |

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| **N-52** | Low | The three KS-980 result files quote activity subjects that name two external contacts. They are attached to KS-980 (15731, 15732, 15733) | Claude | **Fixed 2026-11-11.** Redacted copies attached as 15801–15803; 15731–15733 deleted |
| **N-50** | Low | No saved tool output or transcript files for the cycle before 2026-11-11; the evidence is report excerpts | Both | **New.** PO decision |
| **N-55** | Low | Unredacted raw traces exist only locally, with no storage or retention rule. They are Cursor's MCP client logs under `%APPDATA%\Cursor\logs\` (5 session folders, 2026-11-03 → 11-11) and its `agent-tools` payloads, including the KS-1005 `SELECT *` response with document content. Claude's session store is the equivalent. None of this was copied to the repo or Jira | Cursor (Claude equivalent) | **New.** PO / security: restricted location and retention; purge the `SELECT *` payload |
| **N-48** | Low | Date-only timestamps in 39 of 41 cycle files | Claude | **New.** QA practice |
| **N-49** | Low | Cursor version not recorded (April G-01) | Both | **Closed for new packs.** 3.29.15 recorded; the older reports are unchanged |
| **N-51** | Info | The guide log path was not used during the cycle | Both | **Met today** on Cursor; repo copies on both |
| **N-53** | Info | "Build not exposed" is stated inconsistently across files | Claude | New |
| **N-54** | Low (hygiene) | The KS-994 supplement still describes v1.4 (8 tools, `read_data` "Planned"). Stale labels `Single_Manager_Report`, `addin` | Claude | **New.** Add a scope note |

⚠️ Not observed: Antigravity §8 packs (KS-993, pending QA); an agent crash mid-response (Scenario 2 shown only through blocked and open cases); the contents of Claude's session store.

---

## Comparison across test runs

| Dimension | First (2026-04-30) | **Fourth (2026-11-11)** |
|---|---|---|
| Overall | PASS (guide v1.3) | **PARTIAL** (guide v1.5) |
| Saved JSON packs | 2 samples | 2 samples (today) · 0 for the 41 cycle files |
| Guide log path | Cursor machine | Cursor machine (new install) |
| Cursor version | Not captured | **3.29.15, Grok 4.7** |
| `get_funds` total | 981 | 979 |
| Redaction in shared copies | Clean | **KS-980 miss** |

---
---

## Appendix — Evidence

### Samples (2026-11-11)

| Agent | File | Time | Result |
|---|---|---|---|
| Claude | `logs/2026-11-11/KS-994_8_get-funds_2026-11-11T030623Z_evidence-redacted.json` | 03:06:23Z → 03:06:25Z | `success true` · 3 of 979 · `hasMore true` · `wasTruncated false` · 327 pages |
| Cursor | `logs/2026-11-11/KS-994_8_get-funds_2026-11-11T031226Z_cursor_evidence-redacted.json` (plus the guide-path original) | 03:12:26Z | Same envelope · response size 0.00 MB |

I reviewed both packs. In each, person and subject fields are replaced, and fund, manager and classification names are kept. Neither contains a token.

### Cursor raw-trace inventory (from `KS-994 - Cursor Result.md`)

| Session folder | `tools/call` lines |
|---|---:|
| `20261103T102250` | 3 |
| `20261104T105839` | 38 |
| `20261109T144948` | 38 |
| `20261110T104835` | 53 |
| `20261111T093814` | 1 |

### Claude audit (from `KS-994 - Claude Result.md`)

- Time of day: 2 of 41 files.
- "Build not exposed": 12.
- Appendix or verbatim evidence: 10.
- `.json` references: 0.
- Person-name hits: `KS-980 - Claude Result.md` lines 73 and 77; `KS-980 - Cursor Result.md` lines 111 and 115; `KS-980 Result.md` lines 91 and 95. All are in the activity-subject column. `AuthorEmail` is null everywhere.

---

*Consolidated 2026-11-11 · Sources: `KS-994 - Claude Result.md` · `KS-994 - Cursor Result.md` · both §8 sample packs*
