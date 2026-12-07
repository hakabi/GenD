# KS-1074 — Returns and performance tool group

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1074 2nd Test — Consolidated Report — Returns and performance tool group

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1074 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:23–17:25 UTC
> - `KS-1074 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:33–16:35 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — unchanged verdict, but the composition of the failure has improved

---

## Executive verdict

**FAIL**, as in cycle 1 — **4 of 7 tools clean**, below the 80% bar. Both clients reach the identical tool matrix with no divergence.

The failure is better than it was. Of the three bugs filed against this story, **one is properly fixed and one has had its worst property removed**. What has not moved is [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) — arguably the most dangerous defect still open in this group — and NEW-6, which after two cycles still has no ticket.

The group's arithmetic is sound. **Every value either client checked against an independent source agreed**, including cross-tool and cross-client.

---

## Tool matrix — both clients identical

| Tool | Happy | Invalid input | Params | Payload | **Verdict** |
|---|:--:|:--:|:--:|:--:|:--:|
| `get_fund_returns` | P | **P** — `unresolved_fund_ids` | n/a | P | **P** |
| `get_top_funds_by_returns` | P | n/a | **P** | P | **P\*** ENV-1 |
| `get_bottom_funds_by_returns` | P | n/a | **P** | P | **P\*** ENV-1 |
| `calculate_annualized_returns` | P | n/a | **F** NEW-6 | P | **F** |
| `intraday_fund_returns` | **F** | n/a | n/a | P | **F** — mitigated |
| `calculate_drawdown` | **F** [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | n/a | n/a | P | **F** |
| `equity_beta` | P — betas real | n/a | n/a | **F** unbounded | **F** |

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Each tool run on a happy path | P | P | P | **P** |
| AC2 | Each tool run with invalid input classes | P | P | P | **P** |
| AC3 | No tool returns a **silent empty success** | **F** | **P** | **P** | **P — FIXED** |
| AC4 | No unbounded payload that overflows the client | P | **F** | **F** | **F** — `equity_beta` |
| AC5 | Conditional `period_months` **or** both dates | Split | Split | Split | **Split** — neither **P**; both **F** (NEW-6) |
| AC6 | Top and bottom disjoint and correctly ordered | P | P | P | **P** |
| AC7 | `intraday_fund_returns` confirmed working | **F** | **F** | **F** | **F — materially improved** |
| AC8 | `calculate_drawdown` output sane | **F** | **F** | **F** | **F — unchanged** |
| AC9 | Results recorded in the matrix | P | P | P | **P** |
| AC10 | Pass rate ≥ 80% | **F** | **F** | **F** | **F** |

---

## 3. [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) — fixed

Cycle 1: `get_fund_returns(["99999999"])` returned `status: success`, `row_count: 0`, empty array, **no not-found signal**.

Both clients now observe:

```json
{"status": "success", "row_count": 0,
 "fund_ids_requested": ["99999999"],
 "fund_ids_with_data": [],
 "unresolved_fund_ids": ["99999999"],
 "returns": []}
```

The failure is no longer silent — a caller can distinguish *"no data in this window"* from *"this fund does not exist"*, which was the point of the criterion.

Both halves flag the same caveat: the envelope still reports `status: "success"` rather than an error. For a **bulk** tool that is defensible — a partial batch is a legitimate success — but whoever closes the ticket should confirm the fix meets its exact wording on `status`, not just its intent.

---

## 4. [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) — the dangerous property is gone

Cycle 1: ~695 funds each returning `real_return = 0.0` in both modes. The ticket's words: *"Worse than an error, because the response looks valid and an agent will report 0% as fact."*

Both clients, both modes, now:

```json
{"status": "success", "data": [], "total_funds": 0,
 "run_mode": "direct" | "indirect", "data_available": false}
```

No fabricated zeros. `data_available: false` is an explicit signal an empty array cannot be mistaken for a real 0% return.

**AC7 still fails** — the tool returns no data — but the severity has dropped sharply, from *silently wrong* to *honestly empty*. Whether an empty intraday feed is expected today is a question for the service owners; QA cannot tell from here whether this is correct or a continuing outage.

---

## 5. NEW-6 — unchanged, and now proven unambiguously

Cycle 1's evidence was ambiguous, because month-end normalisation and the `period_months` path give the same answer for a 12-month window. **Both clients ran the same wider-spread test:**

| Sent | Returned |
|---|---|
| `start_date: 2020-01-01`, `end_date: 2026-07-31`, `period_months: 3` | `start_date: "2026-05-30"`, `end_date: "2026-07-31"`, `months_analyzed: 3` |

**A request spanning 6.5 years was answered with 3 months.** The explicit dates are discarded with no warning field and no error.

Supplying **neither** is still handled correctly on both clients: `"Either period_months or both start_date and end_date must be provided"`.

Deferred S3 in cycle 1 with **no ticket**. Two cycles, still unfiled, now with unambiguous evidence.

---

## 6. [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) — unchanged, widened scope confirmed arithmetically by both clients

Request: `fund_id: 500`, `start_date: 2024-01-01`, `end_date: 2025-12-31`.

```json
"analysis_period": {"start_date": "2024-01-01", "end_date": "2025-12-31"},
"total_periods": 24,
"max_drawdown_analysis": {"max_drawdown_date": "2008-12-31",
                          "peak_before_drawdown": "2007-12-31"},
"down_months_analysis": {"number_down_months": 54,
                         "percentage_down_months": 0.14754098360655737}
```

**Both clients independently computed the same proof:** `54 / 0.14754098360655737 = 366`. The denominator is **366 months of full history**, not the 24 requested. Every statistic except `total_periods` is computed over the fund's entire record while the envelope advertises the requested window.

The ticket's warning holds: sign and non-negativity checks pass on all of this. Max drawdown is negative, recovery months positive, percentages in range. **Only an oracle comparison catches it** — can a 2008 date sit inside a 2024–2025 window? can 54 down months fit in 24 periods?

Also reproduces inside `fund_analyzer` ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §5), where the surrounding envelope makes it more misleading still.

---

## 7. AC4 — `equity_beta`, identical measurements from both clients

| Client | Measurement |
|---|---|
| Cursor | **665 funds · 72,365 bytes · 3,332 lines** |
| Claude | **665 funds · 72,365 characters · 3,331 lines** |

Byte-identical; the one-line difference is a trailing-newline counting artefact.

The **data is good** — Claude checked every beta value in the payload and all 665 are non-zero (1.013, 1.083, 0.757 …), so this is not another silent-zeros case. The problem is shape: `equity_beta` has **no required parameters and no `limit`**, so any call returns the entire fund universe, and on both clients the response had to be spooled rather than handled inline.

Cycle 1 passed AC4 for this group. On both clients this cycle, it does not. It belongs in the [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) unbounded-payload class.

---

## 8. Two improvements worth recording

**R1 is no longer silent.** Rule R1 — top/bottom silently exclude funds with any gap in the window — was flagged in [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) as having no test case and no disclosure. Both clients now observe:

```json
"total_funds_analyzed": 49, "total_funds_with_data": 70,
"required_complete_monthly_periods": 12,
"history_completeness": "all_month_ends_in_window_with_non_null_returns"
```

21 of 70 funds excluded — stated, with the reason. The exclusion still happens, but it is visible, which addresses the substance of R1's risk to [KS-1082](https://gendvn.atlassian.net/browse/KS-1082)'s cold-start prompt.

**Oracle checks, both clients:**

| Check | Result |
|---|---|
| `calculate_annualized_returns` 12-month, fund 500 → **18.676671%** | Compounding the 12 monthly nets from `get_fund_returns` ≈ 19%. **Consistent** |
| `get_fund_returns` 3 months vs `fund_analyzer.fund_returns` | **Identical to 10 decimal places**, two code paths |
| Top / bottom summary stats | `highest`, `lowest`, `average`, `median` identical in both responses |
| Ordering | Top 106.53 → 52.77 strictly descending; bottom −38.21 → −19.20 strictly ascending; **disjoint** |

---

## 9. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **KS-1096 / NEW-8** | Drawdown headline metrics over full history — 366-month denominator | **High** | Both | **Unchanged** |
| **NEW-6** | Explicit dates silently discarded when `period_months` is set | Medium | Both | **Unchanged, still no ticket** |
| **BETA-1** | `equity_beta` unbounded — 665 funds / 72,365 bytes, no `limit` | Medium | Both | **New** — [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) class |
| **ENV-1** | Success prose inside the top-level `error` field on a `status: success` response | Medium | Both | **New** — feeds [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) |
| **KS-1087** | Silent empty on invalid fund id | — | Both | **FIXED** |
| **KS-1089 / NEW-7** | Fabricated intraday zeros | was High | Both | **Mitigated** — tool still returns nothing |
| **R1 disclosure** | Gap exclusions now reported | — | Both | **Improvement** |

---

## 10. Recommendation

| Question | Answer |
|---|---|
| Does KS-1074 pass? | **No — FAIL**, 4 of 7 tools clean |
| Client divergence? | **None** |
| Close any bugs? | **[KS-1087](https://gendvn.atlassian.net/browse/KS-1087)** — confirm the `status` wording first |
| Re-scope | **[KS-1089](https://gendvn.atlassian.net/browse/KS-1089)** — the reported defect no longer occurs |

### Next steps

1. **Close [KS-1087](https://gendvn.atlassian.net/browse/KS-1087)** against §3 — dual-client evidence.
2. **Re-scope [KS-1089](https://gendvn.atlassian.net/browse/KS-1089)** to the remaining question: is an empty intraday feed expected? That needs an owner answer, not a QA verdict.
3. **[KS-1096](https://gendvn.atlassian.net/browse/KS-1096) stays open.** §6 gives the arithmetic proof, computed independently by both clients.
4. **File NEW-6.** Two cycles, no ticket, now unambiguous.
5. **File ENV-1** — a success string in the `error` field is a trap for any programmatic consumer.
6. **Add `equity_beta` to [KS-1093](https://gendvn.atlassian.net/browse/KS-1093)'s payload-cap scope.**

---

## 11. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1074 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1074 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1074 2nd Test Result.md` |
| `equity_beta` spool | Both clients — 72,365 bytes, 665 funds |
| KS-1096 inside `fund_analyzer` | `KS-1073 2nd Test Result.md` §5 |
| 1st cycle | `Aloha Server/Test Result/KS-1074 1st Test Result.md` · `logs/KS-1074_*.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1074 — read-only |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1074 2nd Test — Claude Result — Returns and performance tool group

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:33–16:35 UTC
> **Tools:** `get_fund_returns`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns`, `calculate_annualized_returns`, `intraday_fund_returns`, `calculate_drawdown`, `equity_beta`
> **Jira:** read-only this pass
> **Status:** **FAIL** — same verdict as cycle 1. [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) fixed and [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) materially improved, but [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) and NEW-6 are untouched

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Tool matrix

| Tool | Happy path | Invalid input | Param handling | Payload | Verdict |
|---|:--:|:--:|:--:|:--:|:--:|
| `get_fund_returns` | **P** | **P** — now signals unresolved ids | n/a | **P** | **P** |
| `get_top_funds_by_returns` | **P** | n/a | **P** — neither → clear error | **P** | **P** |
| `get_bottom_funds_by_returns` | **P** | n/a | **P** | **P** | **P** |
| `calculate_annualized_returns` | **P** | n/a | **F** — NEW-6 | **P** | **F** |
| `intraday_fund_returns` | **F** — no data in either mode | n/a | n/a | **P** | **F** |
| `calculate_drawdown` | **F** — [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | n/a | n/a | **P** | **F** |
| `equity_beta` | **P** — values correct | n/a | n/a | **F** — 72 KB, unbounded | **F** |

**4 of 7 tools clean. Pass rate below the 80% bar → story stays FAIL.**

---

## 2. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | Each tool run on a happy path | P | **P** — all seven exercised |
| AC2 | Each tool run with invalid input classes | P | **P** — error quality still uneven |
| AC3 | No tool returns a **silent empty success** | **F** | **P — FIXED** (§3) |
| AC4 | No tool returns an unbounded payload that overflows the client | P | **F** — `equity_beta`, §6 |
| AC5 | Conditional `period_months` **or** both dates: neither / both | Split P/F | **Split — unchanged.** Neither **P**; both **F** (NEW-6, §5) |
| AC6 | Top and bottom disjoint and correctly ordered | P | **P** |
| AC7 | `intraday_fund_returns` confirmed working | **F** | **F — but materially improved** (§4) |
| AC8 | `calculate_drawdown` output sane | **F** | **F — unchanged** (§7) |
| AC9 | Results recorded in the matrix | P | **P** |
| AC10 | Pass rate ≥ 80% | **F** | **F** |

---

## 3. [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) — fixed

Cycle 1: `get_fund_returns(fund_ids: ["99999999"])` returned `status: success`, `row_count: 0`, empty array, **no not-found signal**.

Now:

```json
{"status": "success", "row_count": 0,
 "fund_ids_requested": ["99999999"],
 "fund_ids_with_data": [],
 "unresolved_fund_ids": ["99999999"],
 "returns": []}
```

The `unresolved_fund_ids` field is new and names the id that could not be resolved, alongside `fund_ids_with_data`. The failure is no longer silent — a caller can distinguish "no data in this window" from "this fund does not exist", which was the whole point of the criterion.

The envelope still reports `status: "success"` rather than an error. For a bulk tool that is defensible — a partial batch where some ids resolve and others do not is a legitimate success — but whoever closes [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) should confirm the fix satisfies the ticket's exact wording, not just its intent.

**Happy path cross-checked:** `get_fund_returns(["500"], 2026-05-01 → 2026-07-31)` returned 3 rows whose values are **identical** to the `fund_returns` slice inside `fund_analyzer` for the same fund and months. Two independent code paths, same numbers.

---

## 4. [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) — the dangerous failure mode is gone

Cycle 1: ~695 funds each returning `real_return = 0.0` in **both** modes. The ticket's own words: *"Worse than an error, because the response looks valid and an agent will report 0% as fact."*

Now, both modes:

```json
{"status": "success", "data": [], "total_funds": 0,
 "run_mode": "direct", "as_of_date": "2026-08-22", "data_available": false}
```

```json
{"status": "success", "data": [], "total_funds": 0,
 "run_mode": "indirect", "as_of_date": "2026-08-22", "data_available": false}
```

The tool no longer fabricates zeros. `data_available: false` is an explicit signal, and an empty array cannot be mistaken for a real 0% return.

**But the tool still returns no data in either mode**, so AC7 — *"confirmed working"* — still fails. The severity has dropped sharply: from *silently wrong* to *honestly empty*. Whether the underlying intraday feed is expected to be populated is a question for the service owners; QA cannot tell from here whether an empty set is correct today or a continuing outage.

---

## 5. NEW-6 — unchanged, and now proven cleanly

Cycle 1 recorded that supplying **both** `period_months` and explicit dates silently discards the dates. Deferred S3, no ticket.

The original evidence was ambiguous because month-end normalisation and the `period_months` path produce the same answer for a 12-month window. A wider spread separates them:

| Sent | Returned |
|---|---|
| `start_date: 2020-01-01`, `end_date: 2026-07-31`, `period_months: 3` | `start_date: "2026-05-30"`, `end_date: "2026-07-31"`, `months_analyzed: 3` |

A request spanning **6.5 years** was answered with **3 months**. The explicit dates are discarded with no warning field and no error. Reproduced on `calculate_annualized_returns`; the same conditional pattern exists on `get_top_funds_by_returns` and `get_bottom_funds_by_returns`.

Supplying **neither** is still handled correctly: `"Either period_months or both start_date and end_date must be provided"`.

---

## 6. `equity_beta` — correct values, unbounded response

`equity_beta(as_of_date: "2026-07-31")` returned **665 funds / 72,365 characters / 3,331 lines**, which **exceeded this client's inline limit and had to be spooled to a file**.

The data itself is good — I checked every beta value in the payload and **all 665 are non-zero** (1.013, 1.083, 0.757 …), so this is not another silent-zeros case.

The problem is shape: `equity_beta` has **no required parameters and no `limit`**, so any call returns the entire fund universe. Cycle 1 passed AC4 on this group; on this client it does not pass. It belongs to the [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) unbounded-payload class along with the `get_data` and `get_cambridge_benchmarks` cases recorded in [KS-1071](https://gendvn.atlassian.net/browse/KS-1071)'s retest.

---

## 7. [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) — unchanged, widened scope confirmed

Request: `fund_id: 500`, `start_date: 2024-01-01`, `end_date: 2025-12-31`.

```json
"analysis_period": {"start_date": "2024-01-01", "end_date": "2025-12-31"},
"total_periods": 24,
"max_drawdown_analysis": {
  "max_drawdown": -0.5495006744775007,
  "max_drawdown_date": "2008-12-31",
  "peak_before_drawdown": "2007-12-31",
  "months_to_recover": 32},
"down_months_analysis": {
  "number_down_months": 54,
  "percentage_down_months": 0.14754098360655737}
```

The amended scope is confirmed arithmetically. `54 / 0.14754098360655737 = 366` — the denominator is **366 months of full history**, not the 24 requested. Every statistic except `total_periods` is computed over the fund's entire record while the envelope advertises the requested window.

The ticket's warning is worth repeating: sign and non-negativity checks pass on all of this. Max drawdown is negative, recovery months are positive, percentages are in range. Only an oracle comparison — is a 2008 date inside a 2024–2025 window? can 54 down months fit in 24 periods? — catches it.

This also reproduces **inside `fund_analyzer`**, where it is more misleading still; see [KS-1073](https://gendvn.atlassian.net/browse/KS-1073)'s retest §6.

---

## 8. New findings

| ID | Finding | Severity |
|---|---|---|
| **ENV-1** | `get_top_funds_by_returns` and `get_bottom_funds_by_returns` return a **success message inside the `error` field**: `"error": "Successfully retrieved top 5 funds by returns"` on a `status: success` response. Any client that treats presence-of-`error` as failure will misread a good call | **Medium** — feeds [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) |
| **BETA-1** | `equity_beta` returns all 665 funds with no `limit`; 72 KB exceeded this client's inline budget | Medium — [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) class |

### R1 is no longer silent — an improvement worth recording

Rule R1 (top/bottom silently exclude funds with any gap in the window) was flagged in [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) as having no test case and no disclosure. On 0.9.7 the response states it:

```json
"total_funds_analyzed": 49, "total_funds_with_data": 70,
"required_complete_monthly_periods": 12,
"history_completeness": "all_month_ends_in_window_with_non_null_returns"
```

21 of 70 funds were excluded, and the response says so and says why. The exclusion still happens — but it is now visible, which addresses the substance of R1's risk to [KS-1082](https://gendvn.atlassian.net/browse/KS-1082)'s cold-start prompt.

---

## 9. Oracle checks

Per the ticket's re-test guidance, shape assertions are not enough. Two independent value checks:

| Check | Result |
|---|---|
| `calculate_annualized_returns` 12-month for fund 500 → **18.677%** | Compounding the 12 monthly nets from `get_fund_returns` gives ≈19%. **Consistent** |
| `get_fund_returns` 3 months vs `fund_analyzer.fund_returns` same window | **Identical to 10 decimal places** across both code paths |
| Top/bottom summary stats | `highest_return`, `lowest_return`, `average_return`, `median_return` **identical** in both responses, as they must be |
| Top ordering | 106.53 → 83.54 → 81.02 → 55.73 → 52.77, strictly descending |
| Bottom ordering | −38.21 → −35.65 → −23.92 → −19.75 → −19.20, strictly ascending; **disjoint** from top |

---

## 10. Verdict

**FAIL**, unchanged — but the composition of the failure has shifted in a good direction.

Two of the three filed bugs on this story moved. [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) is fixed properly, with a named `unresolved_fund_ids` field rather than a status-code change. [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) went from the worst failure mode in the epic — 695 fabricated zeros an agent would repeat as fact — to an empty set with an explicit `data_available: false`. That is the right shape of fix even though the tool still yields nothing.

What has not moved is [KS-1096](https://gendvn.atlassian.net/browse/KS-1096), which is arguably the most dangerous defect still open in this group, and NEW-6, which still has no ticket after two cycles despite silently answering a 6.5-year request with three months of data.

The group's core arithmetic is sound. Every value I could check against an independent source agreed.

### Recommended next steps

1. **Close [KS-1087](https://gendvn.atlassian.net/browse/KS-1087)** against §3 — confirm the fix meets the ticket's wording on `status`.
2. **Downgrade and re-scope [KS-1089](https://gendvn.atlassian.net/browse/KS-1089)** — the reported defect no longer occurs. Ask the owners whether an empty intraday feed is expected.
3. **[KS-1096](https://gendvn.atlassian.net/browse/KS-1096) stays open.** §7 gives the arithmetic proof of the 366-month denominator.
4. **File NEW-6.** Two cycles, no ticket, and §5 now proves it unambiguously.
5. **File ENV-1** — a success string in the `error` field is a trap for any programmatic consumer.
6. Add `equity_beta` to the [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) payload-cap scope.

---

## 11. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1074 2nd Test Result.md` |
| `equity_beta` full capture | spooled tool-result file, 72 KB / 3,331 lines, 665 funds |
| 1st cycle | `Aloha Server/Test Result/KS-1074 1st Test Result.md` + `logs/KS-1074_*.txt` |
| Related retests | `KS-1073 2nd Test Result.md` §6 (KS-1096 inside `fund_analyzer`) |
| Jira | https://gendvn.atlassian.net/browse/KS-1074 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 3 — Cursor half (raw evidence)

# KS-1074 Cursor Result — Returns and performance tool group (2nd test)

> **Story:** [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) · **Draft ID:** AM-05 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:23–17:25 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Tools:** `get_fund_returns`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns`, `calculate_annualized_returns`, `intraday_fund_returns`, `calculate_drawdown`, `equity_beta`  
> **Jira:** no updates this pass  
> **Status:** **FAIL** — same story verdict as cycle 1; KS-1087 fixed, KS-1089 softened, KS-1096 + NEW-6 still fail

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary — tool matrix

| Tool | Happy path | Invalid input | Param handling | Payload | Verdict |
|---|:--:|:--:|:--:|:--:|:--:|
| `get_fund_returns` | **P** | **P** — `unresolved_fund_ids` | n/a | **P** | **P** |
| `get_top_funds_by_returns` | **P** | n/a | **P** neither → error | **P** | **P\*** ENV-1 |
| `get_bottom_funds_by_returns` | **P** | n/a | **P** | **P** | **P\*** ENV-1 |
| `calculate_annualized_returns` | **P** | n/a | **F** NEW-6 | **P** | **F** |
| `intraday_fund_returns` | **F** empty both modes | n/a | n/a | **P** | **F** (NEW-7 mitigated) |
| `calculate_drawdown` | **F** KS-1096 / NEW-8 | n/a | n/a | **P** | **F** |
| `equity_beta` | **P** non-zero betas | n/a | n/a | **F** unbounded | **F** |

**4 of 7 clean → pass rate &lt; 80% → story FAIL.**

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **723,350 s** ≈ 8.4 days |
| Fixture | fund **500**; windows through **2026-07-31** |
| Peer | Claude 2nd (`KS-1074 2nd Test Result.md`) — Cursor agrees |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd Cursor** |
|---|---|---|---|
| AC1 | Each tool happy path exercised | P | **P** |
| AC2 | Invalid input classes exercised | P | **P** |
| AC3 | No silent empty success | **F** | **P — FIXED** (KS-1087) |
| AC4 | No unbounded overflow payload | P | **F** — `equity_beta` **72,365 bytes** / 665 funds |
| AC5 | Conditional period_months **or** both dates | Split | **Split** — neither **P**; both **F** (NEW-6) |
| AC6 | Top/bottom disjoint + ordered | P | **P** |
| AC7 | `intraday_fund_returns` working | **F** | **F** — empty, but **no fabricated zeros** |
| AC8 | `calculate_drawdown` output sane | **F** | **F** — window ignored |
| AC9 | Results in matrix | P | **P** |
| AC10 | Pass rate ≥ 80% | **F** | **F** |

---

## Tests executed

| Test ID | Input | Expected | Actual | Result |
|---|---|---|---|---|
| T1 | `get_fund_returns(["500"], 2026-05-01→07-31)` | 3 monthly rows | 3 rows; nets match fund_analyzer slice | **P** |
| T2 | `get_fund_returns(["99999999"], …)` | Not silent empty | `row_count: 0`, **`unresolved_fund_ids: ["99999999"]`**, still `status: success` | **P** (KS-1087 intent) |
| T3 | `get_top_funds_by_returns(top_n=5, period_months=12)` | Ordered top 5 | 106.53→83.54→81.02→55.73→52.77; 49/70 analyzed; R1 disclosed | **P** |
| T4 | `get_bottom_funds_by_returns(…)` | Ordered bottom 5, disjoint | −38.21…−19.20; same summary stats as top; disjoint | **P** |
| T5 | top with neither period nor dates | Clear error | `Either period_months or both start_date and end_date must be provided` | **P** |
| T6 | annualized fund 500, `period_months=12` | Sensible ~19% | **18.676671%** | **P** |
| T7 | annualized neither | Error | Same either/or message | **P** |
| T8 | annualized **both** dates 2020-01-01→2026-07-31 **and** `period_months=3` | Prefer dates or warn | Window collapsed to **2026-05-30→07-31**, `months_analyzed: 3` — dates discarded silently | **F** (NEW-6) |
| T9 | `intraday_fund_returns(run_mode=direct)` | Working data **or** clear empty | `data: []`, `total_funds: 0`, **`data_available: false`** — **no zeros** | **F** AC7 / **P** vs NEW-7 zeros |
| T10 | `intraday_fund_returns(indirect)` | Same | Identical empty + `data_available: false` | **F** / mitigated |
| T11 | `calculate_drawdown(500, 2024-01-01→2025-12-31)` | Metrics inside window | Envelope 24 periods; **max DD 2008-12-31**; **54** down months; 54/0.14754 ≈ **366** months history | **F** (KS-1096 / NEW-8) |
| T12 | `equity_beta(as_of_date=2026-07-31)` | Bounded usable payload | **665** funds, **72,365 bytes**, **3,332 lines**; sample betas non-zero (1.013, 1.083, 0.757…) | **F** payload |

---

## Detail notes

### [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) — fixed

Invalid fund no longer silent-empty-only: `unresolved_fund_ids` names the miss. Envelope still `status: "success"` (bulk-tool style).

Happy-path nets for 500 (May–Jul 2026): `0.0145901553`, `0.0172510286`, `0.0609276696` — match `fund_analyzer` fund_returns slice.

### [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) / NEW-7 — zeros gone, still empty

Cycle 1: hundreds of `real_return = 0.0`. Now both modes return empty with `data_available: false`. AC7 still fails (not “working”); severity down from silently wrong to honestly empty.

### NEW-6 — dates discarded when `period_months` also set

`start_date=2020-01-01`, `end_date=2026-07-31`, `period_months=3` → answered with **3 months** ending 2026-07-31. No warning field.

### NEW-8 / [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) — drawdown window ignored

Requested 2024–2025; headline metrics use full history (2008 max DD; 54 down months vs 24 periods). Sign/range checks still pass — only oracle/window logic catches it. Also reproduces inside `fund_analyzer` (see KS-1073).

### BETA-1 / AC4 — unbounded `equity_beta`

No required params, no `limit`. Cursor spooled **72,365 bytes** (665 funds). Values look real (non-zero); shape is [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) class.

### ENV-1

Top/bottom put success prose in the top-level **`error`** field while `status: success` — trap for clients that treat presence-of-`error` as failure.

### R1 disclosure (improvement)

`total_funds_analyzed: 49`, `total_funds_with_data: 70`, `history_completeness: all_month_ends_in_window_with_non_null_returns` — gap exclusion is visible.

---

## Findings vs first cycle

| ID | Finding | Severity | vs 1st cycle |
|---|---|---|---|
| **KS-1087** | Silent empty on bad fund_id | — | **FIXED** |
| **KS-1089 / NEW-7** | Fabricated zero intraday returns | was High | **Mitigated** — empty + `data_available: false`; tool still non-working |
| **KS-1096 / NEW-8** | Drawdown ignores requested window | **High** | **Unchanged** |
| **NEW-6** | `period_months` silently wins over explicit dates | Medium | **Unchanged** — still unticketed |
| **BETA-1** | `equity_beta` unbounded 665× / 72 KB | Medium | **Fail AC4** on Cursor |
| **ENV-1** | Success message in `error` field | Medium | Confirmed |

---

## Recommendation

1. Close **KS-1087** against T2 evidence (confirm wording on `status`).  
2. Re-scope **KS-1089** — zeros gone; ask owners if empty intraday feed is expected.  
3. Keep **KS-1096** open; file **NEW-6** and **ENV-1**; add equity_beta to **KS-1093** payload scope.  
4. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path / note |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1074 2nd Test Result.md` |
| `equity_beta` spool | agent-tools **72,365 bytes** · **3,332 lines** · **665** `fund_id` rows |
| Claude peer | `KS-1074 2nd Test Result.md` |
| Related | `KS-1073 2nd Test Result.md` (KS-1096 inside analyzer) |
| 1st cycle | `KS-1074 1st Test Result.md` + Consolidated + `logs/KS-1074_*.txt` |

**Redaction:** no credentials. All calls read-only.
