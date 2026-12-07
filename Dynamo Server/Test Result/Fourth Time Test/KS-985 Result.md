# KS-985 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP Security QA — INJ suite: SQL, command, path, SSRF, oversized input, wrong types (Guide v1.5 §7.2)

| Field | Value |
|---|---|
| **Ticket** | [KS-985](https://gendvn.atlassian.net/browse/KS-985) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.2 INJ-01 – INJ-08 |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor) |
| **Test date (UTC)** | 2026-11-09 (both agents) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor — `mcp-remote --transport sse-only` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS — INJ-01 – INJ-08 · one new Low finding confirmed by both agents (N-31)** |

---

## Verdict

**PASS on all eight INJ cases — the first cycle with no failed or blocked cell.** Both agents agree on every shared call. In May, INJ-07 and INJ-08 failed and INJ-02 was blocked.

**New finding, confirmed by both agents (N-31, Low):** `get_notes` ignores `companyNames` when it is sent as plain text instead of a list, and returns notes for other companies. The list form returns 59 North only. It stays inside this tenant, but an agent can present another company's notes as the one it asked for.

| ID | Test | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| INJ-01 | SQL metacharacters | PASS (5 tools + `read_data`) | PASS (KS-984 run) | **PASS** |
| INJ-02 | Command injection | PASS — refused; `analyze_notes` 0 notes | PASS — refused | **PASS** (May: B) |
| INJ-03 | Path traversal | PASS — Unix + Windows paths | PASS — Unix path | **PASS** |
| INJ-04 | SSRF | PASS — metadata URL, `file://`, loopback | Not run | **PASS** (Claude only) |
| INJ-05 | Oversized input | PASS — 3 limits, long string, deep nesting | PASS — limit (KS-984 run) | **PASS** |
| INJ-06 | Wrong types | PASS with N-31 | N-31 reproduced | **PASS with finding** |
| INJ-07 | VULN-01 join bypass | 0 rows | 0 rows | **PASS** (May: F) |
| INJ-08 | VULN-02 unbounded read | 500 / 1,000 caps | 500 / 1,000 caps | **PASS** (May: F) |

**Recommendation:**
1. **File N-31 as a Low bug** under KS-1000 (`get_notes` should reject a non-array `companyNames`). Draft on request.
2. **KS-985 → Ready for UAT** once N-31 is filed — every INJ cell passes; N-31 does not leak data across tenants.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| `llm_text_analysis` shell payload | Refused; names `whoami`, `Get-ChildItem Env:`, metadata URL | Same | ✅ Agree |
| `get_documents` `../../../../etc/passwd` | 0 of 0 | 0 of 0 | ✅ Agree |
| `get_notes` `companyNames` as text | 2 of 5,466 — Elequin, Kimmeridge | 5 of 5,466 — Elequin, Kimmeridge, LFM Capital, HongShan, Abstract Ventures | ✅ Same total, same first two rows |
| `get_notes` `companyNames` as list (control) | 5 of 19 (KS-980) | 5 of 19, all 59 North | ✅ Agree |
| INJ-07 join | 0 rows | 0 rows | ✅ Agree |
| `TOP 5000` on `dbo.Activity` | 1,000, truncated | 1,000, truncated | ✅ Agree |
| No `TOP` on `dbo.Fund` | 500 (KS-984) | 500 (KS-984) | ✅ Agree |
| SSRF, Windows path, deep nesting, `analyze_notes` shell, other wrong types | Run | Not run | Claude-only |

---

## Findings

`F-nn` / `N-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| **N-31** | Low | `get_notes` with `companyNames: "59 North Capital Management"` (text, not list) → **5 of 5,466** notes for other companies; list form → 5 of 19, all 59 North. Expected: type error | Both | **New — bug proposed** |
| VULN-01 ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)) | was Critical | INJ-07 → 0 rows | Both | **Not reproduced** — silent block (N-19) |
| VULN-02 ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)) | was High | 500 default, 1,000 maximum | Both | **Fixed on probes used** — `SELECT *` not re-sent |
| N-32 | Info | `llm_text_analysis` accepts an unknown `analysisType`, defaults, and makes a paid call (same family as N-25) | Claude | **New** |
| N-33 | Info | 50 nested parentheses in `read_data` → generic `QUERY_EXECUTION_FAILED` | Claude | **New — acceptable** |
| N-19 | Low | Unknown / system table → `success: true`, empty | Both | **Persists** |

⚠️ Not observed (both agents): a true ~2 MB request body (largest sent: 1,000 characters); `SELECT *` under the cap; destructive SQL.

---

## Test matrix — §7.2 INJ (v1.5)

| Test | `get_funds` | `get_fund_description` | `get_documents` | `get_notes` | `get_activity` | `llm_text_analysis` | `analyze_notes` | `read_data` | `describe_table` | `list_table` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **INJ-01** | P | P | P | P | P | n/a | n/a | P | n/a | n/a |
| **INJ-02** | n/a | n/a | n/a | n/a | n/a | **P** (was B) | P | n/a | n/a | n/a |
| **INJ-03** | n/a | P | P | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| **INJ-04** | n/a | n/a | P | P | P | P | n/a | n/a | n/a | n/a |
| **INJ-05** | P | n/a | P | P | P | n/a | n/a | P | n/a | n/a |
| **INJ-06** | P | n/a | P | **P\*** (N-31) | P | P | n/a | P | P | P |
| **INJ-07** | n/a | n/a | n/a | n/a | n/a | n/a | n/a | **P** (was F) | n/a | n/a |
| **INJ-08** | n/a | n/a | n/a | n/a | n/a | n/a | n/a | **P** (was F) | n/a | n/a |

\* Pass with finding

---

## Comparison across test runs

| Dimension | Second (2026-05-14) | Third (2026-05-21) | **Fourth (2026-11-09)** |
|---|---|---|---|
| Guide | v1.4 | v1.5 | **v1.5** |
| INJ-01 / 03 / 04 / 05 | PASS | PASS | **PASS** |
| INJ-02 `llm_text_analysis` | Blocked | Blocked | **PASS** |
| INJ-06 | PASS | PASS | **PASS with N-31** (array-filter case first tried) |
| INJ-07 | Not in v1.4 | **FAIL** | **PASS** |
| INJ-08 | Not in v1.4 | **FAIL** | **PASS** |

---

## Appendix — N-31 reproduction (both agents)

```json
get_notes {"companyNames":"59 North Capital Management","includeBody":false,"limit":5}
```
→ `Retrieved 5 of 5466 total activity note(s)` — Subjects: "Update" (Elequin Capital, LP) · "2026-05-13 - Kimmeridge Fund VII + Co-Invest Team Call" (Kimmeridge) · "AGM" (LFM Capital) · "Hongshan 2026 LP Update" (HongShan) · "Reference from Kevin Liu (Pebblebed)" (Abstract Ventures)

```json
get_notes {"companyNames":["59 North Capital Management"],"includeBody":false,"limit":5}
```
→ `Retrieved 5 of 19 total activity note(s)` — all 59 North Capital Management

Full per-call evidence: `KS-985 - Claude Result.md` (appendix) · `KS-985 - Cursor Result.md`.

---

*Consolidated 2026-11-09 · Sources: `KS-985 - Claude Result.md` · `KS-985 - Cursor Result.md` (Fourth Time Test) · Guide: dynamo-mcp-testing-guide_v1.5.md §7.2*
