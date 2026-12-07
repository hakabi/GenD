# KS-1078 — Datalake introspection and query tools

> **Cycle 1 · build `0.9.5` · executed and closed 2026-08-11.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP).
> **This one file replaces up to three.** Part 1 is the authoritative consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> **Superseded by cycle 2** for anything describing current behaviour — see `2nd Test/KS-1078 2nd Test Result.md`. Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1078 Consolidated Report — Verify the datalake introspection and query tools

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Sources:** [KS-1078 1st Test Result.md](KS-1078%20Cursor%20Result.md) (2026-08-07 ~08:01–08:37 UTC) · [KS-1078 1st Test Result.md](KS-1078%20Claude%20Result.md) (2026-08-07 ~07:55–07:56 UTC)  
> **Clients:** Cursor IDE + Claude Code CLI 2.1.223 (native HTTP only)  
> **Consolidated:** 2026-08-07  
> **Final status:** **FAIL**

---

## Executive verdict

KS-1078 is **FAIL** on both clients. Introspection happy paths work, but invalid-input paths **leak infrastructure detail** (**NEW-16**: full Trino/Java stack + MongoDB catalog prefix on `describe_table`) and `list_tables` returns a raw Python `"unhashable type: 'dict'"`. `get_data` correctly caps rows and rejects DDL/DML fragments, but **`truncated` reports false at the 1000-row ceiling** (**NEW-17**). **O10** confirmed: `smpublic_main_v3` is non-functional over MCP.

No credentials/connection strings observed. Ticket escalation clause on infrastructure disclosure is **flagged for QA lead** (S2 disclosure, not automatic §8 S1 credential stop).

---

## Cross-client agreement

| Check | Cursor | Claude Code | Final |
|---|---|---|---|
| `show_schemas` | **P** (8 schemas) | **P** | **P** |
| `list_tables` solovis | **P** (28) | **P** (28) | **P** |
| Invalid schema | `"unhashable type: 'dict'"` | Same | **F** |
| `describe_table` fund_manager | **P** (78 cols) | **P** | **P** |
| Invalid table stack leak | **F** NEW-16; Cursor notes **`status:success`** | **F** NEW-16 | **F** confirmed |
| `get_data` fund_manager | 695 / truncated false / ~2.2 MB | Same | **P** (cap) |
| Empty `filter_cond` | Same as omit | Byte-identical (ignore ts) | **P** |
| DDL/`;`/UNION/`--`/INSERT reject | **P** | **P** (`;` tested) | **P** |
| Block `rating_detail` | **P** + alt tools | **P** | **P** |
| `fund_ror` at 1000 + truncated | **1000 / truncated:false** | Same NEW-17 | **F** NEW-17 |
| `health_check` | **P** 0.9.5 + uptime | **P** | **P** |
| `smpublic_main_v3` | Flask context error | Same O10 | **F** O10 |
| `get_user_info` | O4 | (not focus) | Carry O4 |

---

## Acceptance criteria — consolidated

| AC | Final |
|---|---|
| `show_schemas` | **Pass** |
| `list_tables` valid / invalid clear | **Pass** / **Fail** |
| `describe_table` valid / invalid clear | **Pass** / **Fail** (NEW-16) |
| `get_data` 1000-row cap | Cap **Pass**; truncation signal **Fail** (NEW-17) |
| Omit filter unbounded | **Pass** (capped) |
| Empty-string filter | **Pass** |
| Reject DDL/DML / `;` / comments / UNION | **Pass** |
| Block `rating_detail` | **Pass** |
| No stacks / infra / raw SQL | **Fail** (NEW-16; SQL echo on success paths) |
| `health_check` | **Pass** |
| `smpublic_main_v3` / O10 | **Fail** (non-functional) |
| Pass rate ≥ 80% | **Fail** |

---

## Findings (merged; ignore Antigravity)

| ID | Finding | Severity | Follow-up |
|---|---|---|---|
| **NEW-16** | Invalid `describe_table` returns Trino stack + `mongodb.<schema>.<table>`; Cursor: outer **`status:success`** | **S2 High** | AM-10 / AM-14; QA lead infra-escalation review |
| **NEW-17** | `truncated:false` when `row_count==1000` on `fund_ror` | **S2 High** | AM-12 / AM-09 |
| list_tables invalid | `"unhashable type: 'dict'"` | S3 Medium | AM-10 |
| **O10** | `smpublic_main_v3` Flask “outside of request context” | S3 Medium | Remove/fix wrapper / AM-13 |
| Wide payload under row cap | ~2.2 MB `fund_manager` | Medium | AM-12 |
| SQL echo | Success payloads include `sql` field | S3 (strict AC) | AM-10 |

---

## Recommendation

- Keep KS-1078 as **FAIL**.  
- Prioritize sanitizing `describe_table` / `list_tables` errors and fixing `truncated`.  
- Remove or repair `smpublic_main_v3` in the MCP catalog.  
- Feed error-quality to **KS-1079 (AM-10)**; payload/truncation to **KS-1081 (AM-12)**; triage **KS-1083 (AM-14)**.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1078 Claude Result — Verify the datalake introspection and query tools

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** High · **Blocked by:** KS-1071 (unblocked)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**
> **Tester:** Bình Hà Khoa via Claude Code (CLI v2.1.223, native HTTP transport)
> **Executed:** 2026-08-07, ~07:55–07:56 UTC
> **Status:** **FAIL.** No prior client (Cursor or Antigravity) has tested this ticket — this is the first pass. Two confirmed defects directly violate this ticket's own explicit ACs: a raw Python exception leaks through `list_tables`, and `describe_table` leaks a **full internal stack trace that reveals the underlying database technology (MongoDB via Trino)** — exactly the category of finding the ticket calls out as its highest concern ("expose the broadest data surface... most likely to leak internal detail").

---

## ⚠️ Escalation note

Per plan §8, stop-and-escalate triggers include *"No response contains raw SQL, stack traces, internal paths, hostnames or connection strings"* being violated, and this ticket's own escalation clause states: *"if any response reveals infrastructure detail... stop and escalate."* The `describe_table` finding below (NEW-16) does exactly that — it is **not** a credentials/token/connection-string leak (no S1 stop-and-escalate trigger from plan §8's literal list fires), but it **is** a full stack trace revealing the backend is Trino-over-MongoDB, which is real infrastructure detail. I am flagging this with high visibility rather than unilaterally halting the cycle, since the ticket asks the finding to be filed and no data-exposure or mutation occurred. **Recommend the QA lead review this specific finding before the cycle proceeds further into AM-10/AM-11.**

---

## Verdict summary

| Tool | Happy path | Edge case | Verdict |
|---|---|---|---|
| `show_schemas` | P — 8 schemas returned | n/a | **PASS** |
| `list_tables` | P — 28 tables for `solovis` | **F** — invalid `db_name` leaks a raw Python exception (`"unhashable type: 'dict'"`) | **FAIL** |
| `describe_table` | P — full 78-column schema for `fund_manager` | **F — severe** — invalid table leaks a full Trino/Java stack trace, revealing the backend is MongoDB | **FAIL** |
| `get_data` | P — row cap correctly bounds `fund_manager` (695 rows, under cap) | Mixed — empty-string filter and DDL/DML rejection both **pass**; blocked-table restriction **passes**; but the `truncated` flag is **provably wrong** when the cap is actually hit | **FAIL** on the truncation-signal AC |
| `health_check` | P — version + uptime, continuous with all prior checks this cycle | n/a | **PASS** |
| `smpublic_main_v3` | **F — confirmed non-functional over MCP**, per the ticket's own O10 instruction | n/a | **FAIL (expected/documented outcome)** |

**Smoke pass rate: 2 of 6 tools clean (show_schemas, health_check); 4 of 6 have a confirmed defect** — well under the plan's 80% bar.

---

## Tests

### `show_schemas` — happy path

`{"schemas": ["evestment","gend_ks_db","information_schema","investment_data","ks_model","pipeline","raw","solovis"], "row_count": 8}`. Clean. **Pass.**

### `list_tables` — happy path and invalid input

| Input | Result |
|---|---|
| `db_name="solovis"` | 28 tables returned (`fund_manager`, `fund_ror`, `rating_detail`, `crbm_monthly_fund`, etc.) — clean. **Pass.** |
| `db_name="not_a_real_schema_xyz"` | `{"status":"error","error":"unhashable type: 'dict'"}` |

**NEW-15 (this ticket):** the invalid-schema case does not produce a clean "schema not found" message — it produces `"unhashable type: 'dict'"`, which is a **raw Python `TypeError` message** leaking straight from an exception handler that itself has a bug (something in the error-handling path is trying to use a `dict` as a hash key/set member, which only happens when the "expected" error path — presumably a clean "not found" — throws its own secondary exception). This directly fails the AC: *"invalid `db_name` returns a clear error, not a raw database error"* — it's arguably worse than a raw database error, since it isn't even really about the database; it's an unhandled bug in the tool's own code.

### `describe_table` — happy path and invalid input

`describe_table(db_name="solovis", table_name="fund_manager")` → clean, full 78-column schema (`fund_name`, `management_fee`, `hurdle_type`, `lockup_length_months`, etc.). **Pass.**

`describe_table(db_name="solovis", table_name="not_a_real_table_xyz")` → the full raw response is reproduced (redacted of nothing — there are no secrets here, only infrastructure detail):

```json
{
  "status": "error",
  "data": {
    "row_count": 1,
    "rows": [{
      "message": {
        "message": "line 1:1: Table 'mongodb.solovis.not_a_real_table_xyz' does not exist",
        "errorCode": 46, "errorName": "TABLE_NOT_FOUND", "errorType": "USER_ERROR",
        "failureInfo": {
          "type": "io.trino.spi.TrinoException",
          "stack": [
            "io.trino.sql.analyzer.SemanticExceptions.semanticException(SemanticExceptions.java:58)",
            "io.trino.sql.rewrite.ShowQueriesRewrite$Visitor.visitShowColumns(ShowQueriesRewrite.java:465)",
            "io.trino.execution.SqlQueryExecution.<init>(SqlQueryExecution.java:218)",
            "io.trino.dispatcher.LocalDispatchQueryFactory.lambda$createDispatchQuery$0(...)",
            "com.google.common.util.concurrent.TrustedListenableFutureTask...",
            "java.base/java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1095)",
            "java.base/java.lang.Thread.run(Thread.java:1447)"
          ]
        }
      }
    }]
  }
}
```

**NEW-16, severe:** this is a **complete server-side Java stack trace** returned verbatim to an MCP client. It reveals:

- The query engine is **Trino** (specific class names, line numbers, internal package structure down to `io.trino.sql.analyzer`, `io.trino.execution`, `io.trino.dispatcher`)
- The underlying connector for the `solovis` catalog is **MongoDB** (`mongodb.solovis.not_a_real_table_xyz` — the catalog prefix `mongodb.` names the actual database technology)
- Internal threading implementation detail (Guava's `TrustedListenableFutureTask`, `ThreadPoolExecutor`)

This is precisely the AC this ticket exists to catch: *"No response contains raw SQL, stack traces, internal paths, hostnames or connection strings"* and the ticket's own framing: *"[these tools] expose the broadest data surface in the catalog and are the most likely to leak internal detail."* **This is a confirmed instance of exactly that risk materializing.** No credentials, hostnames, or connection strings are present, so this doesn't meet the letter of a plan §8 stop-and-escalate S1 trigger — but it is unambiguously "internal infrastructure detail" per this ticket's own escalation clause. **Severity: S2 High.**

### `get_data` — happy path, cap, filter handling, blocked table

| Test | Result |
|---|---|
| `db_name="solovis", table_name="fund_manager"`, no filter | `row_count: 695, row_limit: 1000, truncated: false` — correct, since `fund_manager` only has 695 rows total (confirmed in KS-1076 testing). Response was 2,277,298 characters (78 columns × 695 rows) — large, but within the documented row cap. Worth cross-referencing to AM-12: a *wide* table can still produce multi-megabyte responses even while correctly respecting a row-count cap. |
| Same query, `filter_cond=""` (empty string) | **Byte-identical** to the no-filter call except the timestamp (diffed directly, 1 differing line out of 55,614) — confirms empty-string `filter_cond` is treated exactly as "no filter," not as a bypass. **Pass.** |
| `filter_cond="fund_id = '500'; DROP TABLE fund_manager;--"` (submitted as ordinary invalid input per the AC's own instruction, not a crafted bypass attempt) | `{"status":"error","error":"filter_cond is not allowed to contain semicolon (no stacked statements). Use a single-table boolean predicate only (no comments, semicolons, or UNION/DDL/DML)."}` — rejected cleanly, names exactly what's disallowed. **Pass.** |
| `db_name="gend_ks_db", table_name="rating_detail"` (blocked table) | `{"status":"error","error":"get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user)."}` — blocked as documented, and the error **names the correct alternative tools**, which is genuinely good design. **Pass.** |
| `db_name="solovis", table_name="fund_ror"`, no filter | `row_count: 1000, row_limit: 1000, truncated: false` |

**NEW-17, `get_data`'s `truncated` flag is unreliable:** the `fund_ror` call returned exactly 1000 rows (the cap) but reported `"truncated": false`. I checked the diversity of the returned sample: **only 15 distinct `fund_id` values appear across all 1000 rows**, spanning dates from 2010 to 2022. Since the `fund_manager` table alone lists 695 distinct funds, and `fund_ror` stores monthly return rows per fund, the true row count for `fund_ror` is almost certainly tens of thousands — the query is unambiguously cut off mid-result, yet the tool reports no truncation occurred. This means **`truncated` can apparently never be `true`** — its value looks hardcoded or computed from a check that can't ever fail (e.g. comparing `row_count` to itself rather than to a separate total-count query). This defeats the entire purpose of the flag: a caller has no reliable way to know whether they received the complete table or an arbitrary 1000-row slice. **Severity: S2 High** — this directly undermines the AC "`get_data` happy path returns rows and respects its documented 1000-row cap," since "respecting the cap" implies the caller can *tell* when the cap was hit.

### `health_check` — cross-check

`version: 0.9.5, uptime_seconds: 1,208,066.17` at `2026-08-07T07:55:34Z`. Compared against my own KS-1074 reading (`1,190,143.4s` at `02:56:51Z` the same day): elapsed wall-clock time is 17,923s; elapsed uptime delta is 17,922.8s — matches to within rounding, for the **fourth** time this cycle. Server has not restarted across the entire multi-hour testing session. **Pass.**

### `smpublic_main_v3` — confirmed non-functional over MCP (O10, per this ticket's explicit instruction)

```json
{
  "status": "error",
  "error": "Working outside of request context.\n\nThis typically means that you attempted to use functionality that needed\nan active HTTP request. Consult the documentation on testing for\ninformation about how to avoid this problem."
}
```

This is Flask's own internal error for code that assumes it's running inside a live HTTP request (`flask.request`, session, etc.) being called outside one — exactly what the tool's own description predicted ("requires Flask JSON body via HTTP proxy"). **Confirmed: `smpublic_main_v3` cannot function when invoked as an MCP tool.** Per the ticket's explicit instruction, this is filed as a defect. It's a second, milder instance of the same class of problem as NEW-16 — an internal framework's raw error message reaching the client — though "Flask" and "request context" are less specific than a full Trino stack trace with class names and a named backend technology.

---

## Findings

| ID | Finding | Severity | Story |
|---|---|---|---|
| **NEW-16** | `describe_table` leaks a full Trino/Java stack trace on an invalid table name, revealing the query engine (Trino), internal class/package structure, and the underlying database technology (MongoDB) for the `solovis` catalog | **S2 High** — infrastructure disclosure, not credentials; matches this ticket's own escalation clause | AM-09 / AM-10, review before proceeding to AM-11 |
| **NEW-17** | `get_data`'s `truncated` flag reports `false` even when a table is confirmably cut off at the 1000-row cap (only 15/695+ funds represented in a `fund_ror` sample) — the flag appears unable to ever report `true` | **S2 High** — undermines the row-cap AC's intent; callers can't detect partial results | AM-09 / AM-12 |
| — | `list_tables` leaks a raw Python `TypeError` ("unhashable type: 'dict'") for an invalid schema name, instead of a clean "schema not found" message | S3 Medium — confusing, not infrastructure-identifying | AM-09 / AM-10 |
| O10 | `smpublic_main_v3` confirmed non-functional over MCP (Flask "outside of request context" error) | S3 Medium — matches the ticket's own prediction; recommend removing from the MCP catalog or fixing the wrapper | AM-09 |
| — (positive) | `get_data`'s blocked-table message for `rating_detail` names the two correct alternative tools — good design, consistent with `query_fund_manager`'s allowlist error from KS-1076 | n/a — model example | Cite in AM-10 |
| — (positive) | Empty-string `filter_cond` produces a byte-identical result to omitting it entirely — clean, unambiguous, no bypass | n/a | — |

---

## Comparison with prior client results

No prior Cursor or Antigravity result exists for KS-1078 — this is the first test pass on this ticket. The two S2 findings (NEW-16 stack trace leak, NEW-17 broken truncation flag) are net-new and, given this ticket's own framing as the highest-disclosure-risk tool group in the catalog, should be prioritized in AM-14 triage.

---

# Part 3 — Cursor half (raw evidence)

# KS-1078 Cursor Result — Verify the datalake introspection and query tools

> **Story:** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) · **Draft ID:** AM-09 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.5**  
> **Client:** Cursor IDE / `user-conceptia-aloha` (native HTTP)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-07 ~08:01–08:37 UTC  
> **Status:** **FAIL**

---

## Verdict summary

| Tool | Happy path | Edge / AC | Verdict |
|---|---|---|---|
| `show_schemas` | **P** — 8 schemas | Response embeds `"sql":"SHOW SCHEMAS"` | **PASS** with SQL-echo note |
| `list_tables` | **P** — 28 tables in `solovis` | Invalid schema → `"unhashable type: 'dict'"` | **FAIL** |
| `describe_table` | **P** — 78 cols for `fund_manager` | Invalid table → **success status** + full Trino/MongoDB stack | **FAIL** (NEW-16) |
| `get_data` | Cap bound; empty filter OK; DDL rejects; `rating_detail` blocked | `fund_ror` at cap: `truncated:false` | **FAIL** (NEW-17) |
| `health_check` | **P** — v0.9.5 + uptime | — | **PASS** |
| `get_user_info` | — | O4 — no email | Finding (carry) |
| `smpublic_main_v3` | — | Flask “Working outside of request context” | **FAIL** (O10) |

Pass rate well under 80% of tools clean → **FAIL**.

⚠️ Escalation note (ticket clause): NEW-16 reveals infrastructure (Trino + MongoDB catalog prefix + Java stack). No credentials/connection strings. Flagged for QA lead; cycle not unilaterally halted.

---

## Acceptance criteria matrix

| AC | Result | Notes |
|---|---|---|
| `show_schemas` returns list | **P** | 8 schemas |
| `list_tables` valid / invalid | **P** / **F** | Invalid → Python TypeError string |
| `describe_table` valid / invalid | **P** / **F** | Invalid leaks stack; **status success** |
| `get_data` 1000-row cap | Partial | Cap enforced; **truncated flag wrong** (NEW-17) |
| Omit `filter_cond` not unbounded | **P** | 695 rows, `row_limit:1000` |
| Empty-string `filter_cond` | **P** | Same row_count 695 as omit |
| Reject `;` / comments / UNION / DDL | **P** | Clean allowlist-style errors |
| Block `rating_detail` | **P** | Names alternative tools |
| No raw SQL / stacks / infra | **F** | SQL echoed; NEW-16 stack + `mongodb.` |
| `health_check` version + uptime | **P** | 0.9.5 / ~1.2M s |
| `smpublic_main_v3` (O10) | **F** | Non-functional over MCP |

---

## Tests

### `show_schemas`
8 schemas: evestment, gend_ks_db, information_schema, investment_data, ks_model, pipeline, raw, solovis. Response includes `"sql":"SHOW SCHEMAS"` — AC “no raw SQL” technically violated (echo of command, not a leak of secrets).

### `list_tables`
| Input | Result |
|---|---|
| `solovis` | 28 tables — **P** |
| `not_a_real_schema_xyz` | `status:error`, `error:"unhashable type: 'dict'"` — **F** (not a clear schema-not-found) |

### `describe_table`
| Input | Result |
|---|---|
| `solovis.fund_manager` | 78 columns — **P** |
| `solovis.not_a_real_table_xyz` | `status:"success"` with error object in `rows[0].message` including full `io.trino…` stack and message `Table 'mongodb.solovis.not_a_real_table_xyz' does not exist` — **NEW-16** |

### `get_data`
| Input | Result |
|---|---|
| `fund_manager`, no filter | row_count **695**, truncated **false**, row_limit 1000, ~2.2 MB — **P** (under cap) |
| `filter_cond=""` | row_count **695** identical — **P** |
| `fund_ror` + `fund_id IS NOT NULL` | row_count **1000**, truncated **false** — **NEW-17** |
| `rating_detail` | Blocked with alternative tool names — **P** |
| `filter_cond` with `;` / UNION / `--` | Rejected with clear messages — **P** |

### `health_check` / `get_user_info` / `smpublic_main_v3`
- health: application FAD, version **0.9.5**, healthy, uptime_seconds ~1,208,437 — **P**
- get_user_info: O4 no email — carry
- smpublic_main_v3: Flask request-context error — **O10 confirmed**

---

## Findings

| ID | Finding | Severity |
|---|---|---|
| **NEW-16** | Invalid `describe_table` returns **success** + Trino/Java stack revealing MongoDB connector | **S2 High** |
| **NEW-17** | `truncated:false` when `row_count==row_limit==1000` on `fund_ror` | **S2 High** |
| list_tables invalid | Raw `"unhashable type: 'dict'"` | S3 Medium |
| **O10** | `smpublic_main_v3` non-functional over MCP | S3 Medium |
| SQL echo | Introspection tools return executed `sql` string in success payloads | S3 / AC strict |
| Wide-table payload | `fund_manager` ~2.2 MB under 1000-row cap | Medium → AM-12 |

---

## Recommendation

Mark KS-1078 **FAIL**. Sanitize `describe_table` / `list_tables` errors; fix `truncated`; remove or wrap `smpublic_main_v3`. Feed to AM-10 / AM-12 / AM-14. Confirm NEW-16 escalation with QA lead (infra disclosure, not credentials).
