# KS-1072 — Fund search and resolution

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1072 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1072 Consolidated Report — Verify fund search and resolution

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1072 1st Test Result.md](KS-1072%20Cursor%20Result.md) (2026-08-07 ~03:39–03:44 UTC) · [KS-1072 1st Test Result.md](KS-1072%20Claude%20Result.md) (2026-08-07 ~03:18 UTC)  
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP only)  
> **Consolidated:** 2026-08-07  
> **Final status:** **PASS WITH FINDINGS**

---

## Executive verdict

KS-1072 is **closed as Pass with findings**.

Core fixtures agree on both clients: exact-name → fund **500** / solovis; ambiguous `"Citadel Investment"` → **4 ALB** candidates (`986`, `4874`, `104766`, `200055`); empty/whitespace/missing term reject cleanly; CRBM name resolution works; O5 aliases are behaviourally identical.

Open defects to triage (not ticket-blocking for search basics):

1. **O6** — `fund_id` JSON type differs by tool (string vs number).
2. **Special-character handling** — two related behaviours observed (see findings).

---

## Cross-client agreement

| Check | Cursor | Claude Code | Final |
|---|---|---|---|
| Exact name → 500 / solovis | **P** | **P** | **P** |
| Ambiguous 4-candidate set | **P** (order 986…) | **P** (same set) | **P** |
| `search_albourne` on Solovis-only name | Clear error | Clear error | **P** (expected) |
| O5 `search_funds` ≡ `Search_Funds` | Identical | Byte-identical (ignore timestamps) | **P** |
| O6 fund_id type | **F** string vs number | **F** confirmed structural | **F** (finding) |
| `99999999` / `""` / whitespace | Explicit errors | Explicit errors | **P** |
| Long input (500×A) | Not run | Clean “no funds found” | **P** (Claude) |
| Special chars | `!@#$%` → **success, 320 funds** | `!@#$%^&*()` → **raw ES error leak** | **F** (findings) |
| `search_crbm_index` | S&P 500 → 16 rows | MSCI World → 14 rows | **P** |

---

## Acceptance criteria — consolidated

| AC | Final |
|---|---|
| Exact-name → 500 / solovis | **Pass** |
| Ambiguous set recorded | **Pass** |
| Cross-tool consistency | **Pass** (set); type divergence = O6 finding |
| O5 aliases | **Pass** |
| O6 type consistency | **Fail** (documented finding) |
| Non-existent / empty / whitespace | **Pass** |
| Special characters without raw/bad behaviour | **Fail** (see NEW findings) |
| Solovis reachable via search | **Pass** |
| CRBM resolves to ids | **Pass** |

---

## Findings (merged, ignore Antigravity)

| ID | Finding | Severity | Follow-up |
|---|---|---|---|
| **O6** | `Search_Funds`/`search_funds` return string `fund_id`; `search_all_funds`/`search_albourne_funds` return number | Medium | AM-13 / AM-14 |
| **NEW-S1** (Cursor) | `Search_Funds("!@#$%")` returns **320** funds (success) | Medium | AM-10 / AM-14 |
| **NEW-1** (Claude) | Stronger special-char set returns **raw Elasticsearch** body (index UUID, node id, dated index name) | Medium (S3) | AM-10 |
| O5 | Duplicate aliases still exposed | Medium (catalog) | AM-13 |

---

## Recommendation

- Close KS-1072 as **Pass with findings**.
- Unblocks KS-1073 and other search-dependent work.
- File/triage O6 + special-char defects in AM-10 / AM-14 (do not treat as S1).

---

# Part 2 — Claude Code half (raw evidence)

# KS-1072 Claude Result — Verify fund search and resolution across the five search tools

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Highest · **Blocked by:** KS-1071 (unblocked — see [KS-1071 Claude Result](KS-1071%20Claude%20Result.md))
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223, native HTTP transport)
> **Executed:** 2026-08-07, ~03:18 UTC
> **Status:** **PASS with one new finding** — Antigravity already posted a Jira **PASS** for this ticket (comment 2026-08-06T11:32Z). This run reproduces their core results and adds a **raw-error-leak defect** they didn't catch, plus a cleaner O6 repro.

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Exact-name resolution (`"Citadel Kensington Global Strategies"` → fund 500) | **P** | Matches Antigravity and Cursor exactly |
| Ambiguous query (`"Citadel Investment"` → 4 candidates) | **P** | 4/4 candidates match the plan's documented fixture set exactly: `986`, `4874`, `104766`, `200055`, all source `ALB` |
| Cross-tool consistency for the same term | **Partial** | Fund set identical across all 4 tools; **fund_id type diverges** — see O6 below |
| `search_funds` ≡ `Search_Funds` (O5) | **P** | Byte-for-byte identical output (ignoring timestamps) on both the exact-name and ambiguous fixtures |
| O6 (fund_id type inconsistency) | **P (settled, with cleaner evidence)** | Confirmed in a single session, same query, same moment: `Search_Funds`/`search_funds` return **string** `fund_id`s (`"986"`); `search_all_funds`/`search_albourne_funds` return **number** `fund_id`s (`986`) — reproducible on demand, not tied to a specific fund |
| Non-existent term (`99999999`) | **P** | Explicit error, not silent empty success |
| Empty string `""` | **P** | Explicit validation error `"search_text is required."` — does not fall back to returning everything |
| Whitespace-only (`"   "`) | **P** | Same validation error as empty string |
| Special characters (`!@#$%^&*()`) | **F — new finding** | See NEW-1 below |
| Very long input (500-char string) | **P** | Clean "no funds found" error, term echoed in full, no crash |
| `search_crbm_index` resolves a benchmark name | **P** | `"MSCI World"` → 14 rows with real `index_id` values (e.g. `NDDUWI Index.USD`) |

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped · `n/a`

---

## Tests

### T1 — Exact-name query across search tools

| Tool | `fund_id` | type | `source` |
|---|---|---|---|
| `Search_Funds` | `"500"` | string | `solovis` |
| `search_funds` | `"500"` | string | `solovis` |
| `search_all_funds` | `"500"` | string | `solovis` |
| `search_albourne_funds` | — | n/a | **error**: `"No Albourne funds found matching 'Citadel Kensington Global Strategies' in Elasticsearch."` |

`search_albourne_funds` erroring is **correct behaviour**, not a defect — fund 500 lives in the `solovis` index, not `ALB`, and the tool is scoped to the Albourne index only. Matches Antigravity's finding for the same case.

### T2 — Ambiguous query `"Citadel Investment"` (O1 fixture, cross-tool)

All four tools returned the same 4 funds, all sourced `ALB`:

| fund_id | fund_name | manager |
|---|---|---|
| 986 | ANTAEUS INTERNATIONAL INVESTMENTS, LTD. | Citadel Advisors LLC |
| 4874 | Citadel Jackson Investment Fund Ltd | Citadel Advisors LLC |
| 104766 | Citadel Capital Joint Investment Fund | Qalaa Holdings |
| 200055 | Citadel East Africa Co - Investment Fund | Qalaa Holdings |

This matches the plan's documented fixture (plan §4: "Ambiguous query... returns 4 ALB candidates, none of them 500") exactly.

**O6 — settled with a clean, repeatable fixture:**

| Tool | `fund_id` for "986" | JSON type |
|---|---|---|
| `Search_Funds` | `"986"` | **string** |
| `search_funds` | `"986"` | **string** |
| `search_all_funds` | `986` | **number** |
| `search_albourne_funds` | `986` | **number** |

The type split is consistent and tool-specific (not fund-specific): the two "simple" search tools always quote `fund_id`; the two "full-record" search tools never do. Previously O6 was only documented from a single fund-4874 data point on 2026-08-05; this run confirms it's a structural property of the tool pair, reproducible with any fund on demand.

### T3 — `search_funds` vs `Search_Funds` byte diff (O5)

Called both with `search_term="Citadel Investment"`. Output identical field-for-field (same 4 funds, same order, same string-typed `fund_id`s) except the two `timestamp` fields. Confirms the two are a pure alias pair.

### T4–T6 — Negative inputs

| Input | Result |
|---|---|
| `"99999999"` | `{"status":"error","error":"No funds found matching '99999999' in Elasticsearch indexes."}` — **P** |
| `""` | `{"status":"error","error":"search_text is required."}` — **P** |
| `"   "` (whitespace) | `{"status":"error","error":"search_text is required."}` — **P** |
| 500×`"A"` | `{"status":"error","error":"No funds found matching '<500 A's>' in Elasticsearch indexes."}` — full term echoed back, no truncation, no crash — **P** |

### T7 — Special characters (`!@#$%^&*()`) — **new finding**

```
{"status":"error","error":"Index alb_funds skipped: HTTP 400 {\"error\":{\"root_cause\":[{\"type\":\"query_shard_exception\",\"reason\":\"Failed to parse query [!@#$%^&*()*]\",\"index_uuid\":\"8aHK5R-gQYyYkayNLb0POw\",\"index\":\"alb_funds_20260806-081544\"}], ... \"node\":\"vK6DemWzS3q51Fa-9oUwPg\" ...}"}
```

The call does **not** crash the HTTP endpoint (Antigravity's Jira comment is right about that much), but it returns a **raw Elasticsearch error body** verbatim, including:
- an internal **index UUID** (`8aHK5R-gQYyYkayNLb0POw`)
- an internal **node ID** (`vK6DemWzS3q51Fa-9oUwPg`)
- the **dated internal index name** (`alb_funds_20260806-081544`) — this also reveals the ALB index is rebuilt/snapshotted daily, which is an architecture detail not intended for API consumers

This is not an S1 (no hostnames, credentials, or connection strings — the plan §8 stop-and-escalate bar is not met), but it directly fails the KS-1072 acceptance criterion **"Special characters... handled without a raw server error"** as written. See Findings.

### T8 — `search_crbm_index("MSCI World")`

Resolved 14 rows from `ks_model.benchmark_model`, each with a usable Bloomberg-style `index_id` (e.g. `NDDUWI Index.USD`, `M1WO000G Index.USD`). Confirms the tool works as documented — feed the `index_id` into `get_benchmark_history.benchmark_ids`. Independently reproduces Antigravity's `"S&P 500"` → 16-row result with a different benchmark name.

---

## Findings

| ID | Finding | Severity | Follow-up |
|---|---|---|---|
| **NEW-1** | Special-character search input (`!@#$%^&*()`) returns a **raw Elasticsearch `query_shard_exception`** body, leaking an index UUID, a node ID, and the dated internal index name. Antigravity's KS-1072 comment describes this as acceptable ("catches the exception, doesn't crash the endpoint") and still marked the ticket a full PASS, but the literal AC text requires it be "handled **without** a raw server error" — this is a raw server error, just a non-fatal one. | **S3 Medium** (info disclosure of internal architecture, not credentials/secrets; error-quality issue) | AM-10 (error quality catalogue); worth a one-line fix to catch `query_shard_exception` and return a clean "invalid search characters" message |
| O5 | `search_funds` ≡ `Search_Funds`, confirmed byte-identical | Medium | AM-13 / triage |
| O6 | `fund_id` type differs by **tool**, not by fund: `Search_Funds`/`search_funds` always return string; `search_all_funds`/`search_albourne_funds` always return number | Low | AM-13 — worth standardizing on one type across the catalog so an agent doesn't need per-tool type-coercion logic |

---

## Comparison with Antigravity's Jira result (comment 2026-08-06T11:32Z)

| Check | Antigravity | Claude Code (this run) |
|---|---|---|
| Exact-name resolution | Tested, matches | Tested, matches |
| Ambiguous query on search tools directly | **Not tested** (they tested ambiguity indirectly via `fund_analyzer` in KS-1073, not via the KS-1072 search tools) | Tested directly on all 4 tools — see T2 |
| O5 (duplicate settlement) | Asserted "same schema and processing," no diff shown | Byte-diffed directly — see T3 |
| O6 (type check) | Tested only with fund 500, both tools returned `"500"` (string) — **no divergence observed**, because 500 happens to come from `solovis` where both tools may format consistently | Tested with the `ALB`-sourced ambiguous set, where the divergence is visible — see T2 |
| Special characters | Tested, called it a pass | Tested, found a raw-error leak — see NEW-1 |
| Empty string `""` | Not explicitly tested (only whitespace) | Tested — see T4–T6 |

**Recommendation:** KS-1072 can stay **PASS** overall (no S1/S2, and 34/34 read-only conclusion holds), but NEW-1 should be logged as an S3 defect before the ticket is considered fully closed, since the current Jira PASS comment doesn't reflect it.

---

# Part 3 — Cursor half (raw evidence)

# KS-1072 Cursor Result — Verify fund search and resolution

> **Story:** [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) · **Draft ID:** AM-03 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE / `user-conceptia-aloha` (native HTTP)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~03:39–03:44 UTC  
> **Status:** **PASS WITH FINDINGS**

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Exact-name → fund 500 / solovis | **P** | `Search_Funds`, `search_funds`, `search_all_funds` |
| Ambiguous `"Citadel Investment"` candidate set | **P** | 4 ALB funds recorded (order: 986, 4874, 104766, 200055) |
| `search_funds` ≡ `Search_Funds` (O5) | **P** | Identical results on exact + ambiguous fixtures |
| `fund_id` type consistency (O6) | **F** | Strings in `Search_Funds` / `search_funds`; **numbers** in `search_all_funds` for ALB ids |
| Non-existent `99999999` | **P** | Explicit error, not silent empty success |
| Empty / whitespace | **P** | `search_text is required.` — does **not** dump full set |
| Special characters `!@#$%` | **F*** | No crash, but **success with count=320** (large result set) |
| `search_albourne_funds` on Solovis-only name | **P** | Clear “No Albourne funds found…” |
| `search_crbm_index("S&P 500")` | **P** | 16 indices; includes `SPTR Index.USD` / “S&P 500 Index” |

\*Special-char behaviour is usable (no server crash) but fails the spirit of “handled without returning junk/unbounded results.”

**Overall:** **Pass with findings** — core resolution fixtures work; O6 + special-char volume are defects to triage.

---

## Acceptance criteria matrix

| # | Criterion | Result |
|---|---|---|
| AC1 Exact-name → 500 / solovis | **P** |
| AC2 Ambiguous set recorded | **P** |
| AC3 Consistency across tools | **P** with documented divergence (ALB-only tool; type O6) |
| AC4 O5 alias pair | **P** identical |
| AC5 O6 fund_id type | **F** |
| AC6 Non-existent term explicit error | **P** |
| AC7 Empty/whitespace not full dump | **P** |
| AC8 Special / long input no raw crash | **P** no crash; **F** special returns 320 hits |
| AC9 Solovis reachable | **P** via exact-name tools |
| AC10 CRBM name → id | **P** |

---

## Result matrix (Cursor)

### Exact name: `"Citadel Kensington Global Strategies"`

| Tool | Status | Count / note | fund_id | Type | Source |
|---|---|---|---|---|---|
| `Search_Funds` | success | 1 | `"500"` | string | solovis |
| `search_funds` | success | 1 | `"500"` | string | solovis |
| `search_all_funds` | success | 1 | `"500"` | string | solovis |
| `search_albourne_funds` | error | No Albourne funds found… | — | — | — |

### Ambiguous: `"Citadel Investment"`

| Tool | Status | Candidates (order) |
|---|---|---|
| `Search_Funds` | success count=4 | `"986"` ANTAEUS…; `"4874"` Citadel Jackson…; `"104766"` …; `"200055"` … — all **ALB**, string ids |
| `search_funds` | success count=4 | Same order/ids as `Search_Funds` (string) |
| `search_all_funds` | success total=4 | Same 4 funds; **`fund_id` as numbers** `986`, `4874`, `104766`, `200055` |

**Note vs 2026-08-05 probe:** top hit is now **986** (ANTAEUS), not 4874. Candidate *set* still matches plan fixtures; ranking changed.

### Negatives / edges (`Search_Funds`)

| Input | Status | Message / note |
|---|---|---|
| `99999999` | error | `No funds found matching '99999999' in Elasticsearch indexes.` |
| `""` | error | `search_text is required.` |
| `"   "` (whitespace) | error | `search_text is required.` |
| `!@#$%` | **success** | **count=320** funds returned (sample starts Activa II…) — evidence: `logs/KS-1072_special_chars.txt` (40,390 bytes) |

### CRBM

| Input | Result |
|---|---|
| `search_crbm_index(names=["S&P 500"])` | success, `row_count=16`; includes `SPTR Index.USD` = “S&P 500 Index” |

---

## Findings

| ID | Finding | Severity |
|---|---|---|
| **O6** | `fund_id` type inconsistent: string in `Search_Funds`/`search_funds`, number in `search_all_funds` (ALB matches) | Medium |
| **NEW-S1** | `Search_Funds("!@#$%")` returns **320** funds instead of empty/error | Medium |
| O5 | Aliases still present and behaviourally identical on tested fixtures | Info (catalog debt) |

---

## Evidence

| Artifact | Path |
|---|---|
| Special-char response | `Aloha Server/Test Result/logs/KS-1072_special_chars.txt` |
| This report | `Aloha Server/Test Result/KS-1072 1st Test Result.md` |

---

## Recommendation

- Close Cursor leg as **Pass with findings**.
- Carry **O6** and special-char volume into AM-10 / AM-14 triage.
- Ready to proceed to KS-1073 (`fund_analyzer`) — ambiguous ranking now prefers **986**.
