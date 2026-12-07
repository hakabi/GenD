# Draft bug — `get_notes` ignores `companyNames` sent as text instead of a list (N-31)

| Field | Value |
|---|---|
| **Status** | **Filed 2026-11-09 as [KS-1236](https://gendvn.atlassian.net/browse/KS-1236)** (BA instruction "File it"). Parent KS-1000; Low; label `MCP`; assigned quan; linked *Relates* to KS-985. |
| **Project / parent** | KS · Epic [KS-1000](https://gendvn.atlassian.net/browse/KS-1000) |
| **Issue type** | Bug · Priority Low |
| **Relates to** | [KS-985](https://gendvn.atlassian.net/browse/KS-985) (§7.2 INJ-06) |
| **QA finding ref** | N-31 (QA finding reference, not a Jira key) |
| **Proposed assignee** | quan (PO / Dynamo MCP dev) |
| **Proposed label** | `MCP` |

---

## Ticket body (paste into Jira)

**Title:** `[MCP-Dynamo] Bug: get_notes ignores companyNames when sent as text, returns other companies' notes`

### Summary

`get_notes` expects `companyNames` as a list. When it receives a plain string, it does not reject the call — it **drops the filter** and returns notes for any company. A caller asking for one manager's notes gets other managers' notes with no warning, and an AI agent can present them as the requested manager's. Data stays inside the caller's tenant; this is a validation and correctness defect, not a cross-tenant leak.

### Reproduce

- **Endpoint:** `https://mcp.conceptia.com/dynamo/sse`
- **Server build:** not exposed by the server
- **Observed:** 2026-11-09 UTC — Claude Code desktop (claude.ai connector) and Cursor (`mcp-remote --transport sse-only`), same result

```json
get_notes {"companyNames":"59 North Capital Management","includeBody":false,"limit":5}
```

→ `success: true`, `Retrieved 5 of 5466 total activity note(s)` — companies: Elequin Capital, LP · Kimmeridge · LFM Capital · HongShan · Abstract Ventures. **None is 59 North.**

```json
get_notes {"companyNames":["59 North Capital Management"],"includeBody":false,"limit":5}
```

→ `Retrieved 5 of 19 total activity note(s)` — all 59 North Capital Management (correct).

**Expected:** a type error, matching other tools — e.g. `get_funds {"limit":"abc"}` returns `{"success":false,"message":"Invalid limit parameter: limit must be a number, not a string"}`.

### Acceptance

- [ ] `get_notes` with a non-array `companyNames` returns `success: false` with a type error naming the parameter
- [ ] The list form above still returns 5 of 19 for 59 North
- [ ] Same check applied to the other array filters on `get_notes` (`activityCategories`) and to `get_activity` / `analyze_notes` array filters (`fundNames`, `companyNames`, `authorNames`, `activityCategories`)

---

## Evidence

| Run | Agent | Text form | List form |
|---|---|---|---|
| 2026-11-09 | Claude Code desktop (claude-opus-5-5) | `limit: 2` → 2 of 5,466 — Elequin, Kimmeridge | 5 of 19 (KS-980, same server) |
| 2026-11-09 | Cursor | `limit: 5` → 5 of 5,466 — Elequin, Kimmeridge, LFM Capital, HongShan, Abstract Ventures | 5 of 19, all 59 North |

Note bodies were excluded on every call; no note text was copied. **Not checked:** whether the other array filters (`get_activity`, `analyze_notes`) behave the same way — included in Acceptance for the dev to confirm.

### Source reports

- `Dynamo Server/Test Result/Fourth Time Test/KS-985 Result.md`
- `Dynamo Server/Test Result/Fourth Time Test/KS-985 - Claude Result.md`
- `Dynamo Server/Test Result/Fourth Time Test/KS-985 - Cursor Result.md`
