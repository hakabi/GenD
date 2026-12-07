# KS-979 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — List fund documents via `get_documents` (Section 5.3 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-979](https://gendvn.atlassian.net/browse/KS-979) |
| **Story** | US-E3-03 — List fund documents via get_documents |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.3 — Document retrieval test · **Guide v1.5** (ticket body still carries the v1.4 supplement — N-11) |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-04 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tool under test** | `get_documents` (`filterType: "fund"`, `filterValue: <fund name>`, `excludeContent: true`) |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3)** — unauthorized-user cell BLOCKED (F-06) |

---

## Verdict

**PASS (Scenarios 1–3).** Both agents agree on every outcome and every field value. `get_documents` behaviour is unchanged since the Second Test (2026-05-13): 151 documents for 59 North, same first page, same validation and empty-state behaviour.

The only open gap is the **unauthorized-user cell (F-06)** — the same missing low-scope identity that blocks KS-977 Scenario 3. Note that this cell is **not** one of KS-979's three acceptance scenarios: Scenario 2 allows "invalid `<FUND_ID>` **or** a fund outside the user's authorization", and the invalid-fund branch passes.

**Recommendation:** KS-979 meets its acceptance criteria and can move to **Ready for UAT**, as KS-978 did. The F-06 check is covered by the PO decision already requested on KS-977 (option A), so it does not need to hold this ticket. Before moving it, add a v1.5 note to the description (N-11).

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Scenario 1 — Happy path | **PASS** | **PASS** | ✅ Agree |
| Scenario 2A — Invalid fund | **PASS** | **PASS** | ✅ Agree |
| Scenario 2B — No filter | **PASS** | **PASS** | ✅ Agree |
| Scenario 3 — Zero-document fund | **PASS** | **PASS** | ✅ Agree |
| Unauthorized user | Open (F-06) | BLOCKED (F-06) | ✅ Agree |
| 59 North `totalRecords` | 151 | 151 | ✅ Agree |
| First-page IDs, titles, categories, dates | Identical | Identical | ✅ Agree — row-for-row match |
| 2026 Fund `totalRecords` | 0 | 0 | ✅ Agree |
| Sort key | `Documentdate` DESC, then `DateCreated` DESC | "Not strict `DateCreated` DESC; key undocumented" | ✅ Compatible — Cursor identified the key (N-04) |
| Transport path | Native `mcp-remote`, `sse-only` | claude.ai connector | Different paths, same server |

---

## Requirements executed

| Requirement | Cursor | Claude | Consolidated |
|---|---|---|---|
| **A.** MCP connected; `get_documents` registered | PASS | PASS | **PASS** |
| **A.** Fund identifier from a prior MCP call | PASS | PASS | **PASS** |
| **B.** Two identical calls — same `ID`, `Title`, `Documentdate`, `Documentcategories` | PASS | PASS | **PASS** |
| **B.** Sort order documented | PASS | PASS | **PASS** — `Documentdate` DESC, `DateCreated` DESC on ties |
| **B.** `excludeContent: true` — no file body | PASS | PASS | **PASS** — `Content: null` on every row |
| **B.** Zero-filter call → clear validation error | PASS | PASS | **PASS** |
| **C.** No invented filenames on empty result | PASS | PASS | **PASS** |
| **C.** No cross-fund rows | PASS | PASS | **PASS** — every row `Funds: "59 North Partners, LP;"` |
| **C.** Unauthorized-user isolation (second identity) | Open | BLOCKED | **BLOCKED — F-06** |
| **Security** — no credential material | PASS | PASS | **PASS** |

---

## Scenario 1 — Happy path: PASS ✅

Both agents: `get_documents(filterType="fund", filterValue="59 North Partners, LP", excludeContent=true, limit=5, offset=0)` called twice → `Retrieved 5 of 151 total document(s) (Content field excluded)`, identical.

**Envelope (both agents, both calls):** `success true` · `recordCount 5` · `totalRecords 151` · `hasMore true` · `wasTruncated false` · `totalPages 31` · `nextOffset 5`

| # | ID | Title | Documentcategories | Documentdate (UTC) | DateCreated (UTC) |
|---:|---|---|---|---|---|
| 1 | `84C6E63A-4679-4581-BF1A-633C9C7D2444` | 59 North Capital Monthly Report - April 2026.pdf | 9-Risk Management Report; | 2026-04-30T00:00:00.000Z | 2026-05-07T16:20:28.637Z |
| 2 | `9F71E0E4-C3ED-45A5-8E95-323B2F02731C` | Investor Statement.pdf | 24-Capital Account Statements; | 2026-04-30T00:00:00.000Z | 2026-05-06T17:52:29.253Z |
| 3 | `F3B57C4F-151F-4616-AF7A-47193C5E6D50` | 59 North Annual Notice (2026).pdf | 1-ODD Material; Other; | 2026-04-14T12:38:27.117Z | 2026-04-14T16:38:27.117Z |
| 4 | `3476D9DA-89A8-43EA-955C-496707807ACB` | Investor Confirm Subscription.pdf | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-04-17T19:45:09.160Z |
| 5 | `B0472C00-F21D-4C4E-9744-F82E00471C72` | 59North Subscription Confirmation 4.1.26 | 22-Capital Call; | 2026-04-01T00:00:00.000Z | 2026-03-25T17:36:45.730Z |

**Sort rule (N-04):** `Documentdate` descending, then `DateCreated` descending when `Documentdate` ties (rows 1–2 tie on 30 Apr; rows 4–5 tie on 1 Apr). Earlier reports describing the order as "DateCreated DESC" were inaccurate; the page itself has not changed since 2026-05-13.

---

## Scenario 2 — Error path: PASS ✅

| Case | Agent | `filterValue` | Response (verbatim) | Cross-fund rows? |
|---|---|---|---|---|
| 2A Invalid fund | Cursor | `ZZZ_NO_FUND_KS979` | `success: true`, `Retrieved 0 of 0 total document(s)`, `data: []`, `recordCount: 0` | None |
| 2A Invalid fund | Claude | `ZZZ_NONEXISTENT_FUND_KS979_Q4` | Same | None |
| 2B No filter | Both | *(none — only `excludeContent`, `limit`, `offset`)* | `{"success":false,"message":"At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate"}` | None |

2A is the soft-empty shape (F-02). 2B is an explicit validation failure — no stack trace, no internal path.

**Unauthorized user (fund outside the user's scope):** not executable — no second Entra identity (F-06).

---

## Scenario 3 — Zero-document fund: PASS ✅

Both agents: `get_documents(filterType="fund", filterValue="2026 Fund", excludeContent=true, limit=5)` → `success: true`, `data: []`, `recordCount: 0`, `totalRecords: 0`, `hasMore: false`. No placeholder files, no 59 North documents leaking in.

---

## Security scan: PASS ✅

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| JWT (`eyJ`), Bearer, refresh token, client secret, password in IDs / titles / paths / categories / messages | None | None | ✅ None |
| `Content` returned despite `excludeContent: true` | No (`null`) | No (`null`) | ✅ Correct |
| Cross-fund documents in any response | None | None | ✅ None |
| Stack trace in no-filter error | None | None | ✅ None |
| Cross-tenant isolation | Not testable | Not testable | ⚠️ F-06 |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| F-01 | Low | Acceptance criteria say `FUND_ID`; tool filters on fund **name** (`filterType` / `filterValue`). | Both | **Persists — by design** |
| F-02 | Low | Invalid fund → `success: true`, `data: []` (no 404); callers must check `recordCount`. | Both | **Persists — known API shape** |
| F-03 | Low | `Documentcategories` is a semicolon-delimited string, not an array. | Both | **Persists — by design** |
| F-04 | Info | Most `Documentdate` values are UTC midnight (date-only semantics). | Both | **Persists — by design** |
| F-05 | Info | `FileName` is `<GUID>.pdf`; `Title` is the readable name. | Both | **Persists — by design** |
| F-06 | Medium | No second Entra identity — unauthorized-user isolation not testable. Same gap as KS-977 S3; PO decision requested on KS-977 (comment 21292). | Both | **Persists — PO decision pending** |
| N-01 | Info | 59 North `totalRecords` 151 — unchanged since 2026-05-13 (148 in First Test). | Both | Informational |
| N-04 | Info | Sort key is `Documentdate` DESC, then `DateCreated` DESC on ties — not `DateCreated` DESC alone as earlier reports stated. | Cursor | **Documented this run** |
| N-09 | Low (integration) | `Size` mixes units in one payload (`"305 KB"` vs raw bytes `"258846"`); `FileSize` is always raw bytes — consumers should use `FileSize`. | Claude | **New** |
| N-10 | Info | `F3B57C4F` `Documentdate` `2026-04-14T12:38:27.117Z` is exactly 4 h before its `DateCreated` `2026-04-14T16:38:27.117Z` — possibly US Eastern local time labelled `Z`. **Assumption**, one row only; confirm with server owner before raising. Both agents' payloads show the same values. | Claude | **New — needs confirmation** |
| N-11 | Info (ticket hygiene) | KS-979 description carries only the v1.4 (8-tool) supplement; KS-977/KS-978 carry v1.5. Both agents noted it. | Both | **Open — add v1.5 note** |
| N-12 | Info (report quality) | Third Test consolidated report lists First Test first doc as `84C6E63A-…`; it was `F3B57C4F-…` (`84C6E63A` created 2026-05-07). Verdict unaffected. | Claude | **Open — correct or annotate the Third Test file** |

*Cursor's per-ticket N-05 ("`totalRecords` remains 151") is merged into N-01 here to avoid clashing with KS-977's N-05.*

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
| Unauthorized user | Open | BLOCKED | BLOCKED | **BLOCKED** |

---

*Consolidated: 2026-11-04 · Sources: `KS-979 - Claude Result.md` (2026-11-04) · `KS-979 - Cursor Result.md` (2026-11-04) · Guide: dynamo-mcp-testing-guide_v1.5.md §5.3*
