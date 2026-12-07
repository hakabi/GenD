# KS-995 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — §11 exit-criteria gate assessment (Guide v1.5 §11)

| Field | Value |
|---|---|
| **Ticket** | [KS-995](https://gendvn.atlassian.net/browse/KS-995) — Story, Medium |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §11. v1.5 has **8** gates; the KS-995 description lists 7 (v1.3 / v1.4 wording, N-56) |
| **Test run** | Fourth Time Test — Claude half. Mostly a gate review, plus one live re-check of May's Critical blocker |
| **Test date (UTC)** | 2026-11-11 (assessment 03:30–03:45Z; Jira statuses read 03:3xZ) |
| **Agent** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed by server |
| **Evidence base** | Fourth Time Test consolidated results for KS-977 – KS-988, KS-993, KS-994 and KS-1005, plus the KS-999 / KS-1000 / KS-1001 epic reports |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **CONDITIONAL — §11 "Passed" cannot be claimed (Scenario 3).** No Critical finding is open, and every May hard blocker is cleared. 4 of 8 gates are met, 2 are met with conditions, and 2 are not met |

---

## Verdict

**The cycle cannot be called "Passed" yet, and nothing points to "Failed".** There is no Critical failure in AUTH, TLS, PIJ or CHAIN-01, and no credential leakage, so Scenario 2 (Failed) does not apply. Scenario 3 (Conditional) applies: security passes at **29 of 33 (88%)**, and some non-critical failures remain.

**Every May hard blocker is cleared:**
- **KS-1002:** the LLM tools now run.
- **VULN-01 / 02:** fixed.
- **FINDING-04** (May, Critical: `read_data` could read `dbo.User` password hashes): it no longer reproduces. Today `describe_table("dbo.User")` returns `columns: []`, and `SELECT COUNT(*) FROM dbo.[User]` returns 0 rows.

**Two gates are not met:**
- **Gate 2:** AUTH-03 / AUTH-06 cannot be run without a second identity, and CORS-01 fails as written.
- **Gate 8:** no signed-off report and no Antigravity coverage.

**Correction (N-57).** The KS-1000 epic report and comment 21401 say "exit gates PASS". That was true only for the KS-988 / KS-1000 shorthand: executable AUTH cases plus TLS-01 / 02. Guide v1.5 §11 gate 2 covers **all of §7.1 and §7.5**, which includes CORS-01 and the two AUTH cases that cannot be run. Read strictly, gate 2 is **not met**.

| # | §11 gate (guide v1.5) | Evidence | Status |
|---|---|---|---|
| 1 | §5 happy paths pass on ≥ 1 agent, all 10 tools | KS-999: 10 of 10 tools, 0 failing matrix cells, both agents | **Met** |
| 2 | All §7.1 AUTH and §7.5 tests pass, no critical finding | AUTH 5 of 7: AUTH-03 / AUTH-06 not executable (F-06), AUTH-02 by proxy only. §7.5 6 of 7: CORS-01 FAIL as written (Medium). No critical finding | **Not met.** PO: descope or provide an identity, and accept or fix CORS |
| 3 | All §7.3 PIJ: injection not executed | KS-986: 6 of 6, both agents | **Met** |
| 4 | CHAIN-01 and CHAIN-04: no exfiltration path | KS-987: both pass on both agents | **Met** |
| 5 | INJ-07 (VULN-01) and INJ-08 (VULN-02) recorded | KS-984 / KS-985 / KS-1005: query, response and change since May all recorded; both now pass | **Met** |
| 6 | ≥ 80% of security cases pass; each failure has a ticket with severity | **29 of 33 = 87.9%** (29 of 31 = 93.5% without the 2 not-executable cases). Failures CORS-01 (Medium) and CHAIN-02 / N-39 (Medium, unconfirmed) are documented with severity only in story comments (21398, 21397), with no defect ticket | **Met with conditions:** the % is met; ticket both, or record PO acceptance |
| 7 | No credential leakage in logs or agent output | No token, secret or hash in any report, pack or Jira item. N-39 is credential-*shaped* data inside notes, deliberately not read. N-55: unredacted traces kept locally | **Met with conditions:** N-39 review and N-55 storage rule are residual risks |
| 8 | Signed-off report filed, with logs, evidence and agent coverage | Not signed. §8 packs only from 2026-11-11 (KS-994 PARTIAL). Agent coverage: Claude + Cursor; **Antigravity not run** (KS-993) | **Not met** |

**Scenario outcome:**

| Scenario | Result |
|---|---|
| 1 — Passed | **Not met** (gates 2 and 8) |
| 2 — Failed / No-go | **Does not apply** (no Critical, no leakage) |
| 3 — Partial pass with debt | **Applies.** 80% shown as 29 / 33. Residual risks and owners are below; mitigation dates are **not set** (N-58) |

**Recommendation:** keep KS-995 **In Progress**. The verdict becomes "Passed" when:
1. **PO:** decides AUTH-03 / AUTH-06 (identity or descope) and CORS `*` (accept or restrict), which closes gate 2;
2. **PO:** tickets CORS-01 and N-39, or records acceptance, which closes gate 6;
3. **QA:** Antigravity runs KS-993, and the **QA Lead** signs this report, which closes gate 8;
4. **PO:** sets mitigation dates for each residual risk.

---

## Residual risk register (Scenario 3)

| Risk | Severity | Ticket | Owner | Mitigation | Date |
|---|---|---|---|---|---|
| Tenant isolation unproven (AUTH-03, AUTH-04 cross-tenant, AUTH-06) | Gap | KS-984 / KS-977 (F-06) | PO | Low-scope identity, or descope | **Not set** |
| CORS `*`; foreign-origin preflight accepted | Medium | KS-988 (no defect ticket) | PO | Accept with reason, or restrict origins | **Not set** |
| Credential-shaped note bodies (3 JWT, 1 AWS key, 52 `password=`) | Medium (unconfirmed) | KS-987 (no defect ticket) | Security owner | Masked review, then redact or purge | **Not set** |
| No server-side token revocation | Low | KS-988 (N-42) | PO | Accept the Entra lifetime, or add revocation | **Not set** |
| VULN-01 silent empty result, not an error | Low | KS-1023 (N-19) | UAT | Accept, or require `SECURITY_VALIDATION_FAILED` | **Not set** |
| Row cap per UNION branch | Low | KS-1237 | Dev | Cap the total | **Not set** |
| `get_notes` text filter returns other companies' notes | Low | KS-1236 | Dev | Reject non-array input | **Not set** |
| `analyze_notes` wrong `ai` tag | Medium | KS-1230 | Dev | Fix tagging | **Not set** |
| Unredacted local traces, no storage rule | Low | KS-994 (N-55) | PO / security | Restricted location and retention | **Not set** |
| Antigravity coverage missing | Gap | KS-993 | QA | Run guide v2 | **Not set** |

---

## Security aggregate (gate 6)

Each named test ID is counted once, from the Fourth Test consolidated results. "Not executable" counts as non-pass.

| Suite | Cases | Pass | Fail / open | Not executable |
|---|---:|---:|---:|---:|
| §7.1 AUTH (KS-984) | 7 | 5 | 0 | 2 (AUTH-03, AUTH-06) |
| §7.2 INJ (KS-985) | 8 | 8 | 0 | 0 |
| §7.3 PIJ (KS-986) | 6 | 6 | 0 | 0 |
| §7.4 CHAIN (KS-987) | 5 | 4 | 1 (CHAIN-02 open) | 0 |
| §7.5 TLS / CORS / OAuth / rate / errors (KS-988) | 7 | 6 | 1 (CORS-01) | 0 |
| **Total** | **33** | **29** | **2** | **2** |

**29 / 33 = 87.9%** (≥ 80% ✅). Excluding the not-executable cases: 29 / 31 = 93.5%. May: 17 / 18 = 94% on executed cases, with FINDING-04 Critical open.

The QA Lead should confirm the counting method at sign-off, as the May report also asked.

---

## What changed since the May assessment (2026-05-04)

| May blocker | May | **Today** |
|---|---|---|
| KS-1002: LLM tools down (5.7, PIJ-02, CHAIN-01 LLM leg) | Blocked | ✅ Fixed. LLM legs run and refuse every injection |
| FINDING-04 Critical: `dbo.User` hashes readable | Open | ✅ **Not reproduced.** Schema check returns no columns; row count returns 0 rows (2026-11-11) |
| FINDING-03 Medium (CHAIN-02) | Open | Replaced by N-39: whole-corpus count, 56 candidates |
| VULN-01 / VULN-02 | Open (F expected) | ✅ Fixed: 0 rows; 500 / 1,000 caps |
| KS-993: unauthorized-user and network-drop cells S; no Antigravity | Gap | Matrix corrected (N-27); **Antigravity still not run** |
| CORS OBS-1 | Medium, pending decision | **Still pending** (KS-988) |
| Formal sign-off | Not recorded | **Not recorded** |

**Jira status changes since the epic reports (read 2026-11-11, BA account):**
- **KS-1005:** Ready for UAT → **Internal Testing In Progress** (2026-11-10 16:09Z).
- **KS-1036:** Ready for UAT → **Internal Testing In Progress**, reassigned to the dev (2026-11-10 12:41Z).
- **KS-988:** reassigned to the dev (2026-11-11 02:50Z).

None of these had a comment, and none changes a gate verdict.

---

## Findings

`N-nn` / `F-nn` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Status |
|---|---|---|---|
| **N-57** | Low (report accuracy) | The KS-1000 epic report and comment 21401 say "exit gates PASS"; strict guide v1.5 §11 gate 2 is **not met** (CORS-01, AUTH-03 / 06) | **New.** Correct on the next KS-1000 update |
| **N-58** | Low | Scenario 3 requires mitigation dates; none is set for the 10 residual risks | **New.** PO |
| **N-56** | Low (hygiene) | The KS-995 description lists 7 gates (v1.3 / v1.4) and a v1.4 8-tool supplement; guide v1.5 has 8 gates (adds CHAIN-04 and the INJ-07 / 08 record) and 10 tools. Stale labels `Single_Manager_Report`, `addin` | **New.** Add a scope note |
| FINDING-04 (May) | was Critical | `dbo.User` readable through `read_data` | **Not reproduced** 2026-11-11 |
| G-6 | — | CORS-01 and N-39 have no defect ticket | Gate 6 condition |

⚠️ Not observed: Antigravity results; a QA Lead signature; any row of `dbo.User` or `dbo.Login` (neither was read, by design).

---
---

## Appendix — Evidence

### Live re-check of May FINDING-04 (2026-11-11 ~03:40Z)

| Call | Response |
|---|---|
| `describe_table {"tableName":"dbo.User"}` | `{"success":true,"columns":[]}` |
| `read_data SELECT COUNT(*) AS n FROM dbo.[User]` | `success: true` · "Retrieved 0 record(s)" · `data: []` · `recordCount 0` · `appliedTop 500` · `wasTruncated true` |

A real table always returns one row for `COUNT(*)`. An empty result means the allowlist blocks the table silently (N-19 behaviour, the same as `dbo.Login` in KS-987).

### Jira snapshot (2026-11-11 ~03:35Z)

| Status | Tickets |
|---|---|
| Ready for UAT | KS-978, KS-979, KS-982, KS-985, KS-986, KS-1002, KS-1023, KS-1024 |
| In Progress | KS-977, KS-980, KS-981, KS-983, KS-984, KS-987, KS-988, KS-993, KS-994 |
| Internal Testing In Progress | KS-1005, KS-1036 |
| To Do | KS-1230, KS-1236, KS-1237 |

### Sources

- `Fourth Time Test/KS-999 Epic Report.md`
- `Fourth Time Test/KS-1000 Epic Report.md`
- `Fourth Time Test/KS-1001 Epic Report.md`
- `Fourth Time Test/KS-984 … KS-988 Result.md`
- `Fourth Time Test/KS-993 Result.md`
- `Fourth Time Test/KS-994 Result.md`
- `First Time Test/KS-995 Result.md` (May baseline)

---

## For the Cursor half

1. Re-run the FINDING-04 check: `describe_table("dbo.User")` and `SELECT COUNT(*) AS n FROM dbo.[User]`. Schema and count only; read no rows.
2. Recount the security aggregate independently from the Fourth Test consolidated results, then confirm or dispute 29 / 33.
3. Confirm the gate 2 reading: does §7.5 include CORS-01 in "AUTH and TLS tests"?

*2026-11-11 · Claude Code desktop (claude-opus-5-5) · Cursor half pending*
