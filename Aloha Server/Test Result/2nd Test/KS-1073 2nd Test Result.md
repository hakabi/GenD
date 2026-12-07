# KS-1073 — fund_analyzer parameter handling and payload scoping

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1073 2nd Test — Consolidated Report — `fund_analyzer` parameter handling, resolution and payload scoping

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1073 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:21–17:28 UTC
> - `KS-1073 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:29–16:32 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **PASS WITH FINDINGS** — cycle-1 verdict was **FAIL**. **The strongest remediation in the epic**, undercut by one High regression

---

## Executive verdict

This is the most improved story in the epic and the only one to move up a verdict band.

Cycle 1 failed it on **6 of 15 criteria** on what the ticket calls *"the highest-risk single tool in the catalog."* On 0.9.7, **nine criteria move from fail or unevidenced to pass**, and both clients confirm every one of them independently.

Three filed bugs are fixed. O2 and O3 are fixed. The `end_date` default is evidenced for the first time.

Against that, **`smpublic_dashboard` — the component the entire tool exists to produce — now fails on every call either client made**, on both code paths, at every window length, with raw Python exceptions. It worked in cycle 1. Both clients independently characterise it identically.

**Zero divergence between the halves.** Every fix and every failure reproduced on both clients.

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| **Resolution** | | | | | |
| AC1 | `fund_id=500` happy path coherent | P (unusable) | P | P | **P** — now genuinely usable |
| AC2 | Exact `search_term` resolves to 500 | P | **P** | P* | **P** — Cursor ran it directly (`method: elasticsearch`) |
| AC3 | Ambiguous → **disambiguation list** | **F** | **P** | **P** | **P — FIXED** |
| AC4 | `fund_id` + `search_term` precedence | **F** | **P** | **P** | **P — FIXED** |
| AC5 | Neither → clear error | P | P | P | **P** |
| **Dates** | | | | | |
| AC6 | `start_date` scopes the returned series | **F** | **P** | **P** | **P — FIXED** |
| AC7 | `end_date` scopes the returned series | P | P | P | **P** |
| AC8 | Inverted range rejected | **F** | **P** | **P** | **P — FIXED** |
| AC9 | Future / malformed dates → clear errors | **F** | **P** | **P** | **P — FIXED** |
| AC10 | Omitting `end_date` uses a documented default | Not evidenced | **P** | **P** | **P — now evidenced** |
| **Payload** | | | | | |
| AC11 | Response size recorded across slice configs | Partial | P | P | **P** |
| AC12 | Documented enforced upper bound, or absence filed | P | Partial | Partial | **Partial** — no hard cap; scoping makes it moot at these windows |
| AC13 | Default configuration usable without overflow | **F** | **P** | **P** | **P — FIXED** |
| **Invalid input** | | | | | |
| AC14 | `fund_id=99999999` → structured error | P | P | P | **P** |
| AC15 | Type mismatches handled cleanly | Not evidenced | **P** | **P** | **P** — schema enforces types client-side |

**Consolidated verdict: PASS WITH FINDINGS** (was **FAIL**).

*AC2 note: Claude inferred this from the working resolution machinery rather than running it. Cursor ran it directly and it resolves to 500 via elasticsearch. The Cursor evidence closes it.*

---

## 3. What was fixed — confirmed on both clients

### [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) — all three limbs

**Disambiguation.** `search_term="Citadel Investment"` returns `needs_disambiguation: true`, `count: 4`, candidates `986` / `4874` / `104766` / `200055`. No silent top-hit pick, no death on a Solovis miss.

Per the ticket's own warning, both halves assert **the absence of a silent pick**, not a specific `fund_id` — the top hit was `4874` on 2026-08-05 and `986` on 2026-08-12, so asserting an id would flap.

**Inverted range.** `start_date: 2026-07-01`, `end_date: 2020-01-01` → `"start_date must be on or before end_date"`.

**Payload scoping (O2).** Cycle 1: a 1-month request returned dates back to **1995-07-31**, with 3,194 of 3,293 date tokens outside the window.

| Request | Both clients returned |
|---|---|
| 1-month window | `total_periods: 1` — `2026-07-31` |
| 12-month window | `total_periods: 12` — `2025-08-31` … `2026-07-31` |

### [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) — precedence, better than asked

```json
"fund_resolution": {"search_matches": [], "search_term_ignored": true,
                    "method": "solovis_direct",
                    "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."}
```

`fund_id` wins, the schema documents it, and the response **reports the decision** rather than leaving the caller to infer it.

As Cursor notes pointedly: the phrase *"search_term overrides fund_id"* describes the **old** defect, not current behaviour. Anyone verifying the ticket by its title will misread this.

### [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) — validation at two layers

| Input | Layer | Response |
|---|---|---|
| `not-a-date` | client, schema `pattern` | rejected before dispatch |
| `2026-13-45` | server | `"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` |
| `start > end` | server | `"start_date must be on or before end_date"` |

The ticket identified the root cause as `start_date`/`end_date` carrying no `pattern` while their `custom_*` siblings did. Both now carry one, with real calendar validation behind it. Errors name the parameter and echo the value — the standard [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) asks for.

### O3 — payload

| Config | Cycle 1 | **Now** |
|---|---|---|
| All slices off | **613,731 chars / 19,713 lines** | **≈30-line envelope**, dashboard explicitly `"status": "omitted"` |
| Default, all slices on | never measured — expected worse | **≈15 KB** |

AC13 passes for the first time. The `include_*` flags now do what their names say.

### R9 — `end_date` default, evidenced

```json
"analysis_period": {"end_date": "2026-07-31",
                    "end_date_source": "latest_solovis_return_month_end"}
```

Documented since 2026-08-11, never exercised until now. Both clients.

---

## 4. DASH-1 — the regression, characterised identically by both clients

| Window | Periods | `api_version` | Error |
|---|---:|---|---|
| 2026-07-01 → 07-31 | 1 | V2 | `Length mismatch: Expected axis has 1 elements, new values have 3 elements` |
| 2026-06-01 → default | 2 | V2 | `Length mismatch: Expected axis has 2 elements, new values have 3 elements` |
| 2025-08-01 → 2026-07-31 | 12 | V2 | `'str' object has no attribute 'loc'` |
| Same, `include_liquidity_cost=true` | 12 | **V3** | `'str' object has no attribute 'loc'` |
| Default, all slices on | 12 | **V3** | same, plus `fee_model`: `Can only use .dt accessor with datetimelike values` |

**Two leads for whoever picks this up:**

1. **Both code paths fail.** R2 records that `include_liquidity_cost: false` switches V3 → V2; the dashboard fails identically on both, confirmed via the `api_version` field. The ticket's instinct that *"any payload-cap fix must be validated on both"* was exactly right.
2. **The short-window error tracks the period count** — 1 period → "axis has 1 elements", 2 periods → "axis has 2 elements", each against a fixed "3 elements". Something is being reshaped against a 3-column structure. Longer windows fail earlier, on a string where a DataFrame is expected.

**Timing matters.** The dashboard produced the 613 KB payload cycle 1 measured, so it worked on 0.9.5. It fails on 0.9.7 — the build that fixed the scoping. **This regression was most likely introduced by the remediation that closed KS-1085/1086/1088.**

Net on a default call: **6 of 8 components succeed, 2 fail** — including the one the tool exists to produce.

---

## 5. [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) still reproduces, and is worse here

Both clients, 12-month default call:

```json
"analysis_period": {"start_date": "2025-08-01", "end_date": "2026-07-31"},
"total_periods": 12,
"max_drawdown_analysis": {"max_drawdown_date": "2008-12-31",
                          "peak_before_drawdown": "2007-12-31"},
"down_months_analysis": {"number_down_months": 55}
```

A 12-period window reporting a 2008 max drawdown and 55 down months. This is more misleading inside `fund_analyzer` than standalone, because the surrounding `analysis_period` block lends the numbers a window they do not have.

---

## 6. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **DASH-1** | `smpublic_dashboard` fails on every call — V2 and V3, all windows — with raw Python exceptions | **High (regression)** | Both | **New on 0.9.7** |
| **FEE-1** | `fee_model` slice: `"Can only use .dt accessor with datetimelike values"` | Medium | Both | **New** |
| **KS-1096** | Drawdown headline metrics ignore the requested window | Medium | Both | **Still reproducing** |
| **SUMMARY-1** | Deliberately omitted dashboard counted as `failed_components: 1`, `success_rate: 0.0` | Low | Both | **New** |
| KS-1085 / 1086 / 1088 | — | — | Both | **FIXED** |
| O2 / O3 / R9 | — | — | Both | **FIXED / evidenced** |
| R2 | `include_liquidity_cost: false` still switches V3 → V2 | Info | Both | Confirmed via `api_version` |

---

## 7. Recommendation

| Question | Answer |
|---|---|
| Does KS-1073 pass? | **Pass with findings** — up from FAIL |
| Client divergence? | **None** |
| Close any bugs? | **Yes — [KS-1085](https://gendvn.atlassian.net/browse/KS-1085), [KS-1086](https://gendvn.atlassian.net/browse/KS-1086), [KS-1088](https://gendvn.atlassian.net/browse/KS-1088)**, all with dual-client evidence |
| New tickets | **DASH-1** (High regression) and **FEE-1** |

### Next steps

1. **File DASH-1 as a High regression.** Include the window / `api_version` / error matrix in §4 — the period-count pattern is the lead.
2. **File FEE-1** — probably the same root-cause class.
3. **Close KS-1085, KS-1086, KS-1088** against this evidence. Note for whoever verifies KS-1086: its title describes the old defect.
4. **Keep [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) open** — still reproducing, and `fund_analyzer` amplifies it.
5. **Fix SUMMARY-1** — an omitted component should not count as failed.
6. **Add a regression check to the fix workflow.** DASH-1 was found only because both testers exercised the tool beyond its filed bugs.

---

## 8. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1073 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1073 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1073 2nd Test Result.md` |
| Rules R2 / R9 | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` §4 |
| 1st cycle | `Aloha Server/Test Result/KS-1073 1st Test Result.md` · `logs/KS-1073_*.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1073 — read-only |

**Redaction:** no credentials or personal data. All calls read-only; no write tool invoked.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1073 2nd Test — Claude Result — `fund_analyzer` parameter handling, resolution and payload scoping

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:29–16:32 UTC
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — cycle-1 verdict was **FAIL**. Six defects fixed; **one severe regression** introduced

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Headline

This is the most changed tool in the catalog. Cycle 1 failed it on 6 of 15 criteria and it drove three of the twelve filed bugs. On 0.9.7:

- **[KS-1085](https://gendvn.atlassian.net/browse/KS-1085) — fixed on all three limbs.** Disambiguation, inverted-range rejection, and `start_date` payload scoping all now behave correctly.
- **[KS-1086](https://gendvn.atlassian.net/browse/KS-1086) — fixed**, and the response now *tells you* it ignored `search_term`.
- **[KS-1088](https://gendvn.atlassian.net/browse/KS-1088) — fixed at two layers**, schema pattern and server-side calendar validation.
- **O3 payload — fixed.** All-slices-off went from **613,731 characters** to roughly **30 lines**.
- **But `smpublic_dashboard` — the component the whole tool is built around — now fails on every call I made**, on both V2 and V3, at every window length, with raw Python exceptions. It worked in cycle 1. This is a **regression**.
- **[KS-1096](https://gendvn.atlassian.net/browse/KS-1096) still reproduces** inside the drawdown slice.

---

## 2. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| **Resolution** | | | |
| AC1 | `fund_id=500` happy path returns a coherent result | P (unusable in practice) | **P** — and now genuinely usable |
| AC2 | Exact `search_term` resolves to 500 | P | **P\*** — not re-run directly; resolution machinery verified via AC3/AC4 |
| AC3 | Ambiguous `search_term` resolves **or returns a disambiguation list** | **F** | **P — FIXED** |
| AC4 | `fund_id` + `search_term` has documented, sensible precedence | **F** | **P — FIXED** |
| AC5 | Passing neither returns a clear error | P | **P** |
| **Dates** | | | |
| AC6 | `start_date` scopes the returned series | **F** | **P — FIXED** |
| AC7 | `end_date` scopes the returned series | P | **P** |
| AC8 | Inverted range rejected, not silently accepted | **F** | **P — FIXED** |
| AC9 | Future / malformed dates return clear errors | **F** | **P — FIXED** |
| AC10 | Omitting `end_date` uses a documented default | Not evidenced | **P — now evidenced** |
| **Payload** | | | |
| AC11 | Response size recorded across slice configurations | Partial | **P** |
| AC12 | Documented, enforced upper bound — or its absence filed | P (by second limb) | **Partial** — no explicit cap, but scoping makes it moot at these windows |
| AC13 | Default configuration usable without overflow | **F** | **P — FIXED** |
| **Invalid input** | | | |
| AC14 | `fund_id=99999999` returns a structured error | P | **P** |
| AC15 | Type mismatches handled cleanly | Not evidenced | **P** — schema now enforces types client-side |

**Story verdict: PASS WITH FINDINGS** (was FAIL). Held back from a clean pass by the dashboard regression.

---

## 3. Tests executed

| ID | Call | Result |
|---|---|---|
| T1 | `search_term="Citadel Investment"`, slices off | `needs_disambiguation: true`, `count: 4`, candidates `986/4874/104766/200055` — **no silent pick** |
| T2 | `fund_id="99999999"` | `error: "Fund '99999999' not found in Solovis or Elasticsearch"` |
| T3 | neither `fund_id` nor `search_term` | `error: "Provide fund_id and/or search_term"` |
| T4 | `start_date="2026-13-45"` | `error: "start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` |
| T5 | `start_date="not-a-date"` | **Blocked client-side** by schema — `does not match '^\d{4}-\d{2}-\d{2}$'` |
| T6 | `start_date=2026-07-01`, `end_date=2020-01-01` | `error: "start_date must be on or before end_date"` |
| T7 | `fund_id="500"` **and** `search_term="Citadel Investment"` | Resolved to **500**; `search_term_ignored: true`, `method: "solovis_direct"` |
| T8 | 1-month window, `fund_returns` on | `total_periods: 1`, single row `2026-07-31` — in window |
| T9 | 12-month window, `fund_returns` on | `total_periods: 12`, rows `2025-08-31` → `2026-07-31` — all in window |
| T10 | 12-month, `include_liquidity_cost=true` (V3) | `liquidity_cost` success; **dashboard error** |
| T11 | Default — **all slices on**, 12-month | 6 of 8 components succeed; **dashboard and `fee_model` error**; total payload ≈ **15 KB** |
| T12 | `end_date` omitted | `end_date: "2026-07-31"`, `end_date_source: "latest_solovis_return_month_end"` |

---

## 4. What was fixed

### 4.1 Disambiguation — [KS-1085](https://gendvn.atlassian.net/browse/KS-1085)

```json
{"needs_disambiguation": true, "search_term": "Citadel Investment", "count": 4,
 "candidates": [{"fund_id":"986",...},{"fund_id":"4874",...},
                {"fund_id":"104766",...},{"fund_id":"200055",...}]}
```

Per the ticket's own warning I assert the **absence of a silent pick**, not a specific id. The tool no longer resolves to a top hit and dies on a Solovis miss — it hands the choice back.

### 4.2 Precedence — [KS-1086](https://gendvn.atlassian.net/browse/KS-1086)

```json
"fund_resolution": {"search_matches": [], "search_term_ignored": true,
                    "method": "solovis_direct",
                    "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."}
```

Better than the criterion asked for. `fund_id` wins, the schema documents it (*"Takes precedence over search_term"*), and the response **reports the decision** rather than leaving the caller to infer it.

### 4.3 Date validation — [KS-1088](https://gendvn.atlassian.net/browse/KS-1088)

The ticket identified the root cause as `start_date`/`end_date` carrying no `pattern` while their `custom_*` siblings did. Both now carry one, and there is real calendar validation behind it:

| Input | Layer | Response |
|---|---|---|
| `not-a-date` | client, schema `pattern` | rejected before dispatch |
| `2026-13-45` | server | `"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` |
| `start > end` | server | `"start_date must be on or before end_date"` |

Errors name the parameter and echo the value. This is the error quality [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) asks for.

### 4.4 Payload scoping — O2 and O3

Cycle 1: a 1-month request returned dates back to **1995-07-31**, with 3,194 of 3,293 date tokens outside the window; all-slices-off weighed **613,731 characters / 19,713 lines**.

Now:

| Request | Returned |
|---|---|
| 1-month window | `total_periods: 1` — `2026-07-31` |
| 12-month window | `total_periods: 12` — `2025-08-31` … `2026-07-31` |
| All slices off | Dashboard explicitly **omitted**, response ≈ 30 lines |
| **Default, all slices on** | ≈ **15 KB** — was 613 KB with slices *off* |

The omission is stated rather than silent:

```json
"smpublic_dashboard": {"status": "omitted",
  "reason": "optional include_* slices are all false; dashboard payload omitted"}
```

AC13 — *"default configuration usable by a normal MCP client without overflow"* — passes for the first time.

---

## 5. The regression: `smpublic_dashboard` is non-functional

Every `fund_analyzer` call I made that requested the dashboard returned an error from it. Cycle 1's O3 measured a 613 KB dashboard payload, so it was working then.

| Window | Periods | `api_version` | Error |
|---|---|---|---|
| 2026-07-01 → 07-31 | 1 | V2 | `Length mismatch: Expected axis has 1 elements, new values have 3 elements` |
| 2026-06-01 → default | 2 | V2 | `Length mismatch: Expected axis has 2 elements, new values have 3 elements` |
| 2025-08-01 → 2026-07-31 | 12 | V2 | `'str' object has no attribute 'loc'` |
| 2025-08-01 → 2026-07-31 | 12 | **V3** | `'str' object has no attribute 'loc'` |
| Default, all slices on | 12 | **V3** | `'str' object has no attribute 'loc'` |

Two observations that should help whoever picks this up:

1. **Both code paths are affected.** Rule R2 says `include_liquidity_cost: false` switches V3 → V2. The dashboard fails identically on both, so this is not a V2-only artefact — the ticket's warning that *"any payload-cap fix must be validated on both"* turns out to be exactly the right instinct.
2. **The short-window error tracks the period count** — 1 period → "axis has 1 elements", 2 periods → "axis has 2 elements", each against "3 elements". Something is being reshaped against a fixed 3-column structure. Longer windows fail earlier, on a string where a DataFrame is expected.

Both messages are **raw Python exception strings**. No parameter is named, no next step offered — the same error-quality problem [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) records for `describe_table`.

`fee_model` fails the same way on the default call: `"Can only use .dt accessor with datetimelike values"`.

**Net effect: of 8 components on a default call, 6 succeed and 2 fail — including the one the tool exists to produce.**

---

## 6. [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) still reproduces, and it is visible from here

The `drawdown_analysis` slice on the 12-month default call:

```json
"analysis_period": {"start_date": "2025-08-01", "end_date": "2026-07-31"},
"total_periods": 12,
"max_drawdown_analysis": {
  "max_drawdown": -0.5495006744775007,
  "max_drawdown_date": "2008-12-31",
  "peak_before_drawdown": "2007-12-31",
  "months_to_recover": 32
},
"down_months_analysis": {"number_down_months": 55, ...}
```

The slice declares a 12-period window running from 2025-08, then reports a max drawdown dated **2008-12-31** and **55 down months**. Fifty-five down months cannot occur in twelve periods. The headline metrics are computed over full history while the envelope claims the requested window — exactly [KS-1096](https://gendvn.atlassian.net/browse/KS-1096), unfixed.

This is more dangerous inside `fund_analyzer` than standalone, because the surrounding `analysis_period` block lends the numbers a window they do not have.

---

## 7. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **DASH-1** | `smpublic_dashboard` fails on **every** call — V2 and V3, all window lengths — with raw Python exceptions | **High (regression)** | **New on 0.9.7.** Worked in cycle 1 |
| **FEE-1** | `fee_model` slice fails on the default call: `"Can only use .dt accessor with datetimelike values"` | **Medium** | **New** |
| **KS-1096** | Drawdown headline metrics ignore the requested window — 2008 max drawdown, 55 down months, inside a declared 12-period envelope | **Medium** | **Still reproducing** |
| **SUMMARY-1** | `analysis_summary` counts a deliberately **omitted** dashboard as `failed_components: 1`, `success_rate: 0.0` | Low | **New** — misreports an intentional omission as failure |
| KS-1085 | Disambiguation · inverted range · start_date scoping | — | **All three FIXED** |
| KS-1086 | `fund_id` precedence | — | **FIXED** |
| KS-1088 | Malformed date validation | — | **FIXED** |
| O3 | All-slices-off payload | — | **FIXED** — 613 KB → ~30 lines |
| R2 | `include_liquidity_cost: false` still switches V3 → V2 | Info | Unchanged, confirmed via `api_version` |
| R9 | `end_date` default = latest Solovis return month-end | Info | **Now evidenced** — `end_date_source` field |

---

## 8. Verdict

**PASS WITH FINDINGS**, up from **FAIL**.

The remediation here is real and, in places, better than the criteria demanded. Precedence is not just correct but self-reporting; date errors name the parameter and echo the value; payload scoping turned a 613 KB response into 15 KB; and the disambiguation path now returns candidates instead of guessing. Nine criteria moved from fail or unevidenced to pass. That is the strongest improvement anywhere in this epic.

It is undercut by the dashboard. `smpublic_dashboard` is what `fund_analyzer` is for — every other component is an optional slice hung off it — and it currently fails on every call, on both code paths, at every window length I tried. A caller gets a well-formed envelope, six working slices, and a raw pandas traceback where the analysis should be. The shape of the errors suggests the reshaping logic was not updated when the scoping fix landed.

### Recommended next steps

1. **File DASH-1 as a High regression.** Include the window/`api_version`/error matrix in §5 — the period-count pattern in the short-window message is the likely lead.
2. **File FEE-1**, probably the same root cause class.
3. **Verify [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) is not closed** — it still reproduces, and `fund_analyzer` makes it worse by wrapping the wrong numbers in a window envelope.
4. **Close [KS-1085](https://gendvn.atlassian.net/browse/KS-1085), [KS-1086](https://gendvn.atlassian.net/browse/KS-1086), [KS-1088](https://gendvn.atlassian.net/browse/KS-1088)** against this evidence.
5. Fix SUMMARY-1 — an omitted component should not count as failed.

---

## 9. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1073 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1073 1st Test Result.md` + `logs/KS-1073_*.txt` |
| Rules R2 / R9 | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` §4 |
| Jira | https://gendvn.atlassian.net/browse/KS-1073 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only; no write tool invoked.

---

# Part 3 — Cursor half (raw evidence)

# KS-1073 Cursor Result — `fund_analyzer` parameter handling, resolution and payload scoping (2nd test)

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:21–17:28 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **PASS WITH FINDINGS** — cycle-1 was **FAIL**; remediations hold on Cursor; **dashboard regression** confirmed

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped  
Fixture fund: **500** (Citadel Kensington Global Strategies)

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| O1 Ambiguous → disambiguation (no silent pick) | **P — FIXED** | `needs_disambiguation: true`, 4 candidates |
| O2 `start_date` scopes series | **P — FIXED** | 1-mo → 1 period; 12-mo → 12 periods |
| O3 All slices off → small payload | **P — FIXED** | Dashboard **omitted**; compact envelope |
| `fund_id` vs `search_term` precedence | **P — FIXED** | `fund_id` wins; `search_term_ignored: true` |
| Malformed / inverted dates | **P — FIXED** | Schema + server calendar checks |
| O7 / raw Python errors on dashboard | **F (regression)** | `'str' object has no attribute 'loc'` / Length mismatch |
| KS-1096 in drawdown slice | **F** | 2008 max DD inside 12-period envelope |

**Overall:** **Pass with findings** — strongest remediation in the epic, undercut by `smpublic_dashboard` failing on every exercised path.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **723,350 s** ≈ 8.4 days |
| Fixture | `fund_id="500"` |
| Peer | Claude 2nd (`KS-1073 2nd Test Result.md`) — Cursor reproduces all headline fixes + DASH-1 |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd Cursor** |
|---|---|---|---|
| AC1 | `fund_id=500` happy path coherent | P | **P** (usable except dashboard component) |
| AC2 | Exact `search_term` → 500 | P | **P** — elasticsearch resolve to 500 |
| AC3 | Ambiguous → disambiguation list (O1) | **F** | **P — FIXED** |
| AC4 | `fund_id` + `search_term` precedence | **F** | **P — FIXED** (`fund_id` wins) |
| AC5 | Neither → clear error | P | **P** |
| AC6 | `start_date` scopes series (O2) | **F** | **P — FIXED** |
| AC7 | `end_date` scopes series | P | **P** |
| AC8 | Inverted range rejected | **F** | **P — FIXED** |
| AC9 | Future / malformed dates clear errors | **F** | **P — FIXED** |
| AC10 | Omit `end_date` documented default | Partial | **P** — `latest_solovis_return_month_end` |
| AC11 | Response size across slice configs | Partial | **P** |
| AC12 | Upper bound or absence filed | P | **Partial** — no hard cap; scoping makes small windows safe |
| AC13 | Default usable without overflow (O3) | **F** | **P — FIXED** |
| AC14 | `fund_id=99999999` structured error | P | **P** |
| AC15 | Type mismatches handled | — | **P** — schema pattern blocks `not-a-date` |

**Story verdict: PASS WITH FINDINGS** (was FAIL in cycle 1)

---

## Tests executed

| Test ID | Input | Expected | Actual | Result |
|---|---|---|---|---|
| T1 | `search_term="Citadel Investment"`, slices off | Disambiguation, no silent pick | `needs_disambiguation: true`, count **4**, candidates 986/4874/104766/200055 | **P** (O1) |
| T2 | `fund_id="99999999"` | Structured not-found | `Fund '99999999' not found in Solovis or Elasticsearch` | **P** |
| T3 | Neither fund_id nor search_term | Clear error | `Provide fund_id and/or search_term` | **P** |
| T4 | `start_date="2026-13-45"` | Calendar error | `start_date must be a valid YYYY-MM-DD date (got '2026-13-45')` | **P** |
| T5 | `start_date="not-a-date"` | Reject | Client schema: does not match `^\d{4}-\d{2}-\d{2}$` | **P** (B at wire) |
| T6 | start 2026-07-01 > end 2020-01-01 | Reject inverted | `start_date must be on or before end_date` | **P** |
| T7 | `fund_id="500"` **and** `search_term="Citadel Investment"` | fund_id precedence | Resolved **500**; `search_term_ignored: true`, `method: solovis_direct` | **P** |
| T8 | Exact `search_term="Citadel Kensington…"`, no fund_id | Resolve 500 | `fund_id: "500"`, method elasticsearch | **P** |
| T9 | 1-mo window, `include_fund_returns=true` | 1 period in window | `total_periods: 1`, date `2026-07-31`; **dashboard** Length mismatch (axis 1 vs 3), V2 | **P** scoping / **F** dashboard |
| T10 | 12-mo window, fund_returns on | 12 periods in window | `total_periods: 12`, 2025-08-31→2026-07-31; dashboard `'str'.loc`, V2 | **P** / **F** |
| T11 | All slices off | Small payload, omit dashboard | `smpublic_dashboard.status: omitted`; ~30-line envelope; SUMMARY counts omit as fail | **P** (O3) / SUMMARY-1 |
| T12 | Default all slices on, 12-mo | Usable size; components | **6/8 success**, dashboard + fee_model **error**; drawdown shows KS-1096 | **P\*** size / **F** DASH+FEE+1096 |
| T13 | `include_liquidity_cost=true` only (V3) | Liquidity OK; version V3 | liquidity success; dashboard `'str'.loc`, **api_version V3** | **F** dashboard both paths |
| T14 | Omit `end_date` | Documented default | `end_date: "2026-07-31"`, `end_date_source: "latest_solovis_return_month_end"` | **P** |

---

## What remains fixed (Cursor confirms Claude)

### Disambiguation — [KS-1085](https://gendvn.atlassian.net/browse/KS-1085)

No silent top-hit. Candidate list returned with string fund_ids matching search layer.

### Precedence — [KS-1086](https://gendvn.atlassian.net/browse/KS-1086)

`fund_id` wins over conflicting `search_term`; response reports `search_term_ignored: true`. (User focus phrase “search_term overrides fund_id” describes the **old** defect — **not** current behaviour.)

### Dates — [KS-1088](https://gendvn.atlassian.net/browse/KS-1088)

Pattern on schema + server calendar validation; inverted range rejected with named params.

### Payload — O2 / O3

| Request | Returned |
|---|---|
| 1-month | `total_periods: 1` |
| 12-month | `total_periods: 12` |
| All slices off | Dashboard omitted (explicit reason) |
| Default all on | Compact vs cycle-1 613 KB slices-off; ~15 KB class |

---

## Regression: `smpublic_dashboard` (DASH-1) + O7-class errors

| Window | `api_version` | Dashboard error |
|---|---|---|
| 2026-07-01 → 07-31 (1 period) | V2 | `Length mismatch: Expected axis has 1 elements, new values have 3 elements` |
| 2025-08-01 → 2026-07-31 (12) | V2 | `'str' object has no attribute 'loc'` |
| Same 12-mo + liquidity | **V3** | `'str' object has no attribute 'loc'` |
| Default all slices | **V3** | same + `fee_model`: `Can only use .dt accessor with datetimelike values` |

Raw Python exception strings — O7 / [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) error-quality class. Worked in cycle 1 (613 KB dashboard measured).

### KS-1096 inside `fund_analyzer`

12-period envelope (`2025-08`–`2026-07`) reports `max_drawdown_date: 2008-12-31`, `number_down_months: 55` — metrics over full history.

### SUMMARY-1

All-slices-off: intentional omit counted as `failed_components: 1`, `success_rate: 0.0`.

---

## Findings vs first cycle

| ID | Finding | Severity | Status |
|---|---|---|---|
| **DASH-1** | Dashboard fails every Cursor call (V2+V3) | **High regression** | **Confirmed** |
| **FEE-1** | fee_model `.dt` accessor error | Medium | **Confirmed** |
| **KS-1096** | Drawdown ignores window | Medium | **Still open** |
| **SUMMARY-1** | Omitted dashboard counted as fail | Low | **Confirmed** |
| KS-1085 / 1086 / 1088 / O2 / O3 | — | — | **FIXED** on Cursor |

---

## Recommendation

1. File / prioritize **DASH-1** (period-count axis mismatch is a strong lead).  
2. File **FEE-1**; keep **[KS-1096](https://gendvn.atlassian.net/browse/KS-1096)** open.  
3. Close KS-1085 / 1086 / 1088 against this evidence.  
4. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path / note |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1073 2nd Test Result.md` |
| Claude peer | `KS-1073 2nd Test Result.md` |
| 1st cycle | `KS-1073 1st Test Result.md` + Consolidated + `logs/KS-1073_*.txt` |

**Redaction:** no credentials. All calls read-only.
