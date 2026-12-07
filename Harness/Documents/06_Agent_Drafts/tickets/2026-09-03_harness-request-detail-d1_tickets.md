# Request Detail page — D1 case-first · ticket drafts

**Owner:** BA · **Date:** 3 September 2026 · **Workstream:** `harness-ux` · **Project:** QG
**Status:** **filed 3 September 2026** as QG-171 with six child stories, all assigned to Bình Hà Khoa.
**Plan:** `../plans/2026-09-03_harness-request-detail-d1_plan.md`

> **Filed 3 September 2026.** Epic **QG-171**, six child stories **QG-172** to **QG-177**, all assigned
> to Bình Hà Khoa and labelled `harness` · `request-detail` · `case-first`. This file is the source text;
> Jira is the record.
>
> **Revised 4 September.** All six descriptions updated against the shipped QG-141, QG-164 and QG-165 —
> `work_outcome` named in QG-173, the bucket column added to QG-175, example keys corrected to the live
> `REQ-###` format. **QG-179 · CRITERIA** filed as a seventh story. Bug **QG-178** raised under QG-169.
>
> **Keep-the-tab pass, 4 September.** The PO asked for an explicit guarantee that the Cases tab is never
> removed. It is now stated in the epic Scope and in all seven stories, each with the consequence specific
> to that story. **Jira carries the authoritative text; only QG-172's is reproduced in full below.** What
> Jira has that this file does not:
>
> | Ticket | Added |
> |---|---|
> | QG-171 | Scope bullet: the Cases tab is permanent · and: the only thing retired is the `Linked test cases` block, not a tab |
> | QG-173 | Body: the strip sits above the tab bar, not in place of it · scenario **The strip does not displace the tabs** |
> | QG-174 | Body: the list is the content of the tab, not a replacement · scenario **Collapsing every group leaves the tab intact** |
> | QG-175 | Body: the Cases tab never disappears · checkbox: the tab is present and selected in all seven status rows |
> | QG-176 | Body: coming back lands on the Cases tab · *Coming back* scenario now asserts the tab is selected |
> | QG-177 | Body: contract 5 retires a block on Info, not a tab · scenario renamed **The old block is gone, the tab is not** |
> | QG-179 | Body: the bar sits below the tab bar, never above it · scenario **The tabs stay above the bar** |

---

## QG-171 — Harness Request Detail as Built (Epic)

## Goal

Make the **cases** a request produced the subject of its detail page. Today a request is read in a
right-hand pane with three tabs, and the cases it generated appear as a short *Linked test cases* block
below the request attributes. This epic inverts that: `/requests/{key}` opens on a grouped, readable
manifest of every case the request delivered, and the request itself collapses to a header strip. Success
is a QA reader judging a batch — what came out, and is it right — without opening a single case. **No-go
= the reader still has to open each case to find out what it checks.**

## Scope

* Cases becomes the default view of the request detail page; Info, Execution and History remain as tabs
* Read-only. No accept, no reject, no merge, and no duplicate verdicts — those are a separate epic
* The list groups by `category`, and degrades to one `Unclassified` group until classification runs
* The one-line purpose from QG-168 renders when present and is omitted when absent
* The Requests list and this page must agree on one case count, one Outcome string, and one route

## Sequence

QG-141 (OUTCOME) → QG-165 (DETAIL) → QG-172 → QG-173 → QG-174 → QG-175, then QG-176 and QG-177. QG-166 (SWAP) runs alongside.

## Assignee

Bình Hà Khoa

---

## QG-172 · CASEFIRST — Cases is the default view of a request

QG-165 ships `/requests/{key}` carrying Info, Execution and History, and says in as many words that the
Cases tab is out of scope. This story fills that slot and then goes one step further: **Cases is not just
a fourth tab, it is the tab the page opens on.** The request stops being the subject of its own page.

**The Cases tab is permanent.** It is added to the tab bar and stays there — first of four, always visible,
always selectable, whichever tab is currently active. Making it the landing view does **not** dissolve it into
the page or hide it from the bar: a reader on Execution must be able to see Cases and click straight back to it.
Nothing in this epic removes it.

Info, Execution and History keep their content, their order and their behaviour — nothing moves between
them. The `?tab=` parameter QG-165 introduced gains one more value, `cases`, and that is the value used
when the URL names no tab at all. A reader who has bookmarked `?tab=info` keeps landing on Info.

**Depends on:** QG-165 (DETAIL) — **shipped 3 September**, PR #82. The live page carries Info, Execution and
History and **no Cases tab**, so this story adds one rather than changing one.

Mockup: `Harness/Documents/03_Mockups/QG-172_CASEFIRST_mockup.html`

### Acceptance

**Landing on Cases**

* Given a request exists with key `REQ-201` and it produced 15 cases
* When I go to `/requests/REQ-201`
* Then the Cases view is selected
* And the address bar shows `?tab=cases`

**A named tab still wins**

* Given I am on `/requests/REQ-201`
* When I select the Execution tab
* Then the address bar shows `?tab=execution`
* And reloading the page shows the Execution tab still selected

**The Cases tab stays in the bar**

* Given I am on `/requests/REQ-201` with the Execution tab selected
* When I look at the tab bar
* Then the Cases tab is visible and not selected
* And selecting it shows the Cases view again

**The other three tabs are unchanged**

* Given this story is deployed
* When I select the Info tab on `/requests/REQ-201`
* Then the Info tab shows the same nine sections it showed before this story
* And the tab order visible on the page is Cases, Info, Execution, History

**A request that produced nothing**

* Given request `REQ-202` produced no cases
* When I go to `/requests/REQ-202`
* Then the Cases view is selected and shows its empty state
* And the Info tab is visible and not selected

### Parent

QG-171

---

## QG-173 · STRIP — The request collapses to a header strip

The request becomes a strip above the cases rather than a page of its own: **key, prompt on one line,
derived Outcome, author, age, and the counts**. *View prompt* expands the full text; nothing else about
the request appears here, because Info still holds all nine of its sections.

The derived Outcome is **`work_outcome`**, shipped by QG-141 and computed on read as a **finished string** —
`13 cases created`. The strip **prints it verbatim**. It does not compose the sentence from `cases_count`, and it
does not re-derive what the Requests list already derived, so the two pages cannot drift. `status` stays the raw
stored field and is never displayed. Pluralisation of that string is QG-178's problem, not this story's.

The counts are derived from the cases the request produced and from nothing else — **cases produced**,
**passed**, **failed**, **never run**, and **categories covered**. The mockup's *need a decision* and
*ready to create* counts are deliberately not built: no proposed or accepted state exists on a Harness
case to count.

Every case from one request inherits the same `feature` and the same `labels[]`. The strip states that
inherited set **once**, and no case row repeats it. Repeating identical tags fifteen times adds noise
without adding information.

**Depends on:** QG-141 (OUTCOME) — **shipped 3 September**, PR #81; supplies `cases_count`, `work_outcome`
and `key_url` · QG-172 (CASEFIRST).

Mockup: `Harness/Documents/03_Mockups/QG-173_STRIP_mockup.html`

### Acceptance

**The counts describe the list below them**

* Given request `REQ-201` produced 15 cases, of which 9 passed, 3 failed and 3 have never run
* When I open the Cases view
* Then the strip shows 15 cases produced, 9 passed, 3 failed and 3 never run
* And the counts shown equal the number of rows in the list below

**Outcome is printed, not composed**

* Given the API returns `work_outcome` of `13 cases created` for request `REQ-201`
* When I open `REQ-201`
* Then the strip shows that string exactly as returned
* And the Requests list shows the same string in its Outcome column

**The prompt stays out of the way**

* Given a request whose prompt runs to forty lines
* When I open the Cases view
* Then the strip shows the prompt truncated to a single line
* And selecting View prompt shows the prompt in full, untruncated

**Inherited labels are stated once**

* Given all 15 cases carry feature `risk/dashboard` and labels `fund:public` and `env:lab`
* When I open the Cases view
* Then the strip shows that feature and those labels once
* And no case row in the list shows them again

### Parent

QG-171

---

## QG-174 · MANIFEST — The grouped case list

The cases occupy the page as one continuous list, **grouped by `category`**, read top to bottom like a
manifest of what the request delivered. A group header carries the category name and the number of cases
in it.

A row carries five things in this order: the case index, a status dot for its **last run**, the **case
name in full**, the one-line purpose from QG-168, and the case's own `category` tag. The name is never
truncated and never abbreviated — a 135-character name wraps to a second line rather than losing its
end, because the end of a Harness case name is usually the part that identifies it. `feature` and
`labels[]` do not appear on rows; QG-173 puts them in the strip.

Groups are ordered by size, largest first, with `unclassified` always last. Rows inside a group keep
catalog order.

**A group header collapses.** A QA reader working a batch usually cares about one category at a time, so
a header can be collapsed to hide its rows and leave only its name and count — which brings the groups
that do matter together on one screen. All groups open expanded, and a collapsed group is **remembered
per user**, keyed on the signed-in email, the way the request Info panel already remembers its field
choices. Collapsing changes what is displayed and nothing else: the counts in the strip keep describing
every case the request produced, collapsed or not.

**Depends on:** QG-172 (CASEFIRST) · QG-168 (PURPOSE), soft — see QG-175.

Mockup: `Harness/Documents/03_Mockups/QG-174_MANIFEST_mockup.html`

### Acceptance

**Grouped by category**

* Given request `REQ-201` produced 5 positive, 4 negative, 3 boundary, 2 security and 1 edge case
* When I open the Cases view
* Then the list shows five group headers, ordered positive, negative, boundary, security, edge
* And each group header shows its own case count

**A long name keeps its end**

* Given a case named `Application loads without redirect loop and displays main fund navigation and Overview tab when navigating to workbench-app.lab.gend.vn`
* When I open the Cases view
* Then the row shows the whole name across two lines
* And no ellipsis is visible in the name

**The purpose sits under the name**

* Given a case carries the purpose `Catches the redirect loop that leaves a signed-in user stranded`
* When I open the Cases view
* Then the row shows that sentence directly under the case name
* And the sentence shows in a lighter weight than the name

**The dot reports the last run**

* Given one case passed its last run, one failed, and one has never run
* When I open the Cases view
* Then the three rows show a passed, a failed and a never-run status dot
* And hovering a dot shows the date of that run

**Collapsing a group**

* Given the Cases view shows five groups and all of them are expanded
* When I collapse the negative group
* Then the negative group header shows its name and its count with no rows beneath it
* And the other four groups show their rows unchanged

**A collapsed group is remembered**

* Given I collapsed the positive and the negative groups on `REQ-201`
* When I open another request and then return to `REQ-201`
* Then the positive and negative groups show as collapsed
* And every other group shows as expanded

**Night has no shadow**

* Given Settings › Appearance is set to Night
* When I open the Cases view
* Then no group header and no row shows a drop shadow
* And switching Appearance back to Day shows the view correct in that theme too

### Parent

QG-171

---

## QG-175 · GAPS — Unclassified cases, missing purpose, and requests with nothing to show

The page must be honest on the day it ships, when **`category` is `default` on all 333 catalog cases**
and **nothing generates the purpose sentence yet**. Neither is a reason to hold the layout, and neither
may be faked with placeholder text.

Where the mockup shows five groups, a request whose cases are all `default` shows **one group, named
`Unclassified`**, carrying every case. A case with no purpose shows its name and tag with the purpose
line simply absent — no empty row, no *"no description"*. As classification and QG-168 land, groups and
sentences appear on their own with no further change to this page.

The view must also say something sensible for a request that has not finished, or that never produced a
case. That is a rule over the whole status enum, so it is a table.

**Depends on:** QG-174 (MANIFEST) · QG-141 (OUTCOME) for `work_outcome_bucket`.

Mockup: `Harness/Documents/03_Mockups/QG-175_GAPS_mockup.html`

### Acceptance — what the Cases view shows, by request status

| `status` | `work_outcome_bucket` | Cases view shows |
|---|---|---|
| `pending` | `queued` | *Queued — no cases yet*, and a link to the Execution tab |
| `running` | `running` | The cases produced so far, above a *still running* note naming the current step |
| `awaiting_review` | `cases_created`, or `no_cases` at 0 | The full list, exactly as for a finished request |
| `successful` | `cases_created`, or `no_cases` at 0 | The full list |
| `failed` | `no_cases`, or `cases_created` if some landed first | The cases produced before the failure, above the failure reason and a link to Execution |
| `rejected` | `closed` | *This request was closed* and the case count as it stood |
| `duplicate` | `closed` | *This request was closed as a duplicate* and a link to the request it duplicates |

- [ ] The table is total over all seven status values
- [ ] Every `work_outcome_bucket` value returned by the API appears in the middle column

**Observed on lab, 3 September 2026:** `awaiting_review` at `cases_count` 1 and 13, and `successful` at 10, all
bucket to `cases_created`. The other four status values had no live example in the first sixty rows, so **their
bucket mapping is specified here, not measured** — confirm before closing.

### Acceptance — the two data gaps

**Every case is unclassified**

* Given every case a request produced carries `category` of `default`
* When I open the Cases view
* Then the list shows one group header named `Unclassified`
* And that group shows every case the request produced

**No purpose has been generated**

* Given a case has no purpose sentence
* When I open the Cases view
* Then the row shows the case name and its category tag
* And no empty line and no placeholder text is visible where the purpose would sit

### Parent

QG-171

---

## QG-176 · OPENCASE — A case row opens the case

The row is the way out of the request and into the catalog. Selecting one opens **that case at its own
address**, carrying the request key so the reader can come back to the batch they were reading.

The link is keyed on **`case_id`** — the catalog's unique identity since 3 August. It is not keyed on the
row index the page displays, and not on the case name, both of which change. Nothing about the case is
editable from the request; this page reads.

**Depends on:** QG-174 (MANIFEST).

Mockup: `Harness/Documents/03_Mockups/QG-176_OPENCASE_mockup.html`

### Acceptance

**Opening a case**

* Given the Cases view shows a case whose `case_id` is `risk-model-dashboard-total-risk-461dc2`
* When I select that row
* Then the case opens at its own address in Test cases
* And the case name shown there matches the name shown on the row

**Coming back**

* Given I opened a case from `REQ-201` and scrolled to the security group
* When I use browser Back
* Then the Cases view for `REQ-201` shows again
* And the security group is visible at the same scroll position

**A case that no longer exists**

* Given a case was deleted from the catalog after the request produced it
* When I open the Cases view for that request
* Then the row shows the case name with a *removed from catalog* note
* And selecting the row does not navigate anywhere

### Parent

QG-171

---

## QG-177 · ROUNDTRIP — One count, one route, one way back

The Requests list and this page describe the same thing and must not disagree. **One number**: the
list's `Cases` column and the strip's *cases produced* are the same `cases_count` from QG-141, not two
counts computed separately. **One route**: a row on the list opens `/requests/{key}` on the Cases view.
**One way back**: browser Back returns to the list as it was left.

This story also retires the old surface. When QG-166 deletes the right-hand detail pane, the **Linked
test cases** block goes with it. This view is its replacement, and no second, differently-shaped list of
a request's cases survives anywhere in Harness.

**Depends on:** QG-141 (OUTCOME) · QG-165 (DETAIL) · QG-166 (SWAP) · QG-172 (CASEFIRST).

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
* Then the Cases view for `REQ-201` is selected

**Back keeps the list as I left it**

* Given I filtered the Requests list to `Needs me`, searched `risk`, and scrolled to row 40
* When I open a request and then use browser Back
* Then the list shows the `Needs me` filter and the `risk` search still applied
* And row 40 is visible at the same scroll position

**The old block is gone**

* Given QG-166 and this story are both deployed
* When I open a request anywhere in Harness
* Then no `Linked test cases` block is visible on any screen
* And the Cases view is the only place a request's cases are listed

### Parent

QG-171

---

## QG-179 · CRITERIA — The request's acceptance criteria, above the manifest

> Drafted 3 September after the shipped detail page turned out to carry an *Acceptance criteria* section this epic
> never accounted for. **Filed 4 September** as the seventh story. It is element 13 of the as-built document.

The request's own acceptance criteria sit in a bar **between the tabs and the first group**, collapsed by default,
expanding in place above the manifest. The cases below are supposed to satisfy them, and judging a batch means
comparing the two — which today costs a tab switch and a scroll past five other sections.

This **surfaces** the `Acceptance criteria` section QG-165 shipped on the Info tab. It does not move it: Info keeps
its copy, and the two render the same content from the same field. Collapsed is the default because the criteria are
context for the list, not the subject of the page — the same reasoning that put the prompt on one line in QG-173.

The bar is **read-only**, like everything else in this epic. No editing, no re-generating, no linking out to the
Knowledge acceptance-criteria explorer in v1.

**Depends on:** QG-172 (CASEFIRST) for the view · QG-165 (DETAIL), shipped, for the field.

Mockup: `Harness/Documents/03_Mockups/Harness_Request_Detail_As_Built.html` — element 13.

### Acceptance

**Collapsed by default**

* Given request `REQ-201` carries four acceptance criteria
* When I open the Cases view
* Then the bar shows the words Acceptance criteria and the count four
* And no criterion text is visible until I expand it

**Expanding pushes the groups down, it does not cover them**

* Given the acceptance criteria bar is collapsed
* When I expand it
* Then all four criteria show in full above the first group header
* And the first group header is still visible below them

**A request with no acceptance criteria**

* Given a request carries no acceptance criteria
* When I open the Cases view
* Then no acceptance criteria bar is visible
* And the first group header sits directly under the tabs

**Info keeps its copy**

* Given I have expanded the bar on the Cases view
* When I select the Info tab
* Then the Acceptance criteria section shows there unchanged
* And it shows the same four criteria

### Parent

QG-171

---

## Open questions for the BA and PO

1. ~~New epic or QG-169?~~ **Closed** — filed as new epic QG-171 on 3 September.
2. **Does the dev branch already carry a Cases tab?** If so, QG-172 becomes a change rather than an addition.
3. **QG-175's `duplicate` row** assumes a request records which request it duplicates. Confirm that field
   exists before filing, or the row becomes *closed as a duplicate* with no link.
4. **QG-176's *removed from catalog* case** — confirm a request keeps its case references after a case is
   deleted. If the reference is hard-deleted, that scenario is unbuildable and comes out.

## Evidence

Measurements, live-system probes and Jira reads supporting these drafts are in the plan file's
`## Evidence` section — `../plans/2026-09-03_harness-request-detail-d1_plan.md`.
