# KS-996 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — ASV backlog (guide v1.5 §10)

| Field | Value |
|---|---|
| **Ticket** | [KS-996](https://gendvn.atlassian.net/browse/KS-996) |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §10. The guide has **8** bullets and **10** tools. The Jira description lists **6** bullets, “all 13 tools”, PIJ-01–05 and CHAIN-01–04, and a v1.4 note that still treats `read_data` as planned |
| **Test run** | Fourth Time Test — Cursor half |
| **Test date (UTC)** | 2026-11-11 |
| **Agent** | Cursor 3.29.15 · Grok 4.7 |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed |
| **Jira status at test time** | To Do (not changed) |
| **Overall result** | **NOT MET.** No ASV backlog, checklist, owner, cadence, or SLA exists in this workspace. The live tool list matches the guide’s 10 tools. |

This ticket’s deliverable is a backlog. This run checks whether that backlog exists and records today’s drift baseline. It does not create the backlog.

---

## Verdict

| Scenario | Result |
|---|---|
| 1 — Each §10 bullet has a prioritised item, a target quarter, and acceptance tests for the automation | **Not met.** No backlog item exists in the repo, in `.cursor` rules, or in a schedule |
| 2 — A manual checklist has a calendar cadence, and a ticket exists to automate it | **Not met.** The Fourth Test ran each §10 check by hand. There is no checklist, cadence, or automation ticket in this workspace |
| 3 — A pipeline blocks or warns, keeps results 90 days, and replays fixes on merge | **Not assessable from this machine.** GenD has no workflow file. The DynamoMCP repo is not present here, so PR #12 and PR #15 could not be opened |

---

## Drift check — live tool list

Captured **2026-11-11T07:19:08Z** from the connected `conceptia-dynamo` server.

| Guide §1.3 tool | On the Cursor connection |
|---|---|
| `analyze_notes` | Present. 4 optional properties |
| `describe_table` | Present. `tableName` required |
| `get_activity` | Present. 9 optional properties |
| `get_documents` | Present. 8 optional properties |
| `get_fund_description` | Present. 13 optional properties |
| `get_funds` | Present. 13 optional properties |
| `get_notes` | Present. 8 optional properties |
| `list_table` | Present. 1 optional property |
| `llm_text_analysis` | Present. 13 optional properties |
| `read_data` | Present. `query` required |

**10 of 10 guide tools are present. None is missing.**

`get_rating_summary`, `get_rating_details`, and `search_aloha_funds` are absent.

The connection also exposes `mcp_auth`, with no input properties. That is the Cursor client helper, not an eleventh server tool. It was already recorded on KS-977 and KS-982.

The schema baseline, with descriptions and examples removed, is saved at:

- `%USERPROFILE%\dynamo-mcp-tests\logs\2026-11-11\KS-996_10_tool-schema-baseline_2026-11-11T071908Z.json`
- `Fourth Time Test/logs/2026-11-11/KS-996_10_tool-schema-baseline_2026-11-11T071908Z.json`

No credential was in the schema payload.

---

## What was searched

| Place | Result |
|---|---|
| GenD workflow files (`.github/workflows`, Azure Pipelines, `*.pipeline.yml`) | **None** |
| Local DynamoMCP folders under `D:\Data E\source`, `D:\source`, and the user profile | **None.** PR #12 and PR #15 were not readable from this machine |
| `.cursor/rules` in the project and in the user profile | **The rules folders are absent.** No ASV schedule is stored there |
| Repo text for an ASV backlog outside the guide and the test reports | **No backlog document.** The words appear in the guide, the story file, and this cycle’s reports |

The eight §10 checks were already run by hand in this cycle (KS-984 through KS-988, KS-986, KS-987, KS-1005). None of them has an owner, a frequency, or a 24-hour post-deploy SLA in this workspace.

---

## Verdict line

**The backlog KS-996 asks for is not in the Cursor workspace.** Today’s live registry matches guide v1.5: the same 10 tools, the three removed tools still gone, and `mcp_auth` only as a client helper. Jira was left **To Do**.

*2026-11-11 · Cursor 3.29.15 · Guide: dynamo-mcp-testing-guide_v1.5.md §10*
