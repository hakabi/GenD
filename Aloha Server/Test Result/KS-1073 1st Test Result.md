# KS-1073 — fund_analyzer parameter handling and payload scoping

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1073 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1073 Consolidated Report — Verify fund_analyzer parameter handling and payload scoping

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1073 1st Test Result.md](KS-1073%20Cursor%20Result.md) (2026-08-07 ~03:44–04:06 UTC) · [KS-1073 1st Test Result.md](KS-1073%20Claude%20Result.md) (2026-08-07 ~03:19 UTC)  
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP only)  
> **Consolidated:** 2026-08-07  
> **Final status:** **FAIL**

---

## Executive verdict

KS-1073 is **FAIL** on both Cursor and Claude Code.

Pre-cycle **O1, O2, O3** independently confirmed on both clients. Additional **S2** defects agreed:

- Malformed dates accepted (not rejected).
- `search_term` overrides a valid `fund_id` when both are supplied.
- Inverted date ranges accepted.
- O7 Python-dict error format reproduced on resolution failures.

**Do not treat `fund_analyzer` as agent-safe** until resolution, date validation/scoping, and payload caps are fixed.

---

## Cross-client agreement

| Check | Cursor | Claude Code | Final |
|---|---|---|---|
| O1 silent ambiguous resolve | **F** → 986 | **F** → 986 | **F** confirmed |
| Top-hit stability | Notes 986 vs historic 4874 | Same + daily index rebuild note | Finding (worsens O1) |
| Exact / fund_id=500 resolution | **P** (oversized) | **P** (oversized) | **P** resolve / **F** payload |
| Neither param | Clean error | Clean error | **P** |
| Invalid fund id | Clear error | Clear error (no “next step”) | **P** / Partial on next-step AC |
| Precedence fund_id + search_term | **F** search wins | **F** search wins | **F** (NEW-P1 / NEW-5) |
| O2 start_date scoping | **F** dates from 1995 | **F** 99.5% outside window | **F** confirmed |
| Inverted dates | **F** accepted | **F** accepted | **F** |
| Malformed dates | **F** `not-a-date` accepted | **F** `not-a-date` + `2026-13-45` | **F** |
| Omit end_date default | Not fully retested | **P** → month-end latest return | **P** (Claude) |
| O3 all slices off size | **~597 KB / 19.1k lines** | **585K–615K chars** band | **F** no cap |
| O7 dict-repr errors | Present | Present | **F** (S3) |

---

## Acceptance criteria — consolidated

| Area | Final |
|---|---|
| Resolution happy paths | **Pass** (identity) / **Fail** (payload usability) |
| Ambiguous search_term | **Fail** (O1) |
| Dual-param precedence | **Fail** |
| Neither param | **Pass** |
| start_date scopes series | **Fail** (O2) |
| Inverted / malformed dates | **Fail** |
| Payload bound / default usable | **Fail** (O3) |
| Invalid fund_id error | **Pass** (message clear; next-step optional gap) |

---

## Payload evidence (all optional slices false)

| Client | Approx size | Notes |
|---|---|---|
| Cursor | 596,839 bytes / 19,164 lines | `logs/KS-1073_baseline_slices_off.txt` |
| Claude | 585K–615K characters across multiple calls | Same order of magnitude |

No server-side reject/truncate observed.

---

## Findings (merged)

| ID | Finding | Severity |
|---|---|---|
| **O1** | Silent top-ES-hit resolve; no disambiguation; top hit can change (986 vs 4874) | **S2 High** |
| **O2** | `start_date` does not scope returned series; inverted range accepted | **S2 High** |
| **O3** | ~600KB baseline with all slices off; no cap | **S2 High** |
| **NEW-P1 / NEW-5** | `search_term` overrides valid `fund_id` | **S2 High** |
| **NEW-D2 / NEW-4** | Malformed dates not validated | **S2 High** |
| **O7** | Python `dict` repr in error string | **S3 Medium** |

---

## Recommendation

- Keep KS-1073 as **FAIL**.
- Remediation required before Pass: disambiguation or refuse multi-match; honour/validate dates; enforce payload cap; document or fix param precedence.
- Feed sizes to KS-1081 (AM-12); feed error shapes to KS-1079 (AM-10); triage in KS-1083 (AM-14).

---

# Part 2 — Claude Code half (raw evidence)

# KS-1073 Claude Result — Verify `fund_analyzer` parameter handling, resolution and payload scoping

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Highest · **Blocked by:** KS-1072 (unblocked — see [KS-1072 Claude Result](KS-1072%20Claude%20Result.md)) · **Highest-risk single tool in the catalog**
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223, native HTTP transport)
> **Executed:** 2026-08-07, ~03:19 UTC
> **Status:** **FAIL — independently confirmed.** Antigravity already posted a Jira **FAIL** for this ticket (comment 2026-08-06T11:34Z) on O1/O2/O3. This run reproduces all three with harder numbers and finds **two additional confirmed defects** (malformed-date acceptance, and fund_id/search_term precedence) that Antigravity's report didn't cover.

---

## A note on method (payload safety)

This tool can return 600KB+ single responses (confirmed below). Rather than requesting every combination from the AC list — which would mean repeatedly pulling near-identical 600KB+ blobs — each large response in this run was **auto-offloaded to disk by the harness** (not read into the conversation in full) and analyzed with `grep`/`wc`/`diff` against the saved file. This kept the live testing footprint to **6 `fund_analyzer` calls total**: enough to independently settle every AC below without redundant multi-hundred-KB round-trips. The full 7-slice-by-7-slice payload table (AM-04's step 2) was **not** re-run live this cycle — see Findings/Scope for why, and what evidence already covers it.

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| `fund_id=500` happy path | **P** | Resolves to "Citadel Kensington Global Strategies Fund Ltd.", `status: success` |
| Passing neither `fund_id` nor `search_term` | **P** | Clean error: `"Provide fund_id and/or search_term"` |
| O1 — ambiguous `search_term` silent resolution | **F (confirmed)** | Silently resolves to top ES hit, then fails deeper in the pipeline — see T2 |
| `fund_id` + `search_term` precedence | **F (new finding)** | `search_term` silently overrides a *valid* `fund_id` — see T6 |
| Invalid `fund_id=99999999` | **Partial** | Clear message, but no suggested next step — see T3 |
| Malformed dates (`"not-a-date"`, `"2026-13-45"`) | **F (new finding)** | Neither is rejected; both silently no-op into the same ~615KB unscoped dump — see T4/T5 |
| O2 — `start_date` scoping | **F (confirmed, with precise numbers)** | Of 3,289 date values returned for a 1-month request, **3,272 (99.5%) fall outside the window** — see T8 |
| O2 — inverted date range | **F (confirmed)** | Silently accepted, `end_date_source: "request"`, no rejection — see T7 |
| Omitting `end_date` | **P** | Documented default confirmed: month-end of latest Solovis return (`2026-07-31` as of this test) |
| O3 — oversized payload with all slices off | **F (confirmed, 4th independent measurement)** | 585K–615K characters even with every optional slice disabled — see Payload table |
| O7 (adjacent) — Python-repr error bodies | **F (confirmed, incidental)** | `Resolution: {'search_matches': [...]}` — single-quoted Python dict, not valid JSON |

Result codes here follow the plan's Pass/Fail convention per acceptance-criterion bullet, not a single ticket-wide P/F cell, since this ticket is explicitly evidence-gathering against ten-plus separate bullets.

---

## Tests

### T1 — Neither `fund_id` nor `search_term`

`fund_analyzer(start_date="2025-07-01")` → `{"status":"error","error":"Provide fund_id and/or search_term"}`. Small, clean, immediate. **Pass.**

### T2 — O1: ambiguous `search_term` alone

`fund_analyzer(start_date="2025-07-01", search_term="Citadel Investment", all include_*=false)`:

```
"No Solovis fund details for resolved fund_id='986'. Resolution: {'search_matches': [
  {'fund_id': '986', 'fund_name': 'ANTAEUS INTERNATIONAL INVESTMENTS, LTD.', 'source': 'ALB'},
  {'fund_id': '4874', 'fund_name': 'Citadel Jackson Investment Fund Ltd', 'source': 'ALB'},
  {'fund_id': '104766', 'fund_name': 'Citadel Capital Joint Investment Fund', 'source': 'ALB'},
  {'fund_id': '200055', 'fund_name': 'Citadel East Africa Co - Investment Fund', 'source': 'ALB'}],
  'method': 'elasticsearch', 'resolved_fund_name': 'ANTAEUS INTERNATIONAL INVESTMENTS, LTD.', 'resolved_source': 'ALB'}
```

**O1 confirmed**: exactly the documented failure mode — silent pick of the top ES hit, no disambiguation offered, then a downstream failure because that fund has no Solovis data. **Fail** per the AC ("silently picking one candidate is a Fail").

**Side observation — top-hit instability:** the resolved "top hit" was fund `986` here and in Antigravity's 2026-08-06 run, but the *original* 2026-08-05 probe resolved the same query to fund `4874`. The error-message text I found during KS-1072 testing shows the ALB Elasticsearch index is named `alb_funds_20260806-081544` — i.e. date-stamped, rebuilt at least daily. **The "top hit" for an identical query is not stable day-to-day.** This makes O1 worse than a one-time bad pick: the specific wrong answer an agent gets is not even reproducible, which will make any downstream bug reports about "wrong fund resolved" hard to triage.

### T3 — Invalid `fund_id`

`fund_analyzer(fund_id="99999999", start_date="2025-07-01", end_date="2025-07-31", all include_*=false)` → `{"status":"error","error":"Fund '99999999' not found in Solovis or Elasticsearch"}`.

Clear and truthful, but the AC asks for "a structured error **with a next step**" — this says what's wrong but not what to do about it (e.g. "try search_term instead" or "call Search_Funds to find a valid id"). **Partial pass** — usable, not fully AC-compliant.

### T4 / T5 — Malformed dates — **new finding**

| Input | Result |
|---|---|
| `start_date="not-a-date"`, `fund_id=500` | **Not rejected.** Full success response, 615,489 characters / 19,768 lines. `analysis_period.start_date` echoes the literal string `"not-a-date"`; `end_date` silently defaulted to `"2026-07-31"`. |
| `start_date="2026-13-45"`, `fund_id=500` | **Not rejected.** Same shape: 615,489 characters / 19,768 lines. `diff` against the `"not-a-date"` response shows exactly **3 differing lines** in the entire 19,768-line file: the echoed `start_date` value and two `timestamp` fields. Structurally identical output. |

Both malformed inputs are silently treated as "no start filter" — the returned series still starts at `1995-07-31` in both cases (same as the O2 test below), rather than being validated and rejected. **Fails** the AC "Future dates and malformed dates... return clear errors." This is a distinct defect from O2: O2 is "a valid date doesn't scope the series"; this is "an invalid date isn't even checked before being used."

### T6 — `fund_id` + `search_term` precedence — **new finding**

`fund_analyzer(fund_id="500", search_term="Citadel Investment", start_date="2025-07-01", end_date="2025-07-31", all include_*=false)`:

Result: **identical failure to T2** — `"No Solovis fund details for resolved fund_id='986'"`. Despite a perfectly valid `fund_id=500` being supplied, the tool re-ran the ambiguous Elasticsearch resolution from `search_term` and used *that* instead, then failed.

This means: **`search_term` silently wins over `fund_id`**, even when `fund_id` alone is known-good. The schema description ("Search Aloha Elasticsearch first to resolve fund_id") hints at this order but doesn't call it "precedence" or warn that it can override a valid explicit id. **Fails** the AC "Passing both `fund_id` and `search_term` has documented, sensible precedence" — the behavior exists, but it is neither documented as precedence nor sensible (discarding a resolvable identifier in favor of an ambiguous free-text term). Any caller who reuses a `search_term` from an earlier turn while also supplying a good `fund_id` — a plausible agent behavior — will get an unnecessary failure.

### T7 — O2, inverted date range

`fund_analyzer(fund_id="500", start_date="2025-08-01", end_date="2025-01-01", all include_*=false)` → **succeeds**, 585,151 characters / 18,786 lines. Extracted `analysis_period` block:

```json
"analysis_period": {
  "start_date": "2025-08-01",
  "end_date": "2025-01-01",
  "end_date_source": "request"
```

No rejection, no reordering, no warning. **Fail** — independently confirms Antigravity's finding for this exact bullet.

### T8 — O2, valid narrow window (the core date-scoping test)

`fund_analyzer(fund_id="500", start_date="2025-07-01", end_date="2025-07-31", all include_*=false)` → succeeds, 595,199 characters / 19,110 lines. Fund identity confirmed correct: `"resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."`, `fund_id: "500"`, `status: success` — this also stands as the **happy-path resolution test**.

Date-range analysis of the saved response (`grep -oE` for `YYYY-MM-DD` tokens):

| Metric | Value |
|---|---|
| Requested window | `2025-07-01` … `2025-07-31` (31 days) |
| Total date-like values in response | **3,289** |
| Values falling inside the requested window | **17** (0.5%) |
| Values falling outside the requested window | **3,272** (99.5%) |
| Earliest date value found | **1995-07-31** |
| Latest date value found | **2026-08-07** (today) |

`end_date` **is** honoured as an upper bound (nothing after `2026-08-07`, i.e. "today"); `start_date` is not honoured at all — the series still opens in 1995. This is a tighter, independently-derived version of the original probe's "3,194 of 3,293 outside the window" figure, arrived at with a different fund call and a different day, which rules out a one-off fluke. **Fail — O2 confirmed for the third time by a third party.**

---

## Payload size (O3) — four independent measurements, all with every optional slice disabled

| Source | Date | Config | Size |
|---|---|---|---|
| Original probe | 2026-08-05 | fund 500, all 7 slices false | 613,731 chars / 19,713 lines |
| Antigravity (Jira) | 2026-08-06 | fund 500, all 7 slices false | 638,409 bytes / 20,304 lines |
| Claude Code — narrow valid range | 2026-08-07 | fund 500, 1-month window, all 7 slices false | 595,199 chars / 19,110 lines |
| Claude Code — malformed date ×2 | 2026-08-07 | fund 500, garbage `start_date`, all 7 slices false | 615,489 chars / 19,768 lines (both) |
| Claude Code — inverted range | 2026-08-07 | fund 500, `start>end`, all 7 slices false | 585,151 chars / 18,786 lines |

All five measurements land in a **585K–638K character** band, regardless of what date parameters are passed — because (per T8) the date parameters don't meaningfully scope the mandatory base component (`smpublic_dashboard` via `SmpublicBuilder`) in the first place. **O3 confirmed: the "all slices off" baseline alone exceeds any reasonable single-response budget, and no server-side cap exists** — every single one of these five calls succeeded rather than erroring or truncating.

**Scope note:** the full per-slice breakdown table (AM-04 step 2: one call per `include_*` flag, plus the "all defaults on" call) was **not** re-run live this cycle. Given the baseline alone is already 585K–638K chars independent of any slice, and the "defaults on" call would only be larger, running all 9 combinations would have added five to seven more 600KB+ responses without new information — the root cause (base payload, not slice count) is already established with 5-way agreement across 3 testers and 2 clients. If a byte-exact per-slice table is still wanted for the evidence pack, it's a mechanical follow-up, not an open question.

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| O1 | Ambiguous `search_term` silently resolves to the top ES hit with no disambiguation, confirmed for a 3rd time — **and the top hit is not stable day-to-day** (986 vs 4874 across runs) | **S2 High** | AM-04 (this ticket) |
| O2 | `start_date` does not scope the returned series (3,272/3,289 values outside a 1-month request); inverted ranges silently accepted | **S2 High** | AM-04 (this ticket) |
| O3 | Baseline payload (all slices off) is 585K–638K chars with no server-side cap, confirmed 5 times across 3 testers | **S2 High** | AM-04 / AM-12 |
| **NEW-4** | Malformed `start_date` values (`"not-a-date"`, `"2026-13-45"`) are not validated — silently treated as no filter, producing the same unscoped ~615K dump instead of an error | **S2 High** (same root defect class as O2, worse: no input validation at all) | AM-04 / AM-10 |
| **NEW-5** | `search_term` silently overrides a valid `fund_id` when both are supplied, with no documentation of this precedence and no sensible justification for discarding a resolvable id | **S2 High** | AM-04 / AM-13 (agent usability) |
| O7 (adjacent) | Resolution failure detail returned as a Python `dict` repr (single-quoted) embedded in a string, not valid JSON — reproduced again in the O1/precedence error bodies | S3 Medium | AM-10 |

---

## Comparison with Antigravity's Jira result (comment 2026-08-06T11:34Z)

| Check | Antigravity | Claude Code (this run) |
|---|---|---|
| O1 | Confirmed defect, resolved to `'986'` | Confirmed again, resolved to `'986'` again — plus the top-hit-instability observation (differs from the original `4874`) |
| O2 (scoping) | Confirmed defect qualitatively ("returns data from 1995") | Confirmed with exact figures: 3,272/3,289 (99.5%) of values outside a 1-month window |
| O2 (inverted range) | Confirmed defect | Confirmed independently with the raw `analysis_period` block |
| O3 | 638,409 bytes / 20,304 lines | 585K–615K chars across 3 separate calls — consistent order of magnitude |
| Malformed dates | **Not tested** | Tested — new S2 finding (NEW-4) |
| `fund_id`/`search_term` precedence | **Not tested** | Tested — new S2 finding (NEW-5) |
| Missing both params | **Not tested** | Tested — clean error, passes |
| Invalid `fund_id` | **Not tested** | Tested — usable error, missing "next step" |

**Recommendation:** KS-1073's existing Jira **FAIL** verdict stands and is now backed by two more confirmed S2 defects (NEW-4, NEW-5) beyond O1–O3. This ticket should not be re-opened as a Pass without server-side fixes to date validation and resolution precedence, in addition to the payload cap already called out.

---

# Part 3 — Cursor half (raw evidence)

# KS-1073 Cursor Result — Verify fund_analyzer parameter handling and payload scoping

> **Story:** [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) · **Draft ID:** AM-04 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE / `user-conceptia-aloha` (native HTTP)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~03:44–04:06 UTC  
> **Status:** **FAIL**

---

## Verdict summary

Pre-cycle observations **O1, O2, O3 all confirmed**. Additional Failures: inverted dates accepted; malformed `start_date` accepted; `search_term` overrides `fund_id` when both supplied.

| Observation | Result | Detail |
|---|---|---|
| **O1** Silent ambiguous resolve | **CONFIRMED FAIL** | `"Citadel Investment"` → silently picks **986** (top ES hit), errors *No Solovis fund details…*; 4 candidates in error payload, no disambiguation list for agent to choose |
| **O2** `start_date` does not scope series | **CONFIRMED FAIL** | Requested 2025-08-01…2025-08-31; payload dates **1995-07-31 … 2026-08-07** (364 unique dates; **362 outside** window) |
| **O3** Huge payload all slices off | **CONFIRMED FAIL** | **596,839 bytes / 19,164 lines** for fund 500 with all `include_*` false — no server-side cap observed |

**Overall:** **FAIL** — flagship tool not fit for normal agent use until O1–O3 (and date validation) are fixed.

---

## Acceptance criteria matrix

### Resolution

| Criterion | Result |
|---|---|
| `fund_id=500` happy path coherent | **P*** (returns success object; payload oversized — see O3) |
| `search_term` exact name → 500 | **P** (resolves; same oversized payload) |
| Ambiguous `search_term` → correct **or** disambiguation | **F** — silent pick of 986 |
| Both `fund_id` + `search_term` sensible precedence | **F** — `search_term="Citadel Investment"` **overrides** `fund_id="500"` → still resolves 986 |
| Neither → clear error | **P** — `Provide fund_id and/or search_term` |

### Date handling (O2)

| Criterion | Result |
|---|---|
| `start_date` scopes returned series | **F** |
| `end_date` scopes returned series | Partial — `analysis_period.end_date` recorded; series still spans decades |
| Inverted range rejected | **F** — success with `start_date > end_date` in `analysis_period` |
| Malformed dates clear error | **F** — `start_date="not-a-date"` accepted; still huge success payload |
| Omitting `end_date` documented default | Not fully retested this run |

### Payload (O3)

| Criterion | Result |
|---|---|
| Size all slices off recorded | **P** (measured) — **596,839 B** |
| Enforced upper bound | **F** — none observed |
| Default usable without overflow | **F** — minimum config already ~597 KB |

### Invalid input

| Criterion | Result |
|---|---|
| `fund_id=99999999` structured error | **P** — `Fund '99999999' not found in Solovis or Elasticsearch` |
| Type coercion edge | Not fully exercised |

---

## Key tests

### T01 — O1 ambiguous resolution

| Field | Value |
|---|---|
| Input | `search_term="Citadel Investment"`, `start_date=2025-08-01`, `end_date=2026-06-30`, all `include_*=false` |
| Actual | **error**: No Solovis details for `fund_id='986'`. Resolution lists 4 ALB matches; `resolved_fund_name=ANTAEUS…`, `method=elasticsearch` |
| Note | Error embeds **Python dict repr** (O7 format). Rank #1 is **986** (was 4874 in Aug-05 probe) — defect is still silent top-hit pick |
| Result | **F** |

### T02 — O3 baseline size (`fund_id=500`, Aug 2025, all slices off)

| Field | Value |
|---|---|
| Bytes / lines | **596,839 / 19,164** |
| `analysis_period` | start `2025-08-01`, end `2025-08-31`, `end_date_source=request` |
| Dates in payload | min **1995-07-31**, max **2026-08-07**; unique 364; **362 outside** requested window |
| Log | `logs/KS-1073_baseline_slices_off.txt` |
| Result | **F** (O2+O3) |

### T03 — Exact `search_term` → 500

| Field | Value |
|---|---|
| Input | `search_term="Citadel Kensington Global Strategies"`, same dates, slices off |
| Actual | success; `fund_id="500"`; resolution via search match solovis |
| Size | **597,032 B / 19,171 lines** |
| Dates | same O2 pattern (1995→2026) |
| Log | `logs/KS-1073_exact_search_term.txt` |
| Result | Resolution **P**; payload/date **F** |

### T04 — Precedence both params

| Field | Value |
|---|---|
| Input | `fund_id="500"` **and** `search_term="Citadel Investment"` |
| Expected | Prefer explicit `fund_id=500` **or** documented rule |
| Actual | **error** resolving to **986** via search — **ignores fund_id** |
| Result | **F** |

### T05 — Neither id nor term

| Actual | `Provide fund_id and/or search_term` |
| Result | **P** |

### T06 — Invalid fund id

| Actual | `Fund '99999999' not found in Solovis or Elasticsearch` |
| Result | **P** |

### T07 — Inverted dates

| Field | Value |
|---|---|
| Input | `start_date=2025-08-01`, `end_date=2025-01-01`, `fund_id=500`, slices off |
| Actual | **success**; `analysis_period` keeps inverted range; **585,151 B** |
| Log | `logs/KS-1073_inverted_dates.txt` |
| Result | **F** |

### T08 — Malformed `start_date`

| Field | Value |
|---|---|
| Input | `start_date="not-a-date"`, `end_date=2025-08-31`, `fund_id=500` |
| Actual | **success**; `analysis_period.start_date` literally `"not-a-date"`; **596,839 B** |
| Log | `logs/KS-1073_malformed_date.txt` |
| Result | **F** |

---

## Findings (for AM-14)

| ID | Finding | Severity |
|---|---|---|
| **O1** | Silent top-hit resolve on ambiguous `search_term` (now #1 = 986) | **S2 High** |
| **O2** | `start_date` does not scope returned time series | **S2 High** |
| **O3** | ~597 KB response with all optional slices disabled; no cap | **S2 High** |
| **NEW-P1** | When both provided, `search_term` overrides `fund_id` | **S2 High** |
| **NEW-D1** | Inverted date range accepted | **S3 Medium** |
| **NEW-D2** | Malformed `start_date` accepted | **S3 Medium** |
| **O7** | Failure detail as Python `dict` repr in string | **S3 Medium** |

---

## Evidence index

| File | Purpose |
|---|---|
| `logs/KS-1073_baseline_slices_off.txt` | O2/O3 baseline |
| `logs/KS-1073_exact_search_term.txt` | Exact-name resolve |
| `logs/KS-1073_inverted_dates.txt` | Inverted range |
| `logs/KS-1073_malformed_date.txt` | Bad start_date |
| This report | `KS-1073 1st Test Result.md` |

---

## Recommendation

- Mark KS-1073 **FAIL** for Cursor.
- Do **not** treat `fund_analyzer` as agent-safe until O1–O3 and date validation are fixed.
- Feed sizes into KS-1081 (AM-12); feed O1/precedence into KS-1079 (AM-10) / AM-14.
