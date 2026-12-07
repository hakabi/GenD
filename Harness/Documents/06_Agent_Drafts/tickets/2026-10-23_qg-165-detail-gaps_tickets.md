# QG-169 / QG-171 — verification comments and BUG-1

**Pack:** `harness-ux` · **Observed:** 2026-10-26, ~10:00–10:20 UTC, `qops-harness.lab.gend.vn`, BA's Chrome session · **Nothing posted (D9).**
**Revision:** 26 Oct replaces the 23 Oct comments. The 23 Oct drafts are kept in the appendix. C6 (QG-152) was added on 27 Oct, observed ~03:00–03:15 UTC. C8–C10 (the QG-166 side-pane decision) were added on 27 Oct, observed ~07:30 UTC.

## Verdicts

| Ticket | Jira | Verdict | Why |
|---|---|---|---|
| QG-180 KEYS | DEVELOPMENT COMPLETE | **PASS**, checkbox 2 unmet | Re-checked 28 Oct (E7): 100 of 100 keys are distinct, and REQ-93 is one request with 13 cases. The repair (old → new keys) is still not recorded |
| QG-177 ROUNDTRIP | DEVELOPMENT COMPLETE | **PASS**, 2 caveats | 28 Oct (E7): all 5 scenarios pass. It was tested with search `Click` over 10 rows, not `risk` scrolled to row 40 |
| QG-179 CRITERIA | DEVELOPMENT COMPLETE | **PASS**, 1 caveat | 28 Oct (E7, REQ-707): all 5 scenarios pass. The only sample has 1 criterion, not 4 |
| QG-172 CASEFIRST | DEVELOPMENT COMPLETE | **PARTIAL** — amend? | 28 Oct: unchanged. Only *Landing on Cases* fails, on its And: no `?tab=cases`. Recommend dropping that line |
| QG-167 KEYNAV | DEVELOPMENT COMPLETE | **PARTIAL** — amend? | 28 Oct: Enter → pane on Cases ✓, Escape closes the pane ✓. Arrows need list focus first. Middle-click has no target |
| QG-173 STRIP | DEVELOPMENT COMPLETE | **FAIL** | 28 Oct: unchanged. The strip is below the tabs, there is no feature/labels line, and BUG-1 is still live. The `none` pill is correctly hidden on REQ-93 |
| QG-176 OPENCASE | DEVELOPMENT COMPLETE | **FAIL** | 28 Oct: unchanged. Back from a case skipped Cases and landed on `?tab=execution`. The case opens inside the request page |
| QG-166 SWAP | **Done** (28 Oct) | **PASS**, 1 not observed | Re-verified 28 Oct (C11): both Age rules hold on 19 of 19 rows, and Night is clean. The zero-case scenario wasn't observed. The 27 Oct send-back is C9 |
| QG-141 OUTCOME | Done (3 Sep) | **PASS on what is observable**, 2 spec gaps | 28 Oct (E8): `work_outcome` and `action_needed` match the rules on 100 of 100 rows. Spec gaps: (1) no `outcome` row covers `failed` with cases ≥ 1, which is 35 of 100 rows; live shows `n case created`. (2) Keys are not in creation order: 5 inversions, from the QG-180 renumbering |
| QG-165 DETAIL | Done (3 Sep) | **PASS**, 2 stale lines | 28 Oct (E9): 4 of 5 scenarios pass. *Opening a request by URL* expects Info selected; QG-172 now lands on Cases, by design. The description still says QG-166 "deletes the origin". BUG-1 (doubled tab bar) still lives on this page |
| QG-152 COUNTS | In Progress, quan (sent back 27 Oct) | **PARTIAL** | 2 scenarios pass, 1 is partial, *Nothing in flight* fails, and the 2 held-row scenarios weren't observed |

## Open questions for the BA

1. ✅ **Resolved 27 Oct: the side pane is accepted** (C8, C10). Original question: **QG-166 scope.** The developer dropped the seven-column table and the pane deletion. If the PO accepts that, the Enter scenario in QG-167 should be amended to *"opens the detail pane"* rather than failed. C5 is written to survive either answer.
2. **QG-173 pill wording.** Live shows `1 to review`, and the story says `to_review · 1` printed as-is. The list uses the same wording, so the pages agree. Either amend the story or hold the fail. C3 flags it without counting it toward the verdict.
3. ✅ **Resolved 28 Oct: BUG-1 filed as QG-182 under QG-171.** Original question: **BUG-1 parent.** Recommend QG-171, unchanged from 23 Oct.
4. **QG-152 total.** The story's description says *"Total in the current filter"*, but live, the total follows only the owner filter, not Outcome or *need you*. Either the developer fixes it or the story is narrowed to the owner filter. C6 records the gap without counting it as a scenario failure.
5. **QG-152 held rows.** The held-row scenarios need a request submitted while someone watches the list. QA must submit it: agents may not press *New request*.
6. **QG-166 Age when a request re-enters review.** The payload has no "entered `awaiting_review`" time, so C8 measures from `started_at`. On a first pass that is off only by the build time, which is minutes against a 4-hour threshold. **Assumption, not checked:** whether a request can return to `awaiting_review` without a new `started_at`. If it can, Age would read too old, and the fix is a `status_changed_at` field.

---

## C1 — Comment on QG-180 (A · Verification)

```markdown
**PASS — 2 caveats** · build not shown in the UI · Chrome, BA session · 2026-10-26 ~10:05 UTC

​```
GET /api/quests/queue?limit=100
​```
→ 100 rows, **100 distinct keys**.

​```
/requests/REQ-93
​```
→ One request, quest `c4d9d4f2`, 13 cases. The payload's `cases_count` is also 13.

The older request kept each key, and the newer one was renumbered: `adff95cd` → REQ-678, `d3f9f6f5` → REQ-676, `51ae3713` → REQ-674, `c01c42b9` → REQ-672.

⚠️ AC 2 not met: the repair is not recorded. Old REQ-90…93 links from before today now open a different request.
⚠️ Keys no longer sort by creation order (QG-141): REQ-678 was submitted on 20 Aug.
⚠️ Not observed: the other 11 collisions individually.
```

## C2 — Comment on QG-172 (A · Verification)

```markdown
**PARTIAL** · build not shown in the UI · Chrome, BA session · 2026-10-26 ~10:05 UTC

​```
/requests/REQ-93
​```
→ Cases selected, tab order Cases · Info · Execution · History. The address bar stays `/requests/REQ-93`, with **no `?tab=cases`**.

*Landing on Cases* fails its And. *A named tab still wins* and *The Cases tab stays in the bar* pass.

⚠️ Not observed: *A request that produced nothing*. None of the latest 100 requests has zero cases.
⚠️ Related: BUG-1. Info and Execution render a second Info · Execution · History tab bar, so *The other three tabs are unchanged* passes only loosely.
```

## C3 — Comment on QG-173 (A · Verification)

```markdown
**FAIL** · build not shown in the UI · Chrome, BA session · 2026-10-26 ~10:05 UTC

​```
/requests/REQ-93
​```
→ Strip: `13 cases created` · 13 produced · 0 passed · 0 failed · 13 never run · 4 categories covered.

Pass: *The counts*, *Outcome is printed* and *The prompt stays out of the way*.

Fail:
- *The strip does not displace the tabs*: the tab bar renders **above** the strip
- *Inherited labels are stated once*: no feature or labels line
- BUG-1 (raised): Info and Execution repeat the header with a raw `AWAITING_REVIEW` pill

⚠️ The pill reads `1 to review`, not `to_review · 1`. The list matches, and the BA is deciding whether to amend the story.
```

## C4 — Comment on QG-176 (A · Verification)

```markdown
**FAIL** · build not shown in the UI · Chrome, BA session · 2026-10-26 ~10:10 UTC

​```
/requests/REQ-93?tab=info  →  /requests/REQ-93  →  select "Verify successful login with valid credentials…"  →  browser Back
​```
→ The case opens at `/requests/REQ-93?case=TC_LOGIN_001`. **Back lands on `/requests/REQ-93?tab=info`**, with Info selected.

Opening a case **replaces** the Cases history entry, so Back skips it. The story says *never to Info*. REQ-100 did the same on 23 Oct.

*Opening a case* also differs: the case opens inside the request page, not *at its own address in Test cases*.

⚠️ Not observed: *A case that no longer exists*.
```

## C5 — Comment on QG-167 (A · Verification)

```markdown
**PARTIAL** · build not shown in the UI · Chrome, BA session · 2026-10-26 ~10:15 UTC

​```
/requests, nothing focused → ↓ ↓        → no row focused (activeElement = body)
Tab into the list → ↓ ↓                 → REQ-112 row: 2px solid outline + hover tint
Enter                                   → side pane opens, URL stays /requests
Escape                                  → pane closes, REQ-112 keeps focus
​```

*Moving through the list* fails its Given: arrows work only once the list has focus. *Leaving the detail page* passes. *Opening the focused row* opens the pane, which is correct only if the QG-166 decision to keep it stands.

⚠️ Not observed: middle-click. Rows are buttons with no `href`.
```

## C6 — Comment on QG-152 (A · Verification) — ✅ POSTED 2026-10-27 03:35 UTC, comment 21235

```markdown
**PARTIAL** · build not shown in the UI · Chrome, BA session · 2026-10-27 ~03:10 UTC

​```
/requests, My requests
​```
→ `19 · 10 need you · 0 running · 0 queued`, over 19 rows. *need you* is amber.

Pass: *Reading the header*, *A count is a filter*. Counts stay stable.
Partial: *Counts follow the Author filter*. The All total of 100 is the page size.
**Fail:** *Nothing in flight*. Another user's requests show `26` only, and "No active jobs." isn't in the JS.

⚠️ Not observed: held rows. `requests-new-bar` exists, but no request arrived.
⚠️ The total ignores Outcome: Closed → 100 over 0 rows.
```

## C7 — Send-back comment on QG-152 (follows C6) — ✅ POSTED 2026-10-27 03:43 UTC, comment 21236

> **Decision confirmed by BA, 27 Oct:** the total follows the Author filter only. The story line was amended at 03:45 UTC (see the archive below).
>
> ⚠️ **Gap in the posted test plan, found while building the mockup:** QA's request belongs to QA, so under the default **My requests** filter it must *not* appear. That is the story's own *Counts follow the Author filter* scenario. The held-row test only works with the Author filter set to **All requests**. C7 as posted does not say so. ✅ **Correction posted** 2026-10-27 03:52 UTC as comment 21237.
>
> ✅ **Sent back** 2026-10-27 03:56 UTC. QG-152 moved DEVELOPMENT COMPLETE → **In Progress** and was reassigned from the BA to **quan**. Demo: `06_Agent_Drafts/mockups/2026-10-27_qg-152-held-rows_mockup.html`.

```markdown
**SEND BACK** · one fix, then re-verify · 2026-10-27

**Fix:** when nothing is running or queued and nothing needs me, the header reads `No active jobs.`. Today it shows only the total, e.g. `26`.

**Decision — total:** the total follows the **Author filter only**, as built. No change needed. The story wording will be amended to match.

**Held rows — QA test, not dev work:** QA submits one request while BA has `/requests` open and scrolled halfway. Expected: a `1 new request — show` bar, and rows unmoved. Clicking it inserts the row and hides the bar.

**Closes when:** the fix is on lab and the held-row test passes.
```

---

## C8 — QG-166 re-scope: summary and description (replaces both) — ✅ APPLIED 2026-10-27 08:09 UTC

> **Decision, BA, 27 Oct:** accept the developer's side pane. The seven-column table and the pane deletion are dropped. The key stays QG-166, because QG-167 and QG-177 reference it. Kept unchanged: the zero-case, Needs me ×2 and themes scenarios. Replaced: *Opening a request* and *Coming back*. Reworded: the two Age scenarios. The original is archived at the end of this file.

**Summary:** `SWAP — Request rows with the side pane kept, and Age as the staleness signal`

```markdown
Each request is one row carrying seven facts: key, prompt, Outcome, Cases, Needs you, Author and Age. The prompt keeps its raw text, clamped to two lines.

**The side pane stays** (decision 27 Oct 2026). It is hidden until a row is selected, so the list is full width by default. Selecting a row opens the pane on the Cases tab. The pane's ↗ link opens the full page at `/requests/{key}` (QG-165). The seven-column table is dropped.

**Age measures staleness, not existence.** It counts from the request's **last state change**: the latest of `submitted_at`, `started_at`, `completed_at` and `archived_at`. No new field is needed. Age turns red only when Needs you is not `none` **and** Age is over **four hours**. The exact timestamp shows on hover.

### Author appears twice, and means two different things

The `Author` filter chooses **whose** requests appear: `My requests` (**the default**), `All requests` or `By email…`. The author on each row shows **who submitted** it, using the username Harness already holds.

### ⚠️ Needs you is a label in this story, not a button

`Fix & retry`, `n to review` and `n failing` render as **text only**. Making them actionable is QG-170 (PREFILL). **Do not wire** `Fix & retry` to `POST /api/quests/{id}/retry`: it re-runs the same prompt, which produced nothing the first time.

**Depends on:** QG-141 (OUTCOME) and QG-165 (DETAIL).

The 03_Mockups SWAP mockup shows the dropped table and is superseded.

### Acceptance

**A request that produced nothing**

* Given a request finished with zero cases
* When I open the Requests list
* Then its row shows `No cases produced`
* And the row shows `Fix & retry` as its Needs you value

**Selecting a request opens the side pane**

* Given I am on the Requests list and no row is selected
* When I click anywhere on a request row
* Then the side pane shows that request with the Cases tab selected
* And the address bar still shows `/requests`

**Opening the full page**

* Given the side pane shows a request
* When I click the pane's ↗ full-page link
* Then the browser navigates to `/requests/{key}` for that request

**Needs-me overrides the Author filter**

* Given I am signed in and two of my requests need action
* When I turn on the Needs me chip
* Then the Author filter is overridden and shows as locked
* And the list shows only my requests where `action_needed != none`

**Restoring the previous selection**

* Given the Needs me chip is on and the Author filter is locked
* When I turn the chip off
* Then the Author filter is restored to its previous selection

**Age counts from the last state change**

* Given a request was submitted five days ago and completed one hour ago
* When I open the Requests list
* Then the row shows Age as one hour, not five days
* And the row shows Age in the neutral colour

**Age turns red only when someone is blocked**

* Given a request's Needs you value is not `none` and its last state change was more than four hours ago
* When I open the Requests list
* Then the row shows Age in red
* And a request whose Needs you value is `none` shows Age in the neutral colour however old it is

**Both themes**

* Given Settings › Appearance is set to Night
* When I open the Requests list
* Then the page shows no drop shadow on any surface
* And switching Appearance back to Day shows the list correct in that theme too

### Parent

QG-169
```

## C9 — Send-back comment on QG-166 (A · Verification) — ✅ POSTED 2026-10-27 08:09 UTC, comment 21239

> ✅ **Sent back** 2026-10-27 08:16 UTC. QG-166 moved DEVELOPMENT COMPLETE → **In Progress** and was reassigned from the BA to **quan**. Both changes were confirmed by read-back.

```markdown
**SEND BACK — Age** · build not shown in the UI · Chrome, BA session · 2026-10-27 ~07:30 UTC

Side pane accepted. The description is re-scoped to match. Two Age rules remain.

​```
GET /api/quests/queue?limit=100   →  REQ-105, REQ-707
​```
→ REQ-105: submitted 18 Aug, completed 27 Aug. Age counts from **18 Aug**.
→ REQ-707: `to_review · 1` for 4 h 22 m. Age is grey, `rgb(66, 82, 110)`, as on every row.

**Fix 1:** Age counts from the latest of `submitted_at`, `started_at`, `completed_at` and `archived_at`.
**Fix 2:** Age is red when Needs you is not `none` and Age is over 4 h.

⚠️ Not observed: a zero-case row (none in the latest 100), or Night theme.
**Closes when:** both Age scenarios pass on lab.
```

## C10 — One-line amendments to QG-169, QG-167 and QG-177 — ✅ APPLIED 2026-10-27 08:10 UTC

| Ticket | Line today | Replace with |
|---|---|---|
| QG-169 | Scope: `Full-width list of seven columns; the right-hand detail pane deleted — the pane that today fills most of /requests and carries the Info, Execution and History tabs` | `One row per request carrying seven facts; the side pane kept, hidden until a row is selected (decision 27 Oct 2026)` |
| QG-169 | Sequence: `Guard: do not start QG-166 until QA have used the QG-165 detail page for real work. …` (both sentences) | *Delete.* The pane stays, so nothing is lost when QG-166 ships |
| QG-167 | *Opening the focused row*: `Then the browser navigates to that request's detail page` | `Then the side pane shows that request with the Cases tab selected` |
| QG-177 | Body: `When QG-166 deletes the right-hand detail pane, the Linked test cases block goes with it.` | `The Linked test cases block is removed from the side pane and the full page alike.` |
| QG-177 | Depends on: `QG-166 (SWAP), held pending QA use of the detail page · … The last acceptance scenario cannot be verified until QG-166 lands: do not close this story on three of four.` | `QG-166 (SWAP), re-scoped 27 Oct: side pane kept.` Delete the last sentence: the final scenario can be verified now |
| QG-177 | *Back keeps the list*: `When I open a request and then use browser Back` | `When I open a request's full page and then use browser Back`. Selecting a row no longer navigates |

**Not amended, for the QG-167 review:** *Leaving the detail page* already passes as *Escape closes the pane* (C5). *Opening in a new tab* has no target, because rows are buttons with no `href`. The ↗ link does have one. Decide both when QG-167 is reviewed.

## C11 — Re-verification comment on QG-166 after the Age fix (A · Verification) — ✅ POSTED 2026-10-28 03:25 UTC, comment 21261

> ✅ **Closed** 2026-10-28. QG-166 moved DEVELOPMENT COMPLETE → **Done** on the BA's instruction. Done was confirmed by read-back.

> Follows the dev's fix comment 21244 (2026-10-27 12:03 UTC). Observed 2026-10-28 ~03:10 UTC. Appearance was set to Night for the theme check and restored to System.

```markdown
**PASS — 1 not observed** · build not shown in the UI · Chrome, BA session · 2026-10-28 ~03:10 UTC

​```
GET /api/quests/queue?limit=100   vs   time.req-age on /requests, My requests
​```
→ 19 of 19 rows: Age counts from the latest of `submitted_at`, `started_at`, `completed_at`, `archived_at`.
→ 19 of 19 rows: red exactly when Needs you is not `none` and Age is over 4 h. 10 red, 9 neutral.

REQ-105 now counts from 27 Aug and is neutral. REQ-707 is red.

Night: background `#161A1D`, red `rgb(253, 152, 145)`. The pane and Needs me scenarios passed on 27 Oct.

⚠️ Not observed: a zero-case row. None is in the latest 100.
⚠️ REQ-707 reads `to_review · 1`, not `fix_retry` as comment 21244 says. Verdict unaffected.
```

## C12 — Two one-line amendments to QG-141 — ✅ APPLIED 2026-10-28 03:56 UTC

> QG-141 stays **Done**. Both edits bring the story in line with what shipped (E8). Neither asks the dev for anything. The original is archived at the end of this file.

**Edit 1 — the `outcome` table: add `failed` to the `n cases created` row.**

```markdown
| `n cases created` | `cases_count >= 1` and `status` in {`awaiting_review`, `successful`, `failed`} |
```

Why: no row covered `failed` with cases ≥ 1, so the table was not total, although the checkbox under it claims it is. That covers 35 of the latest 100 requests, and live already shows them as `n case created`.

**Edit 2 — the `key` checkbox: drop "sequential per-project" and "sortable by creation order".**

```markdown
* `key` is a reference in the form `REQ-1042`, unique and stable for the life of a request. Keys renumbered by the QG-180 repair do not follow creation order
```

Why: there are 5 inversions live, e.g. REQ-678 (20 Aug) sorts before REQ-112 (3 Sep). The list sorts by time, so nothing depends on key order.

**Check after edit 1:** the table stays total over all seven statuses:
- `pending` → Queued
- `running` → Running
- `awaiting_review`, `successful` and `failed` → split by `cases_count`
- `rejected` and `duplicate` → Closed

**Assumption in edit 2:** "per-project" is dropped because the dev's QG-180 comment 21224 says keys come from a *global* `request_seq`. I did not confirm this live: all 100 rows were read under *All projects*.

**Mockup:** `03_Mockups/QG-141_OUTCOME_mockup.html` was updated to match these two edits. On 28 Oct it was re-attached to QG-141 as attachment 15697, 12,175 bytes. The original is archived as `06_Agent_Drafts/mockups/2026-10-28_qg-141-outcome_ARCHIVE-original-2026-08-27.html`.

## C13 — BA verification comment on QG-141 (B · Cycle verdict) — ✅ POSTED 2026-10-28 04:20 UTC, comment 21262

```markdown
**PASS — BA verification** · 2 spec lines amended · build not shown in the UI · Chrome, BA session · 2026-10-28 ~04:00 UTC

​```
GET /api/quests/queue?limit=100
​```
→ 100 rows. `work_outcome` and `action_needed` follow the story's rules on 100 of 100.

| AC | Result | Why |
| --- | --- | --- |
| Derived `outcome` | Pass | 53 `successful`, 12 `awaiting_review` and 35 `failed`, all with cases ≥ 1 → `n case(s) created` |
| Table is total | Pass after amendment | No row covered `failed` with cases ≥ 1. Added to `n cases created` on 28 Oct |
| Outcome filter | Pass | The UI offers the 5 derived values. `?work_outcome=awaiting_review` → 0 rows |
| `action_needed` order | Pass | The BA's 19 rows: 5 `failing · n`, 5 `to_review · n`, 9 `none`. All 81 other users' rows: `none` |
| Author default | Pass | `My requests` |
| Key unique | Pass | 100 of 100 distinct |
| Key in creation order | Amended | 5 inversions from the QG-180 repair. The requirement was dropped on 28 Oct |
| Copy deep link | Pass | *Copy link* → `https://qops-harness.lab.gend.vn/requests/REQ-707` |

⚠️ Not observed: `Queued`, `Running · n of m`, `No cases produced`, `Closed` and `fix_retry`. None of these occur in the latest 100 requests.
⚠️ Not observed: "absent from every write path", a code check, and "two users differ", which needs a second account.

**Updated 28 Oct:** the description (2 lines) and the mockup attachment.
```

## C14 — Two amendments to QG-165 — ✅ APPLIED 2026-10-28 04:29 UTC (mockup left as is)

> QG-165 stays **Done**. Both edits bring the story in line with two later decisions: QG-172 (land on Cases) and the 27 Oct QG-166 decision to keep the side pane. Neither asks the dev for anything. The original is archived at the end of this file.

**Edit 1 — *Opening a request by URL*: replace its Then and And lines.**

```markdown
* Then the page shows the request key, and View prompt shows its prompt in full, untruncated
* And the Cases tab is selected, with the Info tab visible beside it
```

Why: QG-172 made Cases the landing tab, and QG-173 put the prompt on one line behind *View prompt*. Live, `/requests/REQ-93` lands on Cases, and *View prompt* shows all 184 characters (E9).

**Edit 2 — description: replace the "Nothing is removed" paragraph.**

```markdown
**Nothing is removed in this story.** The queue and its side pane keep working exactly as they do now; the new page ships alongside them. Since 27 Oct 2026, QG-166 keeps the side pane as well, so a request can be read in either place.
```

Why: the old text ends "before QG-166 deletes the origin", and QG-166 no longer deletes it.

**Mockup — ✅ UPDATED 28 Oct, reversing the recommendation below.** The BA deleted the old attachment. The revised mockup is in `03_Mockups/` and was re-attached as 15698, 12 KB (11,353 bytes), at 04:33 UTC. Changes: the page lands on Cases, Cases is the first tab, the prompt sits in the strip behind *View prompt*, the side pane is kept, and the not-found text now matches live. The original is archived as `06_Agent_Drafts/mockups/2026-10-28_qg-165-detail_ARCHIVE-original-2026-08-27.html`.

**Original recommendation:** `03_Mockups/QG-165_DETAIL_mockup.html` line 111 captions the page "Info tab, the default", and line 108 says the old pane staying "is what makes QG-166 safe". **Recommend leaving it:** it documents QG-165's own scope, before Cases existed, and QG-172 has its own mockup. If you'd rather keep the two consistent, two words change: "the default" → "before QG-172".

## C15 — BA verification comment on QG-165 (B · Cycle verdict) — ✅ POSTED 2026-10-28 04:29 UTC, comment 21263

```markdown
**PASS — BA verification** · 2 spec lines amended · build not shown in the UI · Chrome, BA session · 2026-10-28 ~04:30 UTC

​```
/requests/REQ-93   ·   /requests/REQ-93?tab=execution   ·   /requests/REQ-9999
​```

| Scenario | Result | Why |
| --- | --- | --- |
| Opening a request by URL | Pass after amendment | The key shows, and *View prompt* shows all 184 characters, matching `GET /api/quests/{id}`. It lands on Cases, per QG-172, not Info |
| The tab is part of the link | Pass | `?tab=execution` stays selected after a reload |
| An unknown key | Pass | "Request REQ-9999 was not found", with a link back to `/requests` |
| The old queue is untouched | Pass | The list and side pane are unchanged. QG-166 now keeps the pane |
| Both themes | Pass | Night: background `#161A1D`, no shadow on any of the 4 tabs. Day restored |

⚠️ Known defect on this page: Info and Execution render a second tab bar (BUG-1, not yet filed).
⚠️ Night: `.sidebar-footer` carries a surface-coloured scroll fade. It is the sidebar, not this page.

**Updated 28 Oct:** the description (2 lines).
```


---

## BUG-1 — NESTED — The request detail page shows the request twice, with two tab bars

**✅ FILED 2026-10-28 07:17 UTC as [QG-182](https://gendvn.atlassian.net/browse/QG-182)** · Bug · Medium · To Do · assigned to quan 07:25 UTC (BA instruction) · parent QG-171 · read back and verified. The filed text is this draft plus a mockup line and an evidence block from the 28 Oct live probe (`nav.tab-bar` and `nav.request-workbench__tabs`, `header.request-workbench__hero`). Mockup attached as 15699 `QG-182_NESTED_mockup.html`, 13,732 bytes. Source: `06_Agent_Drafts/mockups/2026-10-28_bug-1-nested_mockup.html`.

**Type:** Bug · **Labels:** `defect`, `harness`, `request-detail` · **Parent:** QG-171 (see Q3) · **Still live on 28 Oct**

On `/requests/{key}`, the Info, Execution and History tabs render the **whole old right-hand pane** under the strip. That includes its own header (prompt on one line, a raw status pill and a chip row) and **its own** `Info · Execution · History` tab bar. The page shows one request with two headers and two tab bars.

The second header shows the raw status `AWAITING_REVIEW` directly under the strip, which already gives the outcome. That puts both vocabularies on one screen, the confusion QG-141 removed. The two tab bars stay in sync, so nothing breaks, but the reader sees the request twice.

QG-172 and QG-173 specify one tab bar. The Cases tab is already correct.

**Depends on:** nothing. Independent of the QG-166 decision.

### Acceptance

**One tab bar**
- Given I am on a request detail page with the Info tab selected
- When I read down the page
- Then the page shows exactly one tab bar, reading Cases, Info, Execution, History
- And no second Info, Execution or History tab is visible below the strip

**One header**
- Given I am on a request detail page with the Execution tab selected
- When I read the top of the page
- Then the page shows the request key once, in the strip
- And no raw status value such as `AWAITING_REVIEW` is visible in any header

**Tab content unchanged**
- Given the Info tab shows its sections today
- When I select the Info tab after this fix
- Then the Info tab shows the same sections in the same order

**The side pane on the list is untouched**
- Given this fix is deployed
- When I select a row on `/requests`
- Then the right-hand detail pane shows its Cases, Info, Execution and History tabs as before

### Parent

QG-171

---

## Evidence

**E1 — BUG-1, `/requests/REQ-93?tab=info`, 2026-10-26**

```
tablists: ["Cases Info Execution History", "Info Execution History"]
second header: "Project: aloha" · chips REQ-93 · Tests for a new feature · 13 test cases · pill AWAITING_REVIEW
Info sections: Request ID, Request attributes, Acceptance criteria, Next step, Request setup, Lifecycle, Chat
"Linked test cases": absent (removed under QG-177)
```

The same probe ran on `/requests/REQ-114?tab=info` on 23 Oct. Selecting the inner Execution tab set `?tab=execution` and marked both bars selected.

**E2 — QG-180, queue payload, 2026-10-26**

```
quest     key       status           cases   (key on 23 Oct)
c4d9d4f2  REQ-93    awaiting_review  13      REQ-93
adff95cd  REQ-678   failed           1       REQ-93
50759e00  REQ-92    successful       10      REQ-92
d3f9f6f5  REQ-676   failed           1       REQ-92
3d582148  REQ-91    failed           1       REQ-91
51ae3713  REQ-674   awaiting_review  1       REQ-91
3ffbb640  REQ-90    successful       1       REQ-90
c01c42b9  REQ-672   awaiting_review  1       REQ-90
```

The first 30 keys in queue order: `114,113,112,678,676,674,107,106,105,104,103,672,670,101,100,99,98,97,96,95,94,666,…`

**E3 — QG-176, 2026-10-26.** The URL after selecting the case is `https://qops-harness.lab.gend.vn/requests/REQ-93?case=TC_LOGIN_001`. After `history.back()` the URL is `…/requests/REQ-93?tab=info`, and Info is selected in both tab bars. On 23 Oct the same flow went from REQ-100 to `?case=00c556f5-…` and back to `/requests`.

**E4 — QG-167, 2026-10-26.** The list is `role=listbox`, `aria-label="Requests list"`, `tabindex=0`. After ↓ ↓ with the list focused, `aria-activedescendant=requests-row-option-REQ-112` and the row class is `req-row is-focused`, with outline `solid 2px` and background `rgb(222, 235, 255)`. Each row is a `div[role=option]` holding a `button.req-row__link`, with no anchor.

**E5 — QG-172 / QG-173, `/requests/REQ-93`.** `location.href` has no query string, and Cases is selected. DOM order: tab bar, then strip (`REQ-93 · 13 cases created · View prompt`), then manifest groups Positive 5 · Security 4 · Negative 3 · and one more below the fold.

**E6 — QG-152, `/requests`, 2026-10-27 ~03:00–03:15 UTC.** The header is `div.requests-header-counts` holding four `button.requests-count-btn` elements (`-total`, `-need`, `-running`, `-queued`), each with `aria-pressed`. The *need you* number is `rgb(151, 79, 12)`, the others `rgb(23, 43, 77)`, all at weight 650.

| Action | Header | Rows | Filter state |
|---|---|---|---|
| Load, My requests | `19 · 10 need you · 0 running · 0 queued` | 19 | total pressed |
| Click *need you* | unchanged | 10 | Needs me on, owner *Locked by Needs me* |
| Click *need you* again | unchanged | 10 | stays on: no toggle-off |
| Click *running* | unchanged | 0 | Outcome = Running |
| Click *queued* | unchanged | 0 | Outcome = Queued |
| Click total | unchanged | 19 | All outcomes |
| Owner = All requests | `100 · 10 need you · 0 running · 0 queued` | 100 | Show = 100 |
| + Outcome = Closed | `100 · 10 need you · …` | 0 | *No requests match these filters.* |
| Owner = `nguyenhoangly103@gmail.com` | `26`, other counts hidden | 26 | every row's Needs you is `—` |

A search of every loaded script found `data-testid="requests-new-bar"` rendering `{n} new request{s} — show` in `requests.js`. No script contains `No active jobs`. A new request, REQ-707, existed before the page loaded, so held-row behaviour was not exercised. I restored the filters afterwards to My requests and All outcomes.

**Checked and not found:** I found no request among the latest 100 with zero cases, acceptance criteria, `fix_retry`, or a pending, running, rejected or duplicate status. That leaves QG-170 and QG-179, and the QG-175 rows other than failed, without live data to verify against.

---

**E7 — 28 Oct re-check of QG-167, 172, 173, 176, 177, 179 and 180.** Observed 2026-10-28 ~03:30–03:50 UTC in the BA's Chrome. There were no new dev comments on any of the seven since 26 Oct.
- **QG-180:** `GET /api/quests/queue?limit=100` gave 100 keys, 100 distinct, and no duplicates. REQ-93 is quest `c4d9d4f2`, 13 cases, `13 cases created`, `action_needed` `none`.
- **QG-172:**
  - `/requests/REQ-93` selects Cases, and the URL has no query string.
  - Selecting Execution gives `?tab=execution`. A reload keeps Execution selected.
  - The tab order is Cases · Info · Execution · History.
- **QG-173 and BUG-1:**
  - The tab bar is at top 58 px and the strip at 95 px, so the strip is below the tabs.
  - The strip reads `REQ-93 13 cases created View prompt nguyenhoangly103 3 months ago Copy link 13 cases produced 0 passed 0 failed 13 never run 4 categories covered`. There is no feature/labels line and no pill, which is correct for `none`.
  - REQ-707's strip shows the pill as `1 to review`.
  - Info and Execution still render a second tablist, `Info Execution History`.
- **QG-176:** the history went `?tab=execution` → `/requests/REQ-93` → case row → `/requests/REQ-93?case=TC_LOGIN_001`. Browser Back landed on `/requests/REQ-93?tab=execution`. The case opens in a sheet inside the request page.
- **QG-179 (REQ-707):**
  - Collapsed by default, the bar reads `Acceptance criteria 1`. Expanded, the criterion shows in full above the `Positive` group header, which stays visible. The tabs stay above, with Cases selected.
  - REQ-93 has no criteria and no bar.
  - The Info tab shows the same criterion under *Acceptance criteria*.
- **QG-167:**
  - With nothing focused on page load, ↓ ↓ left `activeElement` on `BODY`.
  - After focusing `[role=listbox]` "Requests list", ↓ ↓ set `aria-activedescendant` to `requests-row-option-REQ-114` (row 2), with a 2px solid outline and a `rgb(222, 235, 255)` tint.
  - Enter opened the pane on Cases, with the URL still `/requests`. Escape closed the pane.
  - No row contains an `<a href>`. Only the pane's ↗ link does.
- **QG-177:**
  - Counts: REQ-93 shows 13 on the list, 13 on the strip, and groups of 5 + 4 + 3 + 1 = 13. REQ-104 shows 1 and 1.
  - Back from the full page: I set Needs me on, searched `Click` (10 rows) and scrolled to the bottom (116 px). I selected REQ-104, clicked ↗, then went Back. Needs me was still pressed, the search still read `Click`, the pane was open again, the scroll was 136 px, and REQ-104 was visible.
  - No `Linked test cases` text appears on `/requests/REQ-93`.
- **State restored:** Needs me and search persist across reloads, so both were cleared afterwards. The list showed 19 rows and `19 · 10 need you · 0 running · 0 queued`.

**E8 — QG-141 review, 28 Oct ~04:00 UTC, BA's Chrome.** `GET /api/quests/queue?limit=100`. A `limit` over 100 returns 422 (`Input should be less than or equal to 100`). `offset`, `skip`, `page` and `before` are ignored and return the same 100 rows.
- **Outcome, as status | cases → bucket / string:**
  - `successful | ≥1 → cases_created`: 53 rows
  - `failed | ≥1 → cases_created`: 35 rows. **No row of the QG-141 table covers this case.**
  - `awaiting_review | ≥1 → cases_created`: 12 rows
  - No `pending`, `running`, `rejected`, `duplicate`, zero-case or archived rows are in the latest 100.
- **action_needed:**
  - The BA's 19 rows: `failing · n` 5 (all `failed`, 1 case), `to_review · n` 5, `none` 9. Every row follows rules 1–4, with 0 violations.
  - The 81 other users' rows: all `none`.
- **Filter:** `?work_outcome=cases_created` → 100 rows, all in bucket `cases_created`. `queued`, `running`, `no_cases` and `closed` → 0 rows each. `?work_outcome=awaiting_review` (a raw status) → 0 rows.
- **UI:**
  - *Filter by outcome* offers `All outcomes · Queued · Running · Cases created · No cases produced · Closed`.
  - *Filter by owner* is `My requests` (selected) · `All requests` · `By email…`.
- **Key:**
  - 100 of 100 keys are distinct.
  - Sorted by `submitted_at`, 5 key inversions, e.g. `REQ-678 (2026-08-20) > REQ-112 (2026-09-03)` and `REQ-638 (2026-07-31) > REQ-78 (2026-07-31)`.
  - `key_url` = `https://qops-harness.lab.gend.vn/requests/REQ-707`. On `/requests/REQ-707`, *Copy link* wrote exactly that URL; the clipboard was intercepted in-page, and nothing was pasted.
- **Not observable:**
  - `Queued`, `Running · n of m`, `No cases produced`, `Closed` and `fix_retry`: no such rows exist.
  - "Absent from every write path": a code check.
  - "Two users get different values": one account only.
- **Side finding, outside QG-141:** the list loads `limit=100` across all users and filters to *My requests* in the browser. So the BA's requests older than the 100th overall cannot be seen.

**E9 — QG-165 recheck, 28 Oct ~04:30 UTC, BA's Chrome.** QG-165 has been Done since 3 Sep (PR #82), with no comments after the dev's.
- **Opening a request by URL:**
  - `/requests/REQ-93` shows the key in the strip.
  - *View prompt* expands `.strip-prompt` to 184 characters. `GET /api/quests/{id}` gives `user_input` as 184 characters, so the prompt is in full. The list payload truncates it to 120 characters ending in `…`.
  - The landing tab is **Cases**, not Info: this is QG-172's change. The Info tab has no prompt section; the prompt lives only in the strip.
- **The tab is part of the link:** `?tab=execution` survives a reload (E7).
- **Unknown key:** `/requests/REQ-9999` reads "Request REQ-9999 was not found", followed by "It may have been removed, or the key b…" (cut in capture). It links "Back to Requests" → `/requests`.
- **Old queue untouched:** `/requests` keeps the list and the side pane. The pane is kept by the 27 Oct QG-166 decision.
- **Both themes:**
  - Night: body `rgb(22, 26, 29)`. On Cases, Info, Execution and History, the only `box-shadow` is `.sidebar-footer` (`0 -8px 16px` in the surface colour, a scroll fade).
  - Appearance was restored to System, and the page is light again.
- **BUG-1:** after the theme restore, the Cases view had 1 tablist. Info and Execution still render a second one (E7).

## Superseded — 23 Oct drafts

Kept because they record the state before the fixes.

**Triage of the four reported QG-165 gaps (23 Oct).** *Opens on Cases* is intended by QG-172. *Prompt truncated* is intended by QG-173, and *View prompt* expanded the full 242-character prompt. *Duplicated tab strip* became BUG-1. *REQ-93 not found* was the QG-180 duplicate.

**Old C1 — QG-180, 23 Oct:** STILL FAILS. 100 rows held 85 distinct keys, and `/requests/REQ-93` showed `Request REQ-93 was not found`. Superseded by the new C1.

**Old C2 — QG-172, 23 Oct:** PARTIAL. `/requests/REQ-114` had no `?tab=cases`. Unchanged on 26 Oct, and carried into the new C2.

---

## Archive — QG-152 description before the 27 Oct edit — ✅ EDIT APPLIED 2026-10-27 03:45 UTC

The read-back from Jira shows the replacement line in place, and the rest of the description matches the original below.

The original was read from Jira on 2026-10-27, last updated `2026-10-27T03:43:01Z`, and archived before the edit. **Only one sentence changes**, under *The header strip*.

**Original line:**

> Total in the current filter, then how many need the signed-in user, then the in-flight machine states.

**Replacement line, per the BA decision of 27 Oct:**

> Total for the current **Author filter only** — Outcome, search and date filters do not change it — then how many need the signed-in user, then the in-flight machine states.

<details><summary>Full original description (markdown as returned by Jira)</summary>

````markdown
A compact in-flight summary in the Requests list header, so users can see at a glance what is running or queued and whether they need to act. This story also owns **how the list behaves when data changes underneath the user** — the same rule applied to rows as to numbers.

### The header strip

```
24 · 2 need you · 1 running · 0 queued
```

Total in the current filter, then how many need the signed-in user, then the in-flight machine states.

**There is deliberately no "N awaiting review" count.** _Awaiting review_ and _need you_ are the same fact stated in two vocabularies, and showing both is the very confusion QG-141 exists to remove. `need you` is the one a person acts on; `running` and `queued` are unambiguous machine states.

**Need you** is emphasised; running and queued are neutral. Idle state reads _"No active jobs."_

### Counts update live. Rows do not.

Counts refresh without a full-page reload. **New rows are never inserted silently** — they are held behind a _"3 new requests — show"_ bar at the top of the list until the user clicks it. Rows moving under the cursor mid-triage causes mis-clicks and loses the reader's place, and the count already tells them something arrived.

### The Author filter

Where this ticket says **Author filter**, it means the **owner filter** — the control that today sits inside the queue panel reading `My requests`. Its options are `My requests` (**the default**), `All requests` and `By email…`. It is labelled _Author_ in the filter bar of the mockup. Counts follow whatever it is set to.

**Depends on:** QG-141 (OUTCOME) for `action_needed` and the derived Outcome vocabulary, and QG-166 (SWAP) for the header it lives in.

Mockup: `Harness/Documents/03_Mockups/QG-152_COUNTS_mockup.html`

### Acceptance

**Reading the header**

* Given two of my requests need action and one is running
* When I open the Requests list
* Then the header shows "need you" emphasised above the running and queued counts
* And the header shows a total that matches the number of rows in the list

**A count is a filter**

* Given the header shows a running count of three
* When I click that count
* Then the list shows only requests whose Outcome is Running
* And the header shows the matching Outcome filter now active

**Counts follow the Author filter**

* Given the Author filter is set to `My requests`
* When another user submits a request
* Then the header shows counts unchanged

**New rows are held, not inserted**

* Given I am scrolled halfway down the Requests list
* When three new requests arrive
* Then the list shows a "3 new requests — show" bar at the top
* And the list shows my current rows in the same position, unmoved

**Releasing the held rows**

* Given the "3 new requests — show" bar is displayed
* When I click it
* Then the list shows the three new requests in place
* And the bar is no longer visible

**Nothing in flight**

* Given no request is running or queued and none needs me
* When I open the Requests list
* Then the header shows "No active jobs."

### Parent

QG-169
````

</details>


## Archive — QG-166, QG-169, QG-167, QG-177 before the 27 Oct side-pane amendments — ✅ EDITS APPLIED 2026-10-27 08:09–08:10 UTC

The originals were read from Jira on 2026-10-27 ~07:25 UTC. They are archived here before any edit, for C8 and C10. Last updated: QG-166 `2026-10-23T09:28:47Z` · QG-169 `2026-09-03T05:25:17Z` · QG-167 `2026-10-26T04:49:32Z` · QG-177 `2026-10-26T04:49:25Z`. Re-read at 08:08 UTC: `updated` was unchanged on all four, so this archive is the true pre-edit text. Every read-back matched the draft. Status and assignee were not changed: QG-166 is still DEVELOPMENT COMPLETE and assigned to the BA.

**QG-166 original summary:** `SWAP — Full-width list replaces the queue and right-hand detail pane`

<details><summary>QG-166 — full original description</summary>

````markdown
The narrow queue is replaced by a full-width list of seven columns — Request, Prompt, Outcome, Cases, Needs you, Author, Age.

**The right-hand detail pane is deleted.** That is the pane which today fills most of `/requests` beside the queue and carries the Info, Execution and History tabs for the selected row — not a small side panel. QG-165 is its replacement, which is why that story ships first.

The prompt keeps today's raw text, clamped to two lines so row heights stay uniform. No derived title.

**Age measures staleness, not existence.** It shows time since the request's **last state change**, not since it was created, so a finished request from last week does not read as a problem. It turns red only when the row also has something in Needs you _and_ that has been true for more than **four hours**. The exact timestamp is available on hover.

Whole row is the click target. There is no checkbox and no multi-select — the API cannot support bulk actions (every request endpoint takes one id, no delete endpoint exists, and the only `batch` route belongs to the case catalog), so the row has no dead zone.

### Author appears twice, and means two different things

**The** `Author` chip in the filter bar is the owner filter — the control that today sits inside the queue panel reading `My requests`. Its options are `My requests` (**the default**), `All requests` and `By email…`. It chooses **whose** requests appear in the list.

**The** `Author` column shows **who submitted** each row — the username Harness already holds, `nguyenhoangly103`, `hakhoabinh`. No display-name lookup, no SSO profile work.

Same word, two jobs: one filters the list, one labels a row.

### ⚠️ Needs you is a label in this story, not a button

`Fix & retry`, `n to review` and `n failing` render as **text only**. Making them actionable is QG-170 (PREFILL).

**Do not wire** `Fix & retry` to `POST /api/quests/{id}/retry`. That endpoint re-runs the _same_ prompt, and `fix_retry` means the prompt produced nothing — re-running it unchanged produces nothing again. QG-161 is the proof: a prompt ending _"Report the Weight number of Total Fad"_ failed all six retries. The prompt has to be **edited**, which is what QG-170 provides.

**Do not start this story until QA have used the QG-165 detail page for real work and confirmed it is enough.** The day this ships, the right-hand detail pane is gone, and with it the only place a request can currently be read.

**Depends on:** QG-141 (OUTCOME) and QG-165 (DETAIL).

Mockup: `Harness/Documents/03_Mockups/QG-166_SWAP_mockup.html`

### Acceptance

_At the 8-scenario cap. Any further criterion means splitting the story, not widening it._

**A request that produced nothing**

* Given a request finished with zero cases
* When I open the Requests list
* Then its Outcome column shows `No cases produced`
* And the row shows `Fix & retry` in the Needs you column

**Opening a request**

* Given I am on the Requests list
* When I click anywhere on a request row
* Then the browser navigates to that request's detail page
* And the address bar shows the request key

**Coming back**

* Given I have scrolled the list, set a filter, and opened a request
* When I press browser back
* Then the list shows the same filter still applied
* And the list shows my previous scroll position restored

**Needs-me overrides the Author filter**

* Given I am signed in and two of my requests need action
* When I turn on the Needs me chip
* Then the Author filter is overridden and shows as locked
* And the list shows only my requests where `action_needed != none`

**Restoring the previous selection**

* Given the Needs me chip is on and the Author filter is locked
* When I turn the chip off
* Then the Author filter is restored to its previous selection

**Age counts from the last state change**

* Given a request was created five days ago and last changed state one hour ago
* When I open the Requests list
* Then the Age column shows one hour, not five days
* And the row shows Age in the neutral colour

**Age turns red only when someone is blocked**

* Given a request has had a non-empty Needs you value for more than four hours
* When I open the Requests list
* Then the row shows Age in red
* And a finished request with an empty Needs you value shows Age in the neutral colour however old it is

**Both themes**

* Given Settings › Appearance is set to Night
* When I open the Requests list
* Then the page shows no drop shadow on any surface
* And switching Appearance back to Day shows the list correct in that theme too

### Parent

QG-169
````

</details>

<details><summary>QG-169 — full original description</summary>

````markdown
## Goal

Rebuild the Harness **Requests list** so it reports the **result of the work, not the state of the machine**. Today a request that generated zero cases sits reading `awaiting_review`, telling a human they are the bottleneck when nothing was produced. Success is a QA lead answering two questions without opening a row: _is anything waiting on me?_ and _what came out of what I submitted?_ **No-go = the page still shows raw job status, or a request can still report success having produced nothing.**

## Scope

* Derived `outcome` and `action_needed`, a readable `REQ-####` key, and a case count on the list payload
* A request detail page at its own URL
* Full-width list of seven columns; the **right-hand detail pane** deleted — the pane that today fills most of `/requests` and carries the Info, Execution and History tabs
* Header counts that update live, with new rows held rather than inserted
* Date filter and body-text search
* Keyboard and browser navigation
* A one-line purpose sentence on every generated case

Out of scope: bulk actions (no API supports them), a Feature filter (live values truncate at \~47 characters), a team-wide "needs someone", and the **detail-page ticket reference** — removed from QG-164 on 27 Aug 2026; it may be built later, but not in this epic.

## Sequence

QG-141 → QG-165 → QG-166 → QG-167, with QG-164 and QG-168 in parallel and QG-170 as a follow-on.

**Guard: do not start QG-166 until QA have used the QG-165 detail page for real work.** The day it ships, the right-hand detail pane is gone — and with it the only place a request can currently be read.

The Cases tab is deliberately not ticketed — it needs a layout choice and QG-168 first.

## Reference

Specification of record: `Harness/Documents/03_Mockups/Harness_Request_List_As_Built.html`, plus one mockup per issue.
````

</details>

<details><summary>QG-167 — full original description</summary>

````markdown
QA work the list as a backlog, one request after another. Reaching for the mouse for every row is the difference between a tolerable triage pass and an avoided one. This story makes the list keyboard-driven and makes it behave like a real web page.

Nothing breaks without this story — it is the last one in the sequence and can be dropped if time runs out.

**The focus ring must be a real outline, not only a background tint.** The focused row has to be identifiable without relying on colour alone, and it must not depend on hover styling.

**Depends on:** QG-166 (SWAP).

Mockup: `Harness/Documents/03_Mockups/QG-167_KEYNAV_mockup.html`

### Acceptance

**Moving through the list**

* Given I am on the Requests list and no field has focus
* When I press the down arrow twice
* Then the second row shows a visible focus outline
* And the focused row shows the same highlight as a hovered row

**Opening the focused row**

* Given a row has keyboard focus
* When I press Enter
* Then the browser navigates to that request's detail page

**Leaving the detail page**

* Given I opened a request from the list
* When I press Escape
* Then the Requests list is shown with its filters and scroll position preserved

**Opening in a new tab**

* Given I am on the Requests list
* When I middle-click a request row
* Then the request detail page opens in a new browser tab
* And the list shows unchanged in the original tab

### Parent

QG-169
````

</details>

<details><summary>QG-177 — full original description</summary>

````markdown
The Requests list and this page describe the same thing and must not disagree. **One number**: the list's `Cases` column and the strip's _cases produced_ are the same `cases_count` from QG-141, not two counts computed separately. **One route**: a row on the list opens `/requests/{key}` on the Cases view. **One way back**: browser Back returns to the list as it was left.

This story also retires the old surface. When QG-166 deletes the right-hand detail pane, the **Linked test cases** block goes with it. This view is its replacement, and no second, differently-shaped list of a request's cases survives anywhere in Harness.

**What is retired is a block on the Info tab, not a tab.** The Cases tab added by QG-172 is permanent and is untouched by this story — contract 5 removes `Linked test cases`, and nothing else.

⚠️ **Contracts 1 and 3 are undefined until QG-180 is fixed.** `key` is not unique today — 15 of 45 keys name two different requests with different `cases_count`. _One number_ and _one route_ both assume one key means one request, so **this story cannot be verified, let alone closed, while that holds.**

**Depends on:** QG-180 (KEYS) — **blocking** · QG-141 (OUTCOME) — shipped · QG-165 (DETAIL) — shipped · QG-166 (SWAP), **held pending QA use of the detail page** · QG-172 (CASEFIRST). The last acceptance scenario cannot be verified until QG-166 lands: do not close this story on three of four.

Mockup: `Harness/Documents/03_Mockups/QG-177_ROUNDTRIP_mockup.html`

### Acceptance

**The two counts are one count**

* Given the Requests list shows `15` in the Cases column for `REQ-201`
* When I open `REQ-201`
* Then the strip shows 15 cases produced
* And the list below shows 15 rows

**A row opens the cases, not the request**

* Given I am on the Requests list
* When I select the row for `REQ-201`
* Then the Cases tab for `REQ-201` is selected

**One key, one request**

* Given the Requests list shows two rows
* When I read the key on each
* Then the two keys are different
* And opening either shows the request whose count matches its own row

**Back keeps the list as I left it**

* Given I filtered the Requests list to `Needs me`, searched `risk`, and scrolled to row 40
* When I open a request and then use browser Back
* Then the list shows the `Needs me` filter and the `risk` search still applied
* And row 40 is visible at the same scroll position

**The old block is gone, the tab is not**

* Given QG-166 and this story are both deployed
* When I open a request anywhere in Harness
* Then no `Linked test cases` block is visible on any screen
* And the Cases tab is visible and is the only place a request's cases are listed

### Parent

QG-171
````

</details>

**Evidence for C8 and C9, observed 2026-10-27 ~07:30 UTC in the BA's Chrome.** The `GET /api/quests/queue?limit=100` timestamp fields are `submitted_at`, `started_at`, `completed_at`, `archived_at` and `ac_submitted_at`. There is no `updated_at` or status-change field.
- **REQ-105:** `failed`, submitted `2026-08-18T09:08:59`, started `2026-08-27T03:02:24`, completed `2026-08-27T03:03:27`. The row's Age `datetime` is the submission time.
- **REQ-114:** `awaiting_review`, `to_review · 1`, submitted and started `2026-09-03T09:00:13`.
- **REQ-707:** `awaiting_review`, `to_review · 1`, submitted `2026-10-27T03:07:54`.
  - Selecting its row opened the pane with **Cases** selected. The URL stayed `/requests`, and the ↗ link is `href="/requests/REQ-707"`, labelled "Open REQ-707 full page".
  - The Age `title` is the raw ISO timestamp. The colour is `rgb(66, 82, 110)` at 4 h 22 m.
- **All 19 My-requests rows:** the Age colour is `rgb(66, 82, 110)` on every row.
- **Linked test cases:** the summary of the 27 Oct review says the block is already gone. It was not re-checked in this pass.


## Archive — QG-141 before the C12 amendments — ✅ EDIT APPLIED 2026-10-28 03:56 UTC

The original was read from Jira on 2026-10-28 ~03:55 UTC; it was last updated `2026-09-03T04:51:10Z`, with status Done. I re-read it before editing: `updated` was unchanged, so this is the true pre-edit text. The read-back shows both new lines in place and the rest unchanged. QG-141 stays Done. Only two lines changed.

**Original line 1, the `outcome` table row:**

```markdown
| `n cases created` | `cases_count >= 1` and `status` in {`awaiting_review`, `successful`} |
```

**Original line 2, from the `action_needed` acceptance checkboxes:**

```markdown
* `key` is a sequential per-project reference in the form `REQ-1042`, unique, stable for the life of a request, and sortable by creation order
```

<details><summary>QG-141 — full original description</summary>

````markdown
The Requests list reports the state of the machine, not the result of the work. A request that generated zero cases sits reading `awaiting_review`, telling a human they are the bottleneck when nothing was produced. This story adds four fields to the list payload so the page can say what actually happened.

`key` is a short readable reference — today the list shows a UUID fragment nobody can repeat from memory. Copying it copies the full deep link, e.g. `https://qops-harness.lab.gend.vn/requests/REQ-1042`.

`outcome` and `action_needed` are **computed on read; nothing writes them**. The column, the filter and the header count must call the same function, or the page will disagree with itself.

**Outcome replaces status everywhere it is shown.** `status` remains the raw stored field and is never displayed. This is not cosmetic: if the filter still filtered by status, selecting _Awaiting review_ would return the zero-case request — reproducing, in a different control, the defect this story exists to remove.

### Access model — and what "Author" means

**The chip labelled** `Author` in the filter bar is the owner filter. It is the control that today sits inside the queue panel reading `My requests`, and its options are unchanged: `My requests` (**the default**) / `All requests` / `By email…`. The mockup labels it _Author_ because that is the facet it filters on; the live control labels itself with the current selection. Same control, same three options, same default.

Because it defaults to `My requests`, `action_needed` is scoped to the signed-in user's own requests.

**Do not confuse it with the Author column.** The filter chooses _whose_ requests appear; the column shows _who submitted_ each row. The column shows the username Harness already holds — no display-name lookup, no SSO profile work.

No UI changes in this story.

Mockup: `Harness/Documents/03_Mockups/QG-141_OUTCOME_mockup.html`

### Acceptance — derived `outcome`

| `outcome` | Condition |
| --- | --- |
| `Queued` | `status = pending` |
| `Running · n of m` | `status = running` |
| `n cases created` | `cases_count >= 1` and `status` in {`awaiting_review`, `successful`} |
| `No cases produced` | `cases_count = 0` and `status` in {`awaiting_review`, `successful`, `failed`} |
| `Closed` | `status` in {`rejected`, `duplicate`}, or archived, or voided |

* The table is total over all seven status values
* `outcome` is absent from every write path — no column, no migration, no setter
* The Outcome filter offers the five derived values above, not the raw status list

### Acceptance — derived `action_needed`

**Evaluated top to bottom. First match wins, and exactly one value is returned.**

| # | `action_needed` | Condition |
| --- | --- | --- |
| 1 | `fix_retry` | mine, `cases_count = 0`, `status` in {`awaiting_review`, `failed`} |
| 2 | `failing · n` | mine, `n >= 1` accepted cases from this request last ran red |
| 3 | `to_review · n` | mine, `status = awaiting_review`, `cases_count >= 1` |
| 4 | `none` | anything else, including every request I did not submit |

**Why this order.** Rows 1 and 2 can never both apply — `fix_retry` requires zero cases, `failing` requires at least one accepted case. The only real collision is **2 against 3**, and `failing` wins: a failing accepted case is already costing the team on every run, while cases awaiting review are queued work that costs nothing until someone gets to them.

* Two users calling the same endpoint receive different `action_needed` for the same request
* A request with cases both awaiting review and failing returns `failing · n`, not `to_review · n`
* The Author filter defaults to `My requests` on first load
* `key` is a sequential per-project reference in the form `REQ-1042`, unique, stable for the life of a request, and sortable by creation order
* Copying the key copies the full deep-link URL, not just the reference text

### Parent

QG-169
````

</details>


## Archive — QG-165 before the C14 amendments — ✅ EDIT APPLIED 2026-10-28 04:29 UTC

The original was read from Jira on 2026-10-28 ~04:25 UTC; it was last updated `2026-09-03T05:15:21Z`, with status Done. I re-read it before editing: `updated` was unchanged, so this is the true pre-edit text. The read-back shows both edits in place, and QG-165 stays Done.

<details><summary>QG-165 — full original description</summary>

````markdown
A request can only be read today in the **right-hand detail pane** — the area that fills most of `/requests` beside the queue, carrying the Info, Execution and History tabs for whichever row is selected. It has **no URL**, so a request cannot be bookmarked, reopened, or pasted into Teams or Jira.

This story adds a real page at `/requests/{key}` carrying those same three tabs, moved across unchanged.

The deep-link format is `https://qops-harness.lab.gend.vn/requests/REQ-1042`.

**Nothing is removed in this story.** The queue and its right-hand detail pane keep working exactly as they do now; the new page ships alongside them. That is deliberate: the destination has to exist and be trusted before QG-166 deletes the origin.

The Cases tab is **out of scope**.

**Depends on:** QG-141 (OUTCOME) — the key must exist first.

Mockup: `Harness/Documents/03_Mockups/QG-165_DETAIL_mockup.html`

### Acceptance

**Opening a request by URL**

* Given a request exists with key `REQ-1042`
* When I go to `/requests/REQ-1042`
* Then the page shows the request key and its prompt in full, untruncated
* And the Info tab is visible and selected

**The tab is part of the link**

* Given I am on `/requests/REQ-1042`
* When I select the Execution tab
* Then the address bar shows `?tab=execution`
* And reloading the page shows the Execution tab still selected

**An unknown key**

* Given no request exists with key `REQ-9999`
* When I go to `/requests/REQ-9999`
* Then the page shows a not-found message naming the key
* And the page shows a link back to the Requests list

**The old queue is untouched**

* Given this story is deployed
* When I open `/requests`
* Then the queue and its right-hand detail pane show exactly as before

**Both themes**

* Given Settings › Appearance is set to Night
* When I open a request detail page
* Then the page shows no drop shadow on any surface
* And switching Appearance back to Day shows the page correct in that theme too

### Parent

QG-169
````

</details>
