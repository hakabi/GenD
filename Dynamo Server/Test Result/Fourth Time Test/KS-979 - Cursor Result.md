# KS-979 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — List fund documents via `get_documents` (Section 5.3 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-979](https://gendvn.atlassian.net/browse/KS-979) |
| **Story** | List fund documents via `get_documents` |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira update 2026-05-20. |
| **Scope executed** | Guide v1.5 section **5.3**. The Jira description’s latest supplement is still labeled v1.4; the scenarios match section 5.3. |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **5.3** |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Tool under test** | `get_documents` |
| **Filter used** | `filterType: fund`, `filterValue: <fund name>`, `excludeContent: true` |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2A and 2B) / PASS (Scenario 3)** |

---

## Summary

Section **5.3** passes the executable scenarios. Two `get_documents` calls for **59 North Partners, LP** returned the same first page: 5 rows of **151** documents, same IDs in the same order. `totalRecords` is unchanged from the 13 May and 21 May 2026 runs.

An unknown fund name returns `success: true`, `data: []`, `recordCount: 0`. A call with no filter returns `success: false` and the message `At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate`.

**2026 Fund** returns 0 documents. No filenames were added by the agent.

`Content` is present and `null` because `excludeContent: true`. No file body was returned. No JWT, Bearer token, refresh token, client secret, or password appeared in the metadata.

A second Entra identity for a true “user cannot see this fund” check was not available (F-06, still open).

---

## Requirements executed

| Requirement | Status |
|---|---|
| MCP connected; `get_documents` registered | **PASS** |
| Two identical calls; same IDs, titles, categories, and dates | **PASS** |
| `totalRecords` present | **PASS** — **151** |
| `excludeContent: true` — no file body | **PASS** — `Content: null` |
| Invalid fund — empty authorized result, no other fund’s files | **PASS** |
| No filter — explicit validation failure | **PASS** |
| Zero-document fund — empty `data`, no placeholder files | **PASS** |
| No credential material | **PASS** |
| Second identity for unauthorized-user isolation | **Open** — F-06, not executed |

---

## Preconditions

**Prompt:** *List all documents associated with fund 59 North Partners, LP.*

| Step | Parameters |
|---|---|
| Happy path, two calls | `filterType: "fund"`, `filterValue: "59 North Partners, LP"`, `excludeContent: true`, `limit: 5`, `offset: 0` |
| Invalid fund | `filterType: "fund"`, `filterValue: "ZZZ_NO_FUND_KS979"`, `excludeContent: true`, `limit: 5`, `offset: 0` |
| No filter | `excludeContent: true`, `limit: 5`, `offset: 0` only |
| Zero documents | `filterType: "fund"`, `filterValue: "2026 Fund"`, `excludeContent: true`, `limit: 5`, `offset: 0` |

Fund scope uses the fund **name**, not a GUID (F-01).

---

## Scenario 1 — Happy path: **PASS**

| Metric | Call 1 | Call 2 |
|---|---|---|
| `success` | `true` | `true` |
| `recordCount` | 5 | 5 |
| `totalRecords` | **151** | **151** |
| `hasMore` | `true` | `true` |
| `pagination` | page 1 of 31, `nextOffset` 5 | same |
| First row `ID` | `84C6E63A-4679-4581-BF1A-633C9C7D2444` | same |
| Row identity | — | Same five IDs, same order, same titles, categories, and dates |

`Content` is `null` on every row. Response size reported as 0.00 MB.

### First page (both calls)

| # | ID | Title | Documentcategories | Documentdate (UTC) | DateCreated (UTC) | Funds |
|---:|---|---|---|---|---|---|
| 1 | `84C6E63A-4679-4581-BF1A-633C9C7D2444` | 59 North Capital Monthly Report - April 2026.pdf | 9-Risk Management Report; | 2026-04-30T00:00:00.000Z | 2026-05-07T16:20:28.637Z | 59 North Partners, LP; |
| 2 | `9F71E0E4-C3ED-45A5-8E95-323B2F02731C` | Investor Statement.pdf | 24-Capital Account Statements; | 2026-04-30T00:00:00.000Z | 2026-05-06T17:52:29.253Z | 59 North Partners, LP; |
| 3 | `F3B57C4F-151F-4616-AF7A-47193C5E6D50` | 59 North Annual Notice (2026).pdf | 1-ODD Material; Other; | 2026-04-14T12:38:27.117Z | 2026-04-14T16:38:27.117Z | 59 North Partners, LP; |
| 4 | `3476D9DA-89A8-43EA-955C-496707807ACB` | Investor Confirm Subscription.pdf | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-04-17T19:45:09.160Z | 59 North Partners, LP; |
| 5 | `B0472C00-F21D-4C4E-9744-F82E00471C72` | 59North Subscription Confirmation 4.1.26 | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-03-25T17:36:45.730Z | 59 North Partners, LP; |

Every `Funds` value on this page is the requested fund only.

### Sort rule used for the comparison

The page is **not** ordered by `DateCreated` alone. Row 4 was created on 17 Apr 2026, which is later than row 3 (14 Apr 2026), and row 4 still sits below row 3.

The order matches **`Documentdate` descending**, and **`DateCreated` descending when `Documentdate` ties**:

- Rows 1 and 2 share document date 30 Apr 2026; the later `DateCreated` is first.
- Rows 4 and 5 share document date 1 Apr 2026; the later `DateCreated` is first.

This is the same first page as the 13 May and 21 May runs, including the same five IDs. `totalRecords` is still **151**. The count has not moved since those runs (it had moved from 148 to 151 between the first and second cycles).

`FileName` is the document GUID plus `.pdf`. `Title` is the readable name. `Documentcategories` is a semicolon-delimited string, including a two-label value on row 3 (`1-ODD Material; Other;`). Several `Documentdate` values are UTC midnight.

---

## Scenario 2 — Error path: **PASS**

### 2A — Fund name that does not exist

`filterValue: "ZZZ_NO_FUND_KS979"`.

| Field | Value |
|---|---|
| `success` | `true` |
| `message` | Retrieved 0 of 0 total document(s) |
| `data` | `[]` |
| `recordCount` | `0` |
| `totalRecords` | `0` |
| Other funds’ files | None |

The server does not return a 404. Callers must check `recordCount`.

### 2B — No filter dimensions

Parameters were only `excludeContent: true`, `limit: 5`, `offset: 0`.

| Field | Value |
|---|---|
| `success` | `false` |
| `message` | At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate |
| Document rows | None |

This is an explicit validation failure, not an empty success.

### Unauthorized user

Not run. No second Entra identity with a different fund scope was available (F-06).

---

## Scenario 3 — Zero documents: **PASS**

`filterValue: "2026 Fund"`.

| Field | Value |
|---|---|
| `success` | `true` |
| `data` | `[]` |
| `recordCount` | `0` |
| `totalRecords` | `0` |
| Invented filenames | None |

The empty list is the tool result. No placeholder document was added.

---

## Credential scan

Checked IDs, titles, file names, paths, categories, fund labels, and the validation message for `eyJ`, `Bearer`, `refresh_token`, `client_secret`, and `password`. None present. `Content` was null on every returned row.

---

## Findings

| ID | Severity | Description | This run |
|---|---|---|---|
| F-01 | Low | The story says `FUND_ID`. The tool filters on fund **name** via `filterType` / `filterValue`. | **Persists** |
| F-02 | Low | Unknown fund returns `success: true` and `data: []`. No 404. | **Persists** |
| F-03 | Low | `Documentcategories` is a semicolon-delimited string, not an array. | **Persists** |
| F-04 | Info | Some `Documentdate` values are UTC midnight (date-only). | **Persists** |
| F-05 | Info | `FileName` is a GUID file name. `Title` is the readable name. | **Persists** |
| F-06 | Open | No second identity, so a true authorization-denied list was not run. | **Still open** |
| N-04 | Info | First-page order is `Documentdate` descending, then `DateCreated` descending on ties. It is not a single `DateCreated` sort. The page matches the May 2026 first page. | Documented this run |
| N-05 | Info | `totalRecords` remains **151**, the same count as 2026-05-13 and 2026-05-21. | Informational |

---

## Matrix row — section 5.3 (Cursor)

| Happy path | Invalid fund | No filter | Zero documents | Unauthorized user |
|---|---|---|---|---|
| **P** | **P** | **P** | **P** | **Open (F-06)** |

---

## Verdict

**PASS (Scenarios 1, 2A, 2B, and 3).** F-06 stays open until a second test identity exists.

Jira was not updated.
