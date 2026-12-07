# KS-1072 — Fund search and resolution

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1072 2nd Test — Consolidated Report — Fund search and resolution across the five search tools

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1072 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:20–17:21 UTC
> - `KS-1072 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:25–16:27 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **PASS WITH FINDINGS** — full two-client agreement; **nothing on this story has been remediated**

---

## Executive verdict

**The two clients agree on every acceptance criterion and every finding.** There is no divergence anywhere in this story — a rare outcome in this epic, and it makes the findings catalog-level rather than client-specific.

The core search layer is stable and correct: exact resolution, ambiguous candidate sets, empty-input rejection and not-found errors all behave, and the ambiguous candidate set is byte-identical to two weeks ago. What fails is everything at the edges — type consistency, garbage matching, and benchmark resolution under a limit.

**Not one of this story's open findings was fixed between 0.9.5 and 0.9.7**, and two of them still have no ticket after two cycles.

**Same server instance confirmed:** Claude 720,063 s @ 16:25:37Z; Cursor 723,350 s @ ~17:20Z. Δuptime 3,287 s = 54 m 47 s = Δwall. One deployment, two halves.

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Exact name → fund `500`, solovis | P | P | P | **P** |
| AC2 | Ambiguous query returns full candidate set | P | P | P | **P** — same 4, same order |
| AC3 | Results consistent across tools; divergence documented | P | P | P | **P** |
| AC4 | `search_funds` ≡ `Search_Funds` (O5) | P | P | P | **P** — byte-identical |
| AC5 | **O6** — `fund_id` return type compared | Checked, inconsistent | **F** | **F** | **F** — and sharper than recorded (§3) |
| AC6 | Non-existent term → explicit error | P | P | P | **P** |
| AC7 | Empty input does not dump the full set | P | P | P | **P** |
| AC8 | Special characters handled without a junk success | **F** | **F** | **F** | **F — unchanged** (§4) |
| AC9 | Solovis funds reachable via search | P | P | P | **P** |
| AC10 | `search_crbm_index` resolves a name to a `bbg_id` | P | **F\*** | **P\*** | **F\*** — works unbounded, **fails under any limit** (§5) |

**Consolidated verdict: PASS WITH FINDINGS** — the same call cycle 1 made, and arguably generous: **three criteria fail**, all three failed then too.

*AC10 note: the halves rate this differently only in emphasis. Claude scored the criterion as written (single-name resolution at default limit works → P with caveat); Cursor scored practical usability (any bounded call returns the wrong index → F). The behaviour observed is identical. **Final takes Cursor's stricter reading** — a resolver that cannot be safely bounded does not "resolve a name to a bbg_id" in any usable sense.*

---

## 3. O6 — both clients confirm the sharpened reading

Cycle 1 recorded O6 as *string in `Search_Funds`/`search_funds`, number in `search_all_funds`/`search_albourne_funds`* — i.e. a per-tool difference. Both clients independently found that framing incomplete.

| Call | Row source | `fund_id` |
|---|---|---|
| `search_all_funds("Citadel Kensington…")` | solovis | `"500"` — **string** |
| `search_all_funds("Citadel Investment")` | ALB | `986` — **number** |
| `Search_Funds` / `search_funds` | either | always **string** |

**The type follows the source index, not the tool.** `search_all_funds` — whose entire purpose is searching *across* Albourne, Solovis, Alt Evest and Evest — can therefore return **both types in a single response** the moment a query matches more than one source. A consumer cannot rely on one response being internally type-consistent.

This also explains the contradiction on the ticket: Antigravity reported "string in both", which is what you see if you only ever test the solovis fund-500 fixture.

**Still deferred, still no ticket.** Both clients recommend revisiting that deferral.

---

## 4. AC8 — special characters, unchanged and now measured

| Client | Result |
|---|---|
| Cursor | `status: success`, **`count: 320`**, **40,565 bytes** |
| Claude | `status: success`, **`count: 320`**, spanning ALB, solovis, aevest, evest |

`Search_Funds("!@#$%")` returns 320 funds — *BayHawk Capital Fund I*, *Baylight Neutral Fund*, *Vanguard Growth Index Fund* — none containing any of those characters. The analyzer discards them and returns an arbitrary slice of the catalogue as a **success**, with no `limit` parameter and no truncation flag.

This is the finding that should have been numbered **NEW-3** and was lost to an ID collision in cycle 1 (labelled `NEW-1` by Claude Code, `NEW-S1` by Cursor, reaching triage as a single unnumbered row). **Two cycles on, it is still unticketed.**

Neither client re-ran the longer special-character set that produced a raw Elasticsearch body (index UUID, node id, dated index name) in cycle 1. That leak belongs to the [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) class and should be re-checked when that bug is verified.

---

## 5. `search_crbm_index` — NEW-22 confirmed on both clients, and it is broader than filed

**Multi-name starvation (NEW-22), both clients:**

`names=["S&P 500","MSCI World"]`, `limit=4` → **4 MSCI World rows, 0 S&P 500 rows.** One phrase completely starved.

**Single-name starvation (NEW-22-EXT), both clients — new this cycle:**

`search_crbm_index("S&P 500", limit=5)` → five **sector sub-indices** (Consumer Discretionary, Consumer Staples, Energy, Financials, Health Care). The S&P 500 index itself is not among them.

The limit is applied **before** relevance ordering, so it truncates arbitrarily rather than by match quality. This tool's own description instructs the agent to *"call this FIRST when the user references a benchmark by name … the returned `bbg_id` is the value to pass to `get_benchmark_history`."*

**The chain matters more than the defect.** An agent follows that instruction, receives a plausible but wrong `bbg_id`, passes it to `get_benchmark_history` — which accepts whatever id it is given — and gets real data for the wrong index. Every step reports success. Nothing signals a problem.

Cycle 1 passed AC10 only because the default limit of 500 leaves the correct row somewhere in the returned set.

---

## 6. NEW-25 — corrected, and now two-client confirmed

The ticket records NEW-25 as *"`Search_Funds` matches `fund_id` as well as fund name."* Directionally right; the mechanism was misstated. **Both clients ran the same three tests and got the same results:**

| Test | Result | Reading |
|---|---|---|
| `Search_Funds("500")` | `count 161`, incl. solovis `500`, `5007`, `5009` — names contain no "500" | fund_id **is** matched |
| `Search_Funds("5009")` | Exactly 1 → `5009` *"DE Short Account"* | fund_id matched, **prefix/substring** |
| `Search_Funds("104766")` | **"No funds found"** — yet ALB fund 104766 exists and is returned by `Search_Funds("Citadel Investment")` | fund_id **not** matched on ALB |

**Corrected statement: `Search_Funds` matches `fund_id` on the solovis index only. ALB fund ids are not matched.**

[KS-1100](https://gendvn.atlassian.net/browse/KS-1100) is holding NEW-25 for two-client confirmation. **That confirmation is now complete** — and it confirms a *corrected* description, not the one on file. If the ticket is verified against its current wording it will test the wrong thing; the confirmation must cover a solovis id **and** an ALB id.

The practical guidance on the ticket is unaffected: **do not use a bare numeric string as a "should return exactly one fund" fixture.**

---

## 7. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **NEW-22** | `search_crbm_index` starves one phrase under a limit | **High** | Both | **Confirmed on 0.9.7** |
| **NEW-22-EXT** | Same starvation on a **single** name — returns sector sub-indices, never the index | **High** | Both | **New**; chains into [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) |
| **SPECIAL-CHARS** | `"!@#$%"` → success, 320 irrelevant funds, ~40.6 KB, no limit, no truncation flag | Medium | Both | **Unchanged, still no ticket** |
| **O6** | `fund_id` type follows the source index — mixed types possible in one response | Medium | Both | **Reproduced and sharpened**, still no ticket |
| **NEW-25** | `Search_Funds` matches `fund_id` on **solovis only** | Medium | Both | **Corrected + two-client confirmed** |

---

## 8. Recommendation

| Question | Answer |
|---|---|
| Does KS-1072 pass? | **Pass with findings** — unchanged from cycle 1 |
| Anything remediated? | **No.** Zero of this story's findings were fixed between 0.9.5 and 0.9.7 |
| Client divergence? | **None.** Both halves agree on every AC and every finding |
| New tickets needed | **SPECIAL-CHARS** and **NEW-22 / NEW-22-EXT** |

### Next steps

1. **File SPECIAL-CHARS.** It has survived two cycles unticketed purely because of an ID collision, and both clients now reproduce it with byte counts.
2. **Raise NEW-22 / NEW-22-EXT to a ticket** — relevance-before-limit on `search_crbm_index`. Both clients confirm; it chains with [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) into silently wrong benchmark data.
3. **Update NEW-25's wording in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) before verifying it** — the solovis/ALB asymmetry is the finding, and two-client confirmation is already done.
4. **Revisit the O6 deferral** given the same-response type mix.
5. Re-check the Elasticsearch-body leak from cycle 1 when [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) is verified.

---

## 9. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1072 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1072 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1072 2nd Test Result.md` |
| Special-chars payload | Cursor spool — 40,565 bytes, `count: 320` |
| 1st cycle | `Aloha Server/Test Result/KS-1072 1st Test Result.md` · `logs/KS-1072_special_chars.txt` |
| Jira | https://gendvn.atlassian.net/browse/KS-1072 — read-only |

**Redaction:** no credentials or personal data in either half or this consolidation. All calls read-only.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1072 2nd Test — Claude Result — Fund search and resolution across the five search tools

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5) · uptime 720,063 s ≈ 8.3 d
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228 (claude.ai `conceptia-aloha` connector)
> **Executed:** 2026-08-22 ~16:25–16:27 UTC
> **Tools:** `Search_Funds`, `search_funds`, `search_all_funds`, `search_albourne_funds`, `search_crbm_index`
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — nothing remediated since cycle 1; one open finding is **worse** than recorded and one is **mischaracterised**

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** | Basis |
|---|---|---|---|---|
| AC1 | Exact name → fund `500`, source `solovis` | P | **P** | Confirmed on `Search_Funds`, `search_funds`, `search_all_funds` |
| AC2 | Ambiguous query returns candidate set, recorded in full | P | **P** | Same **4 ALB** candidates, same order as cycle 1 |
| AC3 | Results consistent across tools; divergence documented | P | **P** | `search_albourne_funds` correctly errors on a Solovis-only name |
| AC4 | `search_funds` ≡ `Search_Funds` — settles **O5** | P | **P** | Identical output on the fund-500 fixture |
| AC5 | **O6** — `fund_id` return type compared across tools | Checked, inconsistent | **F** | **Still inconsistent, and sharper than recorded** — §3 |
| AC6 | Non-existent term → explicit error, not silent empty | P | **P** | `"No funds found matching '99999999'"` |
| AC7 | Empty / whitespace input does not return the full set | P | **P** | `"search_text is required."` |
| AC8 | Special characters and long input handled without raw error | **F** | **F** | **Unchanged** — `"!@#$%"` → `success`, **320 funds** |
| AC9 | Solovis funds reachable via search | P | **P** | Fund 500 reachable on all three general search tools |
| AC10 | `search_crbm_index` resolves a benchmark name to a `bbg_id` | P | **P\*** | Works at default limit; **broken under any limit** — §4 |

**Story verdict: PASS WITH FINDINGS** — the same call cycle 1 made. It is arguably generous: **two criteria fail outright**, and both failed in cycle 1 too. Nothing has been fixed.

---

## 2. Tests executed

| ID | Input | Result | Outcome |
|---|---|---|---|
| T1 | `Search_Funds("Citadel Kensington Global Strategies")` | `count 1`, `fund_id "500"`, solovis | **P** |
| T2 | `search_funds(` same `)` | Identical payload | **P** — O5 alias confirmed |
| T3 | `search_all_funds(` same `)` | `total_matches 1`, `fund_id "500"` (**string**), manager `Citadel Advisors LLC` | **P** |
| T4 | `search_albourne_funds(` same `)` | `status: error` — *"No Albourne funds found … in Elasticsearch"* | **P** — correct, name is Solovis-only |
| T5 | `Search_Funds("Citadel Investment")` | `count 4` — `986`, `4874`, `104766`, `200055`, all ALB | **P** — identical set and order to cycle 1 |
| T6 | `search_all_funds("Citadel Investment")` | Same 4, but `fund_id` as **numbers** | **F** — see §3 |
| T7 | `search_albourne_funds("Citadel Investment")` | Same 4, `fund_id` as **numbers**, plus `manager_id`, `snapshot_date` | **P** (content) |
| T8 | `Search_Funds("99999999")` | `status: error` — *"No funds found matching '99999999'"* | **P** |
| T9 | `Search_Funds("")` | `status: error` — *"search_text is required."* | **P** — no full-database dump |
| T10 | `Search_Funds("!@#$%")` | `status: success`, **`count: 320`** | **F** — §5 |
| T11 | `search_crbm_index("S&P 500", limit=5)` | 5 rows — all **sector sub-indices**, not the S&P 500 itself | **F** — §4 |
| T12 | `search_crbm_index(["S&P 500","MSCI World"], limit=4)` | 4 rows, **all MSCI World, zero S&P 500** | **F** — NEW-22 reproduced |
| T13 | `Search_Funds("500")` | `count 161` incl. `500`, `5007`, `5009` — solovis ids whose names contain no "500" | see §6 |
| T14 | `Search_Funds("5009")` | `count 1` → `5009` *"DE Short Account"* | see §6 |
| T15 | `Search_Funds("104766")` | `status: error` — *"No funds found"* though ALB fund 104766 exists | see §6 |

---

## 3. O6 — worse than recorded

Cycle 1 recorded O6 as: *string in `Search_Funds`/`search_funds`, number in `search_all_funds`/`search_albourne_funds`.* That framing is incomplete.

The type follows the **source index, not the tool**:

| Call | Row source | `fund_id` |
|---|---|---|
| `search_all_funds("Citadel Kensington…")` | solovis | `"500"` — **string** |
| `search_all_funds("Citadel Investment")` | ALB | `986` — **number** |
| `Search_Funds(…)` | either | always string |

So `search_all_funds` — a tool whose entire purpose is to search **across** Albourne, Solovis, Alt Evest and Evest — can return **both types in one response** the moment a query matches more than one source. A consumer cannot rely on a single response being internally type-consistent, let alone consistent between tools.

This also explains the contradiction noted on the ticket: Antigravity reported "string in both", which is what you see if you only ever test the solovis fund-500 fixture.

**Still deferred, still no ticket.** Given the sharper reading, that disposition is worth revisiting.

---

## 4. `search_crbm_index` — NEW-22 confirmed, and it is not limited to multi-name queries

**NEW-22 reproduces exactly.** `names=["S&P 500","MSCI World"]`, `limit=4` →

```
MSCI World Ex Europe SMID Growth Index Net (USD)
MSCI World Growth Net TR Index (LCL)
MSCI World Growth Net TR Index (USD)
MSCI World IMI Net TR Index
```

Four MSCI World rows. **Zero S&P 500 rows.** One phrase is completely starved.

**New this pass — the same defect hits a single name.** `search_crbm_index("S&P 500", limit=5)` returns:

```
S&P 500 Consumer Discretionary Index
S&P 500 Consumer Staples Index
S&P 500 Energy Index
S&P 500 Financials Net TR Index
S&P 500 Health Care TR Index
```

Five **sector sub-indices**. The actual S&P 500 total-return index is not among them.

The limit is applied **before** any relevance ordering, so it truncates arbitrarily rather than by match quality. This tool's own description instructs the agent to *"call this FIRST when the user references a benchmark by name … the returned `bbg_id` is the value to pass to `get_benchmark_history`."* An agent that follows that instruction with any `limit` set gets a plausible-looking but wrong `bbg_id` — and [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) already records that `get_benchmark_history` fails silently on a bad id. The two defects chain into a silently wrong answer.

Cycle 1 passed AC10 on the default limit, where the correct row is somewhere in the 500 returned. That pass holds only because nothing was bounded.

---

## 5. AC8 — special characters, unchanged

`Search_Funds("!@#$%")` → `status: success`, **`count: 320`**, spanning ALB, solovis, aevest and evest. Sample of what comes back: *BayHawk Capital Fund I*, *Baylight Neutral Fund*, *Sequoia Capital Global Growth Fund III China Annex Fund LP*, *Japanese Equity Long-Short Strategy*, *Vanguard Growth Index Fund*.

None contains any of those characters. The analyzer discards them and returns a large arbitrary slice of the catalogue as a **success**. There is no `limit` parameter and no truncation flag, so an agent receives 320 irrelevant funds with no signal that anything went wrong.

Unchanged from cycle 1, where this was deferred as S3 with **no ticket** — the finding that should have been numbered NEW-3 and was lost to an ID collision. Two cycles on, it is still unticketed.

I did not re-run the longer special-character set that produced a raw Elasticsearch body (index UUID, node id, dated index name) on Claude Code in cycle 1. That leak belongs to [KS-1095](https://gendvn.atlassian.net/browse/KS-1095)'s class and should be re-checked when that bug is verified.

---

## 6. NEW-25 — mischaracterised, corrected here

The ticket records NEW-25 as: *"`Search_Funds` matches `fund_id` as well as fund name, contradicting its own parameter description."*

Directionally right, but the mechanism is narrower and the note misses the asymmetry:

| Test | Result | Reading |
|---|---|---|
| `Search_Funds("500")` | 161 rows, incl. solovis `500`, `5007`, `5009` — names contain no "500" | fund_id **is** matched |
| `Search_Funds("5009")` | Exactly 1 row → `5009` *"DE Short Account"* | fund_id matched, **prefix/substring** |
| `Search_Funds("104766")` | **"No funds found"** — yet ALB fund 104766 exists and `Search_Funds("Citadel Investment")` returns it | fund_id **not** matched on ALB |

**Corrected statement: `Search_Funds` matches `fund_id` on the solovis index only. ALB fund ids are not matched.** The three "no 500 in the name" rows cycle 1 spotted are solovis ids `500`, `5007`, `5009` — a prefix match on the id, not fuzzy name matching.

The practical guidance on the ticket is unaffected and still correct: **do not use a bare numeric string as a "should return exactly one fund" fixture.** But the corrected mechanism matters for [KS-1100](https://gendvn.atlassian.net/browse/KS-1100), which is holding NEW-25 for two-client confirmation — the confirmation should test both a solovis and an ALB id, or it will confirm the wrong thing.

---

## 7. Findings

| ID | Finding | Severity | vs 1st cycle |
|---|---|---|---|
| **O6** | `fund_id` type follows the **source index**, so `search_all_funds` can return string and number ids **in one response** | Medium | **Reproduced and sharpened** — still deferred, still no ticket |
| **SPECIAL-CHARS** | `Search_Funds("!@#$%")` → `success` with 320 irrelevant funds; no limit, no truncation flag | Medium | **Unchanged** — still no ticket (the lost NEW-3) |
| **NEW-22** | `search_crbm_index` starves one phrase under a limit — 4 MSCI World, 0 S&P 500 | **High** | **Confirmed on 0.9.7** |
| **NEW-22-EXT** | Same starvation on a **single** name: `"S&P 500"` at `limit=5` returns only sector sub-indices, never the index itself. Limit applied before relevance | **High** | **New** — chains into [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) |
| **NEW-25** | `Search_Funds` matches `fund_id` **on solovis only**; ALB ids are not matched | Medium | **Corrected** — mechanism was misstated |

---

## 8. Verdict

**PASS WITH FINDINGS**, matching cycle 1 — and matching it for the wrong reason. The two criteria that failed then fail now, identically, on a build that has moved 0.9.5 → 0.9.7. Not one of this story's findings has been remediated, and two of them still have no ticket at all.

The search layer's core behaviour remains genuinely good: exact resolution is correct and stable, the ambiguous candidate set is byte-identical to two weeks ago, empty input is rejected rather than treated as "no filter", and a missing fund produces an explicit error rather than a silent empty success — the exact failure mode that [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) records one layer down.

What is not good is everything around the edges: type inconsistency inside a single response, garbage matching returned as success, and a benchmark resolver that returns the wrong identifier whenever a caller bounds the result set.

### Recommended next steps

1. **File the special-character behaviour.** It has survived two cycles unticketed purely because of an ID collision.
2. **Raise NEW-22 / NEW-22-EXT to a ticket** — relevance-before-limit on `search_crbm_index`. It chains with [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) into silently wrong benchmark data.
3. **Correct NEW-25 in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100)** before the two-client confirmation runs, and have it cover a solovis id *and* an ALB id.
4. **Revisit the O6 deferral** given the same-response inconsistency.

---

## 9. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1072 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1072 1st Test Result.md` · `logs/KS-1072_special_chars.txt` |
| Catalog baseline | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1072 (read-only) |

**Redaction:** no credentials or personal data. All calls read-only.

---

# Part 3 — Cursor half (raw evidence)

# KS-1072 Cursor Result — Fund search and resolution across the five search tools (2nd test)

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:20–17:21 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **PASS WITH FINDINGS** — core search fixtures stable; O6 / SPECIAL-CHARS / NEW-22 still open

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Exact → fund **500** / solovis | **P** | `Search_Funds`, `search_funds`, `search_all_funds` |
| Ambiguous `"Citadel Investment"` | **P** | Same **4 ALB** candidates, same order as cycle 1 / Claude 2nd |
| O5 `search_funds` ≡ `Search_Funds` | **P** | Identical payload on fund-500 fixture |
| O6 `fund_id` type | **F** | String in slim tools; **number** for ALB in `search_all_funds` / `search_albourne_funds` |
| Special chars `!@#$%` | **F** | `success`, **count 320**, ~40,565 bytes |
| `search_crbm_index` under limit | **F** | NEW-22 + single-name starvation |
| Non-existent / empty input | **P** | Explicit errors, no full dump |

**Overall:** **Pass with findings** — matches Claude 2nd-cycle verdict; nothing remediated since cycle 1 on this story’s open defects.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime **723,350 s** ≈ 8.4 days |
| Fixture | Exact: `Citadel Kensington Global Strategies` → **500** / solovis |
| Prior | Cycle 1 Cursor (`KS-1072 1st Test Result.md`); Claude 2nd (`KS-1072 2nd Test Result.md`) |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd Cursor** | Basis |
|---|---|---|---|---|
| AC1 | Exact name → fund `500`, source `solovis` | P | **P** | T1–T3 |
| AC2 | Ambiguous query returns full candidate set | P | **P** | T5–T7 — 986, 4874, 104766, 200055 |
| AC3 | Results consistent; divergence documented | P | **P** | ALB-only tool correctly errors on Solovis name |
| AC4 | `search_funds` ≡ `Search_Funds` (O5) | P | **P** | T1 ≡ T2 |
| AC5 | O6 — `fund_id` type compared | F | **F** | ALB ids numeric on all-funds / albourne |
| AC6 | Non-existent → explicit error | P | **P** | T8 |
| AC7 | Empty input does not dump full set | P | **P** | T9 |
| AC8 | Special characters handled without junk success | F | **F** | T10 — 320 funds |
| AC9 | Solovis reachable via search | P | **P** | Fund 500 on three general tools |
| AC10 | `search_crbm_index` resolves name → id | P* | **F*** | Works unbounded; **fails under limit** (T11–T12) |

\*Cycle 1 passed AC10 at default limit; under any practical `limit` the tool starves the intended index.

**Story verdict: PASS WITH FINDINGS**

---

## Tests executed

| Test ID | Input | Expected | Actual | Result |
|---|---|---|---|---|
| T1 | `Search_Funds("Citadel Kensington Global Strategies")` | fund **500**, solovis, string id | `count 1`, `fund_id "500"`, solovis | **P** |
| T2 | `search_funds(` same `)` | Identical to T1 (O5) | Byte-identical funds array | **P** |
| T3 | `search_all_funds(` same `)` | fund 500 solovis | `total_matches 1`, `fund_id "500"` (string), manager Citadel Advisors LLC | **P** |
| T4 | `search_albourne_funds(` same `)` | Explicit miss (Solovis-only) | `error`: No Albourne funds found… | **P** |
| T5 | `Search_Funds("Citadel Investment")` | 4 ALB candidates | `986`,`4874`,`104766`,`200055` — all string, ALB | **P** |
| T6 | `search_all_funds("Citadel Investment")` | Same 4; type check | Same 4; **`fund_id` as numbers** | **F** (O6) |
| T7 | `search_albourne_funds("Citadel Investment")` | Same 4 ALB | Same 4, numeric ids + manager_id | **P** (content) |
| T8 | `Search_Funds("99999999")` | Explicit error | `No funds found matching '99999999'…` | **P** |
| T9 | `Search_Funds("")` | Reject, no dump | `search_text is required.` | **P** |
| T10 | `Search_Funds("!@#$%")` | No junk success / bounded | `success`, **count: 320**, **40,565 bytes** | **F** |
| T11 | `search_crbm_index("S&P 500", limit=5)` | Prefer S&P 500 index | 5 **sector sub-indices** only | **F** |
| T12 | `search_crbm_index(["S&P 500","MSCI World"], limit=4)` | Mix both phrases | **4 MSCI World, 0 S&P 500** | **F** (NEW-22) |
| T13 | `Search_Funds("500")` | Document id-match behaviour | `count 161` incl. solovis `500`,`5007`,`5009` | see NEW-25 |
| T14 | `Search_Funds("5009")` | — | Exactly `5009` / DE Short Account | NEW-25 |
| T15 | `Search_Funds("104766")` | — | `No funds found` though ALB 104766 exists | NEW-25 |

---

## O6 — type follows source index

| Call | Row source | `fund_id` |
|---|---|---|
| `search_all_funds` exact Kensington | solovis | `"500"` **string** |
| `search_all_funds` Citadel Investment | ALB | `986` **number** |
| `Search_Funds` / `search_funds` | either | always **string** |

Confirms Claude’s sharpened reading: type is index-driven, not tool-driven. A multi-source hit set on `search_all_funds` can mix types in one response.

---

## Findings vs first cycle

| ID | Finding | Severity | vs 1st cycle |
|---|---|---|---|
| **O6** | `fund_id` type inconsistent (source-driven) | Medium | **Reproduced** — unchanged |
| **SPECIAL-CHARS** | `!@#$%` → success + 320 irrelevant funds | Medium | **Unchanged** |
| **NEW-22** | Multi-name CRBM starves one phrase under limit | **High** | **Confirmed on Cursor 0.9.7** |
| **NEW-22-EXT** | Single `"S&P 500"` @ limit=5 → sector indices only | **High** | Confirmed (matches Claude 2nd) |
| **NEW-25** | `Search_Funds` matches solovis `fund_id`; ALB ids not matched | Medium | Confirmed correction |

---

## Recommendation

- File SPECIAL-CHARS if still unticketed; raise NEW-22 / NEW-22-EXT (relevance-before-limit).  
- Revisit O6 deferral given same-response type mix risk.  
- Correct NEW-25 scope before two-client confirmation ([KS-1100](https://gendvn.atlassian.net/browse/KS-1100)).  
- No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path / note |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1072 2nd Test Result.md` |
| Special-chars payload | agent-tools spool **40,565 bytes**, `count: 320` |
| Claude peer | `KS-1072 2nd Test Result.md` — Cursor agrees on all headline defects |
| 1st cycle | `KS-1072 1st Test Result.md` / Consolidated |

**Redaction:** no credentials. All calls read-only.
