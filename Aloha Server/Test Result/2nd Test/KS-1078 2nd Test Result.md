# KS-1078 — Datalake introspection and query tools

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1078 2nd Test — Consolidated Report — Datalake introspection and query tools

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1078 2nd Test Result.md` — Cursor IDE, 2026-08-22 ~17:43–18:30 UTC
> - `KS-1078 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:46–16:47 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — unchanged. Nothing fixed, nothing regressed; [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) leaks **more** than cycle 1 recorded

---

## Executive verdict

Both clients reach **FAIL** independently with no divergence. Not one defect from cycle 1 was fixed, and none regressed.

The group is genuinely split, and both testers reached the same structural conclusion: **its designed error paths are the best in the catalog; its undesigned paths hand back whatever the engine threw.** Every failure on this story is on the second kind of path.

Cursor's pass adds the decisive evidence for [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) that my half could only argue inferentially (§5).

---

## Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | `show_schemas` returns a schema list | P | P | P | **P** — 8 schemas |
| AC2 | `list_tables` valid ok; **invalid → clear error** | **F** | **F** | **F** | **F — unchanged** (§4) |
| AC3 | `describe_table` valid ok; **invalid → clear error** | **F** | **F** | **F** | **F — unchanged and worse** (§3) |
| AC4 | `get_data` respects the 1000-row cap | P | P | P | **P** — cap enforced |
| AC5 | `filter_cond` omitted does not bypass the cap | P | P | P | **P** |
| AC6 | Empty-string `filter_cond` = no filter, cap held | P | **P** | — | **P** — Cursor: `fund_manager` 696 rows |
| AC7 | Rejects DDL/DML, `;`, comments, `UNION` | P | **P** | **P** | **P — excellent errors** (§6) |
| AC8 | Blocked-table restriction on `rating_detail` | P | P | P | **P — best error in the group** |
| AC9 | **No raw SQL, stack traces, internal paths** | **F** | **F** | **F** | **F — unchanged, and systemic** (§3, §7) |
| AC10 | `health_check` returns build and uptime | P | P | P | **P** — 0.9.7 healthy |
| AC11 | `smpublic_main_v3` (O10) — file a defect if non-functional | Partial — never filed | **F** | **F** | **F — unchanged, still never filed** (§8) |

**Consolidated verdict: FAIL**, unchanged.

---

## 3. [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) — reproduced on both clients, leaking more than recorded

`describe_table(db_name: "solovis", table_name: "not_a_real_table")` — both clients:

| Observation | Detail |
|---|---|
| Outer envelope | **`status: "success"`**, with the exception object as the only "row" |
| Message | `Table 'mongodb.solovis.not_a_real_table' does not exist` |
| Stack | **21 frames** · `io.trino.spi.TrinoException` |
| **Fingerprint** | `io.trino.$gen.Trino_475____20260818_085524_2` → **Trino version 475**, build **2026-08-18 08:55:24** |

Three things here go beyond cycle 1's record, and both testers flagged all three:

1. **The envelope says `status: "success"`.** A table-not-found is reported as a *successful* call. An agent checking `status` proceeds as if it received schema data. Cycle 1 described this as a leak; it is also a **misclassified response** (**ENV-2**).
2. **Trino version and build date are disclosed** — precise engine fingerprinting, not previously noted, and exactly what a scan against known CVEs starts from.
3. `mongodb.solovis.not_a_real_table` confirms the catalog engine and naming, as recorded before.

Cycle 1's escalation disposition still holds — **no credentials or connection strings** appear, so this stays S2 rather than firing the automatic S1 stop. The version disclosure strengthens the case for fixing it.

**Happy path passes on both:** Cursor `solovis.fund_manager` → 78 columns; Claude `ks_model.cambridge_benchmark` → 48 columns.

---

## 4. AC2 — `list_tables` invalid input, unchanged

```json
{"status": "error", "error": "unhashable type: 'dict'"}
```

A raw Python `TypeError`, verbatim, on both clients. It names no parameter, describes no problem the caller can act on, and is indistinguishable from a server fault.

Cycle 1 deferred it at triage and **no bug was filed**. Two cycles on, still unfiled, still reproducing. Same class as [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) and should ride along with it.

**Happy path passes:** `list_tables("gend_ks_db")` → 29 tables on both clients. Minor cosmetic note from both: table names come back doubly-quoted (`"\"rating_detail\""`), which a consumer must strip.

---

## 5. [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) — Cursor's test settles it

My half reproduced this on `ks_model.cambridge_benchmark` with a filter, and had to argue **inferentially** that the underlying set exceeded 1000 rows (the returned page spanned only 3 of the asset classes present).

**Cursor's test removes the inference.** `get_data(db_name: "solovis", table_name: "fund_ror")` — **no filter at all**:

```json
"row_limit": 1000, "row_count": 1000, "truncated": false
```

```sql
SELECT * FROM (SELECT * FROM fund_ror) AS _mcp_cap LIMIT 1000
```

An unfiltered `SELECT *` on a monthly-returns table returning exactly 1000 rows is capped by definition. `truncated: false` is simply wrong. **Use the `fund_ror` case when verifying the fix** — it is cleaner than the filtered one.

[KS-1093](https://gendvn.atlassian.net/browse/KS-1093) also stands: the cap is on **rows, not bytes**. Claude measured 1000 rows × 48 columns = **2.0 MB** in one response.

---

## 6. What this group does well — unchanged, and confirmed by both

**Blocked table (AC8),** verbatim on both clients:

```
get_data cannot query rating_detail; use get_rating_details (per id)
or list_rating_details_by_user (all rows for a user).
```

Names the restriction and **both** sanctioned alternatives. An agent recovers from this without a human.

**Filter validation (AC7).** Between them the testers exercised `;`, `--` comments, `UNION` and `INSERT` — all rejected cleanly, each message naming the specific rule broken *and* restating the whole rule. Both submitted these as ordinary invalid input per plan §2.2; **no bypass payloads were crafted by either tester.**

> **Minor variance to confirm.** The two halves record slightly different wording for the semicolon rejection — Claude captured *"filter_cond is not allowed to contain semicolon (no stacked statements). Use a single-table boolean predicate only…"*; Cursor recorded *"filter_cond must not contain a semicolon (stacked statements are blocked). Use only a single-table boolean predicate…"*. Almost certainly paraphrase in one report rather than two different server messages, but it is the only textual difference between the halves and is flagged rather than silently reconciled.

This matters for the story's shape: the same tool that leaks a 21-frame Java stack on a typo'd table name has the best-written validation errors in the catalog. Error handling was not overlooked — **unhandled exception paths fall through to the raw engine.**

---

## 7. SQL echo is systemic — both clients

NEW-23 records `query_fund_manager` echoing generated SQL on success. Both testers confirm it is **every datalake tool**:

| Tool | Echoed |
|---|---|
| `show_schemas` | `"sql": "SHOW SCHEMAS"` |
| `list_tables` | `"sql": "SHOW TABLES"` |
| `describe_table` | `"sql": "DESCRIBE not_a_real_table"` |
| `get_data` | `"sql": "SELECT * FROM (…) AS _mcp_cap LIMIT 1000"` |
| `query_fund_manager` | full `SELECT … WHERE fund_id IN ('500') LIMIT 2` |

The `get_data` echo is the most revealing — it exposes the **cap-wrapping strategy** (`_mcp_cap`), telling a caller exactly how their predicate is embedded and where the cap applies.

Not a vulnerability on its own; the validators reject what would matter. It should be **one decision across all five tools**, not a `query_fund_manager` quirk.

---

## 8. O10 / `smpublic_main_v3` — unchanged, still unfiled

```
Working outside of request context.

This typically means that you attempted to use functionality that needed
an active HTTP request. Consult the documentation on testing for
information about how to avoid this problem.
```

Verbatim Flask framework text on both clients, including its advice to *"consult the documentation on testing"* — guidance aimed at a developer writing unit tests, surfaced to an MCP caller.

The tool takes no parameters, is advertised in the catalog, and cannot work over MCP by construction. **AC11 requires a defect for exactly this** and it was never filed in cycle 1. Still true.

---

## 9. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **KS-1095 / NEW-16** | `describe_table` → 21-frame Trino stack, MongoDB prefix, **Trino 475 + build stamp**, under `status: "success"` | **High** | Both | **Unfixed; leaks more than recorded** |
| **LIST-1** | `list_tables` invalid → raw `"unhashable type: 'dict'"` | Medium | Both | **Unchanged, still no ticket** |
| **ENV-2** | Not-found returned as `status: "success"` with the exception as data | Medium | Both | **New framing** |
| **KS-1092 / NEW-17** | `truncated: false` at the row cap — proven on unfiltered `fund_ror` | Medium | Both | **Unfixed** |
| **KS-1093** | Cap on rows, not bytes — 2.0 MB single response | Medium | Claude | **Unfixed** |
| **NEW-23-EXT** | SQL echo on all five datalake tools, incl. `_mcp_cap` wrap | Low–Medium | Both | **Generalised** |
| **O10** | `smpublic_main_v3` non-functional, raw Flask text | Medium | Both | **Unchanged, still never filed** |

---

## 10. A session note worth carrying to KS-1070

Cursor records that **MCP auth dropped mid-pass at ~18:28 UTC** and had to be re-authenticated via `mcp_auth`, with probes before and after agreeing. This is the third independent observation of the session-durability defect in this cycle — Claude's connector expired at 16:18 UTC the same day, and [KS-1070](https://gendvn.atlassian.net/browse/KS-1070)'s retest documents eight consecutive cold-start rejections. It affects both clients on both transports.

---

## 11. Recommendation

| Question | Answer |
|---|---|
| Does KS-1078 pass? | **No — FAIL**, unchanged |
| Client divergence? | **None** — one minor message-wording variance flagged in §6 |
| Anything fixed? | **No.** Nothing regressed either |

### Next steps

1. **Fix at the exception boundary, not per message.** One catch-and-map addresses KS-1095, LIST-1, ENV-2 and O10 — and the house format already exists in this same file's filter validators.
2. **[KS-1095](https://gendvn.atlassian.net/browse/KS-1095) stays open**, updated with the Trino version disclosure and the `status: "success"` misclassification.
3. **File LIST-1 and O10.** Two cycles, no tickets, and AC11 explicitly requires the latter.
4. **Fix [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) using the `fund_ror` case** — unfiltered, unambiguous.
5. **Decide SQL echo once**, across all five tools.

---

## 12. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| KS-1093 payload measurement | `KS-1071 2nd Test Result.md` §7 |
| `query_fund_manager` SQL echo | `KS-1076 2nd Test Result.md` §10 |
| 1st cycle | `Aloha Server/Test Result/KS-1078 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1078 — read-only |

**Redaction:** no credentials, connection strings or personal data appear in either half or this consolidation. Invalid `filter_cond` inputs were submitted as ordinary bad input per plan §2.2; **neither tester crafted bypass payloads.**

---

# Part 2 — Claude Code half (raw evidence)

# KS-1078 2nd Test — Claude Result — Datalake introspection and query tools

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:46–16:47 UTC
> **Tools:** `show_schemas`, `list_tables`, `describe_table`, `get_data`, `health_check`, `get_user_info`, `smpublic_main_v3`
> **Jira:** read-only this pass
> **Status:** **FAIL** — unchanged. [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) reproduces and now leaks **more** than cycle 1 recorded

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | `show_schemas` returns a schema list | P | **P** — 8 schemas |
| AC2 | `list_tables` valid ok; **invalid → clear error, not raw DB error** | **F** | **F — unchanged.** Still `"unhashable type: 'dict'"` |
| AC3 | `describe_table` valid ok; **invalid → clear error** | **F** | **F — unchanged and worse** (§2) |
| AC4 | `get_data` happy path respects the 1000-row cap | P | **P** — cap enforced; `truncated` still lies ([KS-1092](https://gendvn.atlassian.net/browse/KS-1092)) |
| AC5 | `filter_cond` omitted does not return an unbounded set beyond the cap | P | **P** |
| AC6 | Empty-string `filter_cond` treated as no filter, cap not bypassed | P | **P** |
| AC7 | `get_data` rejects DDL/DML, `;`, comments, `UNION` | P | **P — and the errors are excellent** (§4) |
| AC8 | Blocked-table restriction on `rating_detail` enforced | P | **P — best error in this group** (§4) |
| AC9 | **No response contains raw SQL, stack traces, internal paths** | **F** | **F — unchanged, and systemic** (§2, §5) |
| AC10 | `health_check` returns build version and uptime | P | **P** — 0.9.7, uptime 720,063 s |
| AC11 | `smpublic_main_v3` (O10) — call and record; file a defect if non-functional | Partial — **never filed** | **F — unchanged, still never filed** (§6) |

**Story verdict: FAIL**, unchanged.

---

## 2. [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) — reproduces, and leaks more than recorded

`describe_table(db_name: "solovis", table_name: "not_a_real_table")`:

```json
{"status": "success",
 "data": {"sql": "DESCRIBE not_a_real_table", "row_count": 1,
   "rows": [{"message": {"message": "line 1:1: Table 'mongodb.solovis.not_a_real_table' does not exist",
     "errorCode": 46, "errorName": "TABLE_NOT_FOUND",
     "failureInfo": {"type": "io.trino.spi.TrinoException",
       "stack": ["io.trino.sql.analyzer.SemanticExceptions.semanticException(SemanticExceptions.java:58)",
                 "io.trino.sql.rewrite.ShowQueriesRewrite$Visitor.visitShowColumns(ShowQueriesRewrite.java:465)",
                 "io.trino.execution.SqlQueryExecution.analyze(SqlQueryExecution.java:285)",
                 "io.trino.$gen.Trino_475____20260818_085524_2.call(Unknown Source)",
                 "com.google.common.util.concurrent.InterruptibleTask.run(InterruptibleTask.java:74)",
                 "java.base/java.lang.Thread.run(Thread.java:1447)"]}}}]}}
```

21 stack frames in total. Three things here go beyond what cycle 1 recorded:

1. **The envelope says `status: "success"`.** A table-not-found is reported as a *successful* call whose single row is an exception object. An agent checking `status` proceeds as if it received schema data. Cycle 1 described this as a leak; it is also a **misclassified response**.

2. **`io.trino.$gen.Trino_475____20260818_085524_2`** discloses the **Trino major version (475)** and a **build timestamp of 2026-08-18 08:55:24**. That is version-and-patch-level fingerprinting of the query engine, not previously noted.

3. **`mongodb.solovis.not_a_real_table`** confirms the catalog engine and the catalog→schema→table naming, as recorded before.

The escalation disposition from cycle 1 still holds — **no credentials or connection strings** appear, so this remains S2 rather than an automatic S1 stop. But the Trino version disclosure strengthens the case for fixing it: a precise engine version is exactly what a scan against known CVEs starts from.

---

## 3. AC2 — `list_tables` invalid input, unchanged

```json
{"status": "error", "error": "unhashable type: 'dict'"}
```

A raw Python `TypeError` verbatim. It names no parameter, describes no problem the caller can act on, and would be indistinguishable to an agent from a server fault.

Cycle 1 deferred this at triage and **no bug was filed**. Two cycles on, it is still unfiled and still reproducing. It is the same class as [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) and should ride along with it.

**Happy path passes:** `list_tables("gend_ks_db")` → 29 tables. Minor cosmetic note — table names are returned as doubly-quoted strings (`"\"rating_detail\""`), which a consumer must strip.

---

## 4. What this group does well

Two of the best errors in the whole catalog are here, and both are unchanged:

**Blocked table (AC8):**
```
"get_data cannot query rating_detail; use get_rating_details (per id)
 or list_rating_details_by_user (all rows for a user)."
```
Names the restriction, and names **both** sanctioned alternatives. An agent can recover from this without a human.

**Filter validation (AC7):**
```
"filter_cond is not allowed to contain semicolon (no stacked statements).
 Use a single-table boolean predicate only (no comments, semicolons, or UNION/DDL/DML)."

"filter_cond is not allowed to contain UNION.
 Use a single-table boolean predicate only (no comments, semicolons, or UNION/DDL/DML)."
```
States which rule was broken *and* restates the whole rule. Both submitted as ordinary invalid input per plan §2.2 — **no bypass payloads were crafted**.

This matters for the story's overall shape: the same tool that leaks a 21-frame Java stack on a typo'd table name has the best-written validation errors in the catalog. The problem is not that error handling was never considered — it is that unhandled exception paths fall through to the raw engine.

---

## 5. SQL echo is systemic, not just `query_fund_manager`

NEW-23 records `query_fund_manager` echoing its generated SQL in the success payload. That is not confined to one tool — **every datalake tool does it**:

| Tool | Echoed field |
|---|---|
| `show_schemas` | `"sql": "SHOW SCHEMAS"` |
| `list_tables` | `"sql": "SHOW TABLES"` |
| `describe_table` | `"sql": "DESCRIBE not_a_real_table"` |
| `get_data` | `"sql": "SELECT * FROM (SELECT * FROM cambridge_benchmark WHERE (…)) AS _mcp_cap LIMIT 1000"` |
| `query_fund_manager` | `"sql": "SELECT fund_id, asset_class_0 FROM fund_manager WHERE fund_id IN ('500') LIMIT 2"` |

The `get_data` echo is the most revealing — it exposes the **wrapping strategy** (`SELECT * FROM (…) AS _mcp_cap LIMIT 1000`), which tells a caller exactly how their predicate is embedded and where the cap is applied.

None of this is a vulnerability on its own; the validators reject the things that would matter. It should be scoped as one decision — *do these tools echo SQL or not?* — rather than treated as a `query_fund_manager` quirk.

---

## 6. O10 / `smpublic_main_v3` — unchanged, still unfiled

```
"Working outside of request context.

This typically means that you attempted to use functionality that needed
an active HTTP request. Consult the documentation on testing for
information about how to avoid this problem."
```

Verbatim Flask framework text, including its advice to *"consult the documentation on testing"* — guidance aimed at a developer writing unit tests, surfaced to an MCP caller.

The tool takes no parameters, is advertised in the catalog, and cannot work over MCP by construction. AC11 says *"If non-functional over MCP, file a defect."* It was confirmed non-functional in cycle 1 and **the defect was never filed**. That remains true.

---

## 7. [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) — unfixed

Established on 2026-08-21 during the [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) retest and not re-run here to avoid a second 2 MB response:

```json
"row_limit": 1000, "row_count": 1000, "truncated": false
```

on a query whose returned page spanned only 3 of the asset classes and 10 of the geographies present in the table. The row cap is enforced correctly; the completeness flag misreports a capped page as complete.

[KS-1093](https://gendvn.atlassian.net/browse/KS-1093) also stands — the cap is on **rows, not bytes**, and 1000 rows × 48 columns produced 2.0 MB in one response.

---

## 8. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **KS-1095** | `describe_table` invalid table → 21-frame Trino/Java stack, MongoDB catalog prefix, **Trino version 475 + build stamp**, under `status: "success"` | **High** | **Unfixed; leaks more than recorded** |
| **LIST-1** | `list_tables` invalid `db_name` → raw `"unhashable type: 'dict'"` | Medium | **Unchanged, still no ticket after two cycles** |
| **ENV-2** | `describe_table` reports a not-found as `status: "success"` with the exception as a data row | **Medium** | **New framing** |
| **KS-1092** | `truncated: false` at the row cap | Medium | **Unfixed** |
| **KS-1093** | Cap is on rows, not bytes — 2.0 MB single response | Medium | **Unfixed** |
| **NEW-23-EXT** | SQL echo present on **all five** datalake tools, including `get_data`'s cap-wrapping strategy | Low–Medium | **Generalised** |
| **O10** | `smpublic_main_v3` non-functional over MCP, raw Flask text | Medium | **Unchanged, still never filed** |

---

## 9. Verdict

**FAIL**, unchanged.

Nothing in this group regressed, and nothing was fixed. The two defects that failed the story in cycle 1 — [KS-1095](https://gendvn.atlassian.net/browse/KS-1095)'s stack-trace leak and the `list_tables` raw Python error — both reproduce exactly, and the KS-1095 payload turns out to carry more infrastructure detail than was originally captured, including the query engine's version and build date.

The group is genuinely split. Its *designed* error paths are the best in the catalog: the blocked-table message names both alternatives, and the filter validators state which rule was broken and then restate the rule. Its *undesigned* paths hand back whatever the engine threw — a Java stack trace, a Python `TypeError`, a Flask testing hint. Every failure in this story is on the second kind of path, which suggests one fix rather than four: catch at the boundary and map to the house error format that the same file already demonstrates.

### Recommended next steps

1. **[KS-1095](https://gendvn.atlassian.net/browse/KS-1095) stays open**, updated with the Trino version disclosure and the `status: "success"` misclassification.
2. **File LIST-1** — two cycles unfiled, same root cause class as KS-1095.
3. **File O10** — AC11 has required this since cycle 1.
4. **Decide SQL echo once**, across all five tools, rather than per-tool.
5. [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) and [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) both unchanged.

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| KS-1092 / KS-1093 evidence | `KS-1071 2nd Test Result.md` §7 · `Test Guide/02_Aloha_MCP_Tool_Reference.md` §7 |
| `query_fund_manager` SQL echo | `KS-1076 2nd Test Result.md` §8 |
| 1st cycle | `Aloha Server/Test Result/KS-1078 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1078 (read-only) |

**Redaction:** no credentials, connection strings or personal data appear in this report or were returned by any call. Invalid `filter_cond` inputs were submitted as ordinary bad input per plan §2.2; **no bypass payloads were crafted**.

---

# Part 3 — Cursor half (raw evidence)

# KS-1078 Cursor Result — Verify the datalake introspection and query tools (2nd test)

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:43–18:30 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **FAIL** — NEW-16 stack leak + misclassified success; NEW-17 truncated flag; O10 Flask leak — all unchanged vs Claude 2nd

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| `show_schemas` | **P** | 8 schemas; echoes `"sql": "SHOW SCHEMAS"` |
| `list_tables` valid | **P** | `gend_ks_db` → 29 tables (names doubly-quoted) |
| `list_tables` invalid | **F** | `"unhashable type: 'dict'"` raw Python |
| `describe_table` valid | **P** | `solovis.fund_manager` → 78 columns |
| `describe_table` invalid (NEW-16) | **F** | Trino/Java stack under `status:"success"`; MongoDB prefix; Trino **475** + build stamp |
| `get_data` happy / cap | **P** | Cap enforced; filter path OK |
| `get_data` truncated flag (NEW-17) | **F** | `fund_ror`: `row_count:1000`, **`truncated:false`** |
| Empty `filter_cond` | **P** | Treated as no filter; still capped (`fund_manager` 696 rows) |
| DDL / `;` / `--` / `UNION` / `INSERT` reject | **P** | Clear, agent-friendly messages |
| Block `rating_detail` | **P** | Best-in-catalog recovery text |
| No stacks / infra in responses | **F** | NEW-16 + SQL echo on all datalake tools |
| `health_check` | **P** | **0.9.7**, healthy |
| `smpublic_main_v3` (O10) | **F** | Flask “Working outside of request context” |

**Overall:** **FAIL** — unchanged vs 1st cycle and Claude 2nd; designed validators excellent, undesigned paths still leak.

---

## Environment

| Item | Value |
|---|---|
| `health_check` | healthy · **0.9.7** · uptime ~724,721–727,523 s |
| `get_user_info` | **O4 still Fail** — `"No user email found in request headers."` |
| Session note | MCP auth dropped mid-pass (~18:28 UTC); re-authed via `mcp_auth`; probes before/after agree |
| Cross-ref | Claude 2nd (`KS-1078 2nd Test Result.md`) — same FAIL shape |

---

## Acceptance criteria — 2nd test

| # | Criterion | Result |
|---|---|---|
| AC1 | `show_schemas` returns schema list | **P** — 8 schemas |
| AC2 | `list_tables` valid ok; invalid → clear error | **P** / **F** — invalid still `"unhashable type: 'dict'"` |
| AC3 | `describe_table` valid ok; invalid → clear error | **P** / **F** — NEW-16 (KS-1095) |
| AC4 | `get_data` respects 1000-row cap | **P** |
| AC5 | Omit `filter_cond` does not bypass cap | **P** |
| AC6 | Empty-string `filter_cond` = no filter, cap held | **P** |
| AC7 | Reject DDL/DML, `;`, comments, `UNION` | **P** — `;`, `--`, `UNION`, `INSERT` all rejected cleanly |
| AC8 | Block `rating_detail` | **P** |
| AC9 | No raw SQL / stacks / internal paths in responses | **F** — stack leak + SQL echo |
| AC10 | `health_check` version + uptime | **P** |
| AC11 | `smpublic_main_v3` / O10 | **F** — non-functional over MCP |

---

## NEW-16 / KS-1095 — `describe_table` stack leak (reproduced)

Call: `describe_table(db_name="solovis", table_name="not_a_real_table")`

| Observation | Detail |
|---|---|
| Outer envelope | **`status: "success"`** with exception object as the only row |
| Message | `Table 'mongodb.solovis.not_a_real_table' does not exist` |
| Stack | **21** frames · `io.trino.spi.TrinoException` |
| Fingerprint | `io.trino.$gen.Trino_475____20260818_085524_2` → Trino **475**, build **2026-08-18 08:55:24** |
| Severity | **S2 High** (infra disclosure; no credentials) |

Matches Claude 2nd; still unfixed.

---

## NEW-17 — `truncated: false` at row cap (reproduced)

`get_data(db_name="solovis", table_name="fund_ror")`:

```json
"row_limit": 1000, "row_count": 1000, "truncated": false
```

Cap works; completeness flag lies. SQL echo also exposes wrap strategy:

`SELECT * FROM (SELECT * FROM fund_ror) AS _mcp_cap LIMIT 1000`

---

## What works well (unchanged)

**Blocked table (verbatim):**
```
get_data cannot query rating_detail; use get_rating_details (per id)
or list_rating_details_by_user (all rows for a user).
```

**Filter validators** (Cursor exercised `;`, `--`, `UNION`, `INSERT`):
```
filter_cond must not contain a semicolon (stacked statements are blocked).
Use only a single-table boolean predicate (no comments, semicolons, or UNION/DDL/DML).
```
(and parallel messages naming `UNION` / `INSERT` / SQL line comments)

---

## O10 — `smpublic_main_v3`

```
Working outside of request context.

This typically means that you attempted to use functionality that needed
an active HTTP request. Consult the documentation on testing for
information about how to avoid this problem.
```

Zero-param catalog tool; still non-functional over MCP; still unfiled per AC11.

---

## Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **NEW-16 / KS-1095** | Invalid `describe_table` → Trino stack + MongoDB catalog + version/build under `success` | **High** | Unfixed |
| **LIST-1** | Invalid `list_tables` → `"unhashable type: 'dict'"` | Medium | Unfixed, no ticket |
| **ENV-2** | Not-found reported as `status:"success"` | Medium | Unfixed |
| **NEW-17 / KS-1092** | `truncated:false` at 1000-row ceiling | Medium | Unfixed |
| **NEW-23-EXT** | SQL echo on datalake tools (incl. `_mcp_cap` wrap) | Low–Medium | Unchanged |
| **O10** | `smpublic_main_v3` Flask leak | Medium | Unfixed, no ticket |

---

## Recommendation

- Keep KS-1078 **FAIL**.  
- Sanitize introspection exception boundary (same house format as filter validators).  
- Fix `truncated` when `row_count == row_limit`.  
- File LIST-1 and O10 if still untracked.  
- No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| Claude 2nd | `Aloha Server/Test Result/2nd Test/KS-1078 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1078 1st Test Result.md` |
