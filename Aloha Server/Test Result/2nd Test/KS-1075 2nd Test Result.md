# KS-1075 — Benchmark and CRBM tool group

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1075 2nd Test — Consolidated Report — Benchmark and CRBM tool group

> **Story:** [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) · **Draft ID:** AM-06 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1075 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:20–17:23 UTC
> - `KS-1075 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:36–16:40 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — cycle-1 verdict was PASS WITH FINDINGS. [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) is fixed; the group gained a fourth tool that cannot be used as documented

---

## Executive verdict

Both clients independently reach **FAIL**, and for the same reason — not because anything regressed, but because **the group grew and nobody tested the new member**.

This story was executed when the benchmark/CRBM group had **three** tools. Build 0.9.7 added **`get_cambridge_benchmarks`**, which belongs squarely in this group and whose own description positions it against the other two. It has never been covered by any story's acceptance criteria, and **all three of its defects are now reproduced on both clients**.

[KS-1090](https://gendvn.atlassian.net/browse/KS-1090) is properly fixed. Date scoping — this group's traditional strength — still holds on both clients.

---

## Tool matrix — both clients

| Tool | Happy path | Edge / defect | **Verdict** |
|---|---|---|:--:|
| `search_crbm_index` | **P** — `"MSCI World"` → `NDDUWI Index.USD` | **F** — starves under any `limit` | Pass with finding |
| `get_benchmark_history` | **P** — 3 rows, all in window | **FIXED** — `unresolved` + `hint` | **P** |
| `get_fund_crbm` | **P** — fund 500, 4 comps, 100% | Omit → 604 funds, uncapped | P, feeds [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) |
| `calculate_crbm_returns` | **P** — 53 weekly rows, scoped | Inverted dates → NEW-9 | Pass with finding |
| **`get_cambridge_benchmarks`** | **F** | CB-1 / CB-2 / CB-3 | **F** |

**3 of 4 core tools usable; group ≈75% with Cambridge in scope → below the 80% bar.**

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | `search_crbm_index` resolves a name to a `bbg_id` | P | P* | P* | **P\*** — works unbounded; **starves under any limit** (§4) |
| AC2 | `get_benchmark_history` bounded history for that id | P | P | P | **P** — 3 rows, all in window |
| AC3 | Name where `bbg_id` expected → clear error naming the fix | **F** | **P\*** | **P\*** | **P\* — FIXED** (§3) |
| AC4 | `get_fund_crbm` with a valid `fund_id` | P | P | P | **P** |
| AC5 | `get_fund_crbm` omit `fund_id` — record size, file if unbounded | Satisfied, unbounded | Unchanged | Unchanged | **Unchanged — still unbounded** (§5) |
| AC6 | `calculate_crbm_returns` happy + inverted range | Split | Split | Split | **Split — unchanged** (§6) |
| AC7 | Date ranges honoured in returned series | P | P | P | **P** — the group's strength |
| AC8 | Pass rate ≥ 80% | P | **F** | **F** | **F** — 3 of 4 = 75% |

**Consolidated verdict: FAIL.**

---

## 3. [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) — fixed, confirmed on both clients

Cycle 1: passing a benchmark **name** where a `bbg_id` was expected returned `status: success`, 0 rows, no explanation. The complaint was precise — *"an agent cannot tell 'this benchmark has no data' from 'you passed the wrong kind of identifier'."*

Both clients now observe:

```json
{"row_count": 0,
 "benchmark_ids_requested": ["MSCI World"],
 "unresolved_benchmark_ids": ["MSCI World"],
 "returns": [],
 "hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."}
```

Both halves of the criterion are met. `unresolved_benchmark_ids` separates "unknown identifier" from "no data", and the **`hint` field names the fix — including the tool to call**. This is the same remediation pattern as [KS-1087](https://gendvn.atlassian.net/browse/KS-1087)'s `unresolved_fund_ids`, applied consistently.

As with KS-1087, the envelope is still `status: "success"` rather than an error. Both clients flag it; the substance is clearly addressed.

**Happy path, both clients:** `["NDDUWI Index.USD"]`, 2026-01-01 → 2026-03-31, monthly → **3 rows** — `2026-01-31` `0.022379`, `2026-02-28` `0.007325`, `2026-03-31` `-0.063695`. Every date inside the request. AC2 and AC7 hold.

---

## 4. `search_crbm_index` — starvation confirmed on both clients, and it now matters more

**Multi-name (NEW-22), both clients:** `names=["S&P 500","MSCI World"]`, `limit=4` → **4 MSCI World variants, 0 S&P 500 rows.**

**Single-name (NEW-22-EXT), both clients — new this cycle:** `names="S&P 500"`, `limit=5` → five **sector sub-indices**; the S&P 500 head index is absent.

The limit is applied **before** relevance ordering. Unbounded, the tool works — Cursor's `"MSCI World"` at `limit=10` correctly surfaces `NDDUWI Index.USD`.

**Why this is now more serious than in cycle 1.** [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)'s new `hint` explicitly sends agents into this tool. The recovery message is right; the resolver it recovers into hands back a plausible wrong id, and `get_benchmark_history` accepts whatever id it is given. As Cursor puts it: *the hint now points agents into a starved resolver.* Every call in the chain reports success and the answer is for the wrong index.

---

## 5. `get_fund_crbm` — unchanged, and the two size measurements reconcile

| | Cycle 1 | Cursor 2nd | Claude 2nd |
|---|---|---|---|
| `fund_id: 500` | 4 comps, 100%, beta 0.2437 | 4 comps, 100%, beta **0.2434996253** | identical |
| Omit `fund_id` | 602 funds, ~370 KB | **604 funds, ~192 KB / 7,262 lines** | **604 funds, 371,757 chars / 13,581 lines** |
| Cap / `limit` | none | none | none |
| Duration | ~86–90 s (NEW-18) | — | ~90 s |

**The size difference is configuration, not divergence.** Cursor called it with `include_weights=false, include_benchmark_info=false`; Claude used the defaults (both on). Same 604 funds, different field sets. Both uncapped, both spooled rather than handled inline.

Components for fund 500, identical on both: `LEGATRUU INDEX.USD` 10%, `NDDUWI INDEX.USD` 20%, `SBMMTB3 INDEX.USD` 60%, `SPGSCI INDEX.USD` 10%, `is_balanced: true`. Beta differs from cycle 1 only in the fourth decimal, consistent with a later `as_of_date` (2026-08-21).

[KS-1093](https://gendvn.atlassian.net/browse/KS-1093) unfixed; NEW-18 latency unchanged.

---

## 6. `calculate_crbm_returns` — happy path good, inverted dates unchanged

**Happy path, both clients:** fund 500, 2025-08-01 → 2026-07-31, weekly → **53 rows**, first `2025-08-01`, last `2026-07-31`, all in window, component weights summing to 1.0.

**Inverted range, both clients:** `start_date: 2026-07-31`, `end_date: 2026-01-01` → `"No benchmark returns found for the specified period"`.

A data-availability message for what is a validation failure. Third occurrence of **NEW-9**, still deferred, still no ticket.

**Now an internal inconsistency worth naming:** on the same build, `fund_analyzer` rejects the identical mistake with `"start_date must be on or before end_date"` ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §3). One tool validates and says so; its sibling in the same group blames the data. An agent seeing the latter will retry with different dates rather than fixing the argument order — and **a working reference implementation now exists in the same codebase.**

---

## 7. `get_cambridge_benchmarks` — all three defects now dual-client

| ID | Defect | Cursor | Claude | Confirmation |
|---|---|---|---|---|
| **CB-1** | `as_of_date` documented optional but **functionally required** — `{"status":"error","error":"'as_of_date'"}`, a bare `KeyError` repr | ✅ Buyout / Global, **~77 s to fail** | ✅ valid **and** invalid class/geography, **~79 s** | **Two-client** |
| **CB-2** | Wrong exact-match labels → `status: success`, `row_count: 0` — silent empty, indistinguishable from "no data" | ✅ `NotARealClass` + valid date | ✅ `"Private Equity"` | **Two-client** |
| **CB-3** | `limit` **silently ignored** on the `as_of_date` path — the only path that works | ✅ `limit=2` → **550 rows, ~1.12 MB** | ✅ `limit: 2` → 550 rows, 1,147,397 bytes | **Two-client, byte-identical** |

**Net: the documented bounded call errors out, and the working call is unbounded.**

Two details worth carrying into the ticket. The failure is **slow** — ~77–79 s on both clients, suggesting the tool queries the table then falls over on the missing key rather than validating up front. And the real vocabulary (`Buyout`, `Energy`, `Growth Equity`) is recoverable only by querying `ks_model.cambridge_benchmark` directly — **no catalog tool enumerates it**, in a group whose other members have `search_crbm_index` precisely for that purpose.

---

## 8. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **CB-1** | Documented-optional `as_of_date` required; raw `KeyError`; ~77–79 s to fail | **High** | Both | **New** |
| **CB-3** | `limit` inert on the only working path — 550 rows / 1.1 MB | **High** | Both | **New** |
| **CB-2** | Exact-match labels, no discovery path; wrong values → silent empty success | Medium | Both | **New** |
| **NEW-22 / EXT** | `search_crbm_index` starves phrases under a limit — multi- **and** single-name | **High** | Both | **Confirmed**; [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **KS-1093** | `get_fund_crbm` omit-filter: 604 funds, no cap | Medium | Both | **Unfixed** |
| **NEW-18** | ~90 s latency on the omit-filter call | Medium | Both | **Unchanged** |
| **NEW-9** | Inverted dates report missing data, not bad input | Medium | Both | **Unchanged, still no ticket** |
| **KS-1090 / NEW-11** | Name-instead-of-`bbg_id` | — | Both | **FIXED** |

---

## 9. Recommendation

| Question | Answer |
|---|---|
| Does KS-1075 pass? | **No — FAIL**, on coverage rather than regression |
| Client divergence? | **None** — the `get_fund_crbm` size gap is a config difference, explained in §5 |
| Close any bugs? | **[KS-1090](https://gendvn.atlassian.net/browse/KS-1090)** — dual-client evidence in §3 |
| New tickets | **CB-1, CB-2, CB-3** — all three now dual-client and ready to file |

### Next steps

1. **Add `get_cambridge_benchmarks` to this story's scope** and file CB-1/CB-2/CB-3. CB-1 and CB-3 are High.
2. **Close [KS-1090](https://gendvn.atlassian.net/browse/KS-1090).**
3. **Raise NEW-22 in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) to a ticket** — it is now in the path the catalog's own best hint recommends.
4. **File NEW-9.** Three cycles, three occurrences, no ticket — and §6 shows the same build validating correctly in a sibling tool.
5. [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) and NEW-18 unchanged on `get_fund_crbm`.
6. **Update the story scope when the catalog changes.** This story failed because its tool group grew and no acceptance criterion followed.

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| CB-3 payloads | Both clients — ~1.12 MB, 550 rows for `limit: 2` |
| `search_crbm_index` detail | `KS-1072 2nd Test Result.md` §5 |
| Catalog entry | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` §6 |
| 1st cycle | `Aloha Server/Test Result/KS-1075 1st Test Result.md` · `logs/KS-1075_get_fund_crbm_omit.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1075 — read-only |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1075 2nd Test — Claude Result — Benchmark and CRBM tool group

> **Story:** [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) · **Draft ID:** AM-06 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:36–16:40 UTC
> **Tools:** `get_benchmark_history`, `get_fund_crbm`, `calculate_crbm_returns`, **`get_cambridge_benchmarks` (new)**; uses `search_crbm_index` for id resolution
> **Jira:** read-only this pass
> **Status:** **FAIL** — cycle-1 verdict was PASS WITH FINDINGS. [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) is fixed, but the group gained a fourth tool that cannot be called as documented

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. The group grew and nobody tested the new member

This story was executed when the benchmark/CRBM group had **three** tools. Build 0.9.7 added **`get_cambridge_benchmarks`**, which sits squarely in this group — Cambridge Associates private-market benchmarks, and its own description positions it against the other two (*"Distinct from search_crbm_index / get_benchmark_history"*).

It has never been covered by any story's acceptance criteria, and it fails three ways (§5). **KS-1075's coverage is incomplete as recorded**, which is what moves this story to FAIL despite a genuine fix landing elsewhere in the group.

---

## 2. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | `search_crbm_index` resolves a name to a `bbg_id` | P | **P\*** — single-name works; **starves under any `limit`**, see §6 |
| AC2 | `get_benchmark_history` returns history for that id over a bounded range | P | **P** — 3 rows, all in window |
| AC3 | Name passed where `bbg_id` expected → clear error naming the fix | **F** | **P\* — substantially FIXED** (§3) |
| AC4 | `get_fund_crbm` with a valid `fund_id` | P | **P** |
| AC5 | `get_fund_crbm` with `fund_id` omitted — record size, file if unbounded | Satisfied, unbounded | **Unchanged — still unbounded** (§4) |
| AC6 | `calculate_crbm_returns` happy path plus inverted range | Split | **Split — unchanged** (§7) |
| AC7 | Date ranges honoured in returned series | P | **P** — still the group's strength |
| AC8 | Pass rate ≥ 80% | P | **F** — 3 of 4 tools functional = 75% |

---

## 3. [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) — fixed

Cycle 1: passing a benchmark **name** where a `bbg_id` was expected returned `status: success` with 0 rows and no explanation. The ticket's complaint was precise — *"an agent cannot tell 'this benchmark has no data' from 'you passed the wrong kind of identifier'."*

`get_benchmark_history(benchmark_ids: ["MSCI World"], 2026-01-01 → 2026-03-31)` now returns:

```json
{"row_count": 0,
 "benchmark_ids_requested": ["MSCI World"],
 "unresolved_benchmark_ids": ["MSCI World"],
 "returns": [],
 "hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."}
```

Both halves of the criterion are now met: `unresolved_benchmark_ids` separates "unknown identifier" from "no data", and the `hint` field **names the fix** — including the tool to call. This is the same remediation pattern as [KS-1087](https://gendvn.atlassian.net/browse/KS-1087)'s `unresolved_fund_ids`, applied consistently.

As with KS-1087, the envelope is still `status: "success"` rather than an error. Whoever closes the ticket should confirm that satisfies its wording; the *substance* is clearly addressed.

**Happy path, same window:** `["NDDUWI Index.USD"]` → 3 rows, `2026-01-31`, `2026-02-28`, `2026-03-31`, values `0.022379`, `0.007325`, `-0.063695`. Every date inside the request. AC2 and AC7 both hold.

---

## 4. `get_fund_crbm` — unchanged in every respect

| | Cycle 1 | **2nd test** |
|---|---|---|
| `fund_id: 500` | 4 components, 100%, beta 0.2437 | 4 components, 100%, **beta 0.2434996253** |
| `fund_id` omitted | 602 funds, ~370 KB, 13,538 lines | **604 funds, 371,757 chars, 13,581 lines** |
| Cap or `limit` | none | **none** |
| Duration | ~86–90 s (NEW-18) | ~90 s — response stamped 16:40:24 against a preceding call at 16:38:42 |

Components for fund 500: `LEGATRUU INDEX.USD` 10%, `NDDUWI INDEX.USD` 20%, `SBMMTB3 INDEX.USD` 60%, `SPGSCI INDEX.USD` 10%, `is_balanced: true`. Identical to cycle 1. Beta differs in the fourth decimal, consistent with a later `as_of_date` (2026-08-21).

The omit-filter response **exceeded this client's inline budget and had to be spooled to a file**. [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) is unfixed, and NEW-18's latency is unchanged — roughly a minute and a half for a single call.

---

## 5. `get_cambridge_benchmarks` — the new group member, broken three ways

Full detail and evidence in [KS-1071](https://gendvn.atlassian.net/browse/KS-1071)'s retest §6. Re-confirmed here as a member of this tool group:

| ID | Defect | Evidence this pass |
|---|---|---|
| **CB-1** | `as_of_date` documented optional (*"Without as_of_date, returns matching rows capped by limit"*) but **functionally required** — omitting it returns `{"status":"error","error":"'as_of_date'"}`, a bare Python `KeyError` repr | Reproduced with `asset_class: "Buyout"`, `geography: "Global"` |
| **CB-2** | `asset_class` / `geography` are required **exact-match** strings with no discovery path in the catalog; wrong values return `success` + `row_count: 0`, indistinguishable from "no data" | Real values (`Buyout`, `Energy`, `Growth Equity`) recoverable only by querying `ks_model.cambridge_benchmark` directly |
| **CB-3** | `limit` **silently ignored** on the `as_of_date` path — the only path that works. `limit: 2` returned **550 rows / 1.1 MB** | Reproduced 2026-08-21 |

**New observation this pass:** CB-1 is not a fast failure. The `KeyError` came back roughly **79 seconds** after the request, which suggests the tool queries the table and then falls over on the missing key rather than validating up front. A caller waits well over a minute for a defect that is detectable immediately.

Net: the documented bounded call errors out, and the working call is unbounded — the same shape as AC5's `get_fund_crbm` problem, reintroduced in a brand-new tool.

---

## 6. `search_crbm_index` — the resolver this group depends on

AC1 passed in cycle 1 on single-name resolution, and single-name resolution still works. But this group's entire workflow is *resolve name → pass `bbg_id` to `get_benchmark_history`*, and the resolver is unreliable the moment a caller bounds it:

- `names=["S&P 500","MSCI World"]`, `limit=4` → **4 MSCI World rows, 0 S&P 500 rows** (NEW-22, [KS-1100](https://gendvn.atlassian.net/browse/KS-1100)) — reproduced on 0.9.7.
- `names="S&P 500"`, `limit=5` → five **sector sub-indices** (Consumer Discretionary, Consumer Staples, Energy, Financials, Health Care); the S&P 500 index itself is not among them. **Single-name starvation is new** this pass.

Detail in [KS-1072](https://gendvn.atlassian.net/browse/KS-1072)'s retest §4. It matters here because [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)'s new `hint` sends the agent straight to this tool. The hint is right, and the tool it points at will hand back a plausible wrong id under any limit.

---

## 7. `calculate_crbm_returns` — happy path good, inverted dates unchanged

**Happy path passes.** The `crbm_returns` slice inside `fund_analyzer` for fund 500 over 2025-08-01 → 2026-07-31 returned **53 weekly rows**, first `2025-08-01`, last `2026-07-31`, all inside the window, with the four component weights summing to 1.0.

**Inverted range unchanged.** `start_date: 2026-07-31`, `end_date: 2026-01-01` still returns:

```
"No benchmark returns found for the specified period"
```

A data-availability message for what is a validation failure. Third occurrence of NEW-9, still deferred, still no ticket.

This is now an **internal inconsistency worth naming**: on the same build, `fund_analyzer` rejects the identical mistake with `"start_date must be on or before end_date"`. One tool validates and says so; its sibling in the same group blames the data. An agent seeing the latter will retry with a different date range rather than fixing the argument order.

---

## 8. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **CB-1** | `get_cambridge_benchmarks`: documented-optional `as_of_date` is required; raw `KeyError`; ~79 s to fail | **High** | **New tool, never covered by this story** |
| **CB-3** | `limit` inert on the only working path — 550 rows / 1.1 MB for `limit: 2` | **High** | New |
| **CB-2** | `asset_class`/`geography` exact-match with no discovery; wrong values → silent empty success | Medium | New |
| **NEW-22 / EXT** | `search_crbm_index` starves phrases under a limit — multi-name **and** single-name | **High** | Reproduced; [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **KS-1093** | `get_fund_crbm` omit-filter: 604 funds / 371 KB, no cap | Medium | **Unfixed** |
| **NEW-18** | ~90 s latency on the omit-filter call | Medium | **Unchanged** |
| **NEW-9** | Inverted dates on `calculate_crbm_returns` report missing data, not bad input — while `fund_analyzer` validates correctly | Medium | **Unchanged**, still no ticket |
| **KS-1090** | Name-instead-of-`bbg_id` | — | **FIXED** — `unresolved_benchmark_ids` + `hint` |

---

## 9. Verdict

**FAIL**, down from PASS WITH FINDINGS — and the downgrade is not because anything regressed.

[KS-1090](https://gendvn.atlassian.net/browse/KS-1090) is properly fixed, with a `hint` field that does more than the criterion asked. Date scoping remains this group's strength and the reason the ticket calls it *"the counter-example that proves date scoping is per-tool"* — `get_benchmark_history` and `calculate_crbm_returns` both still honour their windows while `fund_analyzer`'s drawdown slice does not.

What fails is coverage. A fourth tool joined this group in 0.9.7 and shipped without a single test case, because no story's scope was updated when the catalog changed. It is broken in three independent ways, one of which takes 79 seconds to surface. At 3 of 4 tools functional the group sits at 75%, under the 80% bar.

The second theme is the chain. [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)'s fix tells the agent to resolve names via `search_crbm_index`; `search_crbm_index` returns the wrong id under any limit; `get_benchmark_history` accepts whatever id it is given. Each link is individually defensible and the chain silently produces the wrong benchmark.

### Recommended next steps

1. **Add `get_cambridge_benchmarks` to this story's scope** and file CB-1/CB-2/CB-3. CB-1 and CB-3 are High.
2. **Close [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)** against §3.
3. **Raise NEW-22 in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) to a ticket** — the resolver is the entry point for every workflow in this group.
4. **File NEW-9.** Three cycles, three occurrences, no ticket — and §7 now shows the same build validating correctly in a sibling tool, so there is a working reference implementation.
5. [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) and NEW-18 both stand unchanged on `get_fund_crbm`.

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| `get_fund_crbm` omit capture | spooled tool-result file — 371,757 chars, 13,581 lines, 604 funds |
| `get_cambridge_benchmarks` detail | `KS-1071 2nd Test Result.md` §6 · `Test Guide/02_Aloha_MCP_Tool_Reference.md` §6 |
| `search_crbm_index` detail | `KS-1072 2nd Test Result.md` §4 |
| 1st cycle | `Aloha Server/Test Result/KS-1075 1st Test Result.md` + `logs/KS-1075_get_fund_crbm_omit.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1075 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 3 — Cursor half (raw evidence)

# KS-1075 Cursor Result — Benchmark and CRBM tool group (2nd test)

> **Story:** [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) · **Draft ID:** AM-06 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:20–17:23 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **FAIL** — KS-1090 / NEW-11 fixed; group grew to 4 tools and Cambridge is not safely usable

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Tool | Happy path | Edge / defect | Verdict |
|---|---|---|---|
| `search_crbm_index` | **P** — `"MSCI World"` → includes `NDDUWI Index.USD` | **F** — starve under `limit` (NEW-22 / KS-1100) | **Pass with finding** |
| `get_benchmark_history` | **P** — 3 monthly rows in window | Name-as-id → **FIXED** (`unresolved` + `hint`) | **Pass** (NEW-11 closed) |
| `get_fund_crbm` | **P** — fund 500, 4 comps, 100% | Omit → **604 funds / ~192 KB** uncapped | **Pass**, feeds KS-1093 |
| `calculate_crbm_returns` | **P** — 53 weekly rows scoped | Inverted → NEW-9 “no data” | **Pass with finding** |
| `get_cambridge_benchmarks` (new) | **F** — CB-1/2/3 | Documented path broken; working path unbounded | **Fail** |

**Overall:** **FAIL** — 3 of 4 core tools usable; new Cambridge member fails three ways; group under ~80% bar when Cambridge is in scope.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **723,355 s** ≈ 8.4 days |
| Client | Cursor `user-conceptia-aloha` |
| Prior Cursor (0.9.5) | `KS-1075 1st Test Result.md` — PASS WITH FINDINGS (NEW-11 open) |
| Claude 2nd | `KS-1075 2nd Test Result.md` — FAIL (aligned) |

---

## Acceptance criteria — 2nd test

| # | Criterion | Result |
|---|---|---|
| AC1 | `search_crbm_index` resolves name → `bbg_id` | **P\*** — single happy path; starvation under limit (§T8–T9) |
| AC2 | `get_benchmark_history` bounded history | **P** — 3 rows, all in window |
| AC3 | Name where `bbg_id` expected → clear fix | **P\*** — **FIXED** (§T3); envelope still `success` |
| AC4 | `get_fund_crbm` valid `fund_id` | **P** |
| AC5 | Omit `fund_id` — record size | **Unchanged** — 604 / uncapped (§T5) |
| AC6 | `calculate_crbm_returns` happy + inverted | **Split** — happy P; inverted NEW-9 (§T6–T7) |
| AC7 | Date ranges honoured | **P** — history + CRBM returns |
| AC8 | Pass rate ≥ 80% (group) | **F** — Cambridge unusable; 3/4 ≈ 75% |

---

## Tests executed

### T1 — `search_crbm_index` happy
`names="MSCI World", limit=10` → 10 indices including **`NDDUWI Index.USD`** (“MSCI World Net TR Index (USD)”). **Pass.**

### T2 — `get_benchmark_history` happy
`benchmark_ids=["NDDUWI Index.USD"]`, 2026-01-01…2026-03-31, `frequency=M` → **3 rows**: 2026-01-31 / 02-28 / 03-31; returns `0.022379`, `0.007325`, `-0.063695`. All inside window. `unresolved_benchmark_ids: []`. **Pass.**

### T3 — name-as-id (NEW-11 / KS-1090)
`benchmark_ids=["MSCI World"]`, same window →

```json
{"row_count": 0,
 "unresolved_benchmark_ids": ["MSCI World"],
 "returns": [],
 "hint": "Pass Bloomberg ids (bbg_id / index_id). Resolve names with search_crbm_index first."}
```

**Pass (substance fixed).** Still `status: "success"` rather than error — same pattern as KS-1087.

### T4 — `get_fund_crbm` fund 500
4 components, weights 10/20/60/10, `is_balanced: true`, beta **0.2434996253**, `as_of_date` 2026-08-21. **Pass.**

### T5 — omit `fund_id`
`include_weights=false`, `include_benchmark_info=false` → `total_funds: 604`, `funds_with_crbm: 604`, **~192.1 KB / 7,262 lines**, no cap. (Claude full-weights ≈ 371 KB — same uncapped class.) **KS-1093 unfixed.**

### T6 — `calculate_crbm_returns` happy
fund 500, 2025-08-01…2026-07-31, `W` → **53** weekly rows, first `2025-08-01`, last `2026-07-31`, weights sum to 1.0. **Pass.**

### T7 — inverted dates (NEW-9)
`start_date: 2026-07-31`, `end_date: 2026-01-01` → `"No benchmark returns found for the specified period"`. **Fail message quality** (validation vs data).

### T8 — `search_crbm_index` single-name starvation
`names="S&P 500", limit=5` → five **sector** indices; S&P 500 head index absent. **NEW-22 confirmed.**

### T9 — multi-name starvation
`names=["S&P 500","MSCI World"], limit=4` → **4 MSCI World variants, 0 S&P 500**. **NEW-22 / KS-1100.**

### T10–T12 — `get_cambridge_benchmarks` (CB defects)

| ID | Call | Result |
|---|---|---|
| **CB-1** | `asset_class=Buyout`, `geography=Global`, omit `as_of_date` | `status:error`, `error: "'as_of_date'"` (~**77 s** to fail) |
| **CB-2** | `NotARealClass` + `as_of_date=2022-09-30` | `success`, `row_count: 0`, empty — silent empty |
| **CB-3** | Buyout / United States / `as_of_date=2022-09-30` / `limit=2` | **`row_count: 550`**, payload **~1.12 MB** — `limit` ignored |

---

## Findings (2nd test)

| ID | Finding | Severity | Status |
|---|---|---|---|
| **KS-1090 / NEW-11** | Name-as-id now returns `unresolved_benchmark_ids` + `hint` | — | **FIXED** (Cursor confirmed) |
| **CB-1** | Optional `as_of_date` required; raw KeyError; ~77 s | **High** | Reproduced |
| **CB-3** | `limit` inert on working path — 550 rows / 1.1 MB | **High** | Reproduced |
| **CB-2** | Wrong exact labels → silent empty success | Medium | Reproduced |
| **NEW-22** | `search_crbm_index` starves under limit | **High** | Reproduced; KS-1100 |
| **KS-1093** | Omit-filter 604 funds uncapped | Medium | Unfixed |
| **NEW-9** | Inverted dates → “no data” | Medium | Unchanged |

---

## Recommendation

- Treat story as **FAIL** until Cambridge is fixed or scoped out of the pass bar.  
- Close **KS-1090** against T3 evidence.  
- File / track **CB-1 / CB-2 / CB-3**; keep **KS-1100** / NEW-22 elevated (hint now points agents into a starved resolver).  
- No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| Claude 2nd | `Aloha Server/Test Result/2nd Test/KS-1075 2nd Test Result.md` |
| CB-3 large payload | Cursor agent-tools ~1.12 MB (`limit:2` → 550 rows) |
| Omit `get_fund_crbm` | Cursor agent-tools ~192 KB / 604 funds |
