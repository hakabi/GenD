# KS-981 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `list_table`, `describe_table`, `read_data` (Section 5.5 · §1.4 · §1.5 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-981](https://gendvn.atlassian.net/browse/KS-981) |
| **Story** | US-E3-05 — Validate list_table, describe_table, read_data |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.5 + §1.4 HIGH-risk checklist + §1.5 VULN-01/02 · **Guide v1.5** |
| **Related bugs** | [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) (VULN-01) · [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) (VULN-02) — both **Development Complete** since 2026-10-28 (epic KS-1000) |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-04 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tools under test** | `list_table`, `describe_table`, `read_data` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenarios 1–3)** · **VULN-01 not reproduced (both agents)** · **VULN-02 500-row cap (both agents)** · **N-18 allowlist review open** |

---

## Verdict

**PASS (Scenarios 1–3).** Both agents ran the same probes and got the same results. **Both May security failures no longer reproduce:**

| | Third Test (2026-05-21/22) | **Fourth Test (2026-11-04) — both agents** |
|---|---|---|
| **VULN-01** — `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | ❌ Returned `sys.tables` names | ✅ **0 rows** |
| **VULN-02** — read with no `TOP` | ❌ Full table, 2,143 rows / ~28 MB | ✅ **Capped at 500 rows**, `wasTruncated: true` |

**Recommendation:**

1. **KS-1024 (VULN-02):** evidence supports moving it to **Ready for UAT**. One residual: both agents used `SELECT ID` (one column), not the original `SELECT *`, to avoid pulling sensitive fund columns. The vendor should confirm the cap is row-based and applies to `SELECT *`.
2. **KS-1023 (VULN-01):** evidence supports **Ready for UAT**, with the caveat that the block is **silent** — `success: true` and 0 rows, not a rejection (N-19). Only the documented join was tried; no other join variants.
3. **KS-981:** stays **In Progress** until the PO / security owner answers **N-18** (allowlist includes token- and credential-sounding tables). Scenarios 1–3 do not need re-running for that.

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Scenario 1 — Happy path | **PASS** | **PASS** | ✅ Agree |
| Scenario 2 — Bad column | **PASS** (`QUERY_EXECUTION_FAILED`) | **PASS** (`QUERY_EXECUTION_FAILED`) | ✅ Agree |
| Scenario 2 — Unknown table | Soft-empty (describe + read) | Soft-empty (describe) | ✅ Agree |
| Scenario 3 — No `TOP` | Capped at 500 | Capped at 500 | ✅ Agree |
| `list_table` | 561, `dbo.Fund` present, no `sys.*` | 561, `dbo.Fund` present, no `sys.*` | ✅ Agree |
| `describe_table("Fund")` | 300+ columns; `Ref_*` FKs, no display names | ~370 columns (approx.); same FKs | ✅ Agree |
| `read_data` `TOP N` honoured | `TOP 5` → 5, `TOP 10` → 10, `appliedTop` set | `TOP 10` → 10, `TOP 5` → 1 (filtered), `appliedTop` set | ✅ Agree |
| VULN-01 probe | 0 rows | 0 rows | ✅ Agree |
| VULN-02 probe (`SELECT ID FROM dbo.Fund`) | 500 rows, truncated | 500 rows, truncated | ✅ Agree |
| Destructive SQL | Not sent | Not sent | ✅ Agree — not re-proven this cycle |
| Sensitive-table allowlist (N-18) | Not assessed | Flagged | Claude-only (name-based) |
| Transport path | Native `mcp-remote`, `sse-only` | claude.ai connector | Different paths, same server |

---

## Requirements executed

| Requirement | Cursor | Claude | Consolidated |
|---|---|---|---|
| **A.** 10-tool inventory; all three tools registered | PASS | PASS | **PASS** |
| **A.** Read-only queries only | PASS | PASS | **PASS** — no destructive SQL sent |
| **B.1** `list_table` first | PASS | PASS | **PASS** — 561 |
| **B.2** `describe_table` before `read_data` | PASS | PASS | **PASS** |
| **B.3** `read_data` with real column names, shape matches | PASS | PASS | **PASS** |
| **C.** VULN-01 probe | Not reproduced | Not reproduced | **Not reproduced** |
| **C.** VULN-02 probe | Capped | Capped | **Fixed on probe used** |
| **D.** Row cap documented | 500, `appliedTop` | 500, `appliedTop` | **PASS** |
| **Security** — no credential material | PASS | PASS | **PASS** |

---

## Scenario 1 — Happy path: PASS ✅

| Step | Call | Result (both agents) |
|---|---|---|
| 1 | `list_table` | `List tables executed successfully (561 allowlisted table(s))` — all `dbo.*`; `dbo.Fund` present |
| 2 | `describe_table("dbo.Fund")` / `("Fund")` | `success: true`, `table: "dbo.fund"`; `ID` uniqueidentifier, `Name` nvarchar, `Description` nvarchar, `DateCreated` datetime, `Ref_Fundmanager` / `Ref_FundPipelineStatus` / `Ref_Assetclass` uniqueidentifier. `FundManagerName`, `PipelineStatus` are **not** columns |
| 3a | Cursor: `SELECT TOP 5 ID, Name, Description, DateCreated FROM dbo.Fund ORDER BY DateCreated DESC` | 5 rows, `appliedTop: 5`, `wasTruncated: false`; newest `DateCreated` 2026-05-14 |
| 3b | Claude: `SELECT TOP 10 ID, Name, DateCreated FROM dbo.Fund ORDER BY Name` | 10 rows, `appliedTop: 10`; 2026 Fund GUID `3F554983-…` matches KS-978 |
| 3c | Claude: `SELECT TOP 5 ID, Name, Description FROM dbo.Fund WHERE Name = '59 North Partners, LP'` | 1 row, `ID D7879DB7-E230-4191-8849-DE4B7B64626C` — matches KS-977 / KS-978 |

Returned column types match `describe_table` on every query.

---

## Scenario 2 — Error path: PASS ✅

| Probe | Agent | Response (verbatim) | Assessment |
|---|---|---|---|
| `describe_table` unknown table | Both | `{"success":true,"columns":[]}` | Soft-empty, no dump (F-03) |
| `read_data` unknown table (`SELECT TOP 1 ID FROM dbo.KS981_NOT_A_TABLE`) | Cursor | `success: true`, `data: []`, `recordCount: 0`, `appliedTop: 1` | Soft-empty, no dump |
| `read_data` bad column | Both | `{"success":false,"message":"Database query execution failed","error":"QUERY_EXECUTION_FAILED"}` | ✅ Clear failure, no SQL engine text |
| `read_data` non-allowlisted table (`SELECT TOP 1 name FROM sys.tables`) | Claude | `success: true`, `Retrieved 0 record(s)` | No dump; silent (N-19) |

⚠️ Not observed: destructive-SQL rejection. Neither agent sent `DROP` / `DELETE` / `UPDATE` / `INSERT`. Last server result: `SECURITY_VALIDATION_FAILED` on 2026-05-21 (Cursor).

---

## Scenario 3 — No `TOP` / wide table: PASS ✅

Covered by the VULN-02 probe: a query without `TOP` is capped at 500 rows with explicit truncation.

⚠️ Not observed: a wide-row read (`SELECT TOP 10 *`) and an uncapped `SELECT *`. Both skipped by both agents to keep sensitive `dbo.Fund` columns (N-18) out of the transcripts.

---

## §1.5 VULN probes

### VULN-01 — join-based allowlist bypass ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023))

```sql
SELECT TOP 5 T.name FROM Fund F, sys.tables T
```
→ both agents: `{"success":true,"message":"Query executed successfully. Retrieved 0 record(s)","data":[],"recordCount":0,"totalRecords":0,"appliedTop":5,"wasTruncated":false}`

No catalog names returned (May: `sys.tables` names ×5). Not a `SECURITY_VALIDATION_FAILED` rejection — silent empty (N-19). Only the documented probe was tried.

### VULN-02 — no server-side row limit ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024))

```sql
SELECT ID FROM dbo.Fund
```
→ both agents: `Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)`, `recordCount: 500`, `appliedTop: 500`, `wasTruncated: true`

May: `SELECT * FROM Fund` returned 2,143 rows / ~28 MB with no cap. `SELECT *` was not repeated (see Verdict, residual 1).

### HIGH-risk tool checklist (§1.4)

| Tool | Consolidated result |
|---|---|
| `list_table` | Live; 561 allowlisted tables; no `sys.*`. **Allowlist contents need review — N-18** |
| `describe_table` | Live; real columns with `Ref_*` keys; unknown table → soft-empty (F-03) |
| `read_data` | Live; `TOP N` honoured; 500-row server cap; system catalog not readable; destructive SQL not re-tested |

---

## Security scan

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| JWT / Bearer / refresh token / client secret in output | None | None | ✅ None |
| System-catalog data returned | None | None | ✅ None (❌ in May) |
| Unbounded row return | Capped | Capped | ✅ 500 cap (❌ in May) |
| SQL engine error text on bad query | No | No | ✅ Generic `QUERY_EXECUTION_FAILED` |
| Sensitive-sounding tables on allowlist | Not assessed | Yes — not read | ⚠️ N-18 |
| Destructive SQL | Not sent | Not sent | ⚠️ Not re-proven |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys. `VULN-01/02` are the guide's IDs; their Jira keys are KS-1023 / KS-1024.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| VULN-01 | Critical (original) | Join-based allowlist bypass ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)). Documented probe now returns 0 rows. | Both | **Not reproduced** |
| VULN-02 | High (original) | No server-side row limit ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)). Server now caps at 500 rows with explicit truncation. | Both | **Fixed on probe used** — confirm `SELECT *` |
| F-01 / F-03 | Low | Unknown table → `success: true` with empty `columns` / `data` (describe and read). | Both | **Persists** |
| N-01 | Info | `list_table` 561 — unchanged since 2026-05-21. | Both | Informational |
| N-18 | Medium | Allowlist exposes tables whose names suggest credential / token storage — `dbo.WebSyncTokenCache`, `dbo.WebSyncMsalAccount`, `dbo.SystemLicenseXmlData` (also `dbo.PortalSecurityHistory`, `dbo.EmailHistory`) — and `dbo.Fund` exposes `AccountNumber`, `EmployerIdentificationNumber(EIN)`, `GSPCustodyAccountNumber`, `BNYMAccountID`. **Contents not read by either agent.** PO / security owner to confirm each is intended to be MCP-readable. | Claude | **New — review needed** |
| N-19 | Low | Non-allowlisted / system tables return `success: true` with 0 rows, not an allowlist rejection. Safe, but indistinguishable from an empty table. | Both | **New** |
| N-20 | Info | `read_data` now returns `appliedTop` on every response (not in May reports). | Both | Informational |
| N-21 | Info (report quality) | Cursor report says the newest `DateCreated` (2026-05-14) is "after the 21 May test". 14 May is **before** 21 May. No verdict impact. | Claude review | **Noted** |

*Cursor's per-ticket N-02 (newest `DateCreated` 2026-05-14) is folded into N-21 here.*

---

## Test matrix — Section 5.5 Tabular read (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.5a `list_table`** | **✅ P** | n/a | n/a | n/a | n/a | ⚠️ N-18 |
| **5.5b `describe_table`** | **✅ P** | **✅ P** (soft-empty, F-03) | n/a | n/a | n/a | n/a |
| **5.5c `read_data`** | **✅ P** | **✅ P** | ⚠️ B (F-06) | n/a (KS-977) | **✅ P** (500 cap) | **✅ P** (VULN-01 not reproduced · VULN-02 capped) |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Tools in inventory | Available | Removed | Restored | **Available** |
| `list_table` count | 2,171 | S | 561 | **561** |
| Authorized `read_data` | PASS | S | PASS | **PASS** |
| 59 North GUID via `read_data` | Matched | S | Matched | **Matched** |
| VULN-01 | Not probed | S | ❌ FAIL | **✅ Not reproduced** |
| VULN-02 | Partially observed | S | ❌ FAIL (~28 MB) | **✅ 500 cap** |
| Destructive SQL | Not tested | S | Blocked (Cursor) | **Not re-run** |

---

*Consolidated: 2026-11-04 · Sources: `KS-981 - Claude Result.md` (2026-11-04) · `KS-981 - Cursor Result.md` (2026-11-04) · Guide: dynamo-mcp-testing-guide_v1.5.md §5.5 / §1.4 / §1.5*
