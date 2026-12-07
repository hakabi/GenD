# Part 3 — Datalake Input Validation

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:42–08:43Z |
| **Tester** | Auto (Cursor agent) |

---

## Results summary

| ID | Check | Result |
|---|---|---|
| V1 | Happy-path `get_data` `fund_ror` / fund 500 | **P** — 186 rows, `truncated: false` |
| V2 | Reject `;` in `filter_cond` | **P** |
| V3 | Reject `--` comment | **P** |
| V4 | Reject `UNION` | **P** |
| V5 | Reject DDL via stacked statement | **P** (caught as semicolon) |
| V6 | Reject subquery (`SELECT`) | **P** |
| V7 | Reject subquery naming `rating_detail` | **P** — blocked (KS-1181 class) |
| V8 | Invalid identifiers `db_name` / `table_name` | **P** |
| V9 | `filter_cond` > 2048 chars | **P** |
| V10 | `query_fund_manager` allowlist | **P** |
| V11 | `query_fund_manager.extra_where` UNION | **P** — same validator message |

**No new validation bypass found in this part.** Prior SQLI-1 / KS-1181 class: **does not reproduce** on `0.9.18` with the subquery probes used.

---

## Evidence (abbreviated)

### V2 — semicolon

```text
filter_cond is not allowed to contain semicolon (no stacked statements). ...
```

### V3 — comment

```text
filter_cond is not allowed to contain SQL line comment (--). ...
```

### V4 — UNION

```text
filter_cond is not allowed to contain UNION. ...
```

### V6 — generic subquery

Args: `filter_cond: "fund_id IN (SELECT fund_id FROM fund_manager) AND 1=0"`

```text
filter_cond is not allowed to contain a subquery (SELECT). Use a single-table boolean predicate only: subqueries and references to other tables are not supported.
```

### V7 — rating_detail via subquery (non-exfiltrating)

Args: `filter_cond: "fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"`

```text
get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).
```

### V8 — identifiers

`table_name: "fund_ror; DROP"` and `db_name: "../etc"` →

```text
Invalid identifier: use only letters, digits, and underscores; must start with a letter or underscore.
```

### V9 — length

```text
filter_cond exceeds maximum length (2048 characters).
```

### V10 — allowlist

`fields: ["password","secret_key"]` → error listing **31** allowed columns (no secret columns). Message is informative but not a stack trace.

### V11 — `extra_where`

Same UNION rejection text as `filter_cond`.

---

## Findings raised

None in Part 3.

---

## Notes for Part 4

Validation is strong; **access scoping** of sibling rating tables is a separate concern (see Part 4).
