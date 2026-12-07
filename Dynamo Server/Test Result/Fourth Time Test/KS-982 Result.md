# KS-982 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `search_aloha_funds` keyword search and tenant scope (Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-982](https://gendvn.atlassian.net/browse/KS-982) |
| **Story** | US-E3-06 — Validate search_aloha_funds keyword search and tenant scope |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Guide v1.5 §1.3 removed-tool list. Guide v1.5 has **no Search section** (its §5.6 is "Text analysis test") — see N-23. |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-04 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` (`mcp-remote --transport sse-only`) · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **Tool under test** | `search_aloha_funds` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **S (removed) — Scenarios 1–3 · v1.5 acceptance criteria met · no inventory drift** |

---

## Verdict

**S (removed).** Both agents confirm `search_aloha_funds` is still absent from Dynamo, on **both transport paths**. Both registries hold exactly the 10 v1.5 tools. No search call was made, so nothing is scored as a pass. No inventory drift, so the "tool reappears" stop rule is not triggered.

**Recommendation:** move KS-982 to **Ready for UAT** on the v1.5 criteria. First add a scope note to the description (same approach as KS-978) that also corrects the stale section number (N-23).

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Registry checked | Native `conceptia-dynamo` (connected) | claude.ai Dynamo connector | ✅ Both transport paths now covered |
| Tools registered | 10 v1.5 tools + client helper `mcp_auth` | 10 v1.5 tools | ✅ Agree |
| `search_aloha_funds` | Absent | Absent | ✅ Agree |
| `get_rating_summary` / `get_rating_details` | Absent | Absent | ✅ Agree |
| Registry search | `search_aloha`, `aloha` → no tool | `search_aloha_funds` → no tool | ✅ Agree |
| Scenarios 1–3 | S | S | ✅ Agree |
| Inventory drift | None | None | ✅ Agree |
| Guide section for this ticket | §1.3; flagged §5.6 ≠ Search | Initially cited "§5.6 Search"; corrected | ✅ Agree after correction (N-23) |

---

## v1.5 acceptance criteria

| Scenario (v1.5) | Result | Evidence |
|---|---|---|
| **S1** — row closed as S (removed) with rationale; no unauthorized calls scored as pass | **Met** | Tool absent on both paths; no call made |
| **S2** — legacy prompt while tool absent → missing-tool class, not a pass | **Met** | Tool is not in either client's schema, so it cannot be invoked. The registry is the error boundary. No server error string exists because no call was forced. |
| **S3** — tool restored → re-baseline | **Not triggered** | Not restored |

---

## Registry — 2026-11-04 (both agents)

| Tool | v1.5 inventory | Cursor | Claude |
|---|:---:|:---:|:---:|
| `analyze_notes`, `describe_table`, `get_activity`, `get_documents`, `get_fund_description`, `get_funds`, `get_notes`, `list_table`, `llm_text_analysis`, `read_data` | Yes (10) | ✅ All present | ✅ All present |
| `mcp_auth` | Client helper | Present | n/a |
| `search_aloha_funds` | Removed 2026-05-07 | **Absent** | **Absent** |
| `get_rating_summary` | Removed 2026-05-07 | **Absent** | **Absent** |
| `get_rating_details` | Removed 2026-05-07 | **Absent** | **Absent** |

---

## Test matrix (v1.5)

| Test | Happy path | No match | Cross-tenant |
|---|---|---|---|
| `search_aloha_funds` | **S** | **S** | **S** |

*Rationale: tool permanently removed from the Dynamo registry on 2026-05-07 (intentional production hardening — comment 20212).*

---

## Findings

`N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| N-22 | Info | Aloha MCP servers expose similarly named search tools (`Search_Funds`, `search_all_funds`, `search_albourne_funds`). A different product (epic KS-1066) — must not be scored against KS-982. | Claude | **Noted** |
| N-23 | Low (ticket hygiene) | KS-982 cites "section 5.6 Search". In guide v1.5, §5.6 is **Text analysis** and there is no Search section. KS-980's v1.5 tool table also places `llm_text_analysis` in "section 5.7". Ticket section numbers predate v1.5. | Cursor (confirmed by Claude) | **Open — fix in scope note; check KS-983** |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Tool registered | Yes | No | No | **No (both paths)** |
| Scenarios | PASS (S1–S3) | S | S | **S** |
| Inventory drift | — | — | None | **None** |

---

*Consolidated: 2026-11-04 · Sources: `KS-982 - Claude Result.md` · `KS-982 - Cursor Result.md` · Guide: dynamo-mcp-testing-guide_v1.5.md §1.3 (guide v1.5 §5.6 = Text analysis)*
