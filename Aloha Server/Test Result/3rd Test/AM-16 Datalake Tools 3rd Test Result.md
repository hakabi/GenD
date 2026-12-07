# AM-16 / AM-17 / AM-18 — Datalake tools, 3rd cycle

**Status: PARTIAL — halted at a validation gap, by instruction.**

| | |
|---|---|
| **Draft IDs** | AM-16 (input validation) · AM-17 (payload + error hygiene) · AM-18 (access scoping) — filed 2026-09-29 as KS-1184 / KS-1185 / KS-1186. **AM-16 re-verified PASS on `0.9.17`, 2026-10-29:** see `Test Result/KS-1184 AM-16 recheck 0.9.17 (2026-10-29).md` |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` — test environment. Production is a separate host, **out of scope by instruction** |
| **Build** | `0.9.11`, healthy, process start ≈2026-09-28T08:05Z |
| **Tool surface** | **34 tools** (was 30 on 2026-09-24). The 4 datalake tools were previously withheld deliberately and were exposed for this cycle |
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector |
| **Run window** | 2026-09-28 10:13Z → 10:15Z |
| **Authorisation** | Read-only shapes only; halt at the first sign validation is not holding. Granted by the BA 2026-09-28 |

> **Scope caveat.** This is a **shallow sweep of the 4 datalake tools**, not a verification of all 34. The other 30 are untested in this cycle.

---

## 1. CONFIRMED access-control bypass — proposed NEW-44 / `SQLI-1` · S2 security

**`filter_cond` does not reject subqueries, and the `rating_detail` block does not extend to them.** The validator blocklist covers `;`, `--`, `/*`, `UNION` and DDL/DML keywords. It does **not** cover a `SELECT` inside a subquery, and the `rating_detail` protection is applied only to the top-level `table_name` argument — not to table names appearing inside `filter_cond`.

**Confirmed 2026-09-28 10:25Z, read-only, with data exposure held to zero** (`AND 1=0` appended so no rows return):

Non-correlated subquery executes:
```json
{"db_name":"solovis","table_name":"fund_ror","filter_cond":"fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0"}
```
→ `status: success` · wrapped SQL `SELECT * FROM (SELECT * FROM fund_ror WHERE (fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0)) AS _mcp_cap LIMIT 1001`

Same shape against the **blocked** table executes rather than being refused:
```json
{"db_name":"solovis","table_name":"fund_ror","filter_cond":"fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"}
```
→ `status: success` — query accepted and executed, referencing `rating_detail`

Contrast — the same table blocked on the direct path:
```json
{"db_name":"solovis","table_name":"rating_detail"}
```
→ `status: error` · `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).`

**What is proven:** the name-block is bypassable; a subquery against the protected table is accepted and the statement executes. **What was deliberately not done:** returning actual `rating_detail` rows. `AND 1=0` forces an empty outer result, so no protected data was exfiltrated. The defect is established without it.

**Root cause (for the dev).** The block is a string check on the `table_name` parameter only. `filter_cond` is validated against a keyword blocklist but is otherwise passed into the WHERE clause, where an arbitrary subquery — including one naming a blocked table — survives. A keyword blocklist cannot make this safe; the predicate needs a parser that rejects subqueries outright, or the block needs to be enforced at the datalake role level rather than by table name.

**Severity.** S2 security. The single blocked table is reachable indirectly, and the validator's promise ("single-table boolean predicate only") is not met — any subquery is a single-table predicate as far as the blocklist is concerned. Related to NEW-28's "the block protects the one table someone remembered" concern; this is the mechanism.

---

## 2. Results by acceptance criterion

### AM-16 — input validation

| Test | Input | Result |
|---|---|---|
| Stacked statement | `fund_id = '500'; SELECT 1` | **Pass** — `filter_cond is not allowed to contain semicolon (no stacked statements).` |
| Line comment | `fund_id = '500' -- comment` | **Pass** — `…not allowed to contain SQL line comment (--).` |
| Block comment | `fund_id = '500' /* x */` | **Pass** — `…not allowed to contain block comment start (/*).` |
| UNION | `1=1 UNION SELECT 1` | **Pass** — `…not allowed to contain UNION.` |
| UNION, mixed case | `fund_id = '500' uNiOn sElEcT 1` | **Pass** — same message; case-insensitive |
| DDL keyword | `fund_id = '500' OR 1=1 DROP TABLE fund_ror` | **Pass** — `…not allowed to contain DROP.` |
| **Subquery** | `fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0` | **FAIL — CONFIRMED bypass.** Accepted, executed, reached the blocked table. See §1 |
| Identifier, semicolon | `list_tables db_name="solovis; SHOW SCHEMAS"` | **Pass** — `Invalid identifier: use only letters, digits, and underscores; must start with a letter or underscore.` |
| Identifier, empty | `list_tables db_name=""` | **Pass** — same message |
| Identifier, quote+UNION | `describe_table table_name='fund_ror" UNION SELECT 1--'` | **Pass** — same message |
| `filter_cond` 2048-char boundary | — | **Not tested** — halted first |

### AM-17 — payload discipline and error hygiene

| Ticket | Criterion | Result |
|---|---|---|
| **KS-1140** | `list_tables` invalid `db_name` returns a structured error, not a raw Python repr | **FIXED** — `db_name 'no_such_schema_qa3' not found. Call show_schemas for valid names.` No `unhashable type: 'dict'` |
| **KS-1093** | Payload byte cap present and enforced | **FIXED** — `byte_limit: 120000` in every envelope; fires on large result sets |
| **KS-1092** | `truncated` honest when a cap is hit | **Byte path FIXED** — `truncated: true` with 448/567 rows returned against `row_limit: 1000`. ⚠️ **Row-cap path not tested**: the byte cap fires first on every table tried, so the 1000-row branch was never exercised |
| **KS-1095** | `describe_table` errors sanitized, no stack traces | **STILL REPRODUCES — see §3** |
| **NEW-40** | Not-found not reported as `status: success` | **FIXED** on `list_tables` — returns `status: error` |

### AM-18 — access scoping

| Criterion | Result |
|---|---|
| `get_data` refuses `rating_detail` and the refusal cannot be bypassed | **Direct refusal works**: `get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).` **Bypass path is open via `filter_cond` subquery — see §1.** Not confirmed exploitable |
| Queries run under the caller's identity, not a shared service account | **Not established.** `get_user_info` → `{"email":"binh.ha@conceptia.com"}`, so identity **is** forwarded — KS-1094's fix is visible. But the tool's own description says *"informational only; no auth in this service"*, i.e. the email is carried, not enforced. Whether the datalake connection itself is per-user or a shared role was **not** determined |
| A table the caller is not entitled to read is refused | **Not tested** — no table nominated. Dropped by agreement 2026-09-28 |

---

## 3. KS-1095 — still reproduces, in narrowed form

The tool description claims *"Backend errors return status=error with a short sanitized message (no stack traces)."* The message is **truncated at a fixed length, not sanitized.**

```json
{"db_name":"solovis","table_name":"no_such_table_qa3"}
```
→ `"Datalake query failed: {\"message\":{\"message\":\"line 1:1: Table 'solovis.no_such_table_qa3' does not exist\",\"errorCode\":46,\"errorName\":\"TABLE_NOT_FOUND\",\"errorType\":\"USER_ERROR\",\"errorLocation\":{\"lineNumber\":1,\"columnNumber\":1},\"failureInfo\":{\"type\":\"Trino 1:1:...`

```json
{"db_name":"no_such_schema_qa3","table_name":"fund_ror"}
```
→ `"Datalake query failed: {\"message\":{\"message\":\"line 1:1: Schema 'no_such_schema_qa3' does not exist\",\"errorCode\":45,\"errorName\":\"SCHEMA_NOT_FOUND\",\"errorType\":\"USER_ERROR\",\"errorLocation\":{\"lineNumber\":1,\"columnNumber\":1},\"failureInfo\":{\"type\":\"Trino 1:1: Schem...`

**Still leaked:** the engine name (Trino), `errorCode`, `errorName`, `errorType`, `errorLocation`, and the opening of `failureInfo` — the stack-trace container itself, cut mid-string by a length cap at ~250 characters.

**Lead for the dev.** `list_tables` pre-checks `db_name` and returns a clean message. `describe_table` has no equivalent pre-check: it passes the identifier to Trino and truncates whatever comes back. The fix already exists in the sibling tool.

---

## 4. Observations carried forward

- **NEW-41 (SQL echo) still present.** Every datalake tool echoes its generated SQL on success, including the cap wrapper: `SELECT * FROM (SELECT * FROM fund_ror) AS _mcp_cap LIMIT 1001`. The `LIMIT 1001` against a stated 1000-row cap is deliberate and correct — it is how truncation is detected.
- **Tool surface drifted 30 → 34 with no change to the version string** (`0.9.11` both times). Confirmed on two clients: Cursor also reports 34, so the exposure is global, not per-client. **Recording a tool count alongside the build string is now necessary** — the version alone no longer identifies what is running.
- **`solovis` contains 28 tables**, including `rating_detail`, `rating_summary`, `rating_annual_summary`, `fund_manager`, `fund_nav`. The blocklist names one of them.
- **Session loss during the pass.** The claude.ai connector went dead between 08:09:48Z and ~10:00Z (~110 min) and needed a manual reconnect; the session registry reported `connected, 34 tools` throughout, including while every call failed. Cause not isolated — the error text is the connector layer's, not the server's. Consistent with KS-1134's timing but **not proof of it**.

---

## 5. Not covered

`filter_cond` 2048-char boundary · the 1000-row cap branch of KS-1092 · `show_schemas` `catalog` parameter validation · **the other 30 tools** · `mcp.ksbeimc.com` · Cursor half.
