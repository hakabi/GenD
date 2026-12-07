# KS-980 — comment 21305 edit (N-15 filed as KS-1230)

**Action:** edit Jira comment `21305` on [KS-980](https://gendvn.atlassian.net/browse/KS-980). Instructed by BA on 2026-11-09.

**Why:** the comment says the N-15 bug is "drafted, not yet filed". It was filed as [KS-1230](https://gendvn.atlassian.net/browse/KS-1230) (To Do) and linked to KS-980 at 2026-11-04T07:20:44Z. Option A also said KS-980 moves to UAT "once the N-15 bug is filed"; the real dependency is the KS-1230 fix.

**Changes (two lines only):**

| Before | After |
|---|---|
| `Bug drafted, not yet filed (N-15).` | `Filed as [KS-1230](…) (To Do) (N-15).` |
| `N-14 closes; KS-980 moves to Ready for UAT once the N-15 bug is filed` | `N-14 closes; KS-980 moves to Ready for UAT once KS-1230 is fixed` |

---

## Appendix — original comment 21305 (archived before edit, posted 2026-11-04T07:18:18Z)

```markdown
**PASS (S1–S3) — PO decision needed on** `analyze_notes` highlights — Fourth Time Test · guide v1.5 §5.4 · build not exposed by server · Cursor (`mcp-remote --transport sse-only`) + Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) · 2026-11-04 UTC

| Scenario | Result | Why |
| --- | --- | --- |
| S1 Happy path | **PASS** | Both agents: 41 activities (`Date` DESC) and 19 notes for 59 North, identical over two calls; `analyze_notes` succeeds (not affected by KS-1002); all snippets verbatim from notes |
| S2 Invalid fund / company | **PASS** | Controlled empty results on all three tools, no leakage (F-02) |
| S3 No notes | **PASS** | `analyze_notes` on zero notes → `total 0`, `highlights {}`, `comparison null` — nothing invented |
| Unauthorized user | **BLOCKED** | No second Entra identity (F-06) — PO decision on KS-977 |
| Security scan | **PASS** | No token, secret or password material |

```json
analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}
```

→ `"highlights":{..., "ai":["36 South2016Q4 — 2017-04-04"]}` — the note has no AI content (reproduced twice). Bug drafted, not yet filed (N-15).

### Decision needed — PO (N-14)

For 59 North, 6 of 7 highlight buckets (`strategy`, `macro`, `risk`, `performance`, `ai`, `energy`) list the **same five notes**, with subject + date only. Does this satisfy S1's "summarize the key themes"?

| Option | Result for KS-980 |
| --- | --- |
| **A** — Keyword buckets are the intended design | N-14 closes; KS-980 moves to Ready for UAT once the N-15 bug is filed |
| **B** — Themes must discriminate between notes | New story for `analyze_notes` theme logic; KS-980 waits on it |

⚠️ Not observed: a real fund with activity but zero notes; a prompt-injection case in note text.

F-/N- IDs are QA finding references, not Jira keys.

Report: `Dynamo Server/Test Result/Fourth Time Test/KS-980 Result.md`
```
