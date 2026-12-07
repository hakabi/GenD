# Claude Code Session Handoff — Aloha MCP 2nd Test Cycle + KS-1102 Design Review

> **Epics touched:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) (Aloha MCP QA) · KS-1102 (Aloha UI rewrite — Confluence only)
> **Session tester:** Bình Hà Khoa via Claude Code CLI **2.1.228**
> **Transport actually used:** the **claude.ai `conceptia-aloha` connector**, not the native `.mcp.json` entry — see §6, this matters
> **Session dates:** 2026-08-20 → 2026-08-25
> **Server throughout:** **0.9.7**, deployed 2026-08-14T08:24:34Z, **never restarted** (verified four times, §5)
> **Purpose:** so the next session picks up without re-deriving anything.

---

## 1. What was delivered

| Output | Count | Where |
|---|---:|---|
| Claude result reports, KS-1070 … KS-1084 | **15** | `2nd Test/KS-10xx 2nd Claude Result.md` |
| Consolidated reports (Claude + Cursor merged) | **15** | `2nd Test/KS-10xx 2nd Consolidated report.md` |
| Dated drift baseline, 35 tools | 1 | `Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| Jira comment drafts (Parts A / B / C) | 1 | `2nd Test/_Jira comment drafts.md` |
| **Jira comments posted** | **21** | §3 |
| Confluence page edited | 1 | page `540901379` → **v10** |

**Every story now has a dual-client consolidation.** That closes the **PEER-1** gap cycle 1 carried — its own Definition of Done required a second reviewer and never got one.

---

## 2. Cycle verdict, and the three things behind it

**FAIL** — both clients independently. **6 FAIL · 8 Pass with findings.**

Smoke pass rate **≈57%** (Cursor, 30 tools) / **≈63%** (Claude, 35 tools) against an 80% bar. Different scopes, same side of the line.

**But six of twelve filed bugs are fixed**, and the remediation is real. Do not read the FAIL as a stalled effort.

Three things block a pass:

1. **Sessions last 75 minutes.** No refresh token is persisted. Both testers lost their session during a single day. This makes the server impractical regardless of features and is the highest-value fix.
2. **`smpublic_dashboard` fails on every call** (DASH-1) — both V2 and V3, every window length. It worked in cycle 1. **Most likely introduced by the fixes that closed KS-1085/1086/1088.**
3. **TLS 1.0 and 1.1 are accepted**, serving full application responses. The criterion cycle 1 could not measure.

**The verification result worth repeating:** two testers verified all twelve filed bugs blind, then checked the Jira status board. **The correlation is exact** — all six *Development Complete* verify fixed or improved, all six *In Progress* verify still reproducing. No false positives either way.

---

## 3. Jira state — what is posted and what is not

**Posted (21 comments):**

| When | Tickets | Comment IDs |
|---|---|---|
| 2026-08-21 | KS-1070 | `20824` |
| 2026-08-25 | KS-1085, 1086, 1087, 1088, 1090 (**close**) · KS-1089 (**re-scope**) | `20833`–`20838` |
| 2026-08-25 | KS-1071 … KS-1084 (14 story comments) | `20839`–`20852` |

**Nothing was transitioned.** No status changed, no resolution set. **The six bugs verified fixed still carry `resolution: null`.**

### NOT posted — Part C, 15 new bugs

Drafted and ready in `_Jira comment drafts.md`, never created. **These are the session's largest piece of unfinished work.**

| Priority | Items |
|---|---|
| **File as security tickets, not QA rows** | **TLS-1** (TLS 1.0/1.1 accepted) · **Audience confusion** (`aud` = Microsoft Graph, `scp` incl. `Files.Read.All`) |
| **File alongside the Part A closures** | **DASH-1** — it is a side effect of the very fixes those closures certify. Closing five bugs without it tells a cleaner story than the evidence supports |
| High | CB-1, CB-3 (Cambridge), NEW-22 (`search_crbm_index` starvation), session durability |
| Medium, **twice-discovered** | LIST-1, O10, SPECIAL-CHARS, NEW-6, NEW-20, ERR-REG-1, ENV-1, CB-2 |

Those eight "twice-discovered" items were deferred without tickets in cycle 1 and **re-found from scratch by this cycle**, at full cost, because nothing in Jira recorded they were already known. That is the concrete cost of the DEFER-1 process gap.

---

## 4. Corrections made — do not re-derive these

Five things I got wrong or found misstated, all now fixed in the artifacts:

| What | Correction |
|---|---|
| **GD-1** (`get_data` `truncated` flag) | Not a new finding — it is **[KS-1092](https://gendvn.atlassian.net/browse/KS-1092)** + **[KS-1093](https://gendvn.atlassian.net/browse/KS-1093)**, both filed in cycle 1. Corrected in the KS-1071 report |
| **KS-1092 evidence** | Cursor's `fund_manager` case (**696 rows**) is **below** the 1000 cap — `truncated: false` is correct there. **Use the unfiltered `fund_ror` case** (exactly 1000 rows). Attaching `fund_manager` would look like a false positive |
| **NEW-25** | Mechanism misstated on the ticket. `Search_Funds` matches `fund_id` on the **solovis index only** — ALB ids are not matched. Dual-client confirmed. **Fix the wording in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) before verifying it**, and cover a solovis id *and* an ALB id |
| **O7** | Claude recorded *fixed*, Cursor recorded *regressed form*. **Both right about different things** — the original dict-repr defect is fixed; a *new* raw-Python-in-errors problem exists in the same tool via DASH-1. **Close O7, file DASH-1** as two items |
| **KS-1071 34-vs-35** | The 2026-08-20 Cursor dump showing 34 tools was a **dump artifact**, not a per-client difference. Both clients see 35 |

---

## 5. Server state — nothing has shipped since 2026-08-14

Checked four times across the session. Every `health_check` implies the **identical** process start:

| Check | Implied start |
|---|---|
| 2026-08-20 | 2026-08-14T08:24:34.690Z |
| 2026-08-21 (Cursor) | 2026-08-14T08:24:34Z |
| 2026-08-22 | 2026-08-14T08:24:34.693Z |
| **2026-08-24** | **2026-08-14T08:24:34.686Z** |

Elapsed wall time matches elapsed uptime to **0.0 seconds** over five days. **No redeploy, no restart, not even a process bounce.**

**Consequence:** every finding in the 15 consolidated reports still describes the live server exactly. Nothing needs re-verification before acting on it. The six fixes landed in the 0.9.7 deployment on 2026-08-14; nothing has moved since.

---

## 6. Operational gotchas — these cost time this session

**The connector is not the native path, and this can mislead you.** `claude mcp list` shows **two** registrations for the same URL:

```
claude.ai conceptia-aloha : ✔ Connected        <- the one that actually served tools
conceptia-aloha (HTTP)    : ! Needs authentication   <- the native .mcp.json entry, never authed
```

Tools respond happily through the connector while the native path is dead. **A tester can conclude the native client is authenticated when it is not.** Worth confirming which path any historical evidence used — recorded as **DUP-REG**.

**Sessions die after 75 minutes and need a full browser re-auth.** The connector expired mid-session at 2026-08-22T16:18Z after 37 hours and blocked 10 stories until re-authorised. Budget for this. Re-auth is via claude.ai connector settings, or `/mcp` in an interactive terminal for the native entry.

**Large responses spool to files.** `get_data` (2.0–2.3 MB), `get_cambridge_benchmarks` (1.1 MB), `get_fund_crbm` (371 KB), `equity_beta` (72 KB) all exceed the inline budget. **Analyse them with `grep`/`wc`, never read them whole.**

**`jq` is not installed on this machine.** Use `grep -oE` or `node -e` instead — this wasted a couple of turns.

**JQL ignores the `fields` list and returns full descriptions.** A 14-issue query blew the token limit. It spools to a file; grep that instead.

**Cursor's MCP logs rotate.** `%APPDATA%/Cursor/logs/*/mcp-server-user-conceptia-aloha.log` is where the AC5 restart forensics came from — the 2026-08-10 session's log had already been pruned by the time I re-read it. **Capture that evidence when you find it.**

**Heredocs fail on complex markdown in Git Bash.** Use the Write tool for any substantial file.

---

## 7. Non-QA work this session — KS-1102 design review

**Confluence page `540901379`** — *2026-08-24 Design Review: Questions for KS* — edited to **v10**.

**What changed:** the page mixed two actors. Now consistent — **"you" = KS** (the customer answering), **"the user" = the end user in Aloha**. 14 instances changed to end-user *user*; 17 correctly meaning KS left untouched. Also fixed a stale column reference ("Your answer" → "KS Feedback"), an inconsistent A5 answer, and typos. **An info panel was added** defining the convention — delete it if unwanted.

### Two drafts written but NOT applied

The user asked for these in chat and explicitly said not to touch Confluence:

**B7 — change from "add a search box" to "add a filter"** for the Public/Private fund tables. Draft in the 2026-08-25 chat. Links to A5 (the *Owned by KS* filter is the natural home for it) and proposes asset class as the filter axis. Note the tension with **B6**, which drops Manager Name — so manager is deliberately not offered as an axis.

**D2 — corner roundings.** The page's current answer, *"standardise on the most common value and apply it everywhere,"* **would make things worse**: the most common value is 7px, which on a 4px-tall progress bar renders as a lozenge and flattens the KPI cards from 10px. The page's claim of "no pattern" is also wrong — I counted the mockup CSS: **32 declarations, 9 values, clustered cleanly by element size**. Recommended a four-step scale — **2 / 4 / 8 / 10px plus 50%** — where nothing moves more than 2px.

**Also worth tidying:** `Design_Reference.md` §8 lists radius as open question **D-3 for KS**, while the page has it in the no-decision-needed section. Drop D-3 so KS isn't asked something the page tells them to ignore. And the *"3px everywhere"* row in §7 is **Harness's** convention in a do-not-cross-contaminate table — not a proposal for Aloha.

---

## 8. Open items for the next session

| # | Item | Why it matters |
|---|---|---|
| 1 | **File Part C** — 15 bugs, starting with TLS-1 + audience confusion as security tickets | Two High security findings sit outside any queue |
| 2 | **Close KS-1085, 1086, 1087, 1088, 1090; re-scope KS-1089** | Verified fixed, still `resolution: null` |
| 3 | **Re-scope KS-1089 using the user's own framing** from comment `20812` — *is `indirect` expected to return historical values?* — not mine | Theirs is the sharper question, and quan already named the root cause (`use_returns` vs `returns` column) |
| 4 | **Verify two error-message wordings** flagged in KS-1079 §10 | The two halves recorded slightly different text for the semicolon rejection and the inverted-date message. Almost certainly paraphrase, but that story catalogues text verbatim |
| 5 | **Apply the B7 and D2 Confluence drafts** if approved | §7 |
| 6 | **Provision the second QA Azure AD account** | Blocks [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s S1 gate for a **third** cycle. Plan §10 entry criterion 2, never met |
| 7 | **Get plan §9 Q3 / Q7 / Q10 answered in writing** | Three [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) criteria have been blocked on owner rulings since 2026-08-05 |
| 8 | **Add a regression column to the next triage** | DASH-1 was caught only because both testers went beyond the filed bugs |

---

## 9. Things that are true and easy to get wrong

- **"No S1" means not demonstrated, not ruled out.** The two-account comparison has never run. Under O4 both accounts would return empty anyway, so running it today proves nothing. The order is **fix KS-1094 → provision the account → compare**.
- **KS-1086's title describes the old defect.** "search_term overrides fund_id" is no longer current behaviour — anyone verifying by title will misread it.
- **The safe-usage guidance published with the cycle-1 verdict contains a false line.** *"Do not expect the `include_*` flags to shrink `fund_analyzer`"* is wrong on 0.9.7 and discourages a control that now works.
- **KS-1070 already has its comment** (`20824`, 2026-08-21). Do not repost.
- **`get_cambridge_benchmarks` is the only tool that advertises a `limit` and ignores it.** Worse than having no limit, because the caller believes they bounded the call.

---

## 10. File index

| Artifact | Path |
|---|---|
| This handoff | `Aloha Server/Test Result/2nd Test/Claude Session Handoff 2026-08-25.md` |
| Previous handoff (cycle 1) | `Aloha Server/Test Result/Claude Session Handoff.md` |
| Claude halves ×15 | `2nd Test/KS-1070 … KS-1084 2nd Test Result.md` |
| Cursor halves ×15 | `2nd Test/KS-1070 … KS-1084 2nd Test Result.md` |
| **Consolidated ×15** | `2nd Test/KS-1070 … KS-1084 2nd Test Result.md` |
| Jira comment drafts (A/B/C) | `2nd Test/_Jira comment drafts.md` |
| **Drift baseline, 35 tools** | `Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| Prior baselines | `Test Guide/02_Aloha_MCP_Tool_Reference.md (§2)` (34, was canonical) · `-2026-08-11.md` (R1–R11 rules) |
| Cycle-1 triage sheet (**stale**) | `Test Result/KS-1083 1st Test Result.md` — indexes ~30 of ~60 findings |
| 2nd-cycle triage index | `2nd Test/KS-1083 2nd Test Result.md` §10 |
| Plan §9 / §10 / §11 | `Test Guide/01_Aloha_MCP_Test_Plan.md` |
| Design review page | https://gendvn.atlassian.net/wiki/spaces/QG/pages/540901379 (v10) |
| Design reference (radius, D-3) | `Aloha Modernization/01_UI_Rewrite_KS-1102/Design_Reference.md` |

**Redaction:** no tokens, credentials, connection strings or third-party PII in any artifact this session. Credential inspection was limited to field names and JWT claim names. No third-party `user=` override, no SQL bypass payloads, no `POST /register`.
