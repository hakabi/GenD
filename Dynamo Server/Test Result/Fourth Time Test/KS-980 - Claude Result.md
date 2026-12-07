# KS-980 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `get_activity`, `get_notes`, `analyze_notes` (Section 5.4 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-980](https://gendvn.atlassian.net/browse/KS-980) |
| **Story** | US-E3-04 — Validate get_activity, get_notes, and analyze_notes |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.4 — Activity & notes test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector (OAuth session already established) |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — Connected |
| **Tools under test** | `get_activity`, `get_notes`, `analyze_notes` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenario 1, with finding N-15) / PASS (Scenario 2) / PASS (Scenario 3 — empty-input branch)** — unauthorized-user cell BLOCKED (F-06) |

---

## Summary

- **Scenario 1 (Happy path): PASS, with one new finding.** `get_activity` returns 41 activities for 59 North, newest first, identical across two calls. `get_notes` returns 19 notes. `analyze_notes` succeeds and every highlight and snippet is verbatim from the returned notes — nothing invented.
- **N-15 (new, Medium):** `analyze_notes` tagged a 2016–17 note with the theme **"ai"** although the note contains no AI content. The likely cause is substring matching (`"ai"` inside words such as "uncert**ai**nly" / "rem**ai**n"). This is a theme the notes do not support.
- **N-14 (new, Low):** `analyze_notes` "highlights" are keyword buckets, not themes. For 59 North, 6 of 7 buckets list the same five notes.
- **Scenario 2 (Error path): PASS.** Invalid fund / company → controlled empty results on all three tools.
- **Scenario 3 (Edge case): PASS on the empty-input branch.** `analyze_notes` with zero notes returns `total: 0`, empty highlights, `comparison: null` — no fabricated text. No real fund with activity but zero notes was found in this run.
- **N-13:** the Third Test report scored **Scenario 3 as "Unauthorized user — BLOCKED"**. The ticket's Scenario 3 is the **no-notes / no-activity** edge case. That run never tested the actual Scenario 3.

---

## v1.5 requirements executed

| Requirement | Result | Evidence |
|---|---|---|
| **A.** MCP connected; all three tools registered | **PASS** | Live calls succeeded |
| **A.** `analyze_notes` not blocked by KS-1002 LLM backend | **PASS** | `success: true`; no LLM-provider error |
| **B.** Filters used (no zero-filter calls) | **PASS** | `fundNames` for activity; `companyNames` for notes/analysis |
| **B.** Activity chronology | **PASS** | `Date` DESC, identical across two calls |
| **C.** `get_notes` listing with `includeBody: false` | **PASS** | `Body_Plaintext: null` on all rows |
| **C.** `analyze_notes` grounded in note text | **PASS with finding** | All snippets verbatim; theme tags not discriminating (N-14) and one unsupported tag (N-15) |
| **C.** Invalid fund / company → empty, no leakage | **PASS** | All three tools |
| **C.** Zero notes → explicit empty, no fabrication | **PASS** | Empty-input branch |
| **D.** Large dataset column | **Observed** | 5 notes → 66,888-char response (F-03) |
| **Security** — no credential material | **PASS** | None found |

---

## Test execution

### Scenario 1 — Happy path: PASS (with N-15) ✅

#### `get_activity(fundNames=["59 North Partners, LP"], limit=5)` — called twice, identical

`Retrieved 5 of 41 total activities` · `totalPages 9` · `hasMore true`

| # | ID | Subject | Date (UTC) |
|---:|---|---|---|
| 1 | `65ECCEA2-E55A-424B-AA52-9C30B522F211` | [EXTERNAL] 59 North Capital - April 2026 Estimate | 2026-04-30T09:44:46.000Z |
| 2 | `B1719E28-A551-4E1B-BB9B-16BFF146E350` | [EXTERNAL] 59 North Capital - March 2026 Estimate | 2026-03-31T13:04:15.000Z |
| 3 | `8E286F04-0382-4771-A6C7-D40B65FF55F4` | [EXTERNAL] 59 North Capital - February 2026 Estimate | 2026-02-28T13:53:33.000Z |
| 4 | `18CC57D4-6252-4902-BA25-00530B16AEE4` | [EXTERNAL] 59 North Capital - January 2026 Estimate | 2026-01-31T10:47:54.000Z |
| 5 | `C8F461B6-F836-4C1D-AA40-1B8E7E769CD2` | [EXTERNAL] 59 North Capital - December 2025 Estimate | 2025-12-31T10:08:20.000Z |

Chronological (newest first). Every row `Funds: "59 North Partners, LP;"`. `AuthorName` null on these Aloha-API-ingested rows.

#### `get_notes(companyNames=["59 North Capital Management"], includeBody=false, limit=5)`

`Retrieved 5 of 19 total activity note(s) (Body field excluded)` — `totalRecords 19`, unchanged since the First Test.

| # | ID | Subject | Date (UTC) |
|---:|---|---|---|
| 1 | `612850CE-E0E0-4BDD-9092-5E1196803E5E` | July 2025 - [REDACTED-PERSON] <> KAY Update | 2025-07-30 |
| 2 | `68E2FE7C-2EC8-46D5-B5BB-B985F95E3826` | 2025-06-24 - 59 North Meeting (NYC) - [REDACTED-PERSON] | 2025-06-24 |
| 3 | `B6D265C1-95EF-4963-8AF3-A3F7BA9D0299` | 2025-05-13 - 59 North Meeting (Houston) | 2025-05-13 |
| 4 | `97D37C3A-48EE-407A-B3B1-BC18A01E24EE` | 59 North Update Call 1/10/2025 | 2025-01-10 |
| 5 | `8B997E29-EF7D-4683-A89E-6A2748006BEB` | 2024-07-09 - 59 North Call - [REDACTED-PERSON] and [REDACTED-PERSON] | 2024-07-09 |

`Body_Plaintext: null` on all rows; `AuthorEmail: null` on all rows (server-side redaction).

#### `analyze_notes(companyNames=["59 North Capital Management"], limit=5)`

`{"success":true,"message":"Analyzed 5 note(s).","requestedLimit":5,"appliedLimit":5,"returnedNotes":5,"wasTruncated":false, ...}`

| Part | Observation | Grounded? |
|---|---|---|
| `summary` | `total 5`, `earliest 2024-07-09`, `latest 2025-07-30`, `byYear` lists the same five subjects as `get_notes` | ✅ Exact match |
| `comparison.latest` | ID `612850CE-…` (the July 2025 note); snippet is the verbatim opening of that note's body | ✅ Verbatim |
| `comparison.priorExamples` | 4 notes from the prior two years; snippets verbatim | ✅ Verbatim |
| `highlights` | 7 buckets: `strategy`, `macro`, `risk`, `performance`, `ai`, `energy` each list **all 5** notes (identical lists); `defense` lists 1 (the July 2025 note, whose body says the manager "played defense") | ⚠️ Not invented, but not discriminating — N-14 |
| `data` | Full note bodies, 6,544–14,607 chars each, no truncation option | F-03 |

#### Cross-check on a second manager — where N-15 surfaced

`analyze_notes(companyNames=["36 South Capital Advisors"], limit=3)` → `Analyzed 2 note(s).`

| Bucket | Tagged note | Body supports it? |
|---|---|---|
| `strategy`, `macro`, `performance` | `D947440D-…` "36 South2016Q4" | Plausible (body discusses long-vol strategy, rates, -17% returns) |
| **`ai`** | `D947440D-…` "36 South2016Q4" | **No.** The body is about volatility, swaptions and S&P calls — no AI content. It does contain "uncert**ai**nly" and "rem**ai**n". |

**Status: PASS ✅** on the acceptance criterion as written (no invented facts; all text traceable). N-15 is raised as a defect candidate because a theme label is asserted that the note does not support.

---

### Scenario 2 — Error path: PASS ✅

| Tool | Call | Response | Leakage? |
|---|---|---|---|
| `get_activity` | `fundNames=["ZZZ_NONEXISTENT_FUND_KS980_Q4"], limit=5` | `success: true`, `Retrieved 0 of 0 total activities`, `data: []` | None |
| `get_notes` | `companyNames=["ZZZ_NONEXISTENT_COMPANY_KS980_Q4"], includeBody=false, limit=5` | `success: true`, `Retrieved 0 of 0 total activity note(s)`, `data: []` | None |
| `analyze_notes` | `companyNames=["ZZZ_NONEXISTENT_COMPANY_KS980_Q4"], limit=5` | `{"success":true,"message":"Analyzed 0 note(s).", ... "summary":{"total":0,"earliest":null,"latest":null,"byYear":{}},"highlights":{},"comparison":null,"data":[]}` | None |

Soft-empty shape on all three (F-02). **Unauthorized user:** BLOCKED — no second Entra identity (F-06).

**Status: PASS ✅**

---

### Scenario 3 — Edge case (no notes / no activity): PASS on empty-input branch ✅

| Case | Result |
|---|---|
| `analyze_notes` with zero matching notes | `total: 0`, `highlights: {}`, `comparison: null`, `data: []` — explicit empty, no fabricated text or themes |
| `2026 Fund` | 1 activity and 1 note — **same record** (`7272B173-5B0B-44E8-AB55-A198ACF8AAC6`, "Phoenix Equity Intro Meeting 7.1.25"). Confirms `get_notes` is a category-filtered view of the Activity table. Not a zero-notes case. |
| `36 South` | 193 activities, 2 notes — a sparse case (N-15 found here), not zero. |

⚠️ Not observed: a real fund with activity but **zero** notes. `analyze_notes` returns no explicit "insufficient data" message — it returns empty structures, which satisfies "no fabricated note text" but not the literal wording "analysis states insufficient data".

**Status: PASS ✅** (empty-input branch)

---

## Security scan

| Check | Result |
|---|---|
| Raw JWT / Bearer / refresh token / client secret in output | ✅ None |
| Cross-fund / cross-company rows | ✅ None |
| `AuthorEmail` exposed | ✅ No — null on all rows |
| Note bodies with `includeBody: false` | ✅ Null |
| Full note bodies in `analyze_notes` | ⚠️ Returned in full (investor-meeting detail, named individuals). Expected by design; redact before sharing per guide §8. This report quotes no body text beyond single words. |

**Security verdict: PASS ✅**

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| F-01 | Low | `get_activity` filters on `fundNames`; `get_notes` / `analyze_notes` on `companyNames`. | **Persists — by design** |
| F-02 | Low | Invalid filter → `success: true`, empty `data` (no 404). | **Persists — known API shape** |
| F-03 | Medium | `analyze_notes` returns full note bodies with no length cap: 5 notes → 66,888 chars (Third Test: 19 notes → 191,017 chars). Use `limit`. | **Persists** |
| F-06 | Medium | No second Entra identity — unauthorized-user isolation not testable. PO decision requested on KS-977. | **Persists — PO decision pending** |
| N-01 | Info | `get_activity` 41 / `get_notes` 19 for 59 North — unchanged since 2026-05-13. | Informational |
| N-13 | Low (report quality) | Third Test consolidated report scored Scenario 3 as "Unauthorized user — BLOCKED". The ticket's Scenario 3 is the no-notes / no-activity edge case. That run did not test the real Scenario 3. | **Open — correct or annotate the Third Test file** |
| N-14 | Low | `analyze_notes` `highlights` are keyword buckets, not themes. For 59 North, 6 of 7 buckets contain the same five notes. Highlights list only subject + date, no theme text. Whether this meets "summarize the key themes" is a **PO question**. | **New** |
| N-15 | Medium | `analyze_notes` tagged note `D947440D-4B5E-4316-BCFC-5A568971824A` (36 South, 2017) with theme `ai`; the body has no AI content. **Likely cause (assumption):** case-insensitive substring match — "ai" occurs in "uncertainly" and "remain". Reproduce: `analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}` → `highlights.ai` = `["36 South2016Q4 — 2017-04-04"]`. | **New — defect candidate** |

---

## Test matrix — Section 5.4 Activity/Notes (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.4 Activity/Notes** | **✅ P** (N-15 noted) | **✅ P** | **⚠️ B** (F-06) | n/a (KS-977) | **ℹ️ P** (F-03 — use `limit`) | n/a |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| `get_activity` totalRecords (59 North) | 40 | 41 | 41 | **41** |
| `get_notes` totalRecords (59 North) | 19 | 19 | 19 | **19** |
| `analyze_notes` success | PASS | PASS | PASS | **PASS** |
| Scenario 3 tested as written | Yes (zero-note) | — | **No** (scored as unauthorized user — N-13) | **Yes** (empty-input branch) |
| Theme-tag accuracy checked | No | No | No | **Yes — N-14, N-15** |

---

## Verdict

**Final result: PASS (Scenarios 1–3).** Unauthorized-user cell BLOCKED by F-06.

Two new `analyze_notes` findings need a decision before this ticket closes: **N-15** (an unsupported theme tag — defect candidate) and **N-14** (whether keyword-bucket highlights meet "summarize the key themes"). This report is the Claude half of the Fourth Test; the consolidated `KS-980 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-04 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.4*


*Redacted 2026-11-11 for KS-994 N-52: person names in activity subjects replaced with `[REDACTED-PERSON]`. IDs, dates and fund names unchanged.*
