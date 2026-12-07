# Aloha MCP — Tool Reference

> **What this file is.** The single reference for what the Aloha MCP server exposes: every tool, every parameter, the server's own description text verbatim, the documented behavioural rules, and how the surface has drifted across builds.
> **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · **Story:** [KS-1071](https://gendvn.atlassian.net/browse/KS-1071)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP)
> **Current build:** `0.9.11` (cycle 3, 2026-09-29). The verbatim tool/parameter text in §10 and the surface tables below are a **`0.9.7` capture (2026-08-21)** and have **not** been re-captured on `0.9.11` — treat them as `0.9.7` until refreshed.
> **⚠️ Known `0.9.11` deltas (cycle 3):** the 4 datalake tools (`list_tables`, `show_schemas`, `describe_table`, `get_data`) were **withheld on `0.9.7` and re-exposed** — surface reads **34 exposed** on `0.9.11`. Several tool descriptions now **embed fix claims** (e.g. `get_data` cites the `rating_detail` block + `filter_cond` validation, `describe_table` claims sanitized errors, `get_cambridge_benchmarks` cites KS-1136/1137/1139). Those description changes and the current findings are recorded in `03_Aloha_MCP_Findings.md` (3rd-cycle section) — **a full §10 re-capture on `0.9.11` is still outstanding.**
> **Last capture:** 2026-08-21, Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.

> **This file replaces four dated captures** — the 2026-08-05, 08-06, 08-11 and 08-21 tool inventories, and the `baseline/` folder they lived in. Every tool description and parameter description is kept **verbatim** (§10). What was compressed is the *repetition*: three earlier captures listed the same 34 tool names, and those three lists are now one drift table (§2). Merged 2026-08-25.

**Conventions.** `R` = read · `C` = compute/derive · `W` = write · **req** = required · *(opt)* = optional.
All description text in §10 is **verbatim from the server**. Typos — `crystialized_paid` — are reproduced as-is.

**Finding IDs.** `O-nn`, `NEW-nn`, `R-nn` and `F11` are internal QA references, **not Jira keys**. There is no `O`, `NEW` or `R` project — `browse/NEW-22` will 404. Canonical index: `03_Aloha_MCP_Findings.md` §2.

---

## 1. Current surface — 34 tools exposed on build `0.9.11`

> **`0.9.11` (cycle 3, 2026-09-29):** 34 tools exposed. `smpublic_main_v3` dropped; the 4 datalake tools (`show_schemas`, `list_tables`, `describe_table`, `get_data`) re-exposed after being withheld on `0.9.7`. Full current text in §10. The historical `0.9.5`→`0.9.7` drift table below is retained as-is.

### Historical drift — 35 tools on build `0.9.7`

| Metric | 2026-08-06 (`0.9.5`) | **2026-08-21 (`0.9.7`)** | Delta |
|---|---|---|---|
| Tool count | 34 | **35** | **+1** |
| Read | 25 | **26** | +1 |
| Compute | 9 | **9** | 0 |
| **Write-capable** | 0 found | **0 found** | 0 |
| Duplicate alias pairs | 3 | **3** | 0 |
| Tools with no required params | 13 | **13** | 0 |

**Delta, tool-by-tool:** `get_cambridge_benchmarks` **added**. Nothing removed. No rename, no signature change on any pre-existing tool.

### Fund search & resolution (5)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 1 | `Search_Funds` | R | `search_term` | — |
| 2 | `search_funds` | R | `search_term` | — · *alias of #1* |
| 3 | `search_all_funds` | R | `search_term` | — |
| 4 | `search_albourne_funds` | R | `search_term` | — |
| 5 | `search_crbm_index` | R | `names` | `limit`, `match_mode`, `split_commas` |

### Bundled analysis (2)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 6 | `fund_analyzer` | C | `start_date` | 18 params — `fund_id`, `search_term`, `end_date`, `custom_start_date_1/2`, `custom_end_date_1/2`, `include_*` ×7, `fee_model_calculation_type`, `fee_model_periods`, `crbm_frequency`, `gate` |
| 7 | `smpublic_main_v3` | C | *(none)* | *(none)* — **zero-parameter (O10)** |

### Returns & performance (7)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 8 | `get_fund_returns` | R | `fund_ids`, `start_date`, `end_date` | — |
| 9 | `calculate_annualized_returns` | C | `fund_ids` | `start_date`, `end_date`, `period_months`, `return_type` |
| 10 | `calculate_drawdown` | C | `fund_id` | `start_date`, `end_date`, `return_type`, `include_drawdown_graph`, `include_drawdown_table`, `include_performance_returns` |
| 11 | `get_top_funds_by_returns` | R | *(none)* | `start_date`, `end_date`, `period_months`, `return_type`, `top_n` |
| 12 | `get_bottom_funds_by_returns` | R | *(none)* | same as #11 |
| 13 | `intraday_fund_returns` | R | *(none)* | `run_mode` |
| 14 | `equity_beta` | C | *(none)* | `as_of_date` |

### Benchmarks & CRBM (4) — *was 3*

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 15 | `get_benchmark_history` | R | `benchmark_ids`, `start_date`, `end_date` | `frequency`, `long_format` |
| 16 | `get_fund_crbm` | R | *(none)* | `fund_id`, `include_benchmark_info`, `include_weights` |
| 17 | `calculate_crbm_returns` | C | `fund_id`, `start_date`, `end_date` | `frequency` |
| 18 | **`get_cambridge_benchmarks`** | R | `asset_class`, `geography` | `as_of_date`, `limit`, `use_nearest` — **NEW in 0.9.7; see §6** |

### Fees, IR, liquidity (6)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 19 | `fee_model` | C | **15 required** — `fund_id`, `benchmark`, `translation`, `mgt_fee`, `mgt_fee_freq`, `perf_fee`, `hwm_status`, `hurdle_status`, `ramp_type`, `hurdle_fixed`, `hurdle_type`, `perf_return`, `catch_up`, `catch_up_perc_soft`, `crystialized_paid` | `calculation_type`, `dates`, `returns`, `periods`, `start_date`, `end_date` |
| 20 | `get_fee_model_defaults` | R | *(none)* | `fund_id` |
| 21 | `ir_model` | C | *(none)* | `fund_ids`, `force_implementation` |
| 22 | `calculate_liquidity_cost` | C | `fund_id` | `gate`, `lockup_months`, `redemption_freq_months`, `side_pocket_max_pct`, `side_pocket_prob`, `inception_date`, `asset_category`, `fund_liquidity_type`, `source` |
| 23 | `get_liquidity_parameters` | R | *(none)* | `fund_id` |
| 24 | `query_fund_manager` | R | `fields` | `asset_class_0`, `asset_class_1`, `fund_ids`, `extra_where`, `limit` |

### Ratings (5)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 25 | `get_rating_details` | R | `id` | `source`, `type`, **`user`** |
| 26 | `rating_detail` | R | `id` | `source`, `type`, **`user`** · *alias of #25* |
| 27 | `get_rating_summary` | R | `id` | `source`, `type` — *no `user`* |
| 28 | `rating_summary` | R | `id` | `source`, `type` · *alias of #27* |
| 29 | `list_rating_details_by_user` | R | *(none)* | `limit`, `source`, **`user`** |

### Datalake / schema introspection (6)

| # | Tool | R/C/W | Required | Optional |
|---|---|:--:|---|---|
| 30 | `show_schemas` | R | *(none)* | `catalog` |
| 31 | `list_tables` | R | `db_name` | — |
| 32 | `describe_table` | R | `db_name`, `table_name` | — |
| 33 | `get_data` | R | `db_name`, `table_name` | `filter_cond` |
| 34 | `get_user_info` | R | *(none)* | — |
| 35 | `health_check` | R | *(none)* | — |

---

## 2. Drift history — four captures, one table

This replaces the three superseded dated files. **Tool names were byte-identical across all three `0.9.5` captures**, so listing them three times added nothing; what mattered was the delta, and the delta was zero until the build changed.

| Capture | Build | Tools | Delta | What that capture added |
|---|---|:--:|:--:|---|
| 2026-08-05 | `0.9.5` | 34 | *baseline* | First inventory. Names + parameter names only; tool descriptions truncated at ~100 chars |
| 2026-08-06 | `0.9.5` | 34 | **0** | Re-capture, byte-identical names. Became the canonical drift reference for cycle 1 |
| 2026-08-11 | `0.9.5` | 34 | **0** | **Full untruncated descriptions + all 118 parameter descriptions.** Recovered rules R1–R11, invisible in the earlier two |
| **2026-08-21** | **`0.9.7`** | **35** | **+1** | `get_cambridge_benchmarks` added; nothing removed. **Current canonical.** R12 recovered |

**Why the 08-11 capture mattered.** The first two files record tool and parameter *names* only. A server-side wording change — *"all public-sleeve funds"* → *"all funds"* — would have passed unnoticed, and eleven hard behavioural rules were invisible behind the truncation. Those rules are §8; the full text they came from is §10.

⚠️ **A dump artefact worth not re-deriving.** A 2026-08-20 Cursor listing appeared to show 34 tools and to be missing `search_funds`. It was an incomplete dump, **not** a per-client difference: both clients see 35, with `search_funds` and `get_cambridge_benchmarks` live-served with full schemas. Positive evidence beats an absence in a listing.

**Anything in this repo citing "34 tools" describes `0.9.5` and is stale for the current build.**

---

## 3. Write capability

**0 write-capable tools found** — unchanged across all four captures.

Same caveat as cycle 1, still not discharged: this rests on **schema and description analysis**, not behavioural proof. Nothing mutating was attempted, correctly, since both cycles authorise read-only use. Plan §9 Q2 asked the service owners to confirm independently and **remains unanswered in writing after two cycles**.

`get_data` rejects `;`, SQL comments, `UNION` and DDL/DML keywords; `query_fund_manager.extra_where` is *"validated like `get_data` `filter_cond`"*. Both are read-path SQL surfaces whose validators are asserted but untested.

---

## 4. Duplicate aliases (O5) — all three pairs still present

| Pair | Schema | Description |
|---|---|---|
| `search_funds` ≡ `Search_Funds` | Identical | Differs — #2 reads *"Alias for Search_Funds"* |
| `rating_detail` ≡ `get_rating_details` | Identical | Differs — *"Same as get_rating_details"* |
| `rating_summary` ≡ `get_rating_summary` | Identical | Differs — *"Same as get_rating_summary"* |

Parameter sets are byte-identical within each pair. Live re-confirmed 2026-08-21: `search_funds("Citadel Kensington Global Strategies")` and `Search_Funds(...)` both return `fund_id: "500"`, source `solovis`, count 1 — byte-identical payloads.

**Still awaiting an owner ruling** (plan §9 Q6): are the aliases intentional, and can they be hidden from the tool list?

---

## 5. Tools with no required parameters (13) — unchanged

`smpublic_main_v3` · `get_top_funds_by_returns` · `get_bottom_funds_by_returns` · `intraday_fund_returns` · `equity_beta` · `get_fund_crbm` · `get_fee_model_defaults` · `ir_model` · `get_liquidity_parameters` · `list_rating_details_by_user` · `show_schemas` · `get_user_info` · `health_check`

Of these, the ones that return an **all-funds** result when called bare: `get_top_funds_by_returns`, `get_bottom_funds_by_returns`, `get_fund_crbm`, `get_fee_model_defaults`, `ir_model`, `get_liquidity_parameters`, `list_rating_details_by_user`.

**Four explicitly document returning every fund** when their optional filter is omitted: `get_fund_crbm`, `get_fee_model_defaults`, `get_liquidity_parameters`, `ir_model` (public sleeve only). See [KS-1093](https://gendvn.atlassian.net/browse/KS-1093).

⚠️ **AC3 correction from cycle 2.** Cycle 1 listed **six** tools in the "returns everything when the optional filter is omitted" set. `get_top_funds_by_returns` and `get_bottom_funds_by_returns` do **not** belong — both require either `period_months` or a date pair and error clearly when given neither. **The set is five.**

`get_cambridge_benchmarks` does not join this list — it requires two params — but see §6: its `limit` is inert, so it belongs to the same **unbounded-response** risk class.

---

## 6. `get_cambridge_benchmarks` — the one new tool, and it is not safely usable

Three defects, reproduced live on 2026-08-21 and **two-client confirmed** in cycle 2. All three are now filed.

| Finding | Ticket | Defect | Evidence |
|---|---|---|---|
| **NEW-31** *(`CB-1`)* | [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | `as_of_date` is documented optional — *"Without as_of_date, returns matching rows capped by limit"* — but omitting it raises. Response: `{"status":"error","error":"'as_of_date'"}`, a bare Python `KeyError` repr. **Fails slowly: ~77–79 s**, suggesting it queries the table then falls over on the missing key rather than validating up front | Reproduced with both an invalid and a valid `asset_class`/`geography` pair, both clients |
| **NEW-33** *(`CB-2`)* | [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | `asset_class` and `geography` are required **exact-match** strings with **no discovery path** anywhere in the catalog. Wrong values return `status: success`, `row_count: 0` — indistinguishable from "no data for that period" | `asset_class: "Private Equity"` → 0 rows, success. Real values are `Buyout`, `Energy`, `Growth Equity`; geographies include `United States`, `U.S.-North America-Developed`, `Global`, `U.S. Cross-Region`, `Europe`, `Asia/Pacific` — recoverable **only** by querying `ks_model.cambridge_benchmark` directly |
| **NEW-32** *(`CB-3`)* | [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | `limit` is **silently ignored** on the `as_of_date` path — the only path that works. The only tool in the catalog that advertises a `limit` and ignores it | `limit: 2` with `asset_class: "Buyout"`, `geography: "United States"`, `as_of_date: "2022-09-30"` → **`row_count: 550`, 1,147,397 bytes**. Byte-identical on both clients |

**Net effect: the documented bounded call errors out, and the working call is unbounded.** Worse than having no limit, because the caller believes they bounded it.

`CB-1` / `CB-2` / `CB-3` were the labels used in the 2nd-cycle reports. They are **cycle-local aliases, not a namespace** — cite `NEW-31/32/33` or the ticket.

---

## 7. `get_data` — the response cap flag misreports

`get_data(ks_model, cambridge_benchmark, filter_cond="vintage_year = 2020 AND irr_median_lp_pct IS NOT NULL")` returned:

```
"row_limit": 1000, "row_count": 1000, "truncated": false
```

with a **2.0 MB** payload. The row cap is enforced (SQL wraps `LIMIT 1000`), but `truncated: false` is reported on a page where `row_count == row_limit` exactly, and where the returned page spans only 3 asset classes and 10 geographies of a visibly wider set. An agent reading `truncated: false` concludes it holds the complete result. Filed as [KS-1092](https://gendvn.atlassian.net/browse/KS-1092).

⚠️ **Use the right evidence when verifying KS-1092.** The unfiltered `fund_ror` case returns exactly 1000 rows and is capped by definition — that is the proof. **Do not attach the `fund_manager` case** (696 rows): that is below the cap, so `truncated: false` is correct there and would read as a false positive.

Separately: the cap is on **rows, not payload size**. 1000 rows × 48 columns = 2 MB in one MCP response. See [KS-1093](https://gendvn.atlassian.net/browse/KS-1093).

---

## 8. Behavioural rules R1–R12 — documented by the server, still untested

These are documented server-side but appear **nowhere** in the test plan or the ticket drafts — they were hidden behind description truncation or in uncaptured parameter text until the 2026-08-11 capture. Each is testable. **After two cycles, none has a test case.**

| # | Tool | Documented rule | Test status |
|---|---|---|---|
| **R1** | `get_top_funds_by_returns`, `get_bottom_funds_by_returns` | *"Funds are excluded unless they have a non-null return for every month-end in the requested window (no gaps)."* Top/bottom lists silently omit any fund with a single missing month | **No test case.** ✅ **But no longer silent on 0.9.7** — the response now states `total_funds_analyzed: 49` vs `total_funds_with_data: 70` with the exclusion rule named. The exclusion still happens; it is now visible |
| **R2** | `fund_analyzer` | `include_liquidity_cost: false` does not merely drop a slice — it switches the dashboard from **load_data V3 to V2** | **No test case.** O3's "all slices off → 613 KB" measurement was taken on a *different code path* than the default. Confirmed via the response's own `api_version` field in cycle 2 |
| **R3** | `ir_model` | *"Mixed sleeves in one call is rejected unless force_implementation is set."* | **No test case** |
| **R4** | `ir_model` | `force_implementation: 'private'` still requires `fund_ids` | **No test case** |
| **R5** | `fee_model` | `periods` — *"Note: Currently retrieves all available periods from Solovis."* The parameter is documented as non-functional | **No test case.** Explains KS-1076's "~373 periods when dates omitted" |
| **R6** | `fee_model` | `benchmark` is dual-mode: a numeric string = constant per-period return; otherwise a benchmark id resolved against the datalake | **No test case** |
| **R7** | `calculate_liquidity_cost` vs `fund_analyzer` | **Contradictory gate defaults.** `calculate_liquidity_cost.gate` omitted → *"defaults to 1.0 (not read from Solovis)"*; `fund_analyzer.gate` omitted → *"uses Solovis investor_gate_pct"*. Same concept, opposite behaviour | **No test case.** ⚠️ Cycle 2 measured the consequence — see `GATE-1` below |
| **R8** | `fund_analyzer` | `custom_start_date_1/2` — *"Month-end = exclusive (next month first); non-month-end includes that month's EOM"* | **No test case.** Subtle inclusivity rule on an untested parameter |
| **R9** | `fund_analyzer` | `end_date` omitted → month-end of latest Solovis return for the fund | ✅ **Now evidenced on 0.9.7** — the response carries `end_date_source: "latest_solovis_return_month_end"` |
| **R10** | `get_data` | `filter_cond` max **2048 chars**; `rating_detail` table blocked | Block tested in KS-1078; **2048-char limit still not tested** |
| **R11** | `search_crbm_index` | `split_commas` default **true** — a string containing commas is silently split into separate OR phrases | **No test case.** Same OR-semantics machinery as NEW-22 ([KS-1138](https://gendvn.atlassian.net/browse/KS-1138)) — **probably one fix, not two** |
| **R12** | `get_cambridge_benchmarks` | `use_nearest` defaults **true**, silently substituting the nearest prior as-of date | **No test case.** New in 0.9.7. Same silent-substitution class as R1 and R11 |

**`GATE-1` — R7's consequence, measured but not yet ticketed.** Solovis `investor_gate_pct` is **0.0** for fund 500, yet `calculate_liquidity_cost` **and** `fund_analyzer` both report `gate: 1.0`. `fund_analyzer`'s schema says it uses the Solovis value; it does not. Separately, `get_liquidity_parameters` reports `1.0` where `get_fee_model_defaults` reports `0.0` for the same fund. **One of them is substituting a default and presenting it as data.** No ticket and no register row yet.

---

## 9. Identity (O4) — unchanged across both cycles

`get_user_info` → `{"success": false, "error": "No user email found in request headers."}` on `0.9.7`. The tool's own description concedes the design: *"informational only; no auth in this service"*.

**This matters more than it looks.** `get_rating_details`, `rating_detail` and `list_rating_details_by_user` resolve their user as: explicit **`user` parameter** → `X-User-Email` header → `MCP_DEFAULT_USER_EMAIL`. With the header absent (O4), every caller falls back to a **single server-configured identity**, and any caller may override scope by passing `user` outright.

Filed as [KS-1094](https://gendvn.atlassian.net/browse/KS-1094), **still reproducing**. Documented since 2026-08-11 and **never tested** — [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) has been blocked on a second QA Azure AD account for two cycles.

⚠️ **The token does carry identity.** Cycle 2's credential inspection found `upn` and `unique_name` present in the access token, so identity is being **dropped between gateway and service**, not missing from the token. See [KS-1133](https://gendvn.atlassian.net/browse/KS-1133).

---
## 10. Full tool and parameter reference — verbatim server text

> **Re-captured 2026-09-29 on build `0.9.11`** (cycle 3), Claude Code desktop via the `conceptia-aloha` connector. Supersedes the `0.9.5`/`0.9.7` capture. All description text below is **verbatim from the server**; typos (`crystialized_paid`) are reproduced as-is. **Surface deltas vs the `0.9.7` capture:** `smpublic_main_v3` is **no longer exposed** (was §10 #7, O10/KS-1141); `get_cambridge_benchmarks` is now included here (previously documented only in §1/§6); the 4 datalake tools were withheld on `0.9.7` and re-exposed. Many descriptions now embed fix claims (KS-1093, KS-1137, KS-1139, KS-1145, etc.). **34 tools.**

### 10.1 Fund search & resolution (5)

#### 1. `Search_Funds` — R
> Search Funds - Same Elasticsearch indexes as search_all_funds; returns fund_id, fund_name, manager_name, and source per match. Rejects a search_term with no alphanumeric characters.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `search_term` | **req** | string | — | Search term to match against fund names (required) |

*Changed on `0.9.11`: now returns `manager_name` (KS-1144) and rejects non-alphanumeric input (KS-1142).*

#### 2. `search_funds` — R
> Alias for Search_Funds - returns fund_id, fund_name, manager_name, and source per match. Rejects a search_term with no alphanumeric characters.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `search_term` | **req** | string | — | Search term to match against fund names (required) |

#### 3. `search_all_funds` — R
> Search All Funds - Elasticsearch across Albourne, Solovis, Alt Evest, and Evest indexes

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `search_term` | **req** | string | — | Search term to match against fund names (required) |

#### 4. `search_albourne_funds` — R
> Search Albourne Funds - Elasticsearch Albourne (ALB) index only

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `search_term` | **req** | string | — | Search term to match against fund names (required) |

#### 5. `search_crbm_index` — R
> Resolve a benchmark / index name to its identifier. Substring search over ks_model.benchmark_model across name, short_name, bbg_id, category, region (DatalakeApi.search_benchmark_model). Use this FIRST when the user references a benchmark by name (e.g. 'S&P 500', 'MSCI World') — the returned index_id (aliased from bbg_id in ks_model.benchmark_model) is the value to pass as benchmark_ids to get_benchmark_history. names: string or list of strings; match_mode any|all; optional comma-split for strings. Results are relevance-ranked (exact/prefix name match first); under match_mode=any with 2+ phrases, each phrase is guaranteed representation instead of one phrase consuming the whole limit. Response includes a truncated flag, honest whenever limit cut off real matches (including when limit is smaller than the number of phrases searched).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `names` | **req** | string \| array | — | Single search string or array of phrases (OR with match_mode any, AND with all). |
| `limit` | *(opt)* | integer | 500 | Max rows (1–5000, default 500). |
| `match_mode` | *(opt)* | enum `any`\|`all` | `any` | any = OR across multiple names; all = AND. |
| `split_commas` | *(opt)* | boolean | true | When names is a string, split on commas into separate phrases. |

*Changed on `0.9.11`: relevance ranking + guaranteed phrase representation + honest truncated flag (KS-1138); `index_id` replaces the earlier `bbg_id` wording.*

---

### 10.2 Bundled analysis (1)

#### 6. `fund_analyzer` — C
> Bundled fund analysis: smpublic_dashboard (SmpublicBuilder) plus optional slices — ir_model, fund_returns, fee_model, crbm_details, crbm_returns, drawdown_analysis, liquidity_cost (include_* default true). load_data V3 and liquidity slice unless include_liquidity_cost is false.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `start_date` | **req** | string `^\d{4}-\d{2}-\d{2}$` | — | Inclusive start date (YYYY-MM-DD, required). Dashboard series and optional slices are filtered to this window. Windows are clamped so they do not start before this date. |
| `fund_id` | *(opt)* | string | — | Fund identifier when known (Solovis / internal id). Takes precedence over search_term when both are set. |
| `search_term` | *(opt)* | string | — | Search Aloha Elasticsearch to resolve fund_id when fund_id is not supplied. Ignored if fund_id is set. Multiple matches return a candidate list instead of auto-picking. |
| `end_date` | *(opt)* | string | — | End date anchor (YYYY-MM-DD, EOM applied). If omitted or blank, month-end of latest Solovis return for the fund. |
| `custom_start_date_1` | *(opt)* | string | trailing 60 m | Optional dashboard custom period 1 start (YYYY-MM-DD). Month-end = exclusive (next month first); non-month-end includes that month's EOM. Default: true trailing 60 months to end_date. |
| `custom_end_date_1` | *(opt)* | string | `end_date` | Optional dashboard custom period 1 end (YYYY-MM-DD, EOM inclusive). Default: end_date. |
| `custom_start_date_2` | *(opt)* | string | trailing 12 m | Optional dashboard custom period 2 start (YYYY-MM-DD). Same start rules as custom_start_date_1. Default: true trailing 12 months to end_date. |
| `custom_end_date_2` | *(opt)* | string | `end_date` | Optional dashboard custom period 2 end (YYYY-MM-DD, EOM inclusive). Default: end_date. |
| `include_ir_model` | *(opt)* | boolean | true | If true, also return components.ir_model from get_projected_ir (default: true) |
| `include_fund_returns` | *(opt)* | boolean | true | If true, include components.fund_returns (default: true) |
| `include_fee_model` | *(opt)* | boolean | true | If true, include components.fee_model (default: true) |
| `include_liquidity_cost` | *(opt)* | boolean | true | If true, load_data V3 and components.liquidity_cost (calculate_liquidity_cost). Default true; set false for V2 and no liquidity slice. |
| `include_crbm_details` | *(opt)* | boolean | true | If true, include components.crbm_details (default: true) |
| `include_crbm_returns` | *(opt)* | boolean | true | If true, also attach components.crbm_returns (default: true) |
| `include_drawdown_analysis` | *(opt)* | boolean | true | If true, include components.drawdown_analysis (calculate_drawdown) (default: true) |
| `fee_model_calculation_type` | *(opt)* | string | `net_to_gross` | Fee model slice calculation type (default: 'net_to_gross') |
| `fee_model_periods` | *(opt)* | integer | 60 | Max trailing periods for fee_model slice (default: 60) |
| `crbm_frequency` | *(opt)* | string | `W` | CRBM returns frequency (D=Daily, W=Weekly, M=Monthly, default: W) |
| `gate` | *(opt)* | number | Solovis | Optional investor gate fraction for liquidity (dashboard + liquidity_cost). If omitted, uses Solovis investor_gate_pct; if blank or non-numeric, 1.0. |

*Changed on `0.9.11`: `fund_id` now takes precedence over `search_term`; `search_term` returns a candidate list on multiple matches (KS-1085/KS-1086); `start_date` scopes and clamps the window.*

> **⚠️ `smpublic_main_v3` (was #7 on `0.9.7`) is no longer exposed on `0.9.11`.** It was O10 / [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) — non-functional over MCP (required a Flask JSON body). Verify with the ticket before assuming intentional removal.

---

### 10.3 Returns & performance (7)

#### 7. `get_fund_returns` — R
> Fund Returns (bulk) — Retrieves Solovis monthly net/gross returns from the IMG Aloha Datalake API for a list of fund_ids within an inclusive date range (single bulk query).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_ids` | **req** | array[string], minItems 1 | — | List of Solovis fund identifiers (required, non-empty) |
| `start_date` | **req** | string `^\d{4}-\d{2}-\d{2}$` | — | Inclusive start date (YYYY-MM-DD) |
| `end_date` | **req** | string `^\d{4}-\d{2}-\d{2}$` | — | Inclusive end date (YYYY-MM-DD) |

#### 8. `get_top_funds_by_returns` — R
> Get Top N Funds by Returns - Retrieves the top N performing funds based on monthly returns (annualized) over a specified period (last N months or custom date range). Funds are excluded unless they have a non-null return for every month-end in the requested window (no gaps).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `end_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | End date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |
| `period_months` | *(opt)* | integer 1–120 | — | Number of months to look back from current date (e.g., 12 for last year). Either this or both start_date and end_date must be provided. |
| `return_type` | *(opt)* | enum `net`\|`gross` | `net` | Type of returns to analyze: 'net' (default) or 'gross' |
| `start_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | Start date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |
| `top_n` | *(opt)* | integer 1–100 | 10 | Number of top funds to return (default: 10) |

#### 9. `get_bottom_funds_by_returns` — R
> Get Bottom N Funds by Returns - Retrieves the bottom N performing funds based on monthly returns (annualized) over a specified period (last N months or custom date range). Funds are excluded unless they have a non-null return for every month-end in the requested window (no gaps).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `end_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | End date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |
| `period_months` | *(opt)* | integer 1–120 | — | Number of months to look back from current date (e.g., 12 for last year). Either this or both start_date and end_date must be provided. |
| `return_type` | *(opt)* | enum `net`\|`gross` | `net` | Type of returns to analyze: 'net' (default) or 'gross' |
| `start_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | Start date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |
| `top_n` | *(opt)* | integer 1–100 | 10 | Number of bottom funds to return (default: 10) |

*Both top/bottom now carry a success `message` field instead of prose in `error` (KS-1146).*

#### 10. `calculate_annualized_returns` — C
> Calculate Annualized Returns - Calculates annualized returns for specified funds over a given period using SMPublicCalculation.annualize_return function

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_ids` | **req** | array[string] | — | List of fund identifiers (required) |
| `end_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | End date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |
| `period_months` | *(opt)* | integer 1–120 | — | Number of months to look back from current date (e.g., 12 for last year). Either this or both start_date and end_date must be provided. |
| `return_type` | *(opt)* | enum `net`\|`gross` | `net` | Type of returns to analyze: 'net' (default) or 'gross' |
| `start_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | Start date for analysis period (YYYY-MM-DD format). Required if period_months is not provided. |

#### 11. `intraday_fund_returns` — R
> Intraday Fund Returns - Real-time fund returns via equity beta / intraday methodology (formerly fund_returns). The underlying benchmark feed falls back to its most recent available snapshot when today's is missing; benchmark_data_as_of names that snapshot's actual date and benchmark_data_stale is true when it does not match today.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `run_mode` | *(opt)* | enum `direct`\|`indirect` | `direct` | Execution mode: 'direct' for real-time, 'indirect' for historical |

*Changed on `0.9.11`: honest `data_available` flag and benchmark-staleness fields; no longer returns fabricated zeros (KS-1089).*

#### 12. `calculate_drawdown` — C
> Calculate drawdown analysis for a fund (max drawdown, recovery, down months). All headline stats use the requested start_date/end_date window. Omit start_date to use earliest available return; omit end_date to use latest.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | **req** | string | — | Fund identifier (required) |
| `end_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | latest | End date for analysis period (YYYY-MM-DD). If omitted, uses latest return date available for the fund. |
| `include_drawdown_graph` | *(opt)* | boolean | false | Whether to include drawdown graph data for visualization (default: false) |
| `include_drawdown_table` | *(opt)* | boolean | true | Whether to include detailed drawdown table data (default: true) |
| `include_performance_returns` | *(opt)* | boolean | true | Whether to include performance returns data with metrics and period returns (default: true) |
| `return_type` | *(opt)* | enum `net`\|`gross` | `net` | Type of returns to analyze: 'net' (default) or 'gross' |
| `start_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | earliest | Start date for analysis period (YYYY-MM-DD). If omitted, uses earliest return date available for the fund. |

*Changed on `0.9.11`: "All headline stats use the requested start_date/end_date window" (KS-1096).*

#### 13. `equity_beta` — C
> Calculate Equity Beta - Calculates equity beta using CRBM and benchmark data. Optional fund_ids filter; limit (default 200) caps rows returned, with an honest truncated flag.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `as_of_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | Date in YYYY-MM-DD format |
| `fund_ids` | *(opt)* | array[string] | — | Optional fund_id filter; omit for all funds (subject to limit). |
| `limit` | *(opt)* | integer | 200 | Max funds returned (default 200). |

*Changed on `0.9.11`: added `fund_ids` filter and `limit` with truncated flag (KS-1149).*

---

### 10.4 Benchmarks & CRBM (4)

#### 14. `get_benchmark_history` — R
> Benchmark / index historical total returns from datalake ks_model.benchmark_history_return (DatalakeApi.get_benchmark_history). benchmark_ids must be Bloomberg-style ids as stored in that table (e.g. SP50, M1WO) — NOT free-form names like 'S&P 500'. If you only have a name, call search_crbm_index FIRST and pass its index_id field as benchmark_ids here. Frequency M/W/D.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `benchmark_ids` | **req** | array[string], minItems 1 | — | One or more Bloomberg-style benchmark ids (e.g. SP50). Resolve a name to an id via search_crbm_index (use its index_id field). |
| `start_date` | **req** | string `^\d{4}-\d{2}-\d{2}$` | — | Inclusive start date (YYYY-MM-DD) |
| `end_date` | **req** | string `^\d{4}-\d{2}-\d{2}$` | — | Inclusive end date (YYYY-MM-DD) |
| `frequency` | *(opt)* | enum `M`\|`W`\|`D` | `M` | Return frequency: M=monthly, W=weekly (Friday), D=business daily |
| `long_format` | *(opt)* | boolean | true | If true (default), rows are {date, benchmark_id, total_return}; if false, wide pivot dates × ids. |

#### 15. `get_fund_crbm` — R
> Get CRBM (Custom Risk Benchmark) from Solovis — benchmark weights keyed by Bloomberg ``bbg_id`` (``index_id`` in components), plus optional fund beta metadata. Requires fund_id unless include_all_funds=true (bulk payload may be truncated).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | *(opt)* | string | — | Fund identifier. Required unless include_all_funds is true. |
| `include_all_funds` | *(opt)* | boolean | false | If true and fund_id is omitted, return CRBM for every Solovis fund (large payload, may be truncated). |
| `include_benchmark_info` | *(opt)* | boolean | true | Whether to include fund beta information (default: true) |
| `include_weights` | *(opt)* | boolean | true | Whether to include detailed CRBM component weights (default: true) |

*Changed on `0.9.11`: omitting `fund_id` no longer implicitly returns all funds — `include_all_funds` is now required for the bulk path.*

#### 16. `calculate_crbm_returns` — C
> Calculate CRBM returns for a fund using Solovis data directly - computes custom risk benchmark performance over a specified time period

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | **req** | string | — | Fund identifier (required) |
| `start_date` | **req** | string | — | Start date for CRBM calculation (YYYY-MM-DD format, required) |
| `end_date` | **req** | string | — | End date for CRBM calculation (YYYY-MM-DD format, required) |
| `frequency` | *(opt)* | string | `W` | Data frequency for calculations (D=Daily, W=Weekly, M=Monthly, default: W) |

#### 17. `get_cambridge_benchmarks` — R
> Pull Cambridge Associates private-market benchmarks from ks_model.cambridge_benchmark (DatalakeApi.get_cambridge_bench / get_last_cambridge_bench / get_priv_ca_bench). Requires asset_class and geography. Optional as_of_date (YYYY-MM-DD): exact match, then nearest prior date when use_nearest is true. Both the as_of_date and the omitted-as_of_date paths are capped by limit, with an honest truncated flag when it cuts off real matches (KS-1137). Payload is also byte-capped (KS-1093), independent of the row limit. asset_class/geography are exact-match strings; an unrecognized value on a zero-row result returns an error naming it and listing the known values instead of a silent empty success (KS-1139). Distinct from search_crbm_index / get_benchmark_history (Bloomberg CRBM indices).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `asset_class` | **req** | string | — | Cambridge asset class (exact match). |
| `geography` | **req** | string | — | Cambridge geography (exact match). |
| `as_of_date` | *(opt)* | string `^\d{4}-\d{2}-\d{2}$` | — | Optional as-of date YYYY-MM-DD. |
| `limit` | *(opt)* | integer 1–1000 | 1000 | Max rows, applied on both the as_of_date and the omitted-as_of_date paths (1-1000, default 1000). |
| `use_nearest` | *(opt)* | boolean | true | If as_of_date has no rows, use nearest prior Cambridge as-of (default true). |

*Now documented in §10 (was §1/§6 only). Known values — asset_class: Buyout, Energy, Growth Equity, Real Estate, Venture; geography: 65 values incl. Global, United States, Europe, Asia/Pacific… (full list via an unknown-value error). ⚠️ Populated queries time out on `0.9.11` — see KS-1182.*

---

### 10.5 Fees, IR & liquidity (6)

#### 18. `fee_model` — C
> Fee Model - Convert between gross and net returns using complex fee structures including management fees, performance fees, hurdles, and HWM. Call get_fee_model_defaults(fund_id=...) first — it returns these same 15 parameters pre-aliased (mgt_fee, mgt_fee_freq, perf_fee, hwm_status, crystialized_paid) so its output can be forwarded here directly.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | **req** | string | — | Unique identifier for the fund |
| `benchmark` | **req** | string | — | Numeric string = constant per-period benchmark return (e.g. 0.008); OR benchmark id (e.g. SPTR Index.USD) to load monthly returns from datalake aligned to fund dates. |
| `translation` | **req** | number | — | Translation factor for returns |
| `mgt_fee` | **req** | number | — | Annual management fee rate (e.g., 0.02 for 2%) |
| `mgt_fee_freq` | **req** | integer | — | Management fee frequency (0: quarterly, 1: monthly) |
| `perf_fee` | **req** | number | — | Performance fee rate (e.g., 0.20 for 20%) |
| `hwm_status` | **req** | integer | — | High Water Mark status (1: active, 0: inactive) |
| `hurdle_status` | **req** | integer | — | Hurdle status (1: active, 0: inactive) |
| `ramp_type` | **req** | integer | — | Preferred return ramp type (0: NAV-based, 1: HWM-based) |
| `hurdle_fixed` | **req** | integer | — | Hurdle type (1: fixed rate, 0: relative to benchmark) |
| `hurdle_type` | **req** | integer | — | Hurdle type (0: hard hurdle, 1: soft hurdle) |
| `perf_return` | **req** | number | — | Performance return rate |
| `catch_up` | **req** | integer | — | Catch-up provision status (1: active, 0: inactive) |
| `catch_up_perc_soft` | **req** | number | — | Catch-up percentage for soft hurdles |
| `crystialized_paid` | **req** | integer | — | Crystallization frequency (annual) *(schema typo reproduced verbatim)* |
| `calculation_type` | *(opt)* | enum `gross_to_net`\|`net_to_gross` | `net_to_gross` | Type of calculation: 'gross_to_net' or 'net_to_gross' (default: net_to_gross) |
| `dates` | *(opt)* | array[string] | Solovis | List of dates for the calculation period (YYYY-MM-DD format). If not provided, will retrieve from Solovis fund_ror table. |
| `end_date` | *(opt)* | string (date) | latest | Optional end date for filtering returns (YYYY-MM-DD format). If not provided, uses latest available data. |
| `periods` | *(opt)* | integer | 60 | Number of periods to analyze (default: 60). Note: Currently retrieves all available periods from Solovis. |
| `returns` | *(opt)* | array[number] | Solovis | List of returns for the calculation period (as decimals, e.g., 0.05 for 5%). If not provided, will retrieve from Solovis fund_ror table. |
| `start_date` | *(opt)* | string (date) | earliest | Optional start date for filtering returns (YYYY-MM-DD format). If not provided, uses earliest available data. |

*Changed on `0.9.11`: description now cross-references `get_fee_model_defaults` forwarding. Slice `.dt` accessor error fixed (KS-1147).*

#### 19. `get_fee_model_defaults` — R
> Get default fee model parameters from Solovis data - retrieves fund-specific fee structures including management fees, performance fees, hurdles, and HWM settings. Also emits fee_model input aliases (mgt_fee, mgt_fee_freq, perf_fee, hwm_status, crystialized_paid) so the payload can be forwarded without remapping. Requires fund_id unless include_all_funds=true (bulk payload may be truncated).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | *(opt)* | string | — | Fund identifier. Required unless include_all_funds is true. |
| `include_all_funds` | *(opt)* | boolean | false | If true and fund_id is omitted, return defaults for every Solovis fund (large payload, may be truncated). |

*Changed on `0.9.11`: emits `fee_model` aliases so defaults compose directly into `fee_model` (KS-1091); `include_all_funds` gates the bulk path.*

#### 20. `ir_model` — C
> Information Ratio Model — ratings to net IR. Auto-routes Solovis Private Equity / Real Assets (asset_class_0) to IR_model_private (manager sleeve); Public Equities / Absolute Return uses public IR. Mixed sleeves in one call is rejected unless force_implementation is set.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_ids` | *(opt)* | array[string] | — | List of fund identifiers (if not provided, retrieves all public-sleeve funds) |
| `force_implementation` | *(opt)* | enum `public`\|`private` | — | Override auto-routing. 'private' still requires fund_ids to resolve manager keys from Solovis. |

#### 21. `calculate_liquidity_cost` — C
> Calculate liquidity cost using the liquidity cost model - computes the cost of illiquidity based on fund parameters including lockup periods, redemption frequency, gates, and side pocket settings

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | **req** | string | — | Fund identifier (required) |
| `asset_category` | *(opt)* | string | Solovis | Asset category/strategy (e.g., 'Buyouts', 'Venture', 'Credit'). If not provided, will retrieve from Solovis. |
| `fund_liquidity_type` | *(opt)* | string | Solovis | Fund liquidity type. If not provided, will retrieve from Solovis. |
| `gate` | *(opt)* | number | **1.0** | Investor gate as a fraction (e.g., 0.25 for 25%). If omitted, defaults to 1.0 (not read from Solovis). |
| `inception_date` | *(opt)* | string | Solovis | Fund inception date (YYYY-MM-DD format). If not provided, will retrieve from Solovis. |
| `lockup_months` | *(opt)* | number | Solovis | Lockup period in months. If not provided, will retrieve from Solovis. |
| `redemption_freq_months` | *(opt)* | number | Solovis | Redemption frequency in months (e.g., 3 for quarterly, 12 for annually). If not provided, will retrieve from Solovis. |
| `side_pocket_max_pct` | *(opt)* | number 0–1 | Solovis | Maximum side pocket percentage (0-1). If not provided, will retrieve from Solovis. |
| `side_pocket_prob` | *(opt)* | number 0–1 | Solovis | Side pocket probability (0-1). If not provided, will retrieve from Solovis. |
| `source` | *(opt)* | string | `solovis` | Data source (default: 'solovis') |

#### 22. `get_liquidity_parameters` — R
> Get default liquidity parameters from Solovis data — lockup, redemption frequency, gates (gate defaults to 1.0 when missing from Solovis), side pockets, etc. Requires fund_id unless include_all_funds=true (bulk payload may be truncated).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fund_id` | *(opt)* | string | — | Fund identifier. Required unless include_all_funds=true. |
| `include_all_funds` | *(opt)* | boolean | — | If true and fund_id is omitted, return liquidity parameters for every Solovis fund (large payload, may be truncated). |

*Changed on `0.9.11`: `include_all_funds` gates the bulk path (was implicit on omitted `fund_id`).*

#### 23. `query_fund_manager` — R
> Select allowlisted columns from solovis.fund_manager (fees, liquidity, asset_class_0/1, ids). Optional filters: asset_class_0, asset_class_1, fund_ids (each OR via SQL IN), plus extra_where (same rules as get_data). Up to 1000 rows. Column selection is limited to the FUND_MANAGER_MCP_ALLOWED_COLUMNS allowlist in datalake_api.py (31 names); an invalid column name returns an error listing them.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `fields` | **req** | array[string], minItems 1 | — | Column names to return (allowlisted). |
| `asset_class_0` | *(opt)* | array[string] | — | Optional: keep rows where asset_class_0 is one of these values. |
| `asset_class_1` | *(opt)* | array[string] | — | Optional: keep rows where asset_class_1 is one of these values. |
| `extra_where` | *(opt)* | string | — | Optional extra WHERE fragment for fund_manager (validated like get_data filter_cond). |
| `fund_ids` | *(opt)* | array[string] | — | Optional: keep rows where fund_id is in this list. |
| `limit` | *(opt)* | integer 1–1000 | 1000 | Max rows (1–1000, default 1000). |

*Changed on `0.9.11`: the invalid-column error again lists the 31 allowlisted names, and the description now states "31 names" (resolving the earlier 64-vs-31 contradiction) — KS-1145. ⚠️ `extra_where` shares `get_data`'s validator and therefore the subquery bypass — see KS-1181.*

---

### 10.6 Ratings (5)

#### 24. `get_rating_details` — R
> Fetch user-scoped rating details from datalake table gend_ks_db.rating_detail (IMG Aloha Datalake API).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `id` | **req** | string | — | Fund or manager id for ratings. |
| `source` | *(opt)* | string | — | Rating source (e.g. solovis, ALB). |
| `type` | *(opt)* | string | — | fund or manager. |
| `user` | *(opt)* | string | header | Optional user email/UPN; if omitted, X-User-Email from the HTTP request or MCP_DEFAULT_USER_EMAIL is used. |

#### 25. `rating_detail` — R
> Same as get_rating_details — datalake gend_ks_db.rating_detail.

Parameters **identical** to `get_rating_details` (`id` req; `source`, `type`, `user` opt), including the `MCP_DEFAULT_USER_EMAIL` fallback wording.

#### 26. `get_rating_summary` — R
> Fetch rating summary from datalake table gend_ks_db.rating_summary (IMG Aloha Datalake API).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `id` | **req** | string | — | Fund or manager id for ratings. |
| `source` | *(opt)* | string | — | Rating source (e.g. solovis, ALB). |
| `type` | *(opt)* | string | — | fund or manager. |

*Note: no `user` parameter — unlike the detail tools.*

#### 27. `rating_summary` — R
> Same as get_rating_summary — rating summary from datalake gend_ks_db.rating_summary.

Parameters **identical** to `get_rating_summary` (`id` req; `source`, `type` opt).

#### 28. `list_rating_details_by_user` — R
> List all rating detail rows for the resolved user from datalake gend_ks_db.rating_detail (email column), optional source filter, capped at limit (default 1000).

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `limit` | *(opt)* | integer 1–1000 | — ¹ | Maximum rows (default 1000; max 1000). |
| `source` | *(opt)* | string | — | Optional rating source filter (e.g. solovis, ALB). |
| `user` | *(opt)* | string | header | Optional user email/UPN; if omitted, X-User-Email from the HTTP request or MCP_DEFAULT_USER_EMAIL is used. |

¹ *The schema declares **no** `default` key for `limit`; the "1000" is server-side only, not machine-readable. Confirmed on both clients (see §11 dual-client note). Same pattern as `get_liquidity_parameters.include_all_funds`.*

---

### 10.7 Datalake / schema introspection (6)

#### 29. `show_schemas` — R
> Run SQL SHOW SCHEMAS on the IMG Aloha Datalake (Trino-style). Connection schema is information_schema. Optional catalog runs SHOW SCHEMAS FROM <catalog> (sanitized identifier). Payload is byte-capped (KS-1093) with an honest truncated flag.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `catalog` | *(opt)* | string | — | Optional Trino catalog name. Omit for SHOW SCHEMAS only. |

#### 30. `list_tables` — R
> Run SQL SHOW TABLES on the IMG Aloha Datalake for the given database/schema name (passed as connection schema and sanitized: letters, digits, underscore). Payload is byte-capped (KS-1093) with an honest truncated flag.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `db_name` | **req** | string | — | Database or schema name (e.g. solovis, ks_model, pipeline). |

*Changed on `0.9.11`: invalid `db_name` now returns a structured error, not a raw Python `unhashable type: 'dict'` (KS-1140).*

#### 31. `describe_table` — R
> Run SQL DESCRIBE on one table in the IMG Aloha Datalake (connection schema = db_name; db_name and table_name sanitized identifiers only). Backend errors return status=error with a short sanitized message (no stack traces). Payload is byte-capped (KS-1093) with an honest truncated flag.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `db_name` | **req** | string | — | Database or schema name (e.g. solovis, ks_model). |
| `table_name` | **req** | string | — | Table name within that schema. |

*⚠️ Description claims "no stack traces", but `0.9.11` still leaks a truncated Trino error (engine name, errorCode, errorName, failureInfo) — KS-1095 not fully fixed.*

#### 32. `get_data` — R
> Run capped SELECT * (max 1000 rows) via DatalakeApi.get_data_from_db_mcp_json; datalake response must be a JSON result set. db_name/table_name are strict identifiers; filter_cond is validated (no ; comments UNION DDL/DML etc.) then wrapped. truncated is true when the 1000-row cap or the payload byte cap (KS-1093) is hit. Table rating_detail is blocked (use get_rating_details or list_rating_details_by_user). Use least-privilege DB roles.

| Param | Req | Type | Default | Description |
|---|:--:|---|---|---|
| `db_name` | **req** | string | — | Database or schema name for the datalake connection (e.g. solovis, ks_model). |
| `table_name` | **req** | string | — | Table name within that schema. |
| `filter_cond` | *(opt)* | string | — | Optional WHERE predicate only (leading WHERE optional). Max 2048 chars; semicolons, SQL comments, UNION, and DDL/DML keywords are rejected. The datalake response must be JSON (rows), not plain text. |

*⚠️ The `rating_detail` block applies only to `table_name`; a `filter_cond` subquery bypasses it — KS-1181 / SQLI-1. The `filter_cond` validator is a keyword blocklist that does not reject subqueries.*

#### 33. `health_check` — R
> System Health Check - Returns system health status

*No parameters.*

#### 34. `get_user_info` — R
> Return user email from forwarded request headers (informational only; no auth in this service).

*No parameters.*

---

## 11. Capture method and limits

**The §10 reference was re-captured 2026-09-29 on build `0.9.11`** (cycle 3) and now includes `get_cambridge_benchmarks` and the four datalake tools with their current text. Earlier full-text captures were `0.9.5` (2026-08-11) and `0.9.7` (2026-08-21, names/signatures only).

**Dual-client field-by-field diff — [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) AC5 now ✅ Pass (2026-09-29).** Both clients captured `0.9.11` independently — Claude Code desktop (this §10) and Cursor (native HTTP), the latter saved at `Test Result/3rd Test/Cursor tool dump 0.9.11.json`. Both confirmed `health_check` → `0.9.11`, same process (uptime → start ≈2026-09-28 14:15Z). The two dumps are **byte-identical across all 34 tools**: every tool description and every parameter description matches. The only registry difference is Cursor's own `mcp_auth` client-side auth helper, which is **not an Aloha tool** and is excluded from the 34-count. This closes the field-level cross-check that cycle 2 had left at Partial.

**Three server-side catalog-quality items surfaced by the diff (identical on both clients, so server-side not client divergence):**
1. `fee_model` declares **16 required** parameters (`fund_id` + 15 fee inputs) but its description says "these same **15** parameters" — an off-by-one in the doc text.
2. `get_liquidity_parameters.include_all_funds` and `list_rating_details_by_user.limit` declare **no machine-readable `default`**, unlike sibling flags (`get_fee_model_defaults`/`get_fund_crbm` default `include_all_funds` to `false`). Their defaults are server-side only.

These are S4 doc-quality items, filed together as [KS-1187](https://gendvn.atlassian.net/browse/KS-1187) (NEW-47), related to KS-1079 (error/catalog quality).

**Nothing mutating was invoked during capture.** No write tool exists to invoke. (Cycle 3 did exercise `get_data` with read-only, zero-row subquery probes to confirm KS-1181 — see that ticket; no data was mutated or exfiltrated.)

### What would make this file authoritative rather than indicative

1. An owner answer to plan §9 **Q2** — confirm in writing that no tool can mutate data, including indirectly via `get_data` or the model tools.
2. An owner answer to **Q8** — the expected tool count for a given build, which turns this inventory into a real drift baseline rather than a *de facto* one. Cycle 2 proved drift happens: 34 → 35 without notice.
3. A **second-client dump** re-running the field-by-field diff, closing KS-1071 AC5.
4. **Test cases for R1–R12.** Twelve documented behaviours, two cycles, zero coverage. Four are materially testable today.
