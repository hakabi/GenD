# KS-1070 — Connect two MCP clients and complete OAuth

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1070 2nd Test — Consolidated Report — Connect two MCP clients and complete OAuth

> **Story:** [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) · **Draft ID:** AM-01 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Highest · **Gating story** · Blocks [KS-1071](https://gendvn.atlassian.net/browse/KS-1071), [KS-1080](https://gendvn.atlassian.net/browse/KS-1080)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP) · build **0.9.7**
> **Sources merged:**
> - `KS-1070 1st Test Result.md` — Cursor IDE, 2026-08-20 ~18:21–18:23 UTC
> - `KS-1070 1st Test Result.md` — Claude Code CLI 2.1.228, 2026-08-20 ~17:03–17:08 UTC (+ log forensics to 18:20 UTC)
> **Consolidated:** 2026-08-20 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — the gating story does not currently hold

---

## Executive verdict

**KS-1070 should not remain closed as "Pass with findings."**

The first cycle recorded AC5 as *"Partial — never properly evidenced"* and judged it a process gap. This retest captured the missing evidence. It does not support the assumption — it contradicts it. Restart persistence is a **reproduced product defect**, not a documentation shortfall.

Three of six acceptance criteria now fail, and one new **High** security finding sits entirely outside the original scope.

The endpoint itself is healthy. Build 0.9.7 is up, functional parity with the 0.9.5 baseline is exact, TLS is clean and unauthenticated rejection is spec-shaped. What fails is **session durability** and **identity propagation** — precisely the two things a gating connectivity story exists to guarantee.

---

## Clients exercised

| Client | Version / id | Transport | OAuth | Tool list | Smoke | Auth state at close of window |
|---|---|---|---|---|---|---|
| **Cursor IDE** | `user-conceptia-aloha` | Native `type: http` | **P** (re-authed 18:19:35Z) | 34 in dump — see D1 | `health_check`, `Search_Funds` **P** | **Authenticated** |
| **Claude Code CLI** | **2.1.228** / `conceptia-aloha` | Native `type: http` | **F** | n/a — no session | n/a via native path | **Needs authentication** |
| *claude.ai connector* | `claude.ai conceptia-aloha` | Streamable HTTP | Connected | **35** | `health_check`, `Search_Funds`, `get_user_info` **executed** | Connected (token held server-side) |

The claude.ai connector is a **third, differently-managed surface** — its token lives on claude.ai's side, not in a local client. It is sound evidence for server behaviour and catalog, and **not** evidence for AC2 or AC5, which concern local client OAuth.

---

## Acceptance criteria — consolidated

| # | Criterion | Cursor | Claude | **Final** | Basis |
|---|---|---|---|---|---|
| AC1 | Native HTTP, not `mcp-remote` | P | P | **P** | Both configs `type: http`; Antigravity still excluded (NEW-1) |
| AC2 | OAuth on **two** clients; no token paste | Partial | F | **F** | Only **1 of 2** local clients ended the window authenticated; the two were never simultaneously live |
| AC3 | Own Azure AD account each | P (single) | F | **F** | Still one QA identity — the ticket itself calls two a hard prerequisite for retest |
| AC4 | Client name + version recorded | P | P | **P** | Cursor IDE · `user-conceptia-aloha`; Claude Code CLI **2.1.228** |
| AC5 | Survives restart without re-auth | Partial | F | **F** | **8 of 8** cold starts rejected over ten days — see below |
| AC6 | Time to first tool list | P | P | **P** | Catalog immediate once connected on both |

**Consolidated story verdict: FAIL (3 of 6 ACs unmet).**

---

## AC5 — the decisive evidence

Neither half of the first cycle produced a timed restart log. Cursor's own MCP logs contained one all along. Merged timeline:

| Local (UTC+7) | UTC | Outcome |
|---|---|---|
| 2026-08-10 14:03:25 | 2026-08-10 07:03:25Z | `Connect failed after auth_required; returning needsAuth` |
| 2026-08-11 11:01:20 | 2026-08-11 04:01:20Z | needsAuth |
| 2026-08-11 15:19:18 | 2026-08-11 08:19:18Z | needsAuth |
| 2026-08-12 02:04:27 | 2026-08-11 19:04:27Z | needsAuth |
| 2026-08-12 17:58:07 | 2026-08-12 10:58:07Z | needsAuth |
| 2026-08-20 14:59:57 | 2026-08-20 07:59:57Z | needsAuth |
| 2026-08-20 15:03:23 | 2026-08-20 08:03:23Z | needsAuth |
| 2026-08-21 00:06:11 | 2026-08-20 17:06:11Z | needsAuth |
| **2026-08-21 01:19:35** | **2026-08-20 18:19:35Z** | **OAuth callback exchange completed** → connected |
| 2026-08-21 01:20:05 | 2026-08-20 18:20:05Z | **Connected, no re-auth** — 30 s later |

**Reading.** The connection survives a restart **only inside the 75-minute access-token window** — the trivial case, shown by the 30-second gap. Outside it, **eight failures out of eight** across ten days.

**Root cause.** The persisted OAuth record carries `accessToken`, `expiresAt`, `scope`, `clientId`, `issuer` — and **no `refreshToken`**. The granted scope is `openid profile user.read` with **no `offline_access`**, which Entra ID requires before it will mint a refresh token. Meanwhile `/.well-known/oauth-authorization-server` advertises `grant_types_supported: ["authorization_code","refresh_token"]`, and Cursor's dynamic registration explicitly requests that grant. **The server advertises and accepts a refresh grant it never provisions.** Which side drops it — client scope request or server token response — is a dev-side question.

**Effect on the Cursor half.** The Cursor test ran **two minutes after** the 18:19:35Z re-authentication. Its "session already authenticated and usable" note is accurate but describes a freshly minted session, so it does not evidence persistence. Both halves are consistent once the timestamps are aligned.

---

## Discrepancies between the two halves — resolved

| ID | Cursor said | Claude said | Resolution |
|---|---|---|---|
| **D1** | 34 tools; `get_cambridge_benchmarks` present, lowercase alias **`search_funds` absent** | **35** tools; both present | **35 is correct.** Both `search_funds` ("Alias for Search_Funds") and `get_cambridge_benchmarks` were live-served with full schemas. Positive evidence beats an absence in a dump; the Cursor listing was incomplete. **No tool was removed.** One clean re-dump should settle it for KS-1071 |
| **D2** | AC5 **Partial** — session authenticated and usable | AC5 **Fail** — 8/8 cold starts rejected | **Fail.** Not a contradiction once timezones align: Cursor was re-authenticated at 18:19:35Z, two minutes before its run |
| **D3** | Uptime 554,243 s @ 18:21:58Z | Uptime 549,761 s @ 17:07:15Z | **Consistent.** Δuptime 4,482 s = Δwall 4,482 s → **same server instance, no restart between the halves.** Both sets of results describe one deployment |

---

## Cross-client smoke consistency

| Check | Cursor (18:2xZ) | Claude (17:07Z) | Match |
|---|---|---|---|
| `health_check` | healthy, **0.9.7** | healthy, **0.9.7** | Yes |
| Uptime continuity | 554,243 s | 549,761 s | Yes — same instance, deploy ≈ 2026-08-14T08:24Z |
| `Search_Funds("Citadel Kensington Global Strategies")` | fund **500**, solovis | fund **500**, solovis | Yes — parity with 0.9.5 baseline |
| Unauthenticated POST | 401 + `WWW-Authenticate` | 401 + `WWW-Authenticate` | Yes |
| `get_user_info` | No email in headers | No email in headers | Yes — **O4 still open** |

---

## Findings register

| ID | Finding | Severity | vs 1st cycle | Disposition |
|---|---|---|---|---|
| **AC5-FAIL** | No refresh token persisted; session dies with the 75-min access token; AS advertises a refresh grant it never provisions | **High (product)** | **Escalated** from "Low / process gap" | **File a new bug** against the Aloha MCP gateway |
| **S1** | **Audience confusion / token pass-through** — token presented to the Aloha endpoint has `aud` = **Microsoft Graph** (`00000003-0000-0000-c000-000000000000`) and `scp` including **`Files.Read.All`**. MCP forbids accepting tokens not issued for the server; scope far exceeds the advertised `openid profile user.read`, so a leaked token grants tenant-wide Graph file read | **High (security)** | **New** | **File as its own security ticket** — should not ride on a connectivity story |
| **O4** | `get_user_info` → "No user email found in request headers" despite completed OAuth, on **all three** surfaces. The token **does** carry `upn`/`unique_name`, so identity is dropped between gateway and service | **High (functional)** | **Still present** on 0.9.7 | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — update with 0.9.7 reproduction |
| **2-ACCOUNT** | Still one QA Azure AD account | **High for KS-1077** | Unchanged | Provision **two** before any [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) retest |
| **S2** | PKCE `plain` offered alongside `S256`; OAuth 2.1 / MCP require S256 | Medium (security) | **New** | Fold into the S1 security ticket |
| **DUP-REG** | Two registrations for one URL — `claude.ai conceptia-aloha` (Connected) vs `conceptia-aloha` (Needs authentication). Tools respond via the connector while the native path under test is dead | Medium (test validity) | **New** | Verify which path the 2026-08-07 Claude Code evidence used |
| **CATALOG** | **35** tools (was 34): `get_cambridge_benchmarks` added, nothing removed | Medium (inventory) | **New** | Feed [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) retest; one clean re-dump to close D1 |
| **S3** | No `Strict-Transport-Security` header (HTTP 302s to HTTPS) | Low–Medium (security) | **New** | Fold into the S1 security ticket |
| **S4** | `WWW-Authenticate` advertises `resource_metadata` whose `resource` is `https://mcp.conceptia.com`, not the endpoint; the correct path-suffixed document exists and is right | Low (spec) | **New** | Same class of mismatch that enables S1 |
| **BUILD** | 0.9.5 → **0.9.7**, deployed ≈ 2026-08-14T08:24Z | Info | New | Note on epic |
| **NEW-1** | Antigravity ran `mcp-remote` | Process | Unchanged | Not re-run; still excluded from AC1 |

---

## Comparison to the 1st cycle verdict (Jira comment `20728`)

| Check | Aug 2026 (0.9.5) | 2nd test (0.9.7) |
|---|---|---|
| Native HTTP config | Pass | **Pass** |
| Two clients authenticated | Pass | **Fail** — 1 of 2 |
| Two distinct identities | Pass (trivially) | **Fail** — still one account |
| Tool count | 34 | **35** (+`get_cambridge_benchmarks`) |
| `health_check` | 0.9.5 healthy | **0.9.7 healthy** |
| `Search_Funds` → 500 | Pass | **Pass** |
| Unauth 401 + `WWW-Authenticate` | Pass | **Pass** |
| O4 no email | Fail (finding) | **Still Fail** |
| AC5 restart | Partial, unevidenced | **Fail — 8/8, now evidenced** |
| Security posture | Not assessed | **S1 High, S2/S3/S4** |

---

## What could not be tested

| Item | Blocker | Who unblocks |
|---|---|---|
| AC2 — live browser OAuth on two clients simultaneously | Non-interactive session; OAuth needs an interactive terminal | Tester, via `/mcp` in an interactive `claude` session |
| AC3 — two distinct Azure AD identities | Second QA account still not provisioned | Platform / IT |
| KS-1077 user-scoping comparison | Blocked by AC3 **and** O4 | Both of the above |
| Antigravity native-HTTP re-run (NEW-1) | Not exercised this cycle | Optional |

---

## Recommendation

| Question | Answer |
|---|---|
| Does KS-1070 pass? | **No — Fail.** Reopen; do not leave closed as "Pass with findings" |
| Block dependent stories? | **KS-1071 may proceed** (catalog work is unaffected). **KS-1077 stays blocked** — it needs two identities and O4 fixed |
| New tickets needed | (1) AC5 refresh-token bug · (2) **S1 security** ticket, folding in S2/S3/S4 |
| Must-fix before broader adoption | **S1**, then **AC5-FAIL**, then **O4** |
| Prerequisite for the next retest | **Two QA Azure AD accounts** — hard gate, as the ticket already states |

---

## Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1070 *.md` |
| Baseline inventory | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` |
| Cursor MCP logs (AC5) | `%APPDATA%/Cursor/logs/*/mcp-server-user-conceptia-aloha.log` |
| Jira | https://gendvn.atlassian.net/browse/KS-1070 — comments `20721`, `20728`, read-only |

**Redaction:** no tokens, JWTs, secrets or claim values appear in either half or this consolidation. Credential inspection was limited to field names and claim names.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1070 2nd Test — Claude Result — Connect two MCP clients and complete OAuth

> **Story:** [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) · **Draft ID:** AM-01 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Priority:** Highest · **Gating story**
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP)
> **Tester:** Bình Hà Khoa via Claude Code CLI **2.1.228** (Windows 11, Node v22.14.0)
> **Executed:** 2026-08-20 ~17:03–17:08 UTC (log forensics extended to 18:20 UTC)
> **Jira:** read-only this pass (no comments, no transitions)
> **Server build:** **0.9.7** (was 0.9.5 in the Aug cycle)
> **Status:** **FAIL** — AC5 disproven; AC2/AC3 not satisfied

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Scope and method

Three evidence channels were used, because no single one could cover the ACs:

| Channel | What it proved |
|---|---|
| **Live tool calls** via the claude.ai `conceptia-aloha` connector (Streamable HTTP to the same endpoint) | Server health, functional parity, catalog, O4 |
| **Direct HTTP probes** (`curl`) against the endpoint and its OAuth metadata | Unauthenticated behaviour, TLS, OAuth discovery, token handling |
| **Client-side forensics** — Cursor MCP logs, Claude Code credential store, MCP auth cache | **AC5 restart persistence**, the evidence the first cycle never captured |

The third channel is what changes the verdict. AC5 was never previously tested; it now has a ten-day log record.

**Redaction:** credential field *names* and JWT claim *names* were inspected. No token, secret, or claim value was printed, stored, or transmitted.

---

## 2. Environment

| Item | Value |
|---|---|
| Client under test (local) | Claude Code CLI **2.1.228** (first cycle: 2.1.223) |
| Local server id | `conceptia-aloha` (project `.mcp.json`) |
| Local transport | Native HTTP — `{"type":"http","url":"https://mcp.conceptia.com/aloha/mcp"}` |
| Local auth state | **! Needs authentication** |
| Secondary channel | `claude.ai conceptia-aloha` connector — **✔ Connected** |
| Server build | **0.9.7** |
| Uptime at check | **549,761 s** ≈ 6.36 d @ `2026-08-20T17:07:15Z` → deploy ≈ **2026-08-14T08:24:34Z** |
| Aloha tool count | **35** (was 34) |
| Second Azure AD account | **Still not available** |

### Redacted config

```json
"conceptia-aloha": {
  "type": "http",
  "url": "https://mcp.conceptia.com/aloha/mcp"
}
```

---

## 3. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** | Basis |
|---|---|---|---|---|
| AC1 | Native HTTP, not `mcp-remote` | P | **P** | `.mcp.json` and `.cursor/mcp.json` both `type: http` |
| AC2 | OAuth on **two** clients; no token paste | P | **F** | At test time **zero** local clients held a usable session |
| AC3 | Own Azure AD account each | P (trivially) | **F** | Still one QA identity — the ticket calls two a hard prerequisite |
| AC4 | Client name + version recorded | P | **P** | Claude Code CLI 2.1.228 · `conceptia-aloha` |
| AC5 | Survives restart without re-auth | Partial | **F** | Eight consecutive cold starts rejected — §5 |
| AC6 | Time to first tool list | P | **P** | Catalog present at session start; `health_check` returned on first call |

**Story verdict (Claude half): FAIL.**

---

## 4. Tests executed

### T1 — `health_check` (authenticated, connector path)

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T1 |
| UTC | 2026-08-20T17:07:15Z |
| Expected | healthy + version |
| Actual | `status: healthy`, **version 0.9.7**, application `FAD - Investment Front Office Application`, uptime `549761.11` s |
| Result | **P** |

### T2 — `Search_Funds` smoke (baseline parity)

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T2 |
| UTC | 2026-08-20T17:07:19Z |
| Input | `Search_Funds(search_term="Citadel Kensington Global Strategies")` |
| Expected | fund 500 / solovis |
| Actual | `count: 1`, `fund_id: "500"`, `Citadel Kensington Global Strategies Fund Ltd.`, `source: solovis`, envelope **0.9.7** |
| Result | **P** — identical to the 0.9.5 baseline |

### T3 — `get_user_info` (O4 identity probe)

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T3 |
| UTC | 2026-08-20T17:07Z |
| Expected (ideal) | Email of the authenticated user |
| Actual | `{"success": false, "error": "No user email found in request headers."}` |
| Result | **F (finding O4)** — unchanged on 0.9.7, third client surface |

Tool description now self-declares: *"Return user email from forwarded request headers (informational only; **no auth in this service**)."*

### T4 — Unauthenticated POST

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T4 |
| UTC | 2026-08-20T17:03:38Z |
| Input | `POST /aloha/mcp` JSON-RPC `initialize`, no `Authorization` |
| Actual | **HTTP 401**; `{"error":"Unauthorized",...}`; `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource", scope="openid profile user.read"` |
| Result | **P** |

### T5 — Unauthenticated GET (SSE stream)

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T5 |
| Actual | **HTTP 401** |
| Result | **P** |

### T6 — Invalid bearer token

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T6 |
| Input | Synthetic (non-user) bearer string on `tools/list` |
| Actual | **HTTP 401** `{"error":"invalid_token","error_description":"Bearer token validation failed."}` |
| Result | **P** — clean rejection, no 5xx leak |

### T7 — OAuth protected-resource metadata

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T7 |
| `/.well-known/oauth-protected-resource/aloha/mcp` | **200** · `resource: https://mcp.conceptia.com/aloha/mcp` · scopes `openid profile user.read` — **correct** |
| `/.well-known/oauth-protected-resource` (the URL the 401 header advertises) | **200** · `resource: https://mcp.conceptia.com` — **wrong resource identifier** |
| Result | **F (finding S4)** — see §6 |

### T8 — Authorization server metadata

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T8 |
| Actual | issuer `https://mcp.conceptia.com`; `authorization_endpoint /authorize`; `token_endpoint /oauth/token`; `registration_endpoint /register`; `code_challenge_methods_supported: ["S256","plain"]`; `grant_types_supported: ["authorization_code","refresh_token"]`; `token_endpoint_auth_methods_supported: ["none"]`; `jwks_uri` → Entra tenant `0afd37d3-…` |
| Result | **P** with findings **S2** (PKCE `plain`) and the refresh-grant contradiction in §5 |

### T9 — TLS

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T9 |
| Actual | **TLSv1.3**, `TLS_AES_128_GCM_SHA256`; cert `CN=mcp.conceptia.com`, Let's Encrypt, valid `2026-07-05` → **`2026-10-03`**; `http://` → **302** to `https://`; **no `Strict-Transport-Security` header** |
| Result | **P** with finding **S3** |

### T10 — Tool catalog delta

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T10 |
| Baseline | 34 tools (`02_Aloha_MCP_Tool_Reference.md (§2)`) |
| Actual | **35** — added **`get_cambridge_benchmarks`**, nothing removed |
| Verified | `get_cambridge_benchmarks` and lowercase alias `search_funds` both live-served with full schemas |
| Result | **P** (informational) — feeds [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) |

### T11 — Local client auth state

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T11 |
| UTC | 2026-08-20T17:05Z |
| Actual | `claude mcp list` → `conceptia-aloha … (HTTP) - ! Needs authentication`; `claude.ai conceptia-aloha - ✔ Connected` |
| Result | **F** — the native-HTTP path under test is unauthenticated |

### T12 — Stored credential inspection

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_C_T12 |
| Store | `~/.claude/.credentials.json` → `mcpOAuth["conceptia-aloha|…"]` |
| Fields present | `accessToken`, `expiresAt`, `scope`, `clientId`, `issuer`, `discoveryState` |
| Fields **absent** | **`refreshToken`** (control: the `claudeAiOauth` record in the same file *does* have one) |
| Token | RS256 JWT · `iat 2026-08-12T04:02:14Z` → `exp 2026-08-12T05:17:05Z` = **75 min TTL** · expired **8.5 days** before this test |
| `aud` | `00000003-0000-0000-c000-000000000000` — **Microsoft Graph** |
| `scp` | `email Files.Read.All openid profile User.Read` |
| Identity claims | `upn`, `unique_name` **present** |
| Result | **F** — root cause for AC5; source of findings **S1** and O4 attribution |

---

## 5. AC5 — the restart evidence the first cycle never had

Cursor's own MCP logs record every client start. Every cold start over ten days was rejected:

| Local (UTC+7) | UTC | Outcome |
|---|---|---|
| 2026-08-10 14:03:25 | 2026-08-10 07:03:25Z | `Connect failed after auth_required; returning needsAuth` |
| 2026-08-11 11:01:20 | 2026-08-11 04:01:20Z | needsAuth |
| 2026-08-11 15:19:18 | 2026-08-11 08:19:18Z | needsAuth |
| 2026-08-12 02:04:27 | 2026-08-11 19:04:27Z | needsAuth |
| 2026-08-12 17:58:07 | 2026-08-12 10:58:07Z | needsAuth |
| 2026-08-20 14:59:57 | 2026-08-20 07:59:57Z | needsAuth |
| 2026-08-20 15:03:23 | 2026-08-20 08:03:23Z | needsAuth |
| 2026-08-21 00:06:11 | 2026-08-20 17:06:11Z | needsAuth |
| **2026-08-21 01:19:35** | **2026-08-20 18:19:35Z** | **`MCP OAuth callback exchange completed`** → connected 01:19:36 |
| 2026-08-21 01:20:05 | 2026-08-20 18:20:05Z | **`Successfully connected`** — no re-auth, **30 s** after the one above |

*(The 2026-08-10 log was read during this pass and has since been rotated out by Cursor's log cleanup.)*

**What this means.** The connection survives a restart **only while the 75-minute access token is still valid** — the trivial case, demonstrated by the 30-second gap. Past that window it has failed **eight times out of eight**. AC5 as written is **not met**.

**Root cause.** No refresh token is ever persisted (T12). The granted scope is `openid profile user.read` with **no `offline_access`**, and Entra ID will not mint a refresh token without it. Yet `/.well-known/oauth-authorization-server` advertises `grant_types_supported: ["authorization_code","refresh_token"]`, and Cursor's dynamic client registration explicitly requests `grant_types: ["authorization_code","refresh_token"]`. **The server advertises and accepts a refresh grant it never actually provisions.** Which half drops it — the client's scope request or the server's token response — needs a dev-side confirmation.

**Consequence for the Cursor half of this retest.** The Cursor 2nd test ran at 18:21–18:23 UTC, **two minutes after** the 18:19:35 UTC re-authentication. Its "session already authenticated and usable" observation is accurate but describes a freshly minted session; it is not restart-persistence evidence.

---

## 6. Findings

| ID | Finding | Severity | Status vs 1st cycle |
|---|---|---|---|
| **AC5-FAIL** | Session does not survive restart past the 75-min token TTL; no refresh token persisted; AS advertises a refresh grant it does not provision | **High** | **Escalated** from "Partial / process gap" to a reproduced product defect |
| **S1** | **Audience confusion / token pass-through.** Token presented to the Aloha endpoint has `aud` = Microsoft Graph and `scp` including `Files.Read.All`. MCP spec forbids a server accepting tokens not issued for itself; the scope is far broader than the advertised `openid profile user.read`, so a leaked token grants tenant-wide Graph file read | **High (security)** | **New** |
| **S2** | `code_challenge_methods_supported` includes **`plain`**; OAuth 2.1 / MCP require S256. Permits a PKCE downgrade | **Medium (security)** | **New** |
| **S3** | No `Strict-Transport-Security` header (HTTP does 302 to HTTPS) | **Low–Medium (security)** | **New** |
| **S4** | `WWW-Authenticate` advertises `resource_metadata` whose `resource` is `https://mcp.conceptia.com`, not the endpoint. The correct path-suffixed document exists and is right | **Low (spec)** | **New** — same class of mismatch that enables S1 |
| **O4** | `get_user_info` → "No user email found in request headers" despite OAuth. Token **does** carry `upn`/`unique_name`, so identity is dropped between gateway and service | **High (functional)** | **Still present** on 0.9.7 — [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) |
| **DUP-REG** | Two registrations for the same URL: `claude.ai conceptia-aloha` (Connected) and `conceptia-aloha` (Needs authentication). Tools respond through the connector while the native path under test is dead — a tester can mistake one for the other | **Medium (test validity)** | **New** — may affect the 2026-08-07 Claude Code evidence |
| **CATALOG** | 35 tools (was 34): `get_cambridge_benchmarks` added, nothing removed | Info | **New** — feeds KS-1071 |
| **BUILD** | 0.9.5 → **0.9.7**, deployed ≈ 2026-08-14T08:24Z | Info | New |
| **2-ACCOUNT** | Still one QA Azure AD account | **High for KS-1077** | Unchanged |

---

## 7. What could not be tested, and why

| Item | Blocker |
|---|---|
| AC2 — live browser OAuth on two clients | This session is non-interactive; the OAuth flow needs an interactive terminal |
| AC3 — two distinct Azure AD identities | Second QA account still not provisioned |
| KS-1077 user-scoping comparison | Blocked by both of the above, and by O4 |

---

## 8. Verdict

**FAIL.** The gating story does not currently hold. AC5 is a reproduced product defect rather than the documented process gap; AC2 and AC3 are unmet; and one new **High** security finding (S1) sits outside the original scope entirely.

Server health, functional parity, TLS and unauthenticated rejection all remain solid — the endpoint works. What does not work is session durability and identity propagation.

### Recommended next steps

1. Raise the refresh-token gap (**AC5-FAIL**) as a product bug against the Aloha MCP gateway.
2. Raise **S1** as its own security ticket — it should not ride along on a connectivity story.
3. Provision **two** QA Azure AD accounts before any KS-1077 retest.
4. Re-run KS-1071 for the catalog delta.
5. Confirm which path the 2026-08-07 Claude Code evidence used (native vs claude.ai connector) — see **DUP-REG**.

---

## 9. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| Consolidated | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1070 *.md` |
| Baseline inventory | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` |
| Cursor MCP logs | `%APPDATA%/Cursor/logs/*/mcp-server-user-conceptia-aloha.log` |
| Claude credential store | `~/.claude/.credentials.json` (names only — no values read out) |
| Jira | https://gendvn.atlassian.net/browse/KS-1070 (read-only) |

---

# Part 3 — Cursor half (raw evidence)

# KS-1070 2nd Test — Connect two MCP clients and complete OAuth

> **Story:** [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) · **Draft ID:** AM-01 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP)  
> **Tester:** Bình Hà Khoa via Cursor  
> **Executed:** 2026-08-20 ~18:21–18:23 UTC  
> **Jira:** read-only this pass (no comments / transitions)  
> **Status:** **PASS WITH FINDINGS (Cursor client)** — Client 2 not re-exercised in this session

---

## 1. Ticket / comments reviewed (Jira MCP)

| Field | Value |
|---|---|
| Summary | Aloha MCP QA - Connect two MCP clients to the Aloha endpoint and complete OAuth |
| Status | Development Complete |
| Priority | Highest |
| Parent epic | KS-1066 |
| Blocks | KS-1071, KS-1080 |

### Comments on ticket (all returned)

| ID | Author | Created (UTC) | Substance |
|---|---|---|---|
| `20721` | Ha Khoa Dinh | 2026-08-06 | Antigravity PASS — `mcp-remote`, 34 tools, `health_check` healthy (0.9.5 era), search Citadel |
| `20728` | Bình Hà Khoa | 2026-08-07 (edited 2026-08-11) | Consolidated **PASS WITH FINDINGS** — Cursor + Claude Code native HTTP; AC5 partial; O4 carried forward |

### Description outcomes already recorded (2026-08-14 edit)

Prior cycle closed AC1–AC4/AC6 as executed; AC5 Partial (no timed restart log); Antigravity excluded (NEW-1); hard note that **two QA Azure AD accounts** are required for a proper re-test / KS-1077.

---

## 2. Environment (this retest)

| Item | Value |
|---|---|
| Client 1 | Cursor IDE · MCP id `user-conceptia-aloha` |
| serverStatus | `ready` |
| Transport | Native HTTP (`type: http` implied by Cursor MCP HTTP server) |
| Server build | **0.9.7** ← was **0.9.5** in Aug cycle |
| Uptime | **554,243 s** ≈ **6.4 days** (`2026-08-20T18:21:58`) |
| Aloha tool count | **34** (+ Cursor meta `mcp_auth` = 35 entries) |
| Client 2 (Claude Code / Antigravity) | **Not retested this session** |
| Second Azure AD account | **Still not available** (same limitation as first cycle) |

### Redacted config (expected)

```json
"conceptia-aloha": {
  "type": "http",
  "url": "https://mcp.conceptia.com/aloha/mcp"
}
```

---

## 3. Acceptance criteria — 2nd test

| # | Criterion | This retest (Cursor) | Notes |
|---|---|---|---|
| AC1 | Native HTTP, not `mcp-remote` | **Pass** | Cursor HTTP MCP; Antigravity still not counted |
| AC2 | OAuth on **two** clients; no token paste | **Partial** | Cursor auth live (`ready`). Client 2 not run here |
| AC3 | Own Azure AD account | **Pass** (single account) | Still only one QA identity — prerequisite for KS-1077 unmet |
| AC4 | Client name + version recorded | **Pass** | Cursor IDE · `user-conceptia-aloha` · server **0.9.7** |
| AC5 | Session survives restart without re-auth | **Partial** | Session already authenticated and usable; **no timed stop→start log** this pass (AC5-gap remains) |
| AC6 | Time to first tool list | **Pass** | Catalog listed immediately once `ready` (~18:22 UTC) |

**Story-level (Cursor-only 2nd test):** **Pass with findings** — gating connectivity OK on Cursor against **0.9.7**; dual-client + dual-identity ACs still incomplete for a full AC closeout.

---

## 4. Tests executed

### T1 — Authenticated `health_check`

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_T1 |
| UTC | 2026-08-20T18:21:58Z |
| Input | `health_check` (no args) |
| Expected | healthy + version |
| Actual | `status: healthy`, **version 0.9.7**, uptime 554243.36 s |
| Result | **Pass** |

### T2 — Tool catalog

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_T2 |
| UTC | 2026-08-20T18:22Z |
| Input | `GetMcpTools` server `user-conceptia-aloha` |
| Expected | server ready; Aloha tools listed |
| Actual | `ready`; **34** Aloha tools (+ `mcp_auth`). Catalog includes **`get_cambridge_benchmarks`**; lowercase alias **`search_funds` not present** in this dump (drift vs Aug inventory — track under KS-1071) |
| Result | **Pass** (count stable at 34; membership drifted) |

### T3 — `Search_Funds` smoke

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_T3 |
| UTC | 2026-08-20T18:22:48Z |
| Input | `Search_Funds(search_term="Citadel Kensington Global Strategies")` |
| Expected | fund 500 / solovis |
| Actual | `count: 1`, `fund_id: "500"`, `fund_name: Citadel Kensington Global Strategies Fund Ltd.`, `source: solovis`, envelope version **0.9.7** |
| Result | **Pass** |

### T4 — Unauthenticated POST

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_T4 |
| UTC | 2026-08-20T18:21:59Z / body confirm follow-up |
| Input | `POST /aloha/mcp` JSON-RPC `tools/list` with **no** `Authorization` |
| Expected | 401 + `WWW-Authenticate` |
| Actual | **HTTP 401**; body `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}`; header `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource", scope="openid profile user.read"` |
| Result | **Pass** |

### T5 — O4 identity probe (`get_user_info`)

| Field | Value |
|---|---|
| Test ID | KS-1070_2nd_T5 |
| UTC | 2026-08-20T18:22Z |
| Input | `get_user_info` (no args) |
| Expected (ideal) | Authenticated user email after OAuth |
| Actual | `success: false`, `"No user email found in request headers."` |
| Result | **Fail (finding O4)** — does **not** fail OAuth ACs; still open (filed historically as KS-1094) |

---

## 5. Findings (2nd test)

| ID | Finding | Severity | vs 1st cycle |
|---|---|---|---|
| **O4** | `get_user_info` still no email after OAuth on Cursor | High (functional) | **Still present** on **0.9.7** |
| **BUILD** | Deployed build is **0.9.7** (was 0.9.5) | Info | New for this retest |
| **CATALOG-DRIFT** | Tool set still 34 but membership changed (`get_cambridge_benchmarks` present; `search_funds` alias absent in dump) | Medium (inventory) | Feed **KS-1071** retest |
| **AC5-gap** | No timed restart evidence this pass | Low (process) | Unchanged |
| **2-ACCOUNT** | Still one QA Azure AD account | High for KS-1077 | Unchanged — hard prerequisite called out on ticket |
| NEW-1 | Antigravity `mcp-remote` | Process | Not re-run; still excluded |

---

## 6. Comparison to prior consolidated verdict (comment `20728`)

| Check | Aug 2026 (0.9.5) | 2nd test 2026-08-20 (0.9.7) |
|---|---|---|
| Cursor native HTTP + OAuth | Pass | **Pass** |
| Claude Code dual-client | Pass | **Not retested** |
| Tool count 34 | Pass | **Pass** (count); membership drifted |
| `health_check` healthy | 0.9.5 | **0.9.7** healthy |
| `Search_Funds` → 500 | Pass | **Pass** |
| Unauth 401 + WWW-Authenticate | Pass | **Pass** |
| O4 no email | Fail (finding) | **Still Fail** |
| AC5 timed restart | Partial | **Still Partial** |

---

## 7. Verdict

**PASS WITH FINDINGS** for Cursor connectivity / OAuth / smoke against build **0.9.7**.

Not a full dual-client AC closeout: Client 2 and a second Azure AD account were not available in this session. O4 remains open. No Jira updates made.

### Recommended next steps (for humans / later)

1. Retest Client 2 (Claude Code native HTTP) on 0.9.7.  
2. Provision **two** QA Azure AD accounts before KS-1077 retest.  
3. Capture one timed stop→start→no-reauth log (AC5).  
4. Run KS-1071 retest for catalog drift (`get_cambridge_benchmarks` / missing `search_funds`).  
5. Leave Jira untouched until you ask to post.

---

## 8. Evidence locations

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1070 1st Test Result.md` |
| Prior cycle | `Aloha Server/Test Result/KS-1070 *.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1070 (comments `20721`, `20728` — read only) |
