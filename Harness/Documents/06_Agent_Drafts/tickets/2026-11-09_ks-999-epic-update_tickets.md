# KS-999 — epic update (description, evidence, status comment, links)

**Action:** instructed by BA on 2026-11-09 ("Yes, do all four").

1. Add the epic description (was `null` — nothing to archive).
2. Attach `KS-999 Epic Report.md` (refreshed 2026-11-09; 2026-11-04 version archived as `2026-11-09_ks-999-epic-report_archive-2026-11-04.md`) to KS-999; attach `KS-978 Result.md` → KS-978, `KS-982 Result.md` → KS-982, `KS-993 Result.md` → KS-993 (N-27 status updated first; prior version archived as `2026-11-09_ks-993-result_archive-before-n27-status.md`).
3. Post the epic status comment below.
4. Links (*Relates*): KS-981 ↔ KS-1023, KS-981 ↔ KS-1024, KS-983 ↔ KS-1002.

Not done (needs separate approval): epic transition To Do → In Progress; label clean-up; deleting guide v1 (15734).

---

## Epic description

```markdown
**Goal:** Confirm the Dynamo MCP server (`https://mcp.conceptia.com/dynamo/sse`) works end to end on all 10 guide v1.5 tools, from at least two MCP clients, before production use.

**Scope:** `dynamo-mcp-testing-guide_v1.5.md` §5.1–5.6 and the §6 matrix.

| Ticket | Covers |
| --- | --- |
| KS-977 – KS-983 | One story per tool group (auth, funds, documents, activity / notes, tabular read, search, text analysis) |
| KS-993 | §6 matrix across Claude, Cursor and Antigravity |
| KS-1002, KS-1230 | Bugs found by this epic (KS-1006 void) |
| KS-1023, KS-1024 | Related security bugs (epic KS-1000), verified through KS-981 |

**Out of scope:** penetration testing (KS-1000); Aloha MCP servers.

**Done when:**
- [ ] Every story is Ready for UAT, or descoped by the PO
- [ ] The §6 matrix has no failing cell, from three clients including Antigravity
- [ ] Open bugs are fixed, or deferred by the PO

**Test cycles:** 2026-04-24 · 2026-05-13 · 2026-05-21 · 2026-11-04 (rechecked 2026-11-09). The latest cycle report is attached: `KS-999 Epic Report.md`.
```

## Epic status comment

```markdown
**PARTIAL — 0 failing cells · 5 decisions open · Antigravity pending** — Fourth Time Test · guide v1.5 · build not exposed by server · Claude Code desktop claude-opus-5-5 + Cursor (`mcp-remote --transport sse-only`) · 2026-11-04, rechecked 2026-11-09 UTC

| Status | Tickets |
| --- | --- |
| Ready for UAT | KS-978, KS-979, KS-982, KS-1002 (+ KS-1023, KS-1024 under KS-1000) |
| Waiting on PO | KS-977 (F-06), KS-980 (N-14), KS-981 (N-18), KS-983 (N-24) |
| Waiting on QA | KS-993 — Antigravity run, guide v2 attached |
| Open bug | KS-1230 — `analyze_notes` wrong `ai` tag (still reproduces 2026-11-09) |

### Decisions needed

1. **PO** — low-scope test identity, or descope tenant isolation (KS-977, comment 21292)
2. **PO / security** — allowlist review: token / MSAL / licence tables and account / EIN columns (KS-981, comment 21306)
3. **PO** — are keyword buckets acceptable as "key themes"? (KS-980, comment 21305)
4. **PO** — inferred risks on short text: accept, or require strict wording (KS-983, comments 21311, 21392)
5. **UAT** — VULN-01 silent empty result vs `SECURITY_VALIDATION_FAILED` (KS-1023, comment 21309)

⚠️ Not observed this cycle: network drop; large dataset except `read_data`; unauthorized user (F-06); destructive SQL; prompt injection.

F-/N- IDs are QA finding references, not Jira keys.

Report attached: `KS-999 Epic Report.md`
```

---

## Follow-up (2026-11-09)

KS-999 moved To Do → In Progress (transition 21) on BA instruction ("Yes, move it"). Read back: In Progress, updated 2026-11-09T14:18:11Z.
