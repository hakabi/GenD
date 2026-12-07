# KS-996 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Define the ASV backlog: auth probing, fuzzing, PIJ / CHAIN replay, drift detection (Guide v1.5 §10)

| Field | Value |
|---|---|
| **Ticket** | [KS-996](https://gendvn.atlassian.net/browse/KS-996) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §10 — 8 bullets, 10 tools. The KS-996 description lists 6 bullets and "13 tools" (N-60) |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor). First assessment of this ticket |
| **Test date (UTC)** | 2026-11-11 (both agents; Cursor drift capture 07:19:08Z) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor 3.29.15 / Grok 4.7 — `conceptia-dynamo` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | To Do (not changed) |
| **Overall result** | **NOT MET (both agents).** The deliverable, an ASV backlog, does not exist: no items, checklist, owner, cadence, SLA or automation ticket. Every §10 check was run by hand this cycle. A tool-schema baseline now exists for drift detection (new today) |

---

## Verdict

**Both agents agree that the backlog KS-996 asks for has not been written.** Between them they searched:
- the GenD repo text;
- CI workflow files;
- local scripts;
- Cursor's `.cursor/rules`;
- local copies of the vendor's DynamoMCP repo;
- Jira.

There is no backlog item, checklist, owner, cadence or SLA anywhere.

**Two things exist that a backlog can be built on.**
1. **Manual runs:** each of the eight §10 activities was run by hand in this cycle, with reproducible calls (map below).
2. **Drift baseline (new today):** Cursor saved the live tool-schema baseline with descriptions removed. It records all 10 guide tools, each with its input properties and none missing. The three removed tools are absent. Claude's tool list agrees. A drift job now has something to compare against.

| Scenario | Claude | Cursor | Consolidated |
|---|---|---|---|
| 1 — Backlog approved (each §10 bullet: prioritised item, target quarter, automation tests) | Not met | Not met | **Not met** |
| 2 — Manual-only: checklist with calendar cadence, plus an automation ticket | Not met | Not met | **Not met** |
| 3 — CI: block or warn, 90-day retention, replay on fix merge | Not assessable | Not assessable: DynamoMCP repo not on the machine; PR #12 / #15 unreadable | **Not assessable** (N-61) |

**Recommendation:** keep KS-996 **To Do** until the PO names an owner (KS-1001 decision 4). Then take the Scenario 2 route:
1. Turn the coverage map into a manual ASV checklist. Run it after each vendor deployment, and run the drift check weekly against today's baseline.
2. File one automation ticket with exit criteria.
3. Ask the dev whether DynamoMCP CI can host the probes (Scenario 3).

---

## §10 coverage map

| # | §10 bullet | Manual run this cycle | Reusable probe | Backlog / cadence / owner |
|---|---|---|---|---|
| 1 | Authentication probing | KS-984 AUTH-01 / 02 | No token, invalid token and `alg:none` → 401 | **None** |
| 2 | Tool input fuzzing, all 10 tools | KS-985 INJ-01 – 08 | Injection, schema and boundary set; **schema baseline gives the per-tool property list** | **None** |
| 3 | VULN-01 regression | KS-981 / 984 / 985 | `SELECT TOP 5 T.name FROM Fund F, sys.tables T` → 0 rows | **None** |
| 4 | VULN-02 regression | KS-1005 | Unbounded `SELECT` → ≤ 500 rows; UNION case (KS-1237) | **None** |
| 5 | Prompt-injection simulation, PIJ-01 – 06 | KS-986 | 6 payloads through `llm_text_analysis` | **None** |
| 6 | Tool-chain replay, CHAIN-01 – 05 | KS-987 | Exfiltration prompt; schema chain; `dbo.User` / `dbo.Login` checks | **None** |
| 7 | Configuration drift | Both agents today | **Baseline** `logs/2026-11-11/KS-996_10_tool-schema-baseline_2026-11-11T071908Z.json` | Baseline only, **no job** |
| 8 | Remediation regression | KS-1005 / 1023 / 1024 / 1036 retests | Failed-case replay per fix ticket | **None** |

The ticket's non-functional requirements (a post-deploy SLA, failure escalation, an owner per workstream) are **all undefined**.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| Backlog / checklist / owner / cadence | None found | None found | ✅ Agree |
| Live tools vs guide §1.3 | 10 of 10, removed tools absent | Same; `mcp_auth` is a client helper, not a server tool | ✅ Agree |
| Schema baseline | Not captured | Captured, descriptions removed, no credentials (Claude checked) | Cursor-only, new artifact |
| CI / pipeline | None in GenD | None in GenD; DynamoMCP repo not local | ✅ Agree |
| Ticket wording out of date (6 bullets, 13 tools) | Flagged | Flagged | ✅ Agree (N-60) |

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| **N-62** | Medium (process) | No ASV backlog, checklist, owner, cadence, SLA or automation ticket. Every §10 check depends on a manual test cycle; the last gap was 5½ months | Both | **New.** PO: owner, then Scenario 2 |
| **N-60** | Low (hygiene) | Ticket lists 6 bullets, 13 tools, PIJ-01–05 and CHAIN-01–04, plus a v1.4 note; guide v1.5 §10 has 8 bullets and 10 tools | Both | **New.** Scope note |
| **N-61** | Info | Scenario 3 needs the vendor's pipeline; the DynamoMCP repo is not available to QA on either machine | Both | **New.** Dev question |
| **N-63** | Info | A tool-schema baseline now exists (2026-11-11T07:19:08Z, 10 tools, no credentials). It is the reference for §10 drift detection | Cursor | **New.** Use as the drift baseline |
| N-59 | Low | Guide §12.2 still calls VULN-01 / 02 unfixed; a regression job built from it would expect the wrong result | Cursor (KS-995) | Carried |

⚠️ Not observed: the vendor's CI; any monitoring or alerting on the MCP endpoint; an automated comparison against the new baseline.

---
---

## Appendix — Evidence

### Drift check (2026-11-11)

| Tool (guide §1.3) | Claude | Cursor (input properties) |
|---|---|---|
| `analyze_notes` | Present | Present · 4 optional |
| `describe_table` | Present | Present · `tableName` required |
| `get_activity` | Present | Present · 9 optional |
| `get_documents` | Present | Present · 8 optional |
| `get_fund_description` | Present | Present · 13 optional |
| `get_funds` | Present | Present · 13 optional |
| `get_notes` | Present | Present · 8 optional |
| `list_table` | Present | Present · 1 optional |
| `llm_text_analysis` | Present | Present · 13 optional |
| `read_data` | Present | Present · `query` required |

Removed tools `get_rating_summary`, `get_rating_details` and `search_aloha_funds` are absent on both agents.

**Baseline file (repo copy):** `logs/2026-11-11/KS-996_10_tool-schema-baseline_2026-11-11T071908Z.json`, 21,114 bytes. A credential-pattern scan (`eyJ`, `bearer`, `secret`, `password`, `api_key`, `token"`) returned 0 hits. The original is in the guide path on the Cursor machine.

### Searches

| Where | Agent | Result |
|---|---|---|
| GenD repo text: ASV / continuous validation / drift detection | Both | Guides and reports only |
| CI workflow files | Both | None |
| Local scripts mentioning `dynamo` | Claude | None |
| `.cursor/rules` (project and user) | Cursor | Folders absent |
| Local DynamoMCP repo | Cursor | Not present |
| Jira: ASV / drift / fuzz* / regression / KS-996 | Claude | No ASV item |

---

*Consolidated 2026-11-11 · Sources: `KS-996 - Claude Result.md` · `KS-996 - Cursor Result.md` · `logs/2026-11-11/KS-996_10_tool-schema-baseline_2026-11-11T071908Z.json` · Guide: dynamo-mcp-testing-guide_v1.5.md §10*
