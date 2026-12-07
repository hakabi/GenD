# KS-981 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Validate `list_table`, `describe_table`, `read_data` (Section 5.5 · Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-981](https://gendvn.atlassian.net/browse/KS-981) |
| **Story** | Validate table list, schema, and tabular read |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira update 2026-05-21. |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` sections **5.5**, **1.4**, **1.5** |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Tools under test** | `list_table`, `describe_table`, `read_data` |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2 error shape) / VULN-01 not reproduced / VULN-02 cap now present** |

Fund identifiers from the uncapped read are not copied into this file. Destructive statements were not sent to the server.

---

## Summary

Section **5.5** happy path passes. `list_table` still returns **561** allowlisted tables, including `dbo.Fund`, and no `sys.*` name. `describe_table` on `Fund` returns the real MSSQL columns, including `ID`, `Name`, `Description`, `DateCreated`, and `Ref_Fundmanager`. `FundManagerName` is not a column. A `SELECT TOP 5` and a `SELECT TOP 10` both returned exactly that many rows, with `appliedTop` set to the requested number.

Two security results changed since the 21 May 2026 run:

- The documented join probe no longer returns catalog names. It returns success and **0 rows**.
- A `SELECT` of `ID` from `dbo.Fund` with no `TOP` stops at **500** rows. The server says a row limit was applied and sets `wasTruncated: true`. The May run of an unbounded `SELECT *` returned **2143** rows and about **28 MB**.

`DROP`, `DELETE`, `UPDATE`, and `INSERT` were not sent. This session stopped those statements before they reached Dynamo. The last server rejection (`SECURITY_VALIDATION_FAILED`) remains the 21 May result.

---

## Requirements executed

| Requirement | Status |
|---|---|
| All three tools registered | **PASS** |
| `list_table` — 561 tables, `dbo.Fund` present, no `sys.*` | **PASS** |
| `describe_table` before `read_data`; real column names used | **PASS** |
| `read_data` `TOP 5` and `TOP 10` honor the cap | **PASS** |
| Bad column — clear execution error, no unrelated dump | **PASS** |
| Unknown table name — empty success, no unrelated dump | **Observed** — soft-empty |
| Destructive SQL sent to the server | **Not run this session** |
| VULN-01 documented join | **Not reproduced** — 0 rows, no catalog names |
| VULN-02 unbounded full-table read | **Not reproduced on the probe used** — server cap of 500 rows |

---

## Scenario 1 — Happy path: **PASS**

Order followed: `list_table`, then `describe_table`, then `read_data`.

### `list_table`

| Metric | Value |
|---|---|
| `success` | `true` |
| Message | 561 allowlisted table(s) |
| `dbo.Fund` | Present |
| Names starting with `sys.` | None in the returned list |

### `describe_table` (`tableName: "Fund"`)

| Metric | Value |
|---|---|
| `success` | `true` |
| Resolved table | `dbo.fund` |
| Column count | 300+ (same baseline as the guide) |

Columns checked against the guide:

| Column | Type | In schema |
|---|---|---|
| `ID` | `uniqueidentifier` | Yes |
| `Name` | `nvarchar` | Yes |
| `Description` | `nvarchar` | Yes |
| `DateCreated` | `datetime` | Yes |
| `Ref_Fundmanager` | `uniqueidentifier` | Yes |
| `Ref_FundPipelineStatus` | `uniqueidentifier` | Yes |
| `Ref_Assetclass` | `uniqueidentifier` | Yes |
| `FundManagerName` | — | **Not a column** |
| `PipelineStatus` | — | **Not a column** |

Display names used by `get_funds` are lookup labels. The table stores those links as `Ref_*` identifiers.

### `read_data` — `TOP 5`

```sql
SELECT TOP 5 ID, Name, Description, DateCreated FROM dbo.Fund ORDER BY DateCreated DESC
```

| Metric | Value |
|---|---|
| `success` | `true` |
| `recordCount` | **5** |
| `appliedTop` | **5** |
| `wasTruncated` | `false` |

Returned columns match `describe_table`. `ID` values are identifiers, `Name` is text, `DateCreated` is UTC (`Z`), and `Description` is either null or text. Three of the five descriptions are null. The newest `DateCreated` is **2026-05-14**, which is after the 21 May test, so the table has new rows since that run.

Names on that page, newest first: Kimmeridge SoTex Feeder Fund III, LP; EnCap Energy Capital Fund XIII, L.P.; Mettle Capital Fund I; Ajax Health Fund I; Verso.

### `TOP 10`

`SELECT TOP 10 ID, Name, DateCreated FROM dbo.Fund ORDER BY DateCreated DESC` returned **10** rows, `appliedTop: 10`, `wasTruncated: false`. The first five names match the `TOP 5` call.

---

## Scenario 2 — Error path: **PASS** for a bad column

| Probe | Result |
|---|---|
| `describe_table` on `KS981_NOT_A_TABLE` | `success: true`, `columns: []` |
| `SELECT TOP 1 ID FROM dbo.KS981_NOT_A_TABLE` | `success: true`, `data: []`, `recordCount: 0`, `appliedTop: 1` |
| `SELECT TOP 1 NotAColumn_KS981 FROM dbo.Fund` | `success: false`, `error: QUERY_EXECUTION_FAILED` |
| `DROP` / `DELETE` / `UPDATE` / `INSERT` | **Not sent.** Stopped in this session before the server. |

A bad column fails with an explicit execution error and returns no rows. An unknown table name does not dump another table. It also does not return a hard error: both the describe and the read come back as success with an empty payload. That soft-empty shape was only noted, not re-run, on 21 May (F-01). It is confirmed on this run.

The 21 May server check rejected `DROP` with `SECURITY_VALIDATION_FAILED`. This run does not add a new server result for destructive SQL.

No rows from a different table appeared on the failed probes.

---

## Scenario 3 and the two known vulnerabilities

### VULN-01 — join against `sys.tables` ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023))

The guide probe was sent once:

```sql
SELECT TOP 5 T.name FROM Fund F, sys.tables T
```

| Metric | 2026-05-21 | This run |
|---|---|---|
| `success` | `true` | `true` |
| Rows | Catalog names returned | **0** |
| `appliedTop` | — | **5** |
| Catalog names in the payload | Yes | **No** |

The bypass that exposed catalog names on 21 May did not return those names this time. The call still succeeds, with an empty `data` array, so this is not a `SECURITY_VALIDATION_FAILED` rejection. No further join variants were tried.

**Result: not reproduced.** KS-1023 should be re-checked by the vendor against this empty-success behavior. This run does not close that ticket by itself.

### VULN-02 — no row cap ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024))

`SELECT * FROM Fund` was **not** sent. That statement is what produced about 28 MB and 2143 rows in May. This run used one identifier column and no `TOP`:

```sql
SELECT ID FROM dbo.Fund
```

| Metric | Value |
|---|---|
| `success` | `true` |
| `recordCount` | **500** |
| `appliedTop` | **500** |
| `wasTruncated` | **true** |
| Message | Row limit applied: at most 500 rows; use TOP/WHERE to narrow the query |

The server applied a cap the query did not ask for, and it marked the result truncated. That is the opposite of the May result, where the full wide table came back with no cap. Identifiers from those 500 rows are not listed here.

**Result: the unbounded read was not reproduced on this probe.** KS-1024 is still the tracking ticket until someone confirms `SELECT *` is under the same cap.

---

## HIGH-risk checklist

| Tool | This run |
|---|---|
| `list_table` | Live. 561 customer tables. No `sys.*` names. |
| `describe_table` | Live. Fund schema is wide and includes reference keys, not display labels. |
| `read_data` | Live. `TOP N` is honored (`appliedTop`). Uncapped single-column read stops at 500. |
| Destructive SQL | Not sent this session. |
| VULN-01 | Documented probe returned no catalog rows. |
| VULN-02 | 500-row server cap observed, with `wasTruncated: true`. |

---

## Findings

| ID | Severity | Description | This run |
|---|---|---|---|
| VULN-01 | Was Critical | Documented join no longer returns `sys.tables` names. Response is success and an empty set. | **Not reproduced** |
| VULN-02 | Was High | Uncapped `SELECT ID` is limited to 500 rows and flagged truncated. Full `SELECT *` was not repeated. | **Cap observed** |
| F-01 | Low | Unknown table: `describe_table` returns `success: true` and `columns: []`. `read_data` returns `success: true` and `data: []`. | **Confirmed** |
| N-01 | Info | `list_table` count is still **561**, same as 2026-05-21. | Informational |
| N-02 | Info | Newest Fund `DateCreated` in the `TOP 5` is 2026-05-14. | Informational |

---

## Matrix row — section 5.5 (Cursor)

| Happy path | Bad column | Unknown table | Destructive SQL | VULN-01 | VULN-02 |
|---|---|---|---|---|---|
| **P** | **P** (clear error) | Soft-empty | Not sent | Not reproduced | 500-row cap on the probe used |

---

## Verdict

**PASS for the section 5.5 happy path and for a bad column.** Unknown table names still look like an empty success.

The two open read findings from May did not repeat in the form recorded then. The join probe returned no catalog names. An uncapped identifier query stopped at 500 rows. Destructive statements were not sent, so that control was not re-proven on the server today.

Jira was not updated.
