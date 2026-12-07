# Part 5 — Information Disclosure

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:43–08:48Z |
| **Tester** | Auto (Cursor agent) |

---

## Results summary

| ID | Check | Result |
|---|---|---|
| D1 | Invalid `describe_table` — no Python/Java stack | **P** — short engine message |
| D2 | Invalid `list_tables` db | **P** — structured not-found |
| D3 | Bad column in `get_data` filter | **P*** — Trino-style line message, no stack |
| D4 | `fund_analyzer` bad fund_id | **P** — clean not-found |
| D5 | `fee_model` type errors | **P** — client/schema validation |
| D6 | Success envelope wrapping exceptions as rows | **P** — not observed on these probes |
| D7 | Connection strings / tokens in errors | **P** — none |
| D8 | Residual query-engine fingerprinting | **Note** → **SEC-06** |

\*Improved vs historical KS-1095 full stack dumps; residual engine text remains.

---

## Evidence

### D1

`describe_table` `solovis.definitely_not_a_real_table_xyz` →

```text
Datalake query failed: line 1:1: Table 'solovis.definitely_not_a_real_table_xyz' does not exist
```

No traceback, no Mongo catalog dump.

### D2

`list_tables` `not_a_real_schema_xyz` →

```text
db_name 'not_a_real_schema_xyz' not found. Call show_schemas for valid names.
```

### D3

`get_data` filter `not_a_real_column_xyz = 1` →

```text
Datalake query failed: line 1:46: Column 'not_a_real_column_xyz' cannot be resolved
```

### D4

`fund_analyzer` `fund_id=__invalid__` (slices off) →

```text
Fund '__invalid__' not found in Solovis or Elasticsearch
```

### D5

`fee_model` with invalid types → MCP client: `Input validation error: 'x' is not of type 'number'` (schema gate).

---

## Findings raised

| ID | Title | Severity |
|---|---|---|
| **SEC-06** | Datalake errors still echo Trino-style `line N:M:` messages (engine fingerprint; not full stacks) | **S4** |

Prior KS-1095 class (raw multi-line stacks + Mongo prefixes): **not reproduced** on these invalid-input probes.
