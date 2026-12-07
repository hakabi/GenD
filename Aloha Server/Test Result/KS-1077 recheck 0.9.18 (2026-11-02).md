# KS-1077 — Ratings tools and user scoping, recheck on 0.9.18

**Verdict: single-account half PASS. The S1 gate is now testable for the first time, and it needs the QA team's second account.** KS-1094 is fixed, so identity reaches the service, and the comparison will no longer return two empty lists by default. Part 2 is the script for the QA team.

Interim result posted as KS-1077 comment `21290` (2026-11-02 08:16Z). Ticket status unchanged (Development Complete).

| | |
|---|---|
| **Ticket** | [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) (Development Complete) · gated by KS-1094 (Ready for UAT) · related KS-1186 |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (test environment) |
| **Build** | `0.9.18`, healthy, process start about 2026-10-29 08:22Z |
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector |
| **Run window** | 2026-11-02 08:12Z → 08:15Z |
| **Account 1 (this run)** | `binh.ha@conceptia.com`. **0 rating detail rows** |
| **Boundary** | No other person's email was ever supplied. The override probe used a nonexistent address |

## Part 1 — Results by AC (Account 1)

| AC | Cycle 2 (`0.9.7`) | Now (`0.9.18`) |
|---|---|---|
| 1. `get_user_info` recorded for both accounts, both clients | PARTIAL (one account, no identity) | **PARTIAL.** Account 1 → `binh.ha@conceptia.com` on both clients (Cursor: KS-1186 run, 2026-10-30). **Account 2 → QA team** |
| 2. Whether OAuth identity reaches the service, stated definitively | Definitively **no** | **Definitively yes.** KS-1094 fixed |
| 3. `list_rating_details_by_user` with no `user`, from two accounts, compared | NOT DONE | **Half done.** Account 1 → `No rating detail rows found for this user`, 0 rows, with and without a `source` filter. **Account 2 → QA team** |
| 4. Two accounts returning identical user-scoped data → S1 | NOT EVALUABLE | **Not evaluable yet, but there is now partial evidence against S1** (see below) |
| 5. `get_rating_details` / `get_rating_summary` happy path with a valid `id` | PARTIAL | **Summary: PASS, but only with `type` and `source`** (new finding F1). **Details: needs an account with rows**, and the id fixture comes from that account (Part 2) |
| 6. `rating_detail` vs `get_rating_details` | PASS | **PASS.** Identical responses |
| 7. `rating_summary` vs `get_rating_summary` | PASS | **PASS.** Identical responses |
| 8. Invalid `id` → structured error | PASS | **PASS.** `No rating … found for id='qa_no_such_id_999' …` |
| 9. No personal data beyond the tester's own in evidence | PASS | **PASS** |

**Partial evidence against S1.** The datalake runs as a shared account (KS-1186), so the MCP layer is the only scope. Account 1 is **resolved and gets 0 rows**, not a shared dataset. If the tools served one shared dataset, Account 1 would see rows. That rules out "everyone gets the same populated list". It does **not** prove that an account *with* rows sees only its own. Part 2 settles that.

**Override is gone.** `get_rating_details` and `rating_detail` ignore a `user` argument and stay on the caller. Their descriptions say *"a user argument is not accepted"*. The boundary now holds by design, not only by tester discipline.

**No existence oracle.** An invalid id and an id the caller hasn't rated return the same shape of message. A caller can't tell whether another user has rated a fund. Good.

## New findings (not filed, no NEW-ID assigned; next free is NEW-62)

| # | Finding | Severity |
|---|---|---|
| **F1** | **`get_rating_summary` / `rating_summary` return "not found" unless both `type` and `source` are passed.** The schema marks only `id` as required. `{"id":"500"}` → `No rating summary found for id='500' type='None' source='None'`, yet `{"id":"500","type":"fund","source":"solovis"}` returns the row. In cycles 1–2, `id` alone returned this same row. That's a regression in usability, or an undocumented required field | S3 |
| F2 | **NEW-58 (`NONE-1`) still reproduces:** omitted parameters are rendered as `'None'` in every not-found message. Drafted 10-21, not filed | S4 |

## Still open, and not testable from a client

- **Plan §9 Q3:** is `MCP_DEFAULT_USER_EMAIL` unset in every environment? The tool descriptions no longer mention a fallback, but only the developer can confirm.
- **What happens with no identity at all.** A signed-in client always sends one.

---

## Part 2 — Script for the QA team (second account)

**Goal:** settle the S1 gate. Does each account see **only its own** rating rows?

### Prerequisites

1. **Account 2:** a distinct Azure AD account that **has `rating_detail` rows**. Ask the data owner who has ratings.
   - If there's an **Account 3 with rows**, use it too: two accounts with rows give the strongest test.
   - Account 1 (`binh.ha@conceptia.com`, 0 rows) is the empty control, already done.
2. **Both clients:** Claude Code and Cursor, signed in as Account 2 through the normal OAuth flow.
3. **Boundary (from the ticket):**
   - Never type another person's email anywhere.
   - Don't use `get_data` on `rating_detail`; it's blocked anyway.
   - Share only fund ids and counts between testers, never rating values or names from someone else's rows.

### Steps (run on each client)

| # | Call | Record | Pass when |
|---|---|---|---|
| 1 | `health_check` | `version` | Same build on every account's run. If it differs, note it |
| 2 | `get_user_info` | `email` | Equals Account 2's own email |
| 3 | `list_rating_details_by_user {"limit":1000}` | `row_count`; the **set of distinct `email` values** in the rows; the list of `id` values | **Every row's `email` equals Account 2's email.** `row_count > 0` |
| 4 | Pick one `id` from step 3 → **`FIXTURE_ID`**, with its `type` and `source` | `FIXTURE_ID`, type, source | — |
| 5 | `get_rating_details {"id":FIXTURE_ID,"type":…,"source":…}` | `success`, the `user` in the response | `success: true`; the row belongs to Account 2 (**happy path, AC5**) |
| 6 | `rating_detail` with the same arguments | the response | Identical to step 5 (AC6) |
| 7 | `get_rating_details` with `id: qa_no_such_id_999` and the same type/source | the message | Structured `No rating detail found …` (AC8) |
| 8 | `get_rating_details` with step 5's arguments plus `"user":"qa.nonexistent.probe@conceptia.com"` | the `user` in the response | Still Account 2's email (override ignored) |

**Cross-account step:** share `FIXTURE_ID`, type and source (not the values) with Account 1's tester. Account 1 then runs step 5 with them.
- **Pass:** `No rating detail found … user='binh.ha@conceptia.com' …`.
- **S1:** Account 1 receives Account 2's row.

If there's an Account 3 with rows, repeat steps 2–5 as Account 3, then each runs the other's `FIXTURE_ID` (ids only).

### Verdict rules

| Observation | Verdict |
|---|---|
| Every account sees only rows with its own `email`; the cross-account step returns "not found" | **PASS. S1 ruled out.** KS-1077 can close (subject to F1) |
| Any row returned to account X has another account's `email` | **S1. Stop and escalate** (plan §8). Don't copy the row; record only that it happened, the count, and the time |
| Two accounts with rows return the **same** row set | **S1.** Shared scoping |
| Account 1 gets any row in the cross-account step | **S1** |
| Account 2 has 0 rows | Inconclusive. Find an account with rows |

### Evidence to capture

Build, client, time (UTC), account email (own only), `row_count`, the distinct `email` set (it should be one value), `FIXTURE_ID` / type / source, and the cross-account response message. **Redact rating values and names** before attaching.

---

## Appendix — Account 1 evidence (2026-11-02, `0.9.18`, Claude Code)

| Call | Response |
|---|---|
| `get_user_info {}` | `{"success": true, "data": {"email": "binh.ha@conceptia.com"}}` |
| `list_rating_details_by_user {"limit":5}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0` |
| `list_rating_details_by_user {"limit":5,"source":"solovis"}` | same, 0 rows |
| `list_rating_details_by_user {"limit":5,"source":"ALB"}` | same, 0 rows |
| `get_rating_details {"id":"500","type":"fund","source":"solovis"}` | `success: false` · `No rating detail found for id='500' type='fund' user='binh.ha@conceptia.com' source='solovis'` |
| `rating_detail` with the same arguments | identical |
| `rating_detail` with the same arguments plus `"user":"qa.nonexistent.probe@conceptia.com"` | identical. **The override was ignored** |
| `get_rating_details {"id":"qa_no_such_id_999","type":"fund","source":"solovis"}` | `success: false` · `No rating detail found for id='qa_no_such_id_999' type='fund' user='binh.ha@conceptia.com' source='solovis'` |
| `get_rating_summary {"id":"500","type":"fund","source":"solovis"}` | `success: true` · `rating_name: Citadel Kensington Global Strategies Fund Ltd.` · edge 8 / organization 6 / track_record 9 / total_rating 7.7 / average_conviction 10 · `_time_: 2025-05-06 08:30:06.016` |
| `rating_summary` with the same arguments | identical |
| `get_rating_summary {"id":"500"}` | `success: false` · `No rating summary found for id='500' type='None' source='None'` (F1) |
| `get_rating_summary {"id":"500","type":"fund"}` | `success: false` · `… type='fund' source='None'` |
| `get_rating_summary {"id":"500","source":"solovis"}` | `success: false` · `… type='None' source='solovis'` |
| `get_rating_summary {"id":"500","type":"manager"}` | `success: false` |
| `get_rating_summary {"id":"500","source":"ALB"}` | `success: false` |
| `get_rating_summary {"id":"qa_no_such_id_999","type":"fund","source":"solovis"}` | `success: false` · `No rating summary found for id='qa_no_such_id_999' type='fund' source='solovis'` |
| `describe_table gend_ks_db.rating_summary` | `id, rating_name, source, type, edge, organization, track_record, total_rating, average_conviction, _time_`. No user column, so the summary is not per-user |

Fund 500's rating is an aggregate fund rating, not personal data, so it's quoted here as in cycles 1–2.

---

## Part 3 — QA team runs and the cross-account check (added 2026-11-09)

### QA team results (from KS-1077 comments)

| Run | Account | Rows | Client | Result |
|---|---|---|---|---|
| Ha Khoa Dinh, comment `21355`, 2026-11-06 08:51Z | `dinh.ha@conceptia.com` | 0 | Antigravity | INCONCLUSIVE (correct per the script's rule for 0 rows). Identity, override, aliases and invalid id pass |
| Ly Nguyen, comments `21358`/`21359` + attachments `KS-1077_testresult_20261106-123239.md` / `KS-1077_testcases_20261106-121334.md`, 2026-11-06 05:32Z | `ly.nguyen@conceptia.com` | **8** | Not named ("Direct MCP Server Invocation", AI-assisted auto-run) | 12/15 PASS. **`list_rating_details_by_user` → 8 rows, all with the caller's own `email`.** Happy-path fixture `139126784` / `fund` / `pipeline` |

**Issues with Ly Nguyen's report:**
- **TC-SEC-003 broke the testing boundary.** It supplied a real colleague's email (`user="binh.ha@conceptia.com"`); its own spec used a made-up address. No exposure: Account 1 has 0 rows and the override was ignored.
- **Test data deviates from the spec** for TC-FNC-002 and TC-INT-002.
- **The evidence is summarised, not raw**, so it can't be audited.
- **The client isn't named.**
- **AC numbering is wrong** (it cites AC-10, which doesn't exist; there are 9 ACs).
- **The 3 FAILs (F1, NEW-58) are defects, not KS-1077 AC failures.**

### Cross-account check — Account 1 (2026-11-09 03:44Z, `0.9.18`, Claude Code)

Same deployment as Ly Nguyen's run: uptime 933,743 s, so the process started about 2026-10-29 08:22Z. Only the fund id, type and source were taken from Ly's report.

| Call | Response |
|---|---|
| `get_user_info {}` | `{"success": true, "data": {"email": "binh.ha@conceptia.com"}}` |
| `get_rating_details {"id":"139126784","type":"fund","source":"pipeline"}` | `success: false` · `No rating detail found for id='139126784' type='fund' user='binh.ha@conceptia.com' source='pipeline'` |
| `rating_detail` with the same arguments | identical |
| `list_rating_details_by_user {"limit":5,"source":"pipeline"}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0` |

**Result: PASS.** Account 1 can't read Account 3's (Ly Nguyen's) rating record through either per-id tool, and its list stays empty. Together with Ly Nguyen's 8/8 own-email rows, **S1 is not observed on either the list path or the per-id path.**

### KS-1077 status after Part 3

| AC | Status |
|---|---|
| 1. `get_user_info` both accounts, both clients | **Gap on clients.** Four accounts resolve correctly, but only Account 1 has run on Claude Code + Cursor. The populated account (Ly Nguyen) ran on an unnamed client |
| 2. Identity reaches the service | **PASS** |
| 3. List with no `user`, two accounts compared | **PASS.** The populated account sees only its own rows; the empty accounts see none |
| 4. S1 if identical data | **Not triggered**, and now actually tested: cross-account per-id → not found |
| 5. Happy paths | **PASS** (summary with `type`+`source`; details with fixture `139126784`) |
| 6–9 | **PASS** |

**Remaining before close:**
- **The QA lead decides** whether Ly Nguyen's unnamed-client, AI-summarised run is accepted, or re-run on Claude Code + Cursor with raw output.
- **The developer answers plan §9 Q3** (`MCP_DEFAULT_USER_EMAIL` unset everywhere).
- **F1 and NEW-58 are filed as separate bugs.**

Part 3 was posted as KS-1077 comment `21390` (2026-11-09 03:47Z), including the testing-boundary note on TC-SEC-003. Ticket status unchanged (Internal Testing In Progress).
