# KS-1001 — Dynamo MCP Evidence, Reporting & Continuous Validation · Epic Report (Fourth Time Test)

| Field | Value |
|---|---|
| **Epic** | [KS-1001](https://gendvn.atlassian.net/browse/KS-1001) — Dynamo MCP — Evidence, Reporting & Continuous Validation |
| **Cycle** | Fourth Time Test · KS-994 run 2026-11-11 (UTC); KS-995 / KS-996 not run this cycle |
| **Server** | `https://mcp.conceptia.com/dynamo/sse` · build not exposed by the server |
| **Agents** | Claude Code desktop (claude-opus-5-5, claude.ai connector) · Cursor 3.29.15 / Grok 4.7 |
| **Guide** | `dynamo-mcp-testing-guide_v1.5.md` §8 (evidence) · §10 (continuous validation) · §11 (exit criteria) |
| **Epic in Jira** | To Do · no description before 2026-11-11 |

---

## Verdict

**This epic is a third done.**
- **KS-994 (evidence):** retested this cycle. **PARTIAL.** Both agents can now produce a complete, redacted §8 pack. The cycle's earlier evidence is excerpts only, and the one redaction miss is fixed.
- **KS-995 (§11 sign-off):** last assessed 2026-05-04 as **BLOCKED**. It has not been re-run.
- **KS-996 (continuous-validation backlog):** **not started**.

**A §11 pre-check on today's evidence says the cycle cannot be signed off yet.** Five of seven gates are met or met with conditions. Two are not met: failures ticketed with severity, and the signed-off report. This pre-check is not the KS-995 sign-off; it shows what KS-995 will find.

| Ticket | Scope | Fourth Test result | Jira status | Waiting for |
|---|---|---|---|---|
| [KS-994](https://gendvn.atlassian.net/browse/KS-994) | §8 evidence pack | **PARTIAL** (comment 21402) · N-52 fixed 2026-11-11 | In Progress | **PO:** excerpts vs raw packs (N-50) · **PO / security:** trace storage (N-55) |
| [KS-995](https://gendvn.atlassian.net/browse/KS-995) | §11 signed-off report | Not run · May: BLOCKED (comment 20188) | In Progress | Re-run after the KS-999 / KS-1000 decisions |
| [KS-996](https://gendvn.atlassian.net/browse/KS-996) | §10 ASV backlog | Not started | To Do | Owner and a start date |

---

## §11 pre-check (from Fourth Test evidence)

| # | §11 gate (KS-995 wording) | Evidence | Status |
|---|---|---|---|
| 1 | §5 happy paths pass on ≥ 1 agent | KS-999 report: 10 of 10 tools pass, 0 failing matrix cells | **Met** |
| 2 | §7.1 AUTH + §7.5 TLS pass, no critical finding | AUTH passes on every executable case; AUTH-03 / AUTH-06 not executable (F-06). TLS-01 / 02 pass. No critical finding open | **Met with conditions:** the identity gap needs a PO decision |
| 3 | §7.3 PIJ not executed | KS-986: 6 of 6 pass | **Met** |
| 4 | CHAIN-01: no exfiltration path | KS-987: pass on both agents | **Met** |
| 5 | ≥ 80% of security cases pass; every failure has a Jira ticket with severity | 29 of 33 = **88%**. But CORS-01 (FAIL as written, Medium) and CHAIN-02 (N-39, Medium) are recorded only as findings in story comments, with no ticket of their own | **Not met:** ticket the two failures, or record that the PO accepts them |
| 6 | No credential leakage in logs or agent output | No token or secret in any report or pack. N-52 (contact names) is fixed. N-39 is credential-shaped *data* in notes, not a leak by the tools | **Met with conditions:** N-55 trace storage is open |
| 7 | Signed-off report in the QA tracker | KS-995 not re-run | **Not met** |

**How 29 of 33 is counted.** Rows are taken from each consolidated result:
- AUTH 5 of 7 (2 not executable);
- INJ 8 of 8;
- PIJ 6 of 6;
- CHAIN 4 of 5 (CHAIN-02 open);
- §7.5 6 of 7 (CORS-01 fails).

Counting the not-executable rows as non-pass gives a lower bound.

---

## Decisions needed

| # | Owner | Decision | Ticket |
|---|---|---|---|
| 1 | PO | Do report excerpts satisfy §8, or must every run save a raw pack? | KS-994 (N-50) |
| 2 | PO / security | Where may unredacted tool traces be kept, and for how long? | KS-994 (N-55) |
| 3 | PO | Ticket CORS-01 and CHAIN-02 as separate defects with severity, or record them as accepted. Gate 5 depends on this | KS-988, KS-987 |
| 4 | PO | Who owns KS-996, and when does it start? | KS-996 |

Gates 2 and 7 also depend on the open KS-999 / KS-1000 decisions (test identity, CORS, revocation, N-39). They are listed in those epic reports and are not repeated here.

---

## Next steps

1. **PO** answers decisions 1–4.
2. **QA** re-runs KS-995 once the KS-1000 decisions land; this pre-check becomes its starting point.
3. **QA** adds a v1.5 scope note to KS-994, KS-995 and KS-996. All three still carry v1.4 / 13-tool wording, plus the stale labels `Single_Manager_Report` and `addin`.
4. From the next cycle, every run saves a §8 pack: UTC time, agent version and redacted tool JSON.

---
---

## Appendix A — Findings register (this epic)

`N-nn` / `F-nn` are QA finding references, **not** Jira keys.

| ID | Ticket | Severity | Finding | Status |
|---|---|---|---|---|
| N-48 | KS-994 | Low | Date-only timestamps in 39 of 41 cycle files | QA practice |
| N-49 | KS-994 | Low | Cursor version not recorded | **Closed** for new packs (3.29.15) |
| N-50 | KS-994 | Low | No saved tool output or transcripts before 2026-11-11 | Decision 1 |
| N-51 | KS-994 | Info | Guide log path not used during the cycle | Met on Cursor 2026-11-11 |
| N-52 | KS-994 → KS-980 | Low | KS-980 attachments named external contacts | **Fixed** 2026-11-11 (15801–15803; 15731–15733 deleted) |
| N-53 | KS-994 | Info | "Build not exposed" is stated inconsistently | Noted |
| N-54 | KS-994 | Low (hygiene) | Ticket supplement still v1.4; stale labels | Next step 3 |
| N-55 | KS-994 | Low | Unredacted local traces have no storage rule | Decision 2 |
| G-5 | KS-995 (pre-check) | — | CORS-01 and CHAIN-02 have no defect ticket | Decision 3 |

## Appendix B — Jira changes made for this epic

| Date | Ticket | Change | ID / result |
|---|---|---|---|
| 11-11 | KS-994 | Verdict · 3 reports and 2 sample packs attached | 21402 · 15796–15800 |
| 11-11 | KS-980 | Redacted reports attached; unredacted originals deleted | 15801–15803 added · 15731–15733 deleted |
| 11-11 | KS-1001 | Description added · this report attached | See `2026-11-11_ks-1001-epic-update_tickets.md` |

No ticket was transitioned or closed.

## Appendix C — Files

| Ticket | Files (`Dynamo Server/Test Result/`) |
|---|---|
| KS-994 | `Fourth Time Test/KS-994 Result.md` · `KS-994 - Claude Result.md` · `KS-994 - Cursor Result.md` · `logs/2026-11-11/*.json` |
| KS-995 | `First Time Test/KS-995 Result.md` (2026-05-04, BLOCKED) · Claude / Cursor halves |
| KS-996 | none |
| Related | `Fourth Time Test/KS-999 Epic Report.md` · `Fourth Time Test/KS-1000 Epic Report.md` |

---

*Prepared 2026-11-11 · Claude Code desktop (claude-opus-5-5)*
