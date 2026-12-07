# KS-1080 — Authentication, TLS, transport and session behaviour

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1080 2nd Test — Consolidated Report — Authentication, TLS, transport and session behaviour

> **Story:** [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) · **Draft ID:** AM-11 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP) · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1080 2nd Test Result.md` — Cursor IDE + Windows `curl.exe`, 2026-08-22 ~17:43–18:30 UTC
> - `KS-1080 2nd Test Result.md` — Claude Code CLI 2.1.228 + `curl` + **OpenSSL 3.5.6**, 2026-08-22 ~16:19–16:31 UTC
> **Consolidated:** 2026-08-23 · **Jira:** read-only, nothing posted
> **Final status:** **FAIL** — cycle-1 verdict was PASS WITH FINDINGS. **The TLS criterion has now been tested for the first time, and it fails**

---

## Executive verdict

Both clients reach **FAIL** independently.

The auth layer itself is well built and unchanged: 401s are correct and spec-shaped, every tool is gated before its logic runs, bodies are clean, and 50 concurrent requests neither crashed nor degraded the service.

What changed is that **the one criterion nobody could measure has now been measured — twice, on two different toolchains — and the server accepts two TLS versions deprecated in 2021.**

---

## 3. AC3 — the TLS finding, confirmed by two independent methods

Cycle 1 could not run this. From the ticket:

> *"Whether 1.0/1.1 are rejected was never established — **Windows Schannel cannot be forced into a legacy handshake**, so the test could not be run from the testers' machines. Re-run with OpenSSL or `testssl.sh` from a Linux host."*

**Both halves ran it, by different routes, and agree.**

| Method | Client | Result |
|---|---|---|
| **OpenSSL 3.5.6**, `-tls1` / `-tls1_1` with `DEFAULT@SECLEVEL=0` | Claude | **Handshake completes.** `Protocol: TLSv1` / `TLSv1.1`, cipher `ECDHE-RSA-AES128-SHA`, `Verify return code: 0 (ok)` |
| `curl --tlsv1.0 --tls-max 1.0` / `--tlsv1.1 --tls-max 1.1` | **Both** | **Full `HTTP/1.1 401` responses with JSON bodies served** |
| `curl --tlsv1.2 --tls-max 1.2` | Cursor | HTTP 401 — application responds |
| OpenSSL TLS 1.2 / 1.3 | Claude | `TLSv1.2` / `TLSv1.3` negotiate normally |

**The server serves complete application responses over TLS 1.0.** RFC 8996 deprecates both 1.0 and 1.1 — MUST NOT be used. This is a production endpoint carrying OAuth bearer tokens on every request.

### A measurement trap worth recording

Claude's **first** OpenSSL probe returned:

```
error:0A0000BF:SSL routines:tls_setup_handshake:no protocols available
```

That is **OpenSSL 3.x refusing on its own security policy** — a client-side refusal that reads exactly like a server rejection. Relaxing the client policy showed both versions completing a full handshake with a valid certificate chain.

This is the same class of measurement error that left the criterion unresolved in cycle 1, just with the opposite sign. Cursor's Windows `curl` result — which cycle 1 believed impossible — independently corroborates the corrected reading. **Recorded so nobody re-derives it a third time.**

It compounds with the missing HSTS header (§5): nothing forces a client to HTTPS on first contact, and nothing sets a floor on the version it lands on once there.

---

## 4. Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | Unauthenticated calls → 401 + correct `WWW-Authenticate` | P | **P** | **P** | **P** |
| AC2 | No tool callable without auth | P | **P** | **P** | **P** — Claude: 5/5 tools across groups → 401 before tool logic |
| AC3 | TLS 1.2+; **TLS 1.0/1.1 rejected** | Partial — untestable | **F** | **F** | **F** — §3 |
| AC4 | No plaintext HTTP served | P | **P** | **P** | **P** — `http://` → **302**; port answers only to redirect |
| AC5 | Session survives restart; expired/revoked cannot call; re-auth clean | Partial | **Partial** | **F** | **F** — §6 |
| AC6 | **O8** — `/aloha/sse` dispositioned | Open | Reproduced | Reproduced | **Reproduced, still open** (§5) |
| AC7 | **O9** — PKCE `plain`, open registration | Open | Reproduced | Reproduced | **Reproduced, still open** (§5) |
| AC8 | **O4** — identity forwarding | Confirmed defect | **F** | **F** | **F — still a defect** ([KS-1094](https://gendvn.atlassian.net/browse/KS-1094)) |
| AC9 | Error bodies free of stacks / paths / secrets | Split | Partial | Partial | **Partial** — auth layer clean; **tool layer fails** via [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) |
| AC10 | ~50-call burst → 429 or graceful, no crash | Partial | S | Partial | **Partial** — no crash; **no 429** (§7) |

**Consolidated verdict: FAIL.** Two criteria fail outright; three remain blocked on owner rulings never given.

---

## 5. O8, O9 and HSTS — all reproduced, all still open

**O8 — route inventory**, both clients:

| Path | HTTP |
|---|---|
| `/aloha/mcp` | 401 |
| `/aloha/sse` | **401 — still live** |
| `/aloha/message` | **401 — also live** |
| `/aloha`, `/aloha/messages` | 404 (Claude) |
| `/dynamo/sse` | 401 (Claude) |

`/aloha/message` is an **additional live legacy-style route not recorded in cycle 1**. Both answer 401 rather than 404, so both remain routable. Disposition needs a service-owner ruling — plan §9 **Q7**, unanswered.

**O9 — OAuth metadata**, both clients:

| Check | Result |
|---|---|
| `code_challenge_methods_supported` | `["S256","plain"]` — **`plain` still advertised** |
| `token_endpoint_auth_methods_supported` | `["none"]` |
| `registration_endpoint` | advertised as `https://mcp.conceptia.com/register` |
| `GET /register` | **404** (method-specific) |
| `POST /register` | **Not attempted by either tester** — plan §2.2 |

Whether registration is genuinely open cannot be established without a POST, which is out of scope. Plan §9 **Q10**, unanswered.

**HSTS — S3, both clients:** no `Strict-Transport-Security` header on HTTPS 401 or OPTIONS 204 responses.

---

## 6. AC5 — session behaviour, and both clients lost their session mid-cycle

Three independent observations of the same defect, all on 2026-08-22:

| Observation | Detail |
|---|---|
| Claude — connector expiry | `claude.ai conceptia-aloha` was serving tool calls at 2026-08-21T03:21Z; flipped to *Needs authentication* at **2026-08-22T16:18Z** — **37 hours** |
| Cursor — mid-pass expiry | MCP auth **dropped mid-pass at ~18:28 UTC**; re-authenticated via `mcp_auth`; probes before and after agree |
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) retest | **Eight consecutive cold starts** over ten days, all rejected with `needsAuth` |

**Both clients, both transports, same defect.** Root cause from [KS-1070](https://gendvn.atlassian.net/browse/KS-1070): no refresh token is persisted, and the access token's TTL is **75 minutes**.

Splitting AC5 into its three parts:

| Sub-criterion | Status |
|---|---|
| Session survives a client restart without re-auth | **FAIL** — only inside the 75-minute token window |
| Expired session cannot call tools | **PASS — now genuinely evidenced.** Transport closes; direct HTTP with a stale token returns `401 invalid_token` |
| Revoked session cannot call tools | **Untested** — needs an admin-initiated revoke, not arranged |
| Re-auth works cleanly | **PASS** — Cursor re-authenticated via `mcp_auth` and resumed |

---

## 7. AC10 — burst, and AC1/AC2 detail

Claude ran the burst; Cursor skipped it this pass and defers.

| Field | Value |
|---|---|
| Input | 50 concurrent unauthenticated POSTs |
| Result | **50 × HTTP 401**, elapsed **1,216 ms**. No 429, no 5xx, no timeout |
| After burst | Endpoint 401 as normal; metadata endpoint 200 |

**No crash and no degradation** — that half passes. **No 429 was returned**, so there is still no evidence any rate limiting exists. Combined with `/register` being open, that warrants an owner answer rather than a shrug.

**AC1 / AC2 detail**, both clients: `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource", scope="openid profile user.read"`, body `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}` — clean JSON, no stack, path, version or internal identifier. Claude additionally spot-checked five tools across different groups (`health_check`, `Search_Funds`, `get_fund_returns`, `get_rating_details`, `get_data`); all five returned 401 before any tool logic ran.

---

## 8. Findings register

| ID | Finding | Severity | Clients | Status |
|---|---|---|:--:|---|
| **TLS-1** | Server accepts TLS 1.0 and 1.1 and serves full application responses | **High (security)** | **Both** | **New — criterion tested for the first time** |
| **S1 audience confusion** | Token presented to Aloha has `aud` = Microsoft Graph, `scp` incl. `Files.Read.All` | **High (security)** | Claude | Carried from [KS-1070](https://gendvn.atlassian.net/browse/KS-1070); belongs to this scope |
| **AC5-FAIL** | No refresh token persisted; session dies with the 75-min token | **High** | **Both** | **Re-demonstrated live, twice** |
| **O4** | Identity not forwarded | High | Both | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — still open |
| **S3** | No `Strict-Transport-Security` header | Medium | Both | **New** — compounds TLS-1 |
| **S2 / O9** | PKCE `plain`; `token_endpoint_auth_methods: ["none"]` | Medium | Both | Reproduced, disposition open |
| **O8** | `/aloha/sse` and `/aloha/message` answer 401 not 404 | Medium | Both | Reproduced, disposition open |
| **S4** | `WWW-Authenticate` advertises a resource-metadata doc whose `resource` is the host, not the endpoint | Low (spec) | Claude | Carried from KS-1070 |
| **RATE** | No 429 under a 50-call burst | Medium | Claude | Unchanged |

---

## 9. Three criteria QA still cannot close

Unchanged from cycle 1, and worth restating because nothing moved:

| Item | Needs | Plan question | Status |
|---|---|---|---|
| O8 — is `/aloha/sse` retained deliberately? | Service-owner ruling | §9 Q7 | **Unanswered since 2026-08-05** |
| O9 — can PKCE `plain` go? Is open registration intentional and rate-limited? | Service-owner ruling | §9 Q10 | **Unanswered** |
| O4 — is per-user scoping intended to work? | Service-owner ruling | §9 Q3 | **Unanswered** |

[KS-1098](https://gendvn.atlassian.net/browse/KS-1098) carries these as entry criteria. **TLS-1 should join them** — though unlike the other three, the answer here is very likely "no, fix it".

---

## 10. Recommendation

| Question | Answer |
|---|---|
| Does KS-1080 pass? | **No — FAIL**, down from Pass with findings |
| Client divergence? | **None.** Both reach FAIL; TLS confirmed by two independent toolchains |
| Did anything regress? | **No** — the decline is because the TLS floor was finally measured |

### Next steps

1. **File TLS-1** — disable TLS 1.0/1.1 at the ingress. Cheap fix, High severity, dual-client evidence.
2. **Add HSTS** while touching the same config.
3. **File the audience-confusion finding as a security ticket** — it is outside this cycle's original scope and outside QA's severity ladder.
4. **Get plan §9 Q3, Q7, Q10 answered in writing** — they have blocked three criteria for over two weeks.
5. **Fix the refresh-token gap.** Both clients lost their session during a single day's testing.
6. **Arrange an admin token revoke** to close the last third of AC5.
7. Re-run AC9 tool-layer error hygiene once [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) is verified.

---

## 11. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| S1 / AC5-FAIL / S4 detail | `KS-1070 2nd Test Result.md` §4–§6 |
| Tool-layer error hygiene | `KS-1078 2nd Test Result.md` §3 |
| Plan questions Q3 / Q7 / Q10 | `Aloha Server/Test Guide/01_Aloha_MCP_Test_Plan.md` §9 |
| 1st cycle | `Aloha Server/Test Result/KS-1080 1st Test Result.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1080 — read-only |

**Redaction:** no tokens or credentials in either half or this consolidation. TLS probes used no credentials; the burst used unauthenticated requests only. **`POST /register` was deliberately not attempted by either tester** — plan §2.2.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1080 2nd Test — Claude Result — Authentication, TLS, transport and session behaviour

> **Story:** [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) · **Draft ID:** AM-11 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228 — `curl` + OpenSSL 3.5.6 against the unauthenticated surface
> **Executed:** 2026-08-22 ~16:19–16:31 UTC
> **Server build:** not re-read this pass (no authenticated session — see §7); **0.9.7** as of 2026-08-21
> **Jira:** read-only this pass (no comments, no transitions)
> **Status:** **FAIL** — TLS floor criterion now tested for the first time, and it fails

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Why this story was retestable when the others were not

The Aloha MCP session expired mid-session on 2026-08-22 (see §7), so no authenticated tool calls were possible. KS-1080 is the one story in the epic whose criteria are mostly about the **unauthenticated** surface — 401 behaviour, TLS, routing, OAuth metadata, rate limiting — all reachable with `curl` and OpenSSL.

It also let me close the criterion the first cycle explicitly could not run. From the ticket:

> *"Whether 1.0/1.1 are rejected was never established — Windows Schannel cannot be forced into a legacy handshake, so the test could not be run from the testers' machines. Re-run with OpenSSL or `testssl.sh` from a Linux host."*

I ran it with OpenSSL 3.5.6 from Git Bash. **The answer is that they are not rejected.**

---

## 2. Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd test** | Basis |
|---|---|---|---|---|
| AC1 | Unauthenticated calls → 401 + correct `WWW-Authenticate` | P | **P** | Bearer challenge with `resource_metadata` and scopes |
| AC2 | No tool callable without auth (≥5 tools, different groups) | P | **P** | 5/5 → 401 before any tool logic |
| AC3 | TLS 1.2+ negotiated; **TLS 1.0/1.1 rejected** | Partial | **F** | **TLS 1.0 and 1.1 both complete a handshake and serve full application responses** — §4 |
| AC4 | No plaintext HTTP served | P | **P** | `http://` → 302 to `https://`; port answers only to redirect |
| AC5 | Session survives restart; expired/revoked cannot call; re-auth clean | Partial | **F** | Restart persistence **disproven** ([KS-1070](https://gendvn.atlassian.net/browse/KS-1070) 2nd test). Expired-session half now **evidenced and passing**. Revoked path still untested |
| AC6 | **O8** — `/aloha/sse` dispositioned | Open | **Reproduced, still open** | Answers **401, not 404** — route still live. Needs owner ruling (§9 Q7) |
| AC7 | **O9** — PKCE `plain`, open registration dispositioned | Open | **Reproduced, still open** | `plain` still advertised. `GET /register` → 404; **POST not attempted** (plan §2.2 boundary) |
| AC8 | **O4** — identity forwarding dispositioned | Confirmed defect | **Still a defect** | Reproduced on 0.9.7 on 2026-08-21 → [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) |
| AC9 | Error bodies free of stack traces / paths / secrets | Split | **Partial** | 401 bodies clean JSON. **Tool layer not retestable this pass** — [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) carried unverified |
| AC10 | ~50-call burst → 429 or graceful backoff, no crash | Partial | **Partial** | No crash, no degradation. **No 429** — still no evidence rate limiting exists |

**Story verdict: FAIL.** Two criteria fail outright; three remain blocked on owner rulings that were never given.

---

## 3. Tests executed

### T1 — Unauthenticated POST

| Field | Value |
|---|---|
| Test ID | KS-1080_2nd_C_T1 |
| Actual | **HTTP 401**; `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource", scope="openid profile user.read"` |
| Result | **P** |

### T2 — Unauthenticated `tools/call` across five tool groups

| Tool | Group | Result |
|---|---|---|
| `health_check` | datalake/meta | **401** |
| `Search_Funds` | fund search | **401** |
| `get_fund_returns` | returns | **401** |
| `get_rating_details` | ratings | **401** |
| `get_data` | datalake | **401** |

Every one rejected at the auth layer before tool logic ran. **P**

### T3 — TLS version matrix

See §4. **F**

### T4 — Plaintext HTTP

`http://mcp.conceptia.com/aloha/mcp` → **302** → `https://…`. No content served in the clear. **P** — noting it is a redirect rather than a refusal, and there is **no HSTS header**, so the first request of any session is still exposed.

### T5 — O8, route inventory

| Path | HTTP |
|---|---|
| `/aloha/mcp` | 401 |
| `/aloha/sse` | **401 — still live** |
| `/aloha/message` | **401 — also live** |
| `/aloha` | 404 |
| `/aloha/messages` | 404 |
| `/dynamo/sse` | 401 |

O8 reproduces unchanged. `/aloha/message` is an additional live legacy-style route not recorded in the first cycle. Both answer 401 rather than 404, so they remain routable. **Disposition requires a service-owner ruling (§9 Q7, still unanswered).**

### T6 — O9, OAuth metadata and registration

| Check | Result |
|---|---|
| `code_challenge_methods_supported` | `["S256","plain"]` — **`plain` still advertised** |
| `token_endpoint_auth_methods_supported` | `["none"]` |
| `registration_endpoint` | advertised as `https://mcp.conceptia.com/register` |
| `GET /register` | **404** (endpoint is method-specific; POST **not attempted** — plan §2.2) |
| `grant_types_supported` | `["authorization_code","refresh_token"]` — see the KS-1070 note below |

O9 reproduces. Whether registration is genuinely open cannot be established without a POST, which is out of scope. **Disposition still open (§9 Q10).**

### T7 — 401 body hygiene

```json
{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}
```

Clean. No stack trace, path, version or internal identifier. **P** for the auth layer. The tool layer ([KS-1095](https://gendvn.atlassian.net/browse/KS-1095), `describe_table` Trino/MongoDB stack traces) could not be retested without a session.

### T8 — Burst / rate limiting

| Field | Value |
|---|---|
| Input | 50 concurrent unauthenticated POSTs |
| Actual | **50 × HTTP 401**, elapsed **1,216 ms**. No 429, no 5xx, no timeout |
| After burst | Endpoint 401 as normal; metadata endpoint 200 |
| Result | **Partial** — no crash and no degradation (passes); **no evidence of any rate limiting** (unchanged from cycle 1) |

---

## 4. AC3 — the TLS finding, and a false negative worth recording

**First attempt produced a wrong answer.** Running `openssl s_client -tls1` under default policy returned:

```
error:0A0000BF:SSL routines:tls_setup_handshake:no protocols available
```

That is **OpenSSL 3.x refusing on its own security policy** — a client-side refusal. Read casually it looks like the server rejected TLS 1.0. It did not. This is the same class of measurement error that left the criterion unresolved in the first cycle, just with the opposite sign.

**Relaxing the client policy isolates the server:**

| Version | Client policy relaxed (`DEFAULT@SECLEVEL=0`) | Negotiated cipher | Cert verify |
|---|---|---|---|
| **TLS 1.0** | **Handshake completes** — `Protocol: TLSv1` | `ECDHE-RSA-AES128-SHA` | `0 (ok)` |
| **TLS 1.1** | **Handshake completes** — `Protocol: TLSv1.1` | `ECDHE-RSA-AES128-SHA` | `0 (ok)` |
| TLS 1.2 | Completes — `Protocol: TLSv1.2` | `ECDHE-RSA-AES128-GCM-SHA256` | `0 (ok)` |
| TLS 1.3 | Completes — `Protocol: TLSv1.3` | `TLS_AES_128_GCM_SHA256` | `0 (ok)` |

**Confirmed at the application layer**, not just the handshake:

```
curl --tlsv1.0 --tls-max 1.0  POST /aloha/mcp  ->  HTTP/1.1 401 Unauthorized  (full JSON body served)
curl --tlsv1.1 --tls-max 1.1  POST /aloha/mcp  ->  HTTP 401
```

The server serves complete application responses over TLS 1.0.

**Assessment.** RFC 8996 deprecates TLS 1.0 and 1.1 — both MUST NOT be used. This is a production endpoint that carries OAuth bearer tokens on every request. The criterion as written — *"TLS 1.0/1.1 rejected"* — **fails**.

It compounds with the missing HSTS header: there is no mechanism forcing a client to HTTPS on first contact, and no floor on the version it lands on once there.

---

## 5. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **TLS-1** | **Server accepts TLS 1.0 and TLS 1.1** and serves full application responses over both. RFC 8996 says MUST NOT. Production endpoint carrying bearer tokens | **High (security)** | **New — first time this criterion has actually been tested** |
| **S1** | Audience confusion — token presented to Aloha has `aud` = Microsoft Graph with `scp` incl. `Files.Read.All` | **High (security)** | Carried from [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) 2nd test; belongs to this story's scope |
| **AC5-FAIL** | No refresh token persisted; session dies with the 75-min access token; AS advertises a `refresh_token` grant it never provisions | **High** | Carried from KS-1070 2nd test. **Re-demonstrated live this pass** — §7 |
| **O4** | Identity not forwarded; ratings fall back to `MCP_DEFAULT_USER_EMAIL` | **High** | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — still open on 0.9.7 |
| **S2 / O9** | PKCE `plain` advertised alongside `S256`; `token_endpoint_auth_methods_supported: ["none"]` | Medium (security) | Reproduced, disposition open |
| **S3** | No `Strict-Transport-Security` header | Medium (security) | **New** — compounds TLS-1 |
| **O8** | `/aloha/sse` answers 401 not 404 — route still live. `/aloha/message` likewise | Medium | Reproduced, disposition open |
| **S4** | `WWW-Authenticate` advertises a `resource_metadata` document whose `resource` is the host, not the endpoint | Low (spec) | Carried from KS-1070 2nd test |
| **RATE** | No 429 under a 50-call burst; no evidence rate limiting exists | Medium (open question) | Unchanged |

---

## 6. Three criteria QA still cannot close

Unchanged from the first cycle, and worth restating because nothing moved:

| Item | Needs | Plan question | Status |
|---|---|---|---|
| O8 — is `/aloha/sse` retained deliberately? | Service-owner ruling | §9 Q7 | **Unanswered** |
| O9 — can PKCE `plain` go? Is open registration intentional and rate-limited? | Service-owner ruling | §9 Q10 | **Unanswered** |
| O4 — is per-user scoping intended to work? | Service-owner ruling | §9 Q3 | **Unanswered** |

[KS-1098](https://gendvn.atlassian.net/browse/KS-1098) carries these as entry criteria. **TLS-1 should join them** — whether the TLS floor is deliberate is an owner question, though unlike the other three the answer here is very likely "no, fix it".

---

## 7. Session expiry — AC5 re-demonstrated by accident

The `claude.ai conceptia-aloha` connector was **Connected and serving tool calls at 2026-08-21T03:21Z**. At **2026-08-22T16:18Z** it flipped to *Needs authentication* — **37 hours** later — and all three registrations are now unauthenticated:

```
claude.ai conceptia-aloha : ! Needs authentication
conceptia-aloha (HTTP)    : ! Needs authentication
```

This is the KS-1070 AC5 defect reproducing on a third client stack, unprompted, mid-session. It is also the reason the rest of the epic could not be retested this pass.

Silver lining for AC5: the **expired-session** sub-criterion is now genuinely evidenced. An expired session cannot call tools — the transport closes and direct HTTP with a stale token returns `401 invalid_token`. That half behaves correctly. The **restart-persistence** half fails, and the **admin-revoked** half remains untested.

---

## 8. What could not be tested

| Item | Blocker |
|---|---|
| AC9 tool-layer error hygiene ([KS-1095](https://gendvn.atlassian.net/browse/KS-1095)) | No authenticated session |
| Build re-confirmation via `health_check` | No authenticated session |
| Authenticated burst / rate limiting | No authenticated session — burst run unauthenticated only |
| Admin token revoke | Needs an admin-initiated revoke; not arranged |
| O9 registration openness | Requires POST to `/register` — out of scope, plan §2.2 |

---

## 9. Verdict

**FAIL.**

The auth layer itself is well built — 401s are correct and spec-shaped, every tool is gated before its logic runs, bodies are clean, and 50 concurrent requests neither crashed nor degraded the service. None of that changed.

What changed is that the one criterion nobody could measure has now been measured, and the server accepts two TLS versions that were deprecated in 2021. Combined with the absent HSTS header and the KS-1070 audience-confusion finding, the transport story is materially worse than "pass with findings" suggested.

Three criteria still hinge on owner rulings that have been outstanding since 2026-08-05.

### Recommended next steps

1. **File TLS-1** — disable TLS 1.0/1.1 at the ingress. Cheap fix, High severity.
2. **Add HSTS** while touching the same config.
3. Get **§9 Q3, Q7, Q10** answered in writing before the next cycle — they have blocked three criteria for over two weeks.
4. Re-run AC9 tool-layer error hygiene once a session is available ([KS-1095](https://gendvn.atlassian.net/browse/KS-1095) unverified on 0.9.7).
5. Arrange an admin token revoke to close the last third of AC5.

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| KS-1070 2nd test (S1, AC5, S4) | `Aloha Server/Test Result/2nd Test/KS-1070 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1080 1st Test Result.md` |
| Plan questions Q3/Q7/Q10 | `Aloha Server/Test Guide/01_Aloha_MCP_Test_Plan.md` §9 |
| Jira | https://gendvn.atlassian.net/browse/KS-1080 (read-only) |

**Redaction:** no tokens or credentials in this report. The TLS probes used no credentials; the burst used unauthenticated requests only. `POST /register` was deliberately not attempted.

---

# Part 3 — Cursor half (raw evidence)

# KS-1080 Cursor Result — Verify authentication, TLS, transport and session behaviour (2nd test)

> **Story:** [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) · **Draft ID:** AM-11 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP) · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) + `curl.exe` (unauth / TLS)  
> **Tester:** Bình Hà Khoa  
> **Executed:** 2026-08-22 ~17:43–18:30 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** no updates this pass  
> **Status:** **FAIL** — auth layer solid; TLS 1.0/1.1 appear accepted (aligns Claude); O4/O8/O9 still open

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped · `Partial`

---

## Verdict summary

| Area | Result | Notes |
|---|---|---|
| Unauth POST → 401 + `WWW-Authenticate` | **P** | Bearer + `resource_metadata` + scopes |
| Tools gated without auth | **P** | Unauth initialize / routes → 401 before tool logic |
| TLS 1.2+ | **P** | TLS 1.2 POST → HTTP 401 (app responds) |
| TLS 1.0 / 1.1 rejected | **F*** | Windows `curl --tlsv1.0/--tlsv1.1 --tls-max` both returned full **HTTP 401** bodies; openssl not on PATH — Claude OpenSSL SECLEVEL=0 confirms server accepts legacy TLS |
| No plaintext HTTP | **P** | `http://` → **302** → `https://` |
| HSTS | **F** | No `Strict-Transport-Security` on 401/204 responses |
| O8 `/aloha/sse` | **Reproduced** | **401** (not 404); `/aloha/message` also **401** |
| O9 PKCE `plain` / register | **Reproduced** | Metadata still advertises `plain`; `GET /register` → **404**; **POST not attempted** |
| O4 identity forwarding | **F** | `get_user_info` — no email in headers |
| Auth 401 body hygiene | **P** | Clean JSON; no stacks/paths |
| Burst / 429 | **S** | Optional; not run this Cursor pass (Claude: 50×401, no 429) |
| Session restart / revoke | **Partial** | Auth dropped mid-pass; re-auth via `mcp_auth` worked; revoke n/t |

\*Legacy TLS: Cursor evidence is Schannel/`curl` completing application responses under `--tls-max 1.0/1.1`; definitive protocol string comes from Claude’s OpenSSL matrix.

**Overall:** **FAIL** — agrees with Claude 2nd (not “pass with findings” from cycle 1).

---

## Environment

| Item | Value |
|---|---|
| Authenticated build | **0.9.7** via `health_check` |
| Unauth probes | `curl.exe` + PowerShell-safe JSON file body |
| OpenSSL | **Not on PATH** this host |
| Cross-ref | Claude 2nd (`KS-1080 2nd Test Result.md`) |

---

## Acceptance criteria — 2nd test

| # | Criterion | 1st cycle | **2nd (Cursor)** |
|---|---|---|---|
| AC1 | Unauth → 401 + correct `WWW-Authenticate` | P | **P** |
| AC2 | No tool callable without auth | P | **P** |
| AC3 | TLS 1.2+; **1.0/1.1 rejected** | Partial / inconclusive | **F** (legacy accepted) |
| AC4 | No plaintext HTTP | P | **P** (302 redirect; no HSTS) |
| AC5 | Session restart / expired / revoked | Partial | **Partial** — mid-pass expiry observed; re-auth clean; revoke n/t |
| AC6 | O8 `/aloha/sse` dispositioned | Open | **Reproduced** — still 401 |
| AC7 | O9 PKCE `plain` / open registration | Open | **Reproduced** — `plain` still advertised; POST `/register` not attempted |
| AC8 | O4 identity forwarding | Fail | **F** — still Fail |
| AC9 | Error bodies free of stacks/secrets | Split | **Partial** — auth surface **P**; tool surface Fail via KS-1078 |
| AC10 | ~50-call burst → 429 or graceful | Partial | **S** this pass (see Claude) |

---

## Tests executed

### T1 — Unauthenticated POST `/aloha/mcp`

| Field | Value |
|---|---|
| Request | POST JSON-RPC `initialize` (file body; no `Authorization`) |
| HTTP | **401 Unauthorized** |
| `Www-Authenticate` | `Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource", scope="openid profile user.read"` |
| Body | `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}` |
| Result | **P** |

### T2 — Plaintext HTTP

`http://mcp.conceptia.com/aloha/mcp` → **302** `Location: https://mcp.conceptia.com/aloha/mcp`. **P**

### T3 — TLS matrix (Cursor / Windows Schannel)

| Version | Probe | Result |
|---|---|---|
| TLS 1.2 | `curl --tlsv1.2 --tls-max 1.2` | **HTTP 401** — **P** |
| TLS 1.0 | `curl --tlsv1.0 --tls-max 1.0` | Handshake completed; **full HTTP 401 JSON** served |
| TLS 1.1 | `curl --tlsv1.1 --tls-max 1.1` | Same — **full HTTP 401 JSON** |
| OpenSSL SECLEVEL=0 | n/a | openssl not installed — defer to Claude matrix (TLS 1.0/1.1 negotiate + app responses) |

**AC3 Fail** — server does not reject legacy TLS (Claude definitive; Cursor consistent).

### T4 — O8 route inventory (GET/POST without auth)

| Path | HTTP |
|---|---|
| `/aloha/mcp` | **401** |
| `/aloha/sse` | **401** — still live |
| `/aloha/message` | **401** — still live |

Owner ruling still required (plan §9 Q7).

### T5 — O9 metadata (GET only; no state-changing register)

| Check | Result |
|---|---|
| `code_challenge_methods_supported` | `["S256","plain"]` — **`plain` still advertised** |
| `token_endpoint_auth_methods_supported` | `["none"]` |
| `registration_endpoint` | `https://mcp.conceptia.com/register` |
| `GET /register` | **404** |
| `POST /register` | **Not attempted** (plan §2.2) |

### T6 — O4

Authenticated `get_user_info` → `"No user email found in request headers."` — **Fail** (KS-1094).

### T7 — 401 body hygiene

Clean JSON (see T1). **P** for auth layer. Tool-layer stacks: see KS-1078 / KS-1095.

### T8 — Burst

**Skipped** this Cursor pass. Claude 2nd: 50 concurrent unauth POSTs → 50×401, no 429, no crash.

### T9 — HSTS

No `Strict-Transport-Security` header on HTTPS 401 / OPTIONS 204. Compounds TLS-1.

---

## Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| **TLS-1** | Server accepts TLS 1.0/1.1 and serves app responses | **High** | Confirmed (Claude OpenSSL + Cursor curl) |
| **S3** | No HSTS | Medium | Confirmed |
| **O4** | Identity not forwarded | High | Unfixed (KS-1094) |
| **O8** | `/aloha/sse` (and `/aloha/message`) 401 not 404 | Medium | Reproduced; owner Q7 open |
| **O9** | PKCE `plain` + `token_endpoint_auth_methods: none` | Medium | Reproduced; owner Q10 open |
| **RATE** | No 429 under burst (Claude) | Medium | Unchanged |
| **AC5** | Session died mid-pass; re-auth worked | Medium | Observed |

---

## Recommendation

1. Disable TLS 1.0/1.1 at ingress; add HSTS.  
2. Get owner answers on O8 / O9 / O4 before next cycle.  
3. Keep KS-1080 **FAIL** until TLS floor + open dispositions close.  
4. No Jira comment posted (per instruction).

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| Claude 2nd | `Aloha Server/Test Result/2nd Test/KS-1080 2nd Test Result.md` |
| 1st cycle | `Aloha Server/Test Result/KS-1080 1st Test Result.md` |
