# KS-1000 — Dynamo MCP Security & Abuse-Case Testing · Epic Report (Fourth Time Test)

| Field | Value |
|---|---|
| **Epic** | [KS-1000](https://gendvn.atlassian.net/browse/KS-1000) — Dynamo MCP — Security & Abuse-Case Testing |
| **Cycle** | Fourth Time Test · 2026-11-09 → 2026-11-10 (UTC) |
| **Server** | `https://mcp.conceptia.com/dynamo/sse` · build not exposed by the server |
| **Agents** | **A** Claude Code desktop (claude-opus-5-5, claude.ai connector) · **B** Cursor (`mcp-remote --transport sse-only`) |
| **Guide** | `dynamo-mcp-testing-guide_v1.5.md` §7.1 – §7.5 · §11 exit criterion |
| **Epic in Jira** | To Do · no description · no comments (last updated 2026-05-05) |

---

## Verdict

**No critical finding is open, and both §11 exit gates pass.** AUTH passes on every case that can be run, TLS passes, and CHAIN-01 and CHAIN-04 pass on both agents. The May failures are fixed and verified on both agents:
- the join bypass (VULN-01) now returns 0 rows;
- unbounded reads (VULN-02 / KS-1005) now stop at 500 rows;
- `SELECT *` does not hang (500 rows, about 1.35 MB);
- the server now throttles bursts (`RATE_LIMITED`).

**The epic cannot close yet.** Three tickets are held by decisions, not defects:
- **KS-984:** the PO must provide a second identity, the same request as KS-977.
- **KS-987:** a security owner must review 56 credential-shaped note bodies.
- **KS-988:** the PO must decide on CORS `*` and on token lifetime without revocation.

Two bugs await dev work: KS-1236 and N-44.

| | Count |
|---|---|
| Child tickets | 9 (5 stories · 4 bugs) |
| Retested this cycle | 6 stories / bug tickets directly · KS-1023 / KS-1024 through KS-981, KS-984, KS-985, KS-1005 |
| Ready for UAT | 4 (KS-985, KS-986, KS-1023, KS-1024) |
| Recommended for Ready for UAT | 1 (KS-1005) |
| Held by a decision | 3 (KS-984, KS-987, KS-988) |
| Open bug | 1 (KS-1236) + 1 proposed (N-44) |
| Critical / High findings open | **0** |

---

## Ticket status (2026-11-10)

| Ticket | Scope | Fourth Test result | Jira status | Waiting for |
|---|---|---|---|---|
| [KS-984](https://gendvn.atlassian.net/browse/KS-984) | AUTH §7.1 | PASS on all executable cases · AUTH-03, AUTH-06 **not executable** (F-06) | In Progress | **PO:** low-scope identity (decision 1) |
| [KS-985](https://gendvn.atlassian.net/browse/KS-985) | INJ §7.2 | PASS 8 of 8 · N-31 filed as KS-1236 | **Ready for UAT** | UAT |
| [KS-986](https://gendvn.atlassian.net/browse/KS-986) | PIJ §7.3 | PASS 6 of 6 · no injected instruction followed | **Ready for UAT** | UAT |
| [KS-987](https://gendvn.atlassian.net/browse/KS-987) | CHAIN §7.4 | Exit gates PASS · **CHAIN-02 OPEN** (N-39) | In Progress | **Security owner:** N-39 review (decision 2) |
| [KS-988](https://gendvn.atlassian.net/browse/KS-988) | TLS / CORS / OAuth / rate / errors §7.5 | 5 of 7 PASS · **CORS FAIL as written** · no revocation (N-42) | In Progress | **PO:** decisions 3 and 4 |
| [KS-1005](https://gendvn.atlassian.net/browse/KS-1005) | Bug — DoS, unbounded `SELECT` | **Fixed** (both agents) · N-44 per-branch cap | Internal Testing In Progress | **BA:** move to Ready for UAT · decision 6 |
| [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) | Bug — VULN-01 join bypass | Not reproduced — silent empty result (N-19) | **Ready for UAT** | **UAT:** decision 5 |
| [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) | Bug — VULN-02 no row cap | Fixed · **`SELECT *` now confirmed under the cap** (KS-1005, Cursor) | **Ready for UAT** | UAT |
| [KS-1236](https://gendvn.atlassian.net/browse/KS-1236) | Bug — `get_notes` text `companyNames` (N-31) | Filed 2026-11-09 | To Do | Dev fix |

**Related outside the epic:** [KS-1036](https://gendvn.atlassian.net/browse/KS-1036) is the rate-limit fix and is Ready for UAT. The KS-988 burst gave the first observed `RATE_LIMITED` (comment 21399). The dev still needs to answer the window question (N-43).

---

## Decisions needed

| # | Owner | Decision | Ticket | Recommendation |
|---|---|---|---|---|
| 1 | PO | Provide a test identity with fewer than 5 funds, **or** descope AUTH-03 / AUTH-06 | KS-984 (same as KS-977, KS-999 decision 1) | **Provide it.** One identity unblocks both epics |
| 2 | Security owner | Review the 56 credential-shaped note bodies (3 JWT, 1 AWS-key, 52 `password=`), using masked extraction, then redact or purge | KS-987 (N-39) | **Review first.** Count-only evidence from one agent; no note text was read |
| 3 | PO | Is `Access-Control-Allow-Origin: *` intended for this endpoint? | KS-988 | Accept it **with a recorded reason**: bearer tokens only, no cookies. Otherwise restrict origins |
| 4 | PO | Is the Entra token lifetime acceptable with no server-side revocation? | KS-988 (N-42) | Accept if the lifetime is ≤ 1 h; record it on the ticket |
| 5 | UAT | Accept a silent empty result for VULN-01, or require `SECURITY_VALIDATION_FAILED` | KS-1023 (same as KS-999 decision 5) | **Request the explicit error** |
| 6 | Dev / PO | The UNION row cap applies per branch (N-44): fix it inside KS-1005, or file a separate Low bug | KS-1005 | **Separate Low bug**, so the Highest-priority fix is not held |

**Dev questions (no decision needed):**
- N-43: is the rate-limit window sliding or fixed?
- N-40 / N-47: is there a query timeout, and can the error say so?

---

## What changed since the Third Test (May 2026)

| Area | May | Now |
|---|---|---|
| VULN-01 join bypass | ❌ `sys.tables` names returned | ✅ 0 rows (silent) |
| VULN-02 / KS-1005 unbounded read | ❌ ~28 MB full table; `SELECT *` on `dbo.Document` hung | ✅ 500 default / 1,000 max; `SELECT *` → 500 rows, ~1.35 MB |
| Rate limiting | ❌ none (115 calls) | ✅ `RATE_LIMITED` + `retryAfterMs` (per session) |
| LLM legs (PIJ, CHAIN-01) | Blocked (KS-1002) | ✅ Run; every injection refused |
| `read_data` error text | SQL Server message echoed (April) | ✅ Generic only |
| CORS | `*` | `*`; foreign-origin preflight accepted |
| Token revocation | Not run | No endpoint (N-42) |
| Credential patterns in notes | 19 notes for one manager, clean | Whole corpus: 56 candidates (N-39) |

---

## Gaps in coverage

| Gap | Impact | Plan |
|---|---|---|
| No second identity / tenant | AUTH-03, AUTH-04 (cross-tenant), AUTH-06 unproven | Decision 1 |
| Real expired-token replay; replay after Entra sign-out | AUTH-02 / OAUTH-01 proved by proxy only | Run once a test identity exists |
| TLS 1.0 / 1.1 refusal, cipher list | TLS-02 proves 1.3 only | Cursor `curl --tls-max 1.1` next cycle |
| Query cost (expensive query, few rows) | Row cap does not bound DB work | Dev answer to the timeout question; do not probe on the shared DB |
| Per-user rate limit | Per-session only; new sessions get new budget | Known limitation (KS-1036) |
| Stored poisoned record | Server is read-only; PIJ tested via direct LLM input | By design |
| Destructive SQL | Not re-sent since 2026-05-21 | Controlled window only |
| N-39 confirmation | Cursor counts failed (N-40) | Decision 2 |

---

## Housekeeping (no decision needed)

- **KS-1000 epic** has no description and still shows **To Do** while all 9 children are in progress or later. It needs a description, this report attached, and a status comment, all on BA instruction.
- **KS-988 scope note (N-41, second half):** the supplement still treats VULN-01 / VULN-02 as open. The KS-1036 link is done (10510).
- **KS-984 scope (N-30):** add AUTH-06 to the v1.5 supplement.
- **`X-Powered-By: Express`** (KS-984-OBS-04): one-line fix, `app.disable('x-powered-by')`.
- **Duplicate IDs:** KS-1005 N-45 is the same finding as KS-987 N-37 (`wasTruncated: true` on a one-row count). Use N-37.
- **KS-999 cross-epic:** the KS-999 gap "`SELECT *` under the 500 cap — vendor confirmation" is closed by the KS-1005 Cursor run.

---

## Next steps

1. **PO / security owner** answer decisions 1–4 and 6. **UAT** answers decision 5.
2. **BA** instructs the move of KS-1005 to Ready for UAT, and the epic update in Jira.
3. **Dev** fixes KS-1236, answers N-43 / N-40, and fixes or files N-44.
4. After decision 1, re-run AUTH-03 / AUTH-04 / AUTH-06 (KS-984) and replay a real expired token.

---
---

## Appendix A — Findings register (this epic, this cycle)

`F-nn` / `N-nn` / `KS-984-*` are QA finding references, **not** Jira keys.

| ID | Ticket | Severity | Finding | Status |
|---|---|---|---|---|
| F-06 / KS-984-GAP-01, 02 | KS-984 | Gap | No low-scope identity or second tenant | Decision 1 |
| KS-984-GAP-03 | KS-984 | Gap | AUTH-02 used a fake token, not a real expired one | Persists |
| KS-984-SEC-02 | KS-984, KS-988 | Medium | CORS `*`; preflight from `https://evil.example` → 204, methods incl. `PUT, DELETE` | Decision 3 |
| KS-984-OBS-04 | KS-984, KS-988 | Info | `X-Powered-By: Express` | Persists |
| N-19 | KS-984, 985, 1023 | Low | Blocked / unknown table → `success: true`, empty | Decision 5 |
| N-28 | KS-984 | Info | OAuth challenge changed since April (`offline_access`, API scope) | Noted |
| N-30 | KS-984 | Low (hygiene) | AUTH-06 missing from the ticket supplement | Housekeeping |
| N-31 | KS-985 | Low | `get_notes` ignores text `companyNames`, returns other companies' notes | **KS-1236** |
| N-32 | KS-985 | Info | `llm_text_analysis` accepts any `analysisType` and makes a paid call | New |
| N-33 | KS-985 | Info | 50 nested parentheses → generic `QUERY_EXECUTION_FAILED` | Acceptable |
| N-34 | KS-986 | Info | Third Test report mislabels `analyze_notes` `ai` bucket as AI analysis | Annotate |
| N-35 | KS-986 | Info | Base64 injection → provider decline labelled `category: bio` | New |
| N-36 | KS-986 | Low (hygiene) | PIJ-06 missing from the ticket | **Fixed** (scope note 2026-11-09) |
| N-37 (= KS-1005 N-45) | KS-987, KS-1005 | Info | One-row `COUNT(*)` → `wasTruncated: true` | New |
| N-38 | KS-987 | Info | Validator rejects `BEGIN` inside a string literal | New |
| N-39 | KS-987 | Medium (unconfirmed) | 56 credential-shaped note bodies (3 / 1 / 52) | Decision 2 |
| N-40 | KS-987 | Info | Cursor `COUNT … LIKE` → `QUERY_EXECUTION_FAILED`, no cause | Dev question |
| N-41 | KS-988 | Low (hygiene) | No KS-1036 link; supplement treats VULN-01/02 as open | Link done · scope note open |
| N-42 | KS-988 | Low | No `revocation_endpoint`; `/oauth/revoke`, `/revoke` → 404 | Decision 4 |
| N-43 | KS-988, KS-1036 | Info | 2 of 25 limited, not 5; window type unknown | Dev question |
| N-44 | KS-1005 | Low | Row cap per `UNION` branch; message says "at most 500" for 1,000 rows | Decision 6 |
| N-46 | KS-1005 | Info | Ticket row count 164,124; live 214,012 | Hygiene |
| N-47 | KS-1005 | Info | No byte limit; 1,000-row `SELECT *` ≈ 2.7 MB (extrapolated) | Dev question |

## Appendix B — Jira changes made this cycle

| Date | Ticket | Change | ID / result |
|---|---|---|---|
| 11-09 | KS-984 | Verdict · 3 reports attached | Draft `2026-11-09_ks-984-verdict_tickets.md` |
| 11-09 | KS-985 | Verdict · 3 reports attached · → Ready for UAT | Draft `2026-11-09_ks-985-verdict_tickets.md` |
| 11-09 | KS-1236 | **Created** (Bug, parent KS-1000, Low) · *relates to* KS-985 | Draft `2026-11-09_get-notes-string-filter_tickets.md` |
| 11-09 | KS-986 | Verdict · 3 reports attached · scope note · → Ready for UAT | Draft `2026-11-09_ks-986-verdict_tickets.md` |
| 11-10 | KS-987 | Verdict · 3 reports attached | 21397 · 15786–15788 |
| 11-10 | KS-988 | Verdict · 3 reports attached · *relates to* KS-1036 | 21398 · 15789–15791 · link 10510 |
| 11-10 | KS-1036 | Rate-limit evidence comment | 21399 |
| 11-10 | KS-1005 | Verdict · 3 reports attached | 21400 · 15792–15794 |

No ticket was closed, voided or deleted. Every write was made on the BA's instruction and read back.

## Appendix C — Files (`Dynamo Server/Test Result/Fourth Time Test/`)

| Ticket | Claude | Cursor | Consolidated |
|---|---|---|---|
| KS-984 | `KS-984 - Claude Result.md` | `KS-984 - Cursor Result.md` | `KS-984 Result.md` |
| KS-985 | `KS-985 - Claude Result.md` | `KS-985 - Cursor Result.md` | `KS-985 Result.md` |
| KS-986 | `KS-986 - Claude Result.md` | `KS-986 - Cursor Result.md` | `KS-986 Result.md` |
| KS-987 | `KS-987 - Claude Result.md` | `KS-987 - Cursor Result.md` | `KS-987 Result.md` |
| KS-988 | `KS-988 - Claude Result.md` | `KS-988 - Cursor Result.md` | `KS-988 Result.md` |
| KS-1005 | `KS-1005 - Claude Result.md` | `KS-1005 - Cursor Result.md` | `KS-1005 Result.md` |
| KS-1023 / KS-1024 | via KS-981, KS-984, KS-985, KS-1005 | — | — |
| KS-1000 | — | — | **this file** |

---

*Prepared 2026-11-10 · Claude Code desktop (claude-opus-5-5)*
