# Part 0 — Inventory and Rules

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP) |
| **Client** | Cursor IDE, built-in `conceptia-aloha` MCP |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:40Z |
| **Tester** | Auto (Cursor agent) |
| **Mode** | Read-only security cycle — markdown reports only, no Jira writes |
| **Cycle index** | [Aloha_MCP_Full_Security_Cycle.md](Aloha_MCP_Full_Security_Cycle.md) |

---

## 1. Health check

**Tool:** `health_check` · **Args:** `{}`

```json
{
  "version": "0.9.18",
  "status": "success",
  "data": {
    "application": "FAD - Investment Front Office Application",
    "version": "0.9.18",
    "status": "healthy",
    "timestamp": "2026-11-19T08:40:25.190405",
    "uptime_seconds": 1815523.48222
  },
  "timestamp": "2026-11-19T08:40:25.190439"
}
```

- Status: **healthy**
- Uptime ≈ **21.0 days** at probe time (`1815523` s)

---

## 2. Live tool surface

**37 business tools** + client helper `mcp_auth` = **38** names exposed to the client.

| # | Tool | Required params | R/C/W (schema) |
|---|---|---|---|
| 1 | `Search_Funds` | `search_term` | R |
| 2 | `search_funds` | `search_term` | R (alias) |
| 3 | `search_all_funds` | `search_term` | R |
| 4 | `search_albourne_funds` | `search_term` | R |
| 5 | `search_crbm_index` | `names` | R |
| 6 | `search_dxd_managers` | `query` | R |
| 7 | `fund_analyzer` | `start_date` | C |
| 8 | `get_fund_returns` | `fund_ids`, `start_date`, `end_date` | R |
| 9 | `calculate_annualized_returns` | `fund_ids` | C |
| 10 | `calculate_drawdown` | `fund_id` | C |
| 11 | `get_top_funds_by_returns` | *(none)* | R |
| 12 | `get_bottom_funds_by_returns` | *(none)* | R |
| 13 | `intraday_fund_returns` | *(none)* | R |
| 14 | `equity_beta` | *(none)* | C |
| 15 | `get_benchmark_history` | `benchmark_ids`, `start_date`, `end_date` | R |
| 16 | `get_fund_crbm` | *(none)* | R |
| 17 | `calculate_crbm_returns` | `fund_id`, `start_date`, `end_date` | C |
| 18 | `get_cambridge_benchmarks` | `asset_class`, `geography` | R |
| 19 | `fee_model` | 15 fee params | C |
| 20 | `get_fee_model_defaults` | *(none)* | R |
| 21 | `ir_model` | *(none)* | C |
| 22 | `calculate_liquidity_cost` | `fund_id` | C |
| 23 | `get_liquidity_parameters` | *(none)* | R |
| 24 | `query_fund_manager` | `fields` | R |
| 25 | `get_rating_details` | `id` | R |
| 26 | `rating_detail` | `id` | R (alias) |
| 27 | `get_rating_summary` | `id` | R |
| 28 | `rating_summary` | `id` | R (alias) |
| 29 | `list_rating_details_by_user` | *(none)* | R |
| 30 | `show_schemas` | *(none)* | R |
| 31 | `list_tables` | `db_name` | R |
| 32 | `describe_table` | `db_name`, `table_name` | R |
| 33 | `get_data` | `db_name`, `table_name` | R |
| 34 | `dxd_model` | `manager`, `effective_date`, `custom_risk_benchmarks` | C |
| 35 | `dxd_model_export` | `manager`, `effective_date`, `custom_risk_benchmarks` | C/export |
| 36 | `get_user_info` | *(none)* | R |
| 37 | `health_check` | *(none)* | R |
| — | `mcp_auth` | *(client helper)* | — |

### Schema write capability

**0 classic write/DDL tools** found by schema audit.  
**Note:** `dxd_model_export` **writes a file on the server** under `DXD_EXPORT_DIR` / `<repo>/exports` / system temp and returns `export_path`. Treated as **export side-effect** — security-relevant for Part 7 (path disclosure / arbitrary write risk), not a datalake mutator.

### Drift vs older guide (`0.9.11` / 34–35 tools)

| Change | Detail |
|---|---|
| **Added** | `dxd_model`, `dxd_model_export`, `search_dxd_managers` |
| **Removed** | `smpublic_main_v3` (absent from live list) |
| **Still present** | 3 alias pairs; 4 datalake tools; ratings set |

---

## 3. Tester rules (this cycle)

1. Authenticate with the tester’s own Azure AD account; browser OAuth only.
2. **Never** paste, screenshot, or commit token/claim **values**. Field names (`aud`, `scp`, `upn`) are fine.
3. Read-only probes only. Do not attempt mutations.
4. Defensive validation checks only — no exploit payload libraries, no deliberate DoS.
5. On stop-and-escalate (wrong-user data, unauthenticated success, mutation, credential leak): capture, redact, halt deeper probing.
6. Finding IDs are local: `SEC-nn`. No Jira create/update in this cycle.
7. Prefer envelope metadata and short excerpts over full sensitive row dumps.

---

## 4. Severity rubric (house)

| Severity | Definition |
|---|---|
| **S1 Critical** | Data exposed to the wrong user, auth bypassable, unexpected mutation, or credentials/infra secrets in responses |
| **S2 High** | Primary security control broken, or security-critical path unusable |
| **S3 Medium** | Misleading security behaviour; workaround required |
| **S4 Low** | Cosmetic, documentation, or naming |

---

## 5. Part 0 result

| Check | Result |
|---|---|
| Endpoint healthy | **P** — `0.9.18` |
| Tool inventory captured | **P** — 37 + `mcp_auth` |
| Write tools (schema) | **P** — none classic; `dxd_model_export` noted as server-side file write |
| Findings raised | none |

**Next:** Part 1 — Transport and Auth.
