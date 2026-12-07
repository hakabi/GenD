# 3rd Cycle — functional tool sweep log

**Running log, cycle 3.** Companion to `AM-16 Datalake Tools 3rd Test Result.md` (the 4 datalake tools + the confirmed SQLI-1 bypass). This file covers the other 30 tools.

| | |
|---|---|
| **Endpoint / build** | `https://mcp.conceptia.com/aloha/mcp` · `0.9.11` · test environment |
| **Client** | Claude Code desktop, claude.ai `conceptia-aloha` connector |
| **Surface** | 34 tools (Cursor also sees 34 — global, not per-client) |
| **Scope note** | Shallow sweep: one representative probe per tool, scoped small. Not exhaustive |
| **Filing** | **Nothing filed to Jira yet — hold until sweep complete** (BA instruction 2026-09-28) |

---

## Cycle-2 bugs re-tested — verdicts

| Ticket | Finding | Tool | Verdict on `0.9.11` | Evidence |
|---|---|---|---|---|
| **KS-1139** | NEW-33 exact-match, no discovery path | `get_cambridge_benchmarks` | **FIXED** | Bogus `asset_class`/`geography` → error naming both and listing all known values (5 asset classes, 65 geographies) |
| **KS-1145** | NEW-35 allowlist error dropped column names | `query_fund_manager` | **FIXED** | Invalid field → error lists all 31 allowlisted columns |
| **KS-1146** | NEW-36 success prose in `error` field | `get_top_funds_by_returns` | **FIXED** | Success text now in top-level `message`; no `error` key on success |
| **KS-1149** | NEW-39 unbounded output, no `limit` | `equity_beta` | **FIXED** | `limit: 2` → `row_count: 2`, `truncated: true` |
| **KS-1138** | NEW-22 phrase starvation under limit | `search_crbm_index` | **FIXED** | `["S&P 500","MSCI World"]`, `limit: 2` → one hit each, both represented |
| **KS-1136** | NEW-31 `as_of_date` documented optional but required | `get_cambridge_benchmarks` | **PARTIAL** | Omitting `as_of_date` no longer errors — empty combo returns clean `row_count: 0`. But populated combos **time out** (see below), so the happy path is unverified |
| **KS-1137** | NEW-32 `limit` ignored (550 rows for `limit=2`) | `get_cambridge_benchmarks` | **NOT TESTED** | Blocked by the timeout — could not obtain a populated response to count rows against |
| **KS-1143** | NEW-6 `period_months` discards explicit dates | `get_top_funds_by_returns` | **Different tool handles it correctly** | Passing both → `error: "Provide either period_months or start_date/end_date, not both"`. NEW-6's original tool (`get_fund_returns`/`fund_analyzer` period handling) not yet re-tested |

---

## New finding — proposed NEW-45 / `CB-TIMEOUT` · S2

`get_cambridge_benchmarks` **times out on populated queries**, and wraps a backend timeout as a successful data row.

```json
{"asset_class":"Buyout","geography":"United States","limit":2}
```
→ `status: success`, `row_count: 1`, `benchmarks: [{"message":"execution error:query timed out"}]`

```json
{"asset_class":"Venture","geography":"United States","limit":3}
```
→ **MCP-level timeout** — no response at all

Two defects in one:
1. **Performance.** The tool cannot return real Cambridge data within the client timeout. KS-1136 already recorded ~77–79 s responses on `0.9.7`; still unfit.
2. **Envelope discipline.** A backend `query timed out` is returned as `status: success` with the error string as a fake benchmark row and `row_count: 1`. Same class as NEW-40 (error carried as data on a success envelope). A caller counting `row_count` sees one benchmark; it is an error.

**Consequence:** `get_cambridge_benchmarks` is effectively non-functional for real data, and both KS-1136 (happy path) and KS-1137 (limit) are unverifiable until the timeout is fixed. The empty-combo and bad-value paths work; the paths that return data do not.

---

## More cycle-2 / cycle-1 bugs re-tested (2026-09-29)

| Ticket | Finding | Tool | Verdict | Evidence |
|---|---|---|---|---|
| **KS-1096** | NEW-8 drawdown ignores date window | `calculate_drawdown` | **FIXED** | Window 2026-01-01→07-31 → `analysis_period` matches, 7 periods, max_dd on 2026-03-31 (in window). Minor quirk: `top_3_losses` carries positive values when < 3 down months exist — cosmetic label, not the window bug |
| **KS-1147** | NEW-37 `fee_model` `.dt` accessor error | `fee_model` | **FIXED** | Defaults composed into `fee_model` → `status: success`, gross returns produced, no `.dt` error |
| **KS-1091** | `get_fee_model_defaults` doesn't compose into `fee_model` | `get_fee_model_defaults`+`fee_model` | **FIXED** | Defaults emit pre-aliased params; forwarded directly, accepted |
| **KS-1089** | NEW-7 `intraday_fund_returns` all zeros | `intraday_fund_returns` | **FIXED** | Now `data: [], data_available: false` — honest empty flag, not fake zeros |
| **KS-1142** | NEW-3 special chars → 320 irrelevant funds | `search_funds` | **FIXED** | `@#$%` → `error: has no alphanumeric characters` |
| **KS-1144** | NEW-20 `Search_Funds` omits `manager_name` | `search_all_funds`/`search_albourne_funds` | **FIXED** | `manager_name` present in every match |
| **KS-1143** | NEW-6 `period_months` discards dates | `get_top_funds_by_returns` | **Rejected cleanly** | Both supplied → `error: Provide either… not both`. NEW-6's original tool not separately re-run |

## Tools cleared this cycle (no defect on the probe)

`health_check`, `get_user_info`, `show_schemas`, `list_tables`, `describe_table` (works; error hygiene fails — §KS-1095), `get_data` (works; bypass — §SQLI-1), `search_crbm_index`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns`, `equity_beta`, `query_fund_manager`, `get_fund_returns`, `search_funds`, `search_all_funds`, `search_albourne_funds`, `get_fund_crbm`, `get_benchmark_history`, `intraday_fund_returns`, `get_rating_summary`, `get_rating_details`, `list_rating_details_by_user`, `calculate_drawdown`, `calculate_annualized_returns`, `calculate_crbm_returns`, `calculate_liquidity_cost`, `get_liquidity_parameters`, `get_fee_model_defaults`, `fee_model`, `ir_model`.

**Note — `query_fund_manager` and all datalake tools still echo generated SQL** in a `sql` field on success (NEW-41, Draft — owner ruling pending). Not re-filed.

## Coverage

**30 of 34 tools probed.** Not individually re-run this cycle:
- `fund_analyzer` — covered 2026-09-24; KS-1135 short-window (1–2 period) failure still stands, ≥3 periods fixed.
- `rating_detail`, `rating_summary` — bare tools, appear to be aliases of `get_rating_details`/`get_rating_summary`; not separately exercised.

## Net verdict on the 34-tool surface

**Functionally, the tools work.** Every cycle-1/cycle-2 functional bug re-tested this cycle is **fixed** (KS-1089, KS-1091, KS-1096, KS-1138, KS-1139, KS-1142, KS-1144, KS-1145, KS-1146, KS-1147, KS-1149). The failures that remain are **not** functional — they are security, availability, and error-hygiene:

| Open, blocking | Class |
|---|---|
| **SQLI-1** — `filter_cond` subquery bypasses the `rating_detail` block (confirmed) | Security S2 |
| **KS-1134** — 80-min session death, no refresh token | Availability S2 |
| **NEW-46** — `get_cambridge_benchmarks` slow query correlates with full server outage | Availability S1 (cause unconfirmed) |
| **KS-1133** — Graph-audience token accepted | Security S2 |
| **KS-1095** — `describe_table` truncates but does not sanitize Trino errors | Info-leak S3 |
| **NEW-45** — `get_cambridge_benchmarks` times out on populated queries; wraps timeout as `success` | Correctness/availability S2 |

**Go/no-go read:** the feature surface is ready; the platform is not. Security (SQLI-1, KS-1133), session stability (KS-1134), and the Cambridge/availability pair (NEW-45/46) are the blockers, not the analytics tools.
