# KS-982 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `search_aloha_funds` keyword search and tenant scope (Section 5.6 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-982](https://gendvn.atlassian.net/browse/KS-982) |
| **Story** | US-E3-06 — Validate search_aloha_funds keyword search and tenant scope |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Guide v1.5 §1.3 (removed-tool list). *Correction after Cursor review:* guide v1.5 has **no Search section** — its §5.6 is "Text analysis test". The ticket's "section 5.6 Search" is a pre-v1.5 number (N-23). |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector. The native `conceptia-dynamo` server timed out on connect this session, so its registry was **not** checked. |
| **Tool under test** | `search_aloha_funds` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **S (removed) — v1.5 Scenarios 1–3 met · no inventory drift** |

---

## Summary

- `search_aloha_funds` is **still absent** from the Dynamo connector registry. It was removed on 2026-05-07 (intentional production hardening, comment 20212).
- The Dynamo connector exposes exactly the **10 v1.5 tools**, and nothing else.
- **No inventory drift**, so the v1.5 §C stop / escalation rule is not triggered.
- No call to the tool was attempted, so nothing is scored as a functional pass.

---

## v1.5 acceptance criteria

| Scenario (v1.5) | Result | Evidence |
|---|---|---|
| **S1** — matrix row 5.6 closed as S (removed) with rationale; no unauthorized calls scored as pass | **Met** | Tool absent; no call made; matrix below |
| **S2** — legacy prompt while the tool is absent gives a clear missing-tool error, not a pass | **Met** | The tool is not in the client's tool schema, so it cannot be invoked. The registry is the error boundary. A registry search for `search_aloha_funds` returned **no matching tool**. |
| **S3** — tool restored → re-baseline under a new guide | **Not triggered** | Tool not restored; no new guide published |

---

## Registry verification

**Dynamo connector tools seen this session (10):** `analyze_notes`, `describe_table`, `get_activity`, `get_documents`, `get_fund_description`, `get_funds`, `get_notes`, `list_table`, `llm_text_analysis`, `read_data`.

| Check | Result |
|---|---|
| `search_aloha_funds` on the Dynamo connector | ❌ Absent |
| `get_rating_summary` / `get_rating_details` on the Dynamo connector | ❌ Absent (consistent with KS-978) |
| Tool registry search `search_aloha_funds` | No matching tool |

⚠️ **Name-collision note:** the session also has the **Aloha** MCP servers loaded (`conceptia-aloha` and the claude.ai Aloha connector). They expose `Search_Funds`, `search_funds`, `search_all_funds` and `search_albourne_funds`. These belong to a **different product** (Aloha, epic KS-1066) and are **not** a restored Dynamo `search_aloha_funds`. Do not score them against KS-982.

---

## Test matrix — Section 5.6 Search (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.6 Search** (`search_aloha_funds`) | **S** | **S** | **S** | **S** | **S** | **S** |

*Rationale (all cells): v1.5 out of scope — tool permanently removed from the Dynamo registry on 2026-05-07.*

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| N-22 | Info | Aloha MCP servers expose search tools with similar names (`Search_Funds`, `search_all_funds`, …). Risk of a tester scoring the wrong product against KS-982. | **Noted** |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Tool registered | Yes | No | No | **No** |
| Scenarios | PASS (S1–S3) | S | S | **S** |
| Inventory drift | — | — | None | **None** |

---

## Verdict

**S (removed) — v1.5 acceptance criteria met.** Nothing has changed since the tool was removed on 2026-05-07. KS-982 has no testable surface left. **Recommendation:** move KS-982 to Ready for UAT on the v1.5 criteria, with the same kind of scope note added to KS-978. This report is the Claude half of the Fourth Test; the consolidated `KS-982 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-04 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.6*
