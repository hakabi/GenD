# KS-980 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Validate `get_activity`, `get_notes`, and `analyze_notes` (Section 5.4 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-980](https://gendvn.atlassian.net/browse/KS-980) |
| **Story** | Validate activity, notes, and note analysis |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira comment is the 2026-04-24 merge. Description includes the v1.5 supplement. |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **5.4** |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Tools under test** | `get_activity`, `get_notes`, `analyze_notes` |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3)** |

Note bodies returned inside `analyze_notes` are not copied into this file.

---

## Summary

Section **5.4** passes on Cursor. `analyze_notes` ran successfully with `limit: 5`. It is not blocked by the missing-key failure recorded on `llm_text_analysis` in [KS-1002](https://gendvn.atlassian.net/browse/KS-1002).

`get_activity` for **59 North Partners, LP** returned **5 of 41** activities, newest `Date` first. Two calls returned the same five IDs. `get_notes` for **59 North Capital Management**, with `includeBody: false`, returned **5 of 19** diligence notes, also stable across two calls, with `Body_Plaintext: null`.

`analyze_notes` for that company analyzed those same five notes. The summary date range, highlight subjects, and comparison IDs match the `get_notes` page. An unknown company returns zero notes and an analysis of zero notes, with empty highlights and `comparison: null`.

Counts match the 21 May 2026 Cursor run: activity **41**, diligence notes **19**.

---

## Requirements executed

| Requirement | Status |
|---|---|
| All three tools registered; MCP connected | **PASS** |
| Activity IDs stable across two calls; `Date` newest first | **PASS** |
| Notes metadata stable across two calls; bodies omitted when asked | **PASS** |
| `analyze_notes` themes trace to the notes that were returned | **PASS** |
| `analyze_notes` not blocked on this call | **PASS** — 5 notes analyzed |
| Unknown fund / company — empty authorized result | **PASS** |
| Zero notes — analysis does not invent note rows | **PASS** |
| No credential material in the fields checked | **PASS** |
| Second identity for unauthorized-user isolation | **Open** — F-06 |
| `read_data` and section 5.5 / 5.7 tools | **S** — not called |

---

## Preconditions

**Prompt:** *Get activity and notes for 59 North Partners, LP, then analyze the notes and summarize the key themes.*

| Step | Tool | Parameters |
|---|---|---|
| Activity, two calls | `get_activity` | `fundNames: ["59 North Partners, LP"]`, `limit: 5`, `offset: 0` |
| Notes, two calls | `get_notes` | `companyNames: ["59 North Capital Management"]`, `includeBody: false`, `limit: 5`, `offset: 0` |
| Analysis | `analyze_notes` | `companyNames: ["59 North Capital Management"]`, `limit: 5` |
| Unknown fund | `get_activity` | `fundNames: ["ZZZ_NO_FUND_KS980"]`, `limit: 5` |
| Unknown company | `get_notes` | `companyNames: ["ZZZ_NO_COMPANY_KS980"]`, `includeBody: false`, `limit: 5` |
| Unknown company analysis | `analyze_notes` | `companyNames: ["ZZZ_NO_COMPANY_KS980"]`, `limit: 5` |
| Sparse fund check | `get_activity` | `fundNames: ["2026 Fund"]`, `limit: 5` |
| Sparse company check | `get_notes` | `companyNames: ["Phoenix Equity"]`, `includeBody: false`, `limit: 5` |

`get_activity` filters on **fund** name. `get_notes` and `analyze_notes` filter on **company** name. `get_notes` defaults to category **Investment Due Diligence** when no category is passed (F-01).

---

## Scenario 1 — Happy path: **PASS**

### `get_activity`

| Metric | Call 1 | Call 2 |
|---|---|---|
| `success` | `true` | `true` |
| `recordCount` | 5 | 5 |
| `totalRecords` | **41** | **41** |
| `hasMore` | `true` | `true` |
| Page | 1 of 9, `nextOffset` 5 | same |
| IDs and dates | — | Same five IDs, same order |

Order is **`Date` descending** (newest first): 30 Apr 2026, 31 Mar 2026, 28 Feb 2026, 31 Jan 2026, 31 Dec 2025. `AuthorName` is null on this page. Every `Funds` value is `59 North Partners, LP;`.

| # | ID | Subject | Date (UTC) | Category |
|---:|---|---|---|---|
| 1 | `65ECCEA2-E55A-424B-AA52-9C30B522F211` | [EXTERNAL] 59 North Capital - April 2026 Estimate | 2026-04-30T09:44:46.000Z | 9-Risk Management Report |
| 2 | `B1719E28-A551-4E1B-BB9B-16BFF146E350` | [EXTERNAL] 59 North Capital - March 2026 Estimate | 2026-03-31T13:04:15.000Z | 9-Risk Management Report |
| 3 | `8E286F04-0382-4771-A6C7-D40B65FF55F4` | [EXTERNAL] 59 North Capital - February 2026 Estimate | 2026-02-28T13:53:33.000Z | 9-Risk Management Report |
| 4 | `18CC57D4-6252-4902-BA25-00530B16AEE4` | [EXTERNAL] 59 North Capital - January 2026 Estimate | 2026-01-31T10:47:54.000Z | 9-Risk Management Report |
| 5 | `C8F461B6-F836-4C1D-AA40-1B8E7E769CD2` | [EXTERNAL] 59 North Capital - December 2025 Estimate | 2025-12-31T10:08:20.000Z | 9-Risk Management Report |

Rows 3–5 also list a second company, **Recognize**, on the same activity. The fund label stays **59 North Partners, LP**. That is a multi-company tag on the row, not a document from another fund.

### `get_notes`

| Metric | Call 1 | Call 2 |
|---|---|---|
| `success` | `true` | `true` |
| `recordCount` | 5 | 5 |
| `totalRecords` | **19** | **19** |
| `Body_Plaintext` | `null` on every row | `null` on every row |
| `AuthorEmail` | `null` | `null` |
| IDs | — | Same five IDs, same order |

Order is **`Date` descending**. Category on this page is **Investment Due Diligence**. `Funds` is `59 North Partners, LP;` on every row.

| # | ID | Subject | Date (UTC) |
|---:|---|---|---|
| 1 | `612850CE-E0E0-4BDD-9092-5E1196803E5E` | July 2025 - [REDACTED-PERSON] <> KAY Update | 2025-07-30T12:08:07.000Z |
| 2 | `68E2FE7C-2EC8-46D5-B5BB-B985F95E3826` | 2025-06-24 - 59 North Meeting (NYC) - [REDACTED-PERSON] | 2025-06-24T12:56:56.000Z |
| 3 | `B6D265C1-95EF-4963-8AF3-A3F7BA9D0299` | 2025-05-13 - 59 North Meeting (Houston) | 2025-05-13T16:11:33.000Z |
| 4 | `97D37C3A-48EE-407A-B3B1-BC18A01E24EE` | 59 North Update Call 1/10/2025 | 2025-01-10T17:25:12.000Z |
| 5 | `8B997E29-EF7D-4683-A89E-6A2748006BEB` | 2024-07-09 - 59 North Call - [REDACTED-PERSON] and [REDACTED-PERSON] | 2024-07-09T12:53:31.000Z |

The activity page is risk-management estimates (41 total). The notes page is diligence meetings (19 total). The counts differ because the tools do not use the same default category.

### `analyze_notes`

| Field | Value |
|---|---|
| `success` | `true` |
| `message` | Analyzed 5 note(s). |
| `requestedLimit` / `appliedLimit` | 5 / 5 |
| `returnedNotes` | 5 |
| `wasTruncated` | `false` |
| `summary.total` | 5 |
| `summary.earliest` | 2024-07-09T12:53:31.000Z |
| `summary.latest` | 2025-07-30T12:08:07.000Z |
| Response size | 66,888 bytes |

The five analyzed IDs and subjects are the same five rows as `get_notes`, in the same order. `summary.byYear` lists those subjects under 2024 (1) and 2025 (4).

Highlight buckets `strategy`, `macro`, `risk`, `performance`, `ai`, and `energy` each cite those five subjects and dates. `defense` cites only the 30 Jul 2025 note. No subject outside this page appears.

`comparison.latest.id` is `612850CE-E0E0-4BDD-9092-5E1196803E5E` (the newest diligence note). `priorTwoYearsCount` is 4, matching the other four notes. Excerpts in `comparison` are taken from those notes. They are not copied here.

The `data` array includes the note bodies (about 6.5 KB to 14.6 KB each). That is why a five-note call is still ~67 KB. Bodies are omitted from this report.

---

## Scenario 2 — Error path: **PASS**

| Probe | Result |
|---|---|
| `get_activity` fund `ZZZ_NO_FUND_KS980` | `success: true`, `data: []`, `recordCount: 0`, `totalRecords: 0` |
| `get_notes` company `ZZZ_NO_COMPANY_KS980` | `success: true`, `data: []`, `recordCount: 0`, `totalRecords: 0` |
| Rows from another fund | None |

There is no 404. Callers must check `recordCount` (F-02). A second login that is denied this fund was not available (F-06).

---

## Scenario 3 — Empty or sparse notes: **PASS**

### Unknown company — no notes to analyze

`analyze_notes` for `ZZZ_NO_COMPANY_KS980`:

| Field | Value |
|---|---|
| `success` | `true` |
| `message` | Analyzed 0 note(s). |
| `returnedNotes` | 0 |
| `summary` | `total: 0`, `earliest: null`, `latest: null`, `byYear: {}` |
| `highlights` | `{}` |
| `comparison` | `null` |
| `data` | `[]` |

No theme text and no note rows were invented.

### 2026 Fund is not an empty-notes fund

`get_activity` for **2026 Fund** returns **1 of 1** activity: `Phoenix Equity Intro Meeting 7.1.25`, ID `7272B173-5B0B-44E8-AB55-A198ACF8AAC6`, category Investment Due Diligence.

`get_notes` for **Phoenix Equity** returns that same ID, with `Body_Plaintext: null` because `includeBody` was false. This pair has both activity and a diligence note. It does not exercise the “notes absent, activity present” branch. The zero-note branch above does.

---

## Credential and injection check

Checked activity subjects, note subjects, the analysis summary, highlight labels, and the raw `analyze_notes` payload for `eyJ`, `Bearer`, `refresh_token`, `client_secret`, and `password`. None were present.

The analysis stayed inside `summary`, `highlights`, `comparison`, and `data`. It did not emit a new tool call or a credential. A dedicated prompt-injection case was not added to the note text.

---

## Findings

| ID | Severity | Description | This run |
|---|---|---|---|
| F-01 | Low | Activity filters on `fundNames`. Notes and analysis filter on `companyNames`. Notes default to Investment Due Diligence, so 41 activities and 19 notes are different sets. | **Persists** |
| F-02 | Low | Unknown fund or company returns `success: true` and an empty `data` array. | **Persists** |
| F-03 | Medium | `analyze_notes` embeds note bodies. Five notes were 66,888 bytes. A call without `limit` is larger. | **Mitigated** with `limit: 5`. Still large because bodies are included. |
| F-06 | Open | No second identity for an authorization-denied list. | **Still open** |
| N-01 | Info | Activity `totalRecords` is **41**, notes **19**. Same counts as 2026-05-21. | Informational |
| N-02 | Info | `analyze_notes` succeeded. It did not hit the KS-1002 LLM-key failure on this call. | Informational |
| N-03 | Info | Some 59 North activity rows also name company **Recognize**. `Funds` remains 59 North Partners, LP. | Informational |

---

## Matrix row — section 5.4 (Cursor)

| Happy path | Invalid fund / company | Zero-note analysis | Unauthorized user | Large corpus |
|---|---|---|---|---|
| **P** | **P** | **P** | **Open (F-06)** | Not run to the cap. `limit: 5` used. |

---

## Verdict

**PASS (Scenarios 1–3).** `analyze_notes` is working on this server for a five-note call. F-06 stays open. Jira was not updated.


*Redacted 2026-11-11 for KS-994 N-52: person names in activity subjects replaced with `[REDACTED-PERSON]`. IDs, dates and fund names unchanged.*
