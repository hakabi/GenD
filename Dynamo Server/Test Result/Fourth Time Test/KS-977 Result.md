# KS-977 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate OAuth and fund list via `get_funds` (Section 5.1 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-977](https://gendvn.atlassian.net/browse/KS-977) |
| **Story** | US-E3-01 — Validate OAuth and fund list via get_funds |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.1 — Authentication test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-03 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `npx -y mcp-remote … --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tool under test** | `get_funds` (primary) · `get_fund_description` (optional ID path, v1.5 §B) |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / BLOCKED (Scenario 3)** |

---

## Verdict

**PASS (Scenarios 1–2) / BLOCKED (Scenario 3).** Both agents agree on every outcome and on every field value. `get_funds` behaviour is unchanged since the Third Test (2026-05-21/22). Scenario 3 is blocked for the **fourth consecutive run** by the missing low-scope identity (F-06). This is an environment action, not a product defect.

**Recommendation:** Scenarios 1–2 have now passed four times. Decide whether KS-977 closes with Scenario 3 deferred to a separate tenant-isolation ticket, or stays In Progress until a low-scope identity is provisioned.

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Scenario 1 — Happy path | **PASS** | **PASS** | ✅ Agree |
| Scenario 2 — Error path | **PASS** | **PASS** | ✅ Agree |
| Scenario 3 — Low-scope identity | **BLOCKED** | **BLOCKED** | ✅ Agree |
| `totalRecords` | 979 | 979 | ✅ Agree |
| First-5 fund rows (all fields) | Identical | Identical | ✅ Agree — row-for-row match |
| 59 North GUID | `D7879DB7-…` | `D7879DB7-…` | ✅ Agree |
| 10-tool inventory | Verified | Verified | ✅ Agree |
| Credential leakage | None | None | ✅ Agree |
| Transport path | Native `mcp-remote`, `sse-only` | claude.ai connector | Different paths, same server — strengthens the result |

---

## v1.5 requirements executed

| v1.5 requirement | Cursor | Claude | Consolidated |
|---|---|---|---|
| **A.** MCP connected; `get_funds` registered | PASS | PASS | **PASS** |
| **A.** 10-tool inventory aligned with KS-991 | PASS | PASS | **PASS** |
| **B.** Two-call `get_funds` consistency (`limit:5`, `offset:0`) | PASS | PASS | **PASS** |
| **B.** Minimum fields: `Name`, `AssetClassName`, supporting attributes | PASS | PASS | **PASS** |
| **B.** Fund ID path via `get_fund_description` | PASS | PASS | **PASS** |
| **B.** No credential material in output | PASS | PASS | **PASS** |
| **C.** Pagination metadata | PASS | PASS | **PASS** |
| **D.** Matrix row 5.1 — Happy path minimum | PASS | PASS | **PASS** |
| **D.** Excluded tools (`read_data`, `list_table`, `describe_table`, analysis tools) | S | S | **S** — not invoked |
| Security — VULN-01/02 on `read_data` | N/A | N/A | **N/A** (out of scope §5.1) |

---

## Scenario 1 — Happy path: PASS ✅

Both agents: `get_funds(limit=5, offset=0)` called twice; Call 2 matched Call 1.

**Envelope (both agents, both calls):** `success: true` · `"Retrieved 5 of 979 total fund(s)"` · `recordCount 5` · `totalRecords 979` · `hasMore true` · `wasTruncated false` · `totalPages 196` · `nextOffset 5`

| # | Name | AssetClassName | SubAssetClassName | PipelineStatus | FundManagerName | DateCreated (UTC) |
|---:|---|---|---|---|---|---|
| 1 | 2026 Fund | Private Equity | Buyout and Growth Equity | 1 - Pre-One Pager | Phoenix Equity | 2025-07-01T17:05:08.013Z |
| 2 | 36 South | Absolute Return | Relative Value | X - Exited | 36 South Capital Advisors | 2016-10-21T18:16:20.143Z |
| 3 | 59 North Partners, LP | Absolute Return | Equity Hedge | P - Portfolio | 59 North Capital Management | 2022-07-11T22:30:44.027Z |
| 4 | 5AM Ventures IV, LP | Private Equity | Venture Capital | X - Exited | 5AM Ventures | 2016-12-19T16:52:36.277Z |
| 5 | 5AM Ventures V, L.P. | Private Equity | Venture Capital | X - Exited | *(null — F-02)* | 2017-01-09T18:11:19.177Z |

**Optional ID path:** `get_fund_description(fundName="59 North Partners, LP", limit=1)` → `ID D7879DB7-E230-4191-8849-DE4B7B64626C`, `FundManagerName` 59 North Capital Management, `Description` present. GUID stable across all four runs.

---

## Scenario 2 — Error path: PASS ✅

| Case | Agent | Request | HTTP | Response (verbatim) | Silent fund list? |
|---|---|---|:---:|---|:---:|
| S2-A1 | Both | No `Authorization` header | **401** | `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}` | No |
| S2-A2 | Both | Invalid Bearer token | **401** | `{"error":"invalid_token","error_description":"Bearer token validation failed."}` | No |
| S2-B | Claude | `get_funds(limit=200)` (max 100) | — | `{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 100"}` | No |

Cursor sent S2-A1 as GET with `Accept: text/event-stream` and S2-A2 as POST `initialize`; Claude sent both as plain GET. All returned explicit errors with no stack trace, internal path or fund rows.

**Not re-run this cycle:** network drop / connector disabled mid-session (last PASS: Second Test, 2026-05-13).

---

## Scenario 3 — Edge case (0 or <5 funds): BLOCKED ⚠️

The tester identity sees 979 funds. No Dynamo/Entra identity with 0 or fewer than 5 funds exists. Neither agent padded the page: `recordCount 5` is the server limit, `totalRecords 979` is the real count.

**To unblock:** provision a low-scope Entra identity → OAuth in → `get_funds(limit=5, offset=0)` → assert `recordCount` equals actual scope with no padded or cross-tenant rows.

---

## Security scan: PASS ✅

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| JWT (`eyJ`), Bearer, refresh token, client secret, password in output | None | None | ✅ None |
| Credential leakage via error paths | None | None | ✅ None |
| Fabricated / invented fund rows | None | None | ✅ None |
| Cross-tenant data | Not testable | Not testable | ⚠️ F-06 |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| F-01 | Low | `get_funds` list projection has no Fund GUID / `ID`. Resolved via `get_fund_description` (v1.5 §B). | Both | **Persists — by design** |
| F-02 | Info | `5AM Ventures V, L.P.` — `FundManagerName` null. Source data gap. | Both | **Persists — by design** |
| F-06 | Medium | No low-scope Entra identity — Scenario 3 not executable. | Both | **Persists — 4 runs; environment action required** |
| N-05 | Info | `mcp-remote` 0.16.0 defaults to `http-first`; against `/dynamo/sse` it hung on **Connecting**, never opened the Microsoft popup, and spawned 16 `mcp-remote` processes. Fixed with `--transport sse-only`. The client setup in guide v1.5 §2.4 does not include this flag. | Cursor | **New — guide update recommended** |
| N-06 | Info | `totalRecords` 979 — unchanged since 2026-05-21. | Both | Informational |
| N-07 | Medium (report quality) | Third Test **Claude** report (`Third Time Test/KS-977 - Claude Result.md`) fund table contradicts live data: e.g. `2026 Fund` manager "2026 Fund" (live: Phoenix Equity), AssetClass "Hedge Fund" (live: Absolute Return / Private Equity), all PipelineStatus "P - Portfolio" (live: 3 of 5 "X - Exited"). The Third Test consolidated result used Cursor values and is correct. | Claude | **Open — correct or annotate the Third Test Claude file** |

---

## Test matrix — Section 5.1 Auth (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.1 Auth** (`get_funds`) | **✅ P** | **✅ P** (Claude: limit=200) | **✅ P** (both: gateway 401) · **⚠️ B** (F-06 low-scope identity) | — not re-run (P in Second Test) | n/a | n/a |

---

## Comparison across test runs

| Dimension | First (2026-04-25) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-03)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| Tool inventory | 8 | 8 | 10 | **10** |
| Scenario 1 | PASS | PASS | PASS | **PASS** |
| Scenario 2 | PASS | PASS | PASS | **PASS** |
| Scenario 3 | BLOCKED | BLOCKED | BLOCKED | **BLOCKED** |
| `totalRecords` | 977 | 978 | 979 | **979** |
| First-5 fund set | Same 5 | Identical | Identical | **Identical** |
| GUID (59 North) | D7879DB7… | D7879DB7… | D7879DB7… | **D7879DB7… (stable — 4 runs)** |
| Credential leakage | None | None | None | **None** |
| Connector issue | — | Mid-session disconnect | `EADDRINUSE` (Cursor) | **`http-first` hang (Cursor, N-05)** |

---

*Consolidated: 2026-11-03 · Sources: `KS-977 - Cursor Result.md` (2026-11-03) · `KS-977 - Claude Result.md` (2026-11-03) · Guide: dynamo-mcp-testing-guide_v1.5.md §5.1*
