# KS-1076 — Fee, IR and liquidity model tool group

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1076 2nd Test — Consolidated Report — Fee, IR and liquidity model tool group

> **Story:** [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) · **Draft ID:** AM-07 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1076 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:23–17:25 UTC
> - `KS-1076 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:42–16:43 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **PASS WITH FINDINGS** — unchanged verdict. All six tools functional; **the arithmetic is stable to six decimal places**; the usability defects are unchanged or worse

---

## Executive verdict

**PASS WITH FINDINGS**, as in cycle 1, with full two-client agreement.

All six tools work. Every value either client compared against cycle 1 is **identical** — `ir_model` net IR at 0.405494, liquidity cost at −0.009, fee defaults at 0.01 / 0.2. Across a build change and two weeks, this group's numbers have not moved.

The problems are usability, not correctness, and they are the same ones as before. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) is untouched. Two things moved backwards: the allowlist error this cycle held up as *the* reference example has been degraded, and the same tool now contradicts itself about how many columns exist.

---

## Tool matrix — both clients

| Tool | Happy path | Edge / defect | **Verdict** |
|---|---|---|:--:|
| `get_fee_model_defaults` | **P** — fund 500 | Does not compose into `fee_model` | P → [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) |
| `fee_model` | **P** — after manual remap | R5 `periods` inert; F11 15 params | Pass with finding |
| `ir_model` | **P** — net IR **0.405494** | — | **P** |
| `calculate_liquidity_cost` | **P** — **−0.009** (−90 bps) | omit `gate` → 1.0 | **P** |
| `get_liquidity_parameters` | **P** | — | **P** |
| `query_fund_manager` | **P** | Allowlist error **regressed**; DOC-1; NEW-14; NEW-23 | Pass with findings |

**6 of 6 functional → AC12 passes.**

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | `get_fee_model_defaults` returns defaults for fund 500 | P | P | P | **P** |
| AC2 | Defaults feed straight into `fee_model`? | Does not compose | **F** | **F** | **F — unchanged.** Exactly **5 of 15** names differ (§3) |
| AC3 | `fee_model` happy path with a complete valid set | P | P | P | **P** — after remap (§4) |
| AC4 | Missing required parameter → clear error | P | P | P | **P** — now enforced client-side by schema `required` |
| AC5 | `ir_model` happy path with explicit `fund_ids` | P | P | P | **P — identical value** |
| AC6 | `ir_model` omit `fund_ids` — record size | Uncapped | — | — | **Not re-run** — [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) class, see [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) |
| AC7 | `calculate_liquidity_cost` happy path plus invalid fund | P | P | P | **P — identical value** |
| AC8 | `get_liquidity_parameters` omit `fund_id` | Partial (NEW-19) | Scoped only | Not re-run | **Covered in [KS-1081](https://gendvn.atlassian.net/browse/KS-1081)** — 57 funds, ~28 KB |
| AC9 | `query_fund_manager` allowlist error quality | **P — "best error in the cycle"** | **F** | **F** | **F — REGRESSED** (§5) |
| AC10 | Documented 64-column / 1000-row caps | Partial, figure wrong | Partial | Partial | **Partial — now self-contradictory** (§6) |
| AC11 | Numeric parameters reject string input | Partial, single client | P | P | **P** — schema types enforced client-side |
| AC12 | Pass rate ≥ 80% | P | P | P | **P** — all six functional |

**Consolidated verdict: PASS WITH FINDINGS.**

---

## 3. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) — unfixed, and both clients agree on the exact count

`get_fee_model_defaults(fund_id: "500")` against `fee_model`'s 15 required parameters:

| `fee_model` requires | Defaults provides | Value | Composes? |
|---|---|---|:--:|
| `fund_id` · `benchmark` · `translation` | same names | `"500"` · `"SPTR Index.USD"` · `1.0` | ✓ |
| `mgt_fee` | **`management_fee`** | `0.01` | ✗ |
| `mgt_fee_freq` | **`management_fee_frequency`** | `1` | ✗ |
| `perf_fee` | **`performance_fee`** | `0.2` | ✗ |
| `hwm_status` | **`high_watermark`** | `1` | ✗ |
| `hurdle_status` · `ramp_type` · `hurdle_fixed` · `hurdle_type` · `perf_return` · `catch_up` · `catch_up_perc_soft` | same names | — | ✓ |
| `crystialized_paid` | **`crystallization`** | `1` | ✗ |

**5 of 15 differ** — precisely the count cycle 1 recorded, on the same five fields, confirmed independently by both clients. The `crystialized_paid` typo is still reproduced verbatim in the required-parameter list.

The defaults response also carries **12 fields `fee_model` does not accept** (`fund_name`, `asset_class`, `fixed_hurdle_percentage`, `hurdle_fixed_or_relative`, `benchmark_risk_category`, `fund_liquidity_type`, `fund_type`, `liquidity_frequency`, `lockup`, `investor_gate_pct`, `lockup_length_months`, `side_pocket_max`). An agent must rename five keys and discard twelve to get from one tool to the other.

---

## 4. `fee_model` works after a manual remap — identical results on both clients

```json
{"periods_analyzed": 3, "periods_available": 3, "periods_requested": "all_available",
 "gross_returns": [0.019086933297567832, 0.02233848853145326, 0.07646916684830773],
 "dates": ["2026-05-31","2026-06-30","2026-07-31"],
 "benchmark_meta": {"mode": "datalake_monthly", "benchmark_id_used": "SPTR Index.USD"}}
```

**Oracle check, both clients:** net returns for those months were `0.0145901553`, `0.0172510286`, `0.0609276696`. Gross comes back higher than net in all three, as a `net_to_gross` conversion must.

**R6 confirmed working** — `benchmark` accepted an id rather than a numeric constant and resolved it against the datalake.

**R5 confirmed still present** — `periods_requested: "all_available"` despite `periods` defaulting to 60. The parameter remains inert; `start_date`/`end_date` are the working control.

---

## 5. AC9 — the cycle's reference error has regressed

Cycle 1 singled this out: *"an invalid column returns a structured error that **lists every allowlisted column by name**. [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) holds this up as the template the rest of the catalog should follow."*

Both clients now observe:

```
Column 'not_a_real_column' is not allowlisted for query_fund_manager.
See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names).
```

The **column names are gone**, replaced by a pointer to `FUND_MANAGER_MCP_ALLOWED_COLUMNS` — a Python identifier in `datalake_api.py` — plus a count.

This is worse in the way that matters for an MCP consumer. An agent receiving the old error could retry immediately with a valid column. This one gives it nothing actionable: it has no access to the source constant, and "tool docs" means the description, which does not enumerate the columns either. A 31-item list is small enough to inline, and it *was* inlined two weeks ago.

The message is still well-structured, names the offending column, and leaks no raw DB error — so it is not a bad error. It is a **downgrade from the reference example**, and [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) can no longer cite it as the template.

---

## 6. AC10 — the tool now contradicts itself

| Source | Says |
|---|---|
| Tool description | *"Max 64 columns, 1000 rows"* |
| Live error message | *"(31 allowed names)"* |

Cycle 1 flagged that the criterion's 64 did not match the live 31. On 0.9.7 the **tool's own description contradicts its own error**. Whichever is right, one of them is wrong in shipped text.

Row cap not exercised here — `fund_ids: ["500"]` returns 1 row. Cap behaviour and the `truncated` flag belong to [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) / [KS-1092](https://gendvn.atlassian.net/browse/KS-1092).

---

## 7. Stability — three values unchanged across two weeks and a build

| Metric | Cycle 1 (0.9.5) | Cursor 2nd | Claude 2nd |
|---|---|---|---|
| `ir_model` net IR, fund 500 | 0.405494 | **0.405494** | **0.405494** |
| `calculate_liquidity_cost`, fund 500 | −0.009 (−90 bps) | **−0.009** | **−0.009** |
| `get_fee_model_defaults` mgmt / perf fee | 0.01 / 0.2 | **0.01 / 0.2** | **0.01 / 0.2** |

Worth stating plainly: **this group's numbers are not where the problems are.**

---

## 8. NEW-14 — confirmed concretely by Cursor

Cycle 1 carried NEW-14 forward as *"asset-class labelling mixes `asset_class_0` and `asset_class_1` under generic key names"*, deferred with no ticket. Cursor tested it directly on fund 500:

| Source | Label |
|---|---|
| `query_fund_manager` → `asset_class_0` | **Absolute Return** |
| `query_fund_manager` → `asset_class_1` | **Relative Value** |
| `get_fee_model_defaults` → `asset_class` | Relative Value |
| `get_liquidity_parameters` → `asset_class` | Relative Value |
| `calculate_liquidity_cost` → `asset_category` | **Absolute Return** |

Three different key names (`asset_class`, `asset_category`, `asset_class_0/1`) carrying **two different values** for one fund, with nothing in any response saying which underlying column it came from. A consumer joining across these tools has no way to know that `asset_class` and `asset_category` are different things.

---

## 9. R7 — the gate question, now testable and answered differently than documented

R7 records a documented contradiction: `calculate_liquidity_cost.gate` omitted defaults to `1.0` *"not read from Solovis"*, while `fund_analyzer.gate` omitted *"uses Solovis `investor_gate_pct`"*. Untested in cycle 1.

Fund 500 separates them, because Solovis carries a non-default value:

| Source | Gate |
|---|---|
| `get_fee_model_defaults` → `investor_gate_pct` | **0.0** |
| `calculate_liquidity_cost` (omitted) | **1.0** — as documented |
| `fund_analyzer` (omitted) | **1.0** — **not** as documented |

The two tools **agree**, so R7's predicted contradiction does not bite here. But `fund_analyzer` reaches 1.0 while its schema says it will use Solovis `investor_gate_pct`, which is `0.0`. Either the lookup is not happening, or `0.0` is being treated as absent and falling through to the `1.0` branch.

A related inconsistency appears in [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) §9: `get_liquidity_parameters` reports `gate: 1.0` for fund 500 while `get_fee_model_defaults` reports `investor_gate_pct: 0.0`. One of the two is substituting a default and presenting it as data.

---

## 10. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **KS-1091** | Defaults → `fee_model` needs 5 renames and 12 discards | Medium | Both | **Unfixed**, count exact |
| **ERR-REG-1** | Allowlist error no longer lists the 31 column names | **Medium (regression)** | Both | **New** |
| **DOC-1** | Description says 64 columns; its own error says 31 | Low | Both | **New** |
| **NEW-14** | Three key names, two values, no provenance | Low–Medium | Cursor | **Confirmed concretely** |
| **NEW-23** | `query_fund_manager` echoes generated SQL on success | Medium | Both | **Confirmed**, [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **R7-1 / GATE-1** | `fund_analyzer` gate does not match its documented source; tools disagree on fund 500's gate | Medium | Both | **New** |
| **R5** | `fee_model.periods` inert | Low | Both | **Confirmed** |
| **F11** | `fee_model` still requires 15 parameters | Medium | Both | **Unchanged** |
| R3 / R4 | `ir_model` mixed-sleeve rejection; `force_implementation: private` | — | — | **Still no test case** |

---

## 11. Recommendation

| Question | Answer |
|---|---|
| Does KS-1076 pass? | **Pass with findings** — unchanged |
| Client divergence? | **None** |
| Anything remediated? | **No** — and two things regressed |

### Next steps

1. **[KS-1091](https://gendvn.atlassian.net/browse/KS-1091) stays open.** Cheapest fix is aliasing the five input names on `fee_model`, not changing the defaults output.
2. **File ERR-REG-1** and restore the column list — 31 names is small enough to inline, and [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) depends on this as its reference.
3. **Fix DOC-1** — reconcile 64 vs 31 in the description.
4. **File R7-1 / GATE-1** — `fund_analyzer`'s gate does not match its documented source, and two tools disagree on the same fund.
5. **File NEW-14** — now backed by a concrete five-way comparison.
6. NEW-23 and F11 unchanged; R3/R4 still have no test case after two cycles.

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| Rules R3–R7 | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` §4 |
| Gate inconsistency | `KS-1081 2nd Test Result.md` §9 |
| Net-return oracle | `KS-1074 2nd Test Result.md` §8 |
| 1st cycle | `Aloha Server/Test Result/KS-1076 1st Test Result.md` · `logs/KS-1076_query_fund_manager_limit1000.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1076 — read-only |

**Redaction:** no credentials or personal data. All calls read-only; `extra_where` was not exercised.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1076 2nd Test — Claude Result — Fee, IR and liquidity model tool group

> **Story:** [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) · **Draft ID:** AM-07 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:42–16:43 UTC
> **Tools:** `fee_model`, `get_fee_model_defaults`, `ir_model`, `calculate_liquidity_cost`, `get_liquidity_parameters`, `query_fund_manager`
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — unchanged verdict. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) unfixed, NEW-23 confirmed, and the cycle's best error message has **regressed**

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | `get_fee_model_defaults` returns defaults for fund 500 | P | **P** |
| AC2 | Does `get_fee_model_defaults` output feed straight into `fee_model`? | Does not compose → [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | **F — unchanged.** Exactly **5 of 15** names still differ (§2) |
| AC3 | `fee_model` happy path with a complete valid set | P | **P** — works once remapped (§3) |
| AC4 | Missing required parameter → clear error naming it | P | **P** — now enforced client-side by schema `required` |
| AC5 | `ir_model` happy path with explicit `fund_ids` | P — net IR ≈ 0.405494 | **P — identical value** (§6) |
| AC6 | `ir_model` with `fund_ids` omitted — record size | Uncapped | **Not re-run** — [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) class, unchanged |
| AC7 | `calculate_liquidity_cost` happy path plus invalid fund | P — −0.009 | **P — identical value** |
| AC8 | `get_liquidity_parameters` with `fund_id` omitted | Partial, client-dependent (NEW-19) | **Not re-run** this pass |
| AC9 | `query_fund_manager` allowlist error quality | **P — "best error in the cycle"** | **F — REGRESSED** (§4) |
| AC10 | `query_fund_manager` documented 64-column / 1000-row caps | Partial, figure looks wrong | **Partial — mismatch now internally contradictory** (§5) |
| AC11 | Numeric parameters reject string input | Partial, single client | **P** — schema types enforced client-side |
| AC12 | Pass rate ≥ 80% | P | **P** — all six tools functional |

---

## 2. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) — unfixed, and the count is exact

`get_fee_model_defaults(fund_id: "500")` against `fee_model`'s 15 required parameters:

| `fee_model` requires | `get_fee_model_defaults` provides | Value | Composes? |
|---|---|---|:--:|
| `fund_id` | `fund_id` | `"500"` | ✓ |
| `benchmark` | `benchmark` | `"SPTR Index.USD"` | ✓ |
| `translation` | `translation` | `1.0` | ✓ |
| `mgt_fee` | **`management_fee`** | `0.01` | ✗ |
| `mgt_fee_freq` | **`management_fee_frequency`** | `1` | ✗ |
| `perf_fee` | **`performance_fee`** | `0.2` | ✗ |
| `hwm_status` | **`high_watermark`** | `1` | ✗ |
| `hurdle_status` | `hurdle_status` | `0` | ✓ |
| `ramp_type` | `ramp_type` | `1` | ✓ |
| `hurdle_fixed` | `hurdle_fixed` | `0` | ✓ |
| `hurdle_type` | `hurdle_type` | `0` | ✓ |
| `perf_return` | `perf_return` | `0.08` | ✓ |
| `catch_up` | `catch_up` | `0` | ✓ |
| `catch_up_perc_soft` | `catch_up_perc_soft` | `0.3` | ✓ |
| `crystialized_paid` | **`crystallization`** | `1` | ✗ |

**5 of 15 differ** — precisely the count cycle 1 recorded, on the same five fields. The `crystialized_paid` typo is still reproduced verbatim in the required-parameter list.

The defaults response also carries **12 fields `fee_model` does not accept** (`fund_name`, `asset_class`, `fixed_hurdle_percentage`, `hurdle_fixed_or_relative`, `benchmark_risk_category`, `fund_liquidity_type`, `fund_type`, `liquidity_frequency`, `lockup`, `investor_gate_pct`, `lockup_length_months`, `side_pocket_max`). An agent must both rename five keys and discard twelve to get from one tool to the other.

---

## 3. `fee_model` works — after a manual remap

Feeding the remapped 15 parameters plus a bounded date range succeeded:

```json
{"periods_analyzed": 3, "periods_available": 3, "periods_requested": "all_available",
 "gross_returns": [0.019086933297567832, 0.02233848853145326, 0.07646916684830773],
 "dates": ["2026-05-31","2026-06-30","2026-07-31"],
 "benchmark_meta": {"mode": "datalake_monthly", "benchmark_id_used": "SPTR Index.USD",
                    "mean_benchmark_return": 0.014158333333333334}}
```

**Oracle check:** net returns for those months were `0.0145901553`, `0.0172510286`, `0.0609276696` ([KS-1074](https://gendvn.atlassian.net/browse/KS-1074) §9). Gross comes back higher than net in all three months, as a `net_to_gross` conversion must. Directionally correct.

**R6 confirmed working** — `benchmark` accepted an id rather than a numeric constant and resolved it against the datalake (`mode: "datalake_monthly"`).

**R5 confirmed still present** — `periods_requested: "all_available"` despite `periods` defaulting to 60. The parameter remains inert. The date range *is* honoured (3 periods for a 3-month window), so `start_date`/`end_date` are the working control; `periods` is decorative.

---

## 4. AC9 — the cycle's best error has regressed

Cycle 1 singled this out: *"an invalid column returns a structured error that **lists every allowlisted column by name**. [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) holds this up as the template the rest of the catalog should follow."*

On 0.9.7:

```
"Column 'not_a_real_column' is not allowlisted for query_fund_manager.
 See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names)."
```

The column names are **gone**. What replaced them is a pointer to `FUND_MANAGER_MCP_ALLOWED_COLUMNS` — a Python identifier in `datalake_api.py` — and a count.

This is worse in the specific way that matters for an MCP consumer. An agent that receives the old error can retry immediately with a valid column. An agent that receives this one cannot: it has no access to the source constant, and "tool docs" means the description, which does not enumerate the columns either. A 31-item list is small enough to inline, and it was inlined two weeks ago.

The message is still well-structured, names the offending column, and does not leak a raw DB error — so it is not a bad error. It is a **downgrade from the reference example**, and [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) can no longer cite it as the template.

---

## 5. AC10 — the 64-column figure is now self-contradictory

| Source | Says |
|---|---|
| Tool description | *"Max 64 columns, 1000 rows"* |
| Live error message | *"(31 allowed names)"* |

Cycle 1 flagged that the criterion's 64 did not match the live 31. On 0.9.7 the **tool contradicts itself**: its own description advertises 64 while its own error reports 31. Whichever is right, one of them is wrong in shipped text.

Row cap not exercised here — `fund_ids: ["500"]` returns 1 row. The cap behaviour and the `truncated` flag belong to [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) / [KS-1092](https://gendvn.atlassian.net/browse/KS-1092).

---

## 6. Stability — three values unchanged across two weeks and a build

| Metric | Cycle 1 (0.9.5) | **2nd test (0.9.7)** |
|---|---|---|
| `ir_model` net IR, fund 500 | 0.405494 | **0.405494** |
| `calculate_liquidity_cost`, fund 500 | −0.009 (−90 bps) | **−0.009 (−90 bps)** |
| `get_fee_model_defaults` mgmt / perf fee | 0.01 / 0.2 | **0.01 / 0.2** |

The modelling arithmetic is stable across a build change. Worth stating plainly: this group's *numbers* are not where the problems are.

---

## 7. R7 — the gate contradiction, now testable and resolved differently than documented

R7 records that `calculate_liquidity_cost.gate` omitted defaults to `1.0` *"not read from Solovis"*, while `fund_analyzer.gate` omitted *"uses Solovis `investor_gate_pct`"* — same concept, opposite defaults, untested.

Fund 500 makes them separable, because Solovis has a non-default value:

| Source | Gate |
|---|---|
| `get_fee_model_defaults` → `investor_gate_pct` | **0.0** |
| `calculate_liquidity_cost` (gate omitted) | **1.0** — as documented |
| `fund_analyzer` (gate omitted) | **1.0** — **not** as documented |

The two tools **agree**, which is the good news, and the contradiction R7 predicted does not bite here. But `fund_analyzer` reaches 1.0 while its schema says it will use Solovis `investor_gate_pct`, which is `0.0`. Either the Solovis lookup is not happening, or `0.0` is being treated as absent and falling through to the `1.0` branch — the schema's *"if blank or non-numeric, 1.0"* clause, applied to a value that is neither.

Either way the documented behaviour is not the observed behaviour, and a gate of 1.0 versus 0.0 is not a rounding difference in a liquidity model.

---

## 8. NEW-23 — SQL echo confirmed

`query_fund_manager` still returns its generated SQL in the **success** payload:

```json
"sql": "SELECT fund_id, asset_class_0 FROM fund_manager WHERE fund_id IN ('500') LIMIT 2"
```

Unchanged on 0.9.7. Held in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100). Combined with the `extra_where` free-text predicate the tool accepts, this hands a caller both a query surface and confirmation of exactly how their input was interpolated.

---

## 9. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **KS-1091** | `get_fee_model_defaults` → `fee_model` still needs 5 renames and 12 discards | Medium | **Unfixed**, count exact |
| **ERR-REG-1** | `query_fund_manager` allowlist error no longer lists the 31 column names — points at a source-code constant instead | **Medium (regression)** | **New** — was the cycle's reference error |
| **DOC-1** | Tool description says "Max 64 columns"; its own error says 31 | Low | **New** — now self-contradictory |
| **R7-1** | `fund_analyzer` reports `gate: 1.0` where Solovis `investor_gate_pct` is `0.0`, contrary to its schema | Medium | **New** — R7 now tested |
| **NEW-23** | `query_fund_manager` echoes generated SQL in the success payload | Medium | **Confirmed**, [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **R5** | `fee_model.periods` still inert (`periods_requested: "all_available"`) | Low | **Confirmed** |
| **F11** | `fee_model` still requires 15 parameters | Medium | **Unchanged** |
| NEW-14 | Asset-class labelling mixes `asset_class_0`/`asset_class_1` | Low | Not re-examined |
| R3 / R4 | `ir_model` mixed-sleeve rejection and `force_implementation: private` | — | **Still no test case** |

---

## 10. Verdict

**PASS WITH FINDINGS**, unchanged. All six tools are functional and every value I could compare against cycle 1 is identical to six decimal places.

The problems here are the same ones as before, and they are about *usability rather than correctness*. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) is untouched: an agent handed `get_fee_model_defaults` output still cannot construct a `fee_model` call without knowing five undocumented renames, one of which is a typo it must reproduce exactly. F11's fifteen required parameters make that worse, not better.

Two things moved in the wrong direction. The `query_fund_manager` allowlist error — held up across the cycle as the standard everything else should meet — has had its column list replaced by a reference to a Python constant the caller cannot read. And the same tool's description now contradicts its own error about how many columns exist.

One thing got clearer: R7 is testable on fund 500 because Solovis carries `investor_gate_pct: 0.0` there, and neither tool uses it.

### Recommended next steps

1. **[KS-1091](https://gendvn.atlassian.net/browse/KS-1091) stays open.** The cheapest fix is aliasing the five names on `fee_model`'s input, not changing the defaults output.
2. **File ERR-REG-1.** Restore the column list; 31 names is small enough to inline, and [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) depends on this being the reference.
3. **File R7-1** — `fund_analyzer`'s gate does not match its documented source.
4. **Fix DOC-1** — reconcile 64 vs 31 in the description.
5. NEW-23 and F11 unchanged; R3/R4 still have no test case after two cycles.

---

## 11. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| Rules R3–R7 | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` §4 |
| `ir_model` / `liquidity_cost` cross-check | `KS-1073 2nd Test Result.md` §4 (via `fund_analyzer` default call) |
| Net-return oracle | `KS-1074 2nd Test Result.md` §9 |
| 1st cycle | `Aloha Server/Test Result/KS-1076 1st Test Result.md` + `logs/KS-1076_query_fund_manager_limit1000.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1076 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only; `extra_where` was not exercised.

---

# Part 3 — Cursor half (raw evidence)

# KS-1076 Cursor Result — Fee, IR and liquidity model tool group (2nd test)

> **Story:** [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) · **Draft ID:** AM-07 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:23–17:25 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **PASS WITH FINDINGS** — all six tools functional; KS-1091 unfixed; allowlist error regressed; NEW-14 confirmed

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Tool | Happy path | Edge / defect | Verdict |
|---|---|---|---|
| `get_fee_model_defaults` | **P** — fund 500 | Composes into `fee_model`? **No** (5 renames) | **Pass** → KS-1091 |
| `fee_model` | **P** — after remap | R5 `periods` inert | **Pass with finding** |
| `ir_model` | **P** — net IR **0.405494** | — | **Pass** |
| `calculate_liquidity_cost` | **P** — **−0.009** (−90 bps) | omit `gate` → 1.0 | **Pass** |
| `get_liquidity_parameters` | **P** — fund 500 | — | **Pass** |
| `query_fund_manager` | **P** — fund 500 row | Allowlist error **regressed**; NEW-14; SQL echo | **Pass with findings** |

**Overall:** **PASS WITH FINDINGS** — arithmetic stable vs 0.9.5; usability defects unchanged or worse.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime ~723k s |
| Prior Cursor (0.9.5) | `KS-1076 1st Test Result.md` |
| Claude 2nd | `KS-1076 2nd Test Result.md` — PASS WITH FINDINGS (aligned) |

---

## Acceptance criteria — 2nd test

| # | Criterion | Result |
|---|---|---|
| AC1 | `get_fee_model_defaults` fund 500 | **P** |
| AC2 | Defaults compose into `fee_model` | **F** — KS-1091; **5 of 15** names differ |
| AC3 | `fee_model` happy after remap | **P** |
| AC4 | Missing required → clear error | **P** — schema `required` (15 params) |
| AC5 | `ir_model` with `fund_ids` | **P** — identical 0.405494 |
| AC7 | `calculate_liquidity_cost` happy | **P** — identical −0.009 |
| AC8 | `get_liquidity_parameters` | **P** (scoped to fund 500) |
| AC9 | Allowlist error quality | **F — REGRESSED** (§T6) |
| AC10 | 64-col / 1000-row docs | **Partial** — desc says 64; error says **31** |
| AC12 | Pass rate ≥ 80% | **P** — all six functional |

---

## Tests executed

### T1 — `get_fee_model_defaults(fund_id="500")`
Live `fee_parameters`: `management_fee: 0.01`, `management_fee_frequency: 1`, `performance_fee: 0.2`, `high_watermark: 1`, `crystallization: 1`, `benchmark: "SPTR Index.USD"`, `translation: 1.0`, `investor_gate_pct: 0.0`, `asset_class: "Relative Value"`, `lockup_length_months: 24`. Plus fields `fee_model` does not accept (`fund_name`, `asset_class`, liquidity fields, etc.). **Pass** (retrieval).

### T2 — compose / remap (NEW-12/13 · KS-1091)

| `fee_model` requires | Defaults key | Composes? |
|---|---|:--:|
| `mgt_fee` | `management_fee` | ✗ |
| `mgt_fee_freq` | `management_fee_frequency` | ✗ |
| `perf_fee` | `performance_fee` | ✗ |
| `hwm_status` | `high_watermark` | ✗ |
| `crystialized_paid` | `crystallization` | ✗ |

**5 of 15** still differ; typo `crystialized_paid` still required. **KS-1091 unfixed.**

### T3 — `fee_model` remapped happy
Remapped 15 params + `start_date=2026-05-01`, `end_date=2026-07-31` →

```json
{"periods_analyzed": 3, "periods_available": 3, "periods_requested": "all_available",
 "gross_returns": [0.019086933297567832, 0.02233848853145326, 0.07646916684830773],
 "dates": ["2026-05-31","2026-06-30","2026-07-31"],
 "benchmark_meta": {"mode": "datalake_monthly", "benchmark_id_used": "SPTR Index.USD"}}
```

Gross > net oracle for all three months. R6 ok (datalake id). R5 inert (`periods_requested: "all_available"`). **Pass.**

### T4 — `ir_model(fund_ids=["500"])`
`net_ir: **0.405494**` — identical to cycle 1 / Claude 2nd. **Pass.**

### T5 — `calculate_liquidity_cost` + `get_liquidity_parameters`
- Cost: **−0.009** (−90 bps); omit `gate` → **1.0**. `asset_category`: **Absolute Return**.
- Params: `lockup_months: 24`, `redemption_freq_months_numeric: 24.0`, `asset_class` / `asset_category`: **Relative Value**. **Pass.**

### T6 — `query_fund_manager` allowlist (AC9 regression)
`fields=["not_a_real_column"]` →

```
Column 'not_a_real_column' is not allowlisted for query_fund_manager.
 See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names).
```

Column names **no longer listed**. **ERR-REG-1.** Description still “Max 64 columns”; error says **31** (**DOC-1**).

### T7 — NEW-14 asset_class labeling (fund 500)
`fields=["fund_id","asset_class_0","asset_class_1"]`, `fund_ids=["500"]` →

| Source | Label |
|---|---|
| `asset_class_0` | **Absolute Return** |
| `asset_class_1` | **Relative Value** |
| `get_fee_model_defaults` → `asset_class` | Relative Value |
| `calculate_liquidity_cost` → `asset_category` | Absolute Return |
| `get_liquidity_parameters` → `asset_class` | Relative Value |

SQL echoed (**NEW-23**):  
`SELECT fund_id, asset_class_0, asset_class_1 FROM fund_manager WHERE fund_id IN ('500') LIMIT 2`.

---

## Stability vs cycle 1 (0.9.5)

| Metric | Cycle 1 | Cursor 2nd (0.9.7) |
|---|---|---|
| `ir_model` net IR | 0.405494 | **0.405494** |
| Liquidity cost | −0.009 | **−0.009** |
| Defaults mgmt / perf | 0.01 / 0.2 | **0.01 / 0.2** |

---

## Findings (2nd test)

| ID | Finding | Severity | Status |
|---|---|---|---|
| **KS-1091** | Defaults → `fee_model` needs 5 renames (+ discard extras) | Medium | **Unfixed** |
| **ERR-REG-1** | Allowlist error no longer lists the 31 columns | Medium (regression) | Confirmed |
| **DOC-1** | Desc “64 columns” vs error “31” | Low | Confirmed |
| **NEW-14** | `asset_class_0` / `_1` vs fee/liq labels disagree | Low | Confirmed |
| **NEW-23** | Success payload echoes SQL | Medium | Confirmed |
| **R5 / F11** | `periods` inert; 15 required params | Low / Medium | Unchanged |

---

## Recommendation

- Keep story **PASS WITH FINDINGS**.  
- Leave **KS-1091** open (alias five input names on `fee_model` is cheapest).  
- Restore allowlist column list in error (ERR-REG-1); reconcile 64 vs 31 (DOC-1).  
- No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| Claude 2nd | `Aloha Server/Test Result/2nd Test/KS-1076 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1076 1st Test Result.md` |
