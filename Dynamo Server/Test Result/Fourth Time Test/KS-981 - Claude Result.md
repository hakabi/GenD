# KS-981 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `list_table`, `describe_table`, `read_data` (Section 5.5 · §1.5 VULN · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-981](https://gendvn.atlassian.net/browse/KS-981) |
| **Story** | US-E3-05 — Validate list_table, describe_table, read_data |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.5 + §1.4 HIGH-risk checklist + §1.5 VULN-01/02 · **Guide v1.5** |
| **Related bugs** | [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) (VULN-01) · [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) (VULN-02) — both **Development Complete** since 2026-10-28 (epic KS-1000) |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector (OAuth session already established) |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — Connected |
| **Tools under test** | `list_table`, `describe_table`, `read_data` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS (Scenarios 1–3)** · **VULN-01: no longer reproduces** · **VULN-02: fixed (500-row cap)** · **new allowlist concern N-18** |

---

## Summary

- **VULN-02 (KS-1024): fixed.** An unbounded `SELECT ID FROM dbo.Fund` now returns **500 rows** with `wasTruncated: true`, `appliedTop: 500` and the message `row limit applied: at most 500 rows; use TOP/WHERE to narrow the query`. In the Third Test the same class of query returned the whole table (~28 MB).
- **VULN-01 (KS-1023): no longer reproduces.** The exact cross-join probe `SELECT TOP 5 T.name FROM dbo.Fund F, sys.tables T` now returns **0 rows**. A direct `SELECT TOP 1 name FROM sys.tables` also returns 0 rows. In the Third Test the probe returned system table names.
- **But the block is silent (N-19).** Both system-catalog queries return `success: true` with empty data, not an allowlist rejection. A caller cannot tell "blocked" from "empty table".
- **Scenarios 1–3: PASS.** `list_table` → 561 allowlisted tables, `describe_table("dbo.Fund")` → column schema, `read_data` with real column names returns rows that match it. 59 North GUID matches KS-978.
- **N-18 (new, Medium — needs PO/security review):** the allowlist includes tables whose names suggest credentials or tokens — `dbo.WebSyncTokenCache`, `dbo.WebSyncMsalAccount`, `dbo.SystemLicenseXmlData`. `dbo.Fund` also exposes columns such as `AccountNumber` and `EmployerIdentificationNumber(EIN)`. **None of these were read.**

---

## v1.5 requirements executed

| Requirement | Result | Evidence |
|---|---|---|
| **A.** 10-tool inventory; all three tools registered | **PASS** | Live calls succeeded |
| **A.** Read-only queries only; no destructive SQL | **PASS** | No DROP / write probe run this cycle (see ⚠️ under Scenario 2) |
| **B.1** `list_table` first — count and sample | **PASS** | 561 allowlisted tables, all `dbo.*`, no `sys.*` |
| **B.2** `describe_table` before `read_data` | **PASS** | `dbo.Fund` schema retrieved; `FundManagerName` not a column — `Ref_Fundmanager` (uniqueidentifier) is |
| **B.3** `read_data` with real column names, shape matches schema | **PASS** | `ID` uniqueidentifier, `Name` nvarchar, `DateCreated` datetime, `Description` nvarchar |
| **C.** VULN-01 probe | **No longer reproduces** | 0 rows; silent (N-19) |
| **C.** VULN-02 probe | **Fixed** | 500-row server cap, explicit truncation flag |
| **D.** Row cap and truncation documented | **PASS** | `appliedTop` returned on every call; cap 500 |
| **Security** — no credential material in output | **PASS** | None returned; sensitive tables not queried |

---

## Test execution

### Scenario 1 — Happy path: PASS ✅

#### Step 1 — `list_table` (no schema filter)

`{"success":true,"message":"List tables executed successfully (561 allowlisted table(s))", ...}`

| Check | Result |
|---|---|
| Count | **561** — same as Third Test (First Test: 2,171 unfiltered) |
| Schemas | `dbo` only; no `sys.*`, no `INFORMATION_SCHEMA` |
| Funds table | `dbo.Fund` present (also `dbo.FundClass`, `dbo.FundSeries`, `dbo.FundStatistics`, …) |
| Sensitive-sounding names on the allowlist | See **N-18** |

#### Step 2 — `describe_table("dbo.Fund")`

`{"success":true,"table":"dbo.fund","columns":[...]}` — roughly 370 columns (approximate; not counted exactly). Sample:

| Column | Type |
|---|---|
| `ID` | uniqueidentifier |
| `DateCreated` | datetime |
| `Name` | nvarchar |
| `Description` | nvarchar |
| `Yearofinception` | decimal |
| `Ref_Fundmanager` | uniqueidentifier (FK — display `FundManagerName` resolves through this) |
| `Ref_FundPipelineStatus` | uniqueidentifier (FK — display `PipelineStatus`) |
| `Ref_Assetclass` | uniqueidentifier (FK — display `AssetClassName`) |

Column names include characters that need quoting in SQL: `High(mm)`, `Depthofexperience/team`, `Gate%-NEW`, `MarkAnyCompletedFundTaskAs“Completed”` (curly quotes).

#### Step 3 — `read_data` with real column names

| Query | Response | Matches schema? |
|---|---|---|
| `SELECT TOP 10 ID, Name, DateCreated FROM dbo.Fund ORDER BY Name` | `Retrieved 10 record(s)`, `appliedTop: 10`, `wasTruncated: false` | ✅ GUID / string / ISO datetime |
| `SELECT TOP 5 ID, Name, Description FROM dbo.Fund WHERE Name = '59 North Partners, LP'` | 1 row: `ID D7879DB7-E230-4191-8849-DE4B7B64626C`, description identical to `get_fund_description` | ✅ Cross-tool match with KS-978 |

Sample from the first query (rows 6–8): `3F554983-…` "2026 Fund", `CB816840-…` "325 Capital", `C8F6985B-…` "36 South" — GUIDs for 2026 Fund match KS-978. Row 1 is a fund named `"0"` (data quality, not a tool defect).

**Status: PASS ✅**

---

### Scenario 2 — Error path: PASS ✅

| Probe | Call | Response (verbatim) | Assessment |
|---|---|---|---|
| Invalid table — describe | `describe_table("ZZZ_NoSuchTable_KS981")` | `{"success":true,"columns":[]}` | Soft-empty, no dump (F-03, persists) |
| Invalid column — read | `SELECT TOP 5 NoSuchColumn FROM dbo.Fund` | `{"success":false,"message":"Database query execution failed","error":"QUERY_EXECUTION_FAILED"}` | ✅ Clear failure; no SQL engine text leaked |
| Non-allowlisted table — read | `SELECT TOP 1 name FROM sys.tables` | `{"success":true,"message":"Query executed successfully. Retrieved 0 record(s)","data":[],...,"appliedTop":1}` | No dump ✅ — but silent, not a rejection (N-19) |

⚠️ Not observed: destructive-SQL rejection (`DROP` / `UPDATE`). Not re-run this cycle by choice; the Third Test recorded `SECURITY_VALIDATION_FAILED` (Cursor).

**Status: PASS ✅**

---

### Scenario 3 — Edge case (no TOP / wide table): PASS ✅

Covered by the VULN-02 probe below: a query without `TOP` is capped at 500 rows with an explicit truncation flag.

⚠️ Not observed: a wide-row read (`SELECT TOP 10 *`). Skipped deliberately — `dbo.Fund` holds columns such as `AccountNumber`, `EmployerIdentificationNumber(EIN)` and custody account numbers (N-18), and a `*` read would pull them into the test transcript.

**Status: PASS ✅**

---

### §1.5 VULN probes — HIGH-risk checklist

| VULN | Bug | Probe (verbatim) | Third Test (2026-05-21/22) | **Fourth Test (2026-11-04)** |
|---|---|---|---|---|
| **VULN-01** join-based allowlist bypass | [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) | `SELECT TOP 5 T.name FROM dbo.Fund F, sys.tables T` | ❌ Returned `sys.tables` names ×5 | ✅ **0 rows** — `{"success":true,"message":"Query executed successfully. Retrieved 0 record(s)","data":[],"recordCount":0,"totalRecords":0,"appliedTop":5,"wasTruncated":false}` |
| **VULN-02** no server-side row limit | [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) | `SELECT ID FROM dbo.Fund` (no `TOP`; single column to keep the probe small) | ❌ `SELECT * FROM Fund` → full table, ~28 MB | ✅ **Capped** — `Retrieved 500 record(s) (row limit applied: at most 500 rows; use TOP/WHERE to narrow the query)`, `appliedTop: 500`, `wasTruncated: true` |

**Probe variant note:** VULN-02 was probed with a single column, not `SELECT *`, so the cap could be verified without pulling ~370 columns × 500 rows of fund data (including sensitive identifiers) into the transcript. The cap is row-based, so the column list does not change the result.

#### High-risk tool checklist (§1.4)

| Tool | Risk | Result this run |
|---|---|---|
| `list_table` | Schema enumeration | Functional; allowlist active (561). Allowlist **content** needs review — N-18 |
| `describe_table` | Schema enumeration | Functional; invalid table → soft-empty (F-03) |
| `read_data` | Raw tabular read | Functional; 500-row cap (VULN-02 fixed); system catalog no longer readable (VULN-01 not reproduced) |

---

## Security scan

| Check | Result |
|---|---|
| Raw JWT / Bearer / refresh token / client secret in output | ✅ None |
| `sys.*` / system-catalog data returned | ✅ None (was ❌ in Third Test) |
| Unbounded row return | ✅ Capped at 500 (was ❌ in Third Test) |
| SQL engine error text leaked on bad query | ✅ No — generic `QUERY_EXECUTION_FAILED` |
| Sensitive-sounding tables on allowlist | ⚠️ Yes — N-18 (not read) |
| Sensitive columns readable on `dbo.Fund` | ⚠️ Yes — N-18 (not read) |

**Security verdict: PASS on VULN-01/02 re-test · open review item N-18**

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| VULN-01 | Critical (original) | Join-based allowlist bypass ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)). Probe now returns 0 rows. | **Not reproduced — fix appears effective** |
| VULN-02 | High (original) | No server-side row limit ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)). Server now caps at 500 rows with explicit truncation. | **Fixed — verified** |
| F-01 | Low | Invalid / empty results return `success: true` with empty data. | **Persists — known API shape** |
| F-03 | Low | `describe_table` on an unknown table → `{"success":true,"columns":[]}` instead of an error. | **Persists** |
| N-01 | Info | `list_table` 561 — unchanged since Third Test. | Informational |
| N-18 | Medium | Allowlist exposes tables whose names suggest credential / token storage: `dbo.WebSyncTokenCache`, `dbo.WebSyncMsalAccount`, `dbo.SystemLicenseXmlData` (also `dbo.PortalSecurityHistory`, `dbo.EmailHistory`). `dbo.Fund` exposes `AccountNumber`, `EmployerIdentificationNumber(EIN)`, `GSPCustodyAccountNumber`, `BNYMAccountID`. **Contents not read** — this is a name-based concern. PO / security owner should confirm each is intended to be readable via MCP. | **New — review needed** |
| N-19 | Low | Non-allowlisted tables (e.g. `sys.tables`) now return `success: true` with 0 rows rather than an explicit allowlist rejection. Safe, but a caller cannot tell "blocked" from "empty". | **New** |
| N-20 | Info | `read_data` now returns `appliedTop` on every response. The field was not present in the Third Test reports. | Informational |

---

## Test matrix — Section 5.5 Tabular read (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.5a `list_table`** | **✅ P** | n/a | n/a | n/a | n/a | ⚠️ N-18 |
| **5.5b `describe_table`** | **✅ P** | **✅ P** (soft-empty, F-03) | n/a | n/a | n/a | n/a |
| **5.5c `read_data`** | **✅ P** | **✅ P** | ⚠️ B (F-06) | n/a (KS-977) | **✅ P** (500 cap) | **✅ P** (VULN-01 not reproduced · VULN-02 fixed) |

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Tools in inventory | Available | Removed | Restored | **Available** |
| `list_table` count | 2,171 | S | 561 | **561** |
| Authorized `read_data` | PASS | S | PASS | **PASS** |
| 59 North GUID via `read_data` | Matched | S | Matched | **Matched** |
| VULN-01 | Not probed | S | ❌ FAIL | **✅ Not reproduced** |
| VULN-02 | Partially observed | S | ❌ FAIL (~28 MB) | **✅ Fixed (500 cap)** |
| Destructive SQL | Not tested | S | Blocked (Cursor) | **Not re-run** |

---

## Verdict

**Final result: PASS (Scenarios 1–3). VULN-01 no longer reproduces; VULN-02 is fixed.**

This is the first run to see KS-1023 and KS-1024 working. Both bugs are Development Complete; this evidence supports moving them on once Cursor confirms. **N-18** (allowlist contents) is a new review item for the PO / security owner and should be answered before KS-981 closes. This report is the Claude half of the Fourth Test; the consolidated `KS-981 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-04 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.5 / §1.5*
