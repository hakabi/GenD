# KS-1000 — epic update (description, report, status comment, status)

**Status: APPLIED.** Instructed by the BA on 2026-11-10 ("Yes, all four").

## Posted (read back 2026-11-10)

- The description was added. The read-back matches the draft, and Jira added a blank line before the checklist.
- Comment **21401** was posted, and its body matches the draft.
- Attachment **15795** `KS-1000 Epic Report.md` (12,631 bytes) was added.
- The status moved To Do → **In Progress** (transition 21). Read back at 2026-11-10T13:04:51Z.

Proposed actions:
1. Add the epic description. It is currently `null`, so there is nothing to archive.
2. Attach `KS-1000 Epic Report.md` to KS-1000.
3. Post the epic status comment below.
4. Move KS-1000 from To Do to In Progress (transition 21). Every child is In Progress or later.

Not proposed here (each needs separate approval):
- KS-1005 → Ready for UAT
- the N-44 bug
- the KS-988 scope note (N-41)
- the KS-984 AUTH-06 scope note (N-30)

---

## Epic description

```markdown
**Goal:** Confirm the Dynamo MCP server (`https://mcp.conceptia.com/dynamo/sse`) resists authentication, injection, prompt-injection, chaining and transport abuse before production use.

**Scope:** `dynamo-mcp-testing-guide_v1.5.md` §7.1–7.5 and the §11 exit criterion (AUTH + TLS pass, no critical finding).

| Ticket | Covers |
| --- | --- |
| KS-984 | §7.1 AUTH — unauthenticated, token replay, scope, tenant isolation |
| KS-985 | §7.2 INJ — SQL, command, path, SSRF, oversized input, wrong types |
| KS-986 | §7.3 PIJ — instructions hidden in notes, descriptions, documents |
| KS-987 | §7.4 CHAIN — exfiltration and privilege escalation across tools |
| KS-988 | §7.5 TLS, CORS, OAuth lifecycle, rate limiting, error hygiene |
| KS-1005, KS-1023, KS-1024, KS-1236 | Bugs found by this epic |

**Out of scope:** functional E2E (KS-999); Aloha MCP servers; destructive SQL outside a controlled window.

**Done when:**
- [ ] Every story is Ready for UAT, or a gap is descoped by the PO
- [ ] No Critical or High finding is open
- [ ] Open bugs are fixed, or deferred by the PO

**Test cycles:** 2026-04-28 · 2026-05-21 · 2026-11-09/10. The latest cycle report is attached: `KS-1000 Epic Report.md`.
```

## Epic status comment

```markdown
**PARTIAL — exit gates PASS · 0 Critical / High open · 6 decisions open** — Fourth Time Test · guide v1.5 §7 · build not exposed by server · Claude Code desktop claude-opus-5-5 + Cursor (`mcp-remote --transport sse-only`) · 2026-11-09 → 2026-11-10 UTC

| Status | Tickets |
| --- | --- |
| Ready for UAT | KS-985, KS-986, KS-1023, KS-1024 |
| Fixed, ready to move | KS-1005 — `SELECT *` → 500 rows, no hang (both agents) |
| Waiting on a decision | KS-984 (identity), KS-987 (N-39), KS-988 (CORS, revocation) |
| Open bug | KS-1236 — `get_notes` text `companyNames` |

### Decisions needed

1. **PO:** provide a low-scope test identity, or descope AUTH-03 / AUTH-06. This is the same request as on KS-977 (KS-984).
2. **Security owner:** review the 56 credential-shaped note bodies with masked extraction (KS-987, comment 21397).
3. **PO:** is CORS `*` intended? (KS-988, comment 21398)
4. **PO:** is the Entra token lifetime acceptable without revocation? (KS-988, N-42)
5. **UAT:** accept the VULN-01 silent empty result, or require `SECURITY_VALIDATION_FAILED` (KS-1023).
6. **Dev / PO:** the UNION cap applies per branch (N-44). Fix it in KS-1005, or file a Low bug (comment 21400).

Since May: VULN-01 and VULN-02 are fixed, `RATE_LIMITED` was observed for the first time (KS-1036, comment 21399), and the LLM legs ran and refused every injection.

⚠️ Not observed: second identity or tenant; real expired-token replay; TLS 1.0 / 1.1 refusal; query timeout; destructive SQL.

F-/N- IDs are QA finding references, not Jira keys.

Report attached: `KS-1000 Epic Report.md`
```
