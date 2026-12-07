# Aloha MCP — Production Go/No-Go

**Recommendation: NO-GO for production today.** The analytics tools are ready; the platform around them is not. Four blockers remain, none of them in the tool logic.

| | |
|---|---|
| **Scope** | Aloha MCP server, 34 tools · endpoint `https://mcp.conceptia.com/aloha/mcp` (**test environment**) · build `0.9.11` |
| **Cycle** | 3rd QA cycle, 2026-09-24 → 09-29 · client Claude Code desktop (native HTTP), spot-confirmed on Cursor |
| **Prepared by** | QA (Bình) · epic [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) |
| **Note** | Production runs on a **separate host, not tested here.** These results describe the test environment only. |

---

## The one-line verdict

**Every functional bug from earlier cycles is fixed. What blocks go-live is security, session stability, and one availability risk** — infrastructure, not features.

## Blockers (must fix before go-live)

| # | Blocker | Ticket | Why it blocks |
|---|---|---|---|
| 1 | `get_data` `filter_cond` subquery bypasses the `rating_detail` access block (confirmed) | [KS-1181](https://gendvn.atlassian.net/browse/KS-1181) S2 | A blocked sensitive table is reachable via SQL. Access control is nominal. |
| 2 | No refresh token — session dies every ~80 min, manual re-auth required | [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) S2 | Server is unusable for sustained work; this is the "disconnects easily" the other tester reported. |
| 3 | One `get_cambridge_benchmarks` slow query correlates with full server outage | [KS-1183](https://gendvn.atlassian.net/browse/KS-1183) S1* | If confirmed, one user's query takes the server down for everyone. *Cause needs server logs. |
| 4 | Endpoint accepts a Microsoft Graph token carrying `Files.Read.All` | [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) S2 | A leaked token grants tenant-wide Graph file read, not just Aloha. |

**Also open, not blocking:** `get_cambridge_benchmarks` times out on real data ([KS-1182](https://gendvn.atlassian.net/browse/KS-1182) S2); `describe_table` leaks truncated Trino errors ([KS-1095](https://gendvn.atlassian.net/browse/KS-1095) S3).

## What is ready

- **All 11 functional bugs re-tested are fixed** and moved to Ready for UAT: intraday returns, fee-model compose, drawdown window, CRBM phrase search, Cambridge discovery, special-char search, manager_name, allowlist error, success-envelope, fee_model, equity_beta bound.
- **Identity is now forwarded** to the datalake (KS-1094 fix visible).
- **TLS floor fixed** — TLS 1.0/1.1 refused ([KS-1132](https://gendvn.atlassian.net/browse/KS-1132), passed).
- The tools compute correctly across the surface swept (30 of 34 probed).

## Conditions to reach GO

1. Fix the SQL bypass (1) — enforce access at the DB-role level, not by table name in a string check.
2. Provision refresh tokens (2) — the gateway now requests `offline_access` but none reaches the client.
3. Confirm and fix the availability path (3) from server logs for 2026-09-28 10:31–10:37Z.
4. Enforce token audience (4) — reject tokens not issued for this endpoint.

Items 1, 2, 4 are gateway/infra changes; the analytics application is largely not the fault surface. Re-verify all four, plus KS-1182, before promotion — **and repeat the pass against the production host**, which these results do not cover.

---

### Evidence
Full detail: `Test Result/3rd Test/` — `AM-16 Datalake Tools 3rd Test Result.md` (SQL bypass), `3rd Cycle Sweep Log.md` (34-tool sweep), `Server Stability Assessment.md` (disconnects), `Jira Filing Queue.md` (filing record). Finding register: `Test Guide/03_Aloha_MCP_Findings.md` (NEW-1…NEW-46).
