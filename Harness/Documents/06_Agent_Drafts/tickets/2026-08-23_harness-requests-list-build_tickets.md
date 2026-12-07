# Tickets — Requests list build

**Pack:** `harness-ux` · **Slug:** `harness-requests-list-build` · **Epic:** QG-169 *Harness Request List as Built*
**Plan:** `plans/2026-08-23_harness-requests-list-build_plan.md`
**Status:** ✅ Filed. Eight issues live under QG-169; `CASES` deliberately not created.

This file mirrors the eight Jira issues. Acceptance is Gherkin per the `nl-flow.js` parser contract,
except where a rule must be total over an enum — there it is a decision table.

---

## 1. Decisions taken

| | Decision |
|---|---|
| **Scope shape** | Full swap: list **and** detail page, right-hand detail pane removed. Backend first. Full-stack vertical slices. |
| **"Needs you"** | Personal — the signed-in user's own requests. |
| **Request key** | Sequential per-project, `REQ-1042`. |
| **Outcome** | Derived on read, never stored. `status` stays raw and is never displayed. |
| **Author** | Two things share the name. The **filter chip** is the owner filter — `My requests` (default) / `All requests` / `By email…`. The **column** shows who submitted the row, using the username Harness already holds. |
| **`CASES`** | Not filed. Blocked on the layout choice **and** on `PURPOSE`. |

## 2. Open questions closed — 26 August

| Question | Decision | Landed in |
|---|---|---|
| **Two things at once** | Ordered table, first match wins: `fix_retry → failing → to_review → none`. `fix_retry` needs zero cases and `failing` needs ≥1 accepted case, so those two can never collide; `failing` beats `to_review` because a failing case costs the team on every run | QG-141 |
| **Display names** | **No.** Keep the username Harness already holds — the live user menu shows an email, so the profile is probably not there to read | QG-141 · QG-166 |
| **New rows** | Counts update live; rows are held behind a *"3 new requests — show"* bar | QG-152 |
| **Fix & retry** | Opens New request prefilled with the failed prompt. **Never `POST /api/quests/{id}/retry`** — that re-runs the same prompt, and QG-161 showed a bad prompt fails all six retries unchanged | QG-170 |
| **Status vs Outcome** | **Outcome** in the column and the filter. The *awaiting review* header count is dropped — it said the same thing as *need you* | QG-141 · QG-152 |

## 3. The eight issues

| ID | Key | What it delivers |
|---|---|---|
| `OUTCOME` | **QG-141** | The API fields: `key`, `outcome`, `action_needed`, `cases_count` |
| `DETAIL` | **QG-165** | The page a row opens |
| `SWAP` | **QG-166** | The list itself; right-hand detail pane deleted |
| `COUNTS` | **QG-152** | Header counts, live updates, new-row handling |
| `KEYNAV` | **QG-167** | Keyboard and browser navigation. Droppable |
| `SEARCH` | **QG-164** | Date filter and body-text search |
| `PURPOSE` | **QG-168** | Case purpose sentence. Blocks the Cases tab |
| `PREFILL` | **QG-170** | Makes *Fix & retry* actionable. Follow-on, not v1 |
| `CASES` | — | **Not created.** Blocked |

**Sequence:** `OUTCOME → DETAIL → SWAP → KEYNAV`, with `SEARCH` and `PURPOSE` in parallel and `PREFILL` a follow-on.


## OUTCOME — Derive what a request produced

> **QG-141** · Mockup: `03_Mockups/QG-141_OUTCOME_mockup.html`

The Requests list reports the state of the machine, not the result of the work. A request that generated
zero cases sits reading `awaiting_review`, telling a human they are the bottleneck when nothing was
produced. This story adds four fields to the list payload so the page can say what actually happened.

`key` is a short readable reference — today the list shows a UUID fragment nobody can repeat from memory.
Copying it copies the full deep link, e.g. `https://qops-harness.lab.gend.vn/requests/REQ-1042`.

`outcome` and `action_needed` are **computed on read; nothing writes them**. The column, the filter and
the header count must call the same function, or the page will disagree with itself.

**Outcome replaces status everywhere it is shown.** `status` remains the raw stored field and is never
displayed. This is not cosmetic: if the filter still filtered by status, selecting *Awaiting review* would
return the zero-case request — reproducing, in a different control, the defect this story exists to remove.

### Access model — and what "Author" means

**The chip labelled `Author` in the filter bar is the owner filter.** It is the control that today sits
inside the queue panel reading `My requests`, and its options are unchanged: `My requests` (**the
default**), `All requests`, `By email…`. Same control, same three options, same default.

Because it defaults to `My requests`, `action_needed` is scoped to the signed-in user's own requests.

**Do not confuse it with the Author column.** The filter chooses *whose* requests appear; the column shows
*who submitted* each row, using the username Harness already holds.

No UI changes in this story.

### Acceptance — derived `outcome`

| `outcome` | Condition |
|---|---|
| `Queued` | `status = pending` |
| `Running · n of m` | `status = running` |
| `n cases created` | `cases_count ≥ 1` and `status ∈ {awaiting_review, successful}` |
| `No cases produced` | `cases_count = 0` and `status ∈ {awaiting_review, successful, failed}` |
| `Closed` | `status ∈ {rejected, duplicate}`, or archived, or voided |

- [ ] The table is total over all seven status values
- [ ] `outcome` is absent from every write path — no column, no migration, no setter
- [ ] The Outcome filter offers the five derived values above, not the raw status list

### Acceptance — derived `action_needed`

**Evaluated top to bottom. First match wins, and exactly one value is returned.**

| # | `action_needed` | Condition |
|---|---|---|
| 1 | `fix_retry` | mine, `cases_count = 0`, `status ∈ {awaiting_review, failed}` |
| 2 | `failing · n` | mine, `n ≥ 1` accepted cases from this request last ran red |
| 3 | `to_review · n` | mine, `status = awaiting_review`, `cases_count ≥ 1` |
| 4 | `none` | anything else, including every request I did not submit |

**Why this order.** Rows 1 and 2 can never both apply — `fix_retry` requires zero cases, `failing` requires
at least one accepted case. The only real collision is **2 against 3**, and `failing` wins: a failing
accepted case is already costing the team on every run, while cases awaiting review are queued work that
costs nothing until someone gets to them.

- [ ] Two users calling the same endpoint receive different `action_needed` for the same request
- [ ] A request with cases both awaiting review and failing returns `failing · n`, not `to_review · n`
- [ ] The Author filter defaults to `My requests` on first load
- [ ] `key` is a sequential per-project reference in the form `REQ-1042`, unique, stable for the life of a request, and sortable by creation order
- [ ] Copying the key copies the full deep-link URL, not just the reference text

### Parent

QG-169

---

## DETAIL — Request detail page at its own URL

> **QG-165** · Mockup: `03_Mockups/QG-165_DETAIL_mockup.html`

A request can only be read today in a right-hand detail pane that has no URL, so it cannot be bookmarked, reopened,
or pasted into Teams or Jira. This story adds a real page at `/requests/{key}` carrying the three tabs
that already exist in the pane — Info, Execution, History — moved across unchanged.

The deep-link format is `https://qops-harness.lab.gend.vn/requests/REQ-1042`.

**Nothing is removed in this story.** The queue and its right-hand detail pane keep working exactly as they do now;
the new page ships alongside them. That is deliberate: the destination has to exist and be trusted before
`SWAP` deletes the origin.

The Cases tab is **out of scope** — see `CASES`.

**Depends on:** `OUTCOME` — the key must exist first.

### Acceptance

**Opening a request by URL**
- Given a request exists with key `REQ-1042`
- When I go to `/requests/REQ-1042`
- Then the page shows the request key and its prompt in full, untruncated
- And the Info tab is visible and selected

**The tab is part of the link**
- Given I am on `/requests/REQ-1042`
- When I select the Execution tab
- Then the address bar shows `?tab=execution`
- And reloading the page shows the Execution tab still selected

**An unknown key**
- Given no request exists with key `REQ-9999`
- When I go to `/requests/REQ-9999`
- Then the page shows a not-found message naming the key
- And the page shows a link back to the Requests list

**The old queue is untouched**
- Given this story is deployed
- When I open `/requests`
- Then the queue and its right-hand detail pane show exactly as before

**Night theme**
- Given Settings › Appearance is set to Night
- When I open a request detail page
- Then the page shows no drop shadow on any surface
- And the page shows the breadcrumb link in `#579DFF`

### Parent

QG-169

---

## SWAP — Full-width list replaces the queue and right-hand detail pane

> **QG-166** · Mockup: `03_Mockups/QG-166_SWAP_mockup.html`

The narrow queue is replaced by a full-width list of seven columns — Request, Prompt, Outcome, Cases,
Needs you, Author, Age. The right-hand detail pane is **deleted**; `DETAIL` is its replacement, which is
why that story ships first.

The prompt keeps today's raw text, clamped to two lines so row heights stay uniform. No derived title.

**Age measures staleness, not existence.** It shows time since the request's **last state change**, not
since it was created, so a finished request from last week does not read as a problem. It turns red only
when the row also has something in Needs you *and* that has been true for more than **four hours**. The
exact timestamp is on hover.

**Author** shows the username Harness already holds — `nguyenhoangly103`, `hakhoabinh`.

Whole row is the click target. There is **no checkbox and no multi-select** — every request endpoint takes
one id, no delete endpoint exists, and the only `batch` route belongs to the case catalog. The row has no
dead zone.

### ⚠️ Needs you is a label in this story, not a button

`Fix & retry`, `n to review` and `n failing` render as **text only**. Making them actionable is `PREFILL`.

**Do not wire `Fix & retry` to `POST /api/quests/{id}/retry`.** That endpoint re-runs the *same* prompt, and
`fix_retry` means the prompt produced nothing — re-running it unchanged produces nothing again. QG-161 is
the proof: a prompt ending *"Report the Weight number of Total Fad"* failed all six retries.

**Do not start this story until QA have used the `DETAIL` page for real work and confirmed it is enough.**
The day this ships, the right-hand detail pane is gone.

**Depends on:** `OUTCOME` and `DETAIL`.

### Acceptance

*At the 8-scenario cap. Any further criterion means splitting the story, not widening it.*

**A request that produced nothing**
- Given a request finished with zero cases
- When I open the Requests list
- Then its Outcome column shows `No cases produced`
- And the row shows `Fix & retry` in the Needs you column

**Opening a request**
- Given I am on the Requests list
- When I click anywhere on a request row
- Then the browser navigates to that request's detail page
- And the address bar shows the request key

**Coming back**
- Given I have scrolled the list, set a filter, and opened a request
- When I press browser back
- Then the list shows the same filter still applied
- And the list shows my previous scroll position restored

**Needs-me overrides the Author filter**
- Given I am signed in and two of my requests need action
- When I turn on the Needs me chip
- Then the Author filter is overridden and shows as locked
- And the list shows only my requests where `action_needed != none`

**Restoring the previous selection**
- Given the Needs me chip is on and the Author filter is locked
- When I turn the chip off
- Then the Author filter is restored to its previous selection

**Age counts from the last state change**
- Given a request was created five days ago and last changed state one hour ago
- When I open the Requests list
- Then the Age column shows one hour, not five days
- And the row shows Age in the neutral colour

**Age turns red only when someone is blocked**
- Given a request has had a non-empty Needs you value for more than four hours
- When I open the Requests list
- Then the row shows Age in red
- And a finished request with an empty Needs you value shows Age in the neutral colour however old it is

**Night theme**
- Given Settings › Appearance is set to Night
- When I open the Requests list
- Then the page shows no drop shadow on any surface
- And the list shows the request key in `#579DFF` on the `#161A1D` surface

### Parent

QG-169

---

## COUNTS — Live counts and new-row handling in the Requests list header

> **QG-152** · Mockup: `03_Mockups/QG-152_COUNTS_mockup.html`

A compact in-flight summary in the list header, so users can see at a glance what is running or queued and
whether they need to act. This story also owns **how the list behaves when data changes underneath the
user** — the same rule applied to rows as to numbers.

The header strip reads:

```
24 · 2 need you · 1 running · 0 queued
```

Total in the current filter, then how many need the signed-in user, then the in-flight machine states.

**There is deliberately no "N awaiting review" count.** *Awaiting review* and *need you* are the same fact
stated in two vocabularies, and showing both is the confusion `OUTCOME` exists to remove. **Need you** is
emphasised; running and queued are neutral. Idle state reads *"No active jobs."*

**Counts update live. Rows do not.** New requests are never inserted silently — they are held behind a
*"3 new requests — show"* bar until the user clicks it. Rows moving under the cursor mid-triage causes
mis-clicks and loses the reader's place, and the count already says something arrived.

**Depends on:** `OUTCOME` for `action_needed` and the Outcome vocabulary, and `SWAP` for the header.

### Acceptance

**Reading the header**
- Given two of my requests need action and one is running
- When I open the Requests list
- Then the header shows "need you" emphasised above the running and queued counts
- And the header shows a total that matches the number of rows in the list

**A count is a filter**
- Given the header shows a running count of three
- When I click that count
- Then the list shows only requests whose Outcome is Running
- And the header shows the matching Outcome filter now active

**Counts follow the Author filter**
- Given the Author filter is set to `My requests`
- When another user submits a request
- Then the header shows counts unchanged

**New rows are held, not inserted**
- Given I am scrolled halfway down the Requests list
- When three new requests arrive
- Then the list shows a "3 new requests — show" bar at the top
- And the list shows my current rows in the same position, unmoved

**Releasing the held rows**
- Given the "3 new requests — show" bar is displayed
- When I click it
- Then the list shows the three new requests in place
- And the bar is no longer visible

**Nothing in flight**
- Given no request is running or queued and none needs me
- When I open the Requests list
- Then the header shows "No active jobs."

### Parent

QG-169

---

## KEYNAV — Keyboard and browser navigation on the Requests list

> **QG-167** · Mockup: `03_Mockups/QG-167_KEYNAV_mockup.html`

QA work the list as a backlog, one request after another. Reaching for the mouse for every row is the
difference between a tolerable triage pass and an avoided one. This story makes the list keyboard-driven
and makes it behave like a real web page.

Nothing breaks without this story — it is the last one in the sequence and can be dropped if time runs out.

**Depends on:** `SWAP`.

### Acceptance

**Moving through the list**
- Given I am on the Requests list and no field has focus
- When I press the down arrow twice
- Then the second row shows a visible focus outline
- And the focused row shows the same highlight as a hovered row

**Opening the focused row**
- Given a row has keyboard focus
- When I press Enter
- Then the browser navigates to that request's detail page

**Leaving the detail page**
- Given I opened a request from the list
- When I press Escape
- Then the Requests list is shown with its filters and scroll position preserved

**Opening in a new tab**
- Given I am on the Requests list
- When I middle-click a request row
- Then the request detail page opens in a new browser tab
- And the list shows unchanged in the original tab

### Parent

QG-169

---

## SEARCH — Date filter and body-text search

> **QG-164** · Mockup: `03_Mockups/QG-164_SEARCH_mockup.html`

Two controls that both serve the same job — **finding** a request, which is a different job from knowing
what one produced.

**Created between** is a collapsible date-range filter that combines with the other filters using AND.

**Search** matches request body text as well as the request key, debounced, without a full-page refresh.
Placeholder: `Search request text or REQ ID…`.

**Depends on:** `OUTCOME` for the key. Nothing else, so it can run any time after it.

### Acceptance

**Filtering by a date range**
- Given the list holds requests created across several weeks
- When I set Created between to cover only last week
- Then the list shows only requests created inside that range
- And the list shows the date filter combined with any Author or Outcome filter already applied

**Searching request text**
- Given a request whose body contains the words `Total Risk table`
- When I type `Total Risk` into the search box
- Then the list shows that request
- And the list shows the result without a full-page reload

**Searching by request key**
- Given a request exists with key `REQ-1042`
- When I type `REQ-1042` into the search box
- Then the list shows only that request

**Clearing everything at once**
- Given a date range, an Author filter and a search term are all active
- When I click Clear
- Then the list shows every request again
- And the list shows all filter controls reset, including the date range

### Parent

QG-169

---

## PURPOSE — One-line purpose for every generated case

> **QG-168** · Mockup: `03_Mockups/QG-168_PURPOSE_mockup.html`

Case names in the live catalog are **inconsistent**, and that is what this field has to survive.
`Test cases › All cases` holds both:

- `Application loads without redirect loop and displays main fund navigation and Overview tab when
  navigating to workbench-app.lab.gend.vn` — 135 characters, and already a full statement of what is
  verified
- `Direct test` — says nothing at all

So the second line has to **earn its place against the name it sits under**: carry the whole meaning where
the name is useless, add something new where the name is already good. The first draft allowed 120
characters — nearly the length of that first name, and long enough to simply restate it. The budget is
now **80**.

Unlike the derived `outcome` field, this sentence is **produced once when the case is built and stored
with the case**. Regenerating prose on every list render would be slow and non-deterministic.

Recommended source: `crew_phase_a_build` already holds the intent and the steps in context, so emitting
one sentence there costs no second model call. Deriving it mechanically from the spec slug is the cheaper
fallback if that proves unreliable.

Not a screen of its own — the field appears wherever a case is listed. Today that is `Test cases › All
cases` and the **Linked test cases** block on a request; the case-review screen it was written for does
not exist yet. This story blocks the Cases tab and nothing else. It can run in parallel with `DETAIL` and
`SWAP`.

### The sentence against the name

| The case name | What the purpose sentence must do |
|---|---|
| Already states what is verified | Add what the name does not say — the intent, not the steps. **At most half its words may appear in the name** |
| States nothing (`Direct test`) | Carry the whole meaning alone — state what the case verifies without relying on the name |

### Acceptance

- [ ] Every case created by `crew_phase_a_build` carries a non-empty purpose sentence, and two cases
      generated from the same request are distinguishable by theirs
- [ ] The sentence is one line, has no line breaks, and is **at most 80 characters**
- [ ] The sentence satisfies the table above for the case's own name
- [ ] The sentence is stored with the case and is not recomputed on read
- [ ] Cases created before this story either render without an empty gap, or are backfilled

### Parent

QG-169

---

## PREFILL — Fix & retry opens New request with the failed prompt

> **QG-170**

Makes the `Fix & retry` label in the Needs you column actionable. In `SWAP` it is text only.

A request marked `fix_retry` produced **zero cases**, which means the prompt itself is wrong. Clicking the
label opens **New request, prefilled with the failed prompt**, ready to edit — one creation path instead
of two.

**This is not the retry endpoint.** `POST /api/quests/{id}/retry` re-runs the *same* prompt, which for
`fix_retry` is guaranteed to fail again. QG-161 is the evidence: a prompt ending *"Report the Weight number
of Total Fad"* failed `build_steps_task` guardrail validation on all six retries, because the generated
step schema `{title, navigate, checks[]}` has no field for returning a value. Deleting that one line made
the identical prompt build four correct steps. The existing `/retry` endpoint stays as it is, for
genuinely transient failures — it is simply not what this label means.

Small — the New request dialog already exists; this passes it an initial value and a back-reference.

**Depends on:** `SWAP` for the label, `OUTCOME` for `action_needed = fix_retry`.

### Acceptance

**Opening the prefilled form**
- Given a request in my list shows `Fix & retry`
- When I click that label
- Then the New request form opens with the failed request's prompt already in the input
- And the form shows the prompt as editable text, not read-only

**The original is referenced**
- Given the New request form was opened from `REQ-1040`
- When I read the form
- Then the form shows a link back to `REQ-1040`

**Submitting makes a new request**
- Given I have edited the prefilled prompt
- When I submit the form
- Then a new request is created with its own key
- And the original request still shows `Fix & retry`, unchanged

**Nothing else opens it prefilled**
- Given I click New request from the page header
- When the form opens
- Then the form shows an empty prompt input

### Parent

QG-169

---

## CASES — Cases tab on the request detail page

🔴 **Blocked. Not created in Jira, by decision.**

The Cases tab is where a batch of generated cases is reviewed and accepted. It is the highest-value part
of the detail page — but three candidate layouts are on the table, none has been chosen, and the data all
three assume does not exist yet. Writing acceptance criteria now would ticket an undecided design.

This story hangs off `DETAIL`, not `SWAP`. It is **not on the critical path** and must not hold up the
list redesign.

### Blocked on

- Choosing one of the three case-review layouts — grouped list, card board, or expandable sheet.
  They are drawn in `03_Mockups/Harness_Request_CaseFirst_Three_Designs.html`
- `PURPOSE` shipping, or all three layouts render an empty second line on every row
- Confirming that a case accepted here disappears immediately from any other view showing the same case

### Parent

QG-169

---

## Evidence

| Key | Claim | Source |
|---|---|---|
| **E1** | Seven status values: `pending`, `running`, `awaiting_review`, `successful`, `failed`, `rejected`, `duplicate` | Live *Filter by status* dropdown, `qops-harness.lab.gend.vn/requests`, 20 Aug 2026 |
| **E2** | A zero-case request reads `awaiting_review`, not failed | `BUG-3` / `QG-161`; request `#732e3daa` |
| **E3** | No readable key exists — the list shows a UUID fragment such as `#1ad3fee0-31d` | Live queue card, 20 Aug 2026 |
| **E4** | Bulk actions are impossible: every request endpoint takes one id, no delete endpoint exists, and the only `batch` route belongs to the case catalog | `GET /openapi.json`, 141 routes, 20 Aug 2026 |
| **E5** | Owner filter already ships and **defaults to `My requests`** | Live *Filter by owner* dropdown, 20 Aug 2026 |
| **E6** | Detail-pane selection cannot be cleared today | `BUG-2`, `00_Active/Open_Items.md` |
| **E7** | Gherkin parser contract — ≥2 keyword lines; `Then` → `check`; `And` reaches `check` only via *verify / check / confirm / assert / visible / shows* | `Harness/QOps_Harness/js/nl-flow.js` line 85, `parseGivenWhenThen()` |
| **E8** | Feature values truncate mid-word at ~47 characters, so a Feature filter is out of scope | `application-loads-without-redirect-loop-and-disp`, live catalog |
| **E9** | Nothing generates a case purpose sentence; case names exist, a one-line purpose does not | Live catalog, 20 Aug 2026 |
| **E10** | A prompt asking to *report* a value fails `build_steps_task` on all six retries — the step schema has no field for returning a value | `QG-161`, request `#732e3daa` |
