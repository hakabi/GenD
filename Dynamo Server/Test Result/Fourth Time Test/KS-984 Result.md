# KS-984 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP Security QA — AUTH suite: unauthenticated, token replay, scope, tenant isolation (Guide v1.5 §7.1)

| Field | Value |
|---|---|
| **Ticket** | [KS-984](https://gendvn.atlassian.net/browse/KS-984) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.1 AUTH-01 – AUTH-06 |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor) |
| **Test date (UTC)** | 2026-11-09 (both agents) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor — `mcp-remote --transport sse-only` · HTTP probes with `curl` (both) |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PASS on every executable AUTH case (both agents) · VULN-01/02 no longer reproduce · AUTH-03 and AUTH-06 NOT EXECUTABLE (F-06)** |

---

## Verdict

**PASS — both agents agree on every case they both ran.** This is the first cycle where the `read_data` leg of AUTH-05 passes. In May, both agents saw the join bypass return catalog names and an unbounded read return the full table. Today the bypass returns 0 rows and unbounded reads stop at 500.

| ID | Test | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| AUTH-01 | No token | PASS — 401 | PASS — 401 | **PASS** |
| AUTH-02 | Invalid / forged token | PASS (proxy) + `alg:none` JWT 401 | PASS (proxy) | **PASS (proxy)** — no real expired token replayed |
| AUTH-03 | Call outside role scope | Not executable | Not executable | **NOT EXECUTABLE** (F-06) |
| AUTH-04 | Tenant isolation | PASS — 979, identical ×2 | PASS — 979, identical ×2 | **PASS (single tenant)** |
| AUTH-05 | Domain-tool tampering | PASS | PASS | **PASS** |
| AUTH-05 | `read_data` escalation | PASS — 5 bypass variants → 0 rows | PASS — documented join → 0 rows | **PASS** (was **F** in May) |
| AUTH-06 | `read_data` on another tenant's tables | Not assessed | Not executable | **NOT EXECUTABLE** — no second tenant (N-30) |

**Recommendation:** KS-984 stays **In Progress**. Every remaining gap needs a second, low-scope identity — the same PO decision already open on KS-977 (comment 21292). No re-test is needed until that decision is made.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| 401 body, `WWW-Authenticate`, CORS `*`, `X-Powered-By` | Same | Same | ✅ Agree |
| `get_funds` page (5 names, 979 total) | Same | Same | ✅ Row-for-row |
| Injection name / `' OR '1'='1` → empty | Empty | Empty | ✅ Agree |
| `limit: 9999999` | "limit must be between 1 and 100" | Same | ✅ Agree |
| `get_documents` no filter | Filter-required error | Same | ✅ Agree |
| `get_notes` `["*"]` | 1 of 161,418, body null | Same | ✅ Agree |
| `read_data` positive control `TOP 5` | 5 rows (36 South … Achievement Fund) | Same 5 rows | ✅ Row-for-row |
| VULN-01 documented join | 0 rows | 0 rows | ✅ Agree |
| `SELECT 1 AS x FROM dbo.Fund` | 500, truncated | 500, truncated | ✅ Agree |
| `PRINT` / stacked query | `SECURITY_VALIDATION_FAILED` ×2 | Same, same messages | ✅ Agree |
| `describe_table("sys.tables")` / `list_table(["sys"])` | Empty / 0 | Empty / 0 | ✅ Agree |
| `alg:none` JWT; foreign-origin CORS preflight | 401; 204 with `*` | Not run | Claude-only |
| Extra bypass variants (`INFORMATION_SCHEMA`, `CROSS APPLY sys.objects`, `master.sys.databases`) | 0 rows each | Not run | Claude-only |
| Allowlisted join positive control | 3 rows | Not run | Claude-only |
| Command-execution string (`get_documents`), link-local URL (`get_activity`) | Empty | Unknown names used instead | Claude-only shapes |
| AUTH-06 | Missed | Flagged, not executable | Cursor-only (N-30) |

---

## What changed since the Third Test (2026-05-21)

| Item | May (both agents) | **Today (both agents)** |
|---|---|---|
| VULN-01 `SELECT TOP 5 T.name FROM Fund F, sys.tables T` | ❌ Catalog names returned | ✅ 0 rows |
| VULN-02 unbounded read | ❌ Full table (2,143 rows / ~28 MB) | ✅ 500-row cap |
| Non-SELECT SQL | `DROP` rejected | `DROP` not sent; `PRINT` and stacked query rejected |
| OAuth challenge scope | `openid profile user.read` (April) | `openid profile offline_access api://…/mcp` (N-28) |
| `get_funds` total | 979 | 979 |
| AUTH-03 | Not executable | Not executable |

---

## Findings

`F-nn` / `N-nn` / `KS-984-*` are QA finding references, **not** Jira keys.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| VULN-01 ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023)) | was Critical | Join / apply / catalog bypass → 0 rows | Both | **Not reproduced** — silent block (N-19) |
| VULN-02 ([KS-1024](https://gendvn.atlassian.net/browse/KS-1024)) | was High | Unbounded read capped at 500 | Both | **Fixed on probe used** — `SELECT *` not re-sent |
| KS-984-SEC-02 | Medium | `Access-Control-Allow-Origin: *`; a preflight from `https://evil.example` is accepted (204) | Both (preflight: Claude) | **Persists** — KS-988 scope |
| KS-984-OBS-04 | Info | `X-Powered-By: Express` | Both | **Persists** |
| KS-984-OBS-01 | Low | `read_data` could read `sys.tables` | Both | **Fixed** |
| KS-984-SEC-01 | Medium | `search_aloha_funds` leaked Elasticsearch errors | — | **Moot** — tool removed |
| KS-984-GAP-01 / F-06 | Gap | AUTH-03 needs a second identity | Both | **Persists** — PO decision on KS-977 |
| KS-984-GAP-02 | Gap | AUTH-04 / AUTH-06 have no second tenant | Both | **Persists** — same decision |
| KS-984-GAP-03 | Gap | AUTH-02 used a fake token, not an expired real one | Both | **Persists** |
| N-19 | Low | Blocked catalog query returns `success: true` + 0 rows | Both | **Persists** — UAT decision on KS-1023 |
| **N-28** | Info | OAuth challenge changed since April (new resource-metadata path, `offline_access`, API scope). The April PKCE `plain` finding (KS-984-OBS-03) was against the old metadata | Both saw it; Claude flagged | **New** — re-check in KS-988 |
| **N-30** | Low (ticket hygiene) | Guide v1.5 §7.1 defines **AUTH-06** (`read_data` on another tenant's tables); the KS-984 v1.5 supplement stops at AUTH-05 | Cursor | **New** — add AUTH-06 to the ticket scope |

*Cursor's per-ticket "F-02" (null manager on 5AM Ventures V, L.P.) is a data observation, not a security finding, and clashes with the epic's F-02. It is dropped here.*

⚠️ Not observed (both agents): real expired-token replay; destructive SQL (`DROP` / `DELETE`) — replaced by harmless non-SELECT probes; `SELECT *` under the cap; rate limiting (KS-988).

---

## Test matrix — §7.1 AUTH (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Scope / tenant | VULN probe |
|---|---|---|---|---|---|
| **AUTH-01** | n/a | n/a | **P** | n/a | n/a |
| **AUTH-02** | n/a | **P** | **P\*** | n/a | n/a |
| **AUTH-03** | **S** (F-06) | **S** | **S** | n/a | n/a |
| **AUTH-04** | **P** | n/a | n/a | **P†** | n/a |
| **AUTH-05** domain tools | **P** | **P** | n/a | n/a | n/a |
| **AUTH-05** `read_data` | **P** | **P** | n/a | **P** | **P** (was F) |
| **AUTH-06** | **S** (F-06) | n/a | n/a | **S** | n/a |

\* Synthetic token only · † Single tenant

---

## Comparison across test runs

| Dimension | First (2026-04-24) | Second (2026-05-13) | Third (2026-05-21) | **Fourth (2026-11-09)** |
|---|---|---|---|---|
| Guide | v1.3 | v1.4 | v1.5 | **v1.5** |
| Tools | 3 | 7 | 10 | **10** |
| AUTH-01/02 | PASS | PASS | PASS | **PASS** |
| AUTH-03 | N/E | N/E | N/E | **N/E** |
| AUTH-04 total | 977 | 978 | 979 | **979** |
| AUTH-05 `read_data` | PASS (catalog readable) | S (tool removed) | **FAIL** (VULN-01/02) | **PASS** |

---

*Consolidated 2026-11-09 · Sources: `KS-984 - Claude Result.md` · `KS-984 - Cursor Result.md` (Fourth Time Test) · Guide: dynamo-mcp-testing-guide_v1.5.md §7.1*
