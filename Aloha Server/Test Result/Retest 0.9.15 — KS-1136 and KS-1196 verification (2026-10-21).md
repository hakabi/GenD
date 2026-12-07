# Retest of the 2026-10-20 dev fixes on `0.9.15`: verification report

**Status:** POSTED 2026-10-21 03:42 UTC on the BA's approval: comments 21204 (KS-1136) and 21205 (KS-1196); both → **Ready for UAT**. C7 filed on approval as [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) (NEW-56), linked to KS-1136 and KS-1189 · **Date:** 2026-10-21 · **Tester:** Claude (for Bình Hà Khoa)
**BA ruling (2026-10-21):** BA has no production access. This report covers **staging (`mcp.conceptia.com`) only**; production is left for QA. Decision 1 below is closed on that basis, and the draft comments say *staging*.
**Endpoint:** `https://mcp.conceptia.com/aloha/mcp`. Dev calls this host **staging**, see decision 1 · **App build:** `0.9.15` (`health_check` 02:15:22 UTC, uptime 142,841 s → process start ≈ 2026-10-19 10:34Z) · **Gateway:** `mcp-gateway:ks_0.172` per dev
**Clients:** Claude Code desktop 2.1.295 via the claude.ai `conceptia-aloha` connector · curl 8.22.0 · OpenSSL 3.5.9
**Scope:** the KS-1066 children with a dev fix comment on 2026-10-20: **KS-1136** (comment 21196) and **KS-1196** (comment 21194). KS-1191…1195 were also updated on 10-20, but only reassigned to Bình, with no new comment. **KS-1205 has no fix yet** (To Do, no comments).

> `NEW-nn` / `C7` are QA finding references, **not** Jira keys.

---

## Verdict (staging): 2 of 2 fixed

| Ticket | Bug | Verdict | Why |
|---|---|---|---|
| [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | Cambridge `as_of_date` documented optional but required | **FIXED** | Omitting `as_of_date` → `success`, 3 real rows, `truncated: true`, ~2 s (was `"'as_of_date'"` `KeyError` after ~78 s). Exact and nearest paths also honour `limit` |
| [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) | Tokens Graph-audience with `Files.Read.All` | **FIXED** | Fresh native token (issued 03:34Z): `aud` = the gateway app (not Graph), `scp` = `mcp` only (no `Files.Read.All`), v2 tenant issuer, identity claims present. Staging accepts it (`initialize` → `200`, `img-mcp 0.9.15`). The gateway advertises and requests only the new API scope |

**Regression check (KS-1134):** under the new app, Claude Code still persists a `refreshToken` with the `mcpgw_rt.` prefix (artifact-level; silent renewal not re-timed). New token TTL is 66 min.

## Decisions for you

1. **Which host is production?** Dev's 10-20 comments call `mcp.conceptia.com` **staging**: *"This ran on staging; production isn't updated yet."* Every QA comment since cycle 1 has called `mcp.conceptia.com` production.
   - If `mcp.ksbeimc.com` is production, these fixes are **not live there**. Today it still advertises `user.read` (Graph) with no API scope, and its 401 points at the bare-origin metadata (the old KS-1133 resource mismatch). Its PKCE is `S256`-only and its TLS floor is fixed.
   - **Recommendation:** confirm with dev which host is production before any ticket moves to Ready for UAT. If prod is `mcp.ksbeimc.com`, each "PASS" comment should say *staging* and the tickets should stay in Development Complete until prod is re-checked.
2. ~~KS-1196: run the token check.~~ **Done 03:40 UTC** after the BA's native sign-in (Claude Code CLI 2.1.306 installed via npm for this). Result: PASS, see the table above.
3. **File C7?** The exact and nearest Cambridge paths return dates as `2024-12-31 00:00:00.000`, while the list path returns `2024-03-31`. Dev noted it as cosmetic. **Recommendation:** file it as S4 (NEW-56). It is the same parse KS-1189 fixed on the list path only, and a consumer comparing dates across calls will mismatch.

## Candidate finding

| Ref | Finding | Sev (proposed) | Related |
|---|---|---|---|
| C7 | `get_cambridge_benchmarks` returns `as_of_date` / `first_transaction_period` as raw timestamps (`2024-12-31 00:00:00.000`, `1983-12-31 00:00:00.000`) on the `exact` and `nearest` paths, but as dates (`2024-03-31`, `1983-12-31`) on the `list` path | S4 | KS-1189, KS-1136 |

## Draft Jira comments — post only after decision 1

### KS-1136

````markdown
**PASS** · build `0.9.15` · Claude Code desktop 2.1.295 via claude.ai `conceptia-aloha` connector · `mcp.conceptia.com` · 2026-10-21 02:15 UTC

```json
{"asset_class":"Buyout","geography":"Global","limit":3}
```
→ `status: success` · `lookup: "list"` · `as_of_date: null` · `row_count: 3` · `truncated: true` · ~2 s (was `"'as_of_date'"` after ~78 s). Rows: vintage 1983 @ 2024-03-31 / 2024-09-30 / 2024-12-31.

Also pass: `as_of_date 2024-12-31`, `limit 2` → `lookup: "exact"`, 2 rows; `as_of_date 2025-01-15`, `limit 2` → `lookup: "nearest"` → 2024-12-31, 2 rows; `asset_class "Buyoutt"` → `error` listing known values (KS-1139 unchanged).

⚠️ Not observed: production. This is a staging result only; production is left for QA. **Raised from this run:** [KS-1210](https://gendvn.atlassian.net/browse/KS-1210), date format differs between the list and exact/nearest paths.
````

### KS-1196

````markdown
**PASS (staging)** · gateway `ks_0.172` (per dev) · app `0.9.15` · curl 8.22.0 + Claude Code CLI 2.1.306, native HTTP · `mcp.conceptia.com` · 2026-10-21 02:15–03:40 UTC

| Check | Result |
| --- | --- |
| 401 challenge `scope` | `openid profile offline_access api://1825a1fd-…/mcp` (was `… user.read`) |
| AS metadata `scopes_supported` | `openid, profile, offline_access, api://1825a1fd-…/mcp` |
| `/authorize` with `Files.Read.All` | Azure redirect `scope=openid profile api://1825a1fd-…/mcp offline_access`, new app `client_id` |
| Bogus bearer | `401 invalid_token`, challenge advertises the new scope |
| `get_user_info` via connector | returns the signed-in email (no Graph `/me` fallback) |
| Fresh native token (issued 03:34:27Z) | `aud` = gateway app `1825a1fd-…` (not Graph `00000003-…`), `scp` = `mcp` only, **no `Files.Read.All`**, `ver 2.0`; `email`/`upn` claims present |
| Token accepted | `initialize` with it → `200`, `serverInfo: img-mcp 0.9.15` |
| KS-1134 regression | `refreshToken` persisted, `mcpgw_rt.` prefix, under the new app |

Claim names and the audience check only; no token or claim values recorded.

⚠️ Not observed: a *valid* Graph-audience token presented to the gateway (none available after the app switch), so the "Graph token → 401" acceptance rests on dev's staging check. Production is left for QA.
````

---

## Appendix — evidence (all times UTC, 2026-10-21)

**Build** — connector `health_check` 02:15:22 → `0.9.15`, healthy, uptime 142,841 s.

**KS-1136** — `get_cambridge_benchmarks`

| Args | Server time | Result |
|---|---|---|
| `{"asset_class":"Buyout","geography":"Global","limit":3}` | 02:15:32 | `success`, `lookup list`, `row_count 3`, `truncated true`; `as_of_date` `2024-03-31` / `2024-09-30` / `2024-12-31`; `first_transaction_period "1983-12-31"` |
| `{…,"as_of_date":"2024-12-31","limit":2}` | 02:15:33 | `success`, `lookup exact`, `row_count 2`, `truncated true`; vintages 1983, 1984; `as_of_date "2024-12-31 00:00:00.000"`, `first_transaction_period "1983-12-31 00:00:00.000"` → **C7** |
| `{…,"as_of_date":"2025-01-15","limit":2}` | 02:15:36 | `success`, `lookup nearest` → `2024-12-31 00:00:00.000`, `row_count 2` |
| `{"asset_class":"Buyoutt","geography":"Global","limit":3}` | 02:15:39 | `error` — `asset_class 'Buyoutt' not found. Known values: ['Buyout', 'Energy', 'Growth Equity', 'Real Estate', 'Venture']` |

Observation, not a finding: every 1983–84 Buyout/Global row has its IRR/TVPI/DPI columns `null` (`fund_count` 1–2). Likely the source suppresses small vintages; not checked against the table.

**KS-1196 — `mcp.conceptia.com` (shell, 02:15:04)**

| Probe | Result |
|---|---|
| `POST /aloha/mcp`, no token | `401` · `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp", scope="openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp"` |
| `POST /aloha/mcp`, `Bearer abc.def.ghi` | `401` · same challenge + `error="invalid_token", error_description="Bearer token validation failed."` |
| AS metadata | `scopes_supported: [openid, profile, offline_access, api://1825a1fd-…/mcp]`, `code_challenge_methods_supported: [S256]` |
| PRM `/aloha/mcp` | `resource: https://mcp.conceptia.com/aloha/mcp`, same scopes |
| `GET /authorize`, `scope=openid profile Files.Read.All offline_access` | 302 → `login.microsoftonline.com`; `client_id` = new app (`1825a1fd…`); `scope=openid profile api://1825a1fd-…/mcp offline_access` |
| Connector `get_user_info` (02:15) | `{"success": true, "data": {"email": "<signed-in user>"}}` |
| Native credential record (file rewritten 2026-10-21 02:08:34Z) | fields `accessToken, clientId, discoveryState, expiresAt, issuer, redirectUri, scope, serverName, serverUrl`; **no `refreshToken`**; access token not a decodable JWT. Native server reports *requires authentication* |

**KS-1196 — fresh native token (03:40:15)** — credentials file rewritten 2026-10-21 03:39:20Z after the BA's `/mcp` sign-in (Claude Code CLI 2.1.306).

| Item | Observed |
|---|---|
| Record fields | `accessToken, clientId, discoveryState, expiresAt, issuer, redirectUri, refreshToken, scope, serverName, serverUrl` |
| Record `scope` | `openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp` |
| `refreshToken` | present, `mcpgw_rt.` prefix |
| Claim names | `aio, aud, azp, azpacr, email, exp, iat, iss, name, nbf, oid, preferred_username, rh, scp, sid, sub, tid, upn, uti, ver, xms_ftd` |
| `aud` | gateway app (`1825a1fd-…`), not Graph |
| `azp` | gateway app |
| `scp` | `mcp` |
| `iss` | v2.0 tenant issuer; `ver 2.0` |
| Lifetime | `iat` 03:34:27, `exp` 04:40:34 (66.1 min) |
| `initialize` with the token (03:40:24) | `HTTP 200`, `"serverInfo":{"name":"img-mcp","version":"0.9.15"}` |

**`mcp.ksbeimc.com` (shell, 02:16)**

| Probe | Result |
|---|---|
| AS metadata | `scopes_supported: [openid, profile, user.read, offline_access]`, `code_challenge_methods_supported: [S256]` |
| `POST /aloha/mcp`, no token | `401` · `resource_metadata="https://mcp.ksbeimc.com/.well-known/oauth-protected-resource"` (bare origin), `scope="openid profile offline_access user.read"` |
| TLS 1.0 / 1.1 | alert 70 / alert 70 (refused) |
