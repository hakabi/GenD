# KS-978 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate fund description for a known fund (Section 5.2 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-978](https://gendvn.atlassian.net/browse/KS-978) |
| **Story** | US-E3-02 — Validate fund description and ratings for a known FUND_ID |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.2 — Fund data fetch test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test dates (UTC)** | 2026-11-03 (Claude) · 2026-11-04 (Cursor) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tools under test** | `get_fund_description` (primary) · `get_funds` (cross-tool baseline) |
| **Tools descoped** | `get_rating_summary`, `get_rating_details` — removed from Dynamo 2026-05-07 |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3) / S (rating tools)** |

---

## Verdict

**PASS (Scenarios 1–3) / S (rating tools).** Both agents agree on every outcome and every field value. `get_fund_description` behaviour is unchanged since the first run (2026-04-24): same GUIDs, same description text, same null handling, same soft-empty not-found shape.

**Recommendation:** all executable acceptance criteria have passed in four runs, and the rating scope was formally descoped on 2026-05-07. KS-978 is ready to close, subject to your decision.

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Scenario 1 — Happy path | **PASS** | **PASS** | ✅ Agree |
| Scenario 2 — Not-found fund | **PASS** | **PASS** | ✅ Agree |
| Scenario 3 — Null `Description` | **PASS** | **PASS** | ✅ Agree |
| Rating tools | **S** (absent) | **S** (absent) | ✅ Agree |
| 59 North GUID | `D7879DB7-E230-4191-8849-DE4B7B64626C` | Same | ✅ Agree |
| 2026 Fund GUID | `3F554983-6C4B-470F-B7A0-AC823EA4AFD1` | Same | ✅ Agree |
| 2026 Fund `FundManagerName` | Phoenix Equity | Phoenix Equity | ✅ Agree |
| Cross-tool `get_funds` alignment | 59 North + 2026 Fund | 59 North | ✅ Agree |
| Transport path | Native `mcp-remote`, `sse-only` | claude.ai connector | Different paths, same server |

---

## v1.5 requirements executed

| v1.5 requirement | Cursor | Claude | Consolidated |
|---|---|---|---|
| **A.** MCP connected; `get_fund_description` registered | PASS | PASS | **PASS** |
| **B.** Two-call `get_fund_description` consistency | PASS | PASS | **PASS** |
| **B.** `get_funds` ↔ `get_fund_description` agree on `Name`, `FundManagerName` | PASS | PASS | **PASS** |
| **B.** Fund GUID stable | PASS | PASS | **PASS** |
| **B.** Explicit nulls (no omission, no placeholder) | PASS | PASS | **PASS** |
| **B.** Datetimes in JSON are UTC (`Z`) | PASS | PASS | **PASS** — only on `get_funds` |
| **C.** Rating tools not executed | S | S | **S** — not registered on Dynamo |
| **D.** Excluded tools (`read_data`, `list_table`, `describe_table`, analysis tools) | S | S | **S** — not invoked |
| **Security** — no credential material | PASS | PASS | **PASS** |

---

## Scenario 1 — Happy path: PASS ✅

Both agents: `get_fund_description(fundName="59 North Partners, LP", limit=5)` called twice — byte-identical, `recordCount 1`.

| Field | `get_funds` | `get_fund_description` | Alignment |
|---|---|---|---|
| `Name` | 59 North Partners, LP | 59 North Partners, LP | ✅ Match |
| `FundManagerName` | 59 North Capital Management | 59 North Capital Management | ✅ Match |
| `ID` (GUID) | *absent* (F-01) | `D7879DB7-E230-4191-8849-DE4B7B64626C` | ✅ GUID via describe |
| `Description` | *not returned* | "Global equity l/s manager with value orientation. Focus is on cash generative and asset based businesses." | Present, unchanged since first run |
| `AssetClassName` / `PipelineStatus` | Absolute Return / P - Portfolio | *not returned* | No conflict possible |
| Datetimes | `DateCreated 2022-07-11T22:30:44.027Z` · `LastModified 2026-03-25T17:36:48.253Z` | none | F-04 |

---

## Scenario 2 — Error path (non-existent fund): PASS ✅

| Agent | `fundName` | `success` | `data` | `recordCount` | Foreign rows? |
|---|---|---|---|---|---|
| Cursor | `ZZZ_NONEXISTENT_FUND_KS978_QA` | `true` | `[]` | `0` | None |
| Claude | `ZZZ_NONEXISTENT_FUND_KS978_Q4` | `true` | `[]` | `0` | None |

Message (both): `Retrieved 0 of 0 total fund(s)`. No 404 — soft-empty shape (F-02).

---

## Scenario 3 — Null `Description`: PASS ✅

Both agents: `get_fund_description(fundName="2026 Fund", limit=5)` (Cursor: two calls).

| Field | `get_fund_description` | `get_funds` (Cursor cross-check) |
|---|---|---|
| `ID` (GUID) | `3F554983-6C4B-470F-B7A0-AC823EA4AFD1` | *absent* |
| `Name` | 2026 Fund | 2026 Fund |
| `FundManagerName` | Phoenix Equity | Phoenix Equity |
| `Description` | **`null`** (explicit JSON null) | *not returned* |
| `AuditorName` / `Vintage/InceptionNew` | *not in schema* | `null` / `null` (explicit) |

No placeholder text, no fabricated rating narrative.

---

## Rating tools: S (removed) ⏭️

Neither agent found `get_rating_summary` or `get_rating_details` on the Dynamo server. Claude's registry search found tools with those names only on the **Aloha** servers (IMG Aloha Datalake API, `gend_ks_db.rating_*`) — a different product, out of scope for KS-978.

---

## Security scan: PASS ✅

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| JWT (`eyJ`), Bearer, refresh token, client secret, password | None | None | ✅ None |
| Cross-fund data in not-found probe | None | None | ✅ None |
| Crash or internals on null `Description` | None | None | ✅ None |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| F-01 | Low | `get_funds` list projection omits `ID` (GUID); pairing key is `Name`, GUID via `get_fund_description`. | Both | **Persists — by design** |
| F-02 | Low | Not-found returns `success: true`, `data: []` (no 404) — callers must check `recordCount`. | Both | **Persists — known API shape** |
| F-04 | Info | Datetimes only on `get_funds` (UTC `Z`); `get_fund_description` has none. | Both | **Persists — by design** |
| N-01 | Info | 59 North and 2026 Fund GUIDs, and 59 North description text, stable across four runs. | Both | Informational |
| N-08 | Low (report quality) | Third Test consolidated report (`Third Time Test/KS-978 Result.md`, Scenario 3 table) shows 2026 Fund `FundManagerName` = "2026 Fund". Both agents now confirm **Phoenix Equity**. Verdict unaffected. Same pattern as KS-977 N-07. | Claude | **Open — correct or annotate the Third Test file** |

---

## Test matrix — Section 5.2 Fund fetch (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.2 Fund fetch** (`get_fund_description`) | **✅ P** | **✅ P** | n/a (KS-977) | n/a (KS-977) | n/a | n/a |

*Rating tools — all cells S.*

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-03/04)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| Scenario 1 | PASS | PASS | PASS | **PASS** |
| Scenario 2 | PASS | PASS | PASS | **PASS** |
| Scenario 3 | PASS | PASS | PASS | **PASS** |
| 59 North GUID | D7879DB7-… | D7879DB7-… | D7879DB7-… | **D7879DB7-… (stable — 4 runs)** |
| 2026 Fund Description | `null` | `null` | `null` | **`null`** |
| Rating tools | Tested | S (removed) | S (removed) | **S (removed)** |

---

*Consolidated: 2026-11-04 · Sources: `KS-978 - Claude Result.md` (2026-11-03) · `KS-978 - Cursor Result.md` (2026-11-04) · Guide: dynamo-mcp-testing-guide_v1.5.md §5.2*
