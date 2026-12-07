# Part 7 — DXD and New Surface

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:45–08:48Z |
| **Tester** | Auto (Cursor agent) |
| **Cycle index** | [Aloha_MCP_Full_Security_Cycle.md](Aloha_MCP_Full_Security_Cycle.md) |

New vs older tool guide: `search_dxd_managers`, `dxd_model`, `dxd_model_export`.

---

## Results summary

| ID | Check | Result |
|---|---|---|
| X1 | Schema: no caller-controlled filesystem path param | **P** |
| X2 | Auth required (unauthenticated not separately re-POSTed for DXD; whole `/aloha/mcp` gated — Part 1) | **P** |
| X3 | `search_dxd_managers` discovery | **P** |
| X4 | `dxd_model` compute (deals omitted) | **P** — success with summaries |
| X5 | `dxd_model_export` server-side write + `export_path` | **F** → **SEC-07** |
| X6 | Export uncapped vs MCP byte cap | **Note** → **SEC-08** |
| X7 | Error sanitisation on disambiguation path | **P** — structured candidates, no stack |

---

## Evidence

### X3 — search

`search_dxd_managers` `{"query":"Catalyst","limit":5}` → 1 candidate `General Catalyst Partners`, `latest_as_of_date: 2021-03-31`, `deal_row_count: 469`.

### X4 — model

`dxd_model` with `benchmark_id: "RU20INTR Index.USD"`, `include_deals: false` → success; performance / fund / GTA summaries returned; `deal_count: 469` in metadata (deal rows omitted as requested).

Ambiguous CRBM name returns `needs_disambiguation` + candidates (safe).

### X5 — **SEC-07** export path disclosure

`dxd_model_export` `format: csv` (same manager/date/CRBM) →

```json
{
  "format": "csv",
  "filename": "dxd_deals_General_Catalyst_Partners_2021-03-31_4ae312dc.csv",
  "deal_count": 469,
  "truncated": false,
  "byte_size": 76665,
  "export_path": "/app/exports/dxd_deals_General_Catalyst_Partners_2021-03-31_4ae312dc.csv"
}
```

- Confirms **server-side file write** under `/app/exports/…`.
- Caller cannot choose the directory (no path argument) — good against arbitrary write.
- **Absolute container path leaked** to the MCP client (**S3** info disclosure / recon).
- Tool description also documents HTTP `POST /tools/dxd_model/export` for download — not probed beyond MCP in this cycle.

### X6 — **SEC-08** no MCP byte cap on export

Tool description: *"Export the full DXD deal-level table (**no MCP byte cap**)"*. This call was 76 KB; larger managers could stress shared workers. Not DoS-tested. Severity **S3** (availability / resource).

---

## Findings raised

| ID | Title | Severity |
|---|---|---|
| **SEC-07** | `dxd_model_export` returns absolute `export_path` (`/app/exports/...`) | **S3** |
| **SEC-08** | `dxd_model_export` explicitly uncapped vs MCP byte limit; server-side write side-effect | **S3** |
