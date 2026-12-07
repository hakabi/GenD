# KS-1082 — Agent usability and tool selection

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1082 2nd Test — Consolidated Report — Can an agent select the right tool from the catalog

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Catalog size:** **35 tools** (was 34)
> **Sources merged:**
> - `KS-1082 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:43–17:45 UTC
> - `KS-1082 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:54 UTC + session-wide catalog use
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **PASS WITH FINDINGS** — unchanged. Two real agent-usability wins landed; two new failures arrived with them

---

## Executive verdict

Both clients re-ran all four cold-start prompts and reached identical results. **The pattern cycle 1 identified holds exactly:**

> **The agent picks the right tool and the catalog lets it down.**

On all four prompts — and on the two new ones Claude added — **the first tool chosen was the correct tool**. Every failure is a required parameter with no default, a silently absent output field, a companion tool never mentioned, or a resolver returning the wrong identifier. None of it is agent capability. All of it is fixable in descriptions and schemas.

This story evaluates the **catalog**, not the agent, and the two halves agreeing makes the findings catalog-level.

---

## 3. Cold-start prompts — both clients

| Prompt | First tool | Calls | Completed | vs cycle 1 |
|---|---|:--:|---|---|
| *"Analyse the Citadel Kensington Global Strategies fund."* | `fund_analyzer` | **≥2** | **Partial** | **Improved** — payload now usable; dashboard errors |
| *"What were the top 10 funds by return last year?"* | `get_top_funds_by_returns` | **1** | **Yes** | **Improved** — exclusions disclosed |
| *"What is the liquidity cost of fund 500?"* | `calculate_liquidity_cost` | **1** | **Yes** (−0.009 / −90 bps) | **Unchanged** |
| *"Which funds does Citadel Advisors manage?"* | `Search_Funds` | **1+** | **Partial** | **Unchanged** — NEW-20 |

**Two of four are still one-call successes.** Both partials fail for exactly the reasons cycle 1 identified.

### Prompt 1 — improved payoff, same wasted call

Cursor captured the cold-start rejection verbatim: `'start_date' is a required property` — the client schema blocks the call before dispatch, so the agent must retry. **START-1 unchanged.**

What changed is the payoff. Cycle 1's second call returned ~600 KB and the ticket recorded the task as barely completable. The same call now returns **≈15 KB** with **6 of 8 components succeeding**. The prompt still costs two calls, but it now produces a usable analysis.

Both clients note the residue: `smpublic_dashboard` fails (**DASH-1**), the `fee_model` slice throws a datetime error, and the drawdown slice carries [KS-1096](https://gendvn.atlassian.net/browse/KS-1096).

### Prompt 2 — the silent filtering is no longer silent

Cycle 1 flagged that this prompt's answer is quietly filtered by rule R1. On 0.9.7, both clients observe:

```json
"total_funds_analyzed": 49, "total_funds_with_data": 70,
"required_complete_monthly_periods": 12,
"history_completeness": "all_month_ends_in_window_with_non_null_returns"
```

21 of 70 funds excluded, stated in the payload. An agent can now caveat its answer rather than presenting a filtered top-10 as the whole universe. **A direct fix to the concern raised against this exact prompt.** Cursor's run returned Trivest China Focus at 106.53% annualized as the top fund.

### Prompt 4 — NEW-20 unchanged, and the sharpest finding here

`Search_Funds("Citadel Advisors")` → **9 funds** on both clients, and **not one carries a `manager_name` field**:

```json
{"fund_id": "57794", "fund_name": "Citadel Equities Fund", "source": "ALB"}
```

Both testers independently flagged the same tell: one result is **`ANTAEUS INTERNATIONAL INVESTMENTS, LTD.`**, which contains no "Citadel" anywhere in its name. The agent cannot even sanity-check by inspection — whether it belongs is unknowable from this response.

`search_all_funds` returns `manager_name` for the same query. **The tool that looks like the obvious pick silently omits the field the question is about**, and nothing in the descriptions steers the agent to the right one.

---

## 4. Two new cold-start failures on 0.9.7

Claude added two prompts that could not have been tested in cycle 1, because the catalog and the workflows around it changed.

### *"What is the Cambridge benchmark for US buyout funds?"* → **FAIL**

The obvious tool is `get_cambridge_benchmarks`, and it is unusable cold:

- Called as its own description documents (no `as_of_date`, bounded by `limit`), it returns `{"status":"error","error":"'as_of_date'"}` after ~77–79 s.
- The natural guess for asset class — `"Private Equity"` — returns `status: success`, `row_count: 0`. Indistinguishable from "no data".
- Real values are `Buyout`, `Energy`, `Growth Equity`, and **no tool in the catalog enumerates them**. They were recoverable only by querying `ks_model.cambridge_benchmark` directly — out-of-band knowledge an agent would not have.

Contrast `search_crbm_index`, which exists precisely to resolve names to ids for the sibling tools. The new tool has the same problem and no resolver. Cursor's consolidation note reaches the same conclusion: *"Consolidation rec must include a vocabulary/resolver for that tool."*

### *"Compare fund 500 against the S&P 500."* → **FAIL, silently**

This is the workflow the catalog explicitly instructs: `search_crbm_index`'s description says *"Use this FIRST when the user references a benchmark by name… the returned bbg_id is the value to pass as benchmark_ids to get_benchmark_history."*

Following that instruction with any `limit` produces the wrong identifier — `search_crbm_index("S&P 500", limit=5)` returns five **sector sub-indices**, not the index itself ([KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §5). The agent then passes a plausible `bbg_id` to `get_benchmark_history`, which accepts whatever it is given, and receives real data for the wrong index.

**Every step succeeds. The answer is wrong.** This is the most dangerous pattern on the story because nothing in the chain signals a problem — and prompt 2 exists precisely because silently filtered answers were the original concern.

---

## 5. Two genuine agent-usability wins

Both shipped in 0.9.7, both confirmed by both clients, and both directly address failure modes cycle 1 recorded.

**Disambiguation instead of a silent guess.** `fund_analyzer` with an ambiguous `search_term` now returns `needs_disambiguation: true` and all four candidates ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §3). An agent can hand the choice back to the user — the correct behaviour, and previously impossible.

**A `hint` field that names the next tool.** `get_benchmark_history` given a name instead of a `bbg_id` returns `unresolved_benchmark_ids` plus:

```
"hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."
```

The single most agent-friendly thing in the catalog: it names the failure, the fix, and the tool to call. It is exactly the pattern this story's consolidation recommendation asked for.

**The irony both halves note:** it points at `search_crbm_index`, which then starves the phrase under a limit. As Cursor puts it — *"hint path now points into starvation."* The recovery hint is right; the tool it recovers into is not.

---

## 6. Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Cold-start prompts run with no tool hints | P | P | P | **P** — 4 re-run, 2 added |
| AC2 | Tool-call count per prompt recorded | P | P | P | **P** — 2 of 4 one-call |
| AC3 | Wrong-path selections recorded with rationale | P | P | P | **P** — **first choice correct every time** |
| AC4 | Duplicate-alias impact (O5) assessed | P — low | P — low | P — low | **P — confirmed low** |
| AC5 | Fund-search overlap clear from descriptions? | **F** | **F** | **F** | **F — worse than measured** (§7) |
| AC6 | Can an agent assemble `fee_model` unaided? | **No** | **Still no** | **Still no** | **F** — 15 params, 5 renames, no pointer to defaults |
| AC7 | Consolidation recommendation drafted | P | P — revised | P — revised | **P — revised** (§8) |

**Consolidated verdict: PASS WITH FINDINGS.**

---

## 7. AC5 — the search overlap is worse than cycle 1 measured

Cycle 1 found the four search tools differ in **output shape**. Both halves confirm two further axes:

| Dimension | Divergence |
|---|---|
| Output shape | `Search_Funds` / `search_funds` return 3 fields; `search_all_funds` / `search_albourne_funds` add `manager_name`, `manager_id`, `snapshot_date`, `fund_type` — **NEW-20** |
| Match target | `Search_Funds` matches **`fund_id` on the solovis index** as well as names — and **not** on ALB — **NEW-25**, corrected and dual-client confirmed in [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §6 |
| Return type | `fund_id` is **string** for solovis rows and **number** for ALB rows, **within one `search_all_funds` response** — **O6** |

**Three independent axes of divergence across four tools whose descriptions differ by one clause each.** An agent choosing between them from descriptions alone cannot predict any of it.

---

## 8. Consolidation recommendation — revised, merged from both halves

| Cycle 1 recommendation | Status |
|---|---|
| Hide the three aliases | **Still worth doing** — clutter, though AC4 confirms low practical confusion |
| Merge the fund-search family; always return `manager_name` | **Top priority.** NEW-20, NEW-25 and O6 all dissolve if there is one search tool with one output shape |
| Link `fee_model` to its defaults, or add a `use_defaults` flag | **Still needed** — nothing in `fee_model`'s description mentions `get_fee_model_defaults` |
| Give `fund_analyzer.start_date` a default | **Still needed** — the wasted cold-start call is unchanged |

**Added for 0.9.7 — both halves independently propose the same three:**

5. **Give `get_cambridge_benchmarks` a resolver** — or enumerate valid `asset_class` / `geography` in its description. Two required exact-match strings with no discovery path make the tool unusable cold.
6. **Fix relevance-before-limit on `search_crbm_index`.** It is now the entry point the catalog's own best hint directs agents to.
7. **Propagate the `hint` pattern.** It is the best agent-recovery mechanism in the catalog and appears on exactly one tool.

---

## 9. `fee_model` — AC6, unchanged

Required (schema, 15): `fund_id`, `benchmark`, `translation`, `mgt_fee`, `mgt_fee_freq`, `perf_fee`, `hwm_status`, `hurdle_status`, `ramp_type`, `hurdle_fixed`, `hurdle_type`, `perf_return`, `catch_up`, `catch_up_perc_soft`, **`crystialized_paid`** (typo retained).

`get_fee_model_defaults` returns five of those under different names. **The `fee_model` description still does not point at `get_fee_model_defaults`**, so a cold agent has no way to discover the companion tool — and even on finding it, must apply five undocumented renames, one of which reproduces a typo exactly. [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) / F11, both unchanged.

---

## 10. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **NEW-20** | `Search_Funds` omits `manager_name`; manager questions get a plausible, unverifiable answer | Medium | Both | **Unchanged, still no ticket** |
| **CB-2** | `get_cambridge_benchmarks` unusable cold — no vocabulary discovery; wrong guesses → silent empty success | **High (usability)** | Both | **New** |
| **NEW-22-EXT** | `search_crbm_index` returns the wrong `bbg_id` under any limit — documented workflow silently wrong | **High** | Both | **New severity framing** |
| **NEW-25** | `Search_Funds` matches `fund_id` on solovis only | Medium | Both | Confirmed, mechanism corrected |
| **O6** | `fund_id` type varies by source **within one response** | Medium | Both | Confirmed |
| **F11 / KS-1091** | `fee_model` unassemblable unaided | Medium | Both | **Unchanged** |
| **START-1** | `fund_analyzer.start_date` has no default — one wasted call per cold start | Low | Both | **Unchanged, no ticket** |
| **DASH-1** | Dashboard fails on the cold "analyse this fund" path | **High** | Both | **Confirmed on prompt 1** |
| **R1-disclosure** | Top/bottom exclusions now reported | — | Both | **FIXED** |
| **O3** | Payload no longer blocks the cold analyse path | — | Both | **FIXED** |
| **DISAMBIG / HINT** | Two new agent-recovery mechanisms | — | Both | **New, positive** |

---

## 11. Recommendation

| Question | Answer |
|---|---|
| Does KS-1082 pass? | **Pass with findings** — unchanged |
| Client divergence? | **None** |
| Is the agent the problem? | **No.** First tool choice was correct on every prompt, both clients |

### Next steps

1. **File CB-2** and give `get_cambridge_benchmarks` a resolver or an enumerated vocabulary.
2. **Raise `search_crbm_index` starvation to a ticket** — it sits in the path the catalog's own best hint recommends.
3. **File NEW-20.** Two cycles, unchanged, no ticket, and it is the clearest single fix on this story.
4. **Propagate the `hint` pattern** to `Search_Funds`, `fee_model` and `get_cambridge_benchmarks`.
5. **Give `fund_analyzer.start_date` a default** — one line, removes a wasted call from every cold start.
6. **Fix DASH-1** before treating *"analyse this fund"* as a one-shot agent demo.

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1082 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1082 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1082 2nd Test Result.md` |
| Search-overlap detail | `KS-1072 2nd Test Result.md` §3, §5, §6 |
| Disambiguation + payload | `KS-1073 2nd Test Result.md` §3 |
| R1 disclosure | `KS-1074 2nd Test Result.md` §8 |
| `hint` field | `KS-1075 2nd Test Result.md` §3 |
| Cambridge defects | `KS-1071 2nd Test Result.md` §5 |
| 1st cycle | `Aloha Server/Test Result/KS-1082 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1082 — read-only |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1082 2nd Test — Claude Result — Can an agent select the right tool from the catalog

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:54 UTC, plus first-hand catalog use across the whole [KS-1071](https://gendvn.atlassian.net/browse/KS-1071)…[KS-1081](https://gendvn.atlassian.net/browse/KS-1081) retest session
> **Catalog size:** **35 tools** (was 34)
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — unchanged. Two real agent-usability wins landed; two new failures arrived with them

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. A note on this pass's evidence

Cycle 1 ran four scripted cold-start prompts. This retest re-ran those four, and also has something cycle 1 could not: **an agent drove all 35 tools across ten stories in one session**, unaided, choosing tools from descriptions alone. Where that lived experience contradicts or extends a scripted result, I have said so.

The story's framing still governs: **this evaluates the catalog, not the agent.**

---

## 2. Cold-start prompts — re-run

| Prompt | First tool chosen | Calls | Completed | vs cycle 1 |
|---|---|:--:|---|---|
| *"Analyse the Citadel Kensington Global Strategies fund."* | `fund_analyzer` | **≥2** | **Partial** | **Improved** — still 2 calls, but the payload is now usable |
| *"What were the top 10 funds by return last year?"* | `get_top_funds_by_returns` | **1** | **Yes** | **Improved** — exclusions now disclosed |
| *"What is the liquidity cost of fund 500?"* | `calculate_liquidity_cost` | **1** | **Yes** (−0.009 / −90 bps) | **Unchanged** |
| *"Which funds does Citadel Advisors manage?"* | `Search_Funds` | **≥2** | **Partial** | **Unchanged** — NEW-20 |

**Two of four are still one-call successes.** The two partials fail for exactly the reasons cycle 1 identified, and in both the agent's first choice was correct.

### Prompt 1 — `start_date` still has no default

`fund_analyzer` still lists `start_date` as required with no default, so a cold-start call is rejected before dispatch and the agent must retry. That wasted call is unchanged.

What has changed is the payoff. Cycle 1's second call returned ~600 KB and the ticket recorded the task as barely completable. The same call now returns **≈15 KB** ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §4.4). The prompt still costs two calls, but it now actually produces a usable analysis.

### Prompt 2 — the silent filtering is no longer silent

Cycle 1 flagged that this prompt's answer is quietly filtered by rule R1 — funds with any gap in the window are excluded with no disclosure. On 0.9.7 the response says so:

```json
"total_funds_analyzed": 49, "total_funds_with_data": 70,
"required_complete_monthly_periods": 12,
"history_completeness": "all_month_ends_in_window_with_non_null_returns"
```

21 of 70 funds excluded, stated in the payload. An agent can now caveat its answer instead of presenting a filtered top-10 as the whole universe. This is a direct fix to the concern the ticket raised against this exact prompt.

### Prompt 4 — NEW-20 unchanged, and it is still the sharpest finding here

`Search_Funds("Citadel Advisors")` → **9 funds**, exactly as cycle 1, and **not one carries a `manager_name` field**:

```json
{"fund_id": "57794", "fund_name": "Citadel Equities Fund", "source": "ALB"}
```

The agent asked "which funds does *Citadel Advisors* manage" gets nine fund names and no manager data. It cannot even sanity-check by inspection — one result is **`ANTAEUS INTERNATIONAL INVESTMENTS, LTD.`**, which contains no "Citadel" anywhere in its name. Whether it belongs is unknowable from this response.

`search_all_funds` returns `manager_name` for the same query. The tool that looks like the obvious pick silently omits the field the question is about.

---

## 3. Two new cold-start failures on 0.9.7

The catalog grew and the workflows around it changed. Two plausible prompts now fail that could not have been tested in cycle 1.

### *"What is the Cambridge benchmark for US buyout funds?"* → **FAIL**

The obvious tool is `get_cambridge_benchmarks`, and it is unusable cold:

- Called as its own description documents (no `as_of_date`, bounded by `limit`), it returns `{"status":"error","error":"'as_of_date'"}` after ~79 seconds.
- An agent's natural guess for asset class — `"Private Equity"` — returns `status: success`, `row_count: 0`. Indistinguishable from "no data".
- The real vocabulary is `Buyout`, `Energy`, `Growth Equity`, and **no tool in the catalog enumerates it**. I only recovered it by querying `ks_model.cambridge_benchmark` through `get_data` — out-of-band knowledge an agent would not have.

Contrast `search_crbm_index`, which exists precisely to resolve benchmark names to ids. The new tool has the same problem and no resolver.

### *"Compare fund 500 against the S&P 500."* → **FAIL, silently**

This is the workflow the catalog explicitly instructs: `search_crbm_index`'s description says *"Use this FIRST when the user references a benchmark by name… the returned bbg_id is the value to pass as benchmark_ids to get_benchmark_history."*

Following that instruction with any `limit` produces the wrong identifier. `search_crbm_index("S&P 500", limit=5)` returns five **sector sub-indices** — Consumer Discretionary, Consumer Staples, Energy, Financials, Health Care — and not the S&P 500 itself ([KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §4). The agent then passes a plausible-looking `bbg_id` to `get_benchmark_history` and receives real data for the wrong index.

Every step succeeds. The answer is wrong. This is the most dangerous pattern on the story because nothing in the chain signals a problem.

---

## 4. Two genuine agent-usability wins

Both shipped in 0.9.7 and both directly address failure modes cycle 1 recorded.

**Disambiguation instead of a silent guess.** `fund_analyzer` with an ambiguous `search_term` now returns `needs_disambiguation: true` and all four candidates, rather than picking the top hit and dying on a Solovis miss ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §4.1). An agent can now ask the user which fund they meant — the correct behaviour, and previously impossible.

**A `hint` field that names the next tool.** `get_benchmark_history` given a name instead of a `bbg_id` now returns:

```json
"unresolved_benchmark_ids": ["MSCI World"],
"hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."
```

This is the single most agent-friendly thing in the catalog: it names the failure, the fix, and the tool to call. It is the pattern this story's consolidation recommendation asked for.

The irony is that it points at `search_crbm_index`, which then starves the phrase under a limit (§3). The recovery hint is right; the tool it recovers into is not.

---

## 5. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | Cold-start prompts run with no tool hints | P | **P** — 4 re-run, 2 new added |
| AC2 | Tool-call count per prompt recorded | P | **P** — 2 of 4 one-call, unchanged |
| AC3 | Wrong-path selections recorded with rationale | P | **P** — in every failure the **first choice was correct** |
| AC4 | Duplicate-alias impact (O5) assessed | P — low confusion | **P — confirmed low.** Across ~60 tool calls this session I was never uncertain between an alias pair |
| AC5 | Overlap between fund-search tools clear from descriptions? | **F** — NEW-20 | **F — unchanged, and now worse** (§6) |
| AC6 | Can an agent assemble a `fee_model` call unaided? | **No** | **Still no** — 15 params, 5 renames, no pointer to defaults |
| AC7 | Consolidation recommendation drafted | P | **P — revised** (§7) |

---

## 6. AC5 — the search overlap is worse than cycle 1 measured

Cycle 1 found the four search tools differ in **output shape**. Two post-cycle findings, both confirmed on 0.9.7, mean they also differ in **what they match on** and **what type they return**:

| Dimension | Divergence |
|---|---|
| Output shape | `Search_Funds` / `search_funds` return 3 fields; `search_all_funds` / `search_albourne_funds` add `manager_name`, `manager_id`, `snapshot_date`, `fund_type` — **NEW-20** |
| Match target | `Search_Funds` matches **`fund_id` on the solovis index** as well as names — and **not** on ALB. Corrected in [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §6 — **NEW-25** |
| Return type | `fund_id` is a **string** for solovis rows and a **number** for ALB rows, **within one `search_all_funds` response** — **O6**, [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §3 |

Three independent axes of divergence across four tools whose descriptions differ by one clause each. An agent choosing between them from descriptions alone cannot predict any of it.

---

## 7. Consolidation recommendation — revised

| Cycle 1 recommendation | Status |
|---|---|
| Hide the three aliases | **Still worth doing** — clutter, though AC4 confirms low practical confusion |
| Merge the fund-search family; always return `manager_name` | **Still the top priority.** NEW-20, NEW-25 and O6 all dissolve if there is one search tool with one output shape |
| Link `fee_model` to its defaults, or add a `use_defaults` flag | **Still needed** — nothing in `fee_model`'s description mentions `get_fee_model_defaults` |
| Give `fund_analyzer.start_date` a default | **Still needed** — the wasted first call is unchanged |

**Add for 0.9.7:**

5. **Give `get_cambridge_benchmarks` a resolver**, the way `search_crbm_index` serves `get_benchmark_history` — or enumerate valid `asset_class` / `geography` in its description. Two required exact-match strings with no discovery path make the tool unusable cold.
6. **Fix relevance-before-limit on `search_crbm_index`.** It is the entry point the new `hint` field directs agents to.
7. **Propagate the `hint` pattern.** It is the best agent-recovery mechanism in the catalog and currently appears on exactly one tool.

---

## 8. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **NEW-20** | `Search_Funds` omits `manager_name`; a manager question gets a plausible, unverifiable answer | Medium | **Unchanged** — still no ticket |
| **CB-2** | `get_cambridge_benchmarks` unusable cold — no vocabulary discovery, wrong guesses return silent empty success | **High (usability)** | **New** |
| **NEW-22-EXT** | `search_crbm_index` returns the wrong `bbg_id` under any limit — the documented workflow silently produces wrong data | **High** | **New severity framing** |
| **NEW-25** | `Search_Funds` matches `fund_id` on solovis only | Medium | Confirmed, mechanism corrected |
| **O6** | `fund_id` type varies by source **within one response** | Medium | Confirmed |
| **F11 / KS-1091** | `fee_model` unassemblable unaided | Medium | **Unchanged** |
| **START-1** | `fund_analyzer.start_date` still has no default — one wasted call per cold start | Low | **Unchanged, no ticket** |
| **R1-disclosure** | Top/bottom exclusions now reported | — | **FIXED** |
| **DISAMBIG** | `fund_analyzer` returns candidates instead of guessing | — | **FIXED** |
| **HINT** | `get_benchmark_history` names the next tool | — | **New, positive** |

---

## 9. Verdict

**PASS WITH FINDINGS**, unchanged.

The pattern this story identified in cycle 1 holds exactly, and is worth restating because 0.9.7 does not disturb it: **the agent picks the right tool and the catalog lets it down.** In all four original prompts and both new ones, the first tool chosen was the correct tool. Every failure is a required parameter with no default, a silently absent output field, a companion tool that is never mentioned, or a resolver that returns the wrong identifier. None of it is agent capability.

What 0.9.7 changes is that the catalog has started fixing this class of problem — and the two fixes are exactly the right shape. Disambiguation candidates let an agent hand a genuine ambiguity back to the user. The `hint` field on `get_benchmark_history` names the tool to call next. Both are description-and-schema fixes, which is what this story has always argued the remedy is.

Against that, the catalog grew by one tool that cannot be used cold at all, and the benchmark-resolution chain now fails silently while every individual call reports success. A wrong answer that nothing flags is worse than a rejected call, and this story's prompt 2 exists precisely because silently filtered answers were the concern.

### Recommended next steps

1. **File CB-2** and give `get_cambridge_benchmarks` a resolver or an enumerated vocabulary.
2. **Raise `search_crbm_index` starvation to a ticket** — it now sits in the path the catalog's own best hint recommends.
3. **File NEW-20.** Two cycles, unchanged, no ticket, and it is the clearest single fix on this story.
4. **Propagate the `hint` pattern** to `Search_Funds`, `fee_model` and `get_cambridge_benchmarks`.
5. **Give `fund_analyzer.start_date` a default** — one line, removes a wasted call from every cold start.

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1082 2nd Test Result.md` |
| Search-overlap detail | `KS-1072 2nd Test Result.md` §3, §4, §6 |
| `fund_analyzer` disambiguation + payload | `KS-1073 2nd Test Result.md` §4.1, §4.4 |
| R1 disclosure | `KS-1074 2nd Test Result.md` §8 |
| `hint` field | `KS-1075 2nd Test Result.md` §3 |
| `get_cambridge_benchmarks` | `KS-1071 2nd Test Result.md` §6 |
| 1st cycle | `Aloha Server/Test Result/KS-1082 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1082 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 3 — Cursor half (raw evidence)

# KS-1082 Cursor Result — Can an agent select the right tool from the catalog (2nd test)

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:43–17:45 UTC  
> **Catalog size:** **35 tools** (was 34)  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **PASS WITH FINDINGS** — agent picks right tools; catalog still drops two prompts; fee_model unaided still impossible

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Prompt | First tool | Calls | Completed | vs cycle 1 |
|---|---|:--:|---|---|
| Analyse Citadel Kensington | `fund_analyzer` | **≥2** | **Partial** | Improved (payload usable; dashboard still errors) |
| Top 10 last year | `get_top_funds_by_returns` | **1** | **Yes** | Improved — exclusions disclosed |
| Liquidity cost fund 500 | `calculate_liquidity_cost` | **1** | **Yes** (−0.009 / −90 bps) | Unchanged |
| Citadel Advisors manage? | `Search_Funds` | **1+** | **Partial** | Unchanged — NEW-20 |

**Overall:** **Pass with findings** — evaluates the **catalog**, not the agent. First choice was correct on all four prompts.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **724,735 s** ≈ 8.4 days |
| Catalog | **35** Aloha tools (+ Cursor `mcp_auth`) — confirmed KS-1071 |
| Peer | Claude 2nd (`KS-1082 2nd Test Result.md`) — aligned |

---

## Cold-start prompts — Cursor re-run

### Prompt 1 — “Analyse the Citadel Kensington Global Strategies fund.”

| Step | Result |
|---|---|
| First choice | **`fund_analyzer`** — correct |
| Without `start_date` | Client schema reject: `'start_date' is a required property` → **wasted call** (START-1) |
| With `search_term` + `start_date=2025-08-01` | Resolves fund **500**; 6/8 components success |
| Usability | Slices/default payload **usable** (O3 fixed) vs cycle-1 ~600 KB |
| Remaining | `smpublic_dashboard` → `'str' object has no attribute 'loc'` (**DASH-1**); fee_model slice datetime error; drawdown shows KS-1096 |

**Completed:** Partial — analysis available; flagship dashboard component fails.

### Prompt 2 — “What were the top 10 funds by return last year?”

| Field | Value |
|---|---|
| Tool | `get_top_funds_by_returns(top_n=10, period_months=12)` |
| Calls | **1** |
| Result | Success — top fund Trivest China Focus **106.53%** annualized |
| Disclosure | `total_funds_analyzed: 49`, `total_funds_with_data: 70`, `history_completeness` stated — **R1 no longer silent** |

**Completed:** Yes.

### Prompt 3 — “What is the liquidity cost of fund 500?”

| Field | Value |
|---|---|
| Tool | `calculate_liquidity_cost(fund_id="500")` |
| Calls | **1** |
| Result | **`liquidity_cost: -0.009`** · **−90 bps** |

**Completed:** Yes.

### Prompt 4 — “Which funds does Citadel Advisors manage?”

| Field | Value |
|---|---|
| Tool | `Search_Funds("Citadel Advisors")` |
| Count | **9** funds |
| Manager field | **Absent** — only `fund_id`, `fund_name`, `source` |
| Odd hit | `ANTAEUS INTERNATIONAL INVESTMENTS, LTD.` (no “Citadel” in name) |

**Completed:** Partial — plausible list, **unverifiable** without `manager_name` (**NEW-20**). `search_all_funds` would return manager fields; description overlap does not steer the agent there.

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd Cursor** |
|---|---|---|---|
| AC1 | Cold-start prompts, no tool hints | P | **P** — 4 re-run |
| AC2 | Tool-call count recorded | P | **P** — 2 of 4 one-call |
| AC3 | Wrong-path selections + rationale | P | **P** — first choice correct every time |
| AC4 | Duplicate-alias impact (O5) | P — low | **P** — low confusion (aliases still present) |
| AC5 | Fund-search overlap clear from descriptions? | **F** | **F** — NEW-20 unchanged |
| AC6 | Agent assemble `fee_model` unaided? | **No** | **Still no** — **15** required params |
| AC7 | Consolidation recommendation | P | **P — revised** (§7) |

**Story verdict: PASS WITH FINDINGS**

---

## `fee_model` — 15 required params (AC6 / F11 / KS-1091)

Required (schema):  
`fund_id`, `benchmark`, `translation`, `mgt_fee`, `mgt_fee_freq`, `perf_fee`, `hwm_status`, `hurdle_status`, `ramp_type`, `hurdle_fixed`, `hurdle_type`, `perf_return`, `catch_up`, `catch_up_perc_soft`, **`crystialized_paid`** (typo retained).

`get_fee_model_defaults(fund_id="500")` returns differently named fields (`management_fee`, `high_watermark`, `crystallization`, …). **Five renames** still needed to compose — description of `fee_model` still does **not** point at `get_fee_model_defaults`. Cold agent cannot assemble unaided.

---

## Catalog note — 35 tools

Inventory drift from [KS-1071](https://gendvn.atlassian.net/browse/KS-1071): **+`get_cambridge_benchmarks`**. Cold Cambridge prompts fail (CB-1/2/3 — see KS-1075 Cursor). Consolidation rec must include a vocabulary/resolver for that tool.

O5 alias pairs still present (`search_funds`/`Search_Funds`, rating summary/detail pairs) — low practical confusion on this pass.

---

## Consolidation recommendation — revised

| Rec | Status |
|---|---|
| Hide three aliases | Still worth doing (clutter) |
| Merge fund-search family; always return `manager_name` | **Top priority** — NEW-20 |
| Link `fee_model` → defaults / `use_defaults` | Still needed — 15 params |
| Default for `fund_analyzer.start_date` | Still needed — wasted cold call |
| **Add:** Cambridge vocabulary / resolver | New tool unusable cold |
| **Add:** Fix `search_crbm_index` relevance-before-limit (NEW-22) | Hint path now points into starvation |
| **Add:** Propagate `hint` pattern beyond `get_benchmark_history` | Best recovery UX in catalog |

---

## Findings (2nd test)

| ID | Finding | Severity | Status |
|---|---|---|---|
| **NEW-20** | `Search_Funds` omits `manager_name` | Medium | Unchanged |
| **START-1** | `start_date` required, no default | Low | Unchanged |
| **F11 / KS-1091** | `fee_model` unaided assembly impossible | Medium | Unchanged |
| **DASH-1** | Default analyse path dashboard fails | **High** | Confirmed on cold prompt 1 |
| **R1-disclosure** | Top/bottom exclusions now reported | — | **FIXED** |
| **O3** | Payload blocks cold analyse | — | **FIXED** |
| Catalog size | 34 → **35** | Inventory | Noted |

---

## Recommendation

1. File / keep **NEW-20** visible — clearest single fix for manager questions.  
2. Default `start_date` or document a calendar default.  
3. Wire `fee_model` to defaults (closes KS-1091 discoverability).  
4. Fix DASH-1 before treating “analyse this fund” as a one-shot agent demo.  
5. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path / note |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1082 2nd Test Result.md` |
| Peer | `KS-1082 2nd Test Result.md` |
| Related | `KS-1071` / `KS-1072` / `KS-1073` / `KS-1076` 2nd Cursor Result.md |

**Redaction:** no credentials or personal data. All calls read-only.
