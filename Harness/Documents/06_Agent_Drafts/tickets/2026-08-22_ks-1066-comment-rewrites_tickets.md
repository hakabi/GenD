# KS-1066 comment rewrites — before / after

**Pack:** `aloha-mcp-qa` · Epic **KS-1066** · **Date:** 22 Aug 2026
**Contract:** `_ticket-style.md` §11 · `aloha-mcp-qa.md` §6
**Status:** 🟡 Draft. Nothing posted to Jira — the BA pastes these.

Two real comments, rewritten to the contract. Nothing is deleted; interpretation is compressed and
future work is moved out of the comment body.

---

## 1 · KS-1086 — verification of a fix

**Genre A.** Current comment (20808, 19 Aug): **164 words**. Rewrite: **86 words**.

### Rewrite — paste this

```markdown
**PASS** · build `0.9.7` · Claude Code CLI 2.1.228, native HTTP · 2026-08-19 03:07 UTC

​```json
{"fund_id":"99999999","search_term":"Citadel Kensington Global Strategies","start_date":"2025-01-01"}
​```
→ `Fund '99999999' not found in Solovis or Elasticsearch`

Explicit `fund_id` beat a `search_term` that *would* have resolved to fund 500 — a stronger proof than
the happy-path case in the fix report. Schema documents both directions.

⚠️ Not observed: `search_term_ignored: true` — this probe errored at lookup first. Side effect: the O7
Python-dict error repr is also fixed.
```

### What changed

| Cut | Why |
|---|---|
| `**Result: Passed, Sent to QA for next stage**` at the foot | The verdict is already the first word. Stating it twice costs a line and adds nothing |
| *"Re-tested independently on Claude Code (native HTTP) against the live endpoint, build 0.9.7, 2026-08-19 03:07 UTC."* | Same four facts, as a metadata line instead of a sentence |
| *"Test run — the inverse of the fix report's case, which is a stronger proof:"* | Announced the evidence before showing it. The point now sits **after** the result, where it lands harder |
| *"The tool used the explicit `fund_id` and ignored a `search_term` that would have resolved successfully to fund 500. Precedence is real behaviour, not a coincidence of the happy path."* | Two sentences making one point |
| Quoted schema strings in full | The claim *"schema documents both directions"* is checkable in one click. The quotes belong in the report |

**Kept in full, deliberately:** the verdict, build, client, transport, timestamp, the exact JSON, the
exact error string, the inverse-case insight, the `search_term_ignored` caveat, and the O7 side effect.
Every one of those is something a later QA acts on.

---

## 2 · KS-1070 — story cycle verdict

**Genre B.** Current comment (20824, 21 Aug): **~480 words**. Rewrite: **~280 words** — at the cap, not
under it, because this run genuinely found a lot. Once the "to raise" items are filed it collapses to
links and drops to roughly **200**.

### Rewrite — paste this

```markdown
**FAIL — recommend reopening.** 3 of 6 ACs unmet · build `0.9.7` · Cursor IDE + Claude Code CLI 2.1.228 · 2026-08-20
Full report: `Aloha Server/Test Result/2nd Test/KS-1070 2nd Consolidated report.md`

| AC | Prev | Now | Why |
|---|---|---|---|
| AC1 Native HTTP | Pass | **Pass** | — |
| AC2 OAuth on two clients | Pass | **Fail** | 1 of 2; the two were never simultaneously live |
| AC3 Own Azure AD account | Pass | **Fail** | Still one QA identity — hard gate for KS-1077 |
| AC4 Client name + version | Pass | **Pass** | — |
| AC5 Survives restart | Partial | **Fail** | 8/8 cold starts `needsAuth`, 10–21 Aug. No refresh token persisted — scope lacks `offline_access` — yet the server advertises `refresh_token` in `grant_types_supported`. **A product defect, not the process gap we recorded** |
| AC6 Time to first tool list | Pass | **Pass** | 35 tools, not 34 |

⚠️ **New S1 — needs its own security ticket.** The token Aloha accepts carries `aud` = Microsoft Graph,
`scp` including `Files.Read.All`, beyond the advertised `openid profile user.read`. MCP requires a
server to reject tokens issued for another resource.

**To raise:** S1 token `aud` · refresh-token bug · catalog drift (`get_cambridge_benchmarks` added —
clean re-dump into KS-1071) · duplicate `conceptia-aloha` registration, the connector answering while
the native path is dead — **confirm which path the 07 Aug evidence used** · secondary security (PKCE
`plain` still offered, no HSTS, `WWW-Authenticate` resource is the host not the endpoint) · two Azure AD
accounts unprovisioned · Antigravity still `mcp-remote` (NEW-1)

**Still open:** KS-1094 — O4, `get_user_info` still returns "No user email found in request headers" on
all three surfaces though the token carries `upn`/`unique_name` · KS-1077 stays blocked

**Next:** reopen KS-1070 · KS-1071 may proceed
```

### What changed

**The whole "Three things that matter" section is gone.** Its content did not go anywhere — it moved:

| Was | Now |
|---|---|
| Item 1, AC5 root cause (5 sentences) | The **Why** cell on the AC5 row |
| Item 2, the S1 security finding | Its own ⚠️ block, because it is the one thing that must not be skim-read past |
| Item 3, O4 still open | One line under **Still open**, next to its ticket |

That single move — *the "why" belongs in the table row, not in a paragraph below the table* — accounts
for most of the reduction. The Prev/Now table was already the best thing in this comment; it just was
not carrying its share of the load.

**"For QA to investigate later" became "To raise".** Five bullets of future work sitting in a comment is
lost work — nobody re-reads a comment thread to build a backlog. Each item becomes a ticket or a
Findings Register line, and the comment then carries one line of links.

⚠️ **Action for the BA:** the seven "to raise" items are **not filed**. Until they are, this comment is
the only record of them. File first, then paste the version with links.

---

## Appendix · Measured

| Comment | Author | Words |
|---|---|---|
| KS-1086 · dev re-test request | PO | 55 |
| KS-1086 · QA confirmation | QA | 22 |
| KS-1086 · BA verification | **BA** | **164** |
| KS-1070 · QA client verification | QA | ~150 |
| KS-1070 · BA consolidated summary | **BA** | ~340 |
| KS-1070 · BA retest | **BA** | **~480** |

The BA's comments run 3–8× the other participants' on the same tickets. That gap, not absolute length,
is the thing worth closing — the PO and QA comments are already the right size for what they carry.
