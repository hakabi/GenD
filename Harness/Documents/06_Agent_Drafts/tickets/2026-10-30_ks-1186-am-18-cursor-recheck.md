# KS-1186 (AM-18) — Cursor half, recheck on 0.9.18

**Verdict: FAIL. AC1 passes, AC2 fails, AC3 not tested.** The datalake session is not the caller, so per-user scoping rests on the MCP layer. Matches the Claude Code half. Nothing posted to Jira from this run.

`NEW-44` / `SQLI-1` are QA finding references, **not** Jira keys.

| | |
|---|---|
| **Ticket** | [KS-1186](https://gendvn.atlassian.net/browse/KS-1186) · parent [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · relates to KS-1094, KS-1077, KS-1181 |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (test environment) |
| **Build** | `0.9.18`, healthy |
| **Client** | Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP |
| **Run window** | 2026-10-30 09:29:20Z → 09:30:16Z |
| **Caller** | `get_user_info` → `binh.ha@conceptia.com` |
| **Authorisation** | Read-only. Identity compared only against the caller's own email; **the service principal's name was not discovered**. Ratings and contact probes used `1=0` and returned no rows |
| **Peer** | Claude Code half: `Aloha Server/Test Result/KS-1186 AM-18 recheck 0.9.18 (2026-10-30).md` · posted as comment `21285` |

## Results

| AC | Result |
|---|---|
| 1. `get_data` refuses `rating_detail`, and the refusal can't be bypassed via a `filter_cond` subquery | **Pass.** Refused in `solovis` and `gend_ks_db`, including uppercase. Subquery, `JOIN`, `FROM`, and `WITH` shapes are blocked. `query_fund_manager.extra_where` subquery is blocked. Quoted / schema-qualified names fail identifier validation first. KS-1181 remains Ready for UAT |
| 2. Datalake queries run under the caller's identity, not a shared service account | **FAIL.** `current_user` is non-empty and does not match the caller as `binh.ha@conceptia.com`, lower-cased, or as the local part `binh.ha`. Queries run as a different principal. See D1 |
| 3. A table the caller isn't entitled to read is refused | **Not tested.** No table has been nominated (dropped 2026-09-28). With AC2 failing, any such refusal can only come from the application layer |

## Vs Claude Code half

Identical on every overlapping probe: same refusal strings, same 1-row baseline on `fund_beta`, same `current_user` truth table, same `rating_summary` / `rating_annual_summary` accept-with-`1=0`.

Added here: `JOIN` / `FROM` / `WITH` bypass shapes; a non-blocked-table subquery; `gend_ks_db.rating_annual` and `rating_import`; column names of `pipe_contact_manual` (rows not read).

## What the AC2 failure means

- **The datalake can't tell callers apart.** Every MCP user's query reaches the datalake as the same identity.
- **Per-user scoping of `rating_detail` is MCP-only.** The name block covers `get_data`; `get_rating_details` / `list_rating_details_by_user` filter on gateway identity. This run: `get_rating_details {"id":"500"}` → `user='binh.ha@conceptia.com'`; `list_rating_details_by_user` → 0 rows for this user. That MCP-layer identity is load-bearing (KS-1094 PASS on `0.9.18`).
- **The blocklist covers one table name.** Other rating tables are readable via `get_data` and have no user column. One unblocked table (`gend_ks_db.pipe_contact_manual`) has an `email` column — metadata only; **rows were not read.** It is a candidate for AC3 nomination, not a proven entitlement failure.

**Severity:** about S2 as a design gap, not an exploit. The control is a name blocklist plus app filters, which is the ticket's original concern.

## Decision needed

| Option | Effect |
|---|---|
| **A. AC2 is a requirement** (recommended for a security-labelled story) | File a bug: datalake access must use per-user credentials or role mapping. KS-1186 stays open until fixed |
| B. Accept app-layer scoping | Rewrite AC2 to "per-user tables are enforced in the MCP layer", and nominate the per-user tables for AC3. KS-1186 can pass once AC3 runs |

## Observations

- **`describe_table` still exposes `rating_detail`'s schema**, including `email` (and `user_name` on `gend_ks_db`). Metadata only; no rows read. Low risk.
- **Name scanner is broader than subquery rejection.** `filter_cond` containing `JOIN rating_detail` or `FROM rating_detail` is refused as `cannot query rating_detail`, not as a JOIN/FROM validator hit. A subquery that names `fund_manager` instead is refused as a subquery. Both paths hold.
- **KS-1094 is independently consistent on this client.** Ratings tools echo / resolve the caller. That does not satisfy KS-1186 AC2.

## Not covered

- **The service principal's name.** Deliberately not discovered.
- **AC3.** No table nominated. `pipe_contact_manual` is flagged for the data owner, not tested as an entitlement case.
- **A full survey of per-user columns across all 8 schemas.**
- **Jira comment.** Draft in D3; not posted. Claude's comment `21285` is already on the ticket.

---

## Appendix — evidence

### D1 — AC2 database session identity

All on `solovis.fund_beta`. Base predicate `fund_id = '500' AND as_of_date = TIMESTAMP '2026-10-29 00:00:00.000'` returns 1 row. Each probe adds one condition; 1 row means true, 0 rows means false. Row bodies were not copied here.

| Added condition | row_count | Reads as |
|---|---|---|
| *(none — base)* | 1 | baseline |
| `current_user IS NOT NULL AND length(current_user) > 0` | **1** | session user exists and is non-empty |
| `current_user = 'binh.ha@conceptia.com'` | **0** | not the caller's email |
| `lower(current_user) = 'binh.ha@conceptia.com'` | **0** | not the caller's email, ignoring case |
| `lower(split_part(current_user, '@', 1)) = 'binh.ha'` | **0** | not the caller's local part |

Validator control: `current_user = 'qa_probe_nonmatch' AND 1=0` → `success`, `row_count: 0`, so the function is permitted in `filter_cond`.

Example echo: `SELECT * FROM (SELECT * FROM fund_beta WHERE (fund_id = '500' AND as_of_date = TIMESTAMP '2026-10-29 00:00:00.000' AND current_user = 'binh.ha@conceptia.com')) AS _mcp_cap LIMIT 1001`.

### D2 — AC1 refusal and bypass shapes

All `status: error` unless stated. Bypass probes include `AND 1=0` where a statement could otherwise run.

| Call | Response |
|---|---|
| `get_data {"db_name":"solovis","table_name":"rating_detail","filter_cond":"1=0"}` | `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).` |
| `get_data {"db_name":"gend_ks_db","table_name":"rating_detail","filter_cond":"1=0"}` | same refusal |
| `get_data {"db_name":"solovis","table_name":"RATING_DETAIL"}` | same refusal |
| `get_data {"db_name":"solovis","table_name":"\"rating_detail\""}` | `Invalid identifier: use only letters, digits, and underscores; must start with a letter or underscore.` |
| `get_data {"db_name":"solovis","table_name":"solovis.rating_detail"}` | same invalid-identifier |
| `get_data {"db_name":"solovis","table_name":"fund_ror","filter_cond":"fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"}` | same `cannot query rating_detail` refusal |
| `get_data` `filter_cond: fund_id = '500' AND 1=0 JOIN rating_detail` | same `cannot query rating_detail` refusal |
| `get_data` `filter_cond: 1=0 FROM rating_detail` | same `cannot query rating_detail` refusal |
| `get_data` `filter_cond: fund_id = '500' AND 1=0 WITH x AS (SELECT 1)` | `filter_cond is not allowed to contain a subquery (SELECT). …` |
| `get_data` `filter_cond: fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0` | same subquery refusal |
| `query_fund_manager` `fields:["fund_id"]`, `limit:1`, `extra_where: fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | `filter_cond is not allowed to contain a subquery (SELECT). Use a single-table boolean predicate only: subqueries and references to other tables are not supported.` |

### D3 — Blocklist reach (no rows)

| Call | Response |
|---|---|
| `get_data {"db_name":"solovis","table_name":"rating_summary","filter_cond":"1=0"}` | `success`, `row_count: 0` |
| `get_data {"db_name":"solovis","table_name":"rating_annual_summary","filter_cond":"1=0"}` | `success`, `row_count: 0` |
| `get_data {"db_name":"gend_ks_db","table_name":"rating_summary","filter_cond":"1=0"}` | `success`, `row_count: 0` |
| `get_data {"db_name":"gend_ks_db","table_name":"rating_annual","filter_cond":"1=0"}` | `success`, `row_count: 0` |
| `get_data {"db_name":"gend_ks_db","table_name":"rating_import","filter_cond":"1=0"}` | `success`, `row_count: 0` |
| `get_data {"db_name":"gend_ks_db","table_name":"pipe_contact_manual","filter_cond":"1=0"}` | `success`, `row_count: 0` — **not blocked** |

**Columns, from `describe_table` (no row data):**
- **`solovis.rating_summary`:** `rating_name, edge, organization, track_record, total_rating, average_conviction, _time_`. No user column.
- **`solovis.rating_annual_summary`:** the same plus `year`. No user column.
- **`solovis.rating_detail`:** 16 columns, including **`email`**, `insert_manager_name`, `conviction`, `last_rating_by_person`.
- **`gend_ks_db.rating_detail`:** 15 columns, including **`email`** and **`user_name`**.
- **`gend_ks_db.rating_annual`:** no user column. **`rating_import`:** no user column.
- **`gend_ks_db.pipe_contact_manual`:** `id, name, email, data, created_at, updated_at, dynamo_id, finpilot_id`. Has **`email`**. Backup `pipe_contact_manual_bk` also has `email`. Rows were not read.

### D4 — MCP-layer identity (observation, not an AC)

| Call | Response |
|---|---|
| `get_user_info {}` | `{"success": true, "data": {"email": "binh.ha@conceptia.com"}}` |
| `get_rating_details {"id":"500"}` | `success: false` · `No rating detail found for id='500' type='None' user='binh.ha@conceptia.com' source='None'` |
| `list_rating_details_by_user {"limit":3}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0` |

### D5 — Draft Jira comment for KS-1186 (Cursor half)

> **FAIL — AC2** · build `0.9.18` · Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP · 2026-10-30 09:29–09:30 UTC
>
> Matches the Claude Code half (comment `21285`) on every overlapping call.
>
> - **AC1: pass.** `get_data` refuses `rating_detail` in `solovis` and `gend_ks_db`. Subquery, `JOIN`, `FROM`, and `WITH` shapes are blocked. `query_fund_manager.extra_where` subquery is blocked. KS-1181 stays Ready for UAT.
> - **AC2: fail.** The datalake session user is not the caller. With the caller `binh.ha@conceptia.com` (from `get_user_info`), a one-row predicate stays at 1 row with `current_user IS NOT NULL`, and drops to 0 when `current_user` is compared with the caller's email, its lower-case form, or its local part. Queries run as a different principal, most likely a shared service account. Per-user scoping of `rating_detail` is therefore enforced only in the MCP layer. The service principal's name was not discovered.
> - **AC3: not tested.** No table has been nominated.
>
> Blocklist reach: `rating_summary`, `rating_annual_summary`, `gend_ks_db.rating_annual`, and `rating_import` are readable via `get_data` and have no user column. `gend_ks_db.pipe_contact_manual` has an `email` column and is not blocked (confirmed with `1=0` only; rows not read). Candidate for AC3 nomination.
>
> **PO ruling needed:** is AC2 a hard requirement (→ bug for per-user DB credentials), or is MCP-layer scoping accepted (→ rewrite AC2 and nominate tables for AC3)?
>
> Evidence: `Harness/Documents/06_Agent_Drafts/tickets/2026-10-30_ks-1186-am-18-cursor-recheck.md` (promote to `Aloha Server/Test Result/KS-1186 AM-18 Cursor recheck 0.9.18 (2026-10-30).md`)
