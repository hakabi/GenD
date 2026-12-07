# KS-1079 — Error quality and agent-consumable failures

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1079 2nd Test — Consolidated Report — Errors structured, actionable and agent-consumable

> **Story:** [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) · **Draft ID:** AM-10 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1079 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:43–18:33 UTC · **24 rows, 62.5%**
> - `KS-1079 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:25–16:47 UTC · **28 rows, 67.9%**
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — merged catalogue **65.6%** against an 80% bar

---

## Executive verdict

**FAIL** on both clients independently, and on the merged catalogue. This story consolidates rather than generating traffic, so both halves drew from the tools exercised across [KS-1072](https://gendvn.atlassian.net/browse/KS-1072)…[KS-1078](https://gendvn.atlassian.net/browse/KS-1078).

Both testers reached the same structural conclusion, independently and in the same words: **every Terse error is an unhandled exception path; every Actionable one is a message somebody deliberately wrote.** There is no middle ground and almost no counter-example.

That reframes the remediation from *"improve eleven error messages"* to **"catch at the tool boundary and map to the house format this codebase already demonstrates."**

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Every error catalogued by tool and input class | P | P — 24 | P — 28 | **P — 32 merged** (§3) |
| AC2 | Each rated Actionable / Informative / Terse | P | P | P | **P** |
| AC3 | ≥ 80% Actionable or Informative | **F** — 72.7–76.2% | **F — 62.5%** | **F — 67.9%** | **F — 65.6% merged** (§4) |
| AC4 | No error contains raw SQL, stacks, internal paths | **F** — 3 leaks | **F** | **F** | **F — all three unchanged** (§5) |
| AC5 | **O7** — Python `dict` repr in `fund_analyzer` | Confirmed present | **P** | **P** | **P — FIXED** (§6) |
| AC6 | Errors that should offer recovery candidates do | **F** | Partial | Split | **Split — two exemplars, one regression** (§7) |
| AC7 | No tool returns a silent empty success on invalid input | 2 found | Both fixed, 2 new | Both fixed, 2 new | **Both FIXED — 2 new cases** (§8) |

**Consolidated verdict: FAIL**, unchanged.

---

## 3. Merged error catalogue — 32 rows

Union of both halves, deduplicated by (tool × input class). **A** = Actionable · **I** = Informative · **T** = Terse.

| # | Tool | Input class | Error / signal | Rating |
|---|---|---|---|:--:|
| 1 | `Search_Funds` | empty string | `"search_text is required."` | **A** |
| 2 | `Search_Funds` | unknown term | `"No funds found matching '99999999' in Elasticsearch indexes."` | I |
| 3 | `Search_Funds` | `!@#$%` | `status: success`, **`count: 320`** irrelevant funds | **T** |
| 4 | `search_albourne_funds` | wrong-source name | `"No Albourne funds found matching '…'"` | I |
| 5 | `fund_analyzer` | neither id nor term | `"Provide fund_id and/or search_term"` | **A** |
| 6 | `fund_analyzer` | unknown fund | `"Fund '99999999' not found in Solovis or Elasticsearch"` | I |
| 7 | `fund_analyzer` | calendar-invalid date | `"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` | **A** |
| 8 | `fund_analyzer` | inverted range | `"start_date must be on or before end_date"` | **A** |
| 9 | `fund_analyzer` | malformed date | client-side schema `pattern` rejection | **A** |
| 10 | `fund_analyzer` → dashboard | 1-period window | `"Length mismatch: Expected axis has 1 elements, new values have 3 elements"` | **T** |
| 11 | `fund_analyzer` → dashboard | 12-period window | `"'str' object has no attribute 'loc'"` | **T** |
| 12 | `fund_analyzer` → `fee_model` | default call | `"Can only use .dt accessor with datetimelike values"` | **T** |
| 13 | `get_top_funds_by_returns` | no period params | `"Either period_months or both start_date and end_date must be provided"` | **A** |
| 14 | `get_top` / `get_bottom` | **success** | `"error": "Successfully retrieved top 5 funds by returns"` | **T** |
| 15 | `get_fund_returns` | unknown id | `unresolved_fund_ids: ["99999999"]` | **A** |
| 16 | `get_benchmark_history` | name not `bbg_id` | `unresolved_benchmark_ids` + `hint` naming `search_crbm_index` | **A** |
| 17 | `calculate_crbm_returns` | inverted range | `"No benchmark returns found for the … period"` | **T** |
| 18 | `get_cambridge_benchmarks` | `as_of_date` omitted | `"'as_of_date'"` | **T** |
| 19 | `get_cambridge_benchmarks` | bad `asset_class` | `status: success`, `row_count: 0`, no signal | **T** |
| 20 | `query_fund_manager` | bad column | `"Column 'X' is not allowlisted… See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names)."` | I |
| 21 | `get_data` | blocked table | names restriction **and both** alternatives | **A** |
| 22 | `get_data` | semicolon | names rule, restates house predicate rules | **A** |
| 23 | `get_data` | `UNION` | same shape | **A** |
| 24 | `get_data` | `INSERT` | same shape | **A** |
| 25 | `get_data` | `--` comment | same shape | **A** |
| 26 | `describe_table` | unknown table | 21-frame Trino/Java stack under `status: "success"` | **T** |
| 27 | `list_tables` | unknown schema | `"unhashable type: 'dict'"` | **T** |
| 28 | `smpublic_main_v3` | no params | Flask *"Working outside of request context…"* | **T** |
| 29 | `get_rating_summary` | unknown id | `"No rating summary found for id='99999999' type='fund' source='None'"` | I |
| 30 | `get_rating_details` | no fixture | `"No rating detail found for id='500' … user='None' …"` | I |
| 31 | `get_user_info` | — | `"No user email found in request headers."` | I |
| 32 | `list_rating_details_by_user` | no identity | `"No user identity; returning empty rating list."` | I |

---

## 4. AC3 — 65.6% merged

| Rating | Count | Share |
|---|---:|---:|
| **Actionable** | 13 | 40.6% |
| **Informative** | 8 | 25.0% |
| **Terse** | 11 | 34.4% |
| **A + I** | **21 / 32** | **65.6%** |

| Sample | Score |
|---|---|
| Cursor, 24 rows | **62.5%** |
| Claude, 28 rows | **67.9%** |
| **Merged, 32 rows** | **65.6%** |
| Cycle 1 (Cursor / Claude, ~21–22 rows) | 76.2% / 72.7% |

**Not a like-for-like delta** — the samples differ in size and composition, and this catalogue includes tools that did not exist or did not fail in cycle 1. What *is* comparable is the cause.

**Four of the eleven Terse rows are new unhandled exceptions introduced in 0.9.7** (#10, #11, #12 from the `fund_analyzer` dashboard and `fee_model` regressions; #18 from the new Cambridge tool). Excluding them gives 21/28 = **75%** — flat against cycle 1 and still under the bar. Cursor's equivalent adjustment gives 71.4%.

**No improvement in two weeks, and every new failure is of the worst kind.**

---

## 5. AC4 — three leaks, all unchanged, one worse

| Leak | Tool | Status |
|---|---|---|
| Trino/Java stack + `mongodb.<schema>.<table>` | `describe_table` | **Unchanged — [KS-1095](https://gendvn.atlassian.net/browse/KS-1095).** Now also discloses **Trino 475** and build stamp `20260818_085524`, under `status: "success"` |
| Raw Python `"unhashable type: 'dict'"` | `list_tables` | **Unchanged — still no ticket** |
| Flask *"Working outside of request context"* | `smpublic_main_v3` | **Unchanged — still no ticket** |

Two of the three have now survived two cycles with no ticket raised.

**The criterion gap, widened.** Cycle 1 flagged that AC4 says *"no **error** contains raw SQL"* and so misses `query_fund_manager`'s SQL echo on **success**. Both halves confirm the gap is bigger: **all five datalake tools echo their generated SQL on success**, and `get_data`'s echo additionally reveals the cap-wrapping strategy (`… AS _mcp_cap LIMIT 1000`). Both testers recommend the same fix: **widen the criterion to "no response", not "no error".**

---

## 6. AC5 / O7 — fixed, confirmed on both clients

Cycle 1: `fund_analyzer` returned resolution detail as a **Python `dict` repr embedded in a string** — single quotes, not JSON, not machine-readable.

Both clients now observe proper nested JSON:

```json
"fund_resolution": {"search_matches": [], "search_term_ignored": true,
                    "method": "solovis_direct",
                    "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."}
```

Structured, parseable, and **richer** — `search_term_ignored` and `method` are new fields that explain the resolution decision rather than merely reporting it. **O7 can be closed.**

---

## 7. AC6 — two exemplars, one regression

**The standard, unchanged and still best in the catalog:**

```
get_data cannot query rating_detail; use get_rating_details (per id)
or list_rating_details_by_user (all rows for a user).
```

**New this build, and equally good:**

```json
"unresolved_benchmark_ids": ["MSCI World"],
"hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."
```

Names the failure, the fix, and the tool to call. It shipped in 0.9.7 as part of the [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) fix, and it is the pattern this story's consolidation recommendation asked for.

**The regression.** Cycle 1 held `query_fund_manager` up as *the* reference — it *"lists every allowlisted column by name."* It no longer does; the 31 names are replaced by a pointer to a Python constant no MCP caller can read. **A → I.** This story lost one exemplar in the same build that gained another.

**One caution worth carrying:** the new `hint` directs agents into `search_crbm_index`, which starves phrases under any `limit` ([KS-1075](https://gendvn.atlassian.net/browse/KS-1075) §4). The recovery message is right; the tool it recovers into is not.

---

## 8. AC7 — both original cases fixed, two new ones appear

**Fixed:**

| Case | Cycle 1 | **Now** |
|---|---|---|
| `get_fund_returns`, unknown id | success, 0 rows, no signal → [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `unresolved_fund_ids` names the id |
| `get_benchmark_history`, name not id | success, 0 rows, no signal → [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `unresolved_benchmark_ids` + `hint` |

Cycle 1 predicted these *"stem from the same datalake-response handling and may share a fix."* **They did** — the same `unresolved_*` pattern was applied to both.

**New, same class, both clients:**

| Case | Behaviour |
|---|---|
| `get_cambridge_benchmarks`, invalid `asset_class` | `status: success`, `row_count: 0`, no signal — indistinguishable from "no data for this period" |
| `Search_Funds("!@#$%")` | `status: success`, **`count: 320`** irrelevant funds — worse than silent empty; a **silent wrong** success, with no `limit` and no truncation flag |

**The fix pattern exists, works, and has not been applied to the tools that need it next.**

---

## 9. Remediation clusters — status against cycle 1's four

| # | Cluster | Status |
|---|---|---|
| 1 | Inverted date → misleading "no data" (NEW-9, 3+ tools) | **Partly fixed.** `fund_analyzer` now validates properly; `calculate_crbm_returns` still reports missing data. A working reference now exists in the same build |
| 2 | Silent-empty DatalakeApi pattern (2 tools) | **Fixed for both** — and needs applying to 2 new tools (§8) |
| 3 | Sanitize introspection and Flask errors | **Not started.** All three leaks unchanged |
| 4 | O7 → emit JSON; propagate the recovery template | **O7 fixed.** Template propagation went **backwards** — one exemplar gained, one lost |

---

## 10. A minor textual variance to confirm

The two halves record slightly different wording for two messages:

| Message | Claude captured | Cursor captured |
|---|---|---|
| `get_data` semicolon rejection | *"filter_cond is not allowed to contain semicolon (no stacked statements). Use a single-table boolean predicate only…"* | *"filter_cond must not contain a semicolon (stacked statements are blocked). Use only a single-table boolean predicate…"* |
| `calculate_crbm_returns` inverted range | *"No benchmark returns found for the **specified** period"* | *"No benchmark returns found for the **requested** period"* |

Almost certainly paraphrase in one report rather than two different server messages — the semantics and ratings are identical either way. Flagged rather than silently reconciled, since this story catalogues error text verbatim. **Worth one confirming call before any text is quoted into a ticket.**

---

## 11. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **BOUNDARY-1** | Every Terse error is an unhandled exception path; every Actionable one is hand-written. One boundary fix addresses all eleven | **High (structural)** | Both | **New framing, independently reached** |
| **KS-1095** | `describe_table` stack, Trino version + build stamp, under `status: "success"` | High | Both | **Unfixed** |
| **LIST-1** | `list_tables` raw `"unhashable type: 'dict'"` | Medium | Both | **Unfixed, no ticket** |
| **O10** | `smpublic_main_v3` raw Flask text | Medium | Both | **Unfixed, no ticket** |
| **ERR-REG-1** | `query_fund_manager` no longer lists allowlisted columns | Medium | Both | **New regression** |
| **ENV-1** | Success message in the `error` field | Medium | Claude | **New** |
| **ENV-2** | `describe_table` not-found as `status: "success"` | Medium | Both | **New** |
| **NEW-23-EXT** | SQL echo on all five datalake tools | Medium | Both | **Generalised** |
| **NONE-1** | Python `None` repr in user-facing text | Low | Both | **New** |
| **NEW-9** | Inverted dates → "no data" on `calculate_crbm_returns` | Medium | Both | **Partly fixed elsewhere, no ticket** |
| **O7** | Python dict repr in `fund_analyzer` | — | Both | **FIXED** |

---

## 12. Recommendation

| Question | Answer |
|---|---|
| Does KS-1079 pass? | **No — FAIL**, 65.6% merged |
| Client divergence? | **None on substance.** Score gap is sample size; two message-wording variances flagged in §10 |
| Net direction | **Roughly flat** — real fixes landed, offset by new raw-exception paths |

### Next steps

1. **Fix at the boundary, not per message.** Wrap tool dispatch; map uncaught exceptions to the house format. That single change addresses rows 10, 11, 12, 17, 18, 26, 27 and 28.
2. **Restore the `query_fund_manager` column list** — 31 names is small enough to inline, and this story depends on it as an exemplar.
3. **File LIST-1 and O10.** Two cycles, no tickets.
4. **Widen AC4 to "no response"** so the SQL echo falls in scope.
5. **Apply the `unresolved_*` pattern** to `get_cambridge_benchmarks` and to `Search_Funds`'s garbage-match path.
6. **Close O7.**

---

## 13. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| Source retests | `KS-1072`…`KS-1078` `2nd Consolidated report.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1079 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1079 — read-only |

**Redaction:** error texts are reproduced verbatim as the catalogue requires. No credentials, connection strings or personal data appear in any of them.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1079 2nd Test — Claude Result — Errors structured, actionable and agent-consumable

> **Story:** [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) · **Draft ID:** AM-10 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:25–16:47 UTC — consolidated from the [KS-1072](https://gendvn.atlassian.net/browse/KS-1072)…[KS-1078](https://gendvn.atlassian.net/browse/KS-1078) retests, no new traffic generated
> **Jira:** read-only this pass
> **Status:** **FAIL** — unchanged. Actionability **67.9%** against an 80% bar

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | Every error catalogued by tool and input class | P | **P** — **28 rows** (§3) |
| AC2 | Each error rated Actionable / Informative / Terse | P | **P** |
| AC3 | ≥ 80% rated Actionable or Informative | **F** — 72.7–76.2% | **F — 67.9%** (§4) |
| AC4 | No error contains raw SQL, stack traces, internal paths | **F** — 3 leaks | **F — 3 leaks, all unchanged** (§5) |
| AC5 | **O7** — Python `dict` repr in `fund_analyzer` output | Confirmed present | **P — FIXED** (§6) |
| AC6 | Errors that should offer recovery candidates do | **F** | **Split — two new best-in-class, one regression** (§7) |
| AC7 | No tool returns a silent empty success on invalid input | 2 found | **Both FIXED — but 2 new ones found** (§8) |

**Story verdict: FAIL**, unchanged.

---

## 2. The single finding that explains this story

Every **Terse** error in the catalogue is an **unhandled exception path** — raw Python, Java or Flask text reaching the caller verbatim. Every **Actionable** error is a message somebody deliberately wrote.

There is no middle ground and almost no counter-example. The catalog does not have an "error style" problem; it has a **boundary problem**. Where a developer anticipated a failure the message is often excellent — better than most APIs. Where they did not, whatever the runtime threw is passed straight through.

That reframes the remediation from "improve 9 error messages" to "catch at the tool boundary and map to the house format that this same codebase already demonstrates in `get_data`".

---

## 3. Error catalogue — 28 rows

**A = Actionable** (says what to do next) · **I = Informative** (says what went wrong) · **T = Terse** (neither)

| # | Tool | Input class | Error / signal | Rating |
|---|---|---|---|:--:|
| 1 | `Search_Funds` | empty string | `"search_text is required."` | **A** |
| 2 | `Search_Funds` | unknown term | `"No funds found matching '99999999' in Elasticsearch indexes."` | I |
| 3 | `search_albourne_funds` | wrong-source name | `"No Albourne funds found matching '…' in Elasticsearch."` | I |
| 4 | `fund_analyzer` | neither id nor term | `"Provide fund_id and/or search_term"` | **A** |
| 5 | `fund_analyzer` | unknown fund | `"Fund '99999999' not found in Solovis or Elasticsearch"` | I |
| 6 | `fund_analyzer` | calendar-invalid date | `"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"` | **A** |
| 7 | `fund_analyzer` | inverted range | `"start_date must be on or before end_date"` | **A** |
| 8 | `fund_analyzer` | malformed date | client-side schema `pattern` rejection | **A** |
| 9 | `fund_analyzer` → dashboard | 1-period window | `"Length mismatch: Expected axis has 1 elements, new values have 3 elements"` | **T** |
| 10 | `fund_analyzer` → dashboard | 12-period window | `"'str' object has no attribute 'loc'"` | **T** |
| 11 | `fund_analyzer` → `fee_model` | default call | `"Can only use .dt accessor with datetimelike values"` | **T** |
| 12 | `get_top_funds_by_returns` | no period params | `"Either period_months or both start_date and end_date must be provided"` | **A** |
| 13 | `get_top`/`get_bottom` | **success** | `"error": "Successfully retrieved top 5 funds by returns"` | **T** |
| 14 | `get_fund_returns` | unknown id | `unresolved_fund_ids: ["99999999"]` | **A** |
| 15 | `get_benchmark_history` | name not `bbg_id` | `unresolved_benchmark_ids` + `hint: "Pass Bloomberg ids… Resolve names with search_crbm_index first."` | **A** |
| 16 | `calculate_crbm_returns` | inverted range | `"No benchmark returns found for the specified period"` | **T** |
| 17 | `get_cambridge_benchmarks` | `as_of_date` omitted | `"'as_of_date'"` | **T** |
| 18 | `query_fund_manager` | bad column | `"Column 'X' is not allowlisted… See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names)."` | I |
| 19 | `get_data` | blocked table | `"get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user)."` | **A** |
| 20 | `get_data` | semicolon | `"filter_cond is not allowed to contain semicolon (no stacked statements). Use a single-table boolean predicate only…"` | **A** |
| 21 | `get_data` | `UNION` | same shape | **A** |
| 22 | `describe_table` | unknown table | 21-frame Trino/Java stack, under `status: "success"` | **T** |
| 23 | `list_tables` | unknown schema | `"unhashable type: 'dict'"` | **T** |
| 24 | `smpublic_main_v3` | no params | Flask `"Working outside of request context…"` | **T** |
| 25 | `get_rating_summary` | unknown id | `"No rating summary found for id='99999999' type='fund' source='None'"` | I |
| 26 | `get_rating_details` | no fixture | `"No rating detail found for id='500' type='fund' user='None' source='solovis'"` | I |
| 27 | `get_user_info` | — | `"No user email found in request headers."` | I |
| 28 | `list_rating_details_by_user` | no identity | `"No user identity; returning empty rating list."` | I |

---

## 4. AC3 — 67.9%, below the bar

| Rating | Count | Share |
|---|---:|---:|
| **Actionable** | 11 | 39.3% |
| **Informative** | 8 | 28.6% |
| **Terse** | 9 | 32.1% |
| **A + I** | **19 / 28** | **67.9%** |

Against cycle 1's 76.2% (Cursor) and 72.7% (Claude Code). **The samples are not the same size**, so this is not a like-for-like delta — my catalogue has 28 rows against their ~21–22, and includes tools that did not exist or did not fail in cycle 1.

What is comparable is the direction and the cause. Three of the nine Terse rows (**#9, #10, #11**) are **new unhandled exceptions introduced in 0.9.7** — the `fund_analyzer` dashboard and `fee_model` slice regressions. Excluding those three, the rate is 19/25 = **76%** — flat against cycle 1 and still under 80%.

So: no improvement in two weeks, and the new failures are all of the worst kind.

---

## 5. AC4 — three leaks, all unchanged, one worse

| Leak | Tool | Status |
|---|---|---|
| Trino/Java stack + `mongodb.<schema>.<table>` | `describe_table` | **Unchanged — [KS-1095](https://gendvn.atlassian.net/browse/KS-1095).** Now also discloses **Trino version 475** and build stamp `20260818_085524`, and arrives under `status: "success"` |
| Raw Python `"unhashable type: 'dict'"` | `list_tables` | **Unchanged — still no ticket** |
| Flask `"Working outside of request context"` | `smpublic_main_v3` | **Unchanged — still no ticket** |

Two of the three have now survived two cycles with no ticket raised.

### The criterion gap, widened

Cycle 1 flagged that this criterion says *"no **error** contains raw SQL"* and so misses `query_fund_manager`'s SQL echo on **success**. That gap is bigger than recorded: **all five datalake tools echo their generated SQL on success** — `show_schemas`, `list_tables`, `describe_table`, `get_data` and `query_fund_manager`. The `get_data` echo additionally reveals the cap-wrapping strategy:

```sql
SELECT * FROM (SELECT * FROM cambridge_benchmark WHERE (…)) AS _mcp_cap LIMIT 1000
```

The re-test recommendation from cycle 1 stands and should be applied: **widen the criterion to "no response", not "no error".**

---

## 6. AC5 / O7 — fixed

Cycle 1: `fund_analyzer` returned resolution detail as a **Python `dict` repr embedded in a string** — single quotes, not JSON, not machine-readable.

On 0.9.7 the same field is proper nested JSON:

```json
"fund_resolution": {"search_matches": [], "search_term_ignored": true,
                    "method": "solovis_direct",
                    "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."}
```

Structured, parseable, and richer than before — `search_term_ignored` and `method` are new fields that explain the resolution decision rather than merely reporting it. **O7 can be closed.**

---

## 7. AC6 — recovery candidates: two exemplars, one regression

**The standard, unchanged and still the best in the catalog:**

```
get_data cannot query rating_detail; use get_rating_details (per id)
or list_rating_details_by_user (all rows for a user).
```

**New this build, and equally good:**

```
"unresolved_benchmark_ids": ["MSCI World"],
"hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."
```

That `hint` field names the failure, the fix, and the tool to call. It is the pattern the rest of the catalog should copy, and it shipped in 0.9.7 as part of the [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) fix.

**The regression.** Cycle 1 held `query_fund_manager` up as *the* reference — it *"lists every allowlisted column by name."* It no longer does:

```
Column 'not_a_real_column' is not allowlisted for query_fund_manager.
See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names).
```

The 31 names have been replaced by a pointer to a Python constant in `datalake_api.py` that no MCP caller can read. It dropped from **A** to **I**, and this story lost one of its two exemplars in the same build that gained a new one.

---

## 8. AC7 — both silent-empty cases fixed, two new ones appear

**Fixed:**

| Case | Cycle 1 | **Now** |
|---|---|---|
| `get_fund_returns`, unknown id | success, 0 rows, no signal → [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `unresolved_fund_ids` names the id |
| `get_benchmark_history`, name not id | success, 0 rows, no signal → [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `unresolved_benchmark_ids` + `hint` |

Cycle 1 predicted these *"stem from the same datalake-response handling and may share a fix."* They did — the same `unresolved_*` pattern was applied to both.

**New, in the same class:**

| Case | Behaviour |
|---|---|
| `get_cambridge_benchmarks` with an invalid `asset_class` | `status: success`, `row_count: 0`, no signal. Indistinguishable from "no data for this period" |
| `Search_Funds("!@#$%")` | `status: success`, **`count: 320`** irrelevant funds. Worse than a silent empty — a **silent wrong** success, with no `limit` and no truncation flag |

The fix pattern exists and works. It has not been applied to the tools that need it next.

---

## 9. Remediation clusters — status against cycle 1's four

| # | Cluster | Status |
|---|---|---|
| 1 | Inverted date → misleading "no data" (NEW-9, 3+ tools) | **Partly fixed.** `fund_analyzer` now validates properly; `calculate_crbm_returns` still reports missing data. A working reference now exists in the same build |
| 2 | Silent-empty DatalakeApi pattern (2 tools) | **Fixed for both** — and needs applying to 2 new tools (§8) |
| 3 | Sanitize introspection and Flask errors | **Not started.** All three leaks unchanged |
| 4 | O7 → emit JSON; propagate the recovery-candidate template | **O7 fixed.** Template propagation went **backwards** — one exemplar gained, one lost |

---

## 10. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **BOUNDARY-1** | Every Terse error is an unhandled exception path; every Actionable one is hand-written. One boundary fix addresses all nine | **High (structural)** | **New framing** |
| **KS-1095** | `describe_table` stack trace, now with Trino version + build stamp, under `status: "success"` | High | **Unfixed** |
| **LIST-1** | `list_tables` raw `"unhashable type: 'dict'"` | Medium | **Unfixed, no ticket** |
| **O10** | `smpublic_main_v3` raw Flask text | Medium | **Unfixed, no ticket** |
| **ERR-REG-1** | `query_fund_manager` no longer lists allowlisted columns | Medium | **New regression** |
| **ENV-1** | Success message in the `error` field on top/bottom funds | Medium | **New** |
| **ENV-2** | `describe_table` not-found returned as `status: "success"` | Medium | **New** |
| **NEW-23-EXT** | SQL echo on **all five** datalake tools, incl. cap-wrapping strategy | Medium | **Generalised** |
| **NONE-1** | Python `None` repr in user-facing text — `user='None'`, `source='None'` | Low | **New** |
| **NEW-9** | Inverted dates → "no data" on `calculate_crbm_returns` | Medium | **Partly fixed elsewhere, no ticket** |
| **O7** | Python dict repr in `fund_analyzer` | — | **FIXED** |

---

## 11. Verdict

**FAIL**, unchanged, at **67.9%** against an 80% bar.

The story is genuinely two-sided this cycle. The [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) and [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) silent-empty defects are properly fixed with a consistent `unresolved_*` pattern; O7's unparseable dict repr is now clean JSON; `fund_analyzer`'s date validation went from three failures to three of the catalogue's best messages; and `get_benchmark_history`'s new `hint` field is the strongest recovery message in the catalog.

Against that: not one of the three leaks has been touched, two of them still have no ticket after two cycles, the reference error this story was built around has been degraded, three new raw-exception paths appeared in 0.9.7, and two new silent-success cases arrived in tools that could have inherited the fix that already exists.

The net is roughly flat. What changed is that the remedy is now clearly visible **inside the same codebase** — `get_data`'s blocked-table message and `get_benchmark_history`'s hint are the template, and the failures are all on paths where nobody wrote a message at all.

### Recommended next steps

1. **Fix at the boundary, not per message.** Wrap tool dispatch, map uncaught exceptions to the house format. That single change addresses rows 9, 10, 11, 17, 22, 23 and 24.
2. **Restore the `query_fund_manager` column list** — 31 names is small enough to inline and this story depends on it as an exemplar.
3. **File LIST-1 and O10.** Two cycles, no tickets.
4. **Widen AC4 to "no response"** so the SQL echo is in scope.
5. **Apply the `unresolved_*` pattern** to `get_cambridge_benchmarks` and to `Search_Funds`'s garbage-match path.
6. **Close O7.**

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| Source retests | `KS-1072`, `KS-1073`, `KS-1074`, `KS-1075`, `KS-1076`, `KS-1078` `2nd Claude Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1079 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1079 (read-only) |

**Redaction:** error texts are reproduced verbatim as required for the catalogue. No credentials, connection strings or personal data appear in any of them.

---

# Part 3 — Cursor half (raw evidence)

# KS-1079 Cursor Result — Verify errors are structured, actionable and agent-consumable (2nd test)

> **Story:** [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) · **Draft ID:** AM-10 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:43–18:33 UTC (catalogue from tools exercised this pass + KS-1078 probes)  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **FAIL** — Actionable+Informative **62.5%** vs **80%** bar; stack/Flask leaks unchanged; O7 fixed

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped  
Ratings: **A** Actionable · **I** Informative · **T** Terse

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Error catalogue produced | **P** | **24** Cursor-exercised rows (§3) |
| Rated A / I / T | **P** | |
| ≥80% Actionable or Informative | **F** | **15/24 = 62.5%** (Claude 2nd: **67.9%** on 28 rows) |
| No stacks / raw infra in errors | **F** | NEW-16 + LIST-1 + O10 still leak |
| O7 (`fund_analyzer` dict-repr) | **P — FIXED** | Nested JSON `fund_resolution` |
| Recovery candidates where expected | **Partial** | Blocked-table + benchmark `hint` excellent; QFM allowlist regressed to pointer |
| Silent empty / silent wrong | **F** | Cambridge silent empty; `Search_Funds("!@#$%")` → **320** irrelevant hits |

**Overall:** **FAIL** — same story shape as Claude 2nd; Cursor sample slightly colder on % because it includes new `fund_analyzer` slice exceptions.

---

## Environment

| Item | Value |
|---|---|
| Build | **0.9.7** (`health_check`) |
| Cross-ref | Claude 2nd (`KS-1079 2nd Test Result.md`) — FAIL @ 67.9% |
| Source probes | Live Cursor calls this pass (KS-1078 + error-quality spot checks) |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd (Cursor)** |
|---|---|---|---|
| AC1 | Every error catalogued by tool / input class | P | **P** — 24 rows |
| AC2 | Each rated A / I / T | P | **P** |
| AC3 | ≥80% A or I | F (~73–76%) | **F — 62.5%** |
| AC4 | No raw SQL / stacks / paths / secrets | F | **F** — 3 leaks unchanged |
| AC5 | O7 dispositioned | Present | **P — FIXED** (JSON) |
| AC6 | Recovery candidates where expected | F | **Partial** — exemplars + QFM regression |
| AC7 | No silent empty success on invalid input | 2 found | **Prior 2 fixed; 2 new cases** |

---

## Error catalogue — 24 rows (Cursor-exercised)

| # | Tool | Input class | Error / signal | Rating |
|---|---|---|---|:--:|
| 1 | `Search_Funds` | empty string | `"search_text is required."` | **A** |
| 2 | `Search_Funds` | `!@#$%` | `status:success`, **`count:320`** irrelevant funds (silent wrong) | **T** |
| 3 | `fund_analyzer` | no id/term | `"Provide fund_id and/or search_term"` | **A** |
| 4 | `fund_analyzer` | inverted dates | `"start_date must be on or before end_date"` | **A** |
| 5 | `fund_analyzer` → dashboard | default slices | `"'str' object has no attribute 'loc'"` | **T** |
| 6 | `fund_analyzer` → fee_model | default slices | `"Can only use .dt accessor with datetimelike values"` | **T** |
| 7 | `calculate_crbm_returns` | inverted range | `"No benchmark returns found for the requested period"` | **T** |
| 8 | `get_fund_returns` | unknown id | `unresolved_fund_ids: ["99999999"]` | **A** |
| 9 | `get_benchmark_history` | name not bbg_id | `unresolved_benchmark_ids` + `hint` (resolve via `search_crbm_index`) | **A** |
| 10 | `get_cambridge_benchmarks` | omit `as_of_date` | `"'as_of_date'"` | **T** |
| 11 | `get_cambridge_benchmarks` | bad `asset_class` | `status:success`, `row_count:0`, no signal | **T** |
| 12 | `query_fund_manager` | bad column | `"Column 'not_a_real_column' is not allowlisted for query_fund_manager. See FUND_MANAGER_MCP_ALLOWED_COLUMNS / tool docs (31 allowed names)."` | **I** |
| 13 | `get_data` | blocked `rating_detail` | names restriction + both alternate tools | **A** |
| 14 | `get_data` | semicolon | names rule + restates house predicate rules | **A** |
| 15 | `get_data` | `UNION` | same shape | **A** |
| 16 | `get_data` | `INSERT` | same shape | **A** |
| 17 | `get_data` | `--` comment | same shape | **A** |
| 18 | `describe_table` | unknown table | 21-frame Trino/Java stack under `status:"success"` | **T** |
| 19 | `list_tables` | unknown schema | `"unhashable type: 'dict'"` | **T** |
| 20 | `smpublic_main_v3` | no params | Flask “Working outside of request context…” | **T** |
| 21 | `get_rating_summary` | unknown id | `"No rating summary found for id='99999999' type='fund' source='None'"` | **I** |
| 22 | `get_rating_details` | no fixture | `"No rating detail found for id='500' type='fund' user='None' source='solovis'"` | **I** |
| 23 | `get_user_info` | — | `"No user email found in request headers."` | **I** |
| 24 | `list_rating_details_by_user` | no identity | `"No user identity; returning empty rating list."` | **I** |

### AC3 score

| Rating | Count | Share |
|---|---:|---:|
| **Actionable** | 10 | 41.7% |
| **Informative** | 5 | 20.8% |
| **Terse** | 9 | 37.5% |
| **A + I** | **15 / 24** | **62.5%** |

Claude 2nd: **19/28 = 67.9%**. Different sample sizes; both miss **80%**. Direction agrees: unhandled-exception paths dominate Terse rows.

Excluding three new `fund_analyzer` / Cambridge terse exceptions (#5, #6, #10) → 15/21 = **71.4%** — still under bar, flat vs cycle 1.

---

## AC4 — leaks (unchanged)

| Leak | Tool | Status |
|---|---|---|
| Trino/Java stack + `mongodb.<schema>.<table>` + Trino 475 build stamp | `describe_table` | **Unfixed (KS-1095)**; arrives under `status:"success"` |
| Raw Python `"unhashable type: 'dict'"` | `list_tables` | **Unfixed; still no ticket** |
| Flask request-context text | `smpublic_main_v3` | **Unfixed; still no ticket** |

SQL echo on **success** paths remains out of AC4’s literal wording; still present on all datalake tools (NEW-23-EXT) — widen criterion to “no response” recommended (same as Claude).

---

## AC5 / O7 — fixed (Cursor confirmed)

`fund_analyzer` now returns parseable nested JSON:

```json
"fund_resolution": {
  "search_matches": [],
  "method": "solovis_direct",
  "resolved_fund_name": "Citadel Kensington Global Strategies Fund Ltd."
}
```

**O7 can be closed.**

---

## AC6 — recovery candidates

| Example | Rating | Notes |
|---|---|---|
| `get_data` blocked `rating_detail` | **A** | Still best-in-catalog |
| `get_benchmark_history` `hint` | **A** | New exemplar (KS-1090 fix) |
| `query_fund_manager` allowlist | **I** | **Regression** — no longer lists the 31 names; points at `FUND_MANAGER_MCP_ALLOWED_COLUMNS` |

---

## AC7 — silent empty / silent wrong

| Case | Behaviour | Status |
|---|---|---|
| `get_fund_returns` unknown id | `unresolved_fund_ids` | **Fixed** (KS-1087) |
| `get_benchmark_history` name-as-id | `unresolved_*` + `hint` | **Fixed** (KS-1090) |
| `get_cambridge_benchmarks` bad class | success, 0 rows, no signal | **New** |
| `Search_Funds("!@#$%")` | success, **320** hits | **New** (silent wrong) |

---

## Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **BOUNDARY-1** | Terse = unhandled exception path; Actionable = hand-written | High (structural) | Agrees with Claude |
| **KS-1095** | `describe_table` stack under `success` | High | Unfixed |
| **LIST-1** / **O10** | Raw Python / Flask | Medium | Unfixed, no tickets |
| **ERR-REG-1** | QFM no longer inlines allowlist | Medium | Regression |
| **O7** | dict-repr in `fund_analyzer` | — | **FIXED** |
| **NEW-9** | Inverted dates → “no data” on CRBM | Medium | Partly fixed elsewhere |
| **NONE-1** | `source='None'` / `user='None'` in user-facing text | Low | Present |

---

## Recommendation

1. Catch at tool boundary; map uncaught exceptions to house error format (`get_data` validators / benchmark `hint`).  
2. Restore QFM inline column list.  
3. File LIST-1 and O10.  
4. Apply `unresolved_*` pattern to Cambridge + harden `Search_Funds` garbage path.  
5. Close O7.  
6. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| Claude 2nd | `Aloha Server/Test Result/2nd Test/KS-1079 2nd Test Result.md` |
| Companion probes | `KS-1078 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1079 1st Test Result.md` |
