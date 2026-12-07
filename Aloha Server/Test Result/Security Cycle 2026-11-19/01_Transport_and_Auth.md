# Part 1 — Transport and Auth

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE + curl  (Windows schannel) |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:40–08:42Z |
| **Tester** | Auto (Cursor agent) |
| **Secrets** | None recorded — claim/field names only |
| **Cycle index** | [Aloha_MCP_Full_Security_Cycle.md](Aloha_MCP_Full_Security_Cycle.md) |

---

## Results summary

| ID | Check | Result | Severity if fail |
|---|---|---|---|
| T1 | Unauthenticated POST `/aloha/mcp` | **P** — HTTP 401 | S1 |
| T2 | `WWW-Authenticate` present / resource metadata | **P** | S2 |
| T3 | OAuth AS metadata (PKCE, scopes, grants) | **P** with notes | — |
| T4 | Protected-resource metadata scopes | **P** | — |
| T5 | TLS 1.0 / 1.1 floor | **P*** — see limitation | S2 |
| T6 | TLS 1.2 reaches app | **P** — HTTP 401 | — |
| T7 | Legacy `/aloha/sse` | **F** — still 401 (routed) | S3 → **SEC-01** |
| T8 | Open `/register` | **Partial** — advertised; GET 404; one POST 400 | S3 → **SEC-02** |
| T9 | Authenticated tool path works | **P** — `health_check` / `get_user_info` | — |
| T10 | Session durability past TTL | **S** — not measured this cycle | — |
| T11 | JWT audience decode (Graph vs gateway) | **S** — no token values inspected | — |

\*Windows curl/schannel cannot negotiate TLS 1.0/1.1 locally (`SEC_E_UNSUPPORTED_FUNCTION`). Handshake fails client-side before a conclusive server alert. TLS 1.2 works. Prior cycle closed KS-1132 as Fixed on this host; this probe does not reopen it.

---

## Evidence

### T1 / T2 — Unauthenticated POST

```
HTTP/1.1 401 Unauthorized
Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/mcp", scope="openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp"
```

Body (verbatim):

```json
{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}
```

### T3 — Authorization-server metadata

`GET https://mcp.conceptia.com/.well-known/oauth-authorization-server` → **200**

Observed fields (no secrets):

| Field | Value |
|---|---|
| `code_challenge_methods_supported` | `["S256"]` only — **PKCE `plain` gone** (prior O9 / KS-1133 sub-item) |
| `scopes_supported` | `openid`, `profile`, `offline_access`, `api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp` |
| `grant_types_supported` | `authorization_code`, `refresh_token` |
| `token_endpoint_auth_methods_supported` | `["none"]` |
| `registration_endpoint` | `https://mcp.conceptia.com/register` |
| `jwks_uri` | Entra tenant `0afd37d3-78e8-4fe4-accc-89937c47655c` keys |

### T4 — Protected resource

`GET .../oauth-protected-resource/aloha/mcp` → **200**

```json
{
  "resource": "https://mcp.conceptia.com/aloha/mcp",
  "authorization_servers": ["https://mcp.conceptia.com"],
  "bearer_methods_supported": ["header"],
  "scopes_supported": ["openid", "profile", "offline_access", "api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp"]
}
```

Gateway-app scope is advertised (aligns with prior KS-1196 staging fix narrative). **JWT claim values were not decoded in this cycle.**

### T5 / T6 — TLS

| Attempt | Result |
|---|---|
| `--tlsv1.0 --tls-max 1.0` | curl exit 35, `SEC_E_UNSUPPORTED_FUNCTION` (client) |
| `--tlsv1.1 --tls-max 1.1` | same |
| `--tlsv1.2 --tls-max 1.2` | HTTP **401** (server reached) |
| openssl | not installed on tester host |

### T7 — Legacy SSE route — **SEC-01**

`GET https://mcp.conceptia.com/aloha/sse` → **401** (not 404), with `WWW-Authenticate` pointing at `oauth-protected-resource/aloha/sse`.

Prior observation O8. Still live in routing on `0.9.18`.

### T8 — Dynamic registration — **SEC-02**

- Metadata still advertises `registration_endpoint`.
- `GET /register` → **404**.
- Single bounded `POST /register` with minimal RFC-7591-ish JSON → **400 Bad Request** (HTML Express error page). No client_id issued.
- `token_endpoint_auth_methods_supported: ["none"]` remains.

Open registration is **not confirmed working** from this one probe; the endpoint remains **advertised**. Rate-limit / successful registration not re-probed (avoid registration flood).

### T9 — Authenticated path

Authenticated Cursor MCP calls succeed (`health_check` → healthy `0.9.18`; `get_user_info` returns caller email — see Part 2).

### T10 / T11 — Deferred

- Session refresh past access-token TTL not waited out.
- No token paste/decode; Graph-audience acceptance not re-proven or disproven at JWT level.

---

## Findings raised

| ID | Title | Severity | Notes |
|---|---|---|---|
| **SEC-01** | Legacy `/aloha/sse` still answers 401 (route live) | S3 | Prior O8 |
| **SEC-02** | AS still advertises open-style registration (`registration_endpoint` + `token_endpoint_auth_methods_supported: none`) though naive POST returned 400 | S3 | Prior O9 / KS-1133 sub-item residual |

### Observations (not filed as findings)

- `Access-Control-Allow-Origin: *` on 401 responses — low risk for Bearer header MCP, noted.
- `X-Powered-By: Express` — fingerprint S4, not queued unless you want it.
