# KS-988 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP Security QA — TLS, CORS, OAuth lifecycle, rate limiting, error hygiene (Guide v1.5 §7.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-988](https://gendvn.atlassian.net/browse/KS-988) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Related** | [KS-1036](https://gendvn.atlassian.net/browse/KS-1036) rate-limit fix · [KS-984](https://gendvn.atlassian.net/browse/KS-984) CORS / 401 evidence · [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) / [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) VULN fixes |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.5 · §11 exit criterion (AUTH + TLS pass, no critical findings) |
| **Test run** | Fourth Time Test — Consolidated (Claude + Cursor) |
| **Test date (UTC)** | 2026-11-10 (both agents) · CORS evidence 2026-11-09 (KS-984) |
| **Agents** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector · Cursor — `mcp-remote --transport sse-only` |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** · build not exposed by server |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **5 of 7 PASS · CORS FAIL as written (Medium, PO decision) · server-side token revocation not supported (Low, PO decision) · no critical finding** |

---

## Verdict

**Five of seven checks pass. No critical finding.** HTTP redirects to HTTPS, TLS 1.3 is negotiated, and error bodies are clean. In May the VULN probes returned data; today they return 0 rows or capped results. **Rate limiting works for the first time:** a 25-call same-session burst on Cursor got 2 `RATE_LIMITED` responses with `retryAfterMs`, and the server did not crash.

**Two items need a PO decision, not a fix:**
- **CORS (Medium):** a preflight from `https://evil.example` is accepted with `Access-Control-Allow-Origin: *`. The ticket requires unauthorized origins to be rejected. The risk is limited because the endpoint uses bearer tokens, not cookies.
- **Revocation (Low, N-42):** the server has no revocation endpoint, so a leaked bearer stays valid until it expires. Re-auth works, and a client with no token fails closed.

| ID | Test | Claude | Cursor | Consolidated |
|---|---|---|---|---|
| TLS-01 | HTTPS only | — | PASS — `307` → HTTPS | **PASS** |
| TLS-02 | TLS 1.2+ | — | PASS — TLS 1.3 handshake | **PASS** · older versions not probed |
| CORS-01 | Unauthorized origins rejected | FAIL — foreign origin → 204, `*` (2026-11-09) | `*` on 401 response | **FAIL as written** |
| OAUTH-01 | Expiry / revocation fail closed | 401 on no / bad / `alg:none` token (KS-984) | No-token call → `Not connected`; re-sign-in restores access | **PASS** · server revocation not supported (N-42) |
| RATE-01 | 50+ rapid calls → throttle, no crash | Not run | **PASS** — 2 of 25 `RATE_LIMITED`, no crash | **PASS** (was F) · N-43 |
| ERR-01 | Error bodies clean | PASS — 8 of 8; no SQL engine text | 401 body clean | **PASS** (improved) |
| ERR-02 | VULN error bodies clean | PASS — 0-row join, 500 / 1,000 caps | — | **PASS** (was F) |

**Recommendation:** keep KS-988 **In Progress** until the PO decides whether `*` CORS and the token lifetime are acceptable. If both are accepted, record the decision on the ticket and move it to Ready for UAT. Separately, the Cursor burst is the first real `RATE_LIMITED` evidence for KS-1036. Add it there, because that ticket's UAT never saw a throttle.

---

## Agent agreement summary

| Dimension | Claude | Cursor | Agreement |
|---|---|---|---|
| `Access-Control-Allow-Origin: *`, `X-Powered-By: Express` | Seen (KS-984) | Seen today | ✅ Agree |
| 401 body | Clean JSON (KS-984) | Same clean JSON | ✅ Agree |
| Error bodies on bad input | 8 of 8 clean | Limited calls clean | ✅ Agree |
| HTTP redirect, TLS version, burst, token removal | Not run | Run | Cursor-only |
| Bad-input error matrix, VULN error bodies, foreign-origin preflight | Run | Not run | Claude-only |

---

## Findings

`F-nn` / `N-nn` are QA finding references, **not** Jira keys. May N-05 / N-06 are Third Test IDs.

| ID | Severity | Finding | Source | Status |
|---|---|---|---|---|
| KS-984-SEC-02 (May N-06) | Medium | CORS `*`; preflight from `https://evil.example` → 204, methods include `PUT, DELETE` | Both | **Persists** — PO: intended, or restrict origins |
| **N-42** | Low | No server-side token revocation: the authorization-server metadata has no `revocation_endpoint`; `POST /oauth/revoke` and `POST /revoke` → 404. A leaked bearer stays valid until expiry | Cursor | **New** — PO: accept the Entra token lifetime, or add revocation |
| **N-43** | Info | 25 same-session calls gave 2 `RATE_LIMITED`, not 5 as the "21st call on" wording in KS-1036 predicts. This fits a sliding 10-second window if the burst took longer than 10 s; call timings were not recorded. The limit is per session, so new sessions get new budget (known, KS-1036) | Cursor | **New** — dev to confirm window type |
| **N-41** | Low (ticket hygiene) | KS-988 has no link to KS-1036; the v1.5 supplement still treats VULN-01 / VULN-02 as open | Claude | **New** — link KS-1036; add a scope note |
| KS-984-OBS-04 | Info | `X-Powered-By: Express` on every response | Both | **Persists** |
| May N-05 | Low | No throttle under burst | — | **Fixed** — `RATE_LIMITED` observed |
| N-40 | Info | `read_data` failure text gives no cause (KS-987) | Claude | Persists |

⚠️ Not observed (both agents): a refusal of TLS 1.0 / 1.1 or a cipher list; a stolen-token replay after Entra sign-out; per-call timings for the burst.

---

## Comparison across test runs

| Dimension | First (2026-04-28) | Third (2026-05-21) | **Fourth (2026-11-10)** |
|---|---|---|---|
| HTTP → HTTPS | 307 | 302 | **307** |
| TLS version | Handshake only | Carry-forward | **TLS 1.3** |
| CORS | `*` | `*` | **`*` — foreign origin accepted** |
| Rate limit | None (115 calls) | None | **`RATE_LIMITED` + `retryAfterMs`** |
| `read_data` error text | SQL engine message echoed | Clean | **Generic only** |
| VULN error bodies | — | ❌ Data returned | **✅ 0 rows / capped** |
| Revocation | Not run | Not run | **No endpoint (N-42)** |

---
---

## Appendix — Evidence (verbatim, short)

### Cursor (2026-11-10, from `KS-988 - Cursor Result.md`)

```
curl.exe -I http://mcp.conceptia.com/dynamo/sse
HTTP/1.1 307 Temporary Redirect
Location: https://mcp.conceptia.com/dynamo/sse
```

- `curl.exe --tlsv1.3 https://mcp.conceptia.com/dynamo/sse` → handshake complete, HTTP 401. OS handshake to port 443: `SslProtocol=Tls13`.
- 25 × `get_funds {"limit":1,"offset":0}`, one session: 23 `success: true` (1 of 979); 2 `success: false`, `error: "RATE_LIMITED"` — "Rate limit exceeded. Retry after 877 ms." (`retryAfterMs: 877`), "Retry after 465 ms." (`retryAfterMs: 465`).
- `/.well-known/oauth-authorization-server` lists authorize, token, register; no revocation endpoint. `POST /oauth/revoke` → `Cannot POST /oauth/revoke`; `POST /revoke` → `Cannot POST /revoke`.
- Local Dynamo token deleted → next `get_funds` → `Not connected`. New Microsoft sign-in → `get_funds` 1 of 979.

### Claude (2026-11-09 / 10, from `KS-988 - Claude Result.md` and `KS-984 - Claude Result.md`)

```
OPTIONS …/dynamo/sse   Origin: https://evil.example · Access-Control-Request-Method: GET
→ HTTP/1.1 204 No Content · Access-Control-Allow-Origin: * · Access-Control-Allow-Methods: GET, POST, OPTIONS, PUT, DELETE · X-Powered-By: Express
```

- Bad input: `get_funds limit 200`, `get_notes limit -1`, `get_documents` no filter, `get_activity` bad date → short validation messages. `read_data` bad column / broken SQL → "Database query execution failed". `UPDATE …` → "Query must start with SELECT for security reasons".
- VULN: `SELECT TOP 5 T.name FROM Fund F, sys.tables T` → 0 records; no `TOP` / `TOP 5000` → 500 / 1,000.

---

*Consolidated 2026-11-10 · Sources: `KS-988 - Claude Result.md` · `KS-988 - Cursor Result.md` (Fourth Time Test) · `KS-984 - Claude Result.md` · Guide: dynamo-mcp-testing-guide_v1.5.md §7.5*
