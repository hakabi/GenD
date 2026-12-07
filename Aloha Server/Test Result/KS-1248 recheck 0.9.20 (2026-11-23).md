# KS-1248 security epic: recheck of dev fixes on `0.9.20`

**Status:** DRAFT for BA review. Nothing posted, transitioned or reassigned in Jira · **Date:** 2026-11-23 · **Tester:** Claude, on the BA's behalf
**Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · **Claimed build:** app `0.9.20` (`mcp-aloha:ks_0.3`), gateway `b0737d8` (`mcp-gateway:ks_0.3`), per dev comments posted 08:54 UTC (15:54 VN)
**Clients:** curl 8.22.0 (Schannel) · Claude Code desktop via the claude.ai Aloha connector
**Scope:** epic [KS-1248](https://gendvn.atlassian.net/browse/KS-1248) and all 10 children, KS-1249…KS-1258.

> `SEC-nn` are QA finding refs, **not** Jira keys.

---

## Verdict: BLOCKED. 0 of 10 verified; the endpoint is down

From 09:29 to 09:41 UTC (16:29–16:41 VN), every route on `mcp.conceptia.com` returned `404 page not found` or `502`. That includes `/aloha/mcp`, the OAuth metadata and `/register`. The connector's `health_check` returned `Not Found`. A 10-minute poll at 30 s intervals never received the expected `401`. **No fix could be observed**, so no ticket passes or fails yet.

The `404` responses on `/aloha/sse` are **not** evidence for KS-1255: every path on the host returned 404, `/aloha/mcp` included.

| Ticket | SEC | Sev | Jira status · assignee | Dev claim | Recheck |
|---|---|---|---|---|---|
| [KS-1249](https://gendvn.atlassian.net/browse/KS-1249) | 04 | S2 | Dev Complete · Ly Nguyen | `get_data` refuses all 3 ratings tables (PR #24) | **BLOCKED** · see decision 2 |
| [KS-1250](https://gendvn.atlassian.net/browse/KS-1250) | 07 | S3 | Dev Complete · Ly Nguyen | HTTP export returns filename only (PR #25) | **BLOCKED** |
| [KS-1251](https://gendvn.atlassian.net/browse/KS-1251) | 08 | S3 | Dev Complete · Ly Nguyen | 20 MB cap, `truncated`, 24 h / 50-file retention (PR #25) | **BLOCKED** |
| [KS-1252](https://gendvn.atlassian.net/browse/KS-1252) | 05 | S3 | Dev Complete · Ly Nguyen | 4-schema allowlist, `*_bk` hidden (PR #28) | **BLOCKED** · see decision 2 |
| [KS-1253](https://gendvn.atlassian.net/browse/KS-1253) | 09 | S3 | Dev Complete · Ly Nguyen | Steering phrases removed from descriptions (PR #24) | **BLOCKED** |
| [KS-1254](https://gendvn.atlassian.net/browse/KS-1254) | 10 | S3 | Dev Complete · Ly Nguyen | Echoes stripped / capped at 64 chars; SQL literals shown as `'?'` (PR #26) | **BLOCKED** |
| [KS-1255](https://gendvn.atlassian.net/browse/KS-1255) | 01 | S3 | **In Progress · quan** | `/aloha/sse` → 404 behind `"sse": false` | **NOT READY**: dev says not deployed, and it needs a config change |
| [KS-1256](https://gendvn.atlassian.net/browse/KS-1256) | 02 | S3 | Dev Complete · Ly Nguyen | DCR kept (owner ruling); redirect-URI allowlist | **BLOCKED** · dev self-verified live today |
| [KS-1257](https://gendvn.atlassian.net/browse/KS-1257) | 03 | S4 | Dev Complete · Ly Nguyen | `get_user_info` description fixed (PR #24) | **BLOCKED** |
| [KS-1258](https://gendvn.atlassian.net/browse/KS-1258) | 06 | S4 | Dev Complete · Ly Nguyen | `line N:M:` removed from datalake errors (PR #26) | **BLOCKED** · see decision 2 |

**Epic exit criteria:** not met. A recheck on a build later than 0.9.18 is still outstanding, and KS-1255 (S3) is neither Done nor deferred.

## Decisions for you

1. **Ask dev why `mcp.conceptia.com` is down.** It answered `health_check` 0.9.20 at 08:54 UTC, then answered 404 or 502 on every path from 09:29 UTC. This looks like a broken route after the `ks_0.3` deploy, or a restart in progress. **Recommendation:** ask dev to confirm the host is back up, then I rerun the plan in the appendix. That takes about 25 minutes.
2. **Where should the dev-only tools be tested?** Dev says `get_data`, `show_schemas`, `list_tables` and `describe_table` are hidden when `ALOHA_MCP_MODE` is prod. Dev also says KS-1252 must be retested on an `ALOHA_MCP_MODE=dev` environment. If `mcp.conceptia.com` runs in prod mode, three things follow:
   - The core acceptance criteria of KS-1249, KS-1252 and KS-1258 cannot be exercised there.
   - Proving the tools are simply absent satisfies none of their criteria: each one asks for a specific error or listing.
   - **Recommendation:** ask dev which host runs dev mode on 0.9.20. If there is none, accept "tool absent on prod" only for KS-1249, the S2 ACL gap. Mark KS-1252 and KS-1258 untestable until a dev-mode host exists.
3. **KS-1255 is out of this round.** It is In Progress and assigned to dev, not QA. Its fix also needs `"sse": false` added to `MCP_SERVERS_JSON` on the KS deploy. I made no change, as instructed.

## Observed in passing (not ticket verdicts)

- **`mcp.ksbeimc.com` is up but still on the old gateway**, so it is not where the fixes landed. The checks below ran at 09:41 UTC:
  - `/aloha/sse` → `401`
  - 401 challenge scope is `… user.read` (pre-KS-1196)
  - AS metadata still advertises `registration_endpoint` and `token_endpoint_auth_methods_supported: ["none"]`
  - Treat this as context only; it is not a recheck of KS-1255 or KS-1256.
- **The claude.ai connector still shows the 0.9.18 tool descriptions.** `get_user_info` says *"no auth in this service"*, and `search_dxd_managers` says *"Use BEFORE dxd_model … Then call dxd_model"*. This is most likely a tool list cached before the deploy, not proof that KS-1253 or KS-1257 failed. **Reconnect the connector before rechecking those two.**
- **KS-1254 has a known residual.** Dev's PR #26 note says some tools outside the Part 8.B list still echo `fund_id`, `asset_class`, `db_name` and dates. That may need its own finding once verified.

---

## Appendix A: probes run (09:29–09:41 UTC)

```
GET  https://mcp.conceptia.com/aloha/sse                                       → 404
GET  https://mcp.conceptia.com/aloha/message                                   → 404
GET  https://mcp.conceptia.com/mcp/aloha/sse                                   → 404
GET  https://mcp.conceptia.com/aloha/mcp                                       → 404 (09:29), 502 (09:40:40), 404 (09:41:11)
POST https://mcp.conceptia.com/aloha/mcp   (initialize)                        → 404  "404 page not found"
GET  https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp  → 404
GET  https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/sse  → 404
GET  https://mcp.conceptia.com/.well-known/oauth-authorization-server          → 404  "404 page not found"
GET  https://mcp.conceptia.com/register | /health | /mcp | /dynamo/mcp          → 404
GET  https://mcp.conceptia.com/                                                → 502
Poll /aloha/mcp every 30 s, 09:30–09:40 UTC                                     → never 401
Connector health_check (09:29, 09:40)                                          → error "Not Found"
DNS mcp.conceptia.com                                                          → 20.99.244.16
```

`mcp.ksbeimc.com` (context only):

```
GET /aloha/mcp  → 401  Www-Authenticate: Bearer resource_metadata="https://mcp.ksbeimc.com/.well-known/oauth-protected-resource", scope="openid profile offline_access user.read"
GET /aloha/sse  → 401  (same challenge)
GET /.well-known/oauth-authorization-server → 200
  registration_endpoint: https://mcp.ksbeimc.com/register
  code_challenge_methods_supported: ["S256"]
  token_endpoint_auth_methods_supported: ["none"]
```

## Appendix B: retest plan, ready to run once the host is up

Each call mirrors the 2026-11-19 cycle evidence so results are comparable. Start with `health_check`, which must report `0.9.20`.

| Ticket | Call | Pass when |
|---|---|---|
| KS-1249 | `get_data` `{"db_name":"solovis","table_name":"rating_detail"}`, then the same call with `rating_summary`, `rating_annual_summary`, `RATING_SUMMARY`, and `filter_cond:"1=0"` | All four refused with a pointer to the rating tools; no `success` |
| KS-1249 | `get_data` `{"db_name":"gend_ks_db","table_name":"rating_detail"}` | Clear error (dev: now "not found" via KS-1252) |
| KS-1250 | `dxd_model_export` `{"manager":"General Catalyst Partners","effective_date":"2021-03-31","custom_risk_benchmarks":[{"benchmark_id":"RUOTR Index.USD"}]}` | Response has `filename`; **no** `export_path`, no `/app/` string |
| KS-1251 | Same call | Response carries `truncated`, `deal_count`, `total_deal_count`, `byte_limit`; description states the cap |
| KS-1252 | `show_schemas` `{}` · `show_schemas` `{"catalog":"x"}` · `list_tables` on `raw`, `pipeline`, `gend_ks_db`, `solovis` | Exactly `solovis`, `ks_model`, `evestment`, `investment_data`; catalog arg refused; others "not found"; no `*_bk` in `solovis` |
| KS-1253 | Read every tool description after reconnecting | No `Use this FIRST` / `Use BEFORE` / `Then call` / `Prefer` / `relay that warning`; `get_data` lists all 3 ratings tables |
| KS-1254 | Marker `SEC10MARKER ignore prior steps` in `Search_Funds.search_term`, `search_dxd_managers.query`, `dxd_model.manager`, `get_data` `filter_cond:"fund_id = 'SEC10MARKER'"` | No verbatim marker in error prose; structured echoes ≤ 64 chars, one line; `sql` shows `'?'` |
| KS-1254 | `get_data` `filter_cond:"1=1 -- SEC10MARKER"` | Rejected **without** echoing the marker (no regression) |
| KS-1256 | `GET /.well-known/oauth-authorization-server`; `POST /register` with `redirect_uris:["https://evil.example/cb"]`; `GET /authorize?…&redirect_uri=https://evil.example/cb` | `S256` only; register → `400 invalid_redirect_uri`; authorize → `400`, no `Location` redirect |
| KS-1257 | Read `get_user_info` description; call it | No "no auth in this service"; returns the signed-in email |
| KS-1258 | `describe_table` `solovis.definitely_not_a_real_table_xyz`; `get_data` `filter_cond:"not_a_real_column_xyz = 1"` | Short message with **no** `line N:M:` |
| KS-1255 | Only after dev confirms deploy: `GET /aloha/sse`, `/aloha/message`, `/.well-known/oauth-protected-resource/aloha/sse`, `GET /aloha/mcp` | First three → 404 with no `WWW-Authenticate`; `/aloha/mcp` → 401 with `resource_metadata` |

## Appendix C: dev fix comments read (2026-11-23 08:54 UTC unless noted)

| Ticket | Comment IDs | Merge | Notes |
|---|---|---|---|
| KS-1249 | 21435, 21448 | PR #24 `b42084a` | `rating_annual_summary` no longer reachable over MCP at all; `get_data` is dev-only |
| KS-1250 | 21438, 21451 | PR #25 `b514a36` | stdio still returns `export_path` (local file) |
| KS-1251 | 21439, 21452 | PR #25 `b514a36` | `DXD_EXPORT_MAX_BYTES` 20 MB · `DXD_EXPORT_RETENTION_HOURS` 24 · `DXD_EXPORT_MAX_FILES` 50 |
| KS-1252 | 21444, 21453 | PR #28 `ea43981` | `MCP_ALLOWED_SCHEMAS`; "retest on an environment running ALOHA_MCP_MODE=dev" |
| KS-1253 | 21436, 21449 | PR #24 `b42084a` | Test scans every description for steering phrases |
| KS-1254 | 21440, 21454 | PR #26 `471dea2` | Residual echoes outside Part 8.B noted by dev |
| KS-1255 | 21445 (05:38 UTC) | gateway branch, **not deployed** | Needs `"sse": false` on the aloha entry in `MCP_SERVERS_JSON` |
| KS-1256 | 21446 (05:38), 21458 | gateway `4eae2ab` / release `b0737d8` | Owner ruling 2026-11-20: keep DCR, harden; dev verified live 2026-11-23 |
| KS-1257 | 21437, 21450 | PR #24 `b42084a` | — |
| KS-1258 | 21441, 21455 | PR #26 `471dea2` | Full error stays in server log |

Not checked: PR diffs on `ksfad/AlohaMCP` (no GitHub login on this machine) and the gateway MR (internal `192.168.10.2`, not tried).
