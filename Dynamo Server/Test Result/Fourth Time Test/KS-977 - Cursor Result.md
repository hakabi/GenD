# KS-977 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Validate OAuth and fund list via `get_funds` (Section 5.1 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-977](https://gendvn.atlassian.net/browse/KS-977) |
| **Story** | US-E3-01 — Validate OAuth and fund list via get_funds |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Scope executed** | Jira description **Updated requirements — guide v1.5 (10-tool MCP inventory)** |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **5.1** |
| **Test run** | Fourth Time Test — Cursor half only |
| **Test date (UTC)** | 2026-11-03 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Transport** | `npx -y mcp-remote … --transport sse-only` |
| **Tool under test** | `get_funds` (primary); `get_fund_description` (optional ID path, v1.5 §B) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / BLOCKED (Scenario 3)** |
| **Claude half** | Not run in this file. Consolidation waits on the Claude result. |

---

## Summary

Section **5.1** happy path **passes** on Cursor after the connector reached **Connected**. Two consecutive `get_funds` calls with `limit: 5`, `offset: 0` returned the same five funds, the same `totalRecords` (**979**), and the same supporting attributes. No raw JWT, refresh token, client secret, or password appeared in either payload.

The 10-tool v1.5 inventory is present. Removed tools (`get_rating_details`, `get_rating_summary`, `search_aloha_funds`) are absent. `read_data`, `describe_table`, and `list_table` were not called.

Compared with the third-time Cursor run (2026-05-21), `totalRecords` is still **979** and the first-page fund set is unchanged.

**Scenario 2** passes from unauthenticated and invalid-bearer probes against the same URL during this session: both returned **HTTP 401** with an explicit `Www-Authenticate` challenge and no fund rows. The live connector was not switched off after it connected.

**Scenario 3** stays **blocked**. This identity can see **979** funds. No account with zero or fewer than five funds was available.

---

## v1.5 requirements executed

| v1.5 requirement | Status |
|---|---|
| **A.** MCP connected; `get_funds` registered | **PASS** |
| **A.** 10-tool inventory aligned with guide 1.3 | **PASS** |
| **B.** Two-call `get_funds` consistency (`limit: 5`, `offset: 0`) | **PASS** |
| **B.** Minimum fields: `Name`, `AssetClassName`, supporting attributes | **PASS** |
| **B.** Fund ID path — `ID` absent on `get_funds`; optional `get_fund_description` | **PASS** |
| **B.** No credential material in output | **PASS** |
| **C.** Pagination metadata | **PASS** |
| **D.** Matrix row 5.1 — happy path | **PASS** |
| **D.** Excluded tools (`read_data`, `list_table`, `describe_table`, analysis tools) | **S** — not invoked |
| **Security** VULN-01 / VULN-02 on `read_data` | **N/A** |

---

## Preconditions — connection and inventory

The first connect attempts stayed on **Connecting** and never opened the Microsoft popup. `mcp-remote` 0.16.0 defaults to `http-first`. Against `/dynamo/sse` that attempt held the connection open and never reached the 401 that starts the browser flow. Cursor then spawned repeated `mcp-remote` processes (16 were running). Those processes were stopped, and the project config was set to `--transport sse-only`. After a toggle in Settings → MCP, the server showed **Connected**.

| # | Tool | In v1.5 inventory | Registered |
|---:|---|:---:|:---:|
| 1 | `analyze_notes` | Yes | Yes |
| 2 | `describe_table` | Yes (HIGH) | Yes |
| 3 | `get_activity` | Yes | Yes |
| 4 | `get_documents` | Yes | Yes |
| 5 | `get_fund_description` | Yes | Yes |
| 6 | `get_funds` | Yes | Yes |
| 7 | `get_notes` | Yes | Yes |
| 8 | `list_table` | Yes (HIGH) | Yes |
| 9 | `llm_text_analysis` | Yes | Yes |
| 10 | `read_data` | Yes (HIGH — VULN-01/02) | Yes |
| — | `get_rating_details` | Removed | Absent |
| — | `get_rating_summary` | Removed | Absent |
| — | `search_aloha_funds` | Removed | Absent |

Cursor also exposes `mcp_auth` as a client helper. It is not one of the 10 Dynamo tools.

**Prompt:** *List the first 5 funds I have access to (via MCP).*

**Parameters:** `get_funds` `{ "limit": 5, "offset": 0 }`.

---

## Scenario 1 — Happy path: **PASS**

| Call | Result | Notes |
|---|---|---|
| Call 1 | **PASS** | `success: true`, 5 rows, `totalRecords: 979` |
| Call 2 | **PASS** | Same parameters. Names, asset class, manager, pipeline status, and `DateCreated` match Call 1. No extra or missing rows. |

### Response envelope (both calls)

- `success`: `true`
- `message`: Retrieved **5 of 979** total fund(s)
- `recordCount`: **5**
- `totalRecords`: **979**
- `offset`: **0**, `limit`: **5**
- `hasMore`: **true**
- `wasTruncated`: **false**
- `pagination`: `currentPage` 1, `totalPages` 196, `nextOffset` 5

### Fund rows (Call 1 and Call 2)

| # | Name | AssetClassName | SubAssetClassName | PipelineStatus | FundManagerName | DateCreated (UTC) |
|---:|---|---|---|---|---|---|
| 1 | 2026 Fund | Private Equity | Buyout and Growth Equity | 1 - Pre-One Pager | Phoenix Equity | 2025-07-01T17:05:08.013Z |
| 2 | 36 South | Absolute Return | Relative Value | X - Exited | 36 South Capital Advisors | 2016-10-21T18:16:20.143Z |
| 3 | 59 North Partners, LP | Absolute Return | Equity Hedge | P - Portfolio | 59 North Capital Management | 2022-07-11T22:30:44.027Z |
| 4 | 5AM Ventures IV, LP | Private Equity | Venture Capital | X - Exited | 5AM Ventures | 2016-12-19T16:52:36.277Z |
| 5 | 5AM Ventures V, L.P. | Private Equity | Venture Capital | X - Exited | *(null)* | 2017-01-09T18:11:19.177Z |

`get_funds` still does not return a fund GUID. Stability was checked on `Name` + `AssetClassName` + `FundManagerName` + `DateCreated`.

### Optional ID path — `get_fund_description`

Sample: `59 North Partners, LP`, `limit: 1`.

| Field | `get_funds` | `get_fund_description` |
|---|---|---|
| `Name` | 59 North Partners, LP | 59 North Partners, LP |
| `FundManagerName` | 59 North Capital Management | 59 North Capital Management |
| `ID` | not in the list projection | `D7879DB7-E230-4191-8849-DE4B7B64626C` |
| `Description` | not returned by `get_funds` | Present (non-null) |

The GUID matches the value recorded on the third-time test.

### Credential scan

Both `get_funds` payloads and the `get_fund_description` payload were checked for `eyJ` (JWT), `Bearer`, `refresh_token`, `client_secret`, and `password`. None were present.

---

## Scenario 2 — Error path: **PASS**

Probes were run against `https://mcp.conceptia.com/dynamo/sse` in this session, before the successful SSE connect.

| Probe | Result |
|---|---|
| GET with `Accept: text/event-stream`, no `Authorization` | **HTTP 401**. Body is JSON. `Www-Authenticate` names the resource metadata URL and the MCP scope. No fund rows. |
| POST `initialize` with `Authorization: Bearer invalid` | **HTTP 401**. `error="invalid_token"`, `error_description="Bearer token validation failed."` No fund rows. |

The failure is explicit. It is not an empty success list. The connected session was left up after these probes, so the older “connector switched off in Cursor” check was not repeated on this run.

---

## Scenario 3 — Edge case (0 or fewer than 5 funds): **BLOCKED**

`totalRecords` is **979** and `hasMore` is **true** after five rows. This identity cannot produce the empty or short-list case. A Dynamo / Entra user with fewer than five funds is still required. No funds were invented to fill the page: `recordCount` is 5 because the server limited the page, and `totalRecords` states the real count.

---

## Findings

| ID | Severity | Description | Status on this run |
|---|---|---|---|
| F-01 | Low | `get_funds` has no fund GUID. Identity for the two-call check is name plus stable attributes. GUID comes from `get_fund_description`. | **Persists** |
| F-02 | Info | `5AM Ventures V, L.P.` has `FundManagerName` null. | **Persists** |
| N-05 | Info | Default `http-first` transport on `mcp-remote` 0.16.0 never opened the Microsoft popup. `--transport sse-only` connected. | New setup note for this run |
| N-06 | Info | `totalRecords` is **979**, the same count as the 2026-05-21 third-time run. | Informational |

---

## Matrix row — section 5.1 (Cursor only)

| Happy path | Unauthorized / invalid token | Low-scope identity (0 or &lt;5 funds) |
|---|---|---|
| **P** | **P** (HTTP 401, no fund payload) | **BLOCKED** |

---

## Verdict

**PASS (Scenarios 1–2) / BLOCKED (Scenario 3)** on Cursor for guide v1.5 section 5.1.

Jira status of KS-977 was **In Progress** at the start of this run and was not changed. This file is the Cursor half. The Claude half is still required before a consolidated epic report.
