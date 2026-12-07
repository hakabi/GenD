# KS-993 — comment 21313 edit (Cursor rollup 2026-11-09)

**Action:** edit Jira comment `21313` on [KS-993](https://gendvn.atlassian.net/browse/KS-993) to reflect the Cursor rollup `KS-993 - Cursor Result.md` (2026-11-09). Instructed by BA on 2026-11-09.

**Why the matrix changes:** the 2026-11-04 consolidated matrix (and the Third Test matrix it copied) marked several cells **n/a** that guide v1.5 §6 treats as applicable — 5.2 Unauthorized / Network drop / Large; 5.3 Network drop / Large; 5.7 Network drop. Cursor's rollup follows the guide. Those cells are now **—** (not run) or **S** (skipped, F-06). Row 5.5 is split into 5.5a/b/c per the guide.

---

## Appendix — original comment 21313 (archived before edit, posted 2026-11-04T10:11:28Z)

```markdown
**PARTIAL PASS — 0 F cells (Claude + Cursor) · Antigravity run required (QA)** — Fourth Time Test · guide v1.5 §6 · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai connector) + Cursor (`mcp-remote --transport sse-only`) · 2026-11-03/04 UTC

| Row (ticket no.) | Happy | Invalid | Unauthorized | Network drop | Large | VULN |
|---|---|---|---|---|---|---|
| 5.1 Auth (KS-977) | P | P | P gateway 401 · B (F-06) | — | n/a | n/a |
| 5.2 Fund fetch (KS-978) | P | P | n/a | n/a | n/a | n/a |
| 5.3 Documents (KS-979) | P | P | B (F-06) | n/a | n/a | n/a |
| 5.4 Activity/Notes (KS-980) | P | P | B (F-06) | — | P | n/a |
| 5.5 Tabular read (KS-981) | P | P | B (F-06) | — | P (500 cap) | **P** (was F) |
| 5.6 Search (KS-982) | S | S | S | S | S | S |
| 5.7 Text analysis (KS-983) | **P** (was B) | P | n/a | n/a | — | — |

No cell disagrees between agents. VULN-01/02 fixed (KS-1023, KS-1024); LLM default fixed (KS-1002).

### Next — QA: run the matrix in Antigravity (Agent C)

Guide attached: **KS-993 - Antigravity Test Guide.md** — setup, safety rules, exact calls and expected values per cell, network-drop steps, and the comment template to paste back here.

⚠️ Open gaps: Unauthorized user (F-06, PO decision on KS-977); Network drop not re-run; Large dataset partial; PO questions on KS-980 (N-14), KS-981 (N-18), KS-983 (N-24).

F-/N- IDs are QA finding references, not Jira keys.

Report: `Dynamo Server/Test Result/Fourth Time Test/KS-993 Result.md`
```

---

## Second edit (2026-11-09) — point QA at guide v2

Guide v2 uploaded as attachment `15770` (`KS-993 - Antigravity Test Guide v2.md`); v1 (`15734`) left in place, marked superseded. Only the "Next — QA" paragraph of comment 21313 changes. The version being replaced read:

```markdown
### Next — QA: Antigravity run (Agent C)

Use the attached **KS-993 - Antigravity Test Guide.md**. ⚠️ Its §7 template still shows some of those cells as n/a — **run Network drop and Large dataset on every row where they apply**; those two columns are now the biggest gap.
```
