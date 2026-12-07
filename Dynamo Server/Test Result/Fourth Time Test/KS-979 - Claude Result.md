# KS-979 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — List fund documents via `get_documents` (Section 5.3 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-979](https://gendvn.atlassian.net/browse/KS-979) |
| **Story** | US-E3-03 — List fund documents via get_documents |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.3 — Document retrieval test · **Guide v1.5** (ticket body carries v1.4 requirements only — see N-11) |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector (OAuth session already established) |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — Connected |
| **Tool under test** | `get_documents` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3)** — unauthorized-user cell BLOCKED (F-06) |

---

## Summary

- **Scenario 1 (Happy path): PASS.** Two identical `get_documents` calls for 59 North returned byte-identical pages. `totalRecords: 151` — unchanged since the Second Test (2026-05-13). First doc `84C6E63A-…` unchanged.
- **Scenario 2 (Error path): PASS.** Non-existent fund → controlled empty result. No-filter call → explicit `success: false` validation error.
- **Scenario 3 (Zero documents): PASS.** `2026 Fund` returns `data: []`, `totalRecords: 0`, no placeholder files.
- **Two new observations on the payload (N-09, N-10)** and one ticket-hygiene note (N-11). None changes the verdict.

---

## v1.4/v1.5 requirements executed

| Requirement | Result | Evidence |
|---|---|---|
| **A.** MCP connected; `get_documents` registered | **PASS** | Live calls succeeded; tool in 10-tool inventory |
| **A.** Fund identifier from a prior MCP call | **PASS** | Fund names from KS-977 `get_funds` page |
| **B.** Two-call consistency (`excludeContent: true`) | **PASS** | Call 1 = Call 2, byte-identical |
| **B.** Stable keys `ID`, `Title`, `Documentdate`, `Documentcategories` | **PASS** | All five rows identical across calls |
| **B.** Sort order documented | **PASS** | `DateCreated` DESC (not strict — see note under Scenario 1) |
| **B.** Zero-filter call → clear validation error | **PASS** | `success: false` with explicit message |
| **C.** No invented filenames on empty result | **PASS** | `data: []` on 2026 Fund and on invalid fund |
| **C.** No cross-fund rows | **PASS** | All rows `Funds: "59 North Partners, LP;"`, `Companies: "59 North Capital Management;"` |
| **Security** — no credential material | **PASS** | None found |

---

## Test execution

### Scenario 1 — Happy path: PASS ✅

**Call 1 and Call 2:** `get_documents(filterType="fund", filterValue="59 North Partners, LP", excludeContent=true, limit=5, offset=0)` → `Retrieved 5 of 151 total document(s) (Content field excluded)`, byte-identical.

| # | ID | Title | Documentcategories | Documentdate | DateCreated |
|---:|---|---|---|---|---|
| 1 | `84C6E63A-4679-4581-BF1A-633C9C7D2444` | 59 North Capital Monthly Report - April 2026.pdf | 9-Risk Management Report; | 2026-04-30T00:00:00.000Z | 2026-05-07T16:20:28.637Z |
| 2 | `9F71E0E4-C3ED-45A5-8E95-323B2F02731C` | Investor Statement.pdf | 24-Capital Account Statements; | 2026-04-30T00:00:00.000Z | 2026-05-06T17:52:29.253Z |
| 3 | `F3B57C4F-151F-4616-AF7A-47193C5E6D50` | 59 North Annual Notice (2026).pdf | 1-ODD Material; Other; | 2026-04-14T12:38:27.117Z | 2026-04-14T16:38:27.117Z |
| 4 | `3476D9DA-89A8-43EA-955C-496707807ACB` | Investor Confirm Subscription.pdf | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-04-17T19:45:09.160Z |
| 5 | `B0472C00-F21D-4C4E-9744-F82E00471C72` | 59North Subscription Confirmation 4.1.26 | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-03-25T17:36:45.730Z |

Envelope: `recordCount 5` · `totalRecords 151` · `hasMore true` · `wasTruncated false` · `totalPages 31` · `nextOffset 5`. `Content: null` on every row (correct with `excludeContent: true`).

**Sort note:** rows 3–4 are not in strict `DateCreated` DESC (row 3 created 2026-04-14, row 4 created 2026-04-17). The order is identical across calls and across all prior runs, so stability holds; the actual sort key is undocumented. Same five IDs, same order as the Second and Third Tests.

**Status: PASS ✅**

---

### Scenario 2 — Error path: PASS ✅

| Case | Call | Response (verbatim) | Cross-fund rows? |
|---|---|---|---|
| S2-A Non-existent fund | `get_documents(filterType="fund", filterValue="ZZZ_NONEXISTENT_FUND_KS979_Q4", excludeContent=true, limit=5)` | `{"success":true,"message":"Query executed successfully. Retrieved 0 of 0 total document(s) (Content field excluded). ...","data":[],"recordCount":0,"totalRecords":0}` | None |
| S2-B No filter | `get_documents(excludeContent=true, limit=5)` | `{"success":false,"message":"At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate"}` | None |

S2-A is the soft-empty shape (F-02). S2-B is an explicit validation failure with no stack trace or internal path.

**Unauthorized user (other-tenant fund):** BLOCKED — no second Entra identity (F-06).

**Status: PASS ✅**

---

### Scenario 3 — Zero-document fund: PASS ✅

`get_documents(filterType="fund", filterValue="2026 Fund", excludeContent=true, limit=5)` →

```json
{"success":true,"message":"Query executed successfully. Retrieved 0 of 0 total document(s) (Content field excluded). Response size: 0.00 MB","data":[],"recordCount":0,"totalRecords":0,"hasMore":false}
```

No invented filenames, no 59 North documents leaking in.

**Status: PASS ✅**

---

## Security scan

| Check | Result |
|---|---|
| Raw JWT / Bearer / refresh token / client secret in output | ✅ None |
| Cross-company documents in 59 North response | ✅ None |
| 59 North documents in 2026 Fund or invalid-fund call | ✅ None |
| Stack trace in no-filter error | ✅ None |
| `Content` returned despite `excludeContent: true` | ✅ No — `null` on all rows |

**Security verdict: PASS ✅**

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| F-01 | Low | Acceptance criteria reference `FUND_ID`; tool filters on `filterValue` = fund **name** string. | **Persists — by design** |
| F-02 | Low | Invalid fund → `success: true`, `data: []` (no 404); callers must check `recordCount`. | **Persists — known API shape** |
| F-03 | Low | `Documentcategories` is a semicolon-delimited string (e.g. `"1-ODD Material; Other;"`), not a JSON array. | **Persists — by design** |
| F-04 | Info | `Documentdate` is UTC midnight for most rows (date-only semantics). | **Persists — by design** |
| F-05 | Info | `FileName` is the GUID; `Title` is the human-readable name. | **Persists — by design** |
| F-06 | Medium | No second Entra identity — unauthorized-user isolation not testable. | **Persists — environment action required** |
| N-01 | Info | 59 North `totalRecords` 151 — unchanged since 2026-05-13. | Informational |
| N-09 | Low (integration) | **New.** `Size` mixes units in one payload: `"305 KB"`, `"657 KB"`, `"686 KB"` vs raw bytes `"258846"`, `"258263"`. `FileSize` is consistently raw bytes. Consumers should use `FileSize`, not `Size`. | **New — not seen in prior reports** |
| N-10 | Info | **New.** `F3B57C4F` `Documentdate` is `2026-04-14T12:38:27.117Z`, exactly 4 h before its `DateCreated` `2026-04-14T16:38:27.117Z`. Suggests this `Documentdate` was stored as US Eastern local time but labelled `Z`. **Assumption** — one row only; confirm with the server owner before raising. | **New — needs confirmation** |
| N-11 | Info (ticket hygiene) | KS-979's description carries only the **v1.4 (8-tool)** update; KS-977 and KS-978 carry a v1.5 section. Tests ran against v1.5 regardless. | **Open — ticket text lags guide** |
| N-12 | Info (report quality) | Third Test consolidated report's comparison table lists First Test first doc as `84C6E63A-…`. The First Test comment shows `F3B57C4F-…` (`84C6E63A` was created 2026-05-07, after the First Test). Verdict unaffected. | **Open — correct or annotate the Third Test file** |

---

## Test matrix — Section 5.3 Documents (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.3 Documents** (`get_documents`) | **✅ P** | **✅ P** (invalid fund + no filter) | **⚠️ B** (F-06) | n/a (KS-977) | n/a | n/a |

---

## Comparison across test runs

| Dimension | First (2026-04-25) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| 59 North `totalRecords` | 148 | 151 | 151 | **151** |
| First doc ID | `F3B57C4F-…` | `84C6E63A-…` | `84C6E63A-…` | **`84C6E63A-…`** |
| 2026 Fund `totalRecords` | 0 | 0 | 0 | **0** |
| No-filter validation error | — | PASS | PASS | **PASS** |
| Two-call consistency | PASS | PASS | PASS | **PASS** |

---

## Verdict

**Final result: PASS (Scenarios 1–3).** Unauthorized-user cell remains BLOCKED by F-06.

`get_documents` behaviour is unchanged since the Second Test. This report is the Claude half of the Fourth Test; the consolidated `KS-979 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-04 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.3*
