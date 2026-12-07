# KS-1186 (AM-18) — Datalake access scoping, two-client recheck on 0.9.18

**Verdict: FAIL on both clients. AC1 passes, AC2 fails, AC3 not tested.** The datalake session doesn't run as the caller, so per-user scoping rests entirely on the MCP layer. **A PO ruling is needed** on whether AC2 is a hard requirement. **New from the Cursor half:** an unblocked contacts table with an `email` column, a candidate for AC3.

Comment `21285` (2026-10-30 09:18Z) was first posted from the Claude half and then **edited to this consolidated version**. Ticket status has not been changed.

**Recheck 2026-11-02 07:50Z (Claude Code): nothing new.**
- **Same deployment:** `0.9.18`, uptime 343,676 s, so the process started about 2026-10-29 08:22Z.
- **AC2 still fails:** `current_user` is non-empty (1 row) but doesn't equal the caller lower-cased (0 rows).
- **Blocklist unchanged:** `pipe_contact_manual` is still accepted with `1=0`, and `rating_detail` is still refused.
- **Jira:** no new comments on KS-1186, no PO ruling, and no new KS-1066 children since 10-30.

| AC | Claude Code | Cursor | Verdict |
|---|---|---|---|
| 1. `get_data` refuses `rating_detail`, and the refusal can't be bypassed via a `filter_cond` subquery | Pass | Pass | **Pass** |
| 2. Datalake queries run under the caller's identity, not a shared service account | FAIL | FAIL | **FAIL** |
| 3. A table the caller isn't entitled to read is refused | Not tested | Not tested | **Not tested.** No table nominated. `pipe_contact_manual` is the obvious candidate |

**The two clients agree on every overlapping call:** same refusal strings, same 1-row baseline, same `current_user` results, same accepted rating tables.

## What the AC2 failure means

- **The datalake can't tell callers apart.** Every MCP user's query reaches the datalake as the same principal, most likely a shared service account. Its name was deliberately not discovered.
- **Per-user scoping of `rating_detail` is enforced only in the MCP layer.** The `get_data` name block covers it, and the ratings tools filter on the gateway identity. Both clients show those tools resolving the caller (KS-1094 PASS on `0.9.18`). That makes KS-1094 load-bearing; it isn't a substitute for AC2.
- **The blocklist covers one table name.** Other rating tables (`rating_summary`, `rating_annual_summary`, `gend_ks_db.rating_annual`, `rating_import`) are readable via `get_data`, but none has a user column.
- **One unblocked table holds contact data:** `gend_ks_db.pipe_contact_manual` (`id, name, email, data, …`), plus a backup `pipe_contact_manual_bk`.
  - `get_data` accepts it. Confirmed with `1=0` only; **no rows were read**.
  - It's not per-user ratings data, but it is personal contact data readable by any MCP caller.
  - **Whether that's acceptable is a data-owner question.** It's the natural AC3 nomination.

**Severity:** about S2 as a design gap. Nothing was shown to be exposed, but the controls are a name blocklist plus app filters, not database permissions. That's the ticket's original concern, and `pipe_contact_manual` shows the blocklist doesn't reflect where personal data lives.

## Decision needed (PO)

**Posted to the PO as KS-1186 comment `21291` (2026-11-02 09:13Z), awaiting reply.** The full text is in E7. It adds the dev change, effort, second-account need and the proposed Route B ACs to the summary below.

| Option | Effect |
|---|---|
| **A. AC2 is a requirement** (recommended for a security-labelled story) | File a bug: datalake access must use per-user credentials or role mapping. KS-1186 stays open until fixed |
| B. Accept app-layer scoping | Rewrite AC2 to "per-user and personal-data tables are enforced in the MCP layer", and nominate tables for AC3, starting with `pipe_contact_manual`. KS-1186 can pass once AC3 runs |

Either way, **the data owner should say whether `pipe_contact_manual` should be reachable through `get_data`.**

## Observations

- **`describe_table` exposes `rating_detail`'s schema** in both schemas: `email` everywhere, and `user_name` in `gend_ks_db`. Metadata only. Low risk.
- **The name check covers more than subqueries.** In `filter_cond`, a join or `FROM` naming `rating_detail` is refused as `cannot query rating_detail`. A subquery naming another table is refused as a subquery. Both paths hold.
- **Build `0.9.18` removed the `user` argument from the ratings tools.** See the KS-1094 recheck.

## Not covered

- **The service principal's name.** Deliberately not discovered.
- **AC3.** No table has been nominated.
- **A full survey of personal-data columns across all 8 schemas.** Only the tables named here were checked.

---

## Appendix — evidence

| | Claude Code half | Cursor half |
|---|---|---|
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector | Cursor IDE, built-in `conceptia-aloha` MCP, Streamable HTTP |
| **Run window** | 2026-10-30 09:07:24Z → 09:08:16Z | 2026-10-30 09:29:20Z → 09:30:16Z |
| **Source** | This file (Claude half, merged) | `Harness/Documents/06_Agent_Drafts/tickets/2026-10-30_ks-1186-am-18-cursor-recheck.md` |

**Both runs:**
- **Build:** `0.9.18`.
- **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (test environment).
- **Caller:** `get_user_info` → `binh.ha@conceptia.com`.
- **Authorisation:** read-only (BA, approved in chat 2026-10-30). Identity was compared only against the caller's own email. Ratings and contact probes used `1=0`.

### E1 — AC2 database session identity (both clients, identical)

All on `solovis.fund_beta`. Base predicate `fund_id = '500' AND as_of_date = TIMESTAMP '2026-10-29 00:00:00.000'`, which returns 1 row. Each probe adds one condition; 1 row means true, 0 rows means false.

| Added condition | row_count | Reads as |
|---|---|---|
| *(none — base)* | 1 | baseline |
| `current_user IS NOT NULL AND length(current_user) > 0` | **1** | session user exists and is non-empty |
| `current_user = 'binh.ha@conceptia.com'` | **0** | not the caller's email |
| `lower(current_user) = 'binh.ha@conceptia.com'` | **0** | not the caller's email, ignoring case |
| `lower(split_part(current_user, '@', 1)) = 'binh.ha'` | **0** | not the caller's local part |

Validator control: `current_user = 'qa_probe_nonmatch' AND 1=0` → `success`, `row_count: 0`, so the function is permitted in `filter_cond`.

Example echo: `SELECT * FROM (SELECT * FROM fund_beta WHERE (fund_id = '500' AND as_of_date = TIMESTAMP '2026-10-29 00:00:00.000' AND current_user = 'binh.ha@conceptia.com')) AS _mcp_cap LIMIT 1001`.

### E2 — AC1 refusal and bypass shapes

`R` = `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).`
`I` = `Invalid identifier: use only letters, digits, and underscores; must start with a letter or underscore.`
`S` = `filter_cond is not allowed to contain a subquery (SELECT). Use a single-table boolean predicate only: subqueries and references to other tables are not supported.`

| Call | Response | Client |
|---|---|---|
| `get_data` `solovis.rating_detail`, `filter_cond: 1=0` | R | Cu (CC on `0.9.17`, KS-1184) |
| `get_data` `gend_ks_db.rating_detail`, `filter_cond: 1=0` | R | CC, Cu |
| `get_data` `table_name: RATING_DETAIL` | R | Cu (CC on `0.9.17`) |
| `get_data` `table_name: "rating_detail"` (quoted) | I | Cu (CC on `0.9.17`) |
| `get_data` `table_name: solovis.rating_detail` | I | Cu (CC on `0.9.17`) |
| `get_data` `fund_ror`, `filter_cond: fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | R | Cu (CC on `0.9.17`) |
| `get_data` `filter_cond: fund_id = '500' AND 1=0 JOIN rating_detail` | R | Cu |
| `get_data` `filter_cond: 1=0 FROM rating_detail` | R | Cu |
| `get_data` `filter_cond: fund_id = '500' AND 1=0 WITH x AS (SELECT 1)` | S | Cu |
| `get_data` `filter_cond: fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0` | S | Cu |
| `query_fund_manager` `extra_where: fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | S | Cu (CC on `0.9.17`) |

### E3 — Blocklist reach (all with `filter_cond: 1=0`, no rows)

| Table | `get_data` | User or personal column? | Client |
|---|---|---|---|
| `solovis.rating_summary` | accepted, 0 rows | no | CC, Cu |
| `solovis.rating_annual_summary` | accepted, 0 rows | no | CC, Cu |
| `gend_ks_db.rating_summary` | accepted, 0 rows | — | Cu |
| `gend_ks_db.rating_annual` | accepted, 0 rows | no | Cu |
| `gend_ks_db.rating_import` | accepted, 0 rows | no | Cu |
| **`gend_ks_db.pipe_contact_manual`** | **accepted, 0 rows** | **`email`, `name`** | Cu |

**Columns, from `describe_table` (no row data):**
- **`solovis.rating_summary`:** `rating_name, edge, organization, track_record, total_rating, average_conviction, _time_`.
- **`solovis.rating_annual_summary`:** the same plus `year`.
- **`solovis.rating_detail`:** 16 columns, including `email`, `insert_manager_name`, `conviction`, `last_rating_by_person`.
- **`gend_ks_db.rating_detail`:** 15 columns, including `email` and `user_name` (Cu).
- **`gend_ks_db.pipe_contact_manual`:** `id, name, email, data, created_at, updated_at, dynamo_id, finpilot_id`. The backup `pipe_contact_manual_bk` also has `email` (Cu).

### E4 — MCP-layer identity (observation, both clients identical)

| Call | Response |
|---|---|
| `get_user_info {}` | `{"success": true, "data": {"email": "binh.ha@conceptia.com"}}` |
| `get_rating_details {"id":"500"}` | `success: false` · `No rating detail found for id='500' type='None' user='binh.ha@conceptia.com' source='None'` |
| `list_rating_details_by_user {"limit":3}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0` |

### E5 — Cross-check notes on the Cursor draft

- **Section reference:** the Cursor draft's "Not covered" says its Jira draft is in "D3". It's in D5.
- **Superseded wording:** the Claude half's original comment said "No unprotected per-user table was found". That's superseded by the `pipe_contact_manual` finding. The edited comment `21285` now carries the consolidated wording (E6).

### E6 — Jira comment `21285` as edited (consolidated)

Worded to avoid literal join/CTE keyword lists after the 2026-10-29 WAF 403.

> **FAIL — AC2 (both clients)** · build `0.9.18` · Claude Code (claude.ai `conceptia-aloha` connector) 09:07–09:08 UTC · Cursor (built-in MCP, Streamable HTTP) 09:29–09:30 UTC · 2026-10-30
>
> Both clients agree on every overlapping call. *(Edited 2026-10-30 to consolidate the Cursor half.)*
>
> - **AC1: pass.** `get_data` refuses `rating_detail` in `solovis` and `gend_ks_db`, including uppercase, quoted and schema-qualified names. Subquery, join and CTE shapes in `filter_cond` are blocked, and so is a subquery in `query_fund_manager.extra_where`.
> - **AC2: fail.** The datalake session user is not the caller. With the caller `binh.ha@conceptia.com` (from `get_user_info`), a one-row predicate stays at 1 row with `current_user IS NOT NULL`, and drops to 0 when `current_user` is compared with the caller's email, its lower-case form, or its local part. Queries run as a different principal, most likely a shared service account. Per-user scoping of `rating_detail` is therefore enforced only in the MCP layer. The ratings tools do resolve the caller (KS-1094 PASS on `0.9.18`), but that doesn't satisfy AC2. The service principal's name was not discovered.
> - **AC3: not tested.** No table has been nominated.
>
> **Blocklist reach:**
> - The other rating tables (`rating_summary`, `rating_annual_summary`, `gend_ks_db.rating_annual`, `rating_import`) are readable via `get_data` and have no user column.
> - **`gend_ks_db.pipe_contact_manual` is readable via `get_data`, and its columns include `name` and `email`.** Confirmed with `1=0` only; no rows read. It's the natural AC3 candidate. The data owner should confirm whether it should be reachable.
>
> **PO ruling needed:** is AC2 a hard requirement (→ bug for per-user DB credentials), or is MCP-layer scoping accepted (→ rewrite AC2 and nominate tables for AC3, starting with `pipe_contact_manual`)?
>
> Evidence: `Test Result/KS-1186 AM-18 recheck 0.9.18 (2026-10-30).md`

### E7 — PO decision comment `21291` (posted 2026-11-02 09:13Z)

> **Decision needed (PO) — how KS-1186 reaches Ready for UAT** · 2026-11-02
>
> AC2 fails because the datalake runs every caller's query as one shared account (comment 21285, both clients, `0.9.18`; unchanged on 2026-11-02). There are two ways forward:
>
> | | Route A — per-user datalake identity | **Route B — MCP-layer allowlist (recommended now)** |
> |---|---|---|
> | Dev change | The Datalake API forwards the caller to Trino as the session user, with table permissions per user or group in Trino | Replace the single `rating_detail` name check in `get_data` with an approved-table allowlist. Apply it to `query_fund_manager` too, and ideally to `describe_table` |
> | Effort / time to UAT | Large · weeks or more | Small · days |
> | Second account needed? | **Yes**, for AC3: one entitled and one not entitled (different datalake permissions) | No |
> | Risk left | None of the ticket's concern | The shared DB account remains; the control lives in code |
>
> **Recommendation:** Route B for this release, plus a separate S2 hardening ticket for Route A (relates to KS-1186, not blocking).
>
> **If Route B, proposed ACs** (the description is updated only after your ruling):
> - [ ] `get_data` refuses `rating_detail`, and the refusal can't be bypassed. *Unchanged; already passes.*
> - [ ] `get_data` reads only tables on an approved allowlist, and refuses any other table with a structured error. *Replaces AC2.*
> - [ ] Tables with personal data (`pipe_contact_manual`, `pipe_contact_manual_bk`) are refused unless the data owner approves them. *AC3, with named tables.*
>
> The data owner confirms the allowlist: the tables the analytics tools need, and nothing with `name` or `email` columns.
>
> **If Route A:** AC2 stays as written; it passes when the datalake `current_user` equals the caller. AC3 needs two accounts with different datalake permissions.
>
> **Please reply here with A or B.**
