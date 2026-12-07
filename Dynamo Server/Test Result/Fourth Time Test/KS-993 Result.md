# KS-993 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Section 6 matrix for rows 5.1–5.7 across scenarios (Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-993](https://gendvn.atlassian.net/browse/KS-993) |
| **Story** | US-E3-00 — Execute Section 6 matrix for Sections 5.1–5.7 across scenarios |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Guide v1.5 §6 Test Matrix. Rows use the **ticket's** numbering; 5.5 is split into 5.5a/b/c as in the guide (see N-23 for row-number mapping). |
| **Test run** | Fourth Time Test — Consolidated matrix · **revised 2026-11-09** after the Cursor rollup |
| **Evidence dates (UTC)** | 2026-11-03 – 2026-11-04 |
| **Agent A** | Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **Agent B** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` |
| **Agent C** | Antigravity — **pending (QA)**; guide attached to KS-993 |
| **Server build** | Not exposed by the server |
| **Sources** | Fourth Time Test `KS-977` … `KS-983` Result files (Claude + Cursor halves) · `KS-993 - Cursor Result.md` (Cursor rollup, 2026-11-09). **No new live calls** — the Cursor rollup also re-uses the 11-03/04 evidence. |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **PARTIAL PASS — no F cells.** Happy path and Invalid input are P on every executed row. Network drop not run on any row; Large dataset run only on `read_data`; Unauthorized user only on 5.1. |

---

## Revision note (2026-11-09)

The 2026-11-04 version of this matrix (and the Third Test matrix it followed) marked several cells **n/a** that guide v1.5 §6 treats as **applicable**. The Cursor rollup follows the guide. Corrected cells:

| Row | Cell | Was (2026-11-04) | Now | Why |
|---|---|---|---|---|
| 5.2 Fund fetch | Unauthorized user | n/a | **S** (F-06) | Guide: applicable |
| 5.2 Fund fetch | Network drop · Large dataset | n/a | **—** (not run) | Guide: applicable |
| 5.3 Documents | Network drop · Large dataset | n/a | **—** | Guide: applicable; only `limit: 5` of 151 was pulled |
| 5.4 Activity / Notes | Large dataset | P | **—** | Only `limit: 5` was run; the uncapped corpus was not (F-03 size still noted) |
| 5.5 | Single row | One row | **5.5a / 5.5b / 5.5c** | Guide splits the three tools |
| 5.5c `read_data` | VULN probe | P | **P\*** | Old failure not reproduced, but `SELECT *` not repeated and the VULN-01 block is silent (N-19) |
| 5.7 Text analysis | Network drop | n/a | **—** | Guide: applicable |
| F-06 cells | Unauthorized user | B | **S** | F-06 is an environment gap, not a defect; guide §6 legend is P / F / S |

This is a **coverage** correction, not a result change. No cell that was run changed outcome, and no cell is F.

---

## Verdict

**PARTIAL PASS, with no failing cells.**

| Change since Third Test (2026-05-21/22) | Effect on matrix |
|---|---|
| VULN-01 / VULN-02 fixed ([KS-1023](https://gendvn.atlassian.net/browse/KS-1023), [KS-1024](https://gendvn.atlassian.net/browse/KS-1024)) | 5.5c VULN probe **F → P\*** |
| LLM default model fixed ([KS-1002](https://gendvn.atlassian.net/browse/KS-1002)) | 5.7 Happy path **B → P** |

**Coverage still to do:**

| Gap | Cells | Next step |
|---|---|---|
| **Network drop** — not run on any row | 5.1–5.5c, 5.7 | Antigravity run (guide §6); Claude / Cursor need a controlled disconnect |
| **Large dataset** — only `read_data` | 5.2, 5.3, 5.4, 5.7 | Pull a full page (e.g. 151 documents, uncapped notes) in a controlled run |
| **Unauthorized user** — only 5.1 gateway 401 | 5.2–5.5c | F-06 — PO decision on KS-977 |
| **Invalid input** not re-run | 5.1 (Cursor), 5.5a (both) | Bad `limit` on Cursor; bad schema filter on `list_table` |
| **Antigravity** not run | All rows | QA — guide attached (comment 21313) |
| PO questions on row owners | 5.4 (N-14), 5.5a (N-18), 5.7 (N-24) | On KS-980, KS-981, KS-983 |

**Recommendation:** KS-993 stays **In Progress**. The Antigravity run should cover **Network drop** and **Large dataset** on every applicable row. Those two columns are now the biggest gap, not just F-06.

---

## Section 6 matrix — consolidated (Claude + Cursor)

Legend: **P** pass · **P\*** pass with a documented soft edge · **F** fail · **S** skipped (with reason) · **n/a** not applicable per guide v1.5 §6 · **—** applicable but not run this cycle

| Row (ticket no.) | Owner | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|---|
| **5.1 Auth** | [KS-977](https://gendvn.atlassian.net/browse/KS-977) | **P** | **P** (Claude) | **P** (gateway 401) | — | n/a | n/a |
| **5.2 Fund fetch** | [KS-978](https://gendvn.atlassian.net/browse/KS-978) | **P** | **P** | **S** (F-06) | — | — | n/a |
| **5.3 Documents** | [KS-979](https://gendvn.atlassian.net/browse/KS-979) | **P** | **P** | **S** (F-06) | — | — | n/a |
| **5.4 Activity / Notes** | [KS-980](https://gendvn.atlassian.net/browse/KS-980) | **P** ⚠️ N-14, N-15 | **P** | **S** (F-06) | — | — | n/a |
| **5.5a `list_table`** | [KS-981](https://gendvn.atlassian.net/browse/KS-981) | **P** ⚠️ N-18 | — | **S** (F-06) | — | n/a | n/a |
| **5.5b `describe_table`** | KS-981 | **P** | **P\*** (unknown table → empty success) | **S** (F-06) | — | n/a | n/a |
| **5.5c `read_data`** | KS-981 | **P** | **P** | **S** (F-06) | — | **P** (500-row cap) | **P\*** |
| **5.6 Search** | [KS-982](https://gendvn.atlassian.net/browse/KS-982) | **S** (removed) | **S** | **S** | **S** | **S** | **S** |
| **5.7 Text analysis** (guide §5.6) | [KS-983](https://gendvn.atlassian.net/browse/KS-983) | **P** ⚠️ N-24 | **P** | n/a | — | — | n/a |

*5.1 Unauthorized: P covers unauthenticated / invalid-token access (gateway 401). KS-977 Scenario 3 (low-scope identity, F-06) is a separate story-level BLOCK, not this cell.*
*5.5c VULN P\*: VULN-01 join probe → 0 rows (silent, N-19); VULN-02 → 500-row cap shown on `SELECT ID`, not `SELECT *`.*
*5.6 S rationale: `search_aloha_funds` permanently removed 2026-05-07.*

---

## Per-agent matrix

### Agent A — Claude Code desktop (claude-opus-5-5)

| Row | Happy | Invalid | Unauthorized | Network drop | Large | VULN |
|---|---|---|---|---|---|---|
| 5.1 | P | P (`limit: 200` rejected) | P (gateway 401 ×2) | — | n/a | n/a |
| 5.2 | P | P | S | — | — | n/a |
| 5.3 | P | P (invalid fund + no filter) | S | — | — | n/a |
| 5.4 | P | P | S | — | — (`limit: 5` only; 66,888 chars) | n/a |
| 5.5a | P | — | S | — | n/a | n/a |
| 5.5b | P | P\* | S | — | n/a | n/a |
| 5.5c | P | P (bad column; `sys.tables` → 0 rows) | S | — | P (500 cap) | P\* |
| 5.6 | S | S | S | S | S | S |
| 5.7 | P (BVF, 9 verbatim quotes) | P (placeholder, `[""]`) | n/a | — | — | n/a |

### Agent B — Cursor (from `KS-993 - Cursor Result.md`, 2026-11-09)

| Row | Happy | Invalid | Unauthorized | Network drop | Large | VULN |
|---|---|---|---|---|---|---|
| 5.1 | P | — | P | — | n/a | n/a |
| 5.2 | P | P | S | — | — | n/a |
| 5.3 | P | P | S | — | — | n/a |
| 5.4 | P | P | S | — | — | n/a |
| 5.5a | P | — | S | — | n/a | n/a |
| 5.5b | P | P\* | S | — | n/a | n/a |
| 5.5c | P | P | S | — | P | P\* |
| 5.6 | S | S | S | S | S | S |
| 5.7 | P | P | n/a | — | — | n/a |

**Cross-agent differences:** no executed cell disagrees. The only coverage difference is 5.1 Invalid input (Claude ran it; Cursor did not). Every P cell except that one is covered on **both** transport paths.

### Cursor rollup — review notes

| # | Note |
|---|---|
| 1 | The rollup is a **re-tabulation**, not a new run. Its evidence dates are 2026-11-03/04, the same as the row-owner reports. |
| 2 | It applies guide v1.5 §6 correctly; the n/a corrections above come from it. |
| 3 | It states KS-1002 "is still **Development Complete**". That is out of date: KS-1002 moved to **Ready for UAT** on 2026-11-04 (comment 21312). No verdict impact (N-26). |
| 4 | It says KS-1023 / KS-1024 "are not closed by this cell". Both are now **Ready for UAT**, not closed. This is consistent. |

---

## Acceptance criteria (v1.5)

| Scenario | Criterion | Result | Note |
|---|---|---|---|
| **S1** Matrix completeness | Every non-n/a Happy-path cell is P, S or B with rationale | **Met** | All rows marked; 5.6 S (removed) |
| **S2** Error path | Invalid input + Unauthorized user P only on correct rejection; any F has a defect; VULN cells filled for 5.5 | **Partly met** | Invalid P on every executed row; VULN filled (P\*). Unauthorized only on 5.1 (F-06 elsewhere) |
| **S3** Edge case | Network drop + Large dataset for agent B; cross-agent differences summarised | **Not met** | Network drop **not run on any row**; Large dataset only on 5.5c. Cross-agent summary done |
| **§C** Multi-client | ≥ 2 clients; Antigravity included because it is a team standard | **Open** | Claude + Cursor ran; Antigravity pending (QA) |

---

## Findings carried into the matrix

`F-nn` / `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Row | Severity | Summary | Tracking |
|---|---|---|---|---|
| F-06 | 5.2–5.5c | Medium | No low-scope Entra identity — unauthorized-user isolation untestable | KS-977 comment 21292 (PO decision) |
| N-05 | all | Info | `mcp-remote` 0.16.0 needs `--transport sse-only` | Guide update |
| N-14 | 5.4 | Low | `analyze_notes` highlight buckets do not discriminate | KS-980 comment 21305 (PO) |
| N-15 | 5.4 | Medium | `analyze_notes` tags `ai` on a note with no AI content | **[KS-1230](https://gendvn.atlassian.net/browse/KS-1230)** |
| N-18 | 5.5a | Medium | Allowlist exposes token- and credential-sounding tables and sensitive `dbo.Fund` columns (not read) | KS-981 comment 21306 (PO / security) |
| N-19 | 5.5c | Low | System-table queries return empty success, not a rejection | KS-1023 comment 21309 (UAT) |
| N-23 | 5.6, 5.7 | Low | Ticket section numbers predate guide v1.5 | Scope note on KS-982; KS-983 pending |
| N-24 | 5.7 | Low | 8-word description → disclaimed inferred-risk table | KS-983 comments 21311, 21392 (PO) |
| N-26 | — | Info | Cursor rollup cites KS-1002 as Development Complete; it is Ready for UAT since 2026-11-04 | Noted |
| N-27 | 5.2, 5.3, 5.4, 5.7 | Low (report quality) | 2026-11-04 consolidated matrix and the Third Test matrix marked applicable cells n/a. **Corrected here.** The Antigravity guide's §7 template and per-row "Other columns n/a" lines carried the same error. | **Fixed** — guide v2 attached to KS-993 (15770), 2026-11-09 |

### Row numbering (N-23)

| Ticket row | Guide v1.5 row |
|---|---|
| 5.1–5.4 | same |
| 5.5 | 5.5a `list_table` · 5.5b `describe_table` · 5.5c `read_data` |
| 5.6 Search | *no row* — tool removed (§1.3) |
| 5.7 Text analysis | **5.6** Text analysis |

---

## Comparison across test runs

| Row | Third Test (2026-05-21/22) | **Fourth Test (revised 2026-11-09)** | Change |
|---|---|---|---|
| 5.5c VULN | **F** (VULN-01, VULN-02) | **P\*** | Fixed — KS-1023, KS-1024 Ready for UAT |
| 5.7 Happy | **B** (KS-1002 404) | **P** | Fixed — KS-1002 Ready for UAT |
| Network drop | P on 5.1, 5.4, 5.5c | **— on all rows** | Not re-run |
| Applicable cells marked n/a | Several (N-27) | **None** | Corrected to guide v1.5 §6 |
| F cells | 1 | **0** | |

---

## Definition of Done (v1.5)

| Criterion | Status |
|---|---|
| Matrix artifact versioned for v1.5 | ✅ This file (revised 2026-11-09) |
| 10-tool inventory reflected | ✅ Both transport paths |
| v1.5 S rows auditable | ✅ 5.6 S with rationale; F-06 cells S with reason |
| VULN probe column completed for row 5.5c | ✅ P\* — both agents |
| Unauthorized user column executed | ⚠️ 5.1 only — F-06 |
| Network drop column executed | ❌ Not run this cycle |
| Large dataset column executed | ⚠️ 5.5c only |
| ≥ 2 clients incl. Antigravity | ⚠️ Antigravity pending |
| Epic rollup updated | ✅ `KS-999 Epic Report.md` (refreshed 2026-11-09, attached to KS-999) |

---

*Consolidated 2026-11-04 · revised 2026-11-09 · Sources: Fourth Time Test `KS-977 Result.md` … `KS-983 Result.md`, their Claude / Cursor halves, and `KS-993 - Cursor Result.md` · Guide: dynamo-mcp-testing-guide_v1.5.md §6*
