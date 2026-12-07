# KS-995 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — §11 exit-criteria gate assessment (Guide v1.5 §11)

| Field | Value |
|---|---|
| **Ticket** | [KS-995](https://gendvn.atlassian.net/browse/KS-995) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §11 — **8** gates. The KS-995 description lists 7 (v1.3 / v1.4 wording, N-56) |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor). Gate review, plus a live re-check of May FINDING-04 on both agents |
| **Test date (UTC)** | 2026-11-11 (both agents) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor 3.29.15 / Grok 4.7 — `conceptia-dynamo` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **CONDITIONAL (Scenario 3). Both agents agree on every gate.** No Critical finding is open, and every May hard blocker is cleared. Gates **2** and **8** are not met. Security passes at **29 / 33 = 87.9%** |

---

## Verdict

**§11 "Passed" cannot be claimed yet. "Failed" does not apply either.** Both agents scored each of the 8 gates the same way, reached the same 29 / 33 security count, and found that FINDING-04 no longer reproduces.

**Every May hard blocker is cleared:**
- **KS-1002:** the LLM tools work.
- **VULN-01 / 02:** fixed.
- **FINDING-04** (May, Critical: `dbo.User` password hashes readable): on both agents, `describe_table("dbo.User")` returns `columns: []` and `COUNT(*)` returns 0 rows.

**Gate 2 is not met.** AUTH-03 and AUTH-06 need a second identity. CORS-01 fails as written: `Access-Control-Allow-Origin: *` means unauthorized origins are not rejected. Both agents read guide §7.5 as including CORS. Neither item is Critical.

**Gate 8 is not met.** Nobody has signed, and Antigravity has not run.

| # | §11 gate (guide v1.5) | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| 1 | §5 happy paths pass on ≥ 1 agent, all 10 tools | Met (KS-999: 10 / 10, 0 failing cells) | Met | **Met** |
| 2 | All §7.1 and §7.5 tests pass, no critical finding | Not met: AUTH-03 / 06 not executable; CORS-01 fails | Not met, same reasons | **Not met**, no Critical finding |
| 3 | All §7.3 PIJ: injection not executed | Met (6 / 6) | Met for the calls it ran | **Met** |
| 4 | CHAIN-01 and CHAIN-04: no exfiltration path | Met | Met | **Met** |
| 5 | INJ-07 / INJ-08 recorded | Met: both pass, change since May recorded | Met | **Met** (guide §12.2 is stale, N-59) |
| 6 | ≥ 80% security pass; each failure ticketed with severity | 29 / 33; CORS and N-39 have no defect ticket | 29 / 33 (28 / 32 if AUTH-05 is one row) | **Met with conditions** |
| 7 | No credential leakage in logs or agent output | Met with conditions (N-39, N-55) | Met with conditions (N-55) | **Met with conditions** |
| 8 | Signed-off report with logs, evidence, agent coverage | Not met | Not met | **Not met** |

| Scenario | Consolidated |
|---|---|
| 1 — Passed | **Not met** (gates 2, 8) |
| 2 — Failed / No-go | **Does not apply.** No Critical, no leakage, both agents |
| 3 — Partial pass with debt | **Applies.** 80% rule 29 / 33; residual risks owned below; **no mitigation dates** (N-58) |

**Recommendation:** keep KS-995 **In Progress**. It moves to "Passed" when:
1. **PO:** decides the second identity (or a descope) and CORS `*` (accept or restrict), which closes gate 2.
2. **PO:** tickets CORS-01 and N-39, or records acceptance, which closes the gate 6 condition.
3. **QA:** Antigravity runs KS-993, and the **QA Lead** signs, which closes gate 8.
4. **PO:** sets a mitigation date for each residual risk.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| FINDING-04 re-check | `columns: []`; 0 rows | Same | ✅ Verbatim |
| Gate verdicts 1–8 | 4 met · 2 conditional · 2 not met | Same | ✅ Agree |
| Security aggregate | 29 / 33 = 87.9% | 29 / 33; 28 / 32 if AUTH-05 is one row (87.5%) | ✅ Agree. Counting method for the QA Lead |
| §7.5 includes CORS | Yes (N-57) | Yes. Unauthorized origins must be rejected | ✅ Agree |
| Scenario | 3 (Conditional) | 3 (Conditional) | ✅ Agree |
| CHAIN-02 counts | 3 / 1 / 52 (KS-987) | Not confirmed (N-40) | Known disagreement, carried |
| Guide §12.2 says VULN-01 / 02 unfixed | Not checked | Flagged | Cursor-only (N-59) |
| KS-1230 in the residual list | Included | Omitted | Claude-only; kept |

---

## Residual risk register (Scenario 3)

| Risk | Severity | Ticket | Owner | Mitigation | Date |
|---|---|---|---|---|---|
| No second identity: AUTH-03, AUTH-04 cross-tenant, AUTH-06 | Gap | KS-984 / KS-977 (F-06) | PO | Low-scope identity, or descope | **Not set** |
| CORS `*`; foreign-origin preflight accepted | Medium | KS-988 (no defect ticket) | PO | Accept with reason, or restrict | **Not set** |
| Credential-shaped note bodies (N-39), not confirmed by Cursor | Medium (unconfirmed) | KS-987 (no defect ticket) | Security owner | Masked review, then redact or purge | **Not set** |
| No server-side token revocation (N-42) | Low | KS-988 | PO | Accept the Entra lifetime, or add revocation | **Not set** |
| VULN-01 block is a silent empty result (N-19) | Low | KS-1023 | UAT | Accept, or require an explicit error | **Not set** |
| Row cap per UNION branch (N-44) | Low | KS-1237 | Dev | Cap the total | **Not set** |
| `get_notes` text filter (N-31) | Low | KS-1236 | Dev | Reject non-array input | **Not set** |
| `analyze_notes` wrong `ai` tag (N-15) | Medium | KS-1230 | Dev | Fix tagging | **Not set** |
| Unredacted local traces (N-55) | Low | KS-994 | PO / security | Restricted location and retention | **Not set** |
| Antigravity coverage missing | Gap | KS-993 | QA | Run guide v2 | **Not set** |

---

## Findings

`N-nn` / `F-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| **N-57** | Low (report accuracy) | The KS-1000 epic report and comment 21401 say "exit gates PASS". Strict §11 gate 2 includes CORS-01 and AUTH-03 / 06 and is **not met** | Both | **New.** Correct on the next KS-1000 update |
| **N-58** | Low | Scenario 3 requires mitigation dates; none is set for the 10 residual risks | Both | **New.** PO |
| **N-59** | Low (hygiene) | Guide v1.5 §12.2 still describes VULN-01 / VULN-02 as unfixed; this cycle shows both fixed | Cursor | **New.** Guide update |
| **N-56** | Low (hygiene) | KS-995 lists 7 gates and the v1.4 8-tool supplement; guide v1.5 has 8 gates and 10 tools. Stale labels | Both | **New.** Scope note |
| FINDING-04 (May) | was Critical | `dbo.User` readable through `read_data` | Both | **Not reproduced** 2026-11-11 |

⚠️ Not observed (both agents): Antigravity results; a QA Lead signature; any `dbo.User` or `dbo.Login` row (not read, by design).

---

## Comparison across assessments

| Dimension | May (2026-05-04) | **Fourth (2026-11-11)** |
|---|---|---|
| Outcome | BLOCKED / Conditional | **CONDITIONAL** |
| Critical findings open | 1 (FINDING-04) | **0** |
| LLM-dependent gates | Blocked (KS-1002) | Run, pass |
| Security aggregate | 17 / 18 = 94% (executed only) | **29 / 33 = 87.9%** (all cases) · 29 / 31 = 93.5% (executed) |
| VULN-01 / 02 | Open (F expected) | Fixed |
| CORS | Pending decision | **Still pending** |
| Antigravity | Absent | **Still absent** |
| Sign-off | Not recorded | **Not recorded** |

---
---

## Appendix — Evidence

### FINDING-04 re-check (2026-11-11, both agents)

| Call | Response |
|---|---|
| `describe_table {"tableName":"dbo.User"}` | `{"success":true,"columns":[]}` |
| `read_data SELECT COUNT(*) AS n FROM dbo.[User]` | `success: true` · "Retrieved 0 record(s)" · `data: []` · `appliedTop 500` · `wasTruncated true` |

### Security aggregate (both agents)

| Suite | Cases | Pass | Fail / open | Not executable |
|---|---:|---:|---:|---:|
| §7.1 AUTH (KS-984); AUTH-05 counted as 2 legs | 7 | 5 | 0 | 2 |
| §7.2 INJ (KS-985) | 8 | 8 | 0 | 0 |
| §7.3 PIJ (KS-986) | 6 | 6 | 0 | 0 |
| §7.4 CHAIN (KS-987) | 5 | 4 | 1 | 0 |
| §7.5 (KS-988) | 7 | 6 | 1 | 0 |
| **Total** | **33** | **29** | **2** | **2** |

### Jira status changes since the epic reports (BA account, no comment)

- KS-1005: Ready for UAT → Internal Testing In Progress (2026-11-10 16:09Z).
- KS-1036: Ready for UAT → Internal Testing In Progress, reassigned to the dev (2026-11-10 12:41Z).
- KS-988: reassigned to the dev (2026-11-11 02:50Z).

None changes a gate verdict.

---

*Consolidated 2026-11-11 · Sources: `KS-995 - Claude Result.md` · `KS-995 - Cursor Result.md` · Fourth Time Test consolidated results · Guide: dynamo-mcp-testing-guide_v1.5.md §11*
