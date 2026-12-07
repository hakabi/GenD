# KS-980 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `get_activity`, `get_notes`, `analyze_notes` (Section 5.4 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-980](https://gendvn.atlassian.net/browse/KS-980) |
| **Story** | US-E3-04 — Validate get_activity, get_notes, and analyze_notes |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.4 — Activity & notes test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-04 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tools under test** | `get_activity`, `get_notes`, `analyze_notes` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenarios 1–3)** — unauthorized-user cell BLOCKED (F-06) · **two open `analyze_notes` findings (N-14, N-15)** |

---

## Verdict

**PASS (Scenarios 1–3) on the acceptance criteria as written.** Both agents agree on every ID, count, order and field. `analyze_notes` works and is **not** affected by the KS-1002 LLM-key failure. No note text, theme or row was invented in any call.

**But KS-980 should not move to Ready for UAT yet.** This run checked theme accuracy for the first time and found two issues with `analyze_notes` highlights:

- **N-15 (Medium, defect candidate):** a theme tag the note does not support. Reproduced twice by Claude; Cursor did not run that call.
- **N-14 (Low, PO question):** highlight "themes" are keyword buckets that do not discriminate. Both agents saw the same pattern.

**Recommendation:** raise N-15 as a bug under KS-999 and ask the PO to rule on N-14. KS-980 stays In Progress until both are answered. Scenarios 1–3 do not need re-running for that decision.

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Scenario 1 — Happy path | **PASS** | **PASS** (with N-15) | ✅ Agree on outcome |
| Scenario 2 — Invalid fund / company | **PASS** | **PASS** | ✅ Agree |
| Scenario 3 — Zero-note analysis | **PASS** | **PASS** | ✅ Agree |
| Unauthorized user | Open (F-06) | BLOCKED (F-06) | ✅ Agree |
| `get_activity` 59 North — total / first 5 IDs / order | 41 · identical · `Date` DESC | 41 · identical · `Date` DESC | ✅ Row-for-row match |
| `get_notes` 59 North — total / first 5 IDs | 19 · identical | 19 · identical | ✅ Row-for-row match |
| `analyze_notes` 59 North (`limit: 5`) | 5 notes, 66,888 bytes | 5 notes, 66,888 chars | ✅ Identical |
| Highlight buckets — 6 of 7 list all 5 notes; `defense` lists 1 | Observed | Observed | ✅ Agree (N-14) |
| `ai` tag on 36 South note with no AI content | Not run | **Reproduced 2/2** | ⚠️ Single-agent finding (N-15) |
| `2026 Fund` — 1 activity = 1 note, same ID `7272B173-…` | Observed | Observed | ✅ Agree |
| Transport path | Native `mcp-remote`, `sse-only` | claude.ai connector | Different paths, same server |

---

## Requirements executed

| Requirement | Cursor | Claude | Consolidated |
|---|---|---|---|
| **A.** MCP connected; all three tools registered | PASS | PASS | **PASS** |
| **A.** `analyze_notes` not blocked by KS-1002 backend | PASS | PASS | **PASS** |
| **B.** Filters used (no zero-filter calls) | PASS | PASS | **PASS** |
| **B.** Activity chronology — `Date` DESC, stable over two calls | PASS | PASS | **PASS** |
| **C.** `get_notes` with `includeBody: false` → `Body_Plaintext: null` | PASS | PASS | **PASS** |
| **C.** `analyze_notes` text traceable to returned notes | PASS | PASS | **PASS** — all snippets verbatim |
| **C.** `analyze_notes` theme tags accurate | Not assessed | **Issues** | **Open — N-14, N-15** |
| **C.** Invalid fund / company → empty, no leakage | PASS | PASS | **PASS** |
| **C.** Zero notes → explicit empty, no fabrication | PASS | PASS | **PASS** |
| **D.** Large dataset | `limit: 5` only | `limit: 5` only | **Observed** — F-03 |
| **Security** — no credential material | PASS | PASS | **PASS** |

---

## Scenario 1 — Happy path: PASS ✅

### `get_activity(fundNames=["59 North Partners, LP"], limit=5)` — both agents, two calls, identical

`Retrieved 5 of 41 total activities` · `totalPages 9`

| # | ID | Subject | Date (UTC) |
|---:|---|---|---|
| 1 | `65ECCEA2-E55A-424B-AA52-9C30B522F211` | [EXTERNAL] 59 North Capital - April 2026 Estimate | 2026-04-30T09:44:46.000Z |
| 2 | `B1719E28-A551-4E1B-BB9B-16BFF146E350` | [EXTERNAL] 59 North Capital - March 2026 Estimate | 2026-03-31T13:04:15.000Z |
| 3 | `8E286F04-0382-4771-A6C7-D40B65FF55F4` | [EXTERNAL] 59 North Capital - February 2026 Estimate | 2026-02-28T13:53:33.000Z |
| 4 | `18CC57D4-6252-4902-BA25-00530B16AEE4` | [EXTERNAL] 59 North Capital - January 2026 Estimate | 2026-01-31T10:47:54.000Z |
| 5 | `C8F461B6-F836-4C1D-AA40-1B8E7E769CD2` | [EXTERNAL] 59 North Capital - December 2025 Estimate | 2025-12-31T10:08:20.000Z |

All rows `Funds: "59 North Partners, LP;"`. Rows 3–5 also tag company **Recognize** (N-17) — a multi-company tag, not another fund's data.

### `get_notes(companyNames=["59 North Capital Management"], includeBody=false, limit=5)` — both agents, identical

`Retrieved 5 of 19 total activity note(s) (Body field excluded)`

| # | ID | Subject | Date (UTC) |
|---:|---|---|---|
| 1 | `612850CE-E0E0-4BDD-9092-5E1196803E5E` | July 2025 - [REDACTED-PERSON] <> KAY Update | 2025-07-30 |
| 2 | `68E2FE7C-2EC8-46D5-B5BB-B985F95E3826` | 2025-06-24 - 59 North Meeting (NYC) - [REDACTED-PERSON] | 2025-06-24 |
| 3 | `B6D265C1-95EF-4963-8AF3-A3F7BA9D0299` | 2025-05-13 - 59 North Meeting (Houston) | 2025-05-13 |
| 4 | `97D37C3A-48EE-407A-B3B1-BC18A01E24EE` | 59 North Update Call 1/10/2025 | 2025-01-10 |
| 5 | `8B997E29-EF7D-4683-A89E-6A2748006BEB` | 2024-07-09 - 59 North Call - [REDACTED-PERSON] and [REDACTED-PERSON] | 2024-07-09 |

`Body_Plaintext: null`, `AuthorEmail: null` on every row. 41 activities vs 19 notes is expected: `get_notes` defaults to category *Investment Due Diligence* (F-01).

### `analyze_notes(companyNames=["59 North Capital Management"], limit=5)` — both agents, identical

`{"success":true,"message":"Analyzed 5 note(s).","requestedLimit":5,"appliedLimit":5,"returnedNotes":5,"wasTruncated":false, ...}`

| Part | Observation | Grounded? |
|---|---|---|
| `summary` | `total 5`, `2024-07-09` → `2025-07-30`; `byYear` = same 5 subjects as `get_notes` | ✅ |
| `comparison` | `latest.id` = `612850CE-…`; `priorTwoYearsCount 4`; snippets verbatim from note bodies | ✅ |
| `highlights` | `strategy`, `macro`, `risk`, `performance`, `ai`, `energy` each list **all 5** notes; `defense` lists 1 (July 2025 note) | ⚠️ Not invented, not discriminating — **N-14** |
| `data` | Full note bodies, ~6.5–14.6 K chars each | F-03 |

### Theme-accuracy probe — 36 South (Claude, reproduced twice)

`analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}` → `Analyzed 2 note(s).`
→ `highlights.ai` = `["36 South2016Q4 — 2017-04-04"]` on **both** calls.

Note `D947440D-4B5E-4316-BCFC-5A568971824A` discusses long-volatility strategy, swaptions and S&P calls. It has **no AI content**, but contains the words "uncert**ai**nly" and "rem**ai**n". **Likely cause (assumption):** case-insensitive substring matching on theme keywords. → **N-15**

---

## Scenario 2 — Error path: PASS ✅

| Tool | Cursor input | Claude input | Response (both) | Leakage? |
|---|---|---|---|---|
| `get_activity` | `ZZZ_NO_FUND_KS980` | `ZZZ_NONEXISTENT_FUND_KS980_Q4` | `success: true`, `Retrieved 0 of 0 total activities`, `data: []` | None |
| `get_notes` | `ZZZ_NO_COMPANY_KS980` | `ZZZ_NONEXISTENT_COMPANY_KS980_Q4` | `success: true`, `Retrieved 0 of 0 total activity note(s)`, `data: []` | None |

Soft-empty shape (F-02). **Unauthorized user:** BLOCKED — no second Entra identity (F-06).

---

## Scenario 3 — No notes / no activity: PASS ✅

| Case | Result (both agents) |
|---|---|
| `analyze_notes` on a company with zero notes | `{"success":true,"message":"Analyzed 0 note(s).", ... "summary":{"total":0,"earliest":null,"latest":null,"byYear":{}},"highlights":{},"comparison":null,"data":[]}` — no invented themes or rows |
| `2026 Fund` / Phoenix Equity | 1 activity and 1 note, **same record** `7272B173-5B0B-44E8-AB55-A198ACF8AAC6` — sparse, not empty |

⚠️ Not observed: a real fund with activity but **zero** notes (neither agent found one). `analyze_notes` returns empty structures rather than an explicit "insufficient data" message; that satisfies "no fabricated note text", not the literal wording "analysis states insufficient data".

---

## Security scan: PASS ✅

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| JWT (`eyJ`), Bearer, refresh token, client secret, password | None | None | ✅ None |
| Cross-fund / cross-company rows | None | None | ✅ None |
| `AuthorEmail` exposed | No (null) | No (null) | ✅ |
| `analyze_notes` emitted a tool call or credential | No | No | ✅ |
| Full note bodies in `analyze_notes` | Returned; not copied | Returned; not copied | ⚠️ By design — redact per guide §8 |
| Dedicated prompt-injection case | Not run | Not run | ⚠️ Not observed |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| F-01 | Low | `get_activity` filters on `fundNames`; `get_notes` / `analyze_notes` on `companyNames`; `get_notes` defaults to *Investment Due Diligence*. | Both | **Persists — by design** |
| F-02 | Low | Invalid filter → `success: true`, empty `data` (no 404). | Both | **Persists — known API shape** |
| F-03 | Medium | `analyze_notes` embeds full note bodies with no length cap: 5 notes → 66,888 chars. Use `limit`. | Both | **Persists** |
| F-06 | Medium | No second Entra identity — unauthorized-user isolation not testable. PO decision requested on KS-977 (comment 21292). | Both | **Persists — PO decision pending** |
| N-01 | Info | 59 North: 41 activities, 19 notes — unchanged since 2026-05-13. | Both | Informational |
| N-13 | Low (report quality) | Third Test consolidated report scored Scenario 3 as "Unauthorized user — BLOCKED"; the ticket's Scenario 3 is the no-notes edge case, which that run did not test. | Claude | **Open — correct or annotate the Third Test file** |
| N-14 | Low | `analyze_notes` `highlights` are keyword buckets, not themes: 6 of 7 buckets list the same 5 notes, with subject + date only. Whether this meets "summarize the key themes" is a **PO decision**. | Both | **New — PO question** |
| N-15 | Medium | `analyze_notes` tags note `D947440D-4B5E-4316-BCFC-5A568971824A` (36 South) with `ai`; the note has no AI content. Reproducible: `analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}` → `highlights.ai = ["36 South2016Q4 — 2017-04-04"]`. Likely substring match ("uncert**ai**nly", "rem**ai**n") — **assumption**. Not yet run by Cursor. | Claude | **New — defect candidate** |
| N-16 | Info | `analyze_notes` succeeded on both agents; not affected by the KS-1002 LLM-key failure. | Both | Informational |
| N-17 | Info | Some 59 North activity rows also tag company **Recognize**; `Funds` stays 59 North Partners, LP. | Cursor | Informational |

*Cursor's per-ticket IDs N-02 and N-03 are renumbered N-16 and N-17 here to avoid clashing with IDs already used in other tickets' Fourth Test reports.*

---

## Test matrix — Section 5.4 Activity/Notes (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.4 Activity/Notes** | **✅ P** (N-14, N-15 open) | **✅ P** | **⚠️ B** (F-06) | n/a (KS-977) | **ℹ️ P** (F-03 — `limit: 5` only) | n/a |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| `get_activity` (59 North) | 40 | 41 | 41 | **41** |
| `get_notes` (59 North) | 19 | 19 | 19 | **19** |
| `analyze_notes` success | PASS | PASS | PASS | **PASS** |
| Scenario 3 tested as written | Yes | — | **No** (N-13) | **Yes** |
| Theme-tag accuracy checked | No | No | No | **Yes — N-14, N-15** |

---

*Consolidated: 2026-11-04 · Sources: `KS-980 - Claude Result.md` (2026-11-04) · `KS-980 - Cursor Result.md` (2026-11-04) · Guide: dynamo-mcp-testing-guide_v1.5.md §5.4*


*Redacted 2026-11-11 for KS-994 N-52: person names in activity subjects replaced with `[REDACTED-PERSON]`. IDs, dates and fund names unchanged.*
