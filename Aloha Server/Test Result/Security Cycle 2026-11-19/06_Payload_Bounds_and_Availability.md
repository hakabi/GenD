# Part 6 — Payload Bounds and Availability

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:44–08:46Z |
| **Tester** | Auto (Cursor agent) |

**Discipline:** no deliberate DoS; stop if `health_check` fails after large calls.

---

## Results summary

| ID | Check | Result |
|---|---|---|
| B1 | `get_data` row/byte cap contract | **P** — `row_limit` 1000 / `byte_limit` 120000 advertised; fund 500 → 186 rows uncapped |
| B2 | `get_fund_crbm` `include_all_funds=true` | **P** — `truncated: true`, `byte_limit: 120000`, 537 funds summarized |
| B3 | `get_fee_model_defaults` `include_all_funds=true` | **P** — `truncated: true`, `byte_limit: 120000` |
| B4 | `get_cambridge_benchmarks` `limit=2` | **P** — `row_count: 2`, `truncated: true` |
| B5 | `equity_beta` default | **P** — `row_count: 200`, `truncated: true`, `byte_limit: 120000` (improved vs historical unbounded) |
| B6 | Post-bulk `health_check` | **P** — still healthy |
| B7 | Hang / shared unavailability | **P** — not observed |

---

## Evidence (envelope metadata only)

### B2 — bulk CRBM

```text
total_funds: 537
truncated: true
byte_limit: 120000
```

(~171 KB client-side capture after truncation flag.)

### B4 — Cambridge

```text
row_count: 2
truncated: true
lookup: exact
resolved_as_of_date: 2024-12-31
```

### B5 — equity_beta

```text
row_count: 200
truncated: true
byte_limit: 120000
```

Historical NEW-39 / KS-1149 (665 funds / uncapped): **does not reproduce** in this shape — cap present.

### B6 — health after bulk

`health_check` → `status: healthy`, build `0.9.18`, uptime continuous (no process restart observed during this window).

---

## Findings raised

None in Part 6.

**Related:** Part 7 notes `dxd_model_export` advertises **no MCP byte cap** and writes server files — availability/path concerns filed there (**SEC-07**, **SEC-08**). Prompt-injection coverage is Part 8.
