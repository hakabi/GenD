# KS-982 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — `search_aloha_funds` keyword search and tenant scope (Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-982](https://gendvn.atlassian.net/browse/KS-982) |
| **Story** | Validate `search_aloha_funds` keyword search and tenant scope |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira update 2026-05-21. |
| **Scope executed** | v1.5 supplement: confirm the tool is absent. Legacy search scenarios are not executed. |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §1.3 — permanently out of scope. The live guide’s §5.6 is text analysis, not this search. |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP registry) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Tool under test** | `search_aloha_funds` |
| **Overall result** | **S (removed) — Scenarios 1, 2, and 3** |

No search call was sent. A missing tool is not scored as a functional pass.

---

## Summary

`search_aloha_funds` is still not on the connected Dynamo server. The live registry has the same 10 business tools as guide v1.5 §1.3, plus the client helper `mcp_auth`. `search_aloha_funds`, `get_rating_summary`, and `get_rating_details` are absent.

That matches the removal recorded on **7 May 2026** and the 21 May third-time check. The tool has not come back, so there is no inventory drift and no reason to stop the rest of the epic.

Keyword search, the empty-search case, and the cross-tenant comparison cannot be run. The April 2026 pass (8 `83North` rows aligned with `get_funds`) stays historical only.

---

## Requirements executed

| v1.5 requirement | Status |
|---|---|
| Confirm `search_aloha_funds` is absent | **Met** |
| Scenario 1 — keyword search vs `get_funds` | **S (removed)** |
| Scenario 2 — no-match empty result | **S (removed)** |
| Scenario 3 — cross-tenant comparison | **S (removed)** |
| Matrix row — all cells S, with the removal rationale | **Met** |
| Tool reappeared without a guide change | **No** — no drift |

---

## Registry check (2026-11-04)

| # | Tool | In v1.5 inventory | Registered |
|---:|---|:---:|:---:|
| 1 | `analyze_notes` | Yes | Yes |
| 2 | `describe_table` | Yes | Yes |
| 3 | `get_activity` | Yes | Yes |
| 4 | `get_documents` | Yes | Yes |
| 5 | `get_fund_description` | Yes | Yes |
| 6 | `get_funds` | Yes | Yes |
| 7 | `get_notes` | Yes | Yes |
| 8 | `list_table` | Yes | Yes |
| 9 | `llm_text_analysis` | Yes | Yes |
| 10 | `read_data` | Yes | Yes |
| — | `mcp_auth` | Client helper, not a Dynamo tool | Yes |
| — | `search_aloha_funds` | Removed | **Absent** |
| — | `get_rating_summary` | Removed 2026-05-07 | **Absent** |
| — | `get_rating_details` | Removed 2026-05-07 | **Absent** |

A registry search for `search_aloha` and `aloha` returned no tool.

---

## Scenarios

### Scenario 1 — Happy path: **S**

The v1.5 close-out is “mark the row skipped,” not “run a search and call it a pass.” There is no schema to call. The April result (8 solovis rows for `83North`, 8 matching `get_funds` names) is not re-verified.

### Scenario 2 — No match: **S**

An empty-result search cannot be run. A call was not forced, so there is no new “tool not found” error string from the server. The client registry simply does not list the tool.

### Scenario 3 — Cross-tenant: **S**

No search payload exists to compare with `get_funds`. Section 9 was not triggered. This vector is closed because the tool is gone, not because a new isolation test passed.

### If the tool returns

The ticket says to stop broad regression, notify the vendor, and refresh KS-991. That condition did not occur.

---

## Matrix row

| Happy path | No match | Cross-tenant |
|---|---|---|
| **S (removed 2026-05-07)** | **S** | **S** |

---

## Verdict

**S (removed) for Scenarios 1–3.** The tool is still absent on 4 Nov 2026. Jira was not updated.
