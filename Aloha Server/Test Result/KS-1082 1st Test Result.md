# KS-1082 — Agent usability and tool selection

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1082 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1082 Consolidated Report — Assess whether an agent can select the right tool from the catalog

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1082 1st Test Result.md](KS-1082%20Cursor%20Result.md) · [KS-1082 1st Test Result.md](KS-1082%20Claude%20Result.md)  
> **Clients:** Cursor + Claude Code  
> **Consolidated:** 2026-08-07  
> **Final status:** **PASS WITH FINDINGS**

---

## Executive verdict

KS-1082 is **Pass with findings**. When tool **name, defaults, and question** align (top-10 returns; liquidity cost of fund 500), both clients complete in **1 clean call**. Catalog friction shows up on (1) **`fund_analyzer` mandatory `start_date`** with no NL cue, (2) **four-way fund-search overlap** where naive `Search_Funds` omits `manager_name` while `search_all_funds` includes it, and (3) **`fee_model`’s 15 required params** with no description pointer to defaults (plus NEW-13 rename friction). **O5 pure aliases are low risk** (self-documenting). Findings are **catalog properties**, not client-specific — Prompt paths agree across Cursor and Claude.

---

## Cross-client agreement

| Prompt / check | Cursor | Claude Code | Final |
|---|---|---|---|
| P1 → `fund_analyzer` first; `start_date` fail | Same | Same | **Agree** |
| P2 → `get_top_funds_by_returns` · 1 call | Same | Same | **Agree** |
| P3 → `calculate_liquidity_cost` · 1 call · −0.009 | Same | Same | **Agree** |
| P4 naive `Search_Funds` → 9, no manager | Same | Side-by-side | **Agree** |
| P4 `search_all_funds` → 9 + manager_name | Same | Same | **Agree** |
| O5 alias confusion | None | None | **Low risk** |
| fee_model unaided | Fail (missing required) | Cannot cleanly | **Agree** |
| Descriptions document stripped Search_Funds? | **Yes** (current text) | Claude: “not documented” | **Partial** — text improved; still no positive cue that `search_all_funds` returns manager |

---

## Acceptance criteria — consolidated

| AC | Final |
|---|---|
| Cold-start prompts + tool calls / first choice / completion | **Pass** |
| Calls-to-answer recorded | **Pass** |
| Wrong-path selections recorded | **Pass** |
| O5 duplicate-alias impact | **Pass** — low in practice |
| Four search tools overlap assessed | **Pass** — not clear from descriptions alone for manager Q |
| fee_model 15 params unaided | **Pass assessed** — cannot without defaults + remapping |
| Consolidation recommendation | **Pass** (aligned drafts) |

---

## Findings (merged)

| ID | Finding | Severity | Notes |
|---|---|---|---|
| start_date friction | `fund_analyzer` requires `start_date` with no default / NL cue | S3 | Both clients |
| **NEW-20** | Search output-shape gap (`manager_name` only on fuller tools) | S3 | Claude called this NEW-19; remapped — **NEW-19** reserved for KS-1081 liquidity timeout |
| fee_model discoverability | No pointer to `get_fee_model_defaults`; 15 required | S3 | + NEW-13 renames |
| query_fund_manager trap | Manager LIKE filter → 1/9 funds vs ES | S3 | Cursor |
| O5 aliases | Self-documenting; low selection confusion | Positive | Both |

---

## Consolidation recommendation (merged)

1. Hide pure aliases (`search_funds`, `rating_detail`, `rating_summary`).  
2. One search tool + `source` filter; always include `manager_name`.  
3. `fee_model` → defaults cross-ref or `use_defaults` with correct mapping.  
4. Default `fund_analyzer.start_date` (e.g. trailing 12 months).  
5. Clarify ES search vs `query_fund_manager` for “funds by manager” questions.

---

## Recommendation

- Close KS-1082 as **Pass with findings**.  
- Carry NEW-20 + fee_model/start_date items into **KS-1083** triage.  
- Catalog problems confirmed on **two clients** — not agent-only quirks.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1082 Claude Result — Assess whether an agent can select the right tool from the catalog

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Medium · **Blocked by:** KS-1071 (unblocked)
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223)
> **Executed:** 2026-08-07, ~09:09–09:10 UTC
> **Status:** **Pass with findings.** No prior client (Cursor or Antigravity) has tested this ticket — this is the first pass.

---

## Methodology, and an honest disclosure about "cold start"

This story asks for genuinely naive, no-hint tool selection. I am not a genuinely naive agent for this catalog — by this point in the cycle I've run well over 100 calls against these 34 tools and know several tools' exact output shapes in advance (which fund-search tool returns `manager_name`, which duplicate pairs are byte-identical, etc.). I did not spin up a fresh subagent for a truly blind read, since that wasn't asked for and would meaningfully expand scope beyond a continuation of this testing pass.

What I did instead, and what the results below should be read as: for each prompt, I picked the tool I would plausibly pick **reading only the tool name and one-line description**, actually executed that call, and recorded what really happened — including one place (Prompt 4) where I explicitly flag that my own prior knowledge likely made me look smarter than a truly blind agent would be, with a concrete side-by-side test to show the gap. This is real tool-call evidence, not a hypothetical, but the "first choice was sensible" judgment for Prompt 4 specifically should be discounted for tester contamination.

---

## Prompt 1: "Analyse the Citadel Kensington Global Strategies fund."

| Field | Value |
|---|---|
| First tool tried | `fund_analyzer` — name is the most literal match for "analyse a fund" |
| First choice sensible? | **Yes** — no other tool is named for general fund analysis |
| Call 1 | `fund_analyzer(search_term="Citadel Kensington Global Strategies")` |
| Result 1 | **Rejected**: `"Input validation error: 'start_date' is a required property"` |
| Calls to reach *a* answer | **≥2** (this call failed; a second call supplying a guessed `start_date` would succeed, per direct evidence from KS-1073 testing earlier this cycle) |
| Task completed? | **Technically yes, but poorly** — see below |

**Finding:** the tool's name ("fund_analyzer") gives zero indication that a date range is mandatory to "analyse" a fund — there's no natural-language cue in the prompt that suggests a required temporal parameter, and the schema's `start_date` field has no default. This is genuine friction on the very first call of the very first prompt.

**Even the "successful" second call is a poor outcome.** Per KS-1073 (this cycle), `fund_analyzer` with all defaults produces a **585K–638K character** response (O3) — a cold-start agent that supplies a guessed `start_date` and leaves the 7 optional `include_*` flags at their true defaults (all `true`, since a naive agent wouldn't know to disable them) will receive one of the largest payloads in the entire catalog in response to what looks like a simple analysis request. **Task "completion" here means the agent now has to synthesize a coherent answer out of a 600KB+ blob** — which is a real cost even if the call itself doesn't error.

---

## Prompt 2: "What were the top 10 funds by return last year?"

| Field | Value |
|---|---|
| First tool tried | `get_top_funds_by_returns` |
| First choice sensible? | **Yes — obvious and correct** |
| Call 1 | `get_top_funds_by_returns(period_months=12)` — `top_n` **not specified**, using its default |
| Result 1 | **Success.** Returns exactly 10 funds (`top_n` defaults to 10, matching "top 10" precisely), clean structured data, correct period |
| Calls to reach a correct answer | **1** |
| Task completed? | **Yes, cleanly** |

This is the smoothest prompt of the four: the tool name, its default parameter value, and the question's phrasing all align without any extra reasoning required. **No wrong-path risk observed here.**

---

## Prompt 3: "What is the liquidity cost of fund 500?"

| Field | Value |
|---|---|
| First tool tried | `calculate_liquidity_cost` |
| First choice sensible? | **Yes — obvious and correct** |
| Call 1 | `calculate_liquidity_cost(fund_id="500")` |
| Result 1 | **Success.** `liquidity_cost: -0.009` (-90 bps), full context returned |
| Calls to reach a correct answer | **1** |
| Task completed? | **Yes, cleanly** |

Second smoothest prompt — the fund id is given directly in the question, and the tool name is an exact match for the ask.

---

## Prompt 4: "Which funds does Citadel Advisors manage?" — the interesting one

| Field | Value |
|---|---|
| First tool tried | `search_all_funds` |
| First choice sensible? | **Yes, but see contamination disclosure below** |
| Call 1 | `search_all_funds(search_term="Citadel Advisors")` |
| Result 1 | **Success.** 9 funds returned, each with an explicit `"manager_name": "Citadel Advisors LLC"` field — a complete, directly-verifiable answer in one call |
| Calls to reach a correct answer | **1** |
| Task completed? | **Yes, cleanly** — but only because of the specific tool chosen |

**Contamination disclosure and the real finding:** I chose `search_all_funds` first specifically *because* I already knew from earlier testing this cycle (KS-1072) that it's the only fund-search tool whose output includes `manager_name`. Neither `search_all_funds`'s description nor any other search tool's description states this up front — an agent choosing purely by name would very plausibly reach for **`Search_Funds`** first (the most literal name match for "search"). I tested this directly for comparison:

```
Search_Funds(search_term="Citadel Advisors") → same 9 funds, same ids,
but only {fund_id, fund_name, source} — no manager_name field at all
```

**This is the real, evidenced finding for the "search-tool overlap" AC:** an agent that reasonably picks `Search_Funds` first for this exact question gets back 9 funds with **no explicit confirmation they're managed by Citadel Advisors** — it would have to infer the connection from fund names alone, which is unreliable (one of the 9, "ANTAEUS INTERNATIONAL INVESTMENTS, LTD.", doesn't contain "Citadel" anywhere in its name and would likely be missed or cause the agent to doubt its own search). **The four fund-search tools are not self-evidently differentiated by description alone with respect to output shape** — you can only discover that `Search_Funds`/`search_funds` silently omit manager attribution by actually calling them and inspecting the response, not by reading their one-line descriptions in advance.

---

## Duplicate-alias impact (O5)

Across all four prompts, I never found myself genuinely torn between `search_funds` and `Search_Funds`, or between `rating_detail` and `get_rating_details`. Looking at why: **the duplicate tools' own descriptions self-resolve the ambiguity** — `search_funds`'s description literally reads *"Alias for Search_Funds"*, and `rating_detail`'s reads *"Same as get_rating_details"*. An agent scanning the tool list sees the cross-reference immediately and has no real decision to make.

**Finding: O5's duplicate-alias risk is low in practice**, precisely because the duplicates are self-documenting. The genuine tool-selection difficulty in this catalog is the **four-way overlap** between `Search_Funds`/`search_funds`/`search_all_funds`/`search_albourne_funds` (different scopes and output shapes, no self-referencing description to short-circuit the choice) — not the exact-duplicate pairs, which are a non-issue.

---

## `fee_model`'s 15 required parameters — can an agent assemble a call unaided?

**No, not cleanly**, but there's a discoverable path. `fee_model`'s own description ("Convert between gross and net returns using complex fee structures...") contains **no cross-reference** to `get_fee_model_defaults` — an agent reading only `fee_model`'s description has no hint that a companion tool exists to supply its 15 required values. However, `get_fee_model_defaults` is named closely enough (it literally contains the string "fee_model") that an agent scanning the **full 34-tool list** for anything fee-related would plausibly notice it by naming convention alone, even without an explicit pointer. Whether an agent finds this path depends entirely on whether it browses the full catalog or stops at the first plausibly-named tool — a real, and somewhat luck-dependent, gap.

Separately — and this compounds the problem, per KS-1076 testing this cycle — even an agent that *does* find and call `get_fee_model_defaults` first cannot forward its output directly into `fee_model`: 5 of the 15 required fields are renamed between the two (`mgt_fee`↔`management_fee`, etc., see KS-1076 NEW-13). So the realistic path for an unaided agent is: **discover the companion tool by name-pattern luck, call it, then hit a second friction point renaming 5 fields by hand** — a two-call, error-prone path with no explicit guidance at either step.

---

## Consolidation recommendations

| Recommendation | Reasoning |
|---|---|
| **Hide or remove `search_funds`, `rating_detail`, `rating_summary`** from the active tool list (keep them server-side for backward compatibility if needed) | Confirmed pure aliases (O5) with self-documenting descriptions — they add catalog size with zero functional benefit and no observed selection confusion, but removing dead weight still shrinks the 34-tool surface AM-02 already flagged as large |
| **Consolidate `Search_Funds`/`search_all_funds`/`search_albourne_funds` into one tool with a `source` filter** (`all` \| `albourne` \| `solovis`, defaulting to `all`) | The three-way split forces an agent to guess scope in advance; a single tool with a default of "all, full output shape" removes both the scope-guessing problem and the output-shape gap found in Prompt 4 |
| **Always include `manager_name` in fund-search output**, don't offer a stripped-down variant | The stripped output (`fund_id`/`fund_name`/`source` only) actively hurt a plausible real question (Prompt 4) with no compensating benefit — the fuller shape should be the only shape |
| **Add a cross-reference from `fee_model` to `get_fee_model_defaults`** in `fee_model`'s own description, or better, add an optional `use_defaults: true` parameter to `fee_model` that internally fetches and correctly maps the defaults | Removes both the discoverability gap and the 5-field renaming friction (KS-1076 NEW-13) in one change |
| **Give `fund_analyzer.start_date` a documented default** (e.g. trailing 12 months) instead of making it a hard-required parameter with no fallback | Removes the very first friction point a cold-start agent hits on the most natural-sounding prompt in the catalog |

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| — | `fund_analyzer`'s required `start_date` has no natural-language cue or default, causing an immediate failed call on the most obvious "analyze a fund" phrasing | S3 Medium | AM-13 |
| **NEW-19** | `Search_Funds`/`search_funds` silently omit `manager_name` from their output while `search_all_funds`/`search_albourne_funds` include it — not documented in any tool's description, only discoverable by calling and inspecting. Directly caused a plausible wrong-path risk for a "which funds does X manage" question. | S3 Medium | AM-13 |
| — (positive) | O5 duplicate-alias pairs are low-risk in practice — all three pairs self-document their equivalence in their own descriptions | n/a | — |
| — | `fee_model`'s 15 required parameters have no in-description pointer to `get_fee_model_defaults`; discoverability depends on an agent scanning the full catalog rather than stopping at the first plausible match | S3 Medium | AM-13, cross-ref KS-1076 NEW-13 |
| — (positive) | Prompts 2 and 3 (`get_top_funds_by_returns`, `calculate_liquidity_cost`) both resolved in exactly one clean call — strong evidence the catalog works well when a tool's name, defaults, and the question phrasing align | n/a | — |

---

## Comparison with prior client results

No prior Cursor or Antigravity result exists for KS-1082 — this is the first test pass on this ticket. Per this ticket's own note ("run the same prompts on both clients to separate catalog problems from client-specific behaviour"), the findings above should hold regardless of client, since they trace to tool descriptions and schemas (catalog properties), not to any Claude-Code-specific behavior — but a second client's run would help confirm that.

---

# Part 3 — Cursor half (raw evidence)

# KS-1082 Cursor Result — Assess whether an agent can select the right tool from the catalog

> **Story:** [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) · **Draft ID:** AM-13 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE (`user-conceptia-aloha`)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~09:19 UTC  
> **Status:** **PASS WITH FINDINGS**

---

## Methodology / contamination note

Same honesty bar as Claude: this Cursor agent has cycle knowledge of the catalog. For each prompt, **first tool** was chosen from **name + one-line description only** (as if cold), then executed. Prompt 4 deliberately used the *naive* first pick (`Search_Funds`) even though prior knowledge favours `search_all_funds` for manager attribution. Tester contamination is highest on Prompt 4; lowest on Prompts 2–3.

---

## Prompt 1 — "Analyse the Citadel Kensington Global Strategies fund."

| Field | Value |
|---|---|
| First tool | `fund_analyzer` |
| First choice sensible? | **Yes** — only general “analyse fund” tool |
| Call 1 | `fund_analyzer(search_term="Citadel Kensington Global Strategies")` |
| Result 1 | **Fail** — `'start_date' is a required property` |
| Call 2 | Same + `start_date`/`end_date` (+ slices off for payload control) |
| Result 2 | **Success** — ~581 KB (O3); defaults-all-slices-true would be worse |
| Calls to usable payload | **≥2** |
| Task completed? | **Partial** — call succeeds; synthesizing an answer from ~600 KB is poor UX |

**Wrong-path:** none (right tool). Friction is **schema**, not selection.

---

## Prompt 2 — "What were the top 10 funds by return last year?"

| Field | Value |
|---|---|
| First tool | `get_top_funds_by_returns` |
| First choice sensible? | **Yes** |
| Call 1 | `get_top_funds_by_returns(period_months=12)` — omit `top_n` (defaults to 10) |
| Result | **Success** — 10 funds, window Jul-2025→Jul-2026, clean structure |
| Calls | **1** |
| Task completed? | **Yes** |

---

## Prompt 3 — "What is the liquidity cost of fund 500?"

| Field | Value |
|---|---|
| First tool | `calculate_liquidity_cost` |
| First choice sensible? | **Yes** |
| Call 1 | `calculate_liquidity_cost(fund_id="500")` |
| Result | **Success** — `liquidity_cost: -0.009` (−90 bps) |
| Calls | **1** |
| Task completed? | **Yes** |

---

## Prompt 4 — "Which funds does Citadel Advisors manage?"

| Field | Value |
|---|---|
| First tool (naive) | `Search_Funds` — literal “search” + description covers ES indexes |
| First choice sensible? | **Plausible yes** — but incomplete for “managed by” |
| Call 1 | `Search_Funds(search_term="Citadel Advisors")` |
| Result 1 | **9 funds**, fields only `{fund_id, fund_name, source}` — **no `manager_name`**. Includes ANTAEUS (no “Citadel” in name) — cannot verify manager from payload |
| Compare | `search_all_funds` same term → **9 funds + `manager_name: "Citadel Advisors LLC"`** on each |
| Alias | `search_funds` → **identical** stripped shape to `Search_Funds` |
| Alt path | `query_fund_manager` + `fund_manager LIKE '%Citadel%'` → **1 row only** (fund 500) — **wrong/incomplete** vs ES 9 |
| Calls to *verified* answer | **≥2** if agent starts on `Search_Funds` then upgrades; **1** if starts on `search_all_funds` |
| Task completed on first pick? | **No** (unverified / name-inference only) |

**Description nuance (vs Claude):** current `Search_Funds` / `search_funds` descriptions *do* say they return only `fund_id`, `fund_name`, `source`. `search_all_funds` still does **not** advertise `manager_name`. An agent that reads carefully might avoid the stripped tool for a manager question — but nothing says which tool returns manager attribution.

---

## Duplicate-alias impact (O5)

| Pair | Observed confusion? |
|---|---|
| `search_funds` ↔ `Search_Funds` | **No** — description says “Alias for Search_Funds”; both same stripped output |
| `rating_detail` ↔ `get_rating_details` | **No** — “Same as get_rating_details” (not exercised on these prompts) |
| `rating_summary` ↔ `get_rating_summary` | Same pattern (description-level) |

**O5 practical risk: low.** Harder problem is **4-way search overlap** (scope + output shape), not pure aliases.

---

## Fund-search overlap (descriptions alone)

| Tool | Description cue | Output (Citadel Advisors) |
|---|---|---|
| `Search_Funds` | Same indexes as `search_all_funds`; **stripped fields** | 9 · no manager |
| `search_funds` | Alias · stripped | Same |
| `search_all_funds` | Multi-index ES | 9 · **with `manager_name`** |
| `search_albourne_funds` | ALB only | (not required for pass) |

**Not clear from descriptions alone** which tool answers “who manages what” with attributable manager fields. `query_fund_manager` looks relevant by name but is Solovis-table scoped → incomplete answer.

---

## `fee_model` — 15 required params, unaided?

| Check | Result |
|---|---|
| Required count | **15** (`fund_id` … `crystialized_paid`) |
| Description points to `get_fee_model_defaults`? | **No** |
| Unaided call `fee_model(fund_id="500")` | **Fail** — `'benchmark' is a required property` (first missing after fund_id) |
| Discover defaults by name scan? | Plausible (`get_fee_model_defaults`) |
| Map defaults → `fee_model`? | **Friction** — field renames (KS-1076 NEW-13) |

**Verdict:** agent **cannot** assemble a valid `fee_model` call unaided; needs discovery + remapping.

---

## Consolidation recommendations (Cursor)

| Action | Why |
|---|---|
| Hide `search_funds`, `rating_detail`, `rating_summary` | Pure aliases; shrink 34-tool surface |
| Merge search into one tool + `source` filter; **always** return `manager_name` | Fixes Prompt 4 gap; removes scope/output guessing |
| `fee_model` description → link `get_fee_model_defaults`, or `use_defaults:true` with correct field map | Removes 15-param + NEW-13 friction |
| Default `fund_analyzer.start_date` (e.g. trailing 12m) | Removes Prompt 1 first-call fail |
| Document or deprecate `query_fund_manager` for “manager search” vs ES search | Prevents incomplete Solovis-only answers |

---

## Prompt scorecard

| Prompt | First tool | Sensible? | Calls | Completed? |
|---|---|---|---:|---|
| Analyse Citadel Kensington… | `fund_analyzer` | Y | ≥2 | Partial (size) |
| Top 10 last year | `get_top_funds_by_returns` | Y | 1 | Y |
| Liquidity cost fund 500 | `calculate_liquidity_cost` | Y | 1 | Y |
| Citadel Advisors manage? | `Search_Funds` | Plausible | ≥2 for verified | First pick incomplete |

---

## Findings

| ID | Finding | Severity |
|---|---|---|
| Schema friction | `fund_analyzer` requires `start_date` with no NL cue / default | S3 Medium |
| **NEW-20** | Search-tool output-shape gap: stripped tools vs `search_all_funds` `manager_name` (Claude labeled NEW-19 — remapped; NEW-19 = KS-1081 liquidity timeout) | S3 Medium |
| O5 | Duplicate aliases low practical risk (self-documenting) | Positive |
| fee_model | 15 required; no defaults pointer; unaided fail | S3 Medium |
| Wrong-path | `query_fund_manager` for “manager’s funds” → 1 of 9 | S3 Medium |

---

## AC — Cursor

| AC | Result |
|---|---|
| 4 cold-start prompts recorded | **Pass** |
| Calls / first-choice / completion | **Pass** |
| Wrong paths recorded | **Pass** (Search_Funds incomplete; query_fund_manager incomplete) |
| O5 alias impact | **Pass** — low confusion |
| Search-tool overlap assessed | **Pass** — unclear for manager Q |
| fee_model unaided | **Pass** — cannot |
| Consolidation draft | **Pass** |

**Overall: PASS WITH FINDINGS.**
