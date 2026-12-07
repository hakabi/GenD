# KS-1185 (AM-17) — Cursor half, recheck on 0.9.17

**Verdict: 4 of 5 ACs pass. Not closable yet.**
- **AC1 (KS-1092 row cap) can't be exercised on live data.** The byte cap fires first on every table tried, including four Claude did not use.
- **This is the Cursor half.** It agrees with the Claude Code half on every overlapping call. Nothing has been posted to Jira.

`NEW-40` is a QA finding reference, **not** a Jira key.

| | |
|---|---|
| **Ticket** | [KS-1185](https://gendvn.atlassian.net/browse/KS-1185) · parent [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (test environment) |
| **Build** | `0.9.17`, healthy · 37 tools |
| **Client** | Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP |
| **Run window** | 2026-10-29 04:22:43Z → 04:25:37Z |
| **Authorisation** | Read-only. Envelope metadata only; row bodies were not copied into this report. Full-table reads: `returns_preks`, `fund_manager`, plus the KS-1092 canonical `fund_ror`, `fund_beta`, `information_schema.columns`, and `ks_model.benchmark_history_return` (row-cap hunt) |
| **Peer** | Claude Code half: `Aloha Server/Test Result/KS-1185 AM-17 recheck 0.9.17 (2026-10-29).md` |

## Results

| AC | Bug | Result |
|---|---|---|
| 1. `truncated: true` when the 1000-row cap is hit | KS-1092 | **Not testable live.** Flag is honest in all 10 success calls: `true` when the byte cap fired, `false` when everything fit. Closest approach: 996 rows. No call reached 1000 rows under 120 KB. The 09-28 FAIL (`fund_ror` 448 / `fund_manager` 45, `truncated: true`) **was the byte cap**, independently confirmed on this client. See B1 |
| 2. All four tools cap bytes and report honestly | KS-1093 | **Pass.** `byte_limit: 120000` on every success envelope. The cap fires and sets `truncated: true` |
| 3. `describe_table` invalid input sanitized | KS-1095 | **Pass on `describe_table` and `get_data`.** Plain engine message only. No `Trino`, `errorCode`, `errorName`, `errorLocation`, `failureInfo`, Java frames, or `mongodb.` prefix. **Cursor-specific:** these errors are top-level `status: error` — the historical Cursor wrap-as-success is gone |
| 4. `list_tables` invalid `db_name` structured | KS-1140 | **Pass.** `db_name 'no_such_schema_qa4' not found. Call show_schemas for valid names.` |
| 5. Not-found is not `status: success` | NEW-40 | **Pass on all 4 tools.** Every not-found → `status: error` |

## Vs Claude Code half

Identical on every overlapping probe: same error strings, same row counts, same byte sizes on `returns_preks` (972 / 119,772 B and 996 / 119,736 B) and `fund_manager` (44 / 118,147 B).

Added here, not in the Claude run: `fund_ror` unfiltered (canonical KS-1092 repro), `fund_ror fund_id='500'` (honest `false` control), `information_schema.columns`, `ks_model.benchmark_history_return`, `fund_beta`, and `get_data` with a missing schema. All still byte-capped before 1000 rows.

## Residual — `show_schemas` unknown catalog leaks a raw backend body

Same string as Claude, independently reproduced:

```json
{"catalog":"no_such_catalog_qa4"}
```
→ `status: error` · `Unexpected non-list response for schema='information_schema': {"message": "Unsupport 'SHOW SCHEMAS FROM no_such_catalog_qa4' statement as query"}`

- **Leaks internals:** Python-internal wording, the connection schema (`information_schema`), and the datalake API's raw JSON body.
- **Misleading:** it says the statement is unsupported, but `catalog: "system"` works (→ 4 schemas). The catalog does not exist.
- **In KS-1095 group scope** (comment 21100 names `show_schemas`). Sanitized on 2 of 3 tools in that comment; `show_schemas` is the remaining one.
- **Fix lead:** `list_tables` already pre-checks the name and returns a house-format message. `show_schemas` needs the same for `catalog`.
- **No new NEW-ID.** Residual of KS-1095, not a distinct finding. Canonical next-free in `03_Aloha_MCP_Findings.md` is NEW-57; the cycle-1 all-findings report is stale at NEW-47.

## Observations

- **Engine positions still appear** (`line 1:1:`, `line 1:30:`, `line 1:46:`). Harmless; not counted against AC3.
- **`truncated` does not say which cap fired.** A 44-row `fund_manager` result and a 996-row `returns_preks` result look the same. S4 note, not an AC fail.
- **JSON key overhead floors row width.** `returns_preks` has only 4 columns and still averages 120.2 B/row at the 996-row mark — 120,000 / 1000 = 120 B/row — so this table cannot reach the row cap under the current byte cap.

## Not covered

- **The KS-1092 1000-row branch.** Needs the dev fixture `test_get_data_truncated_true_when_row_cap_is_hit` (KS-1092 comment 21024) or a table under about 120 bytes per row with more than 1000 rows. No such table was found on `solovis`, `ks_model`, or `information_schema`.
- **Byte-cap behaviour on `describe_table` and `list_tables`.** Their results are too small to trigger it.
- **Server-side logs.**
- **Jira comment.** Draft in B4; not posted.

---

## Appendix — evidence

### B1 — KS-1092 / KS-1093 `get_data` truncation calls

Byte counts are `len(json.dumps(rows).encode('utf-8'))` on the saved envelope. Row bodies were not copied here.

| Table · `filter_cond` | row_count | truncated | Rows bytes | Avg B/row | Which cap |
|---|---|---|---|---|---|
| `solovis.returns_preks` · none | 972 | true | 119,772 | 123.2 | byte |
| `solovis.returns_preks` · `ror_value = round(ror_value, 3)` | 996 | true | 119,736 | 120.2 | byte |
| `solovis.returns_preks` · `length(entity_id) <= 2 AND ror_value = round(ror_value, 3)` | 0 | false | 0 | — | none |
| `solovis.fund_ror` · none (9 cols) | 448 | true | 119,771 | 267.3 | byte. Canonical KS-1092 repro; 09-28 also saw 448 / true |
| `solovis.fund_ror` · `fund_id = '500'` | 185 | false | 51,834 | 280.2 | none (all rows). 09-28 was 184 |
| `solovis.fund_ror` · `1=0` | 0 | false | 0 | — | none |
| `solovis.fund_manager` · none (81 cols) | 44 | true | 118,147 | 2,685.2 | byte. 09-28 was 45; `query_fund_manager` still reports 702 rows in KS-1092 comment 21070 |
| `solovis.fund_beta` · none (5 cols) | 725 | true | 119,749 | 165.2 | byte. 10-21 Cursor retest was 724 |
| `information_schema.columns` · none (8 cols) | 528 | true | 119,754 | 226.8 | byte |
| `ks_model.benchmark_history_return` · none (6 cols) | 729 | true | 119,742 | 164.3 | byte |

Every success SQL echo has the `LIMIT 1001` over-fetch, e.g. `SELECT * FROM (SELECT * FROM fund_ror) AS _mcp_cap LIMIT 1001`.

### B2 — KS-1095 / KS-1140 / NEW-40 error envelopes

All `status: error`. None wrapped as `status: success`.

| Call | Response |
|---|---|
| `list_tables {"db_name":"no_such_schema_qa4"}` | `db_name 'no_such_schema_qa4' not found. Call show_schemas for valid names.` |
| `describe_table {"db_name":"solovis","table_name":"not_a_real_table"}` | `Datalake query failed: line 1:1: Table 'solovis.not_a_real_table' does not exist` |
| `describe_table {"db_name":"no_such_schema_qa4","table_name":"fund_ror"}` | `Datalake query failed: line 1:1: Schema 'no_such_schema_qa4' does not exist` |
| `get_data {"db_name":"solovis","table_name":"not_a_real_table_qa"}` | `Datalake query failed: line 1:30: Table 'solovis.not_a_real_table_qa' does not exist` |
| `get_data {"db_name":"solovis","table_name":"fund_ror","filter_cond":"no_such_column = 'x' AND 1=0"}` | `Datalake query failed: line 1:46: Column 'no_such_column' cannot be resolved` |
| `get_data {"db_name":"no_such_schema_qa4","table_name":"fund_ror"}` | `Datalake query failed: line 1:30: Schema 'no_such_schema_qa4' does not exist` |
| `show_schemas {"catalog":"no_such_catalog_qa4"}` | `Unexpected non-list response for schema='information_schema': {"message": "Unsupport 'SHOW SCHEMAS FROM no_such_catalog_qa4' statement as query"}` |
| `show_schemas {"catalog":"system"}` (control) | `success` · `SHOW SCHEMAS FROM system` → `information_schema, jdbc, metadata, runtime` |

Cycle 3 (`0.9.11`) on the same `describe_table` call returned truncated raw Trino JSON with `errorCode`, `errorName`, `failureInfo`. That shape is gone on this client.

### B3 — Byte-limit presence

`byte_limit: 120000` was present on every success envelope: `list_tables` × 3 (`solovis`, `information_schema`, `ks_model`) · `show_schemas()` · `show_schemas(catalog=system)` · `describe_table` × 10 · `get_data` × 10.

### B4 — Draft Jira comment for KS-1185 (Cursor half only)

> **PARTIAL** · build `0.9.17` · Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP · 2026-10-29 04:22–04:25 UTC
>
> 4 of 5 ACs pass on the Cursor half. Matches the Claude Code half on every overlapping call.
>
> - **AC1 (KS-1092): not testable live.** `truncated` was honest in all 10 success calls. Closest: `returns_preks` 996 rows, byte cap. The 09-28 FAIL (`fund_ror` 448 / `fund_manager` 44, `truncated: true`) was the byte cap (119,771 B / 118,147 B), not a dishonest flag.
> - **AC2 (KS-1093):** pass. `byte_limit: 120000` on all 4 tools.
> - **AC3 (KS-1095):** pass on `describe_table` and `get_data`. Cursor no longer wraps these as `status: success`.
> - **AC4 (KS-1140):** pass.
> - **AC5 (NEW-40):** pass on all 4 tools. NEW-40 is a QA finding reference, not a Jira key.
>
> ⚠️ `show_schemas` with an unknown catalog still returns a raw backend body (`Unexpected non-list response for schema='information_schema': …`). This is within KS-1095's group scope (comment 21100).
>
> Still owed: the 1000-row branch (dev fixture `test_get_data_truncated_true_when_row_cap_is_hit`, or a table under ~120 B/row with >1000 rows).
>
> Evidence: `Harness/Documents/06_Agent_Drafts/tickets/2026-10-29_ks-1185-am-17-cursor-recheck.md` (promote to `Aloha Server/Test Result/KS-1185 AM-17 Cursor recheck 0.9.17 (2026-10-29).md`)
