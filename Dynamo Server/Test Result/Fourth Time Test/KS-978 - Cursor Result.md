# KS-978 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Validate fund description for a known fund (Section 5.2 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-978](https://gendvn.atlassian.net/browse/KS-978) |
| **Story** | Validate fund description and ratings for a known FUND_ID |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira update 2026-05-21. |
| **Scope executed** | Guide v1.5 updated requirements: `get_funds` + `get_fund_description` only |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **5.2** |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** (`--transport sse-only`) |
| **Tools under test** | `get_fund_description` (primary); `get_funds` (cross-tool consistency) |
| **Tools descoped** | `get_rating_summary`, `get_rating_details` — **removed** (2026-05-07 production hardening). Confirmed absent in this session. |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3)** |

---

## Summary

Section **5.2** passes all three executable scenarios. Two `get_fund_description` calls for **59 North Partners, LP** returned the same row: description present, GUID `D7879DB7-E230-4191-8849-DE4B7B64626C`, and `Name` / `FundManagerName` aligned with `get_funds`. That GUID and the description text match the third-time run (2026-05-21) and the second-time run (2026-05-13).

A fund name that does not exist returns `success: true`, `data: []`, `recordCount: 0`. No other fund is included.

**2026 Fund** returns `Description: null` as JSON null on two calls, with stable GUID `3F554983-6C4B-470F-B7A0-AC823EA4AFD1`. The manager name matches `get_funds`.

Rating tools are not in the registry. They were not called. `read_data` and the other section 5.5 / analysis tools were not called.

No JWT, Bearer token, refresh token, client secret, or password appeared in any payload.

---

## v1.5 requirements executed

| v1.5 requirement | Status |
|---|---|
| **A.** MCP connected; `get_fund_description` registered | **PASS** |
| **B.** Two-call consistency for the known fund | **PASS** |
| **B.** `get_funds` and `get_fund_description` agree on `Name` and `FundManagerName` | **PASS** |
| **B.** Fund GUID stable | **PASS** — `D7879DB7-E230-4191-8849-DE4B7B64626C` |
| **B.** Description present for the described fund; explicit null for the undescribed fund | **PASS** |
| **B.** Datetimes in JSON are UTC (`Z`) where the tool returns them | **PASS** — dates exist only on `get_funds` |
| **C.** Rating tools not executed | **S** — absent from the registry |
| Scenario 2 — non-existent fund is a controlled empty result | **PASS** |
| No credential material | **PASS** |
| `read_data` / warehouse / analysis tools | **S** — not invoked |

---

## Preconditions

**Prompt:** *Fetch the full details of fund 59 North Partners, LP, including its description.*

| Step | Tool | Parameters |
|---|---|---|
| Baseline | `get_funds` | `fundName: "59 North"`, `limit: 5`, `offset: 0` |
| Happy path, two calls | `get_fund_description` | `fundName: "59 North Partners, LP"`, `limit: 5`, `offset: 0` |
| Null description, two calls | `get_fund_description` | `fundName: "2026 Fund"`, `limit: 5`, `offset: 0` |
| Null-fund cross-check | `get_funds` | `fundName: "2026 Fund"`, `limit: 5`, `offset: 0` |
| Not found | `get_fund_description` | `fundName: "ZZZ_NONEXISTENT_FUND_KS978_QA"`, `limit: 5`, `offset: 0` |

Registry search for `rating` and `search_aloha` returned no tools. `get_funds` and `get_fund_description` are registered.

---

## Scenario 1 — Happy path: **PASS**

### `get_funds` baseline (`fundName: "59 North"`)

One row. `success: true`. `recordCount: 1`. `totalRecords: 1`.

| Field | Value |
|---|---|
| `Name` | 59 North Partners, LP |
| `FundManagerName` | 59 North Capital Management |
| `AssetClassName` | Absolute Return |
| `PipelineStatus` | P - Portfolio |
| `DateCreated` | `2022-07-11T22:30:44.027Z` |
| `LastModified` | `2026-03-25T17:36:48.253Z` |
| `AuditorName` | `null` (key present) |
| Fund GUID | Not in this projection |

Datetime values use a `Z` suffix (UTC). `get_fund_description` does not return datetime fields, so there is nothing on that tool to contradict these timestamps.

### `get_fund_description` — two identical calls

| Call | `recordCount` | `ID` | `Name` | `FundManagerName` | `Description` |
|---:|---:|---|---|---|---|
| 1 | 1 | `D7879DB7-E230-4191-8849-DE4B7B64626C` | 59 North Partners, LP | 59 North Capital Management | Global equity l/s manager with value orientation. Focus is on cash generative and asset based businesses. |
| 2 | 1 | `D7879DB7-E230-4191-8849-DE4B7B64626C` | 59 North Partners, LP | 59 North Capital Management | Same text as Call 1 |

`SimpleSearchField` is `59 North Partners, LP` on both calls. `totalRecords` is 1. `hasMore` is false.

### Cross-tool check

| Field | `get_funds` | `get_fund_description` | Result |
|---|---|---|---|
| `Name` | 59 North Partners, LP | 59 North Partners, LP | Match |
| `FundManagerName` | 59 North Capital Management | 59 North Capital Management | Match |
| `ID` | absent | `D7879DB7-E230-4191-8849-DE4B7B64626C` | Expected. Pairing key is `Name`. |
| `Description` | not returned by `get_funds` | Non-null narrative | Present, not a placeholder |

GUID matches the value recorded on 2026-04-25, 2026-05-13, and 2026-05-21. Description text is unchanged from those runs.

---

## Scenario 2 — Error path: **PASS**

`get_fund_description` with `fundName: "ZZZ_NONEXISTENT_FUND_KS978_QA"`.

| Field | Value |
|---|---|
| `success` | `true` |
| `message` | Retrieved 0 of 0 total fund(s) |
| `data` | `[]` |
| `recordCount` | `0` |
| `totalRecords` | `0` |
| `hasMore` | `false` |

No row from another fund is included. The server does not return HTTP 404. Callers must use `recordCount` / `data.length`. This is the same soft-empty shape as prior cycles (F-02).

---

## Scenario 3 — Null description: **PASS**

### `get_fund_description` — two calls for `2026 Fund`

| Call | `ID` | `Name` | `FundManagerName` | `Description` |
|---:|---|---|---|---|
| 1 | `3F554983-6C4B-470F-B7A0-AC823EA4AFD1` | 2026 Fund | Phoenix Equity | `null` |
| 2 | `3F554983-6C4B-470F-B7A0-AC823EA4AFD1` | 2026 Fund | Phoenix Equity | `null` |

`Description` is present in the JSON and set to null. It is not omitted and it is not a fabricated sentence. The GUID matches the 2026-05-07 and 2026-05-21 results.

### `get_funds` cross-check (`fundName: "2026 Fund"`)

| Field | `get_funds` | `get_fund_description` |
|---|---|---|
| `Name` | 2026 Fund | 2026 Fund |
| `FundManagerName` | Phoenix Equity | Phoenix Equity |
| `PipelineStatus` | 1 - Pre-One Pager | not returned by describe |
| `AssetClassName` | Private Equity | not returned by describe |
| `AuditorName` | `null` | not in describe schema |
| `Vintage/InceptionNew` | `null` | not in describe schema |

Nullable list fields are explicit nulls. No rating text was invented. Rating tools are not available to invent scores.

---

## Credential scan

Checked both tools’ payloads for `eyJ`, `Bearer`, `refresh_token`, `client_secret`, and `password`. None present.

---

## Findings

| ID | Severity | Description | This run |
|---|---|---|---|
| F-01 | Low | `get_funds` has no fund GUID. Join key is `Name`. GUID comes only from `get_fund_description`. | **Persists** |
| F-02 | Low | Unknown fund name returns `success: true` and an empty `data` array. There is no 404. | **Persists** |
| F-04 | Info | Datetime fields appear on `get_funds` only, as UTC `Z` timestamps. `get_fund_description` has no datetime fields. | **Persists** |
| Ratings | Info | `get_rating_summary` and `get_rating_details` are not registered. | **S — removed 2026-05-07** |
| N-01 | Info | 59 North GUID and description text are unchanged since the first recorded cycle. | Informational |

---

## Matrix row — section 5.2 (Cursor)

| Happy path | Invalid fund name | Null description | Ratings (`get_rating_*`) |
|---|---|---|---|
| **P** | **P** | **P** | **S** |

---

## Verdict

**PASS (Scenarios 1–3). Rating portions S (skipped — tools removed).**

Executable section 5.2 acceptance criteria are met on Cursor. Jira was not updated.
