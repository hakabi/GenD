# KS-996 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Define the ASV backlog: auth probing, fuzzing, PIJ / CHAIN replay, drift detection (Guide v1.5 §10)

| Field | Value |
|---|---|
| **Ticket** | [KS-996](https://gendvn.atlassian.net/browse/KS-996) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §10. v1.5 has **8** bullets; the KS-996 description lists 6, targets "13 tools", PIJ-01–05 and CHAIN-01–04 (N-60) |
| **Test run** | Fourth Time Test — Claude half. First assessment: this ticket has never been tested before |
| **Test date (UTC)** | 2026-11-11 |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Jira status at test time** | To Do (not changed) · no comments, no attachments, last updated 2026-05-11 |
| **Overall result** | **NOT MET — the deliverable does not exist.** There is no ASV backlog, checklist, owner, cadence, SLA, or automation ticket. Every §10 check has been run **manually**, point in time, in this cycle, and today's manual drift check passes |

---

## Verdict

**KS-996 delivers a backlog, and no backlog has been written.** I searched:
- the repo, for "ASV", "continuous validation" and "drift detection" outside the guides and test reports;
- CI and workflow files (none in the repo);
- Jira, for ASV, drift, fuzzing or regression tickets, or anything linking KS-996.

None of them holds a backlog item, a cadence, an owner or an SLA.

**The raw material is ready.** All eight §10 activities were run by hand during the Fourth Test, each with a reproducible call (table below). A backlog mostly turns these into scheduled, owned jobs. Today's manual drift check found exactly the 10 tools in guide §1.3, with no extras and none missing.

| Scenario | Result |
|---|---|
| 1 — Backlog approved: each §10 bullet has a prioritised item, target quarter and automation acceptance tests | **Not met.** No items exist |
| 2 — Manual-only: checklist with calendar cadence, plus a ticket to automate | **Not met.** Manual runs exist, but there is no checklist, cadence or automation ticket |
| 3 — CI integration: blocks or warns, 90-day retention, regression on fix merges | **Not assessable.** No pipeline is visible to QA; the server's CI belongs to the vendor (DynamoMCP repo, N-61) |

**Recommendation:** keep KS-996 **To Do** until an owner is named (KS-1001 decision 4). The fastest route is **Scenario 2**:
1. Turn the coverage table below into a manual ASV checklist with a cadence: per vendor deployment, plus weekly drift.
2. File one automation ticket with exit criteria.
3. Ask the dev whether the DynamoMCP repo has a CI pipeline that could host the probes (Scenario 3).

---

## §10 coverage map — what exists today

| # | §10 bullet (guide v1.5) | Manual run this cycle | Reusable probe | Backlog item | Cadence / owner |
|---|---|---|---|---|---|
| 1 | Authentication probing after each deployment | KS-984 AUTH-01 / 02 (2026-11-09) | `curl` without token → 401; invalid / `alg:none` bearer → 401 | **None** | **None** |
| 2 | Tool input fuzzing, all 10 tools | KS-985 INJ-01 – 08 (2026-11-09) | Injection, schema and boundary set per tool | **None** | **None** |
| 3 | VULN-01 regression | KS-981 / 984 / 985 | `SELECT TOP 5 T.name FROM Fund F, sys.tables T` → expect 0 rows | **None** | **None** |
| 4 | VULN-02 regression | KS-1005 (2026-11-10) | Unbounded `SELECT` → expect ≤ 500 rows, `wasTruncated: true`; plus the UNION case (KS-1237) | **None** | **None** |
| 5 | Prompt-injection simulation, PIJ-01 – 06 | KS-986 (2026-11-09) | 6 payloads through `llm_text_analysis` | **None** | **None** |
| 6 | Tool-chain replay, CHAIN-01 – 05 | KS-987 (2026-11-09) | Exfiltration prompt; schema chain; `dbo.User` / `dbo.Login` schema checks | **None** | **None** |
| 7 | Configuration drift: tools, schemas, endpoints, backend | Today: 10 of 10 tools, no extras (below) | Tool list vs §1.3; `/.well-known` metadata; 307 redirect | **None** | **None** |
| 8 | Remediation regression after each fix | KS-1005 / 1023 / 1024 / 1036 retests | Failed-case replay per fix ticket | **None** | **None** |

**Non-functional requirements from the ticket:** an SLA for running ASV after deploy (e.g. 24 h), failure escalation, and an owner per workstream. **None is defined.**

---

## Findings

`N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Status |
|---|---|---|---|
| **N-62** | Medium (process) | No ASV backlog, checklist, owner, cadence, SLA or automation ticket exists. Every §10 check today depends on a manual test cycle; the last gap between cycles was 5½ months (May → Nov) | **New.** PO: name an owner, then Scenario 2 first |
| **N-60** | Low (hygiene) | The KS-996 description lists 6 bullets, "all 13 tools", PIJ-01–05 and CHAIN-01–04. It also carries a v1.4 supplement that skips `read_data` and fuzzes 8 tools. Guide v1.5 §10 has 8 bullets (adds VULN-01 / 02 regression), 10 tools, PIJ-01–06, CHAIN-01–05 | **New.** Add a scope note |
| **N-61** | Info | Scenario 3 needs a deployment pipeline. None exists in this repo; the server code is in the vendor's DynamoMCP repo (PR #12, #15), which QA cannot see | **New.** Dev question |
| **N-59** | Low | Guide §12.2 still calls VULN-01 / 02 unfixed. A §10 regression job built from it would have the wrong expected result | Carried (KS-995) |

⚠️ Not observed: the vendor's CI; any monitoring or alerting on the MCP endpoint; schema-level drift (per-tool input schemas were not diffed against a baseline, because no baseline file exists).

---
---

## Appendix — Evidence

### Manual drift check (2026-11-11, claude.ai connector)

Tools exposed by the Dynamo connector in this session:
- `analyze_notes`
- `describe_table`
- `get_activity`
- `get_documents`
- `get_fund_description`
- `get_funds`
- `get_notes`
- `list_table`
- `llm_text_analysis`
- `read_data`

That is **10 tools**, matching guide v1.5 §1.3 one for one. None of the removed tools is present (`get_rating_summary`, `get_rating_details`, `search_aloha_funds`).

### Searches (2026-11-11)

| Where | Query | Result |
|---|---|---|
| Repo (`*.md`, `*.yml`, `*.yaml`, `*.json`) | `ASV`, `continuous validation`, `automated security validation`, `drift detection` | Only guides, test reports, epic reports and drafts. No backlog document |
| Repo CI | `.github/workflows/*`, `azure-pipelines*.yml`, `*.pipeline.yml` | None |
| Repo scripts | `*.yml`, `*.ps1`, `*.sh` mentioning `dynamo` | None |
| Jira (project KS) | summary ~ ASV / drift / fuzz* / continuous validation / regression, or text ~ KS-996 | KS-991 (enumeration), KS-996 itself, KS-1001, KS-1118 (Aloha UI, VOID). No ASV item |

### Jira record (read 2026-11-11)

KS-996: To Do; parent KS-1001; labels `KS`, `Single_Manager_Report`, `addin`; no comments, attachments or links; updated 2026-05-11.

---

## For the Cursor half

1. List the tools Cursor's `conceptia-dynamo` connection exposes and compare them with the 10 in guide §1.3 (an independent drift check). If Cursor shows the input schemas, save them as a redacted baseline JSON in `logs/2026-11-11/`.
2. If Cursor can see the DynamoMCP repo, check for CI workflow files, and for whether PR #12 / #15 added tests that could act as ASV regression. Report file paths only.
3. Confirm that no ASV backlog, checklist or schedule exists in Cursor's workspace or rules.

*2026-11-11 · Claude Code desktop (claude-opus-5-5) · Cursor half pending*
