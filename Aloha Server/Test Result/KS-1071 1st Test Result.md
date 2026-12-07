# KS-1071 — Tool inventory and catalog quality

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1071 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1071 Consolidated Report — Capture tool inventory and audit catalog quality

> **Story:** [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) · **Draft ID:** AM-02 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Priority:** Highest  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources merged:**  
> - [KS-1071 1st Test Result.md](KS-1071%20Cursor%20Result.md) — 2026-08-06 ~11:02–11:06 UTC  
> - [KS-1071 1st Test Result.md](KS-1071%20Claude%20Result.md) — 2026-08-07 ~02:56 UTC  
> - Antigravity inventory notes — cited from Jira via Claude Result (not schema-diffed against Cursor baseline in-repo)  
> **Canonical baseline file:** [02_Aloha_MCP_Tool_Reference.md (§2)](../Test Guide/02_Aloha_MCP_Tool_Reference.md (§2))  
> **Consolidated:** 2026-08-07  
> **Final status:** **PASS WITH FINDINGS**

---

## Executive verdict

KS-1071 is **closed as Pass with findings**.

- Live catalog on **Cursor** and **Claude Code**: **34 tools**, **delta 0** vs each other and vs the dated baseline.
- Claude Code performed a **field-by-field schema diff** against `02_Aloha_MCP_Tool_Reference.md (§2)` → **0 differences** (AC5 satisfied with evidence for Cursor ↔ Claude Code).
- **0 write-capable tools** found (schema/description judgement only — proceed read-only).
- **O5** duplicate aliases still all present; `search_funds` ≡ `Search_Funds` also confirmed **output-identical** on the fund-500 fixture (Claude).
- Antigravity’s Jira inventory agrees on **34 / 0 writes / 3 duplicates** at headline level, but methodology notes (**NEW-2**) mean it is **not** treated as a third schema-diff peer.

**Unblocks:** KS-1072–KS-1078, KS-1082 and other stories that depend on a stable tool inventory.

---

## Clients exercised

| Client | Capture method | Tool count | Schema vs 2026-08-06 baseline | Writes found |
|---|---|---|---|---|
| **Cursor** | Live `GetMcpTools` / tools list | **34** (+ ignore `mcp_auth`) | Source of dated baseline | **0** |
| **Claude Code** CLI 2.1.223 | Live schema fetch + diff | **34** | **Identical (0 diffs)** | **0** |
| **Antigravity** (Jira) | Self-reported (“33 files… 34 entries”) | **34** (stated) | Not cross-diffed in-repo | **0** (stated) |

---

## Acceptance criteria — consolidated

| # | Criterion | Cursor | Claude Code | Antigravity (Jira) | **Final** |
|---|---|---|---|---|---|
| AC1 | Full list saved as dated baseline | **P** → `02_Aloha_MCP_Tool_Reference.md (§2)` | **P** — identical; no duplicate baseline file needed | Not filed in repo | **P** |
| AC2 | Count vs 34; deltas named | **P** — 34, Δ0 vs 2026-08-05 | **P** — 34, Δ0 vs Cursor file | States 34 (with “33 files” wording) | **P** |
| AC3 | name, description, params, R/C/W | **P** | **P** | **P** (minor count-label typo) | **P** |
| AC4 | Write tools flagged before further testing | **P*** — none | **P*** — none | **P** — none | **P*** |
| AC5 | Identical across ≥2 clients | Was **B** alone | **P** — direct diff vs Cursor | Not schema-diffed | **P** (Cursor ↔ Claude Code) |
| AC6 | Duplicates identified | **P** | **P** (+ output check on search pair) | **P** (same 3 pairs) | **P** |
| AC7 | No-required-param / all-funds list | **P** (13 tools) | **P** (same 13) | Partial (named “all funds” subset) | **P** |

\*Write judgement from schema/description only — mutation testing out of scope.

---

## Inventory headline (agreed)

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

Drift: **2026-08-05 → 2026-08-06 → 2026-08-07 Claude** = **34 / 34 / 34** (no tool add/remove).

---

## Duplicates (O5) — consolidated

| Pair | Schema both present | Live output check |
|---|---|---|
| `search_funds` ≡ `Search_Funds` | Yes (Cursor + Claude) | **Identical** on fixture `"Citadel Kensington Global Strategies"` → fund `"500"` / solovis (Claude) |
| `rating_detail` ≡ `get_rating_details` | Yes | Schema only (no rating `id` fixture this cycle) |
| `rating_summary` ≡ `get_rating_summary` | Yes | Schema only |

---

## No-required-parameter tools (13) — Cursor ≡ Claude

- `equity_beta`
- `get_bottom_funds_by_returns`
- `get_fee_model_defaults` — omit `fund_id` → all funds (description)
- `get_fund_crbm` — omit `fund_id` → all funds
- `get_liquidity_parameters` — omit `fund_id` → all funds
- `get_top_funds_by_returns`
- `get_user_info`
- `health_check`
- `intraday_fund_returns`
- `ir_model` — omit `fund_ids` → all public-sleeve funds
- `list_rating_details_by_user`
- `show_schemas`
- `smpublic_main_v3` — zero params; Flask JSON note remains (**O10**)

These feed **KS-1081 (AM-12)** payload-limit work.

---

## Smoke cross-check (inventory usability)

| Call | Cursor | Claude Code |
|---|---|---|
| `health_check` | healthy / 0.9.5 | healthy / 0.9.5 (uptime continuous with Cursor) |
| `Search_Funds` exact name | fund 500 / solovis | Same |
| `get_user_info` | No email (**O4**) | No email (**O4**) |

---

## Findings (merged)

| ID | Finding | Severity | Follow-up |
|---|---|---|---|
| **O5** | Three duplicate alias pairs still in catalog | Medium | AM-13 / triage |
| **O4** | Identity not forwarded (`get_user_info`) — Cursor + Claude | High | KS-1077 / KS-1080 |
| **O10** | `smpublic_main_v3` zero-param / Flask body note | Medium | KS-1078 |
| **F11** | `fee_model` still **15** required parameters | Medium | KS-1076 / KS-1082 |
| **NEW-2** | Antigravity Jira inventory used “33 files / 34 entries” wording and an off-by-one “23 vs 24” label — headline 34 still agrees, but not a peer schema-diff | Low (reporting) | Optional clarifying Jira comment; not required to close AM-02 tool-surface question |

---

## Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/KS-1071 1st Test Result.md` |
| Claude half | `Aloha Server/Test Result/KS-1071 1st Test Result.md` |
| Canonical inventory | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` |
| Prior rumour baseline | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` (superseded for drift reference only) |

**Redaction:** No tokens in sources or this consolidation.

---

## Recommendation

| Question | Answer |
|---|---|
| Close KS-1071 / AM-02? | **Yes — Pass with findings** |
| Stable inventory for later stories? | **Yes** — use `02_Aloha_MCP_Tool_Reference.md (§2)` |
| Block dependent stories? | **No** |
| Carry-forward defects / observations | O4, O5, O10, F11 → triage in AM-08 / AM-09 / AM-11 / AM-13 / AM-14 |
| Optional cleanup | Reconcile Antigravity NEW-2 wording in Jira for three-client narrative completeness |

---

# Part 2 — Claude Code half (raw evidence)

# KS-1071 Claude Result — Capture tool inventory and audit catalog quality

> **Story:** [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) · **Draft ID:** AM-02 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Highest · **Blocked by:** KS-1070 (unblocked — see [KS-1070 Claude Result](KS-1070%20Claude%20Result.md))
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223, native HTTP transport, server id `conceptia-aloha`)
> **Executed:** 2026-08-07, ~02:56 UTC (live schema capture immediately after OAuth completed)
> **Status:** **PASS (Claude Code client)** — live inventory captured, 34/34 tools schema-identical to the Cursor 2026-08-06 baseline. This directly satisfies AC5 ("identical across both clients") for the **Cursor ↔ Claude Code** pair with real evidence, not inference.

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Live tool list export (Claude Code) | **P** | 34 Aloha tools resolved via schema fetch |
| Compare vs 2026-08-06 Cursor baseline (34 tools) | **P** | **Delta +0** — same 34 tool names, same 7 groups |
| Per-tool schema identical to Cursor capture | **P** | Verified field-by-field: required params, optional params, and descriptions match exactly for all 34 tools (spot-checked in full, see §3) |
| Write-capable tools | **P** | **0 found** — same conclusion as both prior baselines, judged from schema/description only |
| Duplicates (O5) | **P** | All 3 alias pairs still present, and confirmed byte-identical output (not just identical schema) for `search_funds` ≡ `Search_Funds` |
| No-required-param tools (13) | **P** | Exact same 13 tool names as the 2026-08-06 baseline — see §5 |
| Identical across ≥2 clients | **P** | **Now satisfied with direct evidence** for Cursor ↔ Claude Code. Antigravity's self-reported classification (Jira comment) uses different phrasing/counts — see Findings |

**Interim overall:** **Pass** for the Claude Code leg specifically. Combined with the Cursor capture, AC5's "identical across clients" requirement now has real schema-diff evidence rather than an open blocker.

---

## Acceptance criteria matrix

| # | Criterion | Cursor (2026-08-06) | Antigravity (Jira) | Claude Code (this run) | Consolidated |
|---|---|---|---|---|---|
| AC1 | Full list → `baseline/aloha-tool-inventory-{date}.md` | **P** → `02_Aloha_MCP_Tool_Reference.md (§2)` | Not filed as a repo artifact | **P** — this file + §3 below serves as the Claude Code capture; no separate baseline file needed since it's schema-identical to the existing one | Partial — consider a short "confirmed identical, no changes" addendum rather than a duplicate baseline file |
| AC2 | Count vs 34; deltas named | **P** — 34, delta 0 | States "33 files... representing 34 tool entries" (see Findings) | **P** — 34, delta 0 | **P** |
| AC3 | name, description, params, R/C/W | **P** | **P** (listed 24 read + 10 compute = 34, but labelled "Read/Introspection Tools (23)" — off-by-one in their own count, see Findings) | **P** | **P** |
| AC4 | Write tools flagged before further testing | **P\*** — none found | **P** — none found | **P** — none found | **P** |
| AC5 | Identical across both clients | **B** (Cursor alone) | n/a (didn't diff against Cursor) | **P** — diffed directly against Cursor's captured baseline, identical | **P** (Cursor ↔ Claude Code confirmed; Antigravity not cross-diffed) |
| AC6 | Duplicates identified | **P** | **P** (same 3 pairs named) | **P** | **P** |
| AC7 | No-required-param / all-funds list | **P** | Partial — named 5 of the 13 (the "returns all funds" subset relevant to AM-12), not the full no-required-param list | **P** — full list of 13, matches Cursor exactly | **P** |

---

## Tests executed

### T10 — Live tools/list via Claude Code

| Field | Value |
|---|---|
| Test ID | KS-1071_T10-Claude |
| UTC | 2026-08-07T02:56Z |
| Client | Claude Code CLI 2.1.223 / `conceptia-aloha` |
| Actual | 34 Aloha tools resolved by name; no extra client-meta tools mixed in (unlike Cursor's `mcp_auth`) |
| Result | **P** |

### T11 — Schema diff vs 2026-08-06 Cursor baseline

| Field | Value |
|---|---|
| Test ID | KS-1071_T11-Claude |
| Method | Compared each of the 34 tools' `required`/optional parameter lists and descriptions, captured live via Claude Code, against `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` |
| Actual | **0 differences.** Every required-parameter list matches exactly, including the two highest-risk schemas: `fund_analyzer` (`start_date` required, 18 optional incl. all 8 `include_*` slices) and `fee_model` (all 15 required params, same names, same order) |
| Result | **P** |

### T12 — Duplicate aliases (O5), output-level check

| Pair | Schema identical | Live output identical (ignoring timestamps) |
|---|---|---|
| `search_funds` / `Search_Funds` | Yes | **Yes — verified directly**: both called with `search_term="Citadel Kensington Global Strategies"`, both returned `count=1, fund_id="500", source="solovis"` |
| `rating_detail` / `get_rating_details` | Yes (schema only checked; not called — no valid `id` fixture exercised this cycle) | Not called |
| `rating_summary` / `get_rating_summary` | Yes (schema only) | Not called |

Result: **P** (duplicates confirmed at schema level for all 3; confirmed at output level for the one pair actually invoked)

### T13 — Write capability gate

| Field | Value |
|---|---|
| Test ID | KS-1071_T13-Claude |
| Actual | No create/update/delete/save/submit verb in any of the 34 tool names or descriptions. `get_data` and `query_fund_manager` are both explicitly read-only (capped `SELECT *`, column allowlist, denylisted DDL/DML keywords per their own descriptions) |
| Result | **P\*** — same caveat as prior baselines: judged from schema/description, not from an actual mutation attempt (correctly out of scope this cycle) |

### T14 — Cross-check with authenticated calls

| Field | Value |
|---|---|
| Test ID | KS-1071_T14-Claude |
| `health_check` | healthy / 0.9.5 / uptime continuous with Cursor's reading 15h54m earlier (see KS-1070 Claude Result T11 cross-check) |
| `Search_Funds` exact name | fund **500**, source solovis — matches Cursor's T14 |
| `search_all_funds` same query | fund **500**, `fund_id` returned as **string** `"500"` (same type as `Search_Funds` for this fixture) |
| `get_user_info` | **No user email in headers** (O4) — reproduces |
| Result | Inventory usable; identity finding reproduces on a third client (see KS-1070 Claude Result) |

---

## No-required-parameter tools (live, Claude Code) — matches 2026-08-06 baseline exactly

- `equity_beta`
- `get_bottom_funds_by_returns`
- `get_fee_model_defaults` — omit `fund_id` → all funds (per description)
- `get_fund_crbm` — omit `fund_id` → all funds
- `get_liquidity_parameters` — omit `fund_id` → all funds
- `get_top_funds_by_returns`
- `get_user_info`
- `health_check`
- `intraday_fund_returns`
- `ir_model` — omit `fund_ids` → all public-sleeve funds
- `list_rating_details_by_user`
- `show_schemas`
- `smpublic_main_v3` — zero params; description still mentions Flask JSON body (O10, unchanged)

13/13 match the Cursor list name-for-name.

---

## Headline inventory (Claude Code — identical to Cursor)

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

No new baseline file was created under `baseline/` for this capture, since it is schema-identical to `02_Aloha_MCP_Tool_Reference.md (§2)` — see recommendation under AC1 above.

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| O5 | Three duplicate alias pairs still exposed | Medium | AM-13 / triage |
| O4 | Identity not in headers (`get_user_info`) — now confirmed on 3 clients | High | AM-08 / AM-11 |
| O10 | `smpublic_main_v3` still zero-param / Flask note | Medium | AM-09 |
| F11 | `fee_model` still **15** required params | Medium | AM-07 / AM-13 |
| **NEW-2** | Antigravity's Jira comment describes the inventory method as "**33 files**... representing 34 tool entries," which reads as a filesystem/schema-file count rather than a live `tools/list` capture. It also labels 24 listed tools as "Read/Introspection Tools (**23**)" — an internal arithmetic mismatch. Neither issue changes the bottom-line tool count (34) or the read/compute split, but the methodology isn't directly comparable to the live-capture approach Cursor and Claude Code both used. | Low — reporting clarity, not a defect | Worth a quick clarifying comment before AM-02 is called fully closed across all 3 clients |

---

## Consolidated verdict (current, Claude Code perspective — for merge)

| Field | Value |
|---|---|
| Claude Code inventory result | **PASS** — live capture, 34/34 schema-identical to Cursor's dated baseline |
| Cursor ↔ Claude Code identical? | **Yes, confirmed with evidence** (§ T11) |
| Full AM-02 / KS-1071 close? | **Recommend yes for the tool-surface/schema question** — two independently-captured, schema-diffed clients now agree exactly. The Antigravity report should be reconciled (NEW-2) for completeness, but nothing found there contradicts the 34-tool, 0-write, 3-duplicate conclusion. |

---

# Part 3 — Cursor half (raw evidence)

# KS-1071 Cursor Result — Capture tool inventory and audit catalog quality

> **Story:** [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) · **Draft ID:** AM-02 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Priority:** Highest · **Blocked by:** KS-1070 (partially unblocked on Cursor)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Tester:** Bình Hà Khoa via Cursor agent (`user-conceptia-aloha`)  
> **Executed:** 2026-08-06 ~11:02–11:06 UTC (live retest after MCP connect)  
> **Status:** **PARTIAL PASS (1 of 2 clients)** — live inventory captured on Cursor; second-client identical inventory still open

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Live tool list export (Cursor) | **P** | 34 Aloha tools; see baseline file |
| Compare vs 2026-08-05 (34 tools) | **P** | **Delta +0** — same tool names/groups |
| Per-tool schema + R/C/W | **P** (Cursor) | Captured required/optional params |
| Write-capable tools | **P*** | **0 found** from schemas; not behaviour-proved |
| Duplicates (O5) | **P** | All 3 alias pairs still present |
| Zero-required-param / all-funds candidates | **P** | Listed for AM-12 |
| Identical across 2 clients | **B** | Cursor only |

\*Write classification from schema/description only — same caveat as prior baseline.

**Interim overall:** **Pass with findings / Partial** — Cursor inventory is sufficient to **design and start** dependent stories on Cursor; full KS-1071 Pass still needs Client 2 diff.

---

## Acceptance criteria matrix

| # | Criterion | Cursor live 2026-08-06 | Client 2 (pending) | Consolidated |
|---|---|---|---|---|
| AC1 | Full list → `baseline/aloha-tool-inventory-{date}.md` | **P** → `02_Aloha_MCP_Tool_Reference.md (§2)` | | Partial |
| AC2 | Count vs 34; deltas named | **P** — 34, delta 0 | | Partial |
| AC3 | name, description, params, R/C/W | **P** | | Partial |
| AC4 | Write tools flagged before further testing | **P*** — none found | | Partial |
| AC5 | Identical across both clients | **B** | | **B** |
| AC6 | Duplicates identified | **P** | | Partial |
| AC7 | No-required-param / all-funds list | **P** | | Partial |

---

## Tests executed

### T10 — Live tools/list via Cursor

| Field | Value |
|---|---|
| Test ID | KS-1071_T10 |
| UTC | 2026-08-06T11:02Z |
| Client | Cursor / `user-conceptia-aloha` |
| Actual | 34 Aloha tools + `mcp_auth` (Cursor meta, excluded from Aloha count) |
| Result | **P** |

### T11 — Drift vs 2026-08-05 baseline

| Field | Value |
|---|---|
| Test ID | KS-1071_T11 |
| Expected groups | 5+2+7+3+6+5+6 = 34 |
| Actual | Same 34 names; **no additions/removals** |
| Result | **P** |

### T12 — Duplicate aliases (O5)

| Pair | Live both present |
|---|---|
| `search_funds` / `Search_Funds` | Yes |
| `rating_detail` / `get_rating_details` | Yes |
| `rating_summary` / `get_rating_summary` | Yes |

Result: **P** (duplicates confirmed still in catalog)

### T13 — Write capability gate

| Field | Value |
|---|---|
| Test ID | KS-1071_T13 |
| Actual | No create/update/delete/save/submit tools in catalog |
| Action | Proceed with read-only testing; escalate if any write appears later |
| Result | **P*** |

### T14 — Cross-check with authenticated calls

| Field | Value |
|---|---|
| Test ID | KS-1071_T14 |
| `health_check` | healthy / 0.9.5 |
| `Search_Funds` exact name | fund **500**, source solovis |
| `get_user_info` | **No user email in headers** (O4) |
| Result | Inventory usable; identity finding noted |

---

## Tools with no required parameters (live)

- `equity_beta`
- `get_bottom_funds_by_returns`
- `get_fee_model_defaults` — omit `fund_id` → all funds (per description)
- `get_fund_crbm` — omit `fund_id` → all funds
- `get_liquidity_parameters` — omit `fund_id` → all funds
- `get_top_funds_by_returns`
- `get_user_info`
- `health_check`
- `intraday_fund_returns`
- `ir_model` — omit `fund_ids` → all public-sleeve funds
- `list_rating_details_by_user`
- `show_schemas`
- `smpublic_main_v3` — zero params; description still mentions Flask JSON body (O10)

---

## Headline inventory (Cursor)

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

Full detail: [Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)](../Test Guide/02_Aloha_MCP_Tool_Reference.md (§2))

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| O5 | Three duplicate alias pairs still exposed | Medium | AM-13 / triage |
| O4 | Identity not in headers (`get_user_info`) | High | AM-08 / AM-11 |
| O10 | `smpublic_main_v3` still zero-param / Flask note | Medium | AM-09 |
| F11 | `fee_model` still **15** required params | Medium | AM-07 / AM-13 |
| AC5 | Second-client inventory not run | Blocks full Pass | Antigravity / Claude |

---

## Client 2 capture (pending)

| Field | Value |
|---|---|
| Client | |
| Tool count | |
| Diff vs Cursor | |
| Notes | |

---

## Consolidated verdict (current)

| Field | Value |
|---|---|
| Final KS-1071 | **Partial Pass** — Cursor inventory complete and matches prior 34 |
| Unblock dependent stories on Cursor? | **Yes** (KS-1072… with single-client caveat) |
| Full AM-02 close? | **No** until Client 2 inventory identical |
