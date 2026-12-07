# Jira Filing Queue — 3rd cycle (build 0.9.11)

**Why this exists.** On 2026-09-29 the Atlassian connector returned `403 "The app is not installed on this instance"` on every write (create + comment), mid-session, after earlier writes had succeeded. Nothing below could be filed. Everything is ready to paste once the connector is reconnected (or file from an interactive session / the Jira UI).

**Order:** create 3 bugs → create 3 stories → comment + transition 11 fixed tickets.

All items: project **KS**, parent **KS-1066**. Transition IDs on this workflow — Ready for UAT = **41**, In Progress = **21**.

---

## A. New bugs to create (3)

### A1 · Bug · S2 security · labels: MCP-Aloha, S2, security, retest-2026-09 · priority High
**Summary:** [MCP-Aloha] Bug: get_data filter_cond subquery bypasses the rating_detail block (SQL injection)

> ### Finding
> **SQLI-1** · **S2 High (security)** · 3rd QA cycle, build `0.9.11` · Canonical id: **NEW-44** (a QA finding ref, not a Jira key)
>
> ### Severity rationale
> `get_data` blocks the sensitive table `rating_detail` by name on its `table_name` parameter. That block is **not** applied to table names inside `filter_cond`. The `filter_cond` validator is a keyword blocklist (`;`, `--`, `/*`, `UNION`, DDL/DML) that does not reject a `SELECT` subquery, so a subquery naming the blocked table is accepted and executed. The advertised contract — "single-table boolean predicate only" — is not enforced.
>
> ### Reproduction (read-only, confirmed 2026-09-28; `AND 1=0` so no rows return)
> Direct path correctly blocked:
> `get_data {"db_name":"solovis","table_name":"rating_detail"}` → `status: error`, "cannot query rating_detail".
> Subquery path NOT blocked:
> `get_data {"db_name":"solovis","table_name":"fund_ror","filter_cond":"fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"}` → `status: success`, wrapped SQL `... WHERE (fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0) ... LIMIT 1001`.
> Control (non-blocked table) also executes: `SELECT fund_id FROM fund_manager`.
>
> ### Expected
> The block is enforced against every table the statement touches, or `filter_cond` is parsed and subqueries rejected, or access is enforced at the datalake role level.
>
> ### Not done
> Returning actual `rating_detail` rows was deliberately not attempted (`AND 1=0`). Bypass established without exfiltration.
>
> ### Client / build
> Claude Code desktop, native HTTP · `https://mcp.conceptia.com/aloha/mcp` · build `0.9.11` · 2026-09-28 10:25Z

### A2 · Bug · S2 · labels: MCP-Aloha, S2, retest-2026-09 · priority High
**Summary:** [MCP-Aloha] Bug: get_cambridge_benchmarks times out on populated queries and wraps the timeout as success

> ### Finding
> **CB-TIMEOUT** · **S2 High** · 3rd QA cycle, build `0.9.11` · Canonical id: **NEW-45**
>
> ### Severity rationale
> `get_cambridge_benchmarks` cannot return real data within the client timeout; when the backend query times out it reports `status: success` with the error as a fake benchmark row and `row_count: 1`. Non-functional for populated queries; breaks envelope discipline (NEW-40 class).
>
> ### Reproduction (2026-09-28 10:31Z)
> `{"asset_class":"Buyout","geography":"United States","limit":2}` → `status: success`, `row_count: 1`, `benchmarks:[{"message":"execution error:query timed out"}]`.
> `{"asset_class":"Venture","geography":"United States","limit":3}` → no response (MCP timeout).
> Empty combo → clean `row_count: 0`; unknown value → error listing known values (KS-1139 works).
>
> ### Expected
> Populated queries return within the timeout; a backend timeout returns `status: error`, never a success envelope with the error as a row.
>
> ### Blocks
> KS-1136 (as_of_date happy path) and KS-1137 (limit cap) — both need a populated response this tool cannot return.
>
> ### Client / build
> Claude Code desktop, native HTTP · `https://mcp.conceptia.com/aloha/mcp` · `0.9.11` · 2026-09-28 10:31Z

### A3 · Bug · S1 availability · labels: MCP-Aloha, S1, retest-2026-09 · priority Highest
**Summary:** [MCP-Aloha] Bug: full server unresponsiveness correlated with get_cambridge_benchmarks slow query

> ### Finding
> **AVAIL-1** · **S1 High (availability) — causation not proven** · 3rd QA cycle, build `0.9.11` · Canonical id: **NEW-46**
>
> ### Severity rationale
> If confirmed, one user-triggerable slow query on `get_cambridge_benchmarks` can render the entire server unresponsive to all callers, including unauthenticated static endpoints — a shared-availability failure and production blocker. Causation must be confirmed from server logs.
>
> ### Observation (2026-09-28)
> 10:31Z two `get_cambridge_benchmarks` populated calls timed out (NEW-45). 10:37Z `health_check`, every tool, and the unauthenticated static `/.well-known/oauth-authorization-server` all timed out at 30 s (earlier: instant). Process restarted: uptime start moved 08:05Z → 14:15Z.
>
> ### Expected
> A slow/unbounded query on one tool must not exhaust the server for others (per-query timeouts, pool/worker isolation).
>
> ### Not reproduced deliberately
> Re-running the trigger would be a DoS test; not performed. Confirm from gateway/datalake logs for **2026-09-28 10:31–10:37Z** (pool exhaustion / unbounded query).
>
> ### Client / build
> Claude Code desktop + curl 8.21.0 · `0.9.11` · 2026-09-28 10:31–10:37Z

---

## B. Stories to create (3) — datalake-tool coverage under KS-1066

Draft IDs **AM-16/17/18** (user-authorised 2026-09-28; add to the Draft ID ↔ Jira map in `01_Aloha_MCP_Test_Plan.md` on filing). Acceptance = checkboxes (house style; not `harness-ux`). Full evidence in `AM-16 Datalake Tools 3rd Test Result.md`.

### B1 · Story · AM-16 — Datalake tool input validation
The four datalake tools (`list_tables`, `show_schemas`, `describe_table`, `get_data`) were exposed on 2026-09-28 (surface 30→34, build unchanged `0.9.11`). Their descriptions make validation claims; this story tests them.
- [ ] `get_data.filter_cond` rejects `;`, `--`, `/* */`, `UNION`, DDL/DML — including case/whitespace variants — without executing
- [ ] `filter_cond` **rejects subqueries** (currently FAILS — see the SQLI-1 bug)
- [ ] `db_name` / `table_name` reject non-identifier input (dots, quotes, path separators, unicode, empty) on all four tools
- [ ] `filter_cond` enforces its 2048-char limit at the boundary
- [ ] No rejection path executes SQL

### B2 · Story · AM-17 — Datalake payload discipline & error hygiene
- [ ] `get_data` sets `truncated: true` when the 1000-row cap is hit (KS-1092)
- [ ] All four tools cap payload bytes and report honestly (KS-1093)
- [ ] `describe_table` errors are sanitized — no Trino/Java/Mongo internals (KS-1095 — currently FAILS)
- [ ] Invalid `db_name` on `list_tables` returns a structured error (KS-1140)
- [ ] A not-found is not returned as `status: success` (NEW-40)

### B3 · Story · AM-18 — Datalake access scoping
`get_data` blocks one table by name and advises "use least-privilege DB roles" — advice, not an enforced control.
- [ ] `get_data` refuses `rating_detail` and the refusal cannot be bypassed via a `filter_cond` subquery (currently FAILS — SQLI-1)
- [ ] Datalake queries run under the caller's identity, not a shared service account
- [ ] A table the caller is not entitled to read is refused (NOT TESTED — no table nominated; dropped by agreement 2026-09-28)

---

## C. Verification comments + transitions on fixed tickets (11)

**Comment then transition to Ready for UAT (id 41)** — except KS-1089 and KS-1091 which are **already Ready for UAT** (comment only, no transition).

Each comment body (Genre A):

**KS-1089** (comment only) — `**PASS** · build 0.9.11 · Claude Code desktop, native HTTP · 2026-09-29. intraday_fund_returns {run_mode:direct} → data:[], data_available:false — honest empty flag, not the old all-zeros. Fixed.`

**KS-1091** (comment only) — `**PASS** · build 0.9.11 · 2026-09-29. get_fee_model_defaults(fund_id:500) emits pre-aliased params (mgt_fee, perf_fee, hwm_status…); forwarded directly into fee_model → status:success, gross returns produced. Defaults now compose into fee_model. Fixed.`

**KS-1096** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. calculate_drawdown{fund_id:500,start_date:2026-01-01,end_date:2026-07-31} → analysis_period matches, total_periods:7, max_drawdown -0.0196 on 2026-03-31. Headline stats reflect the window. ⚠️ Minor: top_3_losses carries positive values when <3 down months (cosmetic).`

**KS-1138** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. search_crbm_index{names:[S&P 500, MSCI World], limit:2} → row_count 2, one hit per phrase. No starvation under a limit below phrase count.`

**KS-1139** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. get_cambridge_benchmarks with bogus asset_class/geography → status:error naming both and listing known values (5 asset classes, 65 geographies). Discovery path via error now exists.`

**KS-1142** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. search_funds{search_term:"@#$%"} → error "has no alphanumeric characters". No longer 320 irrelevant funds.`

**KS-1144** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. search_all_funds / search_albourne_funds → manager_name present in every match (e.g. "Citadel Advisors LLC", "Altimeter Capital Management, LP").`

**KS-1145** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. query_fund_manager with an invalid field → error lists all 31 allowlisted columns. Reference error restored.`

**KS-1146** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. get_top_funds_by_returns / get_bottom_funds_by_returns → success prose now in top-level "message"; no "error" key on success.`

**KS-1147** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. fee_model with composed defaults (fund 500) → status:success, gross returns over 374 periods, no ".dt accessor" error.`

**KS-1149** → UAT — `**PASS** · build 0.9.11 · 2026-09-29. equity_beta{limit:2} → row_count 2, truncated:true. limit honoured; output bounded.`

---

## D. Do NOT transition
- **KS-1133, KS-1134, KS-1135** — already moved to In Progress (still failing on 0.9.11).
- **KS-1136, KS-1137** — leave in Development Complete; blocked by NEW-45 (comment optional: "re-test blocked — get_cambridge_benchmarks times out on populated queries, see NEW-45").
- **KS-1095** — still fails (describe_table stack traces); leave open.
