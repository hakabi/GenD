# Jira comment drafts — Aloha MCP 2nd test cycle (build 0.9.7)

> **Prepared:** 2026-08-23 · **Status: DRAFT — nothing posted.**
> Each comment assumes the matching `KS-10xx 2nd Consolidated report.md` is attached to its ticket.
> All comments are markdown — the Jira MCP renders it natively (confirmed on the KS-1070 comment posted 2026-08-21).
>
> **Order to post:** Part A (bug dispositions) → Part B (story comments) → Part C (file new bugs).

---

# PART A — Bug dispositions (6 comments)

Five to close, one to re-scope. All verified independently by **both clients**.

---

## A1 · KS-1085 — recommend CLOSE

```markdown
## Verified fixed — 0.9.7, both clients

All three limbs of this bug are fixed. Retested 2026-08-22 on Cursor IDE and Claude Code CLI 2.1.228, independently.

| Limb | Evidence on 0.9.7 |
| --- | --- |
| O1 — ambiguous `search_term` silently picked the top hit | Now returns `needs_disambiguation: true` with all 4 candidates (986 / 4874 / 104766 / 200055). No silent pick, no Solovis-miss crash |
| O2 — `start_date` did not scope the payload | 1-month window → `total_periods: 1`; 12-month → `total_periods: 12`, all dates in window. The 1995 dates are gone |
| Inverted range silently accepted | Now rejected: `"start_date must be on or before end_date"` |

Per the ticket's own warning we assert the **absence of a silent pick**, not a specific `fund_id` — the top hit is not stable across days.

O3 (613,731 chars with all slices off) is also fixed: the response is now ~30 lines with the dashboard explicitly `"status": "omitted"`.

**Recommend: close.** Detail in the attached consolidated report §3.
```

---

## A2 · KS-1086 — recommend CLOSE

```markdown
## Verified fixed — 0.9.7, both clients

`fund_id` now takes precedence, and the response says so:

```json
"fund_resolution": {"search_matches": [], "search_term_ignored": true,
                    "method": "solovis_direct",
                    "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."}
```

Sent `fund_id="500"` **and** `search_term="Citadel Investment"` — resolved to 500 on both clients. The schema now documents it too: *"Takes precedence over search_term when both are set."*

Better than the criterion asked for — the decision is reported, not left to be inferred.

**Note for whoever verifies:** this ticket's title describes the **old** defect. "search_term overrides fund_id" is no longer current behaviour.

**Recommend: close.**
```

---

## A3 · KS-1087 — recommend CLOSE (confirm wording on `status`)

```markdown
## Verified fixed — 0.9.7, both clients

The silent empty is gone. `get_fund_returns(fund_ids: ["99999999"])` now returns:

```json
{"status": "success", "row_count": 0,
 "fund_ids_requested": ["99999999"],
 "fund_ids_with_data": [],
 "unresolved_fund_ids": ["99999999"],
 "returns": []}
```

`unresolved_fund_ids` is new and names the id that failed to resolve. A caller can now distinguish "no data in this window" from "this fund does not exist" — which was the point.

**One thing to confirm before closing:** the envelope still reports `status: "success"` rather than an error. For a bulk tool that is defensible — a partial batch where some ids resolve is a legitimate success — but please confirm this satisfies the ticket's exact wording, not just its intent.

Happy path cross-checked: 3 monthly rows for fund 500 matching the `fund_analyzer` slice to 10 decimal places.

**Recommend: close, subject to the `status` question above.**
```

---

## A4 · KS-1088 — recommend CLOSE

```markdown
## Verified fixed — 0.9.7, both clients

Fixed at two layers, and the root cause named in this ticket is addressed directly — `start_date`/`end_date` now carry the `pattern` their `custom_*` siblings always had.

| Input | Layer | Response |
| --- | --- | --- |
| `not-a-date` | client, schema `pattern` | rejected before dispatch |
| `2026-13-45` | server | `"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` |
| `start > end` | server | `"start_date must be on or before end_date"` |

Errors name the parameter and echo the received value — the standard KS-1079 asks for across the catalog.

**Recommend: close.**
```

---

## A5 · KS-1090 — recommend CLOSE

```markdown
## Verified fixed — 0.9.7, both clients

`get_benchmark_history(benchmark_ids: ["MSCI World"])` now returns:

```json
{"row_count": 0,
 "unresolved_benchmark_ids": ["MSCI World"],
 "returns": [],
 "hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."}
```

Both halves of the criterion are met: `unresolved_benchmark_ids` separates "unknown identifier" from "no data", and the `hint` field **names the fix and the tool to call**. This is the best recovery message in the catalog.

Happy path unchanged: `["NDDUWI Index.USD"]` over Jan–Mar 2026 → 3 rows, all in window.

**One caution, not a blocker.** The hint directs agents to `search_crbm_index`, which returns the wrong id under any `limit` (NEW-22 — see KS-1100 and the KS-1072/KS-1075 retests). The hint is right; the resolver it points at needs fixing.

**Recommend: close**, and treat NEW-22 as the follow-on.
```

---

## A6 · KS-1089 — recommend RE-SCOPE (do not close)

```markdown
## Reported defect no longer occurs — but the tool still returns nothing

Retested 2026-08-22, both clients, both run modes.

**The dangerous property is gone.** Cycle 1 recorded ~695 funds each returning `real_return = 0.0` — the ticket's words: *"worse than an error, because the response looks valid and an agent will report 0% as fact."* That no longer happens:

```json
{"status": "success", "data": [], "total_funds": 0,
 "run_mode": "direct" | "indirect", "data_available": false}
```

No fabricated zeros. `data_available: false` is an explicit signal, and an empty array cannot be mistaken for a real 0% return. Severity drops from *silently wrong* to *honestly empty*.

**But the tool still returns no data in either mode**, so it is not "working" in the sense this ticket requires.

**Recommend: re-scope rather than close.** The remaining question is one QA cannot answer: **is an empty intraday feed expected today, or is this a continuing outage?** That needs a service-owner answer.
```

---

# PART B — Story comments (14)

Short form, per the house style. Full detail is in each ticket's attached consolidated report.

---

## B1 · KS-1071 — Tool inventory and catalog quality

```markdown
## QA Retest — KS-1071 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — inventory clean and now two-client confirmed; the one new tool is not safely usable.
Retested 2026-08-21 on Cursor IDE + Claude Code CLI 2.1.228. Detail in the attached consolidated report.

### Inventory — clean

**35 tools, delta +1.** `get_cambridge_benchmarks` added; nothing removed, no renames, no signature changes on the 34 existing tools. Classification **26 read / 9 compute / 0 write**. Duplicates still 3 pairs; zero-required-param tools still 13. Both clients agree on every count.

New drift baseline: `Test Guide/02_Aloha_MCP_Tool_Reference.md`. **Anything citing 34 tools is now stale.**

### The new tool fails three ways — two now dual-client

* **CB-1 (High)** — `as_of_date` is documented optional (*"Without as_of_date, returns matching rows capped by limit"*) but omitting it returns `{"status":"error","error":"'as_of_date'"}`, a bare Python KeyError, after ~77–79 seconds.
* **CB-3 (High)** — `limit` is silently ignored on the `as_of_date` path, the only path that works. `limit: 2` returned **550 rows / 1,147,397 bytes** — byte-identical on both clients.
* **CB-2 (Medium)** — `asset_class`/`geography` are required exact-match strings with no discovery path anywhere in the catalog. Wrong values return `success` with `row_count: 0`, indistinguishable from "no data".

Net: the documented bounded call errors out, and the working call is unbounded.

### For QA to investigate later

* **The 2026-08-20 34-vs-35 discrepancy is resolved** — dump artifact, not a per-client difference. Both clients see 35 with `search_funds` present.
* **AC5 stays Partial** — count and membership agree across clients, but the field-by-field diff cycle 1 ran was not repeated.
* **R1–R11 behaviour rules still have no test case**, two cycles on. **R12** added: `use_nearest` defaults true and silently substitutes the nearest prior date.
* O4, O5, O10, F11 all unchanged on 0.9.7.

### Next

File CB-1/CB-3 (dual-client evidence ready) · confirm CB-2 on Cursor then file · promote the 2026-08-21 baseline to canonical · **re-run KS-1075**, whose tool group grew by one.
```

---

## B2 · KS-1072 — Fund search and resolution

```markdown
## QA Retest — KS-1072 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — unchanged from cycle 1, and **nothing on this story was remediated**.
Retested 2026-08-22, both clients. Full two-client agreement on every AC and every finding.

### What works

Exact resolution → fund 500 / solovis. Ambiguous `"Citadel Investment"` → the same 4 ALB candidates in the same order as two weeks ago. Empty input rejected (`"search_text is required."`). Missing fund → explicit error, not a silent empty.

### Three open findings, all unchanged

1. **NEW-22 / NEW-22-EXT (High)** — `search_crbm_index` starves phrases under any `limit`. `["S&P 500","MSCI World"]` at `limit=4` → **4 MSCI World, 0 S&P 500**. And new this cycle: a **single** name starves too — `"S&P 500"` at `limit=5` returns five sector sub-indices, never the index itself. The limit is applied before relevance. This chains with KS-1090's new `hint` into a silently wrong benchmark.
2. **SPECIAL-CHARS (Medium)** — `Search_Funds("!@#$%")` → `status: success`, **320 irrelevant funds**, ~40.6 KB, no `limit`, no truncation flag. Still unticketed after two cycles because of an ID collision (it should have been NEW-3).
3. **O6 (Medium) — worse than recorded.** `fund_id` type follows the **source index, not the tool**, so `search_all_funds` can return string and number ids **in one response**. Both clients confirm. Worth revisiting the deferral.

### For QA to investigate later

* **NEW-25 is mischaracterised on the ticket and now corrected + dual-client confirmed.** `Search_Funds` matches `fund_id` on the **solovis index only** — `Search_Funds("5009")` returns fund 5009, but `Search_Funds("104766")` finds nothing though that ALB fund exists. **Fix the wording in KS-1100 before verifying it**, and cover a solovis id *and* an ALB id.
* The Elasticsearch-body leak from cycle 1 was not re-run; re-check when KS-1095 is verified.

### Next

File SPECIAL-CHARS · raise NEW-22 to a ticket · correct NEW-25 in KS-1100 · revisit the O6 deferral.
```

---

## B3 · KS-1073 — `fund_analyzer`

```markdown
## QA Retest — KS-1073 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — up from **FAIL**. The strongest remediation in the epic, undercut by one High regression.
Retested 2026-08-22, both clients, zero divergence.

**Nine criteria moved from fail or unevidenced to pass.**

| Fixed | Evidence |
| --- | --- |
| KS-1085 (3 limbs) | Disambiguation candidates; inverted range rejected; `start_date` scopes the payload |
| KS-1086 | `fund_id` wins, response reports `search_term_ignored: true` |
| KS-1088 | Schema `pattern` + server calendar validation |
| O3 payload | **613,731 chars → ~30 lines**; default all-slices-on now **≈15 KB** |
| R9 | `end_date` default now evidenced — `end_date_source: "latest_solovis_return_month_end"` |

### The regression — DASH-1 (High)

`smpublic_dashboard` — the component this tool exists to produce — **fails on every call either client made**, on both code paths, at every window length:

| Window | api_version | Error |
| --- | --- | --- |
| 1 period | V2 | `Length mismatch: Expected axis has 1 elements, new values have 3 elements` |
| 2 periods | V2 | `Length mismatch: Expected axis has 2 elements, new values have 3 elements` |
| 12 periods | V2 **and** V3 | `'str' object has no attribute 'loc'` |

Two leads: **both code paths fail** (the ticket's instinct that any fix must be validated on V2 and V3 was right), and **the short-window error tracks the period count** against a fixed "3 elements" — something is being reshaped against a 3-column structure.

**It worked in cycle 1** — it produced the 613 KB payload that was measured. This regression was most likely introduced by the remediation that closed KS-1085/1086/1088.

Net on a default call: 6 of 8 components succeed, 2 fail — including the one that matters.

### For QA to investigate later

* **FEE-1** — `fee_model` slice fails on the default call: `"Can only use .dt accessor with datetimelike values"`.
* **KS-1096 still reproduces here**, and is worse inside `fund_analyzer` — a 12-period envelope reporting a 2008 max drawdown and 55 down months.
* **SUMMARY-1** — a deliberately omitted dashboard is counted as `failed_components: 1`, `success_rate: 0.0`.

### Next

File DASH-1 as a High regression (include the matrix above) · file FEE-1 · close KS-1085/1086/1088 · keep KS-1096 open · **add a regression check to the fix workflow** — DASH-1 was found only because both testers exercised the tool beyond its filed bugs.
```

---

## B4 · KS-1074 — Returns and performance

```markdown
## QA Retest — KS-1074 (2nd test, build 0.9.7)

**Verdict: FAIL** — unchanged. **4 of 7 tools clean**, below the 80% bar. Both clients reach the identical matrix.

### Two of three filed bugs moved

* **KS-1087 — fixed.** `unresolved_fund_ids` names the id that failed to resolve. Recommend close (see the bug ticket for a wording question on `status`).
* **KS-1089 — materially improved.** No more 695 fabricated zeros; both modes now return `data_available: false`. Still returns no data, so the criterion still fails. **Recommend re-scope, not close.**

### Three still failing

1. **KS-1096 (High) — unchanged, and now proven arithmetically by both clients.** Requested 2024-01-01 → 2025-12-31, `total_periods: 24`, yet `max_drawdown_date: "2008-12-31"` and `number_down_months: 54`. `54 / 0.14754098360655737 = 366` — **the denominator is 366 months of full history**. Every statistic except `total_periods` ignores the window. Sign and range checks all pass; only an oracle comparison catches it.
2. **NEW-6 (Medium) — unchanged, now unambiguous.** Sent `start_date: 2020-01-01`, `end_date: 2026-07-31` **and** `period_months: 3` → answered with **3 months**. A 6.5-year request silently discarded. Still no ticket after two cycles.
3. **BETA-1 (Medium)** — `equity_beta` has no required params and no `limit`; returns all **665 funds / 72,365 bytes** (identical on both clients) and had to be spooled on both.

### For QA to investigate later

* **ENV-1** — `get_top`/`get_bottom` put a success message in the top-level **`error`** field on a `status: success` response. Any client treating presence-of-`error` as failure misreads a good call.
* **R1 is no longer silent** — an improvement. Top/bottom now report `total_funds_analyzed: 49` vs `total_funds_with_data: 70` with the exclusion rule stated.
* Oracle checks all agreed: annualized 18.676671% consistent with the monthly series; `get_fund_returns` identical to the `fund_analyzer` slice to 10 dp.

### Next

Close KS-1087 · re-scope KS-1089 · KS-1096 stays open · **file NEW-6 and ENV-1** · add `equity_beta` to KS-1093's scope.
```

---

## B5 · KS-1075 — Benchmark and CRBM

```markdown
## QA Retest — KS-1075 (2nd test, build 0.9.7)

**Verdict: FAIL** — down from Pass with findings, **not because anything regressed**.
Retested 2026-08-22, both clients.

### Why it fails: the group grew and no criterion followed

This story was executed when the benchmark/CRBM group had **three** tools. 0.9.7 added **`get_cambridge_benchmarks`**, which belongs squarely in this group — its own description positions it against the other two. **It has never been covered by any story's acceptance criteria**, and all three of its defects (CB-1, CB-2, CB-3) are now reproduced on **both** clients. 3 of 4 tools usable ≈ 75%, under the bar.

### KS-1090 is properly fixed

`unresolved_benchmark_ids` + a `hint` naming the fix and the tool to call. Recommend close.

### The chain worth watching

KS-1090's hint sends agents to `search_crbm_index` → which starves phrases under any `limit` → `get_benchmark_history` accepts whatever id it is given. **Every call reports success; the answer is for the wrong index.** The hint is right; the resolver it points at is not.

### For QA to investigate later

* **NEW-9 (Medium)** — `calculate_crbm_returns` still answers an inverted date range with *"No benchmark returns found for the specified period"* — a data message for a validation failure. Third occurrence, still no ticket. Note `fund_analyzer` on the **same build** now rejects the identical mistake correctly, so a working reference exists.
* **KS-1093 / NEW-18 unchanged** — `get_fund_crbm` with `fund_id` omitted still returns 604 funds uncapped, still ~90 s.
* Date scoping remains this group's strength — both `get_benchmark_history` and `calculate_crbm_returns` honour their windows on both clients.

### Next

Add `get_cambridge_benchmarks` to this story's scope and file CB-1/2/3 · close KS-1090 · raise NEW-22 to a ticket · file NEW-9 · **update story scope whenever the catalog changes**.
```

---

## B6 · KS-1076 — Fee, IR and liquidity

```markdown
## QA Retest — KS-1076 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — unchanged. All six tools functional; **the arithmetic is stable to six decimal places**; the usability defects are unchanged or worse.

### The numbers have not moved

| Metric | Cycle 1 | 2nd test, both clients |
| --- | --- | --- |
| `ir_model` net IR, fund 500 | 0.405494 | **0.405494** |
| `calculate_liquidity_cost` | −0.009 (−90 bps) | **−0.009** |
| Fee defaults mgmt / perf | 0.01 / 0.2 | **0.01 / 0.2** |

This group's numbers are not where the problems are.

### Two things moved backwards

1. **ERR-REG-1 (Medium regression)** — the allowlist error this cycle held up as *the* reference example has been degraded. It no longer lists the 31 column names; it now points at `FUND_MANAGER_MCP_ALLOWED_COLUMNS`, a Python identifier no MCP caller can read. An agent that could previously retry immediately now cannot. KS-1079 can no longer cite it as the template.
2. **DOC-1 (Low)** — the tool now contradicts itself: the description says *"Max 64 columns"*, its own error says *"31 allowed names"*.

### KS-1091 unchanged — exactly 5 of 15

`management_fee`→`mgt_fee`, `management_fee_frequency`→`mgt_fee_freq`, `performance_fee`→`perf_fee`, `high_watermark`→`hwm_status`, `crystallization`→`crystialized_paid` (typo intact). Plus **12 fields `fee_model` does not accept**. Cheapest fix is aliasing the five input names on `fee_model`, not changing the defaults output.

### For QA to investigate later

* **R7-1 / GATE-1** — Solovis `investor_gate_pct` is **0.0** for fund 500, yet `calculate_liquidity_cost` **and** `fund_analyzer` both report `gate: 1.0`. `fund_analyzer`'s schema says it uses the Solovis value; it does not. Separately, `get_liquidity_parameters` reports `1.0` where `get_fee_model_defaults` reports `0.0` for the same fund.
* **NEW-14 now evidenced concretely** — three key names (`asset_class`, `asset_category`, `asset_class_0/1`) carrying **two different values** for fund 500, with no provenance in any response.
* NEW-23 (SQL echo on success) and R5 (`periods` inert) both unchanged.

### Next

Keep KS-1091 open · **file ERR-REG-1** and restore the column list · fix DOC-1 · file R7-1/GATE-1 and NEW-14.
```

---

## B7 · KS-1077 — Ratings and user scoping

```markdown
## QA Retest — KS-1077 (2nd test, build 0.9.7)

**Verdict: FAIL** — unchanged, and for the identical reason. **The S1 gate still cannot be tested.**
Retested 2026-08-22, both clients, no divergence.

### Nothing has moved

* **O4 / KS-1094 still reproduces** — `get_user_info` → *"No user email found in request headers."* on a fully authenticated session, on both clients, 17 days and two builds after first observation. The tool's own description now says *"informational only; no auth in this service."*
* **The second QA Azure AD account still does not exist.** Third cycle, same blocker.
* **Fail-closed behaviour is intact** — `list_rating_details_by_user` with no `user` returns an empty list and says why. This is the only reason KS-1094 is rated S2.
* Rating values identical to cycle 1: edge 8 / org 6 / track 9 / total 7.7.

### The logic trap, restated

Under O4, **both accounts would return empty regardless**, because neither has an identity. Running the comparison today yields two empty lists and proves nothing. The prerequisites are **ordered**:

**1. Fix KS-1094 → 2. Provision the second account → 3. Compare.**

*"No S1"* means **not demonstrated**, not **ruled out**.

### For QA to investigate later

* **The token is not the problem.** The access token presented to this endpoint carries `upn` and `unique_name` claims (see KS-1070 retest). Identity exists, reaches the gateway, and is dropped before the service sees it.
* **`get_rating_details` still has no happy-path fixture** — plan §4 never defined a valid ratings `id`, so this path stays untestable **even after O4 is fixed**.
* **Confirm `MCP_DEFAULT_USER_EMAIL` is unset in every environment**, not just this one. That single variable is the difference between fail-closed and a shared-identity leak.
* **NONE-1** — Python `None` repr leaking into user-facing text: `user='None'`, `source='None'`.

### Next

Provision the second Azure AD account (plan §10 entry criterion 2, unmet since 2026-08-07) · fix KS-1094 first · get plan §9 Q3 answered in writing · add a ratings `id` fixture to plan §4.
```

---

## B8 · KS-1078 — Datalake introspection

```markdown
## QA Retest — KS-1078 (2nd test, build 0.9.7)

**Verdict: FAIL** — unchanged. **Nothing fixed, nothing regressed.** Both clients agree.

### The structural finding

This group is genuinely split, and both testers reached the same conclusion independently: **its designed error paths are the best in the catalog; its undesigned paths hand back whatever the engine threw.** Every failure on this story is on the second kind of path — which suggests **one fix, not four**: catch at the boundary and map to the house format this same file already demonstrates.

### KS-1095 leaks more than recorded

`describe_table(solovis, not_a_real_table)` returns a **21-frame Trino/Java stack** under **`status: "success"`**, including:

* `mongodb.solovis.not_a_real_table` — catalog engine and naming
* `io.trino.$gen.Trino_475____20260818_085524_2` — **Trino version 475 and build date 2026-08-18 08:55:24**, not previously recorded

The version disclosure is new and strengthens the case for fixing it — a precise engine version is what a CVE scan starts from. Still no credentials, so the S2 rating holds.

### What works, and should be the template

```
get_data cannot query rating_detail; use get_rating_details (per id)
or list_rating_details_by_user (all rows for a user).
```

Between them the testers exercised `;`, `--`, `UNION` and `INSERT` — all rejected cleanly, each message naming the rule broken *and* restating it. Submitted as ordinary invalid input per plan §2.2; **no bypass payloads were crafted.**

### For QA to investigate later

* **KS-1092 — use the `fund_ror` case.** Unfiltered `get_data(solovis, fund_ror)` returns `row_count: 1000, row_limit: 1000, truncated: false` — capped by definition, so the flag is simply wrong. **Do not attach the `fund_manager` case** (696 rows) — that is below the cap and `truncated: false` is correct there.
* **LIST-1** — `list_tables` on an invalid schema still returns raw Python `"unhashable type: 'dict'"`. Two cycles, still no ticket.
* **O10** — `smpublic_main_v3` still dumps Flask's *"Working outside of request context… consult the documentation on testing"*. **AC11 requires a defect for this** and it was never filed.
* **ENV-2** — a not-found reported as `status: "success"` with the exception as a data row.
* **SQL echo is systemic** — all five datalake tools echo generated SQL on success, including `get_data`'s cap-wrapping strategy (`… AS _mcp_cap LIMIT 1000`). Decide it once, not per tool.

### Next

Fix at the exception boundary (addresses KS-1095, LIST-1, ENV-2, O10 together) · file LIST-1 and O10 · fix KS-1092 using `fund_ror`.
```

---

## B9 · KS-1079 — Error quality

```markdown
## QA Retest — KS-1079 (2nd test, build 0.9.7)

**Verdict: FAIL** — merged catalogue **65.6%** against an 80% bar (Cursor 62.5% on 24 rows, Claude 67.9% on 28; merged 21/32).

### The finding that explains this story

Both testers reached it independently, in the same words: **every Terse error is an unhandled exception path; every Actionable one is a message somebody deliberately wrote.** There is no middle ground and almost no counter-example.

That reframes remediation from *"improve eleven messages"* to **"catch at the tool boundary and map to the house format this codebase already demonstrates"** — in `get_data`'s validators and `get_benchmark_history`'s hint.

**Not a like-for-like delta vs cycle 1's 72.7–76.2%** — different sample sizes and a grown catalog. What is comparable: **four of the eleven Terse rows are new unhandled exceptions introduced in 0.9.7**. Excluding them gives ~75% — flat, still under the bar.

### Real progress

* **O7 fixed** — `fund_analyzer` now returns proper nested JSON, richer than before (`search_term_ignored`, `method`). **Recommend closing O7.**
* **Both silent-empty cases fixed** — KS-1087 and KS-1090, using the same `unresolved_*` pattern. Cycle 1 predicted they might share a fix; they did.
* **A new best-in-catalog recovery message** — `get_benchmark_history`'s `hint` names the failure, the fix, and the tool to call.

### Three leaks, all unchanged, two still unticketed

`describe_table` Trino stack (KS-1095) · `list_tables` raw Python · `smpublic_main_v3` Flask text.

### For QA to investigate later

* **The AC4 gap is wider than recorded.** The criterion says *"no **error** contains raw SQL"* — **all five datalake tools echo SQL on success**. Widen it to **"no response"**.
* **ERR-REG-1** — `query_fund_manager`'s allowlist error, this story's own reference example, no longer lists the columns. One exemplar gained this build, one lost.
* **Two new silent-success cases** — `get_cambridge_benchmarks` with a bad `asset_class`, and `Search_Funds("!@#$%")` returning 320 hits (a *silent wrong*, worse than silent empty). The fix pattern exists and has not been applied to them.
* **Minor: two message texts differ slightly between the two halves** (the semicolon rejection and the inverted-date message). Almost certainly paraphrase, but **worth one confirming call before quoting either verbatim into a ticket.**

### Next

Fix at the boundary · restore the `query_fund_manager` column list · file LIST-1 and O10 · widen AC4 to "no response" · apply `unresolved_*` to the two new cases · close O7.
```

---

## B10 · KS-1080 — Auth, TLS, transport

```markdown
## QA Retest — KS-1080 (2nd test, build 0.9.7)

**Verdict: FAIL** — down from Pass with findings. **The TLS criterion has now been tested for the first time, and it fails.**

### TLS-1 (High) — confirmed by two independent toolchains

The ticket recorded this criterion as untestable: *"Windows Schannel cannot be forced into a legacy handshake… re-run with OpenSSL."* Both halves ran it, by different routes:

| Method | Result |
| --- | --- |
| **OpenSSL 3.5.6**, `-tls1` / `-tls1_1`, client policy relaxed | Handshake **completes** — `Protocol: TLSv1` / `TLSv1.1`, `Verify return code: 0 (ok)` |
| **Windows `curl --tlsv1.0 --tls-max 1.0`** | **Full `HTTP/1.1 401` responses with JSON bodies served** |

**The server serves complete application responses over TLS 1.0.** RFC 8996 deprecates 1.0 and 1.1 — MUST NOT be used, on a production endpoint carrying bearer tokens on every request. Compounded by **no HSTS header** (S3).

**A measurement trap worth recording.** The first OpenSSL probe returned `no protocols available` — that is **OpenSSL refusing on its own policy**, not the server, and it reads exactly like a server rejection. The same class of error that left this criterion unresolved in cycle 1, with the opposite sign. Both readings are in the report so nobody re-derives it a third time.

### AC5 — both clients lost their session during a single day

Claude's connector expired after 37 hours; **Cursor's auth dropped mid-pass at ~18:28 UTC**; KS-1070's logs show **eight consecutive cold-start rejections** over ten days. Root cause: no refresh token is persisted, access token TTL is **75 minutes**.

One sub-criterion is now genuinely evidenced: **an expired session correctly cannot call tools.** Restart persistence fails; the admin-revoke path remains untested.

### For QA to investigate later

* **O8 reproduced** — `/aloha/sse` still answers **401, not 404**. Plus **`/aloha/message`**, an additional live route not recorded in cycle 1.
* **O9 reproduced** — PKCE `plain` still advertised; `token_endpoint_auth_methods: ["none"]`. **Neither tester POSTed to `/register`** (plan §2.2).
* **No 429 under a 50-call burst** — no crash, no degradation, but still no evidence rate limiting exists.
* **Audience confusion (High)** — the token accepted by this endpoint has `aud` = **Microsoft Graph** with `scp` including `Files.Read.All`. See KS-1070. **This needs a security ticket, not a QA row.**

### Next

Disable TLS 1.0/1.1 and add HSTS · file the audience-confusion finding separately · **get plan §9 Q3/Q7/Q10 answered in writing** — they have blocked three criteria since 2026-08-05 · fix the refresh-token gap · arrange an admin token revoke.
```

---

## B11 · KS-1081 — Payload limits

```markdown
## QA Retest — KS-1081 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — unchanged, and **O3 is the biggest single improvement in the epic**.

### O3 is fixed

`fund_analyzer` with all slices off: **613,731 characters → ~30 lines**. Default all-slices-on — a configuration cycle 1 deliberately never measured — is now **≈15 KB**.

### Measured this cycle

| Tool / config | Size |
| --- | --- |
| `get_data`, `fund_manager` (wide, 696 rows) | **2,280,475 bytes** |
| `get_data`, `cambridge_benchmark` (1000 rows × 48 cols) | **2,051,713 chars** |
| **`get_cambridge_benchmarks`, `limit: 2` ignored** | **1,147,397 bytes / 550 rows** |
| `get_fund_crbm`, omit `fund_id` | 604 funds, ~192–371 KB depending on flags, ~90 s |
| `equity_beta` | 665 funds / 72,365 bytes |

**Still no byte or payload cap anywhere.** The only cap is 1000 rows on `get_data`.

### The new entrant

`get_cambridge_benchmarks` is the only tool in the catalog that **advertises a `limit` and ignores it** — `limit: 2` returned 550 rows. Its other path (omitting `as_of_date`) raises a KeyError after ~79 s. **Two ways to bound the response: one inert, one broken.** Worse than having no limit at all, because a caller believes they have bounded the call.

### For QA to investigate later

* **The published safe-usage guidance contains a now-false line.** *"Do not expect the `include_*` flags to shrink `fund_analyzer`"* is wrong on 0.9.7 and actively discourages a control that works. **Use the flags.**
* **KS-1093 should be re-scoped** — drop `fund_analyzer`, add `get_data`, `get_cambridge_benchmarks`, `get_fund_crbm`.
* **NEW-18 and NEW-19 may be one defect.** Cursor's timeout occurred on omit-filter `get_liquidity_parameters`, which is only **57 funds / ~28 KB** — too small to be a volume problem. Looks like the ~90 s latency class.
* **GATE-1** — `get_fee_model_defaults` reports `investor_gate_pct: 0.0` for fund 500 while `get_liquidity_parameters` reports `gate: 1.0`. One is substituting a default and presenting it as data.
* **AC3 correction** — the "returns everything when the filter is omitted" set is **five** tools, not six. `get_top`/`get_bottom_funds_by_returns` require a period or date pair and error cleanly without one.

### Next

Update the published guidance · re-scope KS-1093 · fix CB-3 first within it · fix KS-1092 alongside any cap work (**use the `fund_ror` evidence**) · re-test NEW-19 on Cursor against the 28 KB call.
```

---

## B12 · KS-1082 — Agent tool selection

```markdown
## QA Retest — KS-1082 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — unchanged. Both clients re-ran all four cold-start prompts with identical results.

**The pattern from cycle 1 holds exactly: the agent picks the right tool and the catalog lets it down.** On all four prompts — and the two new ones added — **the first tool chosen was correct**. Every failure is a required parameter with no default, a silently absent output field, a companion tool never mentioned, or a resolver returning the wrong id. None of it is agent capability.

| Prompt | Calls | Completed | vs cycle 1 |
| --- | --- | --- | --- |
| Analyse Citadel Kensington | ≥2 | Partial | **Improved** — payload now usable |
| Top 10 by return last year | 1 | Yes | **Improved** — exclusions disclosed |
| Liquidity cost of fund 500 | 1 | Yes | Unchanged |
| Which funds does Citadel Advisors manage? | 1+ | Partial | Unchanged — NEW-20 |

### Two genuine wins

**Disambiguation** — `fund_analyzer` now returns candidates instead of guessing, so an agent can hand the choice back to the user. **The `hint` field** on `get_benchmark_history` names the failure, the fix and the next tool — the best agent-recovery mechanism in the catalog.

### Two new cold-start failures

* *"What is the Cambridge benchmark for US buyout funds?"* → **unusable cold.** The documented call errors after ~79 s; the natural guess `"Private Equity"` returns a silent empty; the real vocabulary (`Buyout`, `Energy`, `Growth Equity`) is not enumerated anywhere in the catalog.
* *"Compare fund 500 against the S&P 500."* → **silently wrong.** The catalog instructs the agent to resolve via `search_crbm_index`; under any limit that returns sector sub-indices, and `get_benchmark_history` accepts whatever id it is given. **Every step succeeds; the answer is for the wrong index.**

### For QA to investigate later

* **NEW-20 unchanged and still the clearest single fix.** `Search_Funds("Citadel Advisors")` returns 9 funds with **no `manager_name`** — and one result is `ANTAEUS INTERNATIONAL INVESTMENTS, LTD.`, so the agent cannot even verify by inspection. `search_all_funds` has the field.
* **The search overlap is worse than measured** — the four tools differ on **three** axes now: output shape (NEW-20), match target (NEW-25), and return type (O6, which can vary *within one response*).
* **START-1** — `fund_analyzer.start_date` still has no default, costing one wasted call on every cold start.
* **F11/KS-1091** — `fee_model`'s description still does not mention `get_fee_model_defaults`, so a cold agent cannot discover it.

### Next

File CB-2 and give `get_cambridge_benchmarks` a resolver · fix relevance-before-limit on `search_crbm_index` · **file NEW-20** · propagate the `hint` pattern · give `start_date` a default.
```

---

## B13 · KS-1083 — Triage

```markdown
## QA Retest — KS-1083 (2nd test, build 0.9.7)

**Verdict: PASS WITH FINDINGS** — down from Pass. **The original triage was sound work; the artifact is now stale.**

### The strongest possible validation of the cycle-1 triage

Two testers verified all twelve filed bugs independently, then checked against the Jira status board without having looked at it first.

**The correlation is exact.** All six marked *Development Complete* verify as fixed or materially improved; all six marked *In Progress* verify as still reproducing. **No false positives, no false negatives, no disagreement between testers.** Reproduction steps that survive that are good reproduction steps.

**All twelve still carry `resolution: null`** — the six that are fixed are ready to close and have not been closed.

### Three things need attention

1. **~13 new findings are unfiled**, including two security items (TLS-1, audience confusion) and one regression (DASH-1). Two of these fall outside the original cycle's scope entirely — the plan never assessed the TLS floor or token audience.
2. **The 2026-08-11 sheet indexes ~30 of ~60 known findings**, with no staleness marker. Cursor's 2nd-cycle sheet supersedes it for 0.9.7.
3. **REGRESS-1 — no triage step checks for regressions introduced by remediation.** DASH-1 was found only because both testers exercised tools beyond their filed bugs. A triage that only re-checks filed bugs scores this build as six clean fixes and misses it.

### For QA to investigate later

* **The deferred-reasons problem has now cost exactly what the ticket predicted.** Five findings deferred with no ticket — `list_tables`, O10, SPECIAL-CHARS, NEW-6, NEW-20 — were **re-discovered from scratch by a second cycle**, at full cost, because nothing in Jira recorded that they were already known.
* **Four of ten original observations are now FIXED** (O1, O2, O3, O7). A re-triage should re-disposition rather than carrying all ten forward as confirmed.
* **O7 needs splitting** — the original dict-repr defect is fixed; a *new* raw-Python-in-errors problem exists in the same tool via DASH-1. Close O7, file DASH-1.
* **PEER-1 is now closed** — cycle 1's triage had no second reviewer against its own Definition of Done. Every story now has a dual-client consolidation.

### Next

Close KS-1085–1088 and KS-1090 · re-scope KS-1089 and KS-1093 · file the six S2-class findings · adopt the 2nd-cycle sheet as the index · **put deferral reasons in Jira** · add a regression column to the next triage.
```

---

## B14 · KS-1084 — Evidence pack and verdict

```markdown
## QA Retest — KS-1084 (2nd test, build 0.9.7)

**Story verdict: PASS** (deliverable produced) · **CYCLE VERDICT: FAIL**

Both clients reach FAIL independently, on three grounds — any one sufficient under the plan's guidance.

| Ground | Evidence |
| --- | --- |
| Smoke pass rate below 80% | **≈57%** (Cursor, 30 tools) / **≈63%** (Claude, 35 tools) |
| Gating story fails | KS-1070 — 3 of 6 ACs unmet |
| New High-severity security findings | TLS 1.0/1.1 accepted; token audience confusion |

**6 FAIL · 8 Pass with findings.** One story improved (KS-1073, FAIL → Pass with findings), four declined, nine held. **Of the four declines, only KS-1075 reflects the product getting worse** — the other three declined because this retest tested things cycle 1 could not.

### The failure should be read alongside real progress

**Six of twelve filed bugs are fixed**, four of ten original observations closed, and several fixes exceed what their criteria asked for. Two independent testers reached identical dispositions on all twelve bugs, matching the dev status board exactly. **This is not a stalled remediation.**

### Three things stand between this build and a pass

1. **Sessions last 75 minutes**, then require full browser re-authentication. Both testers lost their session during a single day's testing. This makes the server impractical regardless of features and is the single most valuable thing to fix.
2. **`smpublic_dashboard` is broken on every call** — most likely a side effect of the fixes that closed three of the six bugs.
3. **The transport accepts TLS 1.0**, which nobody had tested until now.

### Plan §11 exit criteria: 7 of 9 met

Criterion 1 moved from met to **not met** — the two-client requirement holds only for as long as a session lasts. Criterion 5 (smoke ≥80%) unmet at ≈57–63%.

### For QA to investigate later

* **Two of the plan's four entry criteria were never met before cycle 1 began, and are still not met before a third** — the second QA Azure AD account (§10 criterion 2) and written answers to §9 Q1/Q2. *"No S1"* means **not demonstrated**, not ruled out.
* **Evidence pack: 45 documents** — 15 Claude halves, 15 Cursor halves, 15 consolidated, plus the 35-tool drift baseline. **Every story now has a dual-client consolidation**, closing the PEER-1 gap from cycle 1.
* Redaction confirmed across all halves: no tokens, credentials, connection strings or third-party PII. No third-party `user=` override, no SQL bypass payloads, no `POST /register`.

### Recommendation

**Limited pilot only** — unchanged, but for a different reason. The functional case is *stronger* than cycle 1; what blocks wider adoption is session durability, not features. **Security pass before any wider rollout**: TLS floor, token audience, PKCE `plain` / open registration, stack sanitisation, and the two-account ratings comparison once KS-1094 is fixed.
```

---

# PART C — New bugs to file (not comments)

These need **creating**, not commenting. Titles follow the cycle convention `[MCP-Aloha] Bug: <description>`.

| # | Proposed title | Severity | Evidence |
|---|---|---|---|
| C1 | `[MCP-Aloha] Bug: server accepts TLS 1.0 and TLS 1.1` | **High / security** | KS-1080 §3 — OpenSSL + curl, both clients |
| C2 | `[MCP-Aloha] Bug: endpoint accepts Microsoft Graph audience token with Files.Read.All` | **High / security** | KS-1070 §4 T12 |
| C3 | `[MCP-Aloha] Bug: no refresh token persisted — session dies after 75 minutes` | **High** | KS-1070 §5, KS-1080 §6 |
| C4 | `[MCP-Aloha] Bug: smpublic_dashboard fails on every fund_analyzer call (V2 and V3)` | **High / regression** | KS-1073 §4 |
| C5 | `[MCP-Aloha] Bug: get_cambridge_benchmarks as_of_date documented optional but required` | **High** | KS-1071 §5, KS-1075 §7 |
| C6 | `[MCP-Aloha] Bug: get_cambridge_benchmarks limit ignored — 550 rows for limit=2` | **High** | KS-1071 §5, KS-1081 §4 |
| C7 | `[MCP-Aloha] Bug: search_crbm_index starves phrases under any limit` | **High** | KS-1072 §5 — or attach to KS-1100 |
| C8 | `[MCP-Aloha] Bug: get_cambridge_benchmarks exact-match params have no discovery path` | Medium | KS-1071 §5 |
| C9 | `[MCP-Aloha] Bug: list_tables returns raw Python "unhashable type: 'dict'"` | Medium | KS-1078 §4 — **two cycles unfiled** |
| C10 | `[MCP-Aloha] Bug: smpublic_main_v3 non-functional over MCP (Flask request context)` | Medium | KS-1078 §8 — **KS-1078 AC11 requires this** |
| C11 | `[MCP-Aloha] Bug: Search_Funds returns 320 irrelevant funds for special characters` | Medium | KS-1072 §4 — the lost NEW-3 |
| C12 | `[MCP-Aloha] Bug: period_months silently discards explicit start_date/end_date` | Medium | KS-1074 §5 — NEW-6 |
| C13 | `[MCP-Aloha] Bug: Search_Funds omits manager_name` | Medium | KS-1082 §3 — NEW-20 |
| C14 | `[MCP-Aloha] Bug: query_fund_manager allowlist error no longer lists column names` | Medium / regression | KS-1076 §5 — ERR-REG-1 |
| C15 | `[MCP-Aloha] Bug: success message returned in the error field on top/bottom funds` | Medium | KS-1074 §9 — ENV-1 |

**C1 and C2 should be security tickets, not QA rows.**

### Draft ID ↔ Jira key — **all 15 filed 2026-08-25**

All are children of Epic [KS-1066](https://gendvn.atlassian.net/browse/KS-1066), assigned to Bình Hà Khoa, status *To Do*.
Labels: `MCP-Aloha`, severity (`S2` / `S3`), `retest-2026-08`, plus `security` / `regression` where applicable.

| Draft | Jira key | Finding ID | Severity |
|---|---|---|---|
| C1 | [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | TLS-1 | S2 High · security |
| C2 | [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | audience confusion | S2 High · security |
| C3 | [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | AC5-FAIL | S2 High |
| C4 | [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | DASH-1 | S2 High · regression |
| C5 | [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | CB-1 | S2 High |
| C6 | [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | CB-3 | S2 High |
| C7 | [KS-1138](https://gendvn.atlassian.net/browse/KS-1138) | NEW-22 + NEW-22-EXT | S2 High |
| C8 | [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | CB-2 | S3 Medium |
| C9 | [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) | LIST-1 | S3 Medium |
| C10 | [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) | O10 | S3 Medium |
| C11 | [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | NEW-3 | S3 Medium |
| C12 | [KS-1143](https://gendvn.atlassian.net/browse/KS-1143) | NEW-6 | S3 Medium |
| C13 | [KS-1144](https://gendvn.atlassian.net/browse/KS-1144) | NEW-20 | S3 Medium |
| C14 | [KS-1145](https://gendvn.atlassian.net/browse/KS-1145) | ERR-REG-1 | S3 Medium · regression |
| C15 | [KS-1146](https://gendvn.atlassian.net/browse/KS-1146) | ENV-1 | S3 Medium |

**C7 was filed as its own bug rather than folded into KS-1100.** KS-1100's own acceptance criteria call for confirmed findings to be *"filed as `[MCP-Aloha] Bug: …` under this epic"*, so KS-1138 is the filing KS-1100 asks for. KS-1100 stays open for NEW-21, NEW-23, NEW-24 and NEW-25.

### Three findings Part C missed — filed 2026-08-25

Dual-client, from this cycle, outside the Part C list. Filed alongside it:

| Jira key | Finding | Severity |
|---|---|---|
| [KS-1147](https://gendvn.atlassian.net/browse/KS-1147) | **FEE-1** — `fee_model` slice `.dt` accessor error on the default `fund_analyzer` call | S3 Medium |
| [KS-1148](https://gendvn.atlassian.net/browse/KS-1148) | **SUMMARY-1** — omitted component counted as `failed_components: 1`, `success_rate: 0.0` | S4 Low |
| [KS-1149](https://gendvn.atlassian.net/browse/KS-1149) | **BETA-1** — `equity_beta` unbounded, 665 funds / 72,365 bytes, no `limit` | S3 Medium |

**18 bugs total this pass: KS-1132 … KS-1149.** All are registered in `Test Guide/03_Aloha_MCP_Findings.md` §2 as **NEW-27 … NEW-42**, which is the canonical ID series — the `TLS-1` / `CB-1` / `DASH-1` style labels used throughout these reports are cycle-local aliases.

---

## Posting checklist

- [ ] Attach each `KS-10xx 2nd Consolidated report.md` to its ticket **before** posting the comment — every comment references it
- [x] Part A first (6 bug dispositions) — posted 2026-08-25, comments `20833`–`20838`
- [x] Part B next (14 story comments) — posted 2026-08-25, comments `20839`–`20852`
- [x] Part C last (15 new bugs), linked to Epic KS-1066 — **filed 2026-08-25 as KS-1132 … KS-1146**
- [ ] Confirm the two error-message wordings flagged in KS-1079 §10 before quoting them verbatim
- [x] Update `03_Aloha_MCP_Findings.md` §2 — done 2026-08-25. NEW-27…NEW-42 issued, NEW-3/6/20/22 and O10 moved to **Filed**, §4.2 records the pass
- [ ] KS-1070's comment was already posted 2026-08-21 (comment `20824`) — **do not repost**
