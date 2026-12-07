# KS-988 — Fourth Time Test verdict comment, report attachments, KS-1036 link

**Actions (instructed by BA 2026-11-10 — "Yes, all three"):**
1. Post the Fourth Test verdict comment (below).
2. Link KS-988 "relates to" KS-1036 (N-41).
3. Attach `KS-988 Result.md`, `KS-988 - Claude Result.md`, `KS-988 - Cursor Result.md`.

No status change and no description edit in this step. KS-988 stays In Progress (CORS and revocation need a PO decision). The KS-1036 evidence comment was not part of this instruction.

---

## Comment (as posted)

~~~markdown
**PARTIAL — 5 of 7 PASS · CORS FAIL as written (Medium) · no server-side token revocation (Low) · rate limit observed for the first time · no critical finding** — Fourth Time Test · guide v1.5 §7.5 · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) + Cursor (`mcp-remote --transport sse-only`) · 2026-11-10 UTC (CORS probe 2026-11-09, KS-984)

| ID | Result | Why |
| --- | --- | --- |
| TLS-01 HTTPS only | **PASS** | `curl -I http://…/dynamo/sse` → `307` → `https://mcp.conceptia.com/dynamo/sse` (Cursor) |
| TLS-02 TLS 1.2+ | **PASS** | `--tlsv1.3` handshake completes; OS reports `Tls13`. TLS 1.0 / 1.1 not probed |
| CORS-01 Unauthorized origins rejected | **FAIL as written** | `OPTIONS` with `Origin: https://evil.example` → 204, `Access-Control-Allow-Origin: *`, methods incl. `PUT, DELETE` |
| OAUTH-01 Expiry / revocation | **PASS** · N-42 | No / bad / `alg:none` token → 401; no local token → `Not connected`; new sign-in restores `get_funds` |
| RATE-01 Burst → throttle, no crash | **PASS** (May: F) | 25 × `get_funds` in one session → 23 OK, 2 `RATE_LIMITED` (`retryAfterMs` 877 / 465); no crash |
| ERR-01 Clean error bodies | **PASS** (improved) | 8 bad inputs → short messages; `read_data` no longer echoes SQL Server text |
| ERR-02 VULN error bodies | **PASS** (May: F) | `sys.tables` join → 0 rows; unbounded → 500 / 1,000 cap |

N-42 (Low): `/.well-known/oauth-authorization-server` has no `revocation_endpoint`; `POST /oauth/revoke` and `POST /revoke` → 404. A leaked bearer stays valid until it expires.

N-43 (Info): 2 of 25 limited, not the 5 the "21st call on" wording in KS-1036 predicts. Fits a sliding 10 s window if the burst ran past 10 s; timings not recorded. Dev: confirm the window type.

Also persists: `X-Powered-By: Express` on every response (Info).

⚠️ Not observed: TLS 1.0 / 1.1 refusal or cipher list; replay of a token after Entra sign-out.

PO decisions: (1) is `*` CORS intended for this endpoint? (2) is the Entra token lifetime acceptable without revocation? If both are accepted, record it here and move to Ready for UAT.

Linked KS-1036 (rate-limit fix) — this burst is its first observed `RATE_LIMITED`.

F-/N- IDs are QA finding references, not Jira keys.

Reports attached: `KS-988 Result.md`, `KS-988 - Claude Result.md`, `KS-988 - Cursor Result.md`
~~~

## Posted (read back 2026-11-10)

- Comment **21398** posted, body matches the draft.
- Link **10510**: KS-988 relates to KS-1036.
- Attachments: 15789 `KS-988 Result.md`, 15791 `KS-988 - Claude Result.md`, 15790 `KS-988 - Cursor Result.md`.
- Status read back: **In Progress** (unchanged).
