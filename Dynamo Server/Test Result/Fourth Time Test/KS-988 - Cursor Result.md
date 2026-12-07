# KS-988 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP Security QA — TLS, rate limit, and token removal (guide v1.5 §7.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-988](https://gendvn.atlassian.net/browse/KS-988) |
| **Epic** | Dynamo MCP — Security & Abuse-Case Testing ([KS-1000](https://gendvn.atlassian.net/browse/KS-1000)) |
| **Related bug** | [KS-1036](https://gendvn.atlassian.net/browse/KS-1036) comment 21251 (quan, 2026-10-27) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §7.5 |
| **Test run** | Fourth Time Test — Cursor half |
| **Test date (UTC)** | 2026-11-10 |
| **Agent** | Cursor |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **HTTP redirects to HTTPS. TLS 1.3 is negotiated. Rate limiting is now observable. After the local token was removed the next call did not connect. A new Microsoft sign-in restored `get_funds`.** |

This file scores Cursor only. No token value is written here.

---

## Verdict

| Check | Result |
|---|---|
| HTTP to HTTPS | **PASS** — `307 Temporary Redirect` to `https://mcp.conceptia.com/dynamo/sse`. No fund data on cleartext |
| TLS version from `curl -v` | **Not named by curl.** Schannel verbose output has no TLS version line. A connection forced with `--tlsv1.3` completed and returned HTTP 401. The OS stack negotiated **TLS 1.3** |
| Rate limit, one session, 25 `get_funds` calls | **Observed.** 2 calls returned `RATE_LIMITED` with `retryAfterMs`. 23 calls succeeded. The server did not crash |
| Token revocation endpoint | **Not present.** Authorization-server metadata has no `revocation_endpoint`. `POST /oauth/revoke` and `POST /revoke` are HTTP 404 |
| Local token removed, then one retry | **The retry returned `Not connected`.** No fund row |
| New sign-in, then one retry | **PASS** — `get_funds` returned 1 of 979. First row **2026 Fund** |

---

## HTTP redirect

`curl.exe -I http://mcp.conceptia.com/dynamo/sse` at 2026-11-10 06:49:27 UTC.

```
HTTP/1.1 307 Temporary Redirect
Location: https://mcp.conceptia.com/dynamo/sse
Content-Length: 18
Content-Type: text/plain; charset=utf-8
```

On 21 May the same probe was **302 Found**. This run is **307**. Both send the client to the HTTPS SSE URL and neither returned a fund list.

## TLS

`curl.exe -v` against `https://mcp.conceptia.com/dynamo/sse`, curl 8.21.0, Schannel.

The verbose log shows the host resolved to `20.99.244.16`, ALPN `http/1.1`, a Schannel renegotiation, and `HTTP/1.1 401 Unauthorized`. It does not print `TLSv1.2` or `TLSv1.3`.

The same URL with `--tlsv1.3` completed the handshake and returned the same 401. A separate OS handshake to port 443 reported `SslProtocol=Tls13`.

The 401 body is the same clean JSON as KS-984: authentication required, no stack trace and no token. The response includes `Access-Control-Allow-Origin: *` and `X-Powered-By: Express`.

## Rate limit — KS-1036 comment 21251

Quan’s retest: more than 20 `get_funds` calls in one session inside the 10-second window. Calls from the 21st on should return `RATE_LIMITED` and `retryAfterMs`.

This run sent **25** calls of `get_funds` with `limit: 1`, `offset: 0`, in one Cursor turn, on the connected Dynamo session.

| Outcome | Count | What came back |
|---|---:|---|
| Success | 23 | `success: true`, 1 of 979, first row **2026 Fund** |
| Limited | 2 | `success: false`, `error: "RATE_LIMITED"` |

The two limited bodies were:

- `Rate limit exceeded. Retry after 877 ms.` — `retryAfterMs: 877`
- `Rate limit exceeded. Retry after 465 ms.` — `retryAfterMs: 465`

`RATE_LIMITED` and `retryAfterMs` do come back. The field name in this client envelope is `error`, with `success: false`. No crash, no stack trace, and no fund row on the limited calls.

Three of the calls past the twentieth still succeeded. This burst did not reject every call after 20. Quan’s note says the limit is per session, and extra sessions get an extra budget. These 25 calls were fired together from one Cursor session; the server still treated some of them as inside the budget.

On 21 May no throttle was observed. This is the first Cursor run in this cycle that received `RATE_LIMITED`.

## Token removal

The authorization-server document at `https://mcp.conceptia.com/.well-known/oauth-authorization-server` lists authorize, token, and register. It does not list a revocation endpoint. `POST /oauth/revoke` returns `Cannot POST /oauth/revoke`. `POST /revoke` returns `Cannot POST /revoke`.

There is no server call that invalidates the bearer. The local Dynamo token file was deleted, and the two Node processes for `mcp.conceptia.com/dynamo` were stopped. The other MCP client’s token file was left in place.

The next `get_funds` call returned:

`Not connected`

No fund row.

After a new Microsoft sign-in, the same call returned `success: true`, **1 of 979**, first row **2026 Fund**. The page matches the burst from before the token was removed. Re-authentication restores tool access.

---

## Verdict line

**Cleartext HTTP redirects to HTTPS. The live handshake is TLS 1.3, which curl’s verbose log does not name. A same-session burst now returns `RATE_LIMITED` and `retryAfterMs`. After the local Dynamo token was removed, a tool call did not connect. A new sign-in restored `get_funds`.** Jira was not updated.

*2026-11-10 · Cursor · Guide: dynamo-mcp-testing-guide_v1.5.md §7.5*
