# KS-1074 — Returns and performance tool group

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1074 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1074 Consolidated Report — Smoke-test the returns and performance tool group

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1074 1st Test Result.md](KS-1074%20Cursor%20Result.md) (2026-08-07 ~04:45–06:01 UTC) · [KS-1074 1st Test Result.md](KS-1074%20Claude%20Result.md) (2026-08-07 ~04:09–04:10 UTC)  
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP only)  
> **Consolidated:** 2026-08-07  
> **Final status:** **FAIL**

---

## Executive verdict

KS-1074 is **FAIL** on both Cursor and Claude Code. Antigravity’s Jira 100% PASS is **ignored** (and contradicted by independent testing).

Confirmed defects: silent empty success on invalid fund id; **NEW-7** (`intraday_fund_returns` always 0.0); **NEW-8** (drawdown max DD outside requested window); plus **NEW-6** / **NEW-9** quality issues.

---

## Cross-client agreement

| Check | Cursor | Claude Code | Final |
|---|---|---|---|
| `get_fund_returns` happy path | **P** (12 rows 2024) | **P** | **P** |
| Invalid fund id → silent empty | **F** success + 0 rows | **F** | **F** confirmed |
| Inverted dates (`get_fund_returns`) | **P** Pydantic | **P** Pydantic | **P** |
| Top/bottom neither period param | Clear error | Clear error | **P** (no default 12m) |
| Top vs bottom disjoint / ordered | **P** | **P** | **P** |
| Both `period_months` + dates | Dates discarded | Dates discarded | **F** NEW-6 |
| Annualized happy / neither param | **P** / **P** | **P** / **P** | **P** |
| Annualized inverted message | Generic “no data” | Generic “no data” | NEW-9 |
| `intraday_fund_returns` values | **F** 695×0.0 both modes | **F** 695×0.0 both modes | **F** NEW-7 |
| `calculate_drawdown` shape | DD negative, recovery ≥0 | Same | Shape **P** |
| Drawdown date scoping | **F** max DD in 2008 for 2024–25 request | **F** same | **F** NEW-8 |
| Invalid drawdown fund | Clear not-found | Clear not-found | **P** |
| `equity_beta` | **P** varied betas | **P** varied betas | **P** |

---

## Acceptance criteria — consolidated

| AC | Final |
|---|---|
| Happy path each tool | **Fail** overall — intraday non-functional; drawdown scope broken |
| Invalid input not silent empty | **Fail** — `get_fund_returns` |
| Unbounded overflow | **Pass** for this group (bounded / large-but-plausible) |
| Conditional period_months / dates | **Pass** when neither; **Fail** silent precedence when both (NEW-6) |
| Top/bottom disjoint + ordered | **Pass** |
| `intraday_fund_returns` working (rename noted) | **Fail** NEW-7 (rename present; values unusable) |
| Drawdown sanity (sign / recovery) | Shape **Pass**; date scope **Fail** NEW-8 |
| Pass rate ≥ 80% | **Fail** |

---

## Findings (merged; ignore Antigravity)

| ID | Finding | Severity |
|---|---|---|
| Silent empty success | Invalid `fund_id` on `get_fund_returns` | **S2 High** |
| **NEW-7** | `intraday_fund_returns` always `0.0` | **S2 High** |
| **NEW-8** | Drawdown headline metrics ignore requested date window | **S2 High** |
| **NEW-6** | `period_months` silently overrides explicit dates | S3 Medium |
| **NEW-9** | Inverted-date error quality inconsistent | S3 Medium |
| **NEW-10** | Date schema `pattern` inconsistent across catalog | S3 Medium |

---

## Recommendation

- Keep KS-1074 as **FAIL**.
- Retest after NEW-7, NEW-8, and silent-empty fixes.
- Feed NEW-6/9/10 to KS-1079 (AM-10) / KS-1083 (AM-14).
- Do not rely on Antigravity’s PASS comment.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1074 Claude Result — Smoke-test the returns and performance tool group

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** High · **Blocked by:** KS-1071 (unblocked)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223, native HTTP transport)
> **Executed:** 2026-08-07, ~04:09–04:10 UTC
> **Status:** **FAIL — overturns Antigravity's 100% PASS.** Antigravity posted a Jira comment (2026-08-07T04:04Z) claiming all 7 tools pass with a 100% rate. Independent re-testing finds **one apparently non-functional tool** (`intraday_fund_returns`), **one confirmed silent-empty-success violation** Antigravity's own matrix hints at but still marks Pass, **one confirmed date-scoping defect** in a new tool, and **one silent parameter-precedence override**.

---

## Verdict summary

| Tool | Happy path | Invalid/edge input | Verdict | Notes |
|---|---|---|---|---|
| `get_fund_returns` | P | **F** — invalid `fund_id` returns `status:"success"` with an empty array, not an error | **FAIL** on the "no silent empty success" AC | Inverted dates correctly **rejected** by Pydantic — this tool has the best input validation in the group |
| `get_top_funds_by_returns` | P | P (neither param → clean error, contradicting Antigravity's claimed "default 12m window") | **PASS** with a finding | Silently ignores explicit dates when `period_months` is also supplied — see NEW-6 |
| `get_bottom_funds_by_returns` | P | P | **PASS** | Disjoint from top-funds set, correctly ordered — confirmed with real data |
| `calculate_annualized_returns` | P | Partial — inverted dates return a misleading generic error, not "dates inverted" | **PASS with finding** | Empty `fund_ids` array and missing both period params both handled cleanly |
| `intraday_fund_returns` | **F** | n/a | **FAIL — likely non-functional** | Both `run_mode` values return `real_return: 0.0` for all 695 funds, zero variance — see NEW-7 |
| `calculate_drawdown` | Partial — sane shape, but ignores requested date range for the headline metric | P (invalid id); Partial (inverted dates masked) | **FAIL** on date scoping | `max_drawdown_date` from 2008 returned for a 2024–2025 request — see NEW-8 |
| `equity_beta` | P | P — malformed date **cleanly rejected** by schema pattern validation | **PASS** | Best-validated date field in the tools tested this cycle |

**Pass rate against this run's own findings: 4/7 clean, 3/7 with a confirmed defect** — below the plan's 80% bar (§11.1), which would make this ticket a **Fail**, not the **Pass** currently on Jira.

---

## Tests

### `get_fund_returns`

| Input | Result |
|---|---|
| `fund_ids=["500"]`, 2025-07-01…07-31 | `status:"success"`, 1 row, `net: 0.0137450656` — **P** |
| `fund_ids=["99999999"]`, same range | `status:"success"`, `row_count: 0`, `returns: []` — **this is a silent empty success.** Antigravity's own matrix cell reads "P (returns empty)" for this exact case, which is a direct contradiction in their own report: the AC says "No tool returns a silent empty success for invalid input," and their own note describes exactly that, yet the cell is marked P. |
| `fund_ids=["500"]`, start `2025-08-01` > end `2025-01-01` | **Rejected**: `"1 validation error for GetFundReturnsRequest\n  Value error, start_date must be on or before end_date"` — clean Pydantic validation, explicit and correct. **P.** |

### `get_top_funds_by_returns` / `get_bottom_funds_by_returns`

| Input | Result |
|---|---|
| No params at all | `{"status":"error","error":"Either period_months or both start_date and end_date must be provided"}` — clean, explicit. **This contradicts Antigravity's matrix note "Default 12m window,"** which implies calling it with nothing succeeds using an implicit default. It does not — it errors. |
| `period_months=12, top_n=5` (top) | 39 funds analyzed, 70 with data, window `2025-07-31…2026-07-31`. Top fund: `648` (Trivest, +106.5%). |
| `period_months=12, top_n=5` (bottom) | Same window and pool (39/70) — worst fund `724` (Vor Opportunities, −38.2%). **Top and bottom sets are fully disjoint** (`648,434,659,26828,745` vs `724,36540,30186,513,614`), bottom set correctly ordered worst-first. **P.** |
| `period_months=12` **and** explicit `start_date=2025-01-01, end_date=2025-12-31` together | Response window is still `2025-07-31…2026-07-31` — **the explicit dates were silently discarded** in favor of `period_months`, with no field indicating the caller's dates were ignored. See NEW-6. |

### `calculate_annualized_returns`

| Input | Result |
|---|---|
| `fund_ids=["500"]`, no period params | `{"status":"error","error":"Either period_months or both start_date and end_date must be provided"}` — **P** |
| `fund_ids=["500"]`, inverted dates | `{"status":"error","error":"No funds with valid return data found for the specified period"}` — technically an error (not a silent success), but **misleading**: the real problem is the inverted range, not missing data. A caller would reasonably conclude fund 500 has no data, which is false. |
| `fund_ids=[]`, `period_months=12` | `{"status":"error","error":"fund_ids must be provided"}` — **P**, empty array correctly rejected |

### `intraday_fund_returns` — likely non-functional

| Input | Result |
|---|---|
| `run_mode` omitted (default `direct`) | `total_funds: 695`, **every single fund's `real_return` is exactly `0.0`** |
| `run_mode="indirect"` | Same 695 funds, **still every value exactly `0.0`** |

Zero variance across 695 funds and both documented run modes is not a plausible market outcome. For comparison, `equity_beta` — a closely related tool per its own description ("Real-time fund returns via equity beta / intraday methodology") — returned 663 funds with real, varying beta values (range roughly −0.11 to 1.12, no nulls, no default-zero pattern) in the same test session. **NEW-7: `intraday_fund_returns` appears to always return a hardcoded/placeholder `0.0` regardless of `run_mode`**, contradicting Antigravity's "Renamed tool confirmed working" PASS note. Antigravity's matrix only recorded that the tool *ran without erroring* — it did not sanity-check the returned values, which is exactly what this AC's "confirmed working" bar requires.

### `calculate_drawdown`

| Input | Result |
|---|---|
| `fund_id="500"`, `2024-01-01…2025-07-31` | `total_periods: 19` (matches the ~19-month requested window), `max_drawdown: -0.5495` (negative, sane), `months_to_recover: 32` (non-negative, sane) — shape checks pass. **But** `max_drawdown_date: "2008-12-31"` and `peak_before_drawdown: "2007-12-31"` — **both far outside the requested 2024–2025 window.** |
| `fund_id="99999999"` | `{"status":"error","error":"Fund 99999999 not found"}` — **P** |
| `fund_id="500"`, inverted dates | `{"status":"error","error":"No returns data found for the specified date range"}` — same misleading-generic-error pattern as `calculate_annualized_returns` |

**NEW-8:** the tool reports `total_periods: 19`, correctly reflecting the requested window's length, yet computes `max_drawdown` from the fund's full historical record (back to the 2008 financial crisis) rather than the requested window. This is the **same class of defect as O2** (`fund_analyzer`'s date parameters not scoping the underlying computation) reproducing in a second, independent tool — evidence this is a systemic pattern in the codebase, not a one-off bug in `fund_analyzer`.

### `equity_beta`

| Input | Result |
|---|---|
| No params (as-of latest) | 663 funds, realistic varied beta values (e.g. `21`→1.014, `24`→0.757, `28`→1.123), no nulls, no zero-flood. Large (72,114 chars) but plausible content, auto-offloaded to disk by the harness for analysis. **P.** |
| `as_of_date="not-a-date"` | **Rejected before reaching the server**: `"'not-a-date' does not match '^\\d{4}-\\d{2}-\\d{2}$'"` — the schema declares a regex `pattern` on `as_of_date`, so malformed input never gets processed. **P.** |

**Root-cause note:** comparing `equity_beta`'s schema (has `"pattern": "^\\d{4}-\\d{2}-\\d{2}$"` on its date field) against `fund_analyzer`'s schema (its `start_date` has **no** `pattern` constraint, just a free-text description) explains **why** KS-1073's malformed-date defect (NEW-4) exists: **date-field validation is inconsistent across the catalog** — some tools declare a regex pattern and get free rejection of garbage input, others don't and silently accept it. This is an actionable, catalog-wide fix: audit every date parameter and add the same pattern constraint `equity_beta` already has.

---

## Cross-cutting findings (apply across KS-1074 and KS-1075 — see also that report)

| ID | Finding | Evidence | Severity |
|---|---|---|---|
| **NEW-6** | `get_top_funds_by_returns`/`get_bottom_funds_by_returns` silently prefer `period_months` over explicit `start_date`/`end_date` when both are supplied, discarding the caller's dates with no indication | This ticket, "both params" test | S3 Medium |
| **NEW-7** | `intraday_fund_returns` returns `0.0` for 100% of funds in both run modes — likely non-functional, not "confirmed working" as Antigravity's PASS states | This ticket | **S2 High** |
| **NEW-8** | `calculate_drawdown`'s headline `max_drawdown`/`peak_before_drawdown` are computed from full fund history, ignoring the requested date range, while `total_periods` correctly reflects that range — an internally inconsistent second instance of the O2 date-scoping defect class | This ticket | **S2 High** |
| **NEW-9** | Inverted date ranges produce **inconsistent error quality** across the catalog: `get_fund_returns` gives an explicit "start_date must be on or before end_date" (correct); `calculate_annualized_returns` and `calculate_drawdown` both instead say "no data found for the period" (misleading — implies the fund lacks data, not that the range is backwards). See [KS-1075 Claude Result](KS-1075%20Claude%20Result.md) for a third occurrence in `calculate_crbm_returns`. | This ticket + KS-1075 | S3 Medium |
| **NEW-10** (root cause for KS-1073's NEW-4) | Date-field schema validation is inconsistent: `equity_beta.as_of_date` has a regex `pattern` and rejects garbage; `fund_analyzer.start_date` has none and accepts anything | This ticket vs. KS-1073 | S3 Medium (process fix: audit + standardize) |
| **F — silent empty success** | Confirmed in `get_fund_returns` (invalid `fund_id` → success + empty array). A second instance is in [KS-1075](KS-1075%20Claude%20Result.md) (`get_benchmark_history` with a name instead of a `bbg_id`). | This ticket + KS-1075 | **S2 High** — directly violates an explicit AC in both tickets |

---

## Comparison with Antigravity's Jira result (comment 2026-08-07T04:04Z)

| Check | Antigravity | Claude Code (this run) |
|---|---|---|
| `get_fund_returns` invalid id | "P (returns empty)" — flagged the behavior but still passed it | **Fail** — this is exactly the silent-empty-success the AC forbids |
| `get_top_funds_by_returns` no params | "P... Default 12m window" | **Contradicted** — actually returns a clean error, no default window exists |
| `intraday_fund_returns` | "PASS... renamed tool confirmed working" | **Contradicted** — output is uniformly `0.0`, not sanity-checked by value |
| `calculate_drawdown` | "PASS... max drawdown negative, recovery non-negative" | Shape checks pass, but **date scoping is broken** — a check not in Antigravity's matrix columns |
| Both params (`period_months` + dates) | Not tested | Tested — found silent override (NEW-6) |
| Inverted-date error quality across tools | Not compared across tools | Tested — found 3-tool inconsistency (NEW-9) |

**Recommendation:** KS-1074 should be reopened. The existing Jira PASS was produced by testing that each tool *runs without crashing*, not that each tool's *output is correct* — several of the columns in Antigravity's matrix (e.g. "Invalid ID: P (returns empty)") describe defects while still recording a Pass. Suggest re-scoring against the plan's actual AC text rather than "did it respond."

---

# Part 3 — Cursor half (raw evidence)

# KS-1074 Cursor Result — Smoke-test the returns and performance tool group

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE / `user-conceptia-aloha` (native HTTP)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~04:45–06:01 UTC  
> **Status:** **FAIL**

---

## Verdict summary

| Tool | Happy path | Invalid / edge | Verdict | Notes |
|---|---|---|---|---|
| `get_fund_returns` | **P** — fund 500, 2024-01–12, 12 monthly rows | **F** invalid id → silent empty success; **P** inverted dates → Pydantic reject | **FAIL** (silent empty) | Best inverted-date validation in group |
| `get_top_funds_by_returns` | **P** — top_n=5, period_months=12 | **P** neither param → clear error; **F** both period+dates → dates silently discarded | **PASS with finding** | NEW-6 |
| `get_bottom_funds_by_returns` | **P** — bottom_n=5 same window | Disjoint vs top confirmed | **PASS** | Top `{648,434,659,26828,745}` vs bottom `{724,36540,30186,513,614}` |
| `calculate_annualized_returns` | **P** — fund 500 → 18.595273 | **P** neither period; Partial inverted → generic “no data” | **PASS with finding** | NEW-9 |
| `intraday_fund_returns` | **F** — 695 funds, all `real_return=0.0` (direct + indirect) | n/a | **FAIL** | NEW-7; renamed tool present but not functional |
| `calculate_drawdown` | Partial — shape OK; **F** max DD dates outside window | **P** invalid id; Partial inverted generic error | **FAIL** | NEW-8 (O2-class) |
| `equity_beta` | **P** — 663 betas, range ≈ −0.11…1.64 | Schema pattern rejects bad dates (not re-hit this run; schema verified) | **PASS** | Contrast vs zero-flood intraday |

**Pass rate:** 4/7 tools clean enough for Pass; **3/7 with confirmed defects** → below 80% bar → **FAIL**. Antigravity’s Jira 100% PASS is overturned (ignored for consolidation).

---

## Matrix (Cursor)

| Tool | Happy path | Invalid id | Wrong type | Empty/null | Inverted dates | Large result | Notes |
|---|---|---|---|---|---|---|---|
| `get_fund_returns` | P | **F** (success, 0 rows) | n/a | n/a | **P** (Pydantic) | P (12 rows) | Silent empty success |
| `get_top_funds_by_returns` | P | n/a | n/a | **P** (neither → error) | n/a | P (bounded top_n) | Both params → NEW-6 |
| `get_bottom_funds_by_returns` | P | n/a | n/a | n/a | n/a | P | Disjoint + ordered |
| `calculate_annualized_returns` | P | n/a | n/a | **P** (neither → error) | Partial (generic error) | P | NEW-9 |
| `intraday_fund_returns` | **F** | n/a | n/a | n/a | n/a | P size / **F** values | NEW-7 |
| `calculate_drawdown` | **F** (scope) | **P** | n/a | n/a | Partial | P | NEW-8 |
| `equity_beta` | P | n/a | n/a | n/a | n/a | Large but plausible | Working |

---

## Tests

### `get_fund_returns`
| Input | Result |
|---|---|
| `fund_ids=["500"]`, 2024-01-01…2024-12-31 | success, `row_count: 12`, all dates in 2024 — **P** |
| `fund_ids=["99999999"]`, same range | `status:"success"`, `row_count:0`, `returns:[]` — **F** silent empty |
| start `2024-12-31` > end `2024-01-01` | Pydantic: `start_date must be on or before end_date` — **P** |

### Top / bottom + period params
| Input | Result |
|---|---|
| No params on top | `Either period_months or both start_date and end_date must be provided` — **P** (contradicts Antigravity “default 12m”) |
| `period_months=12, top_n=5` | Window `2025-07-31…2026-07-31`; top: 648 (+106.5%) … — **P** |
| Same + explicit `start_date=2025-01-01, end_date=2025-12-31` | Still `2025-07-31…2026-07-31` — dates **silently ignored** — **NEW-6** |
| Bottom `period_months=12, top_n=5` | Worst 724 (−38.2%); **disjoint** from top set, worst-first — **P** |

### `calculate_annualized_returns`
| Input | Result |
|---|---|
| `fund_ids=["500"], period_months=12` | annualized **18.595273**, 12 months — **P** |
| `fund_ids=["500"]` only | clear period-required error — **P** |
| inverted dates | `No funds with valid return data…` — error but misleading — **NEW-9** |

### `intraday_fund_returns` (NEW-7)
| Input | Result |
|---|---|
| `run_mode=direct` | `total_funds: 695`, **695/695 `real_return=0.0`** — **F** |
| `run_mode=indirect` | same 695, **all 0.0** — **F** |

Evidence: `logs/KS-1074_intraday_direct.txt`, `logs/KS-1074_intraday_indirect.txt`. Rename from `fund_returns` confirmed in schema description; tool is **not** “working” by value.

### `calculate_drawdown` (NEW-8)
| Input | Result |
|---|---|
| fund 500, 2024-01-01…2025-07-31 | `total_periods: 19` (matches window); `max_drawdown: -0.5495` (negative OK); `months_to_recover: 32` (≥0 OK); but `max_drawdown_date: 2008-12-31`, `peak_before_drawdown: 2007-12-31` — **outside** requested range — **F** |
| fund `99999999` | `Fund 99999999 not found` — **P** |
| inverted dates | `No returns data found for the specified date range` — NEW-9 pattern |

### `equity_beta`
| Input | Result |
|---|---|
| `as_of_date=2026-07-31` | 663 betas, min≈−0.11, max≈1.64, not all-zero — **P** |

Evidence: `logs/KS-1074_equity_beta.txt`.

---

## Findings

| ID | Finding | Severity |
|---|---|---|
| Silent empty (`get_fund_returns` invalid id) | AC violation | **S2 High** |
| **NEW-7** | `intraday_fund_returns` always 0.0 | **S2 High** |
| **NEW-8** | Drawdown headline metrics ignore requested date window (O2-class) | **S2 High** |
| **NEW-6** | `period_months` silently overrides explicit dates | S3 Medium |
| **NEW-9** | Inverted-date errors inconsistent / misleading | S3 Medium |

---

## Recommendation

Mark KS-1074 **FAIL**. Do not accept Antigravity’s 100% PASS. Fix NEW-7, NEW-8, and silent-empty before retest; carry NEW-6/NEW-9 to AM-10 / AM-14.
