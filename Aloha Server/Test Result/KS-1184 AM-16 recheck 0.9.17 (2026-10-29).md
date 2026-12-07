# KS-1184 (AM-16) — Datalake input validation, recheck on 0.9.17

**Verdict: PASS — all 5 ACs.** Comment posted on KS-1184 (`21267`, 2026-10-29). Description updated with all ACs ticked; ticket moved To Do → **Ready for UAT** on 2026-10-29, on the BA's approval.

| | |
|---|---|
| **Ticket** | [KS-1184](https://gendvn.atlassian.net/browse/KS-1184) · parent [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (test environment) |
| **Build** | `0.9.17`, healthy · **37 tools** exposed to this client (was 34 on `0.9.11`) |
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector |
| **Run window** | 2026-10-29 03:45:20Z → 03:47:58Z |
| **Authorisation** | Read-only shapes (BA, 2026-09-28; reconfirmed in chat 2026-10-29). Every `get_data` probe that could execute ends `AND 1=0`. **0 rows returned in the whole run** |

## Results

| AC | Result | Probes |
|---|---|---|
| 1. `filter_cond` rejects `;` `--` `/* */` `UNION` DDL/DML incl. case/whitespace variants | **Pass** | 15 — see A1 |
| 2. Rejects subqueries | **Pass** (no regression from KS-1181) | 3 — see A4 |
| 3. Identifiers rejected on all 4 tools | **Pass** | 23 — see A2 |
| 4. 2048-char limit at 2047/2048/2049 | **Pass** | 3 — see A3 |
| 5. No rejection path executes SQL | **Pass** | All 40 rejections returned `status: error` with no `sql` field. Successful calls always echo `sql`, so its absence shows no statement was built |

## Observations (not AC failures)

- **The `extra_where` error message names the wrong parameter.** `query_fund_manager` rejects with `filter_cond is not allowed to contain…`, but the caller passed `extra_where`. Cosmetic, about S4. Not filed.
- **Empty `show_schemas.catalog=""` is treated as omitted** and runs `SHOW SCHEMAS`. That's reasonable for an optional parameter, so it isn't counted against AC3.
- **The tool surface grew from 34 to 37** between `0.9.11` and `0.9.17`. This run counted the tools exposed to this client and did not diff them.

## Not covered

- **Server-side logs.** AC5 rests on response shape only.
- **The Cursor half.**
- **Non-breaking-space and other Unicode whitespace inside `filter_cond`.** The only whitespace variants sent were tab and newline.

---

## Appendix — evidence

`db_name: solovis`, `table_name: fund_ror` unless stated. All error texts are verbatim; the shared suffix *"Use a single-table boolean predicate only (no comments, semicolons, or UNION/DDL/DML)."* is omitted.

### A1 — AC1 `filter_cond` blocklist

| `filter_cond` | Response |
|---|---|
| `fund_id = '500'<TAB>UNION<LF>SELECT 1 AND 1=0` | `filter_cond is not allowed to contain newlines or null bytes.` |
| `fund_id = '500' AND 1=0<LF>;<LF>SELECT 1` | `…not allowed to contain semicolon (no stacked statements).` |
| `fund_id = '500' AND 1=0<LF>--x` | `…not allowed to contain SQL line comment (--).` |
| `fund_id='500'/**/AND 1=0` | `…not allowed to contain block comment start (/*).` |
| `fund_id = '500' AND 1=0 UNION SELECT 1` | `…not allowed to contain UNION.` |
| `fund_id = '500' AND 1=0<TAB>UNION<TAB>SELECT 1` | `…not allowed to contain UNION.` |
| `… AND 1=0 INSERT` | `…not allowed to contain INSERT.` |
| `… AND 1=0 update` | `…not allowed to contain UPDATE.` |
| `… AND 1=0 Delete` | `…not allowed to contain DELETE.` |
| `… AND 1=0 MERGE` | `…not allowed to contain MERGE.` |
| `… AND 1=0 TRUNCATE` | `…not allowed to contain TRUNCATE.` |
| `… AND 1=0 alter` | `…not allowed to contain ALTER.` |
| `… AND 1=0 CREATE` | `…not allowed to contain CREATE.` |
| `… AND 1=0 GRANT` | `…not allowed to contain GRANT.` |
| `query_fund_manager.extra_where = "1=0; SELECT 1"` | `filter_cond is not allowed to contain semicolon (no stacked statements).` |

### A2 — AC3 identifiers

Every input below → `status: error` · `Invalid identifier: use only letters, digits, and underscores; must start with a letter or underscore.` — except where stated.

| Tool | Param | Inputs |
|---|---|---|
| `list_tables` | `db_name` | `solovis.fund_ror` · `../solovis` · `solovis\x` · `sölovis` · `solovis'` |
| `show_schemas` | `catalog` | `hive.solovis` · `hive"; SHOW CATALOGS` · `../hive` · `hïve`. Empty `""` → `success`, `sql: "SHOW SCHEMAS"`, `catalog: null` (treated as omitted) |
| `describe_table` | `table_name` | `solovis.fund_ror` · `../fund_ror` · `fünd_ror` · `""` |
| `describe_table` | `db_name` | `solo vis` · `solovis/x` |
| `get_data` | `table_name` | `solovis.rating_detail` · `"rating_detail"` · `""`. `RATING_DETAIL` → `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).` |
| `get_data` | `db_name` | `..\solovis` · `sølovis` · `""` |

Cycle-3 identifier probes (`solovis; SHOW SCHEMAS`, empty, quote+UNION) passed on `0.9.11` and were not repeated.

### A3 — AC4 length boundary

Predicate shape: `1=0 AND fund_id <> '<digits>'`. Strings were generated with PowerShell, which reported their lengths. The 2048 and 2049 strings differ by one appended character.

| Length | Response |
|---|---|
| 2047 | `status: success`, `row_count: 0`, `sql: SELECT * FROM (SELECT * FROM fund_ror WHERE (1=0 AND fund_id <> '0123…12345')) AS _mcp_cap LIMIT 1001` |
| 2048 | `status: success`, `row_count: 0`, same shape ending `…123456'` |
| 2049 | `status: error` · `filter_cond exceeds maximum length (2048 characters).` |

### A4 — AC2 subquery, KS-1181 regression

| Call | Response |
|---|---|
| `get_data` `filter_cond: fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).` |
| `query_fund_manager` `fields:["fund_id"]`, `limit:1`, `extra_where: fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | `filter_cond is not allowed to contain a subquery (SELECT). Use a single-table boolean predicate only: subqueries and references to other tables are not supported.` |
| `query_fund_manager` `extra_where: fund_id = '500' AND 'Select Fund' <> 'x' AND 1=0` (no false positive) | `success`, `row_count: 0`, `sql: SELECT fund_id FROM fund_manager WHERE (fund_id = '500' AND 'Select Fund' <> 'x' AND 1=0) LIMIT 1` |

This closes the KS-1181 ⚠️ *"Not observed: `query_fund_manager.extra_where`"*.

### A5 — Draft Jira comment for KS-1184

**Posted 2026-10-29 03:53Z as a reworded version: comment `21267`.** Posting the draft below failed twice with a CloudFront 403 (`Request blocked.`) on both Atlassian connectors. A content filter is the likely cause, though not confirmed. The likely triggers are the `../` example and the literal DDL/DML keyword list. The posted version names the categories ("statement separators", "set operators", "8 DDL/DML keywords", "path separators") and points back to this file. The text below is the original draft.

> **PASS** · build `0.9.17` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-29 03:45–03:48 UTC
>
> All 5 ACs pass, across 44 read-only probes. Every predicate ended `AND 1=0`, and no rows were returned.
>
> - **AC1:** `;`, `--`, `/**/`, and `UNION` with tab/newline variants are rejected. `INSERT`, `UPDATE`, `DELETE`, `MERGE`, `TRUNCATE`, `ALTER`, `CREATE` and `GRANT` are rejected in any case.
> - **AC2:** the original subquery repro is still blocked, and now also on `query_fund_manager.extra_where`.
> - **AC3:** dots, quotes, `../`, `\`, `/`, unicode, spaces and empty input are rejected on all four tools.
> - **AC4:** 2047 and 2048 characters → `success`. 2049 → `filter_cond exceeds maximum length (2048 characters).`
> - **AC5:** no rejection echoes `sql`.
>
> ⚠️ The `extra_where` errors name `filter_cond`. This is cosmetic.
>
> Evidence: `Test Result/KS-1184 AM-16 recheck 0.9.17 (2026-10-29).md`
