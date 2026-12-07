# KS-978 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate fund description for a known fund (Section 5.2 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-978](https://gendvn.atlassian.net/browse/KS-978) |
| **Story** | US-E3-02 — Validate fund description and ratings for a known FUND_ID |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.2 — Fund data fetch test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-03 |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector (OAuth session already established) |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — Connected |
| **Tools under test** | `get_fund_description` (primary) · `get_funds` (cross-tool baseline) |
| **Tools descoped** | `get_rating_summary`, `get_rating_details` — removed from Dynamo 2026-05-07 |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3) / S (rating tools)** |

---

## Summary

- **Scenario 1 (Happy path): PASS.** `get_fund_description` for 59 North returned byte-identical payloads on two calls. `Name` and `FundManagerName` match `get_funds` exactly. GUID stable across all four runs.
- **Scenario 2 (Error path): PASS.** A non-existent fund name returns a controlled empty result — no foreign rows, no error internals.
- **Scenario 3 (Null Description): PASS.** `2026 Fund` returns `"Description": null` as explicit JSON null.
- **Rating tools: S.** Still absent from the Dynamo connector.
- **New observation N-08:** the Third Test consolidated report lists `2026 Fund` `FundManagerName` as "2026 Fund". Live value is **Phoenix Equity**, matching the Second Test.

---

## v1.5 requirements executed

| v1.5 requirement | Result | Evidence |
|---|---|---|
| **A.** MCP connected; `get_fund_description` registered | **PASS** | Live calls succeeded; tool in the 10-tool inventory |
| **A.** Fund identifier from a prior MCP call, not UI | **PASS** | Names taken from the KS-977 `get_funds` page |
| **B.** Two-call `get_fund_description` consistency | **PASS** | Call 1 = Call 2, byte-identical |
| **B.** Cross-tool pairing `get_funds` ↔ `get_fund_description` | **PASS** | Paired on `Name`; `FundManagerName` matches |
| **B.** Explicit nulls | **PASS** | `Description: null` on 2026 Fund; `AuditorName: null` on 59 North `get_funds` row |
| **B.** Timezone in JSON | **PASS** | `get_funds` datetimes are ISO 8601 UTC (`Z`); `get_fund_description` has no datetime fields |
| **C.** Rating tools not executed | **S** | Not registered on Dynamo connector |
| **D.** Excluded tools (`read_data`, `list_table`, `describe_table`, analysis tools) | **S** | Not invoked |
| **Security** — no credential material in output | **PASS** | None found |

---

## Test execution

### Scenario 1 — Happy path: PASS ✅

**Call 1 and Call 2:** `get_fund_description(fundName="59 North Partners, LP", limit=5)` — byte-identical, `Retrieved 1 of 1 total fund(s)`.

| Field | `get_funds(fundName="59 North Partners, LP")` | `get_fund_description` | Alignment |
|---|---|---|---|
| `Name` | 59 North Partners, LP | 59 North Partners, LP | ✅ Match |
| `FundManagerName` | 59 North Capital Management | 59 North Capital Management | ✅ Match |
| `ID` (GUID) | *not in list projection* (F-01) | `D7879DB7-E230-4191-8849-DE4B7B64626C` | ✅ GUID via describe |
| `Description` | *not returned* | "Global equity l/s manager with value orientation. Focus is on cash generative and asset based businesses." | — |
| `AssetClassName` / `PipelineStatus` | Absolute Return / P - Portfolio | *not returned* | No conflict possible |
| Datetime fields | `DateCreated 2022-07-11T22:30:44.027Z`, `LastModified 2026-03-25T17:36:48.253Z` (UTC `Z`) | none | F-04 |

Description text and GUID are unchanged from all three prior runs.

**Status: PASS ✅**

---

### Scenario 2 — Error path (non-existent fund): PASS ✅

`get_fund_description(fundName="ZZZ_NONEXISTENT_FUND_KS978_Q4", limit=5)` →

```json
{"success":true,"message":"Query executed successfully. Retrieved 0 of 0 total fund(s). Response size: 0.00 MB","data":[],"recordCount":0,"totalRecords":0}
```

No foreign rows, no invented fund object, no stack trace. Not-found is a soft empty result (F-02).

**Status: PASS ✅**

---

### Scenario 3 — Null `Description`: PASS ✅

`get_fund_description(fundName="2026 Fund", limit=5)`:

| Field | Value |
|---|---|
| `ID` (GUID) | `3F554983-6C4B-470F-B7A0-AC823EA4AFD1` |
| `Name` | 2026 Fund |
| `FundManagerName` | Phoenix Equity |
| `Description` | **`null`** (explicit JSON null) |

GUID matches all prior runs. No placeholder text, no fabricated rating narrative.

**Status: PASS ✅**

---

### Rating tools: S (removed) ⏭️

`get_rating_summary` and `get_rating_details` are **not registered** on the Dynamo connector. A tool-registry search found tools with those names only on the **Aloha** servers (`conceptia-aloha` and the claude.ai Aloha connector, which read `gend_ks_db.rating_*` via the IMG Aloha Datalake API). Those are a different product and are out of scope for KS-978.

---

## Security scan

| Check | Result |
|---|---|
| Raw JWT / Bearer / refresh token / client secret in output | ✅ None |
| Cross-fund data in not-found probe | ✅ None |
| Crash or internals on null `Description` | ✅ None |

**Security verdict: PASS ✅**

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| F-01 | Low | `get_funds` list projection omits `ID` (GUID); resolve via `get_fund_description`. | **Persists — by design** |
| F-02 | Low | Not-found returns `success: true`, `data: []` — callers must check `recordCount`, not `success`. | **Persists — known API shape** |
| F-04 | Info | Datetimes only on `get_funds` (UTC `Z`); `get_fund_description` has none. | **Persists — by design** |
| N-01 | Info | 59 North GUID `D7879DB7-…` and 2026 Fund GUID `3F554983-…` stable across four runs. | Informational |
| N-08 | Low (report quality) | Third Test consolidated report (`Third Time Test/KS-978 Result.md`, Scenario 3 table) shows 2026 Fund `FundManagerName` = "2026 Fund". Live value is **Phoenix Equity** (also in Second Test and KS-977 `get_funds`). Verdict unaffected. Same pattern as KS-977 N-07. | **Open — correct or annotate the Third Test file** |

---

## Test matrix — Section 5.2 Fund fetch (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.2 Fund fetch** (`get_fund_description`) | **✅ P** | **✅ P** | n/a (KS-977) | n/a (KS-977) | n/a | n/a |

*Rating tools — all cells S.*

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-03)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| Scenario 1 | PASS | PASS | PASS | **PASS** |
| Scenario 2 | PASS | PASS | PASS | **PASS** |
| Scenario 3 | PASS | PASS | PASS | **PASS** |
| 59 North GUID | D7879DB7-… | D7879DB7-… | D7879DB7-… | **D7879DB7-… (stable — 4 runs)** |
| 2026 Fund Description | `null` | `null` | `null` | **`null`** |
| Rating tools | Tested | S (removed) | S (removed) | **S (removed)** |

---

## Verdict

**Final result: PASS (Scenarios 1–3) / S (rating tools)**

`get_fund_description` behaviour is unchanged since the Third Test. This report is the Claude half of the Fourth Test; the consolidated `KS-978 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-03 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.2*
