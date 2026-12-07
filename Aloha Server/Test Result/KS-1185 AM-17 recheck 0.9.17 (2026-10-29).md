# KS-1185 (AM-17) — Datalake payload discipline and error hygiene, two-client recheck on 0.9.17

**Verdict: PASS. 4 of 5 ACs pass live on both clients. AC1 can't be proven on live data and was accepted on the dev's unit test (Option A, BA decision 2026-10-30).** Posted as KS-1185 comment `21269` (2026-10-30 03:22Z). Description updated with all ACs ticked; ticket moved To Do → **Ready for UAT** on 2026-10-30, on the BA's approval.

| AC | Bug | Claude Code | Cursor | Verdict |
|---|---|---|---|---|
| 1. `truncated: true` when the 1000-row cap is hit | KS-1092 | Not testable live | Not testable live | **Not testable live.** The flag was honest on all 17 success calls |
| 2. All four tools cap bytes and report honestly | KS-1093 | Pass | Pass | **Pass** |
| 3. `describe_table` invalid input sanitized | KS-1095 | Pass | Pass | **Pass** (`describe_table`, `get_data`) |
| 4. `list_tables` invalid `db_name` structured | KS-1140 | Pass | Pass | **Pass** |
| 5. Not-found is not `status: success` | NEW-40 | Pass, 4 tools | Pass, 4 tools | **Pass** |

**The two clients agree on every overlapping call:** same error strings, same row counts, same byte sizes. Cursor no longer wraps errors as `status: success`, which was the historical Cursor-only defect.

## Decision — AC1 (KS-1092 row cap): Option A chosen 2026-10-30

**The 1000-row branch can't be reached through `get_data` on this datalake.**
- `get_data` is `SELECT *`, and every row carries its JSON key names.
- 120,000 B ÷ 1000 rows = **120 B/row**, and no table tried comes in under that. The narrowest, `returns_preks` with 4 columns, still averages about 120.2 B/row at its best filter.
- Across 8 tables and 17 success calls, the closest approach was 996 rows.

**What is proven:** `truncated` is honest. It's `true` on every byte-capped call and `false` on every call that returned all its rows.

**The 09-28 FAIL on KS-1092 (comment 21070) was the byte cap, not a false flag.**
- `fund_ror` stopped at 448 rows / 119,771 B.
- `fund_manager` (81 columns) stopped at 44 rows / 118,147 B, against 702 rows in the table.

| Option | Effect |
|---|---|
| **A. Close AC1 on code-level evidence** (recommended) | The dev's `test_get_data_truncated_true_when_row_cap_is_hit` (KS-1092 comment 21024) covers the branch. Live honesty is proven on both clients. KS-1185 can close now |
| B. Ask the dev for a live path | A narrow fixture table (≤2 short columns, >1000 rows) or a test-env byte-cap override. Proves the branch end-to-end, but costs a dev change for a branch that production traffic can't reach either |

Option B points at a design question: under a 120 KB byte cap, `get_data`'s 1000-row cap is effectively dead code. Worth raising with the PO, but it isn't a defect against this AC.

## Residual — `show_schemas` unknown catalog leaks a raw backend body

Reproduced on both clients, with the same string:

```json
{"catalog":"no_such_catalog_qa4"}
```
→ `status: error` · `Unexpected non-list response for schema='information_schema': {"message": "Unsupport 'SHOW SCHEMAS FROM no_such_catalog_qa4' statement as query"}`

- **It leaks internals:** Python-internal wording, the connection schema, and the datalake API's raw JSON body.
- **It's misleading:** `catalog: "system"` works (→ 4 schemas). The real cause is that the catalog doesn't exist.
- **It's a residual of KS-1095, not a new finding.** Comment 21100 names `show_schemas` in the group scope. KS-1095 is now sanitized on 2 of its 3 tools.
- **No NEW-ID assigned.** If it's filed separately later, the next free ID is **NEW-62**. The register (`03_Aloha_MCP_Findings.md`) still says NEW-57, but NEW-57…61 are reserved by the 10-21 drafts (`Harness/Documents/06_Agent_Drafts/tickets/2026-10-21_ks-1066-reverification_tickets.md`), whose register edit was never applied. The all-findings report's NEW-47 is also stale. *(Corrected 2026-10-30.)*
- **Fix lead:** `list_tables` already pre-checks the name and returns a house-format message. `show_schemas` needs the same for `catalog`.

## Observations

- **Engine positions still appear** (`line 1:1:`, `line 1:30:`, `line 1:46:`). Harmless, and not counted against AC3.
- **`truncated` doesn't say which cap fired.** A 44-row and a 996-row result look the same. S4 note, not an AC failure.
- **What `byte_limit` measures:** about Python's default `json.dumps` of the rows, with spaces.

## Not covered

- **The KS-1092 1000-row branch.** See the decision above.
- **Byte-cap behaviour on `describe_table` and `list_tables`.** Their results are too small to trigger it.
- **Server-side logs.**

---

## Appendix — evidence

| | Claude Code half | Cursor half |
|---|---|---|
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector | Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP |
| **Run window** | 2026-10-29 04:10:46Z → 04:15Z | 2026-10-29 04:22:43Z → 04:25:37Z |
| **Source** | This file (Claude half, merged) | `Harness/Documents/06_Agent_Drafts/tickets/2026-10-29_ks-1185-am-17-cursor-recheck.md` |

Both runs: build `0.9.17`, healthy, 37 tools · endpoint `https://mcp.conceptia.com/aloha/mcp` (test environment) · read-only, envelope metadata only, no row bodies copied.

### C1 — KS-1092 / KS-1093 `get_data` truncation calls

Rows bytes = `len(json.dumps(rows).encode())` on the saved envelope. **CC** = Claude Code, **Cu** = Cursor.

| Table · `filter_cond` | row_count | truncated | Rows bytes | B/row | Cap | Client |
|---|---|---|---|---|---|---|
| `solovis.returns_preks` · none | 972 | true | 119,772 | 123.2 | byte | CC, Cu |
| `solovis.returns_preks` · `ror_value IS NULL OR ror_value = round(ror_value, 4)` | 990 | true | 119,687 | 120.9 | byte | CC |
| `solovis.returns_preks` · `ror_value = round(ror_value, 3)` | 996 | true | 119,736 | 120.2 | byte | CC, Cu |
| `solovis.returns_preks` · `ror_value = round(ror_value, 3) AND length(entity_id) <= 3` | 996 | true | 119,629 | 120.1 | byte | CC |
| `solovis.returns_preks` · `length(entity_id) <= 2 AND ror_value = round(ror_value, 3)` | 0 | false | 0 | — | none | Cu |
| `solovis.returns_preks` · `ror_value IS NULL OR ror_value = round(ror_value, 2)` | 286 | false | — | — | none (all rows) | CC |
| `solovis.returns_preks` · `ror_value = round(ror_value, 2) OR (ror_value = round(ror_value, 3) AND length(entity_id) <= 3 AND ror_value >= 0)` | 899 | false | 107,729 | 119.8 | none (all rows) | CC |
| `solovis.fund_ror` · none (9 cols) | 448 | true | 119,771 | 267.3 | byte | Cu |
| `solovis.fund_ror` · `fund_id = '500'` | 185 | false | 51,834 | 280.2 | none (all rows) | Cu |
| `solovis.fund_ror` · `1=0` | 0 | false | 0 | — | none | Cu |
| `solovis.fund_manager` · none (81 cols) | 44 | true | 118,147 | 2,685 | byte | CC, Cu |
| `solovis.fund_beta` · none (5 cols) | 725 | true | 119,749 | 165.2 | byte | Cu |
| `information_schema.columns` · none (8 cols) | 528 | true | 119,754 | 226.8 | byte | Cu |
| `ks_model.benchmark_history_return` · none (6 cols) | 729 | true | 119,742 | 164.3 | byte | Cu |

Every SQL echo has the `LIMIT 1001` over-fetch, e.g. `SELECT * FROM (SELECT * FROM returns_preks) AS _mcp_cap LIMIT 1001`. These are the 14 distinct calls; 17 success calls counting the three run on both clients.

KS-1092 09-28 comparison: `fund_ror` 448 / true (same) · `fund_ror fund_id='500'` 184 (now 185) · `fund_manager` 45 (now 44).

### C2 — KS-1095 / KS-1140 / NEW-40 error envelopes

Every call below returned `status: error` on both clients unless marked otherwise, with identical strings.

| Call | Response |
|---|---|
| `list_tables {"db_name":"no_such_schema_qa4"}` | `db_name 'no_such_schema_qa4' not found. Call show_schemas for valid names.` |
| `describe_table {"db_name":"solovis","table_name":"not_a_real_table"}` | `Datalake query failed: line 1:1: Table 'solovis.not_a_real_table' does not exist` |
| `describe_table {"db_name":"no_such_schema_qa4","table_name":"fund_ror"}` | `Datalake query failed: line 1:1: Schema 'no_such_schema_qa4' does not exist` |
| `get_data {"db_name":"solovis","table_name":"not_a_real_table_qa"}` | `Datalake query failed: line 1:30: Table 'solovis.not_a_real_table_qa' does not exist` |
| `get_data {"db_name":"solovis","table_name":"fund_ror","filter_cond":"no_such_column = 'x' AND 1=0"}` | `Datalake query failed: line 1:46: Column 'no_such_column' cannot be resolved` |
| `get_data {"db_name":"no_such_schema_qa4","table_name":"fund_ror"}` (Cu only) | `Datalake query failed: line 1:30: Schema 'no_such_schema_qa4' does not exist` |
| `show_schemas {"catalog":"no_such_catalog_qa4"}` | `Unexpected non-list response for schema='information_schema': {"message": "Unsupport 'SHOW SCHEMAS FROM no_such_catalog_qa4' statement as query"}` |
| `show_schemas {"catalog":"system"}` (control) | `success` · `SHOW SCHEMAS FROM system` → `information_schema, jdbc, metadata, runtime` |

Compare cycle 3 (`0.9.11`): the same `describe_table` call returned `{\"message\":{...,\"errorCode\":46,\"errorName\":\"TABLE_NOT_FOUND\",...,\"failureInfo\":{\"type\":\"Trino 1:1:...`.

### C3 — Byte-limit presence

`byte_limit: 120000` was on every success envelope.
- **Claude Code:** `list_tables` × 1 · `show_schemas` × 2 · `describe_table` × 6 · `get_data` × 7.
- **Cursor:** `list_tables` × 3 · `show_schemas` × 2 · `describe_table` × 10 · `get_data` × 10.

### C4 — Cross-check notes on the Cursor draft

- **The Cursor draft's B4 comment says "`fund_manager` 44" for the 09-28 FAIL.** 09-28 was 45. 44 is today's figure, which Cursor's own B1 table states correctly. Fixed in C5.
- **Both halves cited NEW-57 as next free. That was wrong.** The register says NEW-57, but the 10-21 drafts already reserve NEW-57…61 and their register edit was never applied. The real next free ID is **NEW-62** *(corrected 2026-10-30)*.

### C5 — Draft Jira comment for KS-1185 (consolidated)

Worded to avoid literal path and keyword examples, after the 2026-10-29 KS-1184 post was 403-blocked. **Posted as comment `21269` with two changes from the draft:** the heading now reads "PASS — 4 of 5 live on both clients, AC1 accepted on dev test", and AC1's "Proposal" became "accepted on the dev test … (BA decision 2026-10-30)".

> **PARTIAL — 4 of 5 pass on both clients** · build `0.9.17` · Claude Code (claude.ai `conceptia-aloha` connector) 04:10–04:15 UTC · Cursor (built-in MCP, Streamable HTTP) 04:22–04:25 UTC · 2026-10-29
>
> Both clients agree on every overlapping call.
>
> - **AC1 (KS-1092): not testable live.** `truncated` was honest on all 17 success calls. The byte cap fires before 1000 rows on every table, and the best was 996. The 09-28 FAIL was the byte cap: `fund_ror` 448 rows / 119,771 B, `fund_manager` 44 rows / 118,147 B (45 on 09-28). **Proposal:** accept on the dev test `test_get_data_truncated_true_when_row_cap_is_hit`.
> - **AC2 (KS-1093):** pass, `byte_limit: 120000` on all 4 tools.
> - **AC3 (KS-1095):** pass. `describe_table` → `Datalake query failed: line 1:1: Table 'solovis.not_a_real_table' does not exist`, with no engine internals. Same on `get_data`.
> - **AC4 (KS-1140), AC5 (NEW-40):** pass. Cursor no longer wraps errors as success.
>
> ⚠️ `show_schemas` with an unknown catalog still returns a raw backend body (`Unexpected non-list response for schema='information_schema': …`). This is the remaining tool in KS-1095's group scope.
>
> Evidence: `Test Result/KS-1185 AM-17 recheck 0.9.17 (2026-10-29).md`
