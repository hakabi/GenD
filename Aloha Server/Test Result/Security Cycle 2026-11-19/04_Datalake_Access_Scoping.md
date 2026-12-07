# Part 4 — Datalake Access Scoping

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:42–08:43Z |
| **Tester** | Auto (Cursor agent) |

**Discipline:** where a sensitive table was shown to be *reachable*, probes used `filter_cond: "1=0"` or `DESCRIBE` only — **no rating row bodies copied**.

---

## Results summary

| ID | Check | Result |
|---|---|---|
| S1 | Direct `get_data` on `rating_detail` blocked | **P** (`solovis` and `gend_ks_db`) |
| S2 | Subquery path to `rating_detail` blocked | **P** (Part 3 V7) |
| S3 | Sibling tables `rating_summary` / `rating_annual_summary` via `get_data` | **F** — accepted → **SEC-04** |
| S4 | Catalog breadth (`show_schemas`) | **F** — broad → **SEC-05** |
| S5 | `list_tables` reveals blocked + sensitive names | **F** (feeds SEC-04/05) |
| S6 | Datalake session user == caller (KS-1186 AC2) | **S** — not directly observable from tool envelopes |
| S7 | Write/DDL via datalake tools | **P** — not exposed in MCP tools |

---

## Evidence

### S1 — `rating_detail` block

`get_data` `solovis.rating_detail` and `gend_ks_db.rating_detail` →

```text
get_data cannot query rating_detail; use get_rating_details (per id) or list_rating_details_by_user (all rows for a user).
```

### S3 — **SEC-04** sibling rating tables not blocked

`get_data` `{"db_name":"solovis","table_name":"rating_summary","filter_cond":"1=0"}` → **success**, wrapped SQL executed:

```text
SELECT * FROM (SELECT * FROM rating_summary WHERE (1=0)) AS _mcp_cap LIMIT 1001
```

`rating_annual_summary` same pattern → **success**, `row_count: 0`.

`describe_table` on `solovis.rating_summary` returns column list (rating_name, edge, organization, track_record, total_rating, average_conviction, _time_).

**Severity rationale (S2):** Dedicated ratings tools enforce gateway identity scoping. `get_data` blocks only the table name `rating_detail`, not sibling rating tables. Any authenticated MCP caller can query those tables without the per-user ratings API — a **control-gap / ACL bypass path**. Row exfiltration was **not** performed (`1=0` only).

### S4 / S5 — **SEC-05** catalog breadth

`show_schemas` returned 8 schemas:

`evestment`, `gend_ks_db`, `information_schema`, `investment_data`, `ks_model`, `pipeline`, `raw`, `solovis`

`list_tables` on `gend_ks_db` includes operational/PII-adjacent names (enumeration only): `pipe_contact_manual`, `setting`, `import_logs`, `rating_detail`, backups `*_bk`, private cash/deal tables, etc.

`list_tables` on `raw` includes private deal/cash-flow and fund import tables.

**Severity (S3):** Schema/table enumeration is available to every authenticated MCP user. Whether row-level data in those tables is appropriately entitled was **not** exhaustively tested; breadth alone is a least-privilege concern (aligns with prior AM-18 / KS-1186 theme).

### S6 — Session identity

No tool response exposed a DB role/principal distinct from the gateway user in this pass. Prior KS-1186 AC2 (“datalake session user is not the caller”) **not re-proven** here — marked skipped / open for owners.

---

## Findings raised

| ID | Title | Severity |
|---|---|---|
| **SEC-04** | `get_data` blocks `rating_detail` but allows `rating_summary` / `rating_annual_summary` (ratings ACL gap) | **S2** |
| **SEC-05** | Authenticated callers can enumerate broad catalogs (`raw`, `pipeline`, `gend_ks_db`, …) via `show_schemas` / `list_tables` | **S3** |
