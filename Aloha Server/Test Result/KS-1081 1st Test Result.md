# KS-1081 — Response payload limits and client compatibility

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1081 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1081 Consolidated Report — Verify response payload limits and client compatibility

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1081 1st Test Result.md](KS-1081%20Cursor%20Result.md) (~09:05–09:15 UTC) · [KS-1081 1st Test Result.md](KS-1081%20Claude%20Result.md) (~08:50–09:07 UTC)  
> **Clients:** Cursor + Claude Code  
> **Consolidated:** 2026-08-07  
> **Final status:** **PASS WITH FINDINGS**

---

## Executive verdict

KS-1081 is **Pass with findings**. Both clients measured the same mega-payload family: **`get_data` `fund_manager` ~2.28 MB**, **`fund_analyzer` slices-off ~585–638 KB**, **omit-`get_fee_model_defaults` ~556 KB**, **omit-`get_fund_crbm` ~371 KB**. **No general server-side byte cap** exists; only **1000-row** caps on `get_data` / `query_fund_manager` (with broken `truncated` — NEW-17). Oversized responses generally **succeed in full** rather than erroring or truncating by bytes. **No indefinite hang** on dedicated 10-call bursts (Cursor: 10× `fund_analyzer`; Claude: 10× omit-`get_fund_crbm`). Cross-client **divergence:** omit-`get_liquidity_parameters` succeeds modestly on Claude but **times out** on Cursor (**NEW-19**).

---

## Cross-client agreement

| Check | Cursor | Claude Code | Final |
|---|---|---|---|
| `get_data` fund_manager ~2.28 MB | **2,277,298 B** | 2,277,298 chars | **Match** |
| `fund_analyzer` slices off | **595,199 B** | 585–638 KB band | **Match** |
| omit-`get_fee_model_defaults` | **555,852 B** | 555,852 | **Match** |
| omit-`get_fund_crbm` | **370,519 B** | 370,519 | **Match** |
| `equity_beta` ~72 KB | 72,146 B | ~72 KB | **Match** |
| omit-`get_liquidity_parameters` | **-32001 timeout** | Modest success | **Diverge** (NEW-19) |
| `ir_model` omit | Uncapped, inline modest | Same | **Match** |
| top/bottom by returns | Small with period params | Same; top_n=100 = full 39-fund pool | **Match** |
| Byte/payload cap | None | None | **None** |
| Row cap 1000 | Yes + NEW-17 | Yes + NEW-17 | **Partial** |
| 10-call hang test | 10/10 fund_analyzer OK | 10/10 CRBM omit OK (~87–90 s) | **Pass** |
| Failure mode | Full success + liquidity timeout | Full success; no hang | **Pass with findings** |

---

## Acceptance criteria — consolidated

| AC | Final |
|---|---|
| Response size measured; >100 KB risk set | **Pass** — risk set: `get_data` (wide), `fund_analyzer`, omit-fee defaults, omit-CRBM (+ `fund_ror` at row cap) |
| Omit-filter set measured; server cap stated | **Pass** — **no byte cap**; 1000-row only on datalake tools |
| Cross-client break comparison | **Pass with divergence** on liquidity omit |
| Failure mode: error / truncate / hang | **Pass** — full success dominant; no indefinite hang; Cursor timeout = hang-like on liquidity omit |
| ≥10 consecutive large calls | **Pass** (both clients, different largest tools) |
| Safe-usage guidance | **Pass** — both drafts align |

---

## Findings (merged)

| ID | Finding | Severity | Follow-up |
|---|---|---|---|
| Cap gap | No size/byte cap on analyzer / omit-CRBM / omit-fee / wide get_data | **S2 High** | Product: add caps or require filters |
| O3 | fund_analyzer base still ~600 KB with slices off | High | KS-1073 |
| NEW-17 | `truncated` false at 1000-row cap | High | KS-1078 |
| **NEW-18** | omit-`get_fund_crbm` ~86–90 s latency | Medium | Doc timeouts; client budgets |
| **NEW-19** | Cursor timeout on omit-`get_liquidity_parameters` | Medium | Align timeout / investigate server latency |
| Soft | top_n=100 collapses to full 39-fund eligible pool | Low | Doc only |

---

## Safe-usage (team)

1. Always supply identifying filters unless a full dump is intended.  
2. Do not expect `fund_analyzer` slice flags to yield a small payload.  
3. Prefer column-scoped `query_fund_manager` over wide `get_data`.  
4. Distrust `truncated:false` until NEW-17 is fixed.  
5. Budget **≥90–120 s** client timeouts for all-funds CRBM-scale calls; always filter liquidity params on Cursor.  
6. Offload large results to disk; do not load multi-100 KB JSON into LLM context.

---

## Recommendation

- Close KS-1081 as **Pass with findings**.  
- Track **NEW-18 / NEW-19** with owners (latency + client timeout).  
- Cap / require-filter work should be planned under payload-hardening (ties O3 + this story).  
- Proceed to **KS-1082** (AM-13 agent usability).

---

# Part 2 — Claude Code half (raw evidence)

# KS-1081 Claude Result — Verify response payload limits and client compatibility

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** High · **Blocked by:** KS-1073 (unblocked)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223)
> **Executed:** 2026-08-07, ~08:50–09:07 UTC (plus measurements carried over from KS-1073/1074/1075/1078 this same cycle)
> **Status:** **PASS with high-severity findings.** No prior client (Cursor or Antigravity) has tested this ticket — this is the first pass. No hang was observed anywhere in this cycle, which is good news, but that's largely because **no size cap exists at all** for several tools — the largest confirmed payload this cycle was **2.28 million characters** from a single `get_data` call.

---

## Response size table — every large-risk tool measured this cycle

| Tool | Config | Size | Client | Outcome |
|---|---|---|---|---|
| `get_data` | `fund_manager`, no filter (695 rows × 78 cols) | **2,277,298 chars** | Claude Code | Success — largest payload measured this cycle |
| `fund_analyzer` | 1 fund, all 7 slices **off**, narrow date range | 585,151–638,409 chars (4 measurements across 3 testers) | Cursor, Antigravity, Claude Code ×2 | Success every time — see KS-1073 |
| `get_fee_model_defaults` | `fund_id` omitted → 602 funds | **555,852 chars** | Claude Code | Success |
| `get_fund_crbm` | `fund_id` omitted → 602 funds | **370,519 chars** (confirmed identical across 10 repeat calls) | Claude Code | Success, every time |
| `get_data` | `fund_ror`, no filter, hit the 1000-row cap | 354,632 chars | Claude Code | Success — cap correctly bounded rows, `truncated` flag still wrong (see KS-1078 NEW-17) |
| `equity_beta` | No params → 663 funds | 72,114 chars | Claude Code | Success — below the 100KB line, but still large enough to need file-based analysis |
| `get_liquidity_parameters` | `fund_id` omitted → 57 funds | ~modest, returned inline (no offload triggered) | Claude Code | Success — smaller because only 57/695 funds have liquidity data populated, not because of any cap |
| `ir_model` | `fund_ids` omitted → all public-sleeve funds | Returned inline (no offload triggered, so below `equity_beta`'s 72KB crossing point) | Claude Code | Success |
| `get_top_funds_by_returns` / `get_bottom_funds_by_returns` | `top_n=100` (max) | Returned inline, modest — only **39 funds** are eligible (complete monthly history), so `top_n=100` and `top_n=5` draw from the same fixed pool | Claude Code | Success — see note below |
| Everything else tested this cycle (search tools, `health_check`, `get_user_info`, `calculate_liquidity_cost`, `get_rating_summary`, single-fund `fee_model`/`calculate_crbm_returns`/`get_benchmark_history`) | Typical single-record calls | Sub-1KB to a few KB | Claude Code | Success, no risk |

**Tools exceeding the 100KB "typical call" risk-set threshold, confirmed this cycle:** `get_data` (wide tables), `fund_analyzer` (any config — the *smallest* observed fund_analyzer response, 585KB, is already 5.8× over the threshold), `get_fee_model_defaults` (omitted `fund_id`), `get_fund_crbm` (omitted `fund_id`). `equity_beta` (72KB) and the `get_data` 1000-row-capped case for narrower tables sit close to but under the line depending on table width.

**Boundary-condition note on `get_top_funds_by_returns`/`get_bottom_funds_by_returns`:** at `top_n=100`, both endpoints return the **entire 39-fund eligible pool** — meaning "top 100" and "bottom 100" become the *same 39 funds*, just reordered, once the requested `top_n` exceeds the number of funds with complete monthly history. This is mathematically correct (not a bug), but worth documenting: the AC's "disjoint sets" expectation (confirmed true at `top_n=5` in KS-1074) **breaks down by construction** once `top_n` exceeds half the eligible pool.

---

## Is there a server-side cap? — stated definitively

**Only two tools in the entire catalog have any cap at all:** `get_data` and `query_fund_manager`, both hard-coded to **1000 rows** (visible directly in the `sql`/`row_limit` fields they echo back). Every other tool tested — `fund_analyzer`, `get_fund_crbm`, `get_fee_model_defaults`, `get_liquidity_parameters`, `ir_model`, `equity_beta` — has **no size or row limit whatsoever**. Each returns exactly as much data as matches its underlying business criteria (all funds with complete data, all public-sleeve funds, etc.), with no ceiling. This was true on every single call this cycle, including the 2.28MB `get_data` case and the 638KB `fund_analyzer` case — nothing was ever rejected or truncated for being "too large."

**Compounding factor already on file:** even where the 1000-row cap *does* exist, its `truncated` signal is broken (KS-1078, finding NEW-17) — a caller has no reliable way to know whether a `get_data`/`query_fund_manager` response is complete or silently cut off at 1000 rows.

---

## Failure mode: does an oversized response error, truncate, or hang?

**None of the above — every oversized call succeeded completely.** Across this entire testing cycle (dozens of large calls, including a dedicated 10-consecutive-call burst below), not one call to any of these tools ever errored for size, silently truncated (outside the documented 1000-row cap), or hung/timed out. This is the mildest point on the ticket's own severity scale — a hang is explicitly called out as worse than an error, and neither occurred.

**But this is not the same as "no problem."** A response that always succeeds at 370KB–2.3MB is not a service failure, but it is a **client-side usability failure waiting to happen**: any MCP client without this harness's automatic large-response-to-disk offload (which is what let this testing proceed safely) would have to render, tokenize, or otherwise hold the entire payload in memory or context. For an LLM-driven client, a 2.3MB tool result is likely to blow the context window outright. The risk this ticket exists to catch is real; it just manifests as "the client breaks," not "the server breaks."

---

## Latency: 10 consecutive large calls (hang test)

10 back-to-back `get_fund_crbm()` calls (omitted `fund_id`, 602-fund payload, 370,519 chars every time):

| Call | Interval from previous |
|---|---|
| 1 | — |
| 2 | 86.3s |
| 3 | 86.4s |
| 4 | 89.6s |
| 5 | 88.0s |
| 6 | 112.7s |
| 7 | 86.8s |
| 8 | 87.1s |
| 9 | 86.7s |
| 10 | 87.5s |

**No hang observed** — every call completed, with consistent (not escalating) latency around **86–90 seconds**, one outlier at 113s. A `health_check()` issued immediately afterward confirmed the service remained fully healthy, and its uptime reading (1,212,375.6s) was consistent with continuous operation since the start of this testing cycle (cross-checked against 4 earlier readings across KS-1070/1074/1078 — this is the 5th consistent uptime-continuity confirmation this cycle, now spanning the 10-call burst itself).

**New finding, worth flagging on its own:** ~90 seconds is a long time for a single tool call. It's not a hang (it completes, consistently, every time), but it's slow enough that a client with a default 30s or 60s timeout would abandon the call and report a false failure. **Recommend documenting the expected latency for `get_fund_crbm`-scale "all funds" calls** so client implementers set appropriate timeouts.

---

## Client compatibility — where does each break?

I only had my own Claude Code client available for direct measurement this cycle. For `fund_analyzer` specifically, three independent measurements exist across three clients:

| Client | `fund_analyzer` size (all slices off) |
|---|---|
| Original probe (2026-08-05) | 613,731 chars |
| Antigravity (2026-08-06) | 638,409 bytes |
| Claude Code (2026-08-07, this cycle, 2 separate measurements) | 585,151 / 615,489 chars |

All four measurements land in the same 585K–638K band — **no evidence of client-specific truncation or size differences**; all three clients received the full, uncapped response. I don't have comparable Cursor/Antigravity measurements for `get_data`, `get_fund_crbm`, or `get_fee_model_defaults`, since neither of their prior Jira comments measured payload size for those tools specifically. **This AC bullet is only partially closed** — recommend Cursor or Antigravity repeat at least the `get_data`(`fund_manager`) and `get_fund_crbm()` calls to complete the cross-client comparison for the two largest payloads found this cycle.

---

## Safe-usage guidance for the team

1. **Always supply the identifying filter** (`fund_id` for `get_fund_crbm`/`get_fee_model_defaults`/`get_liquidity_parameters`/`calculate_liquidity_cost`; `fund_ids` for `ir_model`) unless a full-catalog dump is genuinely intended. Omitting it is not "give me a sensible default" — it's "give me everything," and "everything" can be 350KB–555KB.
2. **`fund_analyzer` cannot be made small.** Disabling all 7 optional slices does not meaningfully reduce its payload (O3, KS-1073) — the mandatory base dashboard alone is 585KB+. If a small, targeted answer is needed, use a narrower single-purpose tool (`calculate_liquidity_cost`, `get_rating_summary`, `calculate_drawdown`, etc.) instead of `fund_analyzer`.
3. **`get_data` on wide tables produces large payloads even when the row cap is respected.** The 1000-row cap bounds rows, not bytes — a 78-column table at the cap can still be megabytes. Prefer `query_fund_manager` (which supports column selection) over `get_data` when only specific fields are needed.
4. **Treat `get_data`/`query_fund_manager`'s `truncated: false` with suspicion** until the flag is fixed (KS-1078 NEW-17) — it has been observed to report `false` on a call that was provably cut off at the row cap.
5. **Save large responses to disk and analyze structurally** (grep/jq) rather than rendering them fully in an agent's context — this is exactly the technique this testing cycle relied on throughout.
6. **Budget for ~90-second latency** on "all funds" calls to `get_fund_crbm`-scale tools; a client with an aggressive timeout (30–60s) will report a false failure on a request the server is still successfully processing.

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| — | No size/row cap exists for `fund_analyzer`, `get_fund_crbm`, `get_fee_model_defaults`, `get_liquidity_parameters`, `ir_model` — confirmed definitively across every call this cycle | **S2 High** — largest confirmed payload 2.28MB, second-largest a consistent 555–638KB family | AM-12 |
| — (cross-ref) | `get_data`/`query_fund_manager`'s 1000-row cap exists but the `truncated` signal never fires correctly | S2 High — already filed in KS-1078 (NEW-17) | AM-09 / AM-12 |
| **NEW-18** | `get_fund_crbm()` (and likely other "all funds" calls at similar scale) takes a consistent ~86–90 seconds to complete — not a hang, but slow enough to trip common client-side timeouts | S3 Medium | AM-12 |
| — (positive) | No hang, crash, or silent truncation observed anywhere in this cycle, including a dedicated 10-consecutive-large-call burst; server uptime remained continuous throughout (5th consistent cross-check this cycle) | n/a — confirms service stability under this specific load pattern | — |

---

## Comparison with prior client results

No prior Cursor or Antigravity result exists for KS-1081 — this is the first test pass on this ticket. The `fund_analyzer` size measurements incorporate all three testers' numbers from KS-1073; everything else in this table is net-new, measured either during this ticket's own testing session or carried over from my own KS-1073–1078 Claude results earlier in this cycle.

---

# Part 3 — Cursor half (raw evidence)

# KS-1081 Cursor Result — Verify response payload limits and client compatibility

> **Story:** [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) · **Draft ID:** AM-12 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE (native HTTP MCP · `user-conceptia-aloha`)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~09:05–09:15 UTC (plus sizes carried from KS-1073/1075/1076/1078 this cycle)  
> **Status:** **PASS WITH FINDINGS** (no general byte cap; Cursor timeout on omit-`get_liquidity_parameters`; O3 uncapped `fund_analyzer` confirmed)

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Size table (risk tools + omit-filter set) | **P** | Exact bytes for largest payloads |
| >100 KB risk set | **P** | 4 tools clearly over; `equity_beta` ~70 KB near-miss |
| Server-side cap stated | **P** | Row caps only on `get_data` / `query_fund_manager` (1000); **no byte cap** elsewhere |
| Failure mode (error / truncate / hang) | **Partial** | Large calls mostly **succeed full**; omit-`get_liquidity_parameters` → **client timeout** (`MCP error -32001`) |
| 10 consecutive large calls | **P** | 10× `fund_analyzer` slices-off → **10/10 success**, ~595,199 bytes each |
| Cross-client comparison | **P*** | Aligns with Claude on mega-payloads; **diverges** on liquidity omit (Claude modest success vs Cursor timeout) |
| Safe-usage guidance | **P** | Drafted below |

---

## Response size table (Cursor)

Sizes are on-disk UTF-8 length of the MCP tool result as written by Cursor’s large-output offload (or inline estimate when no offload).

| Tool | Config | Bytes | Outcome |
|---|---|---:|---|
| `get_data` | `table=fund_manager`, no filter (695 rows × wide cols, `row_limit` 1000) | **2,277,298** | Success — largest this cycle |
| `fund_analyzer` | fund **500**, `start_date`/`end_date` Jul 2025, **all 7 `include_*` false** | **595,199** | Success (×10 hang-test) |
| `get_fee_model_defaults` | `fund_id` **omitted** (~602 funds) | **555,852** | Success |
| `get_fund_crbm` | `fund_id` **omitted** (~602 funds) | **370,519** | Success |
| `get_data` | `table=fund_ror`, hit 1000-row cap | **357,154** | Success; `truncated:false` (NEW-17 / KS-1078) |
| `equity_beta` | `as_of_date=2026-07-31` (broad catalog) | **72,146** | Success — under 100 KB bar |
| `query_fund_manager` | limit 1000 / prior cycle | ~**68,000** | Success |
| `intraday_fund_returns` | prior cycle | ~**49,000** | Success (all zeros — NEW-7) |
| `ir_model` | `fund_ids` **omitted** | inline (~tens of KB; **no** disk offload) | Success — uncapped count, modest bytes |
| `get_top_funds_by_returns` | `period_months=12`, `top_n=10` | ~few KB | Success |
| `get_bottom_funds_by_returns` | same pattern (prior) | ~few KB | Success |
| `get_fund_crbm` | `fund_id=500` | ~1–2 KB | Success |
| `get_fee_model_defaults` | `fund_id=500` | ~1–2 KB | Success |
| `get_liquidity_parameters` | `fund_id=500` | ~1 KB | Success |
| `get_liquidity_parameters` | `fund_id` **omitted** | — | **`MCP error -32001: Request timed out`** (this session + KS-1076) |
| `Search_Funds` | exact name → fund 500 | ~0.5 KB | Success |
| Typical search / ratings / single-fund returns / fee_model / schemas | filtered / single-id | sub-10 KB | Success (cycle carry) |

### >100 KB risk set (typical / omit configurations)

1. **`get_data`** (wide tables, esp. `fund_manager`) — **~2.28 MB**  
2. **`fund_analyzer`** (even with all slices off) — **~595 KB** (O3)  
3. **`get_fee_model_defaults`** (omit `fund_id`) — **~556 KB**  
4. **`get_fund_crbm`** (omit `fund_id`) — **~371 KB**  
5. **`get_data`** (`fund_ror` at 1000-row cap) — **~357 KB**  

Near-miss: `equity_beta` **~72 KB**.

---

## Omit-filter set (with vs without)

| Tool | Filtered (`fund_id` / params) | Omit filter |
|---|---|---|
| `get_fund_crbm` | ~1–2 KB · success | **370,519 B** · success |
| `get_fee_model_defaults` | ~1–2 KB · success | **555,852 B** · success |
| `get_liquidity_parameters` | ~1 KB · success | **Timeout (-32001)** on Cursor |
| `ir_model` | (single id smaller) | All public-sleeve · uncapped · inline modest |
| `get_top` / `get_bottom` | Needs period params; `top_n=10` small | Not “all funds dump”; pool capped by complete history (~39 eligible) |

---

## Is there a server-side cap? — definitive

| Mechanism | Exists? | Where |
|---|---|---|
| **Byte / payload size cap** | **No** | Mega-responses delivered complete (2.28 MB, 595 KB, 556 KB, 371 KB) |
| **Row cap** | **Yes — 1000 rows** | `get_data`, `query_fund_manager` only |
| **Reliable `truncated` flag** | **No** | NEW-17 (KS-1078): `truncated:false` observed at row cap |
| Soft client timeout | **Yes (client)** | Cursor abandons omit-`get_liquidity_parameters` |

---

## Failure mode characterisation

| Mode | Observed on Cursor? |
|---|---|
| Clean size-based **error** | **No** — server does not reject “too large” |
| Server **truncate** (bytes) | **No** (row truncate only on datalake tools) |
| Indefinite **hang** | **No** on 10× `fund_analyzer` |
| Client **timeout** (looks like hang/fail) | **Yes** — omit-`get_liquidity_parameters` → `-32001` |
| Full success of oversized payload | **Yes** — default for uncapped tools; Cursor offloads to disk |

Severity note (ticket AC): a hang is worse than an error. Cursor’s liquidity-omit timeout is the closest hang-like client break; Claude reported modest success for the same omit — **client timeout budget / transport difference**, not a clean server reject.

---

## Latency — 10 consecutive large calls

**Burst:** 10× `fund_analyzer` (fund 500, Jul 2025 window, all `include_*` false).

| Metric | Result |
|---|---|
| Completions | **10 / 10** |
| Size each | **595,199 bytes** (identical across burst) |
| Hang | **None** |
| Post-burst `health_check` | **healthy** · v0.9.5 · uptime continuous |

Claude’s 10× omit-`get_fund_crbm` (~87–90 s each) was not re-timed here; Cursor completed those single omit calls earlier in-session without hang, with disk offload.

---

## Client compatibility — Cursor vs Claude Code

| Payload | Cursor | Claude Code | Agreement |
|---|---|---|---|
| `get_data` fund_manager ~2.28 MB | **2,277,298 B** success | 2,277,298 chars success | **Match** |
| `fund_analyzer` slices off | **595,199 B** | 585–638 KB band | **Match** (band) |
| `get_fee_model_defaults` omit | **555,852 B** | 555,852 chars | **Match** |
| `get_fund_crbm` omit | **370,519 B** | 370,519 chars | **Match** |
| omit-`get_liquidity_parameters` | **Timeout** | Modest success (inline) | **Diverge** |

Where Cursor “breaks”: not by truncating mega-JSON; by **timeout** on slow omit-liquidity, and by **context/UX pressure** if large results were not offloaded to disk (LLM clients still cannot usefully consume 2 MB in-context).

---

## Safe-usage guidance (draft)

1. **Always pass `fund_id` / `fund_ids`** for `get_fund_crbm`, `get_fee_model_defaults`, `get_liquidity_parameters`, `ir_model` unless a full dump is intentional.  
2. **Do not rely on disabling `fund_analyzer` slices** to shrink payload — base dashboard alone is ~595 KB (O3). Prefer single-purpose tools.  
3. Prefer **`query_fund_manager` + column allowlist** over wide `get_data` tables.  
4. Treat **`truncated:false`** on datalake tools as untrusted until NEW-17 is fixed.  
5. Set client timeouts **≥90–120 s** for all-funds CRBM-scale calls; expect Cursor timeouts on omit-liquidity without a filter.  
6. Persist large tool results to disk and analyze with structure tools — do not paste multi-100 KB JSON into agent context.

---

## Findings

| ID | Finding | Severity |
|---|---|---|
| Cap gap | No byte/payload cap on `fund_analyzer`, omit-CRBM/fee defaults, wide `get_data` | **S2 High** |
| O3 (cross-ref) | `fund_analyzer` slices-off still ~595 KB | High · KS-1073 |
| NEW-17 (cross-ref) | Broken `truncated` at 1000-row cap | High · KS-1078 |
| NEW-18 (Claude) | ~86–90 s omit-`get_fund_crbm` latency | Medium |
| **NEW-19** | Cursor: omit-`get_liquidity_parameters` → **MCP -32001 timeout** (repeatable; filtered call OK) | **S3 Medium** — hang-like client failure |

---

## Acceptance criteria — Cursor

| AC | Result |
|---|---|
| Size measured; >100 KB risk set | **Pass** |
| Omit-filter set measured; cap stated | **Pass** (liquidity omit = timeout, not size) |
| Cross-client break modes | **Pass with divergence** on liquidity omit |
| Failure mode characterised | **Pass** — full success dominant; timeout on liquidity omit; no indefinite hang on 10-burst |
| 10 consecutive large calls | **Pass** |
| Safe-usage guidance | **Pass** |

**Overall: PASS WITH FINDINGS.**
