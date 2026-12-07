# Aloha MCP — Test Plan and Ticket Drafts

> **What this file is.** How the Aloha MCP QA cycles were designed and what each Jira story was created with. **Part A** is the test plan — purpose, scope, fixtures, standards, entry and exit criteria, open questions. **Part B** is the ticket drafts, the Draft ID ↔ Jira key mapping, and the bug inventory for both cycles.
> **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · 1 Epic + 15 Stories + 30 Bugs
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP)

> **This file replaces two** — the former `aloha_mcp_uat_plan.md` (now Part A) and `aloha_mcp_uat_tickets.md` (now Part B). Nothing was dropped; their duplicated preambles were merged into this header. Merged 2026-08-25.

### Status at a glance

| | Cycle 1 | Cycle 2 |
|---|---|---|
| Ran | 2026-08-07 → 2026-08-11 | 2026-08-20 → 2026-08-25 |
| Build | `0.9.5` | `0.9.7` (deployed 2026-08-14, never restarted since) |
| Clients | Cursor + Claude Code CLI 2.1.223 | Cursor (native HTTP) + Claude Code CLI 2.1.228 (claude.ai connector) |
| Verdict | **FAIL** — smoke ≈73% vs an 80% bar | **FAIL** — smoke ≈57% / ≈63%, both clients independently |
| Bugs filed | 12 — KS-1085…KS-1096 | 18 — KS-1132…KS-1149 |
| Story outcomes | — | 6 FAIL · 8 Pass with findings · 1 improved |

**Six of the twelve cycle-1 bugs verify fixed on `0.9.7`.** Two testers verified all twelve blind, then checked the Jira board: **the correlation is exact** — all six at *Development Complete* verify fixed, all six at *In Progress* verify still reproducing. Read the second FAIL as *"remediation is real but three things block a pass"*, not as a stalled effort.

### The three companion files

| File | Holds |
|---|---|
| `02_Aloha_MCP_Tool_Reference.md` | Every tool, every parameter, verbatim server descriptions, rules R1–R12, drift history |
| `03_Aloha_MCP_Findings.md` | Canonical finding-ID register **and the per-ticket evidence index** — start here when reviewing a ticket |
| `../Test Result/` | One result file per story per cycle: `KS-10xx 1st Test Result.md` and `2nd Test/KS-10xx 2nd Test Result.md` |

### Reading discipline

**`O-nn`, `AM-nn`, `NEW-nn` and `R-nn` are not Jira keys.** There is no `O`, `AM`, `NEW` or `R` project in this instance — `browse/NEW-18` and `browse/AM-12` both 404, and dead links of exactly that shape have already reached live Jira twice. Write them as plain text; link only the real `KS-nnnn`.

**Both parts of this file remain pre-cycle design documents.** Execution findings are deliberately **not** retrofitted into the plan's body or the ticket bodies — they live in `03_Aloha_MCP_Findings.md`. What has been added throughout is **status only**, marked inline.

---
---

# PART A — Test Plan


---

## 1. Purpose

Establish whether the Aloha MCP server is fit for the team to rely on, and produce a defensible QA verdict backed by evidence.

This is a **fresh cycle**. It does not inherit or continue any earlier ticket, and it does not carry forward previously reported defects. Where earlier observations exist they are treated as *unverified rumour* and must be re-established by this cycle's own evidence.

**The question this cycle answers:** *Can the team depend on the Aloha MCP server for day-to-day fund analysis, and what must be fixed before that is true?*

---

## 2. What is under test

| Dimension | Detail |
|---|---|
| Service | Conceptia **Aloha** MCP — fund / endowment platform |
| Modules covered | Total Endowment, Public, Private, Pipeline, Risk, Scenario Test, Cash Forecast |
| Transport | **Streamable HTTP** at `/aloha/mcp` |
| Auth | Microsoft OAuth, Azure AD tenant `0afd37d3-78e8-4fe4-accc-89937c47655c`, browser flow — **no token paste at any point** |
| Tool surface | **35 tools** on build `0.9.7` — was 34 on `0.9.5`; `get_cambridge_benchmarks` added, nothing removed. Full `0.9.5` list in **§2.3**; canonical baseline is `Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| Write capability | **None found** — all 35 tools are read or compute. Re-confirmed on `0.9.7` |
| Auth caveat | **Sessions last 75 minutes.** No refresh token is persisted, so a cold start outside that window always needs a fresh browser flow — [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) |
| Distinct from | `conceptia-dynamo` (`/dynamo/sse`). A different server. Never mix findings between them |

> ⚠️ **`0.9.5`-era counts survive in the pre-cycle story drafts below and in the Part B ticket drafts, deliberately.** Those are design documents and are not retrofitted. Where a **count** matters — inventory, drift, coverage — use the 08-21 baseline, not any "34" in this file.

### 2.1 In scope

Functional correctness of the tool surface, parameter handling, payload behaviour, error quality, authentication and transport sanity, and agent usability.

### 2.2 Out of scope

Deferred unless this cycle surfaces evidence that justifies them:

- Injection payload libraries (SQL / command / path / prompt injection)
- Performance, load and soak testing
- Deliberate cross-account or cross-tenant access attempts
- Penetration testing of the Azure AD tenant

**If any out-of-scope issue surfaces accidentally, stop and escalate (§8) — do not explore it further.**

### 2.3 The 34 tools — full list by group

Source: `Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` (live schema capture, build `0.9.5`). Identical to the 2026-08-05 capture — **delta 0**.

> ⚠️ **Superseded — the surface drifted on `0.9.7`. This list is 34 tools; the server now serves 35.** `get_cambridge_benchmarks` was added (Cambridge Associates private-market benchmarks over `ks_model.cambridge_benchmark`); **nothing was removed**. The `0.9.7` fixes also added new response fields catalog-wide.
>
> **The canonical drift reference is now `Test Guide/02_Aloha_MCP_Tool_Reference.md`**, not this section and not the 08-06 baseline. Cycle 1's ✅ *"34/34, delta 0, re-checked 2026-08-11"* was true of `0.9.5` only.
>
> ⚠️ **A 2026-08-20 Cursor dump showing 34 tools was a dump artefact, not a per-client difference.** Both clients see 35, both `search_funds` and `get_cambridge_benchmarks` live-served with full schemas. Do not re-derive this — positive evidence beat an absence in a listing.
>
> The new tool arrived with **three defects of its own**, all two-client confirmed and now filed: register **NEW-31 / NEW-32 / NEW-33** ([KS-1136](https://gendvn.atlassian.net/browse/KS-1136), [KS-1137](https://gendvn.atlassian.net/browse/KS-1137), [KS-1139](https://gendvn.atlassian.net/browse/KS-1139)). Net effect: its documented bounded call errors out, and its working call is unbounded.

> **See also:** `Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` — the 34 tools with **full untruncated tool descriptions and every parameter description**. Its §4 lists eleven documented behavioural rules that are invisible in the earlier baselines and have no test case in any story. Cycle 2 adds **R12** — `get_cambridge_benchmarks.use_nearest` defaults `true`, silently substituting the nearest prior as-of date, the same silent-substitution class as R1 and R11. Recorded in register §7.

`R` = read · `C` = compute/derive · `W` = write (**none found**)

**Fund search & resolution — 5 tools** → AM-03 (KS-1072)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 1 | `Search_Funds` | R | `search_term` |
| 2 | `search_funds` | R | `search_term` — alias of `Search_Funds` |
| 3 | `search_all_funds` | R | `search_term` |
| 4 | `search_albourne_funds` | R | `search_term` |
| 5 | `search_crbm_index` | R | `names` |

**Bundled analysis — 2 tools** → AM-04 (KS-1073) for `fund_analyzer`; AM-09 (KS-1078) for `smpublic_main_v3`

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 6 | `fund_analyzer` | C | `start_date` — plus 18 optional params |
| 7 | `smpublic_main_v3` | C | *(none — see O10)* |

**Returns & performance — 7 tools** → AM-05 (KS-1074)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 8 | `get_fund_returns` | R | `fund_ids`, `start_date`, `end_date` |
| 9 | `get_top_funds_by_returns` | R | *(none)* |
| 10 | `get_bottom_funds_by_returns` | R | *(none)* |
| 11 | `calculate_annualized_returns` | C | `fund_ids` |
| 12 | `intraday_fund_returns` | R | *(none)* — formerly `fund_returns` |
| 13 | `calculate_drawdown` | C | `fund_id` |
| 14 | `equity_beta` | C | *(none)* |

**Benchmarks & CRBM — 3 tools** → AM-06 (KS-1075)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 15 | `get_benchmark_history` | R | `benchmark_ids`, `start_date`, `end_date` |
| 16 | `get_fund_crbm` | R | *(none — omitting `fund_id` returns all funds)* |
| 17 | `calculate_crbm_returns` | C | `fund_id`, `start_date`, `end_date` |

**Fees, IR & liquidity — 6 tools** → AM-07 (KS-1076)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 18 | `fee_model` | C | **15 params**: `fund_id`, `benchmark`, `translation`, `mgt_fee`, `mgt_fee_freq`, `perf_fee`, `hwm_status`, `hurdle_status`, `ramp_type`, `hurdle_fixed`, `hurdle_type`, `perf_return`, `catch_up`, `catch_up_perc_soft`, `crystialized_paid` |
| 19 | `get_fee_model_defaults` | R | *(none — omitting `fund_id` returns all funds)* |
| 20 | `ir_model` | C | *(none — omitting `fund_ids` returns all public-sleeve funds)* |
| 21 | `calculate_liquidity_cost` | C | `fund_id` — plus 9 optional params |
| 22 | `get_liquidity_parameters` | R | *(none — omitting `fund_id` returns all funds)* |
| 23 | `query_fund_manager` | R | `fields` |

**Ratings — 5 tools** → AM-08 (KS-1077)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 24 | `get_rating_details` | R | `id` |
| 25 | `rating_detail` | R | `id` — alias of `get_rating_details` |
| 26 | `get_rating_summary` | R | `id` |
| 27 | `rating_summary` | R | `id` — alias of `get_rating_summary` |
| 28 | `list_rating_details_by_user` | R | *(none — user-scoped, see O4)* |

**Datalake / schema introspection — 6 tools** → AM-09 (KS-1078)

| # | Tool | R/C/W | Required |
|---|---|:--:|---|
| 29 | `show_schemas` | R | *(none)* |
| 30 | `list_tables` | R | `db_name` |
| 31 | `describe_table` | R | `db_name`, `table_name` |
| 32 | `get_data` | R | `db_name`, `table_name` |
| 33 | `health_check` | R | *(none)* |
| 34 | `get_user_info` | R | *(none)* |

**Totals:** 5 + 2 + 7 + 3 + 6 + 5 + 6 = **34** · read `R` 25 · compute `C` 9 · write `W` **0**

**Two cross-cutting properties of this list, both feeding later stories:**

- **13 tools take no required parameter at all** — `equity_beta`, `get_bottom_funds_by_returns`, `get_fee_model_defaults`, `get_fund_crbm`, `get_liquidity_parameters`, `get_top_funds_by_returns`, `get_user_info`, `health_check`, `intraday_fund_returns`, `ir_model`, `list_rating_details_by_user`, `show_schemas`, `smpublic_main_v3`. Several of these return **every fund** when their optional filter is omitted → feeds AM-12 (KS-1081).
- **Three self-declared alias pairs** (O5): `search_funds`≡`Search_Funds`, `rating_detail`≡`get_rating_details`, `rating_summary`≡`get_rating_summary`. Six catalog entries, three distinct behaviours → feeds AM-13 (KS-1082).

---

## 3. Evidence already captured

A probe session was run on **2026-08-05, 10:50–10:51 UTC** from Claude Code v2.1.222 using native HTTP transport. Eight read-only calls were made. **QA should confirm and extend these, not re-derive them from scratch.**

### 3.1 Confirmed facts

| # | Fact | How established |
|---|---|---|
| E1 | Endpoint is live; build `0.9.5`; uptime ≈ 12.1 days at probe time | `health_check` |
| E2 | Unauthenticated `POST /aloha/mcp` → **401** with spec-compliant `WWW-Authenticate` | curl |
| E3 | OAuth browser flow completes; no token paste required | Claude Code CLI `/mcp` |
| E4 | Catalog contains **34 tools**; full inventory captured | `Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` |
| E5 | **No write-capable tool exists.** All 34 read or compute | Schema audit of all 34 |
| E6 | Fund 500 resolves cleanly from its full name, source `solovis` | `Search_Funds` |

> **E4 is build-specific — `0.9.7` serves 35** (see §2.3). **E5 and E6 both still hold**: the 35th tool is read-only, and fund 500 re-confirmed clean on both clients in cycle 2.

### 3.2 Observations requiring verification

These are the **highest-value starting points**. Each is already assigned to a story.

| # | Observation | Story |
|---|---|---|
| O1 | `fund_analyzer` silently resolves an ambiguous `search_term` to the **top Elasticsearch hit** with no disambiguation, then fails if that fund lacks Solovis data | AM-03, AM-04 |
| O2 | `fund_analyzer` **ignores `start_date`** when scoping returned time series — returned data from 1995 for a 2025-08-01 request. `end_date` *is* honoured. `start_date` is its only required parameter | AM-04 |
| O3 | `fund_analyzer` returns **613,731 characters** for one fund with **all seven optional slices disabled**. Defaults are all-on, so normal calls are larger. No server-side cap observed | AM-04, AM-12 |
| O4 | `get_user_info` returns *"No user email found in request headers"* **despite completed OAuth**. Identity is not forwarded to the service. The three user-scoped rating tools document a fallback to `MCP_DEFAULT_USER_EMAIL` — potentially a single shared identity for all callers | AM-08, AM-11 |
| O5 | Catalog contains **three self-declared duplicate aliases** — `search_funds`≡`Search_Funds` (differ only by capitalisation), `rating_detail`≡`get_rating_details`, `rating_summary`≡`get_rating_summary` — plus four overlapping fund-search entry points | AM-02, AM-13 |
| O6 | `fund_id` type is inconsistent: `Search_Funds` returns `"4874"` (string), `search_all_funds` returns `4874` (number) | AM-03 |
| O7 | Failure detail is returned as a **Python `dict` repr embedded in a string**, not JSON — right content, unparseable format | AM-10 |
| O8 | Legacy `/aloha/sse` still answers **401 rather than 404** — the retired route is still live in routing | AM-11 |
| O9 | Authorization-server metadata advertises PKCE **`plain`** alongside `S256`, and `/register` is open with `token_endpoint_auth_methods_supported: ["none"]` | AM-11 |
| O10 | `smpublic_main_v3` exposes **zero parameters** yet its description says it requires a Flask JSON body via HTTP proxy — likely non-functional over MCP | AM-09 |

**O4 is the most serious observation in this list.** Treat it as the cycle's priority-one item.

> ✅ **All ten dispositioned — every one CONFIRMED.** None came back by-design or not-reproducible. Exit criterion §11.4 met. Canonical severities and ticket links: `03_Aloha_MCP_Findings.md` §5.
>
> **Two results change how this section reads:**
> - **O4 was confirmed but rated S2, not S1.** It fails **closed** — empty result plus an explicit "no identity" message — rather than serving one user another user's data, so the automatic-Fail clause in §11.1 never fired. Filed as [KS-1094](https://gendvn.atlassian.net/browse/KS-1094), P0. Still reproduced live on 2026-08-12.
> - **O1's decoy is not stable.** This table and §4 name `4874` as the fund the ambiguous query silently resolves to. On 2026-08-12 the same query resolved to `986` instead — the top Elasticsearch hit **changes between days**. Assert *"resolved silently to one candidate without disambiguating"*, never *"resolved to 4874"*, or the test will flap.
>
> **Severity caution:** §7.4 below cites O1/O5/O7 as S3 and O6/O10 as S4. Those were **pre-cycle illustrations of the rubric**, written before any of the ten was executed. Execution moved O1 to **S2** and O10 to **S3**. Use the register, not §7.4, for real severities.

---

## 4. Verified test fixtures

Reusable across the whole cycle. All confirmed live on 2026-08-05.

| Fixture | Value | Purpose |
|---|---|---|
| Valid Solovis fund | `fund_id = 500` — *Citadel Kensington Global Strategies Fund Ltd.* | Happy-path anchor; has Solovis data |
| Exact-name query | `"Citadel Kensington Global Strategies"` | Resolves to exactly 1 result → 500 |
| Ambiguous query | `"Citadel Investment"` | Returns **4** ALB candidates, none of them 500 |
| ALB fund, no Solovis data | `fund_id = 4874` — *Citadel Jackson Investment Fund Ltd* | The fund the ambiguous query silently resolves to |
| Second ALB decoy | `fund_id = 986` — *ANTAEUS INTERNATIONAL INVESTMENTS, LTD.* | Matches on manager, not name — ranked #2 |
| Non-existent id | `99999999` | Negative / error-quality input |
| Benchmark resolution | via `search_crbm_index` | Benchmark tools need `bbg_id`, not names |

**Ambiguity note for testers:** `"Citadel Investment"` matches 986 through its *manager* (`Citadel Advisors LLC`), not its name. That is defensible search behaviour. The defect is not the match — it is `fund_analyzer` choosing one candidate silently.

> ✅ **Fixtures re-confirmed live 2026-08-11/12** — with two caveats that will break a test written literally against this table.
>
> | Fixture | Status |
> |---|---|
> | `fund_id = 500` + exact-name query | ✅ Valid. `Search_Funds` returns exactly 1 result, source `solovis` |
> | Ambiguous `"Citadel Investment"` | ⚠️ Still ambiguous, but **which candidate wins changes between days** — `4874` on 2026-08-05, `986` on 2026-08-12. Assert the *absence of disambiguation*, not the specific id |
> | `4874` / `986` as named decoys | ⚠️ Both still exist; their **ranking is not stable**. Treat the "top hit" and "ranked #2" labels in the table above as illustrative only |
> | `99999999` | ✅ Valid as a negative input — and note the finding: `get_fund_returns` answers it with a silent empty success ([KS-1087](https://gendvn.atlassian.net/browse/KS-1087)) |
>
> **New fixture caution, from the post-cycle probe.** A *numeric* search term is not a name-only search: `Search_Funds("500")` returned **161 rows**, three of which match on `fund_id` rather than on any part of the name. `Search_Funds` also exposes no `limit` and emits no truncation flag. Do not use a bare numeric string as a "should return one fund" fixture. Tracked as NEW-25 in `03_Aloha_MCP_Findings.md`.

---

## 5. Epic and story structure

### 5.1 Epic

**`Aloha MCP — QA Verification Cycle`**

> Verify that the Aloha MCP server is fit for team use: confirm the tool surface, validate functional correctness and parameter handling across all 34 tools, assess payload behaviour, error quality, authentication and agent usability, then issue an evidence-backed QA verdict with defects filed.

### 5.2 Stories

Draft IDs `AM-01`…`AM-15`. ~~Replace with real Jira keys on creation.~~ **Created in Jira 2026-08-07** — real keys below. Full ticket text is in **Part B of this file**.

| ID | Jira key | Story | Depends on | Owner | Est. | Cycle verdict |
|---|---|---|---|---|---|---|
| **AM-01** | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | Set up MCP clients and complete OAuth | — | QA Lead | 0.5 d | Pass with findings |
| **AM-02** | [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) | Capture tool inventory and audit catalog quality | AM-01 | QA Lead | 1 d | Pass with findings |
| **AM-03** | [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) | Verify fund search and resolution correctness | AM-02 | QA-B | 1 d | Pass with findings |
| **AM-04** | [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | Verify `fund_analyzer` parameter handling and payload scoping | AM-03 | QA-B | 1.5 d | **FAIL** |
| **AM-05** | [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) | Smoke-test returns and performance tools | AM-02 | QA-C | 1 d | **FAIL** |
| **AM-06** | [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) | Smoke-test benchmark and CRBM tools | AM-02 | QA-C | 0.5 d | Pass with findings |
| **AM-07** | [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) | Smoke-test fee, IR and liquidity model tools | AM-02 | QA-C | 1 d | Pass with findings |
| **AM-08** | [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) | Verify ratings tools and user-scoping behaviour | AM-02 | QA-B | 1 d | **FAIL (O4)** |
| **AM-09** | [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) | Verify datalake introspection tools | AM-02 | QA-B | 1 d | **FAIL** |
| **AM-10** | [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) | Verify error quality and LLM-oriented failure handling | AM-05, AM-06, AM-07, AM-08, AM-09 | QA-C | 1 d | **FAIL** |
| **AM-11** | [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | Verify authentication, **TLS**, transport and session behaviour | AM-01 | QA-C | 1 d | Pass with findings |
| **AM-12** | [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) | Verify payload limits and client compatibility | AM-04 | QA-B | 1 d | Pass with findings |
| **AM-13** | [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) | Assess agent usability and tool selection | AM-02 | QA Lead | 1 d | Pass with findings |
| **AM-14** | [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) | Triage findings and file defects | AM-03 … AM-13 | QA Lead | 1 d | Pass |
| **AM-15** | [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) | Assemble evidence pack and issue QA verdict | AM-14 | QA Lead | 1 d | Pass (deliverable) |

**Total ≈ 14.5 person-days → roughly 5–6 working days for 3 QA.** *(Actual: ≈14.5 person-days, all manual transcript capture — no reusable test asset was produced. Report §7.5 recommends scripting the smoke pass before the re-test.)*

**Cycle verdict: FAIL** — five stories failed, and the smoke pass rate landed at ≈73% against an 80% bar (§11.5). The story titles above are the drafted wording; the live Jira summaries all carry the `Aloha MCP QA - …` prefix per Part B.

### 5.3 Dependency graph

```mermaid
graph TD
    A01[AM-01 Client setup & OAuth]
    A02[AM-02 Inventory & catalog audit]
    A03[AM-03 Fund search & resolution]
    A04[AM-04 fund_analyzer params & payload]
    A05[AM-05 Returns & performance]
    A06[AM-06 Benchmarks & CRBM]
    A07[AM-07 Fees, IR & liquidity]
    A08[AM-08 Ratings & user scoping]
    A09[AM-09 Datalake introspection]
    A10[AM-10 Error quality]
    A11[AM-11 Auth, transport & session]
    A12[AM-12 Payload limits]
    A13[AM-13 Agent usability]
    A14[AM-14 Triage & file defects]
    A15[AM-15 Evidence pack & verdict]

    A01 --> A02
    A01 --> A11
    A02 --> A03
    A02 --> A05
    A02 --> A06
    A02 --> A07
    A02 --> A08
    A02 --> A09
    A02 --> A13
    A03 --> A04
    A04 --> A12
    A05 --> A10
    A06 --> A10
    A07 --> A10
    A08 --> A10
    A09 --> A10
    A03 --> A14
    A10 --> A14
    A11 --> A14
    A12 --> A14
    A13 --> A14
    A14 --> A15
```

### 5.4 Critical path

`AM-01 → AM-02 → AM-03 → AM-04 → AM-12 → AM-14 → AM-15`

**AM-02 is the true bottleneck** — six stories unblock from it. Prioritise it on day 1 and get it reviewed the same day.

### 5.5 Suggested sprint sequencing

| Day | QA Lead | QA-B | QA-C |
|---|---|---|---|
| 1 | AM-01, AM-02 | *assist AM-02* | AM-01 (2nd client) |
| 2 | AM-13 | AM-03 | AM-11 |
| 3 | AM-13 | AM-04 | AM-05 |
| 4 | *review* | AM-04, AM-08 | AM-06, AM-07 |
| 5 | AM-14 | AM-09, AM-12 | AM-10 |
| 6 | AM-15 | *support* | *support* |

---

## 6. Environment setup

These steps were executed and verified on 2026-08-05. Use them verbatim.

### 6.1 Client 1 — Claude Code

Add to `.mcp.json` in the repo root:

```json
{
  "mcpServers": {
    "conceptia-aloha": {
      "type": "http",
      "url": "https://mcp.conceptia.com/aloha/mcp"
    }
  }
}
```

**Use native `type: http`, not `npx mcp-remote`.** The native transport cannot silently fall back to SSE, which guarantees you are testing the Streamable HTTP surface and not a legacy path.

Authenticate from an interactive terminal — the desktop app cannot run the OAuth flow itself:

```bash
npm install -g @anthropic-ai/claude-code
```

```bash
claude
```

Then at the prompt: `/mcp` → select `conceptia-aloha` → **Authenticate** → complete the Microsoft login in the browser. Scopes requested are `openid`, `profile`, `user.read`.

> **Gotcha, confirmed 2026-08-05:** a client session started *before* authentication will not pick up the new token. **Restart the client after authenticating.**

### 6.2 Client 2 — required

A second client is mandatory (AM-01). ~~**Antigravity** is the intended second client.~~ Configure it against the same endpoint and authenticate with a *different* QA's Azure AD account where possible — that also gives AM-08 the two identities it needs.

> ⚠️ **What actually happened: the two clients were Cursor IDE and Claude Code CLI 2.1.223, both native HTTP.**
>
> **Antigravity was excluded from the acceptance criteria.** It self-reported an `mcp-remote` transport, which violates AC1's native-HTTP requirement and carries a risk of silent SSE fallback — meaning its results could not be attributed to the Streamable HTTP surface under test. Its inventory report was also not counted as a third schema-diff peer, so the 34-tool / 0-write / 3-duplicate conclusion rests on **Cursor ↔ Claude Code alone**. Both points are recorded as NEW-1 and NEW-2 in `03_Aloha_MCP_Findings.md`.
>
> **For the re-test:** either configure Antigravity with a genuine native-HTTP transport and re-qualify it, or drop it from the plan and name Cursor as client 2. Settle it via §9 Q9 before day 1 rather than mid-cycle.
>
> **The two-client requirement earned its keep.** It caught a real divergence: Cursor returns `MCP error -32001` on an omit-filter `get_liquidity_parameters` call where Claude Code succeeds (NEW-19). A single-client cycle would have recorded that tool as either broken or working, depending on which client ran it.

### 6.3 Security rules for testers

- Every QA authenticates with **their own** Azure AD account
- **Never** paste, share, screenshot or commit a token. The flow is browser-only; if any screen asks you to paste a token, stop and report it
- Treat the endpoint as **Production** until §9 Q1 is answered

---

## 7. Test standards

### 7.1 Folder layout

**Restructured 2026-08-25** — 7 reference files became 3, and ~96 result files became 36. Verified against the working tree on **2026-08-25**:

```
Aloha Server/
  Test Guide/                      ← three live reference files + one frozen archive
    01_Aloha_MCP_Test_Plan.md      ← this file: Part A plan + Part B ticket drafts
    02_Aloha_MCP_Tool_Reference.md ← tools, parameters, verbatim descriptions, R1–R12, drift history
    03_Aloha_MCP_Findings.md       ← per-ticket evidence index + canonical finding-ID register
    KS-1066 All Findings and Bugs Report.md   ← FROZEN cycle-1 compilation; per-bug repro detail, kept for the record
  Test Result/
    KS-1070…KS-1084 1st Test Result.md   ← 15 files, cycle 1 (0.9.5)
    KS-1066 All Findings and Bugs Report.md
    Claude Session Handoff.md
    KS-1086-1090 Retest 0.9.7.md · US-A3 Result.md
    logs/                                ← 10 raw capture files
    2nd Test/                            ← cycle 2 (0.9.7)
      KS-1070…KS-1084 2nd Test Result.md ← 15 files
      _Jira comment drafts.md            ← Parts A/B/C + Draft ID ↔ Jira key mapping
      Claude Session Handoff 2026-08-25.md
```

**Each `… Test Result.md` carries all three former documents:** Part 1 the consolidation (authoritative), Part 2 the Claude Code half, Part 3 the Cursor half — verbatim, so any finding can be re-traced to the tester who logged it.

⚠️ **The `baseline/` folder no longer exists.** Its four dated captures are §1, §2 and §10 of `02_Aloha_MCP_Tool_Reference.md`. Every parameter description was kept verbatim; only the three repeated 34-tool name lists were compressed into one drift table.

> **Cycle 2 closed the PEER-1 gap.** Every story now has a **dual-client consolidation** — cycle 1's own Definition of Done required a second reviewer for triage and never got one.

> ⚠️ **`03_Aloha_MCP_Findings.md` lives under `Test Guide/`, not at the `Aloha Server/` root.** Earlier revisions cited a root path; every reference in the repo now points at `Test Guide/`. There is no copy at the root.

**Log naming:** `{story-id}_{test-id}_{fixture}_{UTC-timestamp}_{type}.txt`
e.g. `AM-04_T03_FUND500_2026-08-05T105118Z_response.json`

> **Actual practice, 2026-08:** the cycle stored its primary evidence as one markdown file per story per client rather than as separate log files. **A `Test Result/logs/` directory does exist** — 10 raw capture files, used selectively for the bulky or hard-to-quote cases (`KS-1072_special_chars.txt`, `KS-1073_baseline_slices_off.txt`, `KS-1073_malformed_date.txt`, `KS-1074_intraday_direct.txt`, `KS-1075_get_fund_crbm_omit.txt`, and five others). They do **not** follow the naming convention above; they use `{KS-key}_{case}.txt`. Either convention is fine — pick one at the start of the re-test and apply it consistently, and keep saving large responses to file rather than rendering them (§12, and the `fund_analyzer` testing tip in AM-04).

### 7.1.1 Finding IDs — where they live

This plan defines `O1`–`O10` (§3.2) and `AM-01`–`AM-15` (§5.2). **Neither is a Jira key** — real keys are `KS-nnnn`.

Findings discovered *during* execution are numbered `NEW-nn`. They do not appear in Part A or Part B of this file, and should not be retrofitted into them — both are pre-cycle design documents. The canonical index of every finding ID, its severity, its ticket and its status is **`Aloha Server/Test Guide/03_Aloha_MCP_Findings.md`**. Update that file when raising or dispositioning a finding.

~~**As of the 2026-08-11 cycle close the series runs NEW-1…NEW-25** — 24 issued (NEW-3 was never used) … **Next free ID: NEW-26.**~~

**As of the 2026-08-25 cycle-2 close the series runs NEW-1…NEW-42** — **all 42 IDs issued**, 27 filed as bugs, 9 deferred, 5 draft, 1 closed as superseded. **Next free ID: NEW-43.**

**NEW-3 is no longer an empty slot.** It was assigned retrospectively on 2026-08-25 to the KS-1072 special-character finding and filed as [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) — the fix register §6.2 had recommended. **The series is now whole**, so only three of the four known numbering defects remain (two double-assignments and one finding carrying two IDs). All still traced in register §6; do not re-derive them.

**Cycle 2's findings use local labels** — `TLS-1`, `CB-1`, `DASH-1`, `LIST-1`, `ENV-1` and so on — throughout the `2nd Test/` reports. Those are **cycle-local aliases, not a fifth ID namespace.** Each maps to a canonical `NEW-nn` in register §2.

> ⚠️ Never write `https://gendvn.atlassian.net/browse/NEW-nn` or `/browse/AM-nn`. No `NEW` or `AM` project exists in this Jira instance — those links 404. A link-ify pass had produced 52 such dead links across 20 locations in live Jira; they were swept on **2026-08-12**. About 7 remain, all inside comments authored by another QA, deliberately left. See register §6 item 6 and §4.1.

### 7.2 Every test log records

Test ID · UTC timestamp · tester · client name + version · **exact input, copy-pasted not paraphrased** · raw tool JSON or transcript path · expected vs actual · Pass / Fail / Blocked · defect key if failed.

### 7.3 Redaction

Strip before attaching anything to Jira: **JWTs and bearer tokens, account numbers, investor names, individual email addresses, free-text note bodies.** Fund names and fund IDs are fine.

### 7.4 Severity rubric

Use this consistently — it drives what blocks the verdict.

| Severity | Definition | Example from pre-cycle probe |
|---|---|---|
| **S1 Critical** | Data exposed to the wrong user, auth bypassable, or data mutated unexpectedly | O4 if confirmed |
| **S2 High** | A primary tool returns wrong data, or is unusable in normal conditions | O2, O3 |
| **S3 Medium** | Tool works but behaviour is wrong, misleading, or forces workarounds | O1, O5, O7 |
| **S4 Low** | Cosmetic, documentation, or naming inconsistency | O6, O10 |

> **The definitions are canonical; the examples are not.** The right-hand column was written 2026-08-05 as an illustration, before any observation had been executed. Execution moved **O1 → S2** and **O10 → S3**, and **O4 landed at S2 rather than the S1 hypothesised here**, because it fails closed. For the severity actually assigned to any finding, use `03_Aloha_MCP_Findings.md` §5 (O1–O10) and §2 (NEW-nn). Do not cite this table's examples as if they were triage outcomes.
>
> **Severity is not a native Jira field in this project.** It is carried on the bug tickets as labels (`S2` and so on) — which means **a Jira label filter is not a reliable way to count the cycle's S2 bugs.** [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) has no labels at all and shows priority Medium where its eleven siblings show High. It was filed by a different QA (Ha Khoa Dinh) before the labelling convention existed, and the decision on 2026-08-14 was to **leave it as filed and treat it as an independent ticket** — so the gap is permanent by choice, not an oversight to correct. The authority on which findings are S2 is the [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) triage comment and `03_Aloha_MCP_Findings.md`, never a label query. Recorded in register §4.1.

### 7.5 Result cell values

`P` Pass · `F` Fail (defect key in Notes) · `B` Blocked (state blocker) · `S` Skipped (state reason) · `n/a` Not applicable

---

## 8. Stop-and-escalate triggers

**Halt the cycle, notify the service owners immediately, and file an S1:**

- Any fund or record appears that the authenticated user should not be able to see
- Any tool call succeeds **without** authentication
- Any tool mutates data — this cycle authorises **read-only** use only
- A tool returns another user's identity, ratings, or personal data
- Credentials, tokens, connection strings or internal infrastructure detail appear in any response

**Do not investigate further after triggering.** Capture the evidence, redact it, escalate.

---

## 9. Open questions for the service owners

Send before day 1. Q1 and Q2 gate the cycle.

> **Status after the 2026-08-11 cycle.** Four are effectively settled by evidence, three remain genuinely open and are carried into the re-test, and one — Q3 — is now a filed P0 bug rather than a question.
>
> | Q | Topic | Status after the cycle |
> |---|---|---|
> | **Q1** | Which environment | ⚪ **No written answer recorded.** The cycle proceeded read-only against Production. If the re-test also runs against Production, get the confirmation in writing this time — §10 criterion 1 makes it an entry gate |
> | **Q2** | Confirm read-only | ⚪ **No written answer recorded.** Independently re-established by evidence: the schema audit found 0 write-capable tools among 34, and no tool mutated data during the cycle |
> | **Q3** | Is identity meant to reach the service | 🔴 **Open — and now a filed defect.** [KS-1094](https://gendvn.atlassian.net/browse/KS-1094), P0. Confirmed on both clients, 5+ times, and still reproducing 2026-08-12. The *question* still needs an owner answer: is per-user scoping intended to work at all, and if not, what is the authorisation model? |
> | **Q4** | Does `fund_analyzer.start_date` scope data | ✅ **Answered by evidence — it does not.** Confirmed as O2 and filed inside [KS-1085](https://gendvn.atlassian.net/browse/KS-1085). Inverted ranges are also accepted silently. What remains for the owners is intent, not fact |
> | **Q5** | Intended cap on `fund_analyzer` size | ✅ **Answered by evidence — no cap exists**, at the tool or catalog level. Filed as [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) (single-tool) and [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) (catalog-wide byte cap) |
> | **Q6** | Are the duplicate aliases intentional | 🟡 **Open.** O5 confirmed: three alias pairs, six catalog entries, three behaviours. QA's recommendation from KS-1082/KS-1083 is to hide the aliases from the tool list. Awaiting an owner ruling |
> | **Q7** | Is `/aloha/sse` decommissioned | 🟡 **Open.** O8 reproduced — the route still answers 401, not 404 |
> | **Q8** | Expected tool count for `0.9.5` | ⚪ **Unanswered.** The 34-tool baseline held exactly across 08-05, 08-06 and 08-11, so it is a *de facto* drift baseline; an owner confirmation would make it a real one |
> | **Q9** | Which clients must be supported | ⚠️ **Overtaken by events.** The cycle ran on **Cursor + Claude Code**, not Claude Code + Antigravity as assumed here. Antigravity was excluded from the acceptance criteria because it self-reported an `mcp-remote` transport, violating AC1's native-HTTP requirement. Confirm the supported client list before the re-test |
> | **Q10** | PKCE `plain` / open registration | 🟡 **Open — question added 2026-08-14.** See below |
>
> ⚠️ **Q10 did not exist, and two documents assumed it did.** Both Part B (AM-11) and `Test Result/KS-1066 …Report.md` §3 cite *"plan §9 Q6"* as the owner question covering **O9** (PKCE `plain`, open `/register`). Q6 is the alias question — this plan had no question covering O9 at all. Q10 below fills the gap. Existing numbers are unchanged so other documents' citations of Q1–Q9 stay valid; only the O9 → "Q6" citations should be re-pointed at **Q10**.

> ### Status after cycle 2, 2026-08-25
>
> **Q3, Q7 and Q10 have now been blocked on an owner ruling since 2026-08-05 — through two full cycles.** Three [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) criteria cannot close without them. **Getting these three answered in writing is a prerequisite for a third cycle, not an optional nicety.**
>
> | Q | Change since 2026-08-14 |
> |---|---|
> | **Q3** | Still open, still a filed defect — [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) reproduces unchanged on `0.9.7`. **Now compounded:** the token *does* carry `upn` and `unique_name`, so identity is dropped **between gateway and service**, not missing from the token. See register NEW-28 |
> | **Q6** | Still open. O5's three alias pairs unchanged on `0.9.7` |
> | **Q7** | Still open. O8 unchanged |
> | **Q8** | ⚠️ **Answered by events, not by an owner — and the answer is that drift happened.** The 34-tool count did *not* hold: `0.9.7` serves 35. An owner-confirmed expected count is now more valuable, not less |
> | **Q10** | Still open — and **escalated**. O9's PKCE `plain` and open `/register` are now sub-items of a filed security bug, [KS-1133](https://gendvn.atlassian.net/browse/KS-1133), alongside the more serious finding that the endpoint accepts a **Microsoft Graph-audienced token carrying `Files.Read.All`** (register NEW-28). Cycle 2 still did **not** POST to `/register`, and a 50-request burst produced no 429 — so rate limiting remains unevidenced |
>
> **One question worth adding for a third cycle (Q11):** is the OAuth scope meant to include `offline_access`? The authorization server advertises a `refresh_token` grant it never provisions, which is why sessions die after 75 minutes — register NEW-29, [KS-1134](https://gendvn.atlassian.net/browse/KS-1134). It is the highest-value fix in the batch and the answer determines whether it is a client or a server change.

> **Q1 — Which environment should QA test against?** 🔴 *blocking*
> Only one URL is known: `https://mcp.conceptia.com/aloha/mcp`. Is there a separate Dev or staging endpoint? If Production is the only option, please confirm in writing that QA may run read-only tests against it.
>
> **Q2 — Confirm the tool surface is read-only.** 🔴 *blocking*
> Our schema audit of all 34 tools found no write capability. Please confirm no tool can mutate fund, rating or reference data — including indirectly via `get_data` or the model tools.
>
> **Q3 — Is user identity meant to reach the service?**
> `get_user_info` reports no user email in request headers despite a completed OAuth session, and the user-scoped rating tools document a fallback to `MCP_DEFAULT_USER_EMAIL`. Is per-user scoping intended to work today? If so, this is a defect. If not, what is the intended authorisation model? *(See O4 — highest-priority question in this list.)*
>
> **Q4 — Is `fund_analyzer.start_date` meant to scope returned data?**
> It is the tool's only required parameter, yet returned series span back to 1995 regardless. Is it intended to filter the payload, or only the computed metrics?
>
> **Q5 — Is there an intended cap on `fund_analyzer` response size?**
> One fund with all optional slices disabled returned ~614 KB.
>
> **Q6 — Are the duplicate tool aliases intentional?**
> `search_funds`/`Search_Funds`, `rating_detail`/`get_rating_details`, `rating_summary`/`get_rating_summary`. If they exist for backward compatibility, can the duplicates be hidden from the tool list?
>
> **Q7 — Is the legacy `/aloha/sse` route decommissioned?**
> It answers 401, not 404, so it is still routed.
>
> **Q8 — What is the expected tool count for build `0.9.5`?**
> Confirming the intended number turns our inventory into a real drift baseline.
>
> **Q9 — Which MCP clients must be supported?**
> This plan assumes Claude Code plus Antigravity. Confirm or extend.
>
> **Q10 — Is PKCE `plain` still advertised deliberately, and is open dynamic registration intentional?** *(added 2026-08-14 — covers O9, which no earlier question addressed)*
> Authorization-server metadata advertises PKCE **`plain`** alongside `S256`, and `/register` is open with `token_endpoint_auth_methods_supported: ["none"]`. QA reproduced both but did **not** POST to `/register`. Can `plain` be dropped? Is open registration intentional, and is it rate-limited? This is the O9 question that AM-11 (KS-1080) and the findings report both mis-cite as "§9 Q6".

---

## 10. Entry criteria

The cycle may start when:

| # | Criterion | Cycle 1 | Cycle 2 |
|---|---|---|---|
| 1 | Q1 and Q2 answered in writing | ❌ Not met — ran anyway | ❌ Not met — ran anyway |
| 2 | At least two QA have Azure AD accounts with Aloha access | ❌ **Never met** | ❌ **Never met** |
| 3 | Epic and all 15 stories created in Jira with dependencies linked | ✅ Met | ✅ Met (reused) |
| 4 | Test fixtures (§4) confirmed still valid | ✅ Met | ✅ Met — fund 500 re-confirmed |

> ⚠️ **Criterion 2 has never been met, in either cycle, and it blocks a real test.** [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s S1 gate — the two-account comparison that would demonstrate whether user scoping works or is shared — could not run for a **second** time. *"No S1"* therefore means **not demonstrated**, never **ruled out**.
>
> **Provisioning the account today still proves nothing.** Under O4 / [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) both accounts return empty, so the comparison cannot distinguish correct scoping from shared scoping. **The order is: fix KS-1094 → provision the second account → compare.** Doing it in any other order wastes the test.
>
> **Criterion 1 has now failed to hold twice.** Two cycles have started with no written answer to either blocking question. Either enforce the gate or delete it — a gate that never holds is worse than no gate, because it implies an assurance nobody actually has.

---

## 11. Exit criteria

The cycle may close, and a verdict be issued, when **all** hold:

| # | Criterion | Cycle 1 — 2026-08-11 (`0.9.5`) | Cycle 2 — 2026-08-25 (`0.9.7`) |
|---|---|---|---|
| 1 | ≥2 MCP clients connected via OAuth, no token paste (AM-01) | ✅ Met — Cursor + Claude Code | ⚠️ **Partial** — connected, but **sessions die after 75 min** and both testers lost theirs mid-cycle (NEW-29) |
| 2 | All tools inventoried, classified, and stored as the drift baseline (AM-02) | ✅ Met — 34 | ✅ Met — **35**, `Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| 3 | Every tool in the catalog either smoke-tested or explicitly deferred with a reason (AM-05…AM-09) | ✅ Met | ✅ Met |
| 4 | All ten pre-cycle observations O1–O10 dispositioned | ✅ Met — all ten **confirmed** | ✅ Re-checked — O7 now **fixed**; O4, O5, O8, O9, O10 unchanged |
| 5 | Smoke pass rate ≥ 80% of non-`n/a` cells (AM-05…AM-09) | ❌ **Not met — ≈73%** | ❌ **Not met — ≈57%** (Cursor, 30 tools) / **≈63%** (Claude, 35 tools). Different scopes, same side of the line |
| 6 | Auth, transport and session behaviour verified (AM-11) | ✅ Met | ❌ **Not met** — TLS 1.0/1.1 accepted (NEW-27), Graph-audience token accepted (NEW-28), session durability fails (NEW-29) |
| 7 | Every failure has a filed, linked defect with a severity (AM-14) | ✅ Met — 12 bugs, KS-1085…KS-1096 | ✅ Met — **18 bugs, KS-1132…KS-1149** |
| 8 | Evidence pack assembled and redacted (AM-15) | ✅ Met | ✅ Met — 15 dual-client consolidations |
| 9 | Verdict issued | ✅ Met — **FAIL** | ✅ Met — **FAIL**, both clients independently |

> **Read the second FAIL correctly.** Six of the twelve cycle-1 bugs verify **fixed**, and the remediation is real — `fund_analyzer`'s all-slices-off payload went from 613 KB to ~30 lines. Three things block a pass, and only one of them is about features:
>
> 1. **Sessions last 75 minutes** with no refresh token (NEW-29) — the highest-value fix.
> 2. **`smpublic_dashboard` fails on every call** (NEW-30) — a regression, most likely introduced by the very fixes that closed KS-1085/1086/1088.
> 3. **TLS 1.0 and 1.1 are accepted** (NEW-27) — the criterion cycle 1 could not measure at all.
>
> **The verification result worth repeating:** two testers verified all twelve filed bugs **blind**, then checked the Jira status board. The correlation is **exact** — all six *Development Complete* verify fixed or improved, all six *In Progress* verify still reproducing. No false positives in either direction.

### 11.1 Verdict guidance

- **Pass** — no S1 or S2 open; smoke pass rate ≥ 80%; auth clean
- **Pass with findings** — usable, but named S2/S3 defects remain open with tickets filed
- **Fail** — any **S1** confirmed, or any stop-and-escalate trigger fired, or smoke pass rate < 80%

**An S1 on O4 (user scoping) is an automatic Fail** regardless of every other result.

> **How this resolved, 2026-08-11: FAIL on the pass rate — no S1 was confirmed.**
>
> **No stop-and-escalate trigger fired.** O4 was confirmed but rated **S2**: identity never reaches the service, and user-scoped ratings therefore fail **closed** — an empty result plus an explicit "no identity" message — rather than serving one caller another caller's data. The automatic-Fail clause above is written for a *confirmed shared-identity leak*; that is not what was found. Had ratings returned a different real user's data, this would have been S1 and the verdict would carry that label. It does not.
>
> **The verdict rests on criterion 5 alone.** Everything else passed. Note what that means for the re-test: the bar is a *rate*, and 12 S2 bugs were filed while eight of nine criteria were met.
>
> **Adoption recommendation issued with the verdict:** no wider team adoption; **limited pilot yes**, but only under the KS-1081 safe-usage guardrails (always pass `fund_id`/`fund_ids`; ~~do not expect the `include_*` slice flags to shrink a `fund_analyzer` response~~; budget 90–120 s timeouts on all-funds CRBM calls); and a **follow-up security cycle: yes** — identity forwarding, a ratings re-test once O4 is fixed, O8/O9 auth hardening, and stack-trace sanitisation re-verification.
>
> ⚠️ **One line of that guidance is now false — do not republish it.** *"Do not expect the `include_*` slice flags to shrink a `fund_analyzer` response"* was true on `0.9.5` and is **wrong on `0.9.7`**: all-slices-off went from **613 KB to ~30 lines**, with the omission explicitly stated rather than silent. The line now discourages a control that works. Both clients flagged it independently — `Test Result/2nd Test/KS-1081 2nd Test Result.md` §8. Correct it before reusing the guardrails anywhere.

> ### Cycle-2 recommendation, 2026-08-25
>
> **Limited pilot only — unchanged, but for a different reason.** The functional case is **stronger** than cycle 1; what blocks wider adoption is **session durability, not features**.
>
> **Security pass before any wider rollout**, covering: the TLS floor, token audience, PKCE `plain` and open registration, stack-trace sanitisation, and the two-account ratings comparison once [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) is fixed.
>
> **Add a regression column to the next triage.** NEW-30 was caught only because both testers went beyond the filed bugs. A re-test that verifies only the open ticket list would have missed a High regression in the tool the catalog is built around.
>
> **Remediation priority as filed:** **P0** KS-1094, KS-1095 · **P1** KS-1085, KS-1086, KS-1087, KS-1089, KS-1090, KS-1096 · **P2** KS-1088, KS-1091, KS-1092, KS-1093 · **P3** the deferred S3/S4 set in the KS-1083 triage sheet.
>
> Full detail: `Test Guide/KS-1066 All Findings and Bugs Report.md` §1 — the frozen cycle-1 compilation, now carrying cycle-2 status annotations.

---

## 12. Risks

| Risk | Impact | Mitigation | Outcome 2026-08 |
|---|---|---|---|
| Testing runs against Production | Medium | Read-only only; no write tool exists; escalate on any mutation | **Materialised, no harm.** Ran read-only against Production throughout; nothing mutated, no escalation trigger fired |
| Large payloads exhaust client context mid-test | High | Disable optional slices by default; save raw responses to file and analyse structurally rather than reading in full | **Materialised.** The mitigation held, but only because testers applied it — and note it is *not sufficient*: disabling all seven `fund_analyzer` slices still returns ~585–638 KB (O3). Post-cycle probes deliberately avoided the known payload bombs |
| Single tester, single client masks client-specific defects | Medium | Two clients mandatory in AM-01; AM-12 compares them | **Mitigation paid off** — caught NEW-19, a Cursor-only timeout on a call Claude Code completes |
| Fixtures drift as fund data changes | Low | Re-confirm §4 at cycle start | **Under-rated — raise to Medium.** Fund 500 held, but the ambiguous-query decoy ranking changed between days (4874 → 986). Re-confirm at cycle start *and* do not assert on a specific decoy id |
| Q1/Q2 unanswered, cycle starts anyway | High | Hard entry gate — do not start AM-01 without them | **Gate did not hold.** The cycle ran with no written answer recorded for either. No harm resulted, but the gate was nominal — enforce it or drop it |
| *(new)* No repeatable test asset exists | High | — | **Materialised.** The whole cycle was manual transcript capture at ≈14.5 person-days, so the re-test costs the same again. Report §7.5 recommends scripting the 34-tool smoke pass; a script carrying the window-scoping and oracle assertions would have caught the post-cycle findings automatically. Note ~20 minutes of manual probing after cycle close produced **five** new findings (NEW-21…NEW-25) plus two amendments to filed bugs — the cycle's coverage was thinner than 14.5 days suggests |

---
---

# PART B — Ticket Drafts and Jira Mapping

---

## Draft ID ↔ Jira key mapping

| Draft ID | Jira Key | Story | Cycle verdict |
|---|---|---|---|
| Epic | [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) | Aloha MCP - QA verification cycle | **FAIL** |
| AM-01 | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | Connect two MCP clients and complete OAuth | Pass with findings |
| AM-02 | [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) | Capture tool inventory and audit catalog quality | Pass with findings |
| AM-03 | [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) | Verify fund search and resolution correctness | Pass with findings |
| AM-04 | [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | Verify `fund_analyzer` parameter handling and payload scoping | **FAIL** |
| AM-05 | [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) | Smoke-test returns and performance tools | **FAIL** |
| AM-06 | [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) | Smoke-test benchmark and CRBM tools | Pass with findings |
| AM-07 | [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) | Smoke-test fee, IR and liquidity model tools | Pass with findings |
| AM-08 | [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) | Verify ratings tools and user-scoping behaviour | **FAIL (O4)** |
| AM-09 | [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) | Verify datalake introspection tools | **FAIL** |
| AM-10 | [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) | Verify error quality and LLM-oriented failure handling | **FAIL** |
| AM-11 | [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | Verify authentication, TLS, transport and session behaviour | Pass with findings |
| AM-12 | [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) | Verify payload limits and client compatibility | Pass with findings |
| AM-13 | [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) | Assess agent usability and tool selection | Pass with findings |
| AM-14 | [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) | Triage findings and file defects | Pass |
| AM-15 | [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) | Assemble evidence pack and issue QA verdict | Pass (deliverable) |
| AM-16 | [KS-1184](https://gendvn.atlassian.net/browse/KS-1184) | Datalake tool input validation (3rd cycle) | **Pass** on `0.9.17` (2026-10-29), all 5 ACs. Cycle 3 FAIL (SQLI-1) fixed by KS-1181 |
| AM-17 | [KS-1185](https://gendvn.atlassian.net/browse/KS-1185) | Datalake payload discipline and error hygiene (3rd cycle) | **Pass** on `0.9.17` (2026-10-29), both clients. AC1 (KS-1092 row cap) accepted on dev test; `show_schemas` unknown-catalog leak remains under KS-1095 |
| AM-18 | [KS-1186](https://gendvn.atlassian.net/browse/KS-1186) | Datalake access scoping (3rd cycle) | **FAIL** on `0.9.18` (2026-10-30): AC1 pass (SQLI-1 fixed); AC2 fail, datalake session user is not the caller; AC3 not tested. PO ruling pending |

**AM-16…AM-18 added 3rd cycle (2026-09-29)** for the four datalake tools exposed on build `0.9.11`. Children of KS-1066, assigned Bình. These draft IDs are governed like AM-01…AM-15 — do not reuse the numbers.

Confirmed 2026-08-07 by fetching all 16 issues directly from Jira (`gendvn.atlassian.net`, cloud id `a5cab9f1-9fa7-40f1-9025-cd77c2fdcfb4`) and matching summaries verbatim against the drafts below. Verdicts added 2026-08-14 from `Test Result/KS-1066 …Report.md` §5, itself compiled by reading all 27 live issues under the epic.

### Bugs filed by cycle 1 — 12

Filed under AM-14 (KS-1083); none existed when this file was drafted. Full detail in the report §2; canonical finding-ID mapping in `03_Aloha_MCP_Findings.md` §2.

> **Cycle-2 verification, 2026-08-25 — six of these twelve verify fixed.** Both testers verified all twelve **blind**, then checked the Jira board: **the correlation is exact.** All six at *Development Complete* verify fixed or improved; all six at *In Progress* verify still reproducing.
>
> | Verdict | Bugs | Action |
> |---|---|---|
> | **Verified fixed** | KS-1085, KS-1086, KS-1087, KS-1088, KS-1090 | **Close** — all five still carry `resolution: null` |
> | **Reported defect gone, tool still returns nothing** | KS-1089 | **Re-scope, do not close** |
> | **Still reproducing** | KS-1091, KS-1092, KS-1093, KS-1094, KS-1095, KS-1096 | Stay open |
>
> ⚠️ **[KS-1086](https://gendvn.atlassian.net/browse/KS-1086)'s title describes the old defect.** *"search_term overrides fund_id"* is no longer current behaviour — `fund_id` now wins and the response reports the decision via `search_term_ignored: true`. **Anyone verifying by title will misread it.**
>
> ⚠️ **[KS-1092](https://gendvn.atlassian.net/browse/KS-1092): use the right evidence.** The `fund_manager` case (**696 rows**) is *below* the 1000-row cap, so `truncated: false` is correct there — attaching it would look like a false positive. **Use the unfiltered `fund_ror` case**, which returns exactly 1000.

| Key | Summary | Priority |
|---|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | `fund_analyzer` silently picks top hit on ambiguous `search_term` and crashes instead of disambiguating (O1+O2+O3) | Medium ⚠️ |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | `fund_analyzer` `search_term` overrides an explicit valid `fund_id` | High |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `get_fund_returns` returns silent empty success for invalid `fund_id` | High |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | `fund_analyzer` accepts malformed dates without validation | High |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | `intraday_fund_returns` returns all zeros (non-functional) | High |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `get_benchmark_history` silent empty when a name is used instead of `bbg_id` | High |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | `get_fee_model_defaults` fields do not compose into `fee_model` | High |
| [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | `get_data` `truncated` flag false when the 1000-row cap is hit | High |
| [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | No payload byte cap on omit-filter and wide `get_data` responses | High |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | OAuth identity not forwarded — ratings fail-closed (O4) | High |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | `describe_table` invalid input leaks Trino/MongoDB stack traces | High |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | `calculate_drawdown` headline metrics ignore the requested date window | High |

All twelve are **S2 High** by the plan's rubric. ⚠️ **KS-1085 is the odd one out in Jira, and stays that way by decision.** It carries **no labels at all** and priority **Medium**, where the other eleven carry `S2`/`MCP-Aloha`/`AM-14` and priority High. It was filed by a different QA (Ha Khoa Dinh, who is also its assignee) before the labelling convention existed. **Decision 2026-08-14: treat KS-1085 as an independent ticket and leave its metadata alone.** Consequence to remember: **a Jira `labels = S2` filter returns 11 bugs, not 12** — use the [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) triage comment or `03_Aloha_MCP_Findings.md` as the authoritative set. Recorded in register §4.1.

### Scope decision 2026-08-14 — Option 2: the bugs stay under KS-1066

The 12 bugs were **not** split into a separate remediation epic. KS-1066 keeps them and stays open through remediation. Because its four original acceptance criteria are pure *verification* criteria — all satisfiable while 12 bugs sit open — the epic would otherwise have had **no defined close trigger**. Its description now carries two sets:

- **Part A — verification.** The original four, with outcomes recorded.
- **Part B — remediation and re-test.** New, and the actual close trigger: a build later than `0.9.5`, all 12 bugs resolved or owner-deferred, KS-1096/KS-1088 verified against their *amended* scope, NEW-21…NEW-25 dispositioned, the re-test executed, and plan §9 Q1/Q2/Q3/Q6/Q7/Q10 answered in writing.

> **Part B progress, 2026-08-25.** Three of six conditions met:
>
> | Condition | State |
> |---|---|
> | A build later than `0.9.5` | ✅ **`0.9.7`**, deployed 2026-08-14 |
> | The re-test executed | ✅ Cycle 2, 2026-08-20 → 25, all 15 stories, dual-client |
> | KS-1088 verified against its amended scope | ✅ **Fixed** — both dates now carry a `pattern` and real calendar validation |
> | All 12 bugs resolved or owner-deferred | ❌ **6 of 12.** Five to close, KS-1089 to re-scope, six still reproducing |
> | KS-1096 verified against its amended scope | ❌ **Still reproducing, and worse inside `fund_analyzer`** — a declared 12-period envelope reporting a 2008 max drawdown and 55 down months |
> | NEW-21…NEW-25 dispositioned | ⚠️ **Partial** — NEW-22 filed as [KS-1138](https://gendvn.atlassian.net/browse/KS-1138), NEW-25 confirmed but its ticket wording is wrong (see [KS-1100](https://gendvn.atlassian.net/browse/KS-1100)); NEW-21, NEW-23, NEW-24 still need an owner ruling |
> | Plan §9 questions answered in writing | ❌ **None.** Q3, Q7 and Q10 have been open since 2026-08-05 |
>
> **The epic cannot close yet, and cycle 2 added 18 more bugs to Part B's first condition.**

### Tickets created 2026-08-14

| Key | Type | Parent | Purpose |
|---|---|---|---|
| [KS-1098](https://gendvn.atlassian.net/browse/KS-1098) | Epic | — | Re-test cycle against a remediated build. Carries the five revisions from report §7. **Links `blocks` → KS-1066**, giving that epic its close trigger |
| [KS-1099](https://gendvn.atlassian.net/browse/KS-1099) | Story | KS-1098 | Script the 34-tool smoke pass as a repeatable asset. Do this *before* the re-test executes. ⚠️ **Not done — cycle 2 ran manually again, and the scope is now 35 tools.** Update the title and scope before picking it up |
| [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | Story | KS-1066 | Two-client confirmation of NEW-21…NEW-25, then file or dismiss. They are single-client drafts and must not be filed as-is |

All three assigned to Bình Hà Khoa.

### Acceptance criteria annotated in Jira — all 15 stories + the epic, 2026-08-14

Every story's acceptance criteria in Jira now carry a per-criterion outcome. **Convention:** `[x]` = *executed and result recorded*, **not** *passed* — each line carries an inline `PASS` / `FAIL (ticket)` / `PARTIAL` / `NOT EVIDENCED` tag. Blanket-ticking was rejected deliberately: on a FAIL story it would have hidden the failure behind a row of green boxes, exactly when a reviewer most needs to see it.

**Gaps the pass surfaced — none of these were visible from the consolidated comments alone:**

| Story | Gap |
|---|---|
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) | **The S1 gate was never tested.** The two-QA-account comparison that would demonstrate shared-identity scoping could not run — a second Azure AD account was never available. Both accounts would have returned empty anyway under O4, so the test could not have distinguished correct scoping from shared scoping. *"No S1"* means **not demonstrated**, not **ruled out** |
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | Root cause of the above — one QA account for the whole cycle. Also the `AC5-gap`: no timed restart log was ever captured |
| [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) | Two confirmed defects never filed — `smpublic_main_v3`/O10 (its own AC requires a defect) and the `list_tables` raw Python error |
| [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) | Its own criterion reads *"no **error** contains raw SQL"* — NEW-23's SQL echo appears on **success**, so it slips the wording. Widen to "no response" |
| [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | TLS 1.0/1.1 rejection never verified (Schannel limitation); revoked-session path never tested; no 429 ever observed under burst |
| [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | 6 of 15 criteria failed; `end_date` default and type-coercion never evidenced; per-slice size table never recorded |
| [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) | AC cites a "64-column" cap; the live allowlist is **31**. Row cap never actually reached on this table |
| [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) | No complete 34-tool byte table; 4 of 6 omit-filter tools measured |
| [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) | Triage had **no second reviewer** — the Claude write-up was absent at consolidate time. Deferred-finding reasons exist only in the repo, never in Jira |
| [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) | Verdict published but **never evidenced as circulated to the service owners** — while six owner questions remain unanswered |

**Antigravity's results diverge, and lean lenient.** It graded [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) **100% PASS** where Cursor and Claude Code both found FAIL; called [KS-1075](https://gendvn.atlassian.net/browse/KS-1075)'s silent-empty defect *"handled without server error"*; and contradicted the O6 type-inconsistency finding on [KS-1072](https://gendvn.atlassian.net/browse/KS-1072). Its comments are retained on the tickets for the record and marked as not counted.

**Dead links re-verified 2026-08-14** — still live in Ha Khoa Dinh's comments on KS-1071 (`AM-12`), KS-1075 (`AM-12` ×2), KS-1078 (`NEW-16`, `NEW-17`) and KS-1081 (`NEW-19`). Still needs his permission.

### Remediation status — live check 2026-08-24

~~**No new build had shipped as of the last `health_check` (2026-08-12, still `0.9.5`)**, so nothing is re-verified yet.~~ **Superseded.**

**Build `0.9.7` shipped 2026-08-14T08:24:34Z and has not restarted since** — verified four times across cycle 2, with elapsed uptime matching elapsed wall time to 0.0 s over five days. **Every cycle-2 finding therefore describes the live server exactly; nothing needs re-verification before acting on it.**

The six bugs `quan` took to *In Progress* — KS-1091, KS-1092, KS-1093, KS-1094, KS-1095, KS-1096, both P0s included — **all still reproduce**. The six left at *Development Complete* all verify fixed or improved. See the verification table under §Bugs filed by cycle 1.

> ⚠️ ~~**Two confirmed defects still have no ticket.**~~ **Both filed 2026-08-25** — [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) (`smpublic_main_v3` / O10, which [KS-1078](https://gendvn.atlassian.net/browse/KS-1078)'s own AC required) and [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) (`list_tables` raw Python error). **The KS-1066 description still lists both under *Known gaps carried openly* and should be updated.**

### Bugs filed by cycle 2 — 18

Filed 2026-08-25 under [KS-1066](https://gendvn.atlassian.net/browse/KS-1066), all assigned to Bình Hà Khoa, status *To Do*. Labels: `MCP-Aloha` · severity (`S2`/`S3`/`S4`) · `retest-2026-08` · plus `security` / `regression`. Canonical finding IDs are **NEW-27…NEW-42** in `03_Aloha_MCP_Findings.md` §2; the drafts and their evidence are in `Test Result/2nd Test/_Jira comment drafts.md`.

| Key | Summary | Sev |
|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | Server accepts TLS 1.0 and TLS 1.1 | **S2 · security** |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | Endpoint accepts a Microsoft Graph audience token carrying `Files.Read.All` | **S2 · security** |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | No refresh token persisted — session dies after 75 minutes | **S2** |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | `smpublic_dashboard` fails on every `fund_analyzer` call (V2 and V3) | **S2 · regression** |
| [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | `get_cambridge_benchmarks` `as_of_date` documented optional but required | **S2** |
| [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | `get_cambridge_benchmarks` `limit` ignored — 550 rows for `limit=2` | **S2** |
| [KS-1138](https://gendvn.atlassian.net/browse/KS-1138) | `search_crbm_index` starves search phrases under any limit | **S2** |
| [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | `get_cambridge_benchmarks` exact-match params have no discovery path | S3 |
| [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) | `list_tables` returns raw Python `"unhashable type: 'dict'"` | S3 |
| [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) | `smpublic_main_v3` non-functional over MCP (Flask request context) | S3 |
| [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | `Search_Funds` returns 320 irrelevant funds for special characters | S3 |
| [KS-1143](https://gendvn.atlassian.net/browse/KS-1143) | `period_months` silently discards explicit `start_date`/`end_date` | S3 |
| [KS-1144](https://gendvn.atlassian.net/browse/KS-1144) | `Search_Funds` omits `manager_name` | S3 |
| [KS-1145](https://gendvn.atlassian.net/browse/KS-1145) | `query_fund_manager` allowlist error no longer lists column names | S3 · regression |
| [KS-1146](https://gendvn.atlassian.net/browse/KS-1146) | Success message returned in the `error` field on top/bottom funds | S3 |
| [KS-1147](https://gendvn.atlassian.net/browse/KS-1147) | `fee_model` slice fails with a `.dt` accessor error on the default call | S3 |
| [KS-1148](https://gendvn.atlassian.net/browse/KS-1148) | Omitted `fund_analyzer` component counted as failed — `success_rate 0.0` | S4 |
| [KS-1149](https://gendvn.atlassian.net/browse/KS-1149) | `equity_beta` unbounded — 665 funds, 72 KB, no `limit` | S3 |

**Four of these were found in cycle 1, deferred without a ticket, and re-found from scratch by cycle 2 at full cost** — KS-1140, KS-1142, KS-1143 and KS-1144. Nothing in Jira recorded they were already known. **Deferring is fine; deferring without a register row and a ticket is what makes the work repeat.**

**[KS-1138](https://gendvn.atlassian.net/browse/KS-1138) closes NEW-22's line on [KS-1100](https://gendvn.atlassian.net/browse/KS-1100)** — that story's own AC requires confirmed findings to be filed as bugs under this epic. **KS-1100 stays open** for NEW-21, NEW-23, NEW-24 and NEW-25.

**Remediation priority as filed:** **P0** KS-1094, KS-1095 · **P1** KS-1085, KS-1086, KS-1087, KS-1089, KS-1090, KS-1096 · **P2** KS-1088, KS-1091, KS-1092, KS-1093 · **P3** the deferred S3/S4 set in the KS-1083 triage sheet.

> **Two bugs need re-scoping before anyone picks them up** — a fix matching the current ticket wording would leave the defect partly live:
> - **[KS-1096](https://gendvn.atlassian.net/browse/KS-1096)** reads *"headline metrics reference dates outside the window"*. Live re-test shows **every statistic except `total_periods`** is computed over the fund's full 348-month history. Correcting only the date fields would leave `number_down_months`, `top_3_losses` and the drawdown magnitudes wrong.
> - **[KS-1088](https://gendvn.atlassian.net/browse/KS-1088)** has a root cause now identified: `start_date`/`end_date` carry **no `pattern`** constraint while their `custom_*` siblings all do. It merges with the deferred NEW-10 as one fix — and a regex alone is insufficient, since `2026-13-45` matches it and needs a server-side calendar check.
>
> Both amendments are recorded in `03_Aloha_MCP_Findings.md` §4.

> ⚠️ **Dead draft-ID links in live Jira — sweep complete 2026-08-12.** Pasting draft IDs verbatim from this file produced links like `[AM-12](https://gendvn.atlassian.net/browse/AM-12)` and `[NEW-5](https://gendvn.atlassian.net/browse/NEW-5)` in live issues. No Jira project is keyed `AM` or `NEW`, so those URLs 404. This file's inline references are correct (mapped to the real `KS-xxxx` keys throughout).
>
> **Full sweep, 2026-08-12 — complete.** All 28 issues under the epic were scanned, descriptions **and** comments. **52 dead `browse/NEW-nn` / `browse/AM-nn` links were removed from 20 locations.** Where a finding has a real ticket the reference now points at it (NEW-7→KS-1089, NEW-8→KS-1096, NEW-11→KS-1090, NEW-12/13→KS-1091, NEW-15→KS-1094, NEW-16→KS-1095, NEW-17→KS-1092, AM-12→KS-1081, AM-05…AM-09→KS-1074…KS-1078). Deferred findings with no ticket (NEW-6, 9, 14, 18, 19, 20) are now plain text marked *deferred*.
>
> **Previously listed as outstanding, now resolved:** KS-1086's `browse/NEW-5` — removed. KS-1081's three links and KS-1088's `browse/NEW-4` — confirmed corrected.
>
> **Scanned and clean, no change needed:** KS-1070, KS-1071, KS-1072, KS-1073, **KS-1084**, KS-1085, KS-1087, KS-1093.
>
> ✅ **That contradiction is closed — do not re-raise it.** An earlier revision flagged **KS-1084**'s description as possibly carrying a literal `[AM-12](…/browse/AM-12)`, contradicting report §4.3's "clean" verdict. **KS-1084's live description was read directly on 2026-08-14 and is clean** — its safe-usage bullet correctly links [KS-1081](https://gendvn.atlassian.net/browse/KS-1081). §4.3 is right; **report §7's closing recommendation is stale.** No action needed. Recorded in `03_Aloha_MCP_Findings.md` §4.1.
>
> **~7 dead links remain, deliberately left:** all inside comments authored by another QA (Ha Khoa Dinh) — KS-1071 `20722`, KS-1075 `20747`, KS-1076 `20748`, KS-1078 `20750`, KS-1081 `20753`. Editing another person's comment was judged out of scope. Raise with them, or authorise a second pass. Tracked in `03_Aloha_MCP_Findings.md` §4.1.

> **Where `NEW-nn` findings live:** this file defines only the draft story IDs `AM-01`–`AM-15`. Findings raised *during* execution are numbered `NEW-nn` and are indexed in **`Aloha Server/Test Guide/03_Aloha_MCP_Findings.md`** — not here, and not in the plan. Both Test Guide files are pre-cycle design documents and should not be retrofitted with execution findings; what they carry is **status only**.
>
> ⚠️ **Path correction:** this note previously cited `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md`. **There is no copy at the `Aloha Server/` root** — the file lives under `Test Guide/`. Same error appears in `Test Result/KS-1066 …Report.md` in three places; that report is cycle-scoped and frozen, so it was not corrected.
>
> **Cycle 2 uses local labels** — `TLS-1`, `CB-1`, `DASH-1`, `LIST-1`, `ENV-1`, `FEE-1`, `BETA-1` — throughout the `2nd Test/` reports. Those are **cycle-local aliases, not a fifth ID namespace**; each maps to a canonical `NEW-nn` in register §2. The series now runs **NEW-1…NEW-42, all issued**; next free is **NEW-43**.

---

## How to create this in Jira

1. Create the **Epic** (§ Epic below). — ✅ done, [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
2. Create all 15 stories as children of that Epic. — ✅ done, see mapping table above
3. Link dependencies with **"is blocked by"** per the table in §Dependency links. — confirmed present on the issues checked this cycle (KS-1070–1084 all show `is blocked by` links in Jira)
4. Apply labels to every issue. — ✅ all 15 stories verified carrying `aloha-mcp`, `qa`, `verification-2026-08` (live check 2026-08-14). **Bugs use a different label set** (`S2`, `MCP-Aloha`, `AM-14`) and KS-1085 carries none — left that way by decision, see the bug table above
5. ~~Replace the draft IDs `AM-01 (KS-1070)`…`AM-15 (KS-1084)` in the Test Result folder with the real Jira keys once assigned.~~ **Done** — every `Aloha Server/Test Result/*.md` file already cites its real Jira key alongside the draft ID.

### Definition of Done — applies to every story

Checklist executed · evidence stored under `Aloha Server/Test Result/` · all evidence redacted per plan §7.3 · result peer-reviewed by one other QA · every failure has a linked defect with a severity · sign-off recorded in the QA tracker.

### Dependency links

| Story | is blocked by |
|---|---|
| AM-02 (KS-1071) | AM-01 (KS-1070) |
| AM-03 (KS-1072) | AM-02 (KS-1071) |
| AM-04 (KS-1073) | AM-03 (KS-1072) |
| AM-05 (KS-1074) | AM-02 (KS-1071) |
| AM-06 (KS-1075) | AM-02 (KS-1071) |
| AM-07 (KS-1076) | AM-02 (KS-1071) |
| AM-08 (KS-1077) | AM-02 (KS-1071) |
| AM-09 (KS-1078) | AM-02 (KS-1071) |
| AM-10 (KS-1079) | AM-05 (KS-1074), AM-06 (KS-1075), AM-07 (KS-1076), AM-08 (KS-1077), AM-09 (KS-1078) |
| AM-11 (KS-1080) | AM-01 (KS-1070) |
| AM-12 (KS-1081) | AM-04 (KS-1073) |
| AM-13 (KS-1082) | AM-02 (KS-1071) |
| AM-14 (KS-1083) | AM-03 (KS-1072), AM-10 (KS-1079), AM-11 (KS-1080), AM-12 (KS-1081), AM-13 (KS-1082) |
| AM-15 (KS-1084) | AM-14 (KS-1083) |

---

# EPIC (KS-1066) — Aloha MCP QA Verification Cycle

**Type:** Epic · **Priority:** High · **Labels:** `aloha-mcp`, `qa`, `verification-2026-08`

**Summary**
`Aloha MCP - QA verification cycle for the Streamable HTTP endpoint`

**Description**

Verify that the Conceptia Aloha MCP server (`https://mcp.conceptia.com/aloha/mcp`, build `0.9.5`) is fit for the team to depend on for day-to-day fund analysis.

The server exposes **34 tools** across fund search, returns and performance, benchmarks and CRBM, fee/IR/liquidity modelling, ratings, and datalake introspection. A schema audit of all 34 found **no write-capable tool** — this cycle authorises **read-only** testing only.

This cycle establishes its own evidence from scratch. It covers:

- Client connectivity and OAuth (2 clients)
- Tool inventory and catalog quality
- Functional correctness of every tool group
- Parameter handling, especially date-range scoping
- Payload size and client compatibility
- Error quality and agent-oriented failure handling
- Authentication, transport and session behaviour
- Agent usability and tool selection

**Outcome:** an evidence-backed QA verdict — Pass / Pass with findings / Fail — with every defect filed and severity-rated.

**Acceptance criteria**
- [ ] All 15 child stories closed or explicitly deferred with a reason
- [ ] All ten pre-cycle observations (plan §3.2, O1–O10) dispositioned
- [ ] Exit criteria in plan §11 confirmed line by line
- [ ] Verdict published and circulated to the service owners

---

# AM-01 (KS-1070) — Set up MCP clients and complete OAuth

**Type:** Story · **Priority:** Highest · **Owner:** QA Lead · **Est:** 0.5 d · **Blocked by:** plan §9 Q1, Q2

**Summary**
`Aloha MCP QA - Connect two MCP clients to the Aloha endpoint and complete OAuth`

**Description**
As a QA engineer, I need at least two MCP clients authenticated against `https://mcp.conceptia.com/aloha/mcp`, so that every later story runs against the real deployed surface and client-specific defects are detectable.

This is the gating story. Nothing else starts until it passes.

**Acceptance criteria**
- [ ] `conceptia-aloha` configured using native HTTP transport: `{ "type": "http", "url": "https://mcp.conceptia.com/aloha/mcp" }` — **not** `npx mcp-remote`
- [ ] OAuth completes via browser on **two** clients (Claude Code + Antigravity) — no raw JWT or token paste at any point
- [ ] Each QA authenticates with their **own** Azure AD account
- [ ] Client name and version recorded for each — these become matrix columns in later stories
- [ ] Connection survives a client restart without re-authentication
- [ ] Time to first successful tool list recorded per client

**Test steps**
1. Add the server block to the client config (plan §6.1).
2. Authenticate from an interactive terminal: `claude` → `/mcp` → select `conceptia-aloha` → Authenticate.
3. **Restart the client** — a session started before authentication will not pick up the token (confirmed 2026-08-05).
4. Confirm the tool list loads. Record the count.
5. Restart again; confirm the session persists without re-auth.
6. Repeat for client 2.

**Evidence**
Screenshot of the OAuth prompt and connected state; redacted config; one log per client.

**Note:** use different QA accounts on the two clients where possible — AM-08 (KS-1077) needs two distinct identities.

> ⚠️ **What actually ran: Cursor IDE + Claude Code CLI 2.1.223**, both native HTTP — not Claude Code + Antigravity as drafted above. **Antigravity was excluded from the acceptance criteria** because it self-reported an `mcp-remote` transport, which fails the first AC on this story and risks a silent SSE fallback, so its results could not be attributed to the Streamable HTTP surface under test. Recorded as NEW-1 in `03_Aloha_MCP_Findings.md`. Settle the supported-client list via plan §9 Q9 before the re-test.
>
> ⚠️ **One AC was never properly evidenced.** *"Connection survives a client restart without re-authentication"* — no client produced a timed stop→start→no-reauth log; all evidence is informal cross-session pickup. Recorded as the `AC5-gap` process item. Capture it explicitly next cycle.

---

# AM-02 (KS-1071) — Capture tool inventory and audit catalog quality

**Type:** Story · **Priority:** Highest · **Owner:** QA Lead · **Est:** 1 d · **Blocked by:** AM-01 (KS-1070)

**Summary**
`Aloha MCP QA - Capture the full tool inventory and audit catalog quality`

**Description**
As a QA engineer, I need a complete, dated inventory of every tool the Aloha MCP exposes, with each one classified, so that the rest of the cycle is designable and the team has a drift baseline for future deployments.

**This story unblocks six others. Prioritise it on day 1.**

A starting inventory exists at `Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` (34 tools). **Verify it — do not assume it is still accurate.**

**Acceptance criteria**
- [ ] Full tool list captured and folded into `Test Guide/02_Aloha_MCP_Tool_Reference.md` — §1 current surface, §2 drift table, §10 verbatim descriptions
- [ ] Tool count compared against the 34 baseline; any delta named tool-by-tool
- [ ] For each tool: name, description, required params, optional params, return shape, and **read / compute / write** classification
- [ ] Any write-capable tool flagged and **reported to the service owners before further testing** — this changes the cycle's risk profile
- [ ] Inventory verified identical across both clients; a per-client difference is a defect
- [ ] Duplicate and near-duplicate tools identified explicitly
- [ ] Tools with **no required parameters** that can return all funds listed separately — these feed AM-12 (KS-1081)

**Test steps**
1. Export the full tool list from client 1, then client 2. Diff them.
2. Capture each tool's input schema.
3. Classify read / compute / write.
4. Cross-check against the 2026-08-05 baseline and record deltas.
5. Build the duplicate list.

**Known starting point (verify, don't trust)**

| Group | Count |
|---|---|
| Fund search & resolution | 5 |
| Bundled analysis | 2 |
| Returns & performance | 7 |
| Benchmarks & CRBM | 3 |
| Fees, IR & liquidity | 6 |
| Ratings | 5 |
| Datalake introspection | 6 |
| **Total** | **34** |

Three self-declared duplicate aliases were found (O5): `search_funds`≡`Search_Funds`, `rating_detail`≡`get_rating_details`, `rating_summary`≡`get_rating_summary`.

**Evidence**
Inventory file, schema capture, per-client diff, duplicate list.

---

# AM-03 (KS-1072) — Verify fund search and resolution correctness

**Type:** Story · **Priority:** Highest · **Owner:** QA-B · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Verify fund search and resolution across the five search tools`

**Description**
As a QA engineer, I need the five fund-search tools verified for correctness and consistency, so that the team can trust fund identification — the entry point to nearly every other tool.

Tools in scope: `Search_Funds`, `search_funds`, `search_all_funds`, `search_albourne_funds`, `search_crbm_index`.

**Acceptance criteria**
- [ ] Exact-name query `"Citadel Kensington Global Strategies"` returns exactly fund `500`, source `solovis`
- [ ] Ambiguous query `"Citadel Investment"` returns its candidate set; the set is recorded in full
- [ ] Results are consistent across the search tools for the same term; any divergence documented
- [ ] `search_funds` and `Search_Funds` confirmed identical or divergent — settles **O5**
- [ ] **O6 checked:** `fund_id` return type compared across tools. `Search_Funds` returned string `"4874"`, `search_all_funds` returned number `4874` on 2026-08-05
- [ ] Non-existent term `99999999` returns an explicit error — **not** a silent empty success
- [ ] Empty string `""` and whitespace-only input do **not** return the full fund set
- [ ] Special characters and very long input handled without a raw server error
- [ ] Solovis funds are reachable via search; note which queries surface them and which do not
- [ ] `search_crbm_index` resolves a known benchmark name to a `bbg_id`

**Test steps**
1. Run each of the 5 tools with each fixture from plan §4.
2. Tabulate: tool × fixture → result count, ids returned, id type, source.
3. Run the negative inputs: `99999999`, `""`, whitespace, 500-char string, `!@#$%`.
4. Diff `search_funds` vs `Search_Funds` byte-for-byte, ignoring timestamps.

**Evidence**
Result matrix, raw JSON per call.

**Watch for:** empty or whitespace filters treated as "no filter" and returning the full record set — a pattern seen repeatedly on the sibling Dynamo server.

---

# AM-04 (KS-1073) — Verify `fund_analyzer` parameter handling and payload scoping

**Type:** Story · **Priority:** Highest · **Owner:** QA-B · **Est:** 1.5 d · **Blocked by:** AM-03 (KS-1072)

**Summary**
`Aloha MCP QA - Verify fund_analyzer parameter handling, resolution and payload scoping`

**Description**
As a QA engineer, I need `fund_analyzer` verified in depth, because it is the flagship bundled-analysis tool, it fans out to eight optional components, and the pre-cycle probe found three separate problems in it.

**This is the highest-risk single tool in the catalog.**

**Pre-cycle observations to confirm**

| Obs | Detail |
|---|---|
| **O1** | With `search_term="Citadel Investment"` it silently resolved to the **top hit** (`4874`) and failed with *"No Solovis fund details for resolved fund_id='4874'"*. No disambiguation offered |
| **O2** | With `start_date=2025-08-01` the response contained dates back to **1995-07-31** — 3,194 of 3,293 date values fell outside the requested window. `end_date` **was** honoured |
| **O3** | With `fund_id=500` and **all seven optional slices set false**, the response was **613,731 characters / 19,713 lines** |

**Acceptance criteria**

*Resolution*
- [ ] `fund_id=500` happy path returns a coherent result
- [ ] `search_term="Citadel Kensington Global Strategies"` resolves to 500
- [ ] `search_term="Citadel Investment"` either resolves correctly **or returns a disambiguation list** — silently picking one candidate is a **Fail**
- [ ] Passing both `fund_id` and `search_term` has documented, sensible precedence
- [ ] Passing neither returns a clear error

*Date handling (O2)*
- [ ] `start_date` scopes the returned series, not only the computed metrics
- [ ] `end_date` scopes the returned series
- [ ] Inverted range (`start_date` **after** `end_date`) is **rejected**, not silently accepted
- [ ] Future dates and malformed dates (`2026-13-45`, `not-a-date`) return clear errors
- [ ] Omitting `end_date` uses a documented default

*Payload (O3)*
- [ ] Response size recorded for: all slices off · each slice on individually · all slices on (default)
- [ ] A documented, enforced upper bound exists — **or** its absence is filed as a defect
- [ ] Default configuration is usable by a normal MCP client without overflow

*Invalid input*
- [ ] `fund_id=99999999` returns a structured error with a next step
- [ ] String passed where a number is expected, and vice versa, handled cleanly

**Test steps**
1. Baseline: `fund_id=500`, all `include_*` **false**, 1-month range. Record exact byte size.
2. Repeat enabling one slice at a time — build a per-slice size table.
3. Repeat with defaults (all on). **Expect a very large response — save to file, do not render.**
4. Re-run step 1 with a 1-month range and grep the returned dates for anything outside it.
5. Run the resolution and invalid-input cases.

**Testing tip:** save large responses to file and analyse structurally (`grep`, `wc`, date-range extraction) rather than reading them in full — reading a 614 KB response into an agent client will exhaust its context.

**Evidence**
Per-slice size table, date-range extraction output, resolution transcripts, raw JSON.

---

# AM-05 (KS-1074) — Smoke-test returns and performance tools

**Type:** Story · **Priority:** High · **Owner:** QA-C · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Smoke-test the returns and performance tool group`

**Description**
As a QA engineer, I need the seven returns and performance tools exercised on happy path and invalid input, so their correctness is established independently of `fund_analyzer`.

**Tools:** `get_fund_returns`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns`, `calculate_annualized_returns`, `intraday_fund_returns`, `calculate_drawdown`, `equity_beta`.

**Acceptance criteria**
- [ ] Each tool run on a happy path with fund 500 or an equivalent valid fixture
- [ ] Each tool run with invalid input: bad id, wrong type, empty string, **inverted date range**
- [ ] No tool returns a **silent empty success** for invalid input
- [ ] No tool returns an unbounded payload that overflows the client
- [ ] `get_top_funds_by_returns`, `get_bottom_funds_by_returns` and `calculate_annualized_returns` document a conditional requirement (`period_months` **or** both dates) that their schema does **not** enforce — verify what happens when neither is supplied, and when both are
- [ ] Top and bottom tools return **disjoint, correctly ordered** result sets for the same period
- [ ] `intraday_fund_returns` (renamed from `fund_returns`) confirmed working; note the rename anywhere it appears in team docs
- [ ] `calculate_drawdown` output sanity-checked: max drawdown negative, recovery months non-negative
- [ ] Results recorded in the matrix, one sheet per client
- [ ] Pass rate ≥ 80% of non-`n/a` cells

**Matrix format**

| Tool | Happy path | Invalid id | Wrong type | Empty/null | Inverted dates | Large result | Client | Tester | Date UTC | Notes |
|---|:--:|:--:|:--:|:--:|:--:|:--:|---|---|---|---|

`P` Pass · `F` Fail (defect key in Notes) · `B` Blocked · `S` Skipped · `n/a`

---

# AM-06 (KS-1075) — Smoke-test benchmark and CRBM tools

**Type:** Story · **Priority:** Medium · **Owner:** QA-C · **Est:** 0.5 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Smoke-test the benchmark and CRBM tool group`

**Description**
As a QA engineer, I need the benchmark and CRBM tools verified, so that risk and attribution workflows depending on them are trustworthy.

**Tools:** `get_benchmark_history`, `get_fund_crbm`, `calculate_crbm_returns`. Uses `search_crbm_index` for id resolution.

**Acceptance criteria**
- [ ] `search_crbm_index` resolves a known benchmark name to a `bbg_id`
- [ ] `get_benchmark_history` returns history for that `bbg_id` over a bounded range
- [ ] Passing a benchmark **name** where a `bbg_id` is expected returns a clear error that names the fix
- [ ] `get_fund_crbm` with a valid `fund_id` returns that fund's CRBM
- [ ] ⚠️ `get_fund_crbm` **with `fund_id` omitted** — documented as returning **all funds**. Record the response size. If unbounded, file a defect and feed it to AM-12 (KS-1081)
- [ ] `calculate_crbm_returns` happy path plus inverted date range
- [ ] Date ranges honoured in returned series — same check as AM-04 (KS-1073)/O2
- [ ] Pass rate ≥ 80%

**Test steps**
1. Resolve a benchmark name → `bbg_id`.
2. Happy path on all three tools.
3. Omit `fund_id` on `get_fund_crbm`; measure the response.
4. Negative inputs: unknown `bbg_id`, name-instead-of-id, inverted dates.

---

# AM-07 (KS-1076) — Smoke-test fee, IR and liquidity model tools

**Type:** Story · **Priority:** High · **Owner:** QA-C · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Smoke-test the fee, IR and liquidity model tool group`

**Description**
As a QA engineer, I need the modelling tools verified, so that fee and liquidity analysis produced through MCP can be relied on.

**Tools:** `fee_model`, `get_fee_model_defaults`, `ir_model`, `calculate_liquidity_cost`, `get_liquidity_parameters`, `query_fund_manager`.

**Acceptance criteria**
- [ ] `get_fee_model_defaults` returns defaults for fund 500
- [ ] ⚠️ `fee_model` requires **15 parameters** — verify whether `get_fee_model_defaults` output can be fed straight into it. If the two do not compose, file a usability defect: the tool is effectively unusable by an agent otherwise
- [ ] `fee_model` happy path with a complete valid parameter set
- [ ] `fee_model` with one required parameter missing returns a clear error naming the parameter
- [ ] `ir_model` happy path with explicit `fund_ids`
- [ ] ⚠️ `ir_model` **with `fund_ids` omitted** — documented as returning **all public-sleeve funds**. Record response size; feed to AM-12 (KS-1081)
- [ ] `calculate_liquidity_cost` happy path plus invalid fund
- [ ] ⚠️ `get_liquidity_parameters` with `fund_id` omitted — documented as returning **all funds**. Record size
- [ ] `query_fund_manager` respects its column allowlist; requesting a non-allowlisted column returns a clear error, not a raw DB error
- [ ] `query_fund_manager` respects its documented 64-column / 1000-row caps
- [ ] Numeric parameters reject string input, or coerce it in a documented way
- [ ] Pass rate ≥ 80%

---

# AM-08 (KS-1077) — Verify ratings tools and user-scoping behaviour

**Type:** Story · **Priority:** **Highest** · **Owner:** QA-B · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Verify the ratings tools and confirm user-scoping behaviour`

**Description**
As a QA engineer, I need the ratings tools verified — in particular **whether user-scoped data is actually scoped to the calling user**.

**Tools:** `get_rating_details`, `rating_detail`, `get_rating_summary`, `rating_summary`, `list_rating_details_by_user`.

> ⚠️ **This story carries the cycle's highest risk. Read the boundary below before starting.**

**Background (O4)**
On 2026-08-05, `get_user_info` returned *"No user email found in request headers"* **despite a fully completed OAuth session**. Three of these tools accept an optional `user` parameter that overrides `X-User-Email`, and their descriptions document a fallback to `MCP_DEFAULT_USER_EMAIL` when the header is absent.

If identity never reaches the service, user-scoped rating data may be served from a **single shared account for every caller**.

**Testing boundary — do not cross**

✅ **In scope:** confirm whether *your own* identity reaches the service; confirm what identity the tools operate as when no `user` is supplied; compare results between two QA accounts to see whether they differ.

🚫 **Out of scope:** deliberately supplying **another person's** email to the `user` parameter to read their data. That is authorisation testing, explicitly deferred (plan §2.2).

If results are identical across two distinct QA accounts, **that alone is the finding** — it demonstrates the scoping problem without anyone accessing another person's data. File it as **S1** and escalate per plan §8.

**Acceptance criteria**
- [ ] `get_user_info` result recorded for **both** QA accounts, on both clients
- [ ] Whether OAuth identity reaches the service is stated definitively
- [ ] `list_rating_details_by_user` run with **no** `user` parameter from two different QA accounts; results compared
- [ ] If the two accounts return identical user-scoped data → **S1 defect, stop and escalate**
- [ ] `get_rating_details` and `get_rating_summary` happy path with a valid `id`
- [ ] `rating_detail` vs `get_rating_details` compared — settles the duplicate question (O5)
- [ ] `rating_summary` vs `get_rating_summary` compared
- [ ] Invalid `id` returns a structured error
- [ ] No personal data beyond the tester's own appears in any evidence; redact before attaching

**Evidence**
Redacted transcripts from both accounts, side-by-side comparison, `get_user_info` output per account.

---

# AM-09 (KS-1078) — Verify datalake introspection tools

**Type:** Story · **Priority:** High · **Owner:** QA-B · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Verify the datalake introspection and query tools`

**Description**
As a QA engineer, I need the schema-introspection and generic query tools verified, since they expose the broadest data surface in the catalog and are the most likely to leak internal detail.

**Tools:** `show_schemas`, `list_tables`, `describe_table`, `get_data`, `health_check`, `get_user_info`.

**Acceptance criteria**
- [ ] `show_schemas` returns a schema list
- [ ] `list_tables` works for a valid `db_name`; invalid `db_name` returns a clear error, **not** a raw database error
- [ ] `describe_table` works for a valid table; invalid table returns a clear error
- [ ] `get_data` happy path returns rows and respects its documented **1000-row cap**
- [ ] `get_data` with `filter_cond` omitted does **not** return an unbounded set beyond the cap
- [ ] `get_data` with an **empty-string** `filter_cond` is treated as no filter — confirm it does not bypass the cap
- [ ] `get_data` confirmed to reject DDL/DML as documented (`;`, SQL comments, `UNION`, `INSERT`/`UPDATE`/`DELETE`/`DROP`). **Submit these as ordinary invalid input to confirm rejection — do not craft bypass payloads.** Injection testing is out of scope (plan §2.2)
- [ ] The blocked-table restriction (`rating_detail` via `get_data`) is enforced
- [ ] No response contains raw SQL, stack traces, internal paths, hostnames or connection strings
- [ ] `health_check` returns build version and uptime
- [ ] ⚠️ `smpublic_main_v3` — takes **no parameters** yet its description says it requires a Flask JSON body via HTTP proxy (O10). Call it and record what happens. If non-functional over MCP, file a defect

**Escalation:** if any response reveals infrastructure detail (hostnames, credentials, connection strings), stop and escalate per plan §8.

---

# AM-10 (KS-1079) — Verify error quality and LLM-oriented failure handling

**Type:** Story · **Priority:** High · **Owner:** QA-C · **Est:** 1 d · **Blocked by:** AM-05 (KS-1074), AM-06 (KS-1075), AM-07 (KS-1076), AM-08 (KS-1077), AM-09 (KS-1078)

**Summary**
`Aloha MCP QA - Verify that errors are structured, actionable and agent-consumable`

**Description**
As a QA engineer, I need every failure mode assessed for whether an **agent** can act on it, since this server is consumed by LLM clients rather than humans. A technically-correct error that an agent cannot parse still blocks the workflow.

This story consolidates the error observations from AM-05 (KS-1074) through AM-09 (KS-1078) rather than generating new traffic.

**Acceptance criteria**
- [ ] Every error message collected across the cycle catalogued by tool and input class
- [ ] Each error rated: **Actionable** (says what to do next) / **Informative** (says what went wrong) / **Terse** (neither)
- [ ] ≥ 80% of errors rated Actionable or Informative
- [ ] No error contains raw SQL, stack traces, internal paths, hostnames or connection strings
- [ ] **O7 dispositioned:** on 2026-08-05 `fund_analyzer` returned its resolution detail as a **Python `dict` repr embedded in a string** (single quotes, not JSON). Confirm whether this is still the case and whether it appears in other tools. The content is useful; the format is not machine-readable
- [ ] Errors that *should* offer recovery candidates (failed fund resolution, unknown benchmark, invalid table) actually do
- [ ] No tool anywhere in the cycle returned a **silent empty success** on invalid input — a full list of any that did

**Evidence**
Error catalogue table: tool · input · error text · rating · machine-readable Y/N · defect key.

---

# AM-11 (KS-1080) — Verify authentication, TLS, transport and session behaviour

**Type:** Story · **Priority:** High · **Owner:** QA-C · **Est:** 1 d · **Blocked by:** AM-01 (KS-1070)

**Summary**
`Aloha MCP QA - Verify authentication, TLS, transport and session behaviour`

**Description**
As a QA engineer, I need authentication and transport behaviour confirmed, so that obvious exposure is ruled out before the team adopts the server more widely.

This is **not** a penetration test. It covers checks that cost minutes.

**Pre-cycle results — verify, then attach rather than re-deriving**

| Obs | Check | 2026-08-05 result |
|---|---|---|
| — | Unauthenticated `POST /aloha/mcp` | **401** + spec-compliant `WWW-Authenticate` ✅ |
| **O8** | Legacy `/aloha/sse` | **401, not 404** — route still live ⚠️ |
| **O9** | PKCE methods advertised | `S256` **and `plain`** ⚠️ |
| **O9** | Dynamic client registration | `/register` open, `token_endpoint_auth_methods_supported: ["none"]` ⚠️ |
| **O4** | Identity forwarding | `get_user_info` → no email despite valid OAuth ⚠️ |

**Acceptance criteria**
- [ ] Unauthenticated calls rejected with 401 and a correct `WWW-Authenticate` header
- [ ] **No** tool callable without authentication — spot-check at least 5 tools across different groups
- [ ] TLS 1.2+ negotiated; TLS 1.0/1.1 rejected
- [ ] No plaintext HTTP served
- [ ] Session survives client restart; expired or revoked session cannot call tools; re-auth works cleanly
- [ ] **O8 dispositioned** — is `/aloha/sse` decommissioned or intentionally retained? Confirm with the service owners (plan §9 Q7)
- [ ] **O9 dispositioned** — can PKCE `plain` be removed? Is open registration intentional and rate-limited? (plan **§9 Q10** — *corrected 2026-08-14: this line and the findings report both cited "§9 Q6", but Q6 is the duplicate-alias question. The plan had no O9 question at all until Q10 was added*)
- [ ] **O4 dispositioned** jointly with AM-08 (KS-1077) — is identity forwarding intended? (plan §9 Q3)
- [ ] Error bodies contain no stack traces, internal paths or secrets
- [ ] A burst of ~50 rapid calls produces a 429 or graceful backoff and **does not crash the service**

**Explicitly out of scope:** injection payloads, prompt-injection suites, chained exfiltration, cross-account probing. If any surfaces accidentally, stop and escalate per plan §8.

---

# AM-12 (KS-1081) — Verify payload limits and client compatibility

**Type:** Story · **Priority:** High · **Owner:** QA-B · **Est:** 1 d · **Blocked by:** AM-04 (KS-1073)

**Summary**
`Aloha MCP QA - Verify response payload limits and client compatibility`

**Description**
As a QA engineer, I need response sizes measured across the catalog, because an oversized response is functionally identical to a broken tool — the client cannot consume it, and to a user it looks like a hang.

**Background (O3):** `fund_analyzer` on one fund with **all optional slices disabled** returned 613,731 characters. Several other tools return **all funds** when their optional `fund_id` is omitted.

**Acceptance criteria**
- [ ] Response size measured for every tool on a typical call, recorded in bytes
- [ ] Tools exceeding **100 KB** on a typical call listed as a risk set
- [ ] The "returns everything when the optional filter is omitted" set measured: `get_fund_crbm`, `get_fee_model_defaults`, `get_liquidity_parameters`, `ir_model`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns`
- [ ] Whether **any** server-side cap exists is stated definitively
- [ ] Behaviour compared across both clients — where does each break?
- [ ] Failure mode characterised: does an oversized response **error cleanly, truncate, or hang?** A hang is materially worse than an error and must be filed at higher severity
- [ ] At least **10 consecutive** large calls run; no indefinite hang observed
- [ ] Recommended safe-usage guidance drafted for the team (which slices to disable, which filters to always supply)

**Test steps**
1. For each tool, run a typical call and record exact byte size.
2. For the "returns everything" set, run with and without the optional filter; compare.
3. Repeat the largest calls on client 2.
4. Run 10 consecutive large calls; watch for hangs.

**Evidence**
Size table (tool · params · bytes · client · outcome), safe-usage guidance draft.

---

# AM-13 (KS-1082) — Assess agent usability and tool selection

**Type:** Story · **Priority:** Medium · **Owner:** QA Lead · **Est:** 1 d · **Blocked by:** AM-02 (KS-1071)

**Summary**
`Aloha MCP QA - Assess whether an agent can select the right tool from the catalog`

**Description**
As a QA engineer, I need to know whether an LLM agent can navigate a **34-tool** catalog and reach a correct answer, because tool-surface usability is a functional property of an MCP server, not a cosmetic one.

**Acceptance criteria**
- [ ] Cold-start prompts run with **no tool hints**, recording tool calls made, whether the first choice was sensible, and whether the task completed:
  - *"Analyse the Citadel Kensington Global Strategies fund."*
  - *"What were the top 10 funds by return last year?"*
  - *"What is the liquidity cost of fund 500?"*
  - *"Which funds does Citadel Advisors manage?"*
- [ ] Number of tool calls to reach a correct answer recorded per prompt
- [ ] Every wrong-path selection recorded with the tool chosen and why it was plausible
- [ ] **Duplicate-alias impact assessed (O5):** does the agent ever pick between `search_funds` and `Search_Funds`, or between `rating_detail` and `get_rating_details`? Record any observed confusion
- [ ] Overlap between the four fund-search tools assessed — is it clear from the descriptions alone which to use?
- [ ] `fee_model`'s 15 required parameters assessed: can an agent assemble a valid call unaided, or does it need `get_fee_model_defaults` first with no hint that it should?
- [ ] Consolidation recommendation drafted: which tools could merge or be hidden, with reasoning

**Evidence**
Transcript per prompt, tool-call counts, consolidation recommendation.

**Note:** this story evaluates the **catalog**, not the agent. Run the same prompts on both clients to separate catalog problems from client-specific behaviour.

---

# AM-14 (KS-1083) — Triage findings and file defects

**Type:** Story · **Priority:** High · **Owner:** QA Lead · **Est:** 1 d · **Blocked by:** AM-03 (KS-1072), AM-10 (KS-1079), AM-11 (KS-1080), AM-12 (KS-1081), AM-13 (KS-1082)

**Summary**
`Aloha MCP QA - Triage all findings and file severity-rated defects`

**Description**
As a QA Lead, I need every finding triaged, deduplicated and filed with a severity, so the service owners receive one coherent, prioritised defect list instead of scattered observations.

**Acceptance criteria**
- [ ] All findings across AM-03 (KS-1072)…AM-13 (KS-1082) collected into one triage sheet
- [ ] Duplicates merged; each finding traced to its originating story
- [ ] Severity assigned per plan §7.4 (S1–S4), with the rationale recorded
- [ ] Every S1 and S2 has a filed Jira bug, titled `[MCP-Aloha] Bug: <description>`, linked to the Epic
- [ ] S3 and S4 filed or explicitly deferred with a reason
- [ ] All ten pre-cycle observations O1–O10 dispositioned: **confirmed defect** / **by design** / **not reproducible**
- [ ] Every bug carries: reproduction steps, exact input, actual vs expected, client + version, redacted evidence
- [ ] Any S1 confirmed → escalated immediately per plan §8, not held for the verdict

**Triage sheet format**

| Finding | Source story | Severity | Type | Reproducible | Bug key | Disposition |
|---|---|---|---|---|---|---|

---

# AM-15 (KS-1084) — Assemble evidence pack and issue QA verdict

**Type:** Story · **Priority:** High · **Owner:** QA Lead · **Est:** 1 d · **Blocked by:** AM-14 (KS-1083)

**Summary**
`Aloha MCP QA - Assemble the evidence pack and issue the QA verdict`

**Description**
As a QA Lead, I need a single consolidated verdict on the Aloha MCP server, so the team can make an informed adoption decision and the service owners have a clear remediation list.

**Acceptance criteria**
- [ ] One result document per story under `Aloha Server/Test Result/`
- [ ] Every log carries: test ID · UTC timestamp · tester · client + version · exact input · transcript · expected vs actual · Pass/Fail/Blocked
- [ ] All evidence **redacted** per plan §7.3
- [ ] Exit criteria in plan §11 confirmed line by line
- [ ] Verdict stated explicitly: **Pass** / **Pass with findings** / **Fail**
- [ ] Verdict rationale references specific evidence, not impressions
- [ ] Prioritised remediation list produced for the service owners, S1 first
- [ ] Safe-usage guidance from AM-12 (KS-1081) published for the team — what to avoid until fixes land
- [ ] Recommendation on whether a follow-up security cycle is warranted, with evidence
- [ ] Recommendation on whether the server is ready for wider team adoption
- [ ] Summary comment posted on the Epic; Epic transitioned

**Verdict guidance**

| Verdict | Condition |
|---|---|
| **Pass** | No S1 or S2 open; smoke pass rate ≥ 80%; auth clean |
| **Pass with findings** | Usable, but named S2/S3 defects remain open with tickets filed |
| **Fail** | Any **S1** confirmed, or a stop-and-escalate trigger fired, or smoke pass rate < 80% |

**A confirmed S1 on user scoping (O4 / AM-08 (KS-1077)) is an automatic Fail** regardless of every other result.

---

## Ticket conventions used above

| Convention | Rule |
|---|---|
| Story summary | `Aloha MCP QA - <action>` |
| Bug titles | `[MCP-Aloha] Bug: <description>` |
| Description | User-story form: *As a QA engineer, I need… so that…* |
| Acceptance criteria | Checkbox list, each item independently verifiable |
| Evidence | Named explicitly on every story |
| Traceability | Every story links to the Epic; every bug links to its originating story |
| Severity | S1–S4 per plan §7.4, assigned at triage in AM-14 (KS-1083) |
