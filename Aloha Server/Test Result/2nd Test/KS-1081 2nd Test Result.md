# KS-1081 — Response payload limits and client compatibility

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1081 2nd Test — Consolidated Report — Response payload limits and client compatibility

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1081 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:43–17:45 UTC
> - `KS-1081 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-21 / 22
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **PASS WITH FINDINGS** — unchanged verdict. **O3 is fixed and it is the biggest single improvement in the epic**; [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) untouched; a new tool joined the risk set

---

## Executive verdict

Both clients agree: **the worst payload offender in cycle 1 is gone.**

`fund_analyzer` with all slices off went from **613,731 characters** to roughly **30 lines**, and a **default all-slices-on call is now ≈15 KB** — a configuration cycle 1 deliberately never measured because it was expected to be worse still.

Everything else is unchanged, and one new tool has joined the risk set with a `limit` parameter that does not work.

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Response size measured for every tool, in bytes | Partial | P* | Partial | **Partial** — risk set re-measured; **still no complete 35-tool byte table** |
| AC2 | Tools exceeding 100 KB listed as a risk set | P | P | P | **P** — set reshaped (§4) |
| AC3 | The "returns everything when the filter is omitted" set measured | Partial — 4 of 6 | P* | P — 5 of 6 | **P** — and the set is really **five** tools, not six (§3) |
| AC4 | Whether any server-side cap exists, stated definitively | P — no | **P** | **P** | **P — still definitively no** byte or payload cap |
| AC5 | Behaviour compared across clients | P | P | P | **P** — divergence persists, new data (§6) |
| AC6 | Failure mode characterised: error / truncate / hang | P — none of three | P | P | **P — now four modes** (§6) |
| AC7 | ≥10 consecutive large calls, no indefinite hang | P | P* — 5 controlled | P* — ~15 incidental | **P\*** — **20 large calls between them, no hang** |
| AC8 | Safe-usage guidance drafted | P | P — revised | P — revised | **P — revision required** (§7) |

**Consolidated verdict: PASS WITH FINDINGS.**

---

## 3. Measured sizes — merged

| Tool / config | Rows | Cursor | Claude |
|---|---:|---|---|
| `get_data`, `solovis.fund_manager` (wide) | 696 | **2,280,475 bytes / 55,695 lines** | — |
| `get_data`, `ks_model.cambridge_benchmark` | 1000 | ~1.93 MB | **2,051,713 chars / 50,015 lines** |
| **`get_cambridge_benchmarks`**, `limit: 2` **ignored** | **550** | **1,147,397 bytes** | **1,147,397 chars** |
| `get_fund_crbm`, omit `fund_id` | 604 | ~192 KB (weights off) | **371,757 chars / 13,581 lines** (defaults on) |
| `equity_beta` | 665 funds | — | **72,365 chars / 3,331 lines** |
| `get_liquidity_parameters`, omit | 57 funds | — | **≈28 KB, inline** |
| `ir_model`, omit | ~150 funds | — | **≈20 KB, inline** |
| **`fund_analyzer`, all slices off** | 1 fund | **~30-line envelope** | **≈30 lines** |
| **`fund_analyzer`, default all-on** | 1 fund | usable | **≈15 KB** |
| `get_fee_model_defaults`, omit | — | not re-measured | not re-measured |

**Byte-identical across clients** on `get_cambridge_benchmarks` — 1,147,397 for `limit: 2`, from two different transports.

**AC3 correction.** Cycle 1 listed six tools in the "returns everything when the optional filter is omitted" set. `get_top_funds_by_returns` and `get_bottom_funds_by_returns` do not belong: both **require** either `period_months` or a date pair and error clearly when given neither ([KS-1074](https://gendvn.atlassian.net/browse/KS-1074) §5). There is no unfiltered call to measure. **The set is five tools.**

---

## 4. The risk set has changed shape — both clients agree

| Cycle 1 risk set | Status now |
|---|---|
| `fund_analyzer` | **Removed — fixed** |
| `get_data` (wide tables) | **Still in** — 2.28 MB |
| `get_fee_model_defaults`, omit | **Still in** — not re-measured, carry ~556 KB |
| `get_fund_crbm`, omit | **Still in** — 604 funds, ~90 s |
| — | **`get_cambridge_benchmarks` — new entrant**, 1.12 MB |

`get_cambridge_benchmarks` deserves separate mention because it is the only tool in the catalog that **advertises a `limit` and ignores it**. Asking for 2 rows returns 550. Its other path — omitting `as_of_date`, which the schema documents as the bounded listing mode — raises a `KeyError` after ~77–79 s ([KS-1075](https://gendvn.atlassian.net/browse/KS-1075) §7).

Two ways to bound the response: one inert, one broken. **Worse than having no `limit` at all**, because a caller reasonably believes they have bounded the call.

---

## 5. AC4 — and a reconciliation on which evidence supports [KS-1092](https://gendvn.atlassian.net/browse/KS-1092)

Definitively unchanged: **there is no byte or payload cap at any level.** The only cap is 1000 rows on `get_data` / `query_fund_manager`.

> **Evidence reconciliation.** The Cursor half cites `get_data` on `solovis.fund_manager` — **696 rows, `truncated: false`** — under KS-1092. **That case is correct behaviour**: 696 is *below* the 1000-row cap, so `truncated: false` is the right answer and the response is complete.
>
> The KS-1092 defect is specifically **`truncated: false` when `row_count == row_limit`**. The clean proof is Cursor's own unfiltered `get_data(solovis, fund_ror)` in [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) — `row_limit: 1000, row_count: 1000, truncated: false` on a bare `SELECT *`, capped by definition.
>
> **Use the `fund_ror` case when verifying the fix.** The `fund_manager` case should not be attached to the ticket — it would look like a false positive to whoever picks it up.

What `fund_manager` *does* prove is the [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) point: **2.28 MB in a single response for 696 rows**, well under the row cap. The cap is on rows, not bytes, and a wide table blows through any practical payload budget without ever reaching the ceiling.

---

## 6. AC5 / AC6 — the failure mode is client-dependent, and there are four

Cycle 1 concluded the answer was "none of the three". That remains true **of the server**. What happens next depends on the client:

| Actor | Behaviour on an oversized response |
|---|---|
| **Server** | Always succeeds in full. No error, no truncation, no hang |
| **Claude Code CLI 2.1.228** | Exceeds inline token budget → **spooled to a file** with a pointer; still reachable via `grep`/`wc` |
| **Cursor IDE** | **Offloads to agent-tools files**; no hang at these sizes |
| **Cursor**, omit-filter `get_liquidity_parameters` | `MCP error -32001` **timeout** (NEW-19) — same call scoped to `fund_id=500` works |
| Any client, `get_fund_crbm` omit | ~90 s latency (NEW-18) before anything arrives |

**New data point on NEW-19.** Claude measured omit-filter `get_liquidity_parameters` at only **57 funds / ≈28 KB** — a *small* response by this catalog's standards. If Cursor timed out on 28 KB, the divergence is unlikely to be about payload size; it looks more like the ~90 s latency class. **NEW-18 and NEW-19 may be one defect, not two.**

Both clients degrade gracefully by spooling. That is a **property of the clients, not the server**, and should not be read as the payload problem being contained.

---

## 7. AC7 — 20 large calls between the two halves, no hang

| Client | Large calls | Result |
|---|---|---|
| Cursor | **5 controlled** — 2.28 MB, 1.12 MB, 1.93 MB, 1.13 MB, 2.28 MB | All success, no hang, `health_check` healthy throughout |
| Claude | **~15 incidental** across the session | No hang, no error, no degradation |

Cycle 1's 10/10 result is not contradicted. Neither half ran a formal controlled 10-burst, so this is marked `P*`.

---

## 8. Safe-usage guidance — revision needed, both clients flag the same false line

| Cycle 1 guidance | Status |
|---|---|
| Always pass `fund_id` / `fund_ids` unless a full dump is intended | **Still correct** |
| **"Do not expect the `include_*` flags to shrink `fund_analyzer` — all seven off still returns ~600 KB"** | **NOW FALSE.** All off → ~30 lines; default → ~15 KB. This line **actively discourages a control that works** |
| Prefer column-scoped `query_fund_manager` over wildcard `get_data` | **Still correct** — reinforced by 2.28 MB on `fund_manager` |
| Budget 90–120 s timeouts on all-funds CRBM-scale calls | **Still correct** |
| Offload large results to disk rather than rendering them | **Still correct** |

**Add for 0.9.7, both clients:**

- **Do not rely on `get_cambridge_benchmarks`'s `limit`** — ignored on the only working path.
- **Prefer scoped `get_fund_crbm(fund_id=…)`** over omit-filter dumps.
- **Do not bound `search_crbm_index`** — under any limit it may return the wrong benchmark ([KS-1072](https://gendvn.atlassian.net/browse/KS-1072) §5).
- **Do not trust `calculate_drawdown`'s headline metrics** for a bounded window ([KS-1074](https://gendvn.atlassian.net/browse/KS-1074) §6).
- **Expect to re-authenticate roughly hourly** ([KS-1080](https://gendvn.atlassian.net/browse/KS-1080) §6).

---

## 9. A data inconsistency found while filling the AC3 gap

Two tools reading the same Solovis source disagree about fund 500's investor gate:

| Tool | Field | Value |
|---|---|---|
| `get_fee_model_defaults` | `investor_gate_pct` | **0.0** |
| `get_liquidity_parameters` | `gate` | **1.0** |

`get_liquidity_parameters`'s description says *"gate defaults to 1.0 when missing from Solovis"*, so 1.0 here plausibly means "absent" — yet `get_fee_model_defaults` reports a concrete `0.0` for the same fund. One of the two is substituting a default and presenting it as data, and a caller cannot tell which.

The wider result confirms Solovis genuinely carries varied gates — 0.05, 0.1, 0.125, 0.1666, 0.25, 0.33, 0.5, 1.0 — so this is not a uniformly-empty column. Refines **R7-1** from [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) §9.

---

## 10. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **O3** | `fund_analyzer` payload | — | Both | **FIXED** — 613,731 chars → ~30 lines |
| **CB-3** | `get_cambridge_benchmarks` `limit` ignored — 550 rows / 1.15 MB | **High** | Both | **New entrant to the risk set** |
| **KS-1093** | No byte/payload cap — `get_data` 2.28 MB at 696 rows | Medium | Both | **Unfixed** |
| **KS-1092** | `truncated: false` **at** the row cap — use the `fund_ror` case | Medium | Both | **Unfixed** (§5) |
| **NEW-18** | ~90 s on omit-filter `get_fund_crbm` | Medium | Both | **Unchanged** |
| **NEW-19** | Cursor times out where Claude succeeds — now known to occur on a **28 KB** response | Medium | Both | **Likely latency, not volume** |
| **GATE-1** | Two tools disagree on fund 500's gate (0.0 vs 1.0) | Medium | Claude | **New** |
| **GUIDE-1** | Published safe-usage guidance contains a now-false claim | Low | Both | **New** |

---

## 11. Recommendation

| Question | Answer |
|---|---|
| Does KS-1081 pass? | **Pass with findings** — unchanged |
| Client divergence? | **None** on substance; `get_fund_crbm` size gap is a config difference |
| Biggest win in the epic | **O3** — `fund_analyzer` from 613 KB to ~15 KB default |

### Next steps

1. **Update the published safe-usage guidance** — the `include_*` line is false and discourages a working control.
2. **Re-scope [KS-1093](https://gendvn.atlassian.net/browse/KS-1093)** onto `get_data`, `get_cambridge_benchmarks` and `get_fund_crbm`; drop `fund_analyzer`.
3. **Fix CB-3 first** within that scope — an ignored `limit` is worse than an absent one.
4. **Fix [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) alongside any cap work**, and attach the **`fund_ror`** evidence, not `fund_manager` (§5).
5. **Re-test NEW-19 on Cursor** against the 28 KB `get_liquidity_parameters` call — if it still times out, NEW-18 and NEW-19 are one defect.
6. **File GATE-1.**

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1081 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1081 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1081 2nd Test Result.md` |
| `fund_analyzer` measurements | `KS-1073 2nd Test Result.md` §3 |
| `get_data` / Cambridge | `KS-1071 2nd Test Result.md` §5 · `KS-1078 2nd Test Result.md` §5 |
| `get_fund_crbm` omit | `KS-1075 2nd Test Result.md` §5 |
| `equity_beta` | `KS-1074 2nd Test Result.md` §7 |
| 1st cycle | `Aloha Server/Test Result/KS-1081 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1081 — read-only |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1081 2nd Test — Claude Result — Response payload limits and client compatibility

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-21 / 2026-08-22 — measurements taken across the [KS-1071](https://gendvn.atlassian.net/browse/KS-1071)…[KS-1078](https://gendvn.atlassian.net/browse/KS-1078) retests plus two gap-filling calls
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — unchanged verdict. **O3 is fixed and it is the biggest single improvement in the epic**, but [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) is untouched and a new tool joined the risk set

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Headline

The worst payload offender in cycle 1 is gone. `fund_analyzer` with all slices off went from **613,731 characters** to about **30 lines**, and a **default all-slices-on call is now ≈15 KB** — a configuration cycle 1 deliberately never measured because it was expected to be worse still.

Everything else is unchanged, and one new tool has joined the risk set with a `limit` parameter that does not work.

---

## 2. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | Response size measured for **every** tool, in bytes | Partial | **Partial** — risk set re-measured; still no complete 35-tool byte table |
| AC2 | Tools exceeding 100 KB listed as a risk set | P | **P** — set has changed (§4) |
| AC3 | The "returns everything when the filter is omitted" set measured (6 tools) | Partial — 4 of 6 | **P — 5 of 6**, two gaps filled (§3) |
| AC4 | Whether any server-side cap exists stated definitively | P — definitively no | **P — still definitively no**, except the 1000-row cap |
| AC5 | Behaviour compared across clients | P — NEW-19 divergence | **P** — divergence persists, new data (§6) |
| AC6 | Failure mode characterised: error / truncate / hang | P — none of the three | **P — now four modes** (§6) |
| AC7 | ≥ 10 consecutive large calls, no indefinite hang | P | **P\*** — not run as a formal burst; ~15 large calls this session, no hang (§7) |
| AC8 | Safe-usage guidance drafted | P | **P — needs revision** (§8) |

---

## 3. Measured sizes — 2026-08-22

| Tool / config | Rows | **Measured** | vs cycle 1 |
|---|---:|---|---|
| `get_data`, `cambridge_benchmark`, 1000 rows × 48 cols | 1000 | **2,051,713 chars / 50,015 lines** | ≈ the 2.28 MB `fund_manager` figure — **unchanged class** |
| **`get_cambridge_benchmarks`**, `limit: 2` **ignored** | 550 | **1,147,397 chars / 27,517 lines** | **NEW — did not exist** |
| `get_fund_crbm`, omit `fund_id` | 604 funds | **371,757 chars / 13,581 lines** | 371 KB / 602 funds — **unchanged** |
| `equity_beta` | 665 funds | **72,365 chars / 3,331 lines** | ~72 KB — **unchanged** |
| `get_liquidity_parameters`, omit `fund_id` | 57 funds | **≈28 KB, inline** | **gap filled** — Claude-only in cycle 1 |
| `ir_model`, omit `fund_ids` | ~150 funds | **≈20 KB, inline** | ~150 funds — **unchanged** |
| **`fund_analyzer`, all slices off** | 1 fund | **≈30 lines** | **was 613,731 chars — FIXED** |
| **`fund_analyzer`, default all-on** | 1 fund | **≈15 KB** | **never measured in cycle 1 — now trivial** |
| `get_fee_model_defaults`, omit `fund_id` | — | not re-measured | ~556 KB in cycle 1 |

**AC3 is now 5 of 6.** `get_top_funds_by_returns` and `get_bottom_funds_by_returns` turn out not to belong in the "returns everything" set at all — both **require** either `period_months` or a date pair and error clearly when given neither ([KS-1074](https://gendvn.atlassian.net/browse/KS-1074) §5), so there is no unfiltered call to measure. The set is really five tools, not six.

---

## 4. The risk set has changed shape

| Cycle 1 risk set | Status now |
|---|---|
| `fund_analyzer` | **Removed — fixed** |
| `get_data` (wide tables) | **Still in** — 2.0 MB |
| `get_fee_model_defaults`, omit | **Still in** (not re-measured) |
| `get_fund_crbm`, omit | **Still in** — 371 KB, ~90 s |
| — | **`get_cambridge_benchmarks` — new entrant**, 1.1 MB |

`get_cambridge_benchmarks` deserves separate mention because it is the only tool in the catalog that **advertises a `limit` and ignores it**. Asking for 2 rows returns 550 and 1.1 MB. Its other path — omitting `as_of_date`, which the schema documents as the bounded listing mode — raises a `KeyError` after ~79 seconds ([KS-1075](https://gendvn.atlassian.net/browse/KS-1075) §5).

So the tool offers two ways to bound a response: one is inert and the other is broken. That is worse than having no `limit` at all, because a caller reasonably believes they have bounded the call.

---

## 5. AC4 — still no cap, and the one cap that exists still misreports

Definitively unchanged: **there is no byte or payload cap at any level.** The only cap in the catalog is 1000 rows on `get_data` / `query_fund_manager`, and its `truncated` flag still reports `false` at the ceiling — [KS-1092](https://gendvn.atlassian.net/browse/KS-1092), reproduced 2026-08-21.

The note cycle 1 left for whoever fixes [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) is now partly overtaken by events, and worth updating:

> *"Rule R2 records that `include_liquidity_cost: false` switches `fund_analyzer` from load_data V3 to V2 — so the ~600 KB figure was measured on a different code path than a default call. Validate any cap on both paths."*

R2 still holds — `api_version` in the response confirms V2/V3 switching ([KS-1073](https://gendvn.atlassian.net/browse/KS-1073) §5). But `fund_analyzer` is no longer the tool that needs a cap. **The remaining work is on `get_data`, `get_cambridge_benchmarks` and `get_fund_crbm`**, and the second half of the note stands unchanged: *fixing caps without fixing the `truncated` signal leaves callers unable to detect a partial result.*

---

## 6. AC6 — the failure mode is client-dependent, and there are now four

Cycle 1 concluded the answer was "none of the three" — oversized responses neither error, nor truncate, nor hang; the server always delivers in full and the cost lands on the consumer. That is still true **of the server**. What happens next depends entirely on the client:

| Client | Behaviour on an oversized response |
|---|---|
| **Server** | Always succeeds in full. No error, no truncation, no hang |
| **Claude Code CLI 2.1.228** | Exceeds the inline token budget → **spooled to a file** with a pointer. Degrades gracefully; the data is still reachable via `grep`/`wc` |
| **Cursor** | `MCP error -32001` **timeout** on omit-filter `get_liquidity_parameters` (NEW-19) — the same call filtered to `fund_id=500` works |
| **Any client** on `get_fund_crbm` omit | ~90 s latency (NEW-18) before anything arrives at all |

This pass adds a data point to NEW-19: `get_liquidity_parameters` with `fund_id` omitted returns only **57 funds / ≈28 KB** on this client and completes normally. That is a *small* response by this catalog's standards. If Cursor timed out on 28 KB, the divergence is unlikely to be about payload size — it looks more like the ~90 s class of latency problem than a volume problem, and NEW-18 and NEW-19 may be the same underlying issue.

Worth noting for the epic: the graceful spooling above is a **property of this client**, not of the server. It should not be read as the payload problem being contained.

---

## 7. AC7 — no formal burst this pass

I did not run a 10-call burst. Across this session roughly **15 large calls** were made — `get_data` at 2.0 MB, `get_cambridge_benchmarks` at 1.1 MB, `get_fund_crbm` at 371 KB, `equity_beta` at 72 KB, plus repeated `fund_analyzer` calls — with **no hang, no error and no degradation**, and `health_check` healthy throughout. Cycle 1's 10/10 result is not contradicted, but this is weaker evidence than a controlled burst and is marked `P*` accordingly.

---

## 8. Safe-usage guidance — revision needed

The guidance published with the epic verdict is now **partly wrong**, and wrong in a way that costs users:

| Cycle 1 guidance | Status |
|---|---|
| Always pass `fund_id` / `fund_ids` unless a full dump is intended | **Still correct** |
| **"Do not expect the `include_*` flags to shrink `fund_analyzer` — all seven off still returns ~600 KB"** | **No longer true.** All seven off now returns ~30 lines, and the *default* is ~15 KB. This line actively discourages a control that now works |
| Prefer column-scoped `query_fund_manager` over wildcard `get_data` | **Still correct** — and reinforced: 1000 rows × 48 columns is 2.0 MB |
| Budget 90–120 s timeouts on all-funds CRBM-scale calls | **Still correct** — `get_fund_crbm` omit still ~90 s |
| Offload large results to disk rather than rendering them | **Still correct** |

**Add:** *do not rely on `get_cambridge_benchmarks`'s `limit` — it is ignored on the only working code path.*

---

## 9. A data inconsistency found while filling the AC3 gap

Two tools reading the same Solovis source disagree about fund 500's investor gate:

| Tool | Field | Value |
|---|---|---|
| `get_fee_model_defaults` | `investor_gate_pct` | **0.0** |
| `get_liquidity_parameters` | `gate` | **1.0** |

`get_liquidity_parameters`'s description says *"gate defaults to 1.0 when missing from Solovis"*, so 1.0 here plausibly means "absent" — but `get_fee_model_defaults` reports a concrete `0.0` for the same fund. One of the two is substituting a default and presenting it as data, and a caller cannot tell which.

The wider `get_liquidity_parameters` result confirms Solovis genuinely carries varied gates — 0.05, 0.1, 0.125, 0.1666, 0.25, 0.33, 0.5, 1.0 — so this is not a case of the column being uniformly empty. It refines the R7-1 finding raised in [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) §7.

---

## 10. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **O3** | `fund_analyzer` payload | — | **FIXED** — 613,731 chars → ~30 lines; default ~15 KB |
| **KS-1093** | No byte/payload cap anywhere | Medium | **Unfixed** — `get_data` 2.0 MB, `get_fund_crbm` 371 KB |
| **CB-3** | `get_cambridge_benchmarks` `limit` ignored — 550 rows / 1.1 MB for `limit: 2` | **High** | **New entrant to the risk set** |
| **KS-1092** | `truncated: false` at the 1000-row cap | Medium | **Unfixed** |
| **NEW-18** | ~90 s on omit-filter `get_fund_crbm` | Medium | **Unchanged** |
| **NEW-19** | Cursor times out where Claude Code succeeds — now known to occur on a **28 KB** response | Medium | **Unchanged; likely latency not volume** |
| **GATE-1** | `get_fee_model_defaults` and `get_liquidity_parameters` disagree on fund 500's gate (0.0 vs 1.0) | Medium | **New** |
| **GUIDE-1** | Published safe-usage guidance contains a now-false claim about `include_*` flags | Low | **New** |

---

## 11. Verdict

**PASS WITH FINDINGS**, unchanged — but the picture underneath has genuinely improved.

O3 was the finding that made this story matter: a single fund's analysis returning 600 KB with every optional slice switched off, which made `fund_analyzer` unusable and made the `include_*` flags pointless. Both are fixed. The default call is now ~15 KB, and the flags do what their names say. Cycle 1 avoided measuring the default configuration to protect client context; that caution is no longer necessary.

What has not moved is the structural problem [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) names: **there is still no byte cap anywhere in the catalog**, and the only row cap still reports `truncated: false` when it fires. `get_data` on a wide table remains a 2 MB response, and `get_fund_crbm` still takes a minute and a half to return 371 KB.

The new entrant is the one to watch. `get_cambridge_benchmarks` is the first tool that *offers* bounding and does not honour it — a caller who sets `limit: 2` and receives 550 rows has been misled in a way that no uncapped tool manages.

### Recommended next steps

1. **Update the safe-usage guidance** — the `include_*` line is now false and discourages a working control.
2. **Re-scope [KS-1093](https://gendvn.atlassian.net/browse/KS-1093)** onto `get_data`, `get_cambridge_benchmarks` and `get_fund_crbm`; `fund_analyzer` can come off it.
3. **Fix CB-3 first** within that scope — an ignored `limit` is worse than an absent one.
4. **Fix [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) alongside any cap work**, per cycle 1's note.
5. **Re-test NEW-19 on Cursor** against the 28 KB `get_liquidity_parameters` call — if it still times out, NEW-18 and NEW-19 are one latency defect, not two.
6. **File GATE-1.**

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1081 2nd Test Result.md` |
| `fund_analyzer` payload measurements | `KS-1073 2nd Test Result.md` §4.4 |
| `get_data` / `get_cambridge_benchmarks` | `KS-1071 2nd Test Result.md` §6–§7 |
| `get_fund_crbm` omit capture | `KS-1075 2nd Test Result.md` §4 |
| `equity_beta` capture | `KS-1074 2nd Test Result.md` §6 |
| 1st cycle | `Aloha Server/Test Result/KS-1081 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1081 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 3 — Cursor half (raw evidence)

# KS-1081 Cursor Result — Response payload limits and client compatibility (2nd test)

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:43–17:45 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **PASS WITH FINDINGS** — O3 fixed on Cursor; no byte cap; Cambridge joins the risk set

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| `fund_analyzer` all slices off | **P — FIXED** | Dashboard **omitted**; compact envelope (~30 lines) — was ~614 KB |
| `get_data` `fund_manager` | **F (size)** | **2,280,475 bytes (~2.28 MB)** · 696 rows · `truncated: false` |
| `get_cambridge_benchmarks` `limit:2` | **F (CB-3)** | **1,147,397 bytes (~1.12 MB)** · **550 rows** — limit ignored |
| Omit `get_fund_crbm` / `get_fee_model_defaults` | **S** | Per brief — not re-measured; carry Claude/prior Cursor sizes |
| Server-side byte cap | **None** | Only 1000-row cap on `get_data`; flag still lies (KS-1092) |
| ≥5 consecutive large calls | **P** | 5 large calls completed; no hang; `health_check` healthy |
| Safe-usage guidance | **P — revised** | Cycle-1 `include_*` warning is now **false** |

**Overall:** **Pass with findings** — payload story improved where it mattered most (`fund_analyzer`); structural uncapped risk remains.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **724,735 s** ≈ 8.4 days |
| Fixture | fund **500** · Cambridge `Buyout` / `United States` / `2022-09-30` |
| Peer | Claude 2nd (`KS-1081 2nd Test Result.md`) — aligned on O3 fix + CB-3 + no cap |
| Prior Cursor | `KS-1073` / `KS-1075` 2nd Cursor (O3, CRBM omit ~192 KB, CB-3) |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd Cursor** |
|---|---|---|---|
| AC1 | Response size measured (risk set) | Partial | **P\*** — risk set re-measured; full 35-tool byte table not built |
| AC2 | Tools >100 KB listed as risk set | P | **P** — set reshaped (§4) |
| AC3 | “Returns everything when filter omitted” set | Partial | **P\*** — `get_data` + Cambridge measured; CRBM/fee defaults omitted per brief |
| AC4 | Whether any server-side cap exists | P — no | **P — still no** byte/payload cap |
| AC5 | Behaviour across clients | P | **P** — Cursor spools large results to agent-tools files; server always delivers full |
| AC6 | Failure mode characterised | P | **P** — server: full delivery; Cursor: file offload (no hang on these sizes) |
| AC7 | ≥10 consecutive large / no hang | P | **P\*** — **5** controlled large calls this pass + prior session large calls; no hang |
| AC8 | Safe-usage guidance drafted | P | **P — updated for 0.9.7** (§8) |

\*AC7 marked P\* — brief asked 5+; formal 10-burst not re-run; no contradiction with cycle 1.

**Story verdict: PASS WITH FINDINGS**

---

## Measured sizes — Cursor 2026-08-22

| Tool / config | Rows / shape | **Measured** | vs cycle 1 |
|---|---|---|---|
| **`fund_analyzer`**, all `include_*=false`, fund 500, `start_date=2025-08-01` | 1 fund | **~30-line envelope**; `smpublic_dashboard.status: "omitted"` | **was 613,731 chars — FIXED** |
| **`get_data`**, `solovis.fund_manager` | 696 / cap 1000 | **2,280,475 bytes** · 55,695 lines · `truncated: false` | Unchanged class (~2.2 MB) |
| **`get_cambridge_benchmarks`**, Buyout / US / `as_of_date=2022-09-30` / **`limit:2`** | **550** | **1,147,397 bytes** | **NEW entrant** (tool did not exist) |
| `get_fund_crbm` omit | — | **Not re-measured** (brief: omit) | Prior Cursor: 604 funds / ~192 KB (weights off) |
| `get_fee_model_defaults` omit | — | **Not re-measured** (brief: omit) | Cycle 1 ~556 KB |

### Cap statement (AC4)

**There is no byte or payload size cap anywhere on the Aloha MCP tools exercised.**  
The only cap observed is the **1000-row** wrapper on `get_data` / related datalake paths. At the ceiling (and below it, as with 696 `fund_manager` rows) the response still reports **`truncated: false`** — [KS-1092](https://gendvn.atlassian.net/browse/KS-1092). Oversized responses neither error, truncate by bytes, nor hang on the server; Cursor offloads them to disk.

---

## Risk set — reshaped on 0.9.7

| Cycle 1 risk set | Status on Cursor 0.9.7 |
|---|---|
| `fund_analyzer` (slices off) | **Removed — FIXED** |
| `get_data` (wide tables) | **Still in** — 2.28 MB `fund_manager` |
| `get_fee_model_defaults` omit | **Still in** (not re-measured; carry forward) |
| `get_fund_crbm` omit | **Still in** (prior Cursor ~192 KB / Claude ~371 KB) |
| — | **`get_cambridge_benchmarks` — new** — 1.12 MB with inert `limit` |

---

## Consecutive large calls (AC7)

| # | Call | Size class | Result |
|---|---|---|---|
| 1 | `get_data` fund_manager | ~2.28 MB | Success · no hang |
| 2 | `get_cambridge_benchmarks` limit=2 | ~1.12 MB | Success · 550 rows |
| 3 | `get_data` ks_model.cambridge_benchmark | ~1.93 MB | Success · no hang |
| 4 | `get_cambridge_benchmarks` Global Buyout | ~1.13 MB | Success · no hang |
| 5 | `get_data` fund_manager (repeat) | ~2.28 MB | Success · no hang |

`health_check` remained healthy throughout. **No indefinite hang.**

---

## Safe-usage guidance — update for 0.9.7

| Cycle 1 guidance | Status |
|---|---|
| Always pass `fund_id` / `fund_ids` unless a full dump is intended | **Still correct** |
| “Do not expect `include_*` to shrink `fund_analyzer` — all off still ~600 KB” | **FALSE now.** All off → omitted dashboard / ~30 lines. **Use the flags.** |
| Prefer column-scoped `query_fund_manager` over wildcard `get_data` | **Still correct** — reinforced by 2.28 MB `fund_manager` |
| Budget 90–120 s on all-funds CRBM-scale calls | **Still correct** (carry prior evidence) |
| Offload large results rather than rendering inline | **Still correct** (Cursor agent-tools spool) |

**Add for 0.9.7:**

- **Do not rely on `get_cambridge_benchmarks`.`limit`** — ignored on the working `as_of_date` path (CB-3).
- Prefer scoped `get_fund_crbm(fund_id=…)` over omit-filter dumps.

---

## Findings (2nd test)

| ID | Finding | Severity | Status |
|---|---|---|---|
| **O3** | `fund_analyzer` payload with slices off | — | **FIXED** on Cursor |
| **KS-1093** | No byte/payload cap | Medium | **Unfixed** — `get_data` 2.28 MB |
| **CB-3** | Cambridge `limit` ignored → 550 rows / 1.12 MB | **High** | **Reproduced** |
| **KS-1092** | `truncated: false` at/under row cap | Medium | **Unfixed** (`fund_manager` 696 rows) |
| **GUIDE-1** | Published safe-usage line about `include_*` is now wrong | Low | **Update needed** |

---

## Recommendation

1. Update published safe-usage guidance — remove the false `include_*` claim.  
2. Re-scope [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) onto `get_data`, `get_cambridge_benchmarks`, `get_fund_crbm` (drop `fund_analyzer`).  
3. Fix **CB-3** before treating Cambridge as agent-safe.  
4. Fix [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) alongside any cap work.  
5. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path / note |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1081 2nd Test Result.md` |
| `get_data` fund_manager spool | Cursor agent-tools · **2,280,475 bytes** |
| Cambridge CB-3 spool | Cursor agent-tools · **1,147,397 bytes** · `row_count: 550` |
| Peer | `KS-1081 2nd Test Result.md` |
| Related | `KS-1073` / `KS-1075` 2nd Cursor Result.md |

**Redaction:** no credentials or personal data. All calls read-only.
