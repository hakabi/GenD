# Plan — Requests list page: the user-story set

**Context pack:** `harness-ux` (QOps Harness improvement · Jira **QG** · Epic **QG-138**)
**Slug:** `harness-requests-list-stories` · **Date:** 21 August 2026 · **Author:** BA agent (planning)
**Status:** 🟡 Draft for BA review. Per **D9**, nothing here goes to Jira or Confluence.
**Next in chain:** `tickets/2026-08-21_harness-requests-list-stories_tickets.md` (a separate agent drafts from this file).

**Primary source:** `Harness/Documents/03_Mockups/Harness_Request_List_Anatomy_Workshop.html` — read in full.
**Companions (context only, not in scope):** `Harness_Request_Navigation_Mockup.html` · `Harness_Request_CaseFirst_Three_Designs.html`.
**Jira evidence:** supplied by the parent session, queried live against `gendvn.atlassian.net` on 21 Aug 2026. I had no Jira tools in this session and did not attempt any.

---

## 1. Problem

The Requests list is the first screen QA and the QA lead open each morning, and it cannot answer either of the two
questions they open it with — *is anything waiting on me?* and *what came out of the thing I submitted?* It is
also the **only screen in Harness that has not been modernised** (verified live 18 Aug: "stacked chrome bands,
native `<select>` dropdowns, hash IDs, identically-truncated titles"). The row is keyed by a UUID fragment nobody
can repeat in standup; the only description is a raw prompt that opens with the same boilerplate on every row; and
the list reports **the state of the machine, not the result of the work** — a request that produced zero test cases
sits in the queue reading `AWAITING_REVIEW`, telling a human they are the bottleneck when in fact the generation
failed. That specific lie was observed live on request `#3ae938b9-e89`, waiting 3h 38m with two FAILED phase-A
tasks behind it, and it is the same class of defect **QG-151** was raised to fix.

The redesign in the hand-out is right about the shape of the answer — outcome, case count and the action needed
promoted to columns, the preview pane traded for the width to carry them. But four of its seven columns have **no
data behind them in the list payload**, and the hand-out's own data table says so. So this is not a week of
front-end work, and it is not one ticket. It is a set of vertical slices, most of which are **backend-first**, and
at least two of which turn out on inspection to be *"the field already exists and nothing reaches the screen"*
rather than *"there is no capability"*.

---

## 2. What already exists

Three of the sixteen elements are further along than the hand-out assumes, and one of those is the single most
expensive assumption in the document. **Do not let a ticket be written that says "build Outcome" or "build the
Cases count" until the two ⚠️ rows below have been checked against the live system.**

### 2.1 ⚠️ Stop and check these three first

| # | Finding | Evidence | Why it matters |
|---|---|---|---|
| **A** | **A request `outcome` field and an `outcome_summary` field already exist in the request data model**, and are already selectable in the request Info panel's *Customize fields* popover (both default **off**) | `Harness/QOps_Harness/js/request-workbench-core.js` lines 23–24, 121–124 — `{ id: "outcome", label: "Outcome", defaultOn: false }`, `{ id: "outcome_summary", … }`. The file header states it is *"Kept in sync with `qops_harness/web/request_display_fields.py`"*, i.e. a matching backend module exists. `buildHistoryEntries()` (line 188, 263) already branches on `outcome === "failed"` | Element 12 is marked **"Not built — derived"** in the hand-out. It may instead be *built, stored, unpopulated and hidden*. If `outcome` is a **stored** field, then adopting it as-is walks straight into the drift the hand-out warns about. The story must be written as *"derive it correctly and surface it"*, not *"invent it"* |
| **B** | **A per-request case count already exists in the list-rendering path and in the detail** — the queue card renders `children_total` as `N case(s)`, and the workbench header counts `req.linkedCases` | `QOps_Harness/index.html` line 696 `const caseCount = p.children_total \|\| 1;` and line 724 renders it on the queue card · `js/request-workbench.js` line 393 `Array.isArray(req.linkedCases) ? req.linkedCases.length : 0`. Handoff §7 root-causes the live **"TEST CASES counter shows 0"** bug to `requests-page.js` calling `setQueueParents(parents)` without counts, zeroing `_caseRunCounts` | Element 13 is **"exists but no data reaches it"**, not "no capability". Part of this story is a **bug fix**, not a build. QG-140 (Done, *"Clicking 'Linked test case' doesn't work"*) confirms the request→cases link is real |
| **C** | **A per-user field-preference mechanism already exists for request fields, keyed on the logged-in user's email** — `qops.request.infoFields.<email>` in `localStorage`, with the email read from a `#auth-user-email` element in the DOM | `request-workbench-core.js` lines 13, 42–47, 57–86 (`prefsUserKey()` returns the lowercased email, falling back to `"local"`) | Two consequences. (1) Element 3 "Configure columns / scope per user" has a working precedent to copy, and the platform separately shipped a **column registry + prefs + Configure columns popover on All cases** (`48335c5`, 6 Aug). (2) **The logged-in user's email is already on the page** — the settled decision that *email is the identity key* is directly implementable, with no new identity plumbing |

### 2.2 Already shipped in the product

| Element | What exists | Evidence |
|---|---|---|
| **7 · Author filter** | *Filter by owner* — `My requests` (**default**) / `All requests` / `By email…` | Live check 20 Aug (hand-out + `harness-quests-api` memory note); mirrored in `QOps_Harness/index.html` lines 77–90 |
| **6 · Status filter** | 7 values: Successful · Running · Awaiting review · Pending · Rejected · Duplicate · Failed, plus *All statuses* | Live check 20 Aug. **The control exists; only its meaning is in question** |
| **15 · Author column** | `submitted_by` is on the request object and is displayed. It is an **email** — the username shown is the local part | `QOps_Harness/index.html` line 698 `submittedBy.split("@")[0]` |
| **16 · Age (created)** | `submitted_at`, `started_at`, `completed_at` all exist as request fields | `request-workbench-core.js` lines 25–28 |
| **12 · "Running · 2 of 5"** | `children_total` / `children_complete` already exist and already render as `"Run in progress — N / M cases"` in History | `request-workbench-core.js` lines 133–138, 244–253 |
| **3 · Column/field config** | *Customize fields* popover exists **on the request Info panel** (not the list) with 16 toggles; *Configure columns* + a column registry shipped on **All cases** | `js/request-workbench.js` line 310 · release log 6 Aug `48335c5` |
| **9 · Refresh** | A manual **Refresh** button and a **Show 5 / 20 / 100** limit already sit above the queue | `QOps_Harness/index.html` lines 41–48 |
| — · Filter responsiveness | Filters apply without a full page reload — **QG-153 is DEVELOPMENT COMPLETE**, and the 4 Aug release notes cite QG-153 for *"honor Show queue-limit select without page reload"* and *"lock queue-limit-select refetch"* | Verified Jira 21 Aug · release log 4 Aug `76481a3` |
| — · Sticky table headers | **QG-158 Done** — *"Dashboards Feature & label — headers kept when scrolling"* | Verified Jira 21 Aug. Precedent to reuse, not to re-specify |
| **8 · Feature at submit** | **QG-157 Done** — a required-field alert on the **Feature dropdown in the New test request popup**. Feature is therefore **author-chosen at submission and mandatory** | Verified Jira 21 Aug. **This settles element 8's "where does the value come from" question by shipped behaviour** — it is not open |
| — · Debounced search | `fix(web-ui): debounce Cases free-text search` shipped 3 Aug for the Cases list | Release log `603ecde` — the pattern for QG-141 L3 exists |
| — · Denormalisation for fast lists | `feat(platform): denormalize effective session paths for fast case lists` | Release log 5 Aug `2148711` — the precedent a dev will want for putting counts on the list row |

### 2.3 Already ticketed, not built

| Element | Ticket | What the ticket already says |
|---|---|---|
| **10 · Readable request key** | **QG-141 L1** | Friendly `REQ-####` per row instead of the raw UUID; copy button copies the full deep link `https://qops-harness.lab.gend.vn/requests/REQ-1042`. **Treat this as ticketed-not-built, not as a new proposal** |
| — · Search (absent from the hand-out) | **QG-141 L3** | Richer search over request body text and REQ ID, debounced, no full-page refresh |
| — · Date range (absent from the hand-out) | **QG-141 L2** | Collapsible *Created between* filter, ANDed with other filters |
| **2 · Header count** | **QG-152** | A queue-header strip *"N running · N queued · N awaiting review"*, each count clickable to apply the matching status filter, respecting the active creator filter, updating live |
| **12/6 · Waiting states** | **QG-150** | Distinguishes *needs-a-person* (Awaiting review) from *needs-a-worker* (Pending); state-aware empty states |
| **12 · Status drift** | **QG-151** | Live proof the drift already happens: a retried request shows a RUNNING header over a stale FAILED step |
| — · Row deselect | **QG-156** | No way to deselect a row and return to no-selection — confirms the queue is **single-select**, which supports cutting the checkbox column |
| — · Feedback dump | **QG-139** | Contains, unhomed: prompt-content search · filter by assignee (*"by username or email"*) · *"the page refresh rate is too fast, making it visually jarring"* |

### 2.4 Confirmed impossible

**Bulk actions are API-blocked.** Every quest endpoint takes one id — `POST /api/quests/{id}/retry`, `/archive`,
`/void`; there is **no `DELETE /api/quests/{id}` at all**. The only collection-level quest operation is
`POST /api/quests/requeue-failed-duplicates`, which takes no id. The only `batch` path in the whole 141-path API is
`POST /api/platform/cases/batch` — the *case catalog*, which is exactly why All cases has bulk select and this page
does not. Verified against `/openapi.json` on 20 Aug (hand-out; `harness-quests-api` memory). **The checkbox column
stays cut. No story below implies multi-select.**

### 2.5 Design system — a trap in the source material

The workshop hand-out and both companion mockups are drawn in **purple `#5a3ff0`**. That is **not a Harness token**.
The shipped Harness palette is Atlassian `#0052CC` / `#0C66E4`, measured live on 20 Aug and recorded in
`Harness/Harness Page/Harness_UI_Tokens_Shipped_2026-08-20.md` (92 properties, both themes). Tickets drafted from
this plan must specify **shipped tokens, both themes**, and must not carry the mockup's purple, its capsule radii
(`--radius-pill` is **3px**), or any drop shadow in dark mode (dark mode has **no shadows** — depth comes from the
surface ladder `#161A1D → #1D2125 → #22272B → #282E33 → #2C333A`).

---

## 3. Options

**Option A — ship the page as drawn, in one release.** One epic-sized body of work: new list endpoint, four new
columns, new filter bar, new row navigation, all landing together against the finished mockup.
*For:* one coherent screen, one design review, no half-migrated states. *Against:* nothing reaches a user for
months; the four blocked columns hold hostage the three that are cheap; the biggest unknown (does a usable list
endpoint exist?) is not tested until late; and the proposal removes the preview pane, so a big-bang release
**deletes a working capability before the detail page that replaces it exists** — and that detail page is
explicitly out of scope.

**Option B — vertical slices onto the existing page, each shippable alone.** Each story carries its own backend,
its own column, its own filter and its own header count. The page is progressively rebuilt in place, and the
preview pane survives until the detail page lands.
*For:* value in weeks not months; the riskiest unknowns are hit first; each slice can be dropped or reordered
without stranding the others; it matches how the platform team actually ships (several deploys a day).
*Against:* the page looks inconsistent mid-flight; the final layout arrives last; more tickets to manage.

**Option C — data-first, layout-later.** Fix the data gaps with no layout change at all: populate the zeroed case
count, derive `outcome` correctly, mint `REQ-####`, confirm the feature-value limit. Redesign the page in a second
phase once the fields are trustworthy.
*For:* honest about where the real gap is; every item is small and independently verifiable; several fix live bugs.
*Against:* users see almost nothing for the first phase — the fields would be correct but still not on screen — so
it is hard to justify to QA, and it defers the two changes (the key, the outcome sentence) they would feel first.

---

## 4. Recommendation

**Option B, with the first three slices deliberately data-shaped** — which absorbs the whole of Option C's virtue
without its invisibility.

Slice vertically by user job, backend and frontend in the same story, and order the set so that:

1. the **riskiest unknown goes first** — whether a queryable list endpoint exists at all (§10, negative evidence);
2. the **cheapest visible win goes second** — `REQ-####`, already ticketed as QG-141 L1, and a prerequisite for
   every deep link, breadcrumb and copy button on the page;
3. the **honesty fix goes third** — Outcome and the case count, which is where the page currently lies to people;
4. the **preview pane is not removed by any story in this set.** The full-width seven-column layout ships only
   when the detail page exists. Until then the new columns live inside the existing split view, narrower. This is
   a hard sequencing constraint, and it is the one thing most likely to be missed by someone reading only the
   mockup.

Eleven stories follow. Nine are shippable inside this scope; one (S5) is deferred behind a dev estimate; one (S11)
is blocked on the classification workstream and should **not** be written as a v1 ticket.

---

## 5. The proposed story map

| # | Working title | User job | Elements absorbed | Layer | Depends on | Gated on | Existing ticket |
|---|---|---|---|---|---|---|---|
| **S1** | One queryable Requests list | *"Show me the whole queue, filtered on the server, so what I filter is what exists — not just what happened to load"* | — (enables 2, 5, 6, 7, 8, 9, 12, 13, 14, 16) | **Backend** + thin UI | — | — | **new** — foundation for QG-141 L2/L3 and QG-152 |
| **S2** | Refer to a request by name | *"Say a request out loud in standup and paste a link into Jira"* | **10** | Both | S1 | **D12** key scheme | **extends QG-141** (L1, R1) |
| **S3** | Know what a request produced | *"See at a glance what came out, and never be told a request with zero cases is waiting on me"* | **6, 12, 13** | **Both** (mostly backend) | S1 | **D11** status vs Outcome | **extends QG-150**; **partially supersedes QG-151** (list page only); ⚠️ see finding **A** |
| **S4** | Know if anything is waiting on me | *"Before I read a single row, tell me whether I have anything to do"* | **2, 5, 14** | Both | S1, S3 | Decision 1 **settled** | **supersedes QG-152**; re-homes QG-139 (assignee/awaiting items) |
| **S5** | Spot a failing case from the list | *"Tell me an accepted case from this request is now failing, without opening it"* | **14** (third value only) | **Both** — needs a request→case→run aggregate | S4 | **D16** defer y/n | **new**; relates **QG-149**, **QG-139**. **Needs a dev estimate — do not size this** |
| **S6** | Read the row without opening it | *"Tell rows apart, and see which ones have been sitting"* | **11, 16, 3**, row hover | Frontend + one backend field (`last_status_change_at`) | S1 | **D13** prompt, **D14** columns | **new**; reuses **QG-158** sticky-header precedent; reconciles the existing *Customize fields* popover |
| **S7** | Open a request as a page | *"Click anywhere on the row, middle-click to a new tab, come back with my place kept"* | Row click behaviour | Frontend + routing | S2 | — | **new**; closes **QG-156** by design (do **not** close the bug on this); provides the anchor **QG-147** breadcrumbs need |
| **S8** | Find a request | *"Find the one about the Risk tab that somebody submitted last Tuesday"* | — (**the hand-out omits this**) | Both | S1, S2 | **D10** default scope | **extends QG-141** (L2 + L3); re-homes QG-139 prompt-search |
| **S9** | See whose work it is, and pick a teammate | *"Show me what this person is producing, without typing their address from memory"* | **7, 15** | Both | S1 | **D10** default scope | **extends QG-141** (access model — see §6); re-homes QG-139 assignee filter; preserves **QG-153** |
| **S10** | Trust that the list is current | *"Tell me whether the page is stale, and stop the rows jumping under my cursor"* | **9** | Both | S4 | — | **supersedes QG-152** (live-update half); re-homes QG-139 *"refresh rate too fast"* |
| **S11** | Filter by feature area | *"Show me everything targeting Cash Forecast"* | **8** | Both | S1 + **classification workstream** | **D17** defer | **blocked — missing prerequisite.** Do not write a v1 ticket |

### Story detail

Enough for a ticket writer to work without re-deriving the analysis. Acceptance criteria are the ticket agent's job.

---

**S1 · One queryable Requests list** — *backend, foundation, needs a dev estimate*

- **Why it is a user job, not a technical chore:** today the list appears to be assembled client-side from
  `GET /api/quests/active` (the running quest) plus `GET /api/quests/history` (**completed/failed only, no query
  parameters, newest first**). If that is still true, then every filter on the page filters *only the rows already
  fetched*, the **Show 5 / 20 / 100** limit silently changes what a filter can even see, and a running request and
  a finished one behave like two different objects. A user's job here is "show me the queue, and mean it".
- **Shape:** one list endpoint that takes `owner`, `status`/`outcome`, `feature`, `q`, `created_from`/`created_to`,
  `sort`, `limit`, `offset`, and returns rows plus **aggregate counts for the whole matching set** (not just the page).
- **Row payload must carry, denormalised:** `req_key`, `user_input`, derived `outcome`, `cases_count`,
  `action_needed`, `submitted_by`, `submitted_at`, `last_status_change_at`, `children_total`/`children_complete`.
  Precedent for denormalising onto a list row: `feat(platform): denormalize effective session paths for fast case
  lists` (5 Aug, `2148711`).
- ⚠️ **This whole story is written from an 18 Aug API observation recorded in a memory note, not from live
  inspection this session.** If the platform has since added a queryable list endpoint, S1 collapses to almost
  nothing and every other story gets cheaper. **First action on this plan: have dev confirm the endpoint surface.**
- **Do not re-specify:** filters applying without a full page reload. That is **QG-153**, DEVELOPMENT COMPLETE.
  Carry it as a regression guard instead.

---

**S2 · Refer to a request by name** — *extends QG-141 L1/R1*

- Mint a **sequential, project-independent `REQ-####`** per request (recommendation, D12). Sequential beats a hash:
  readable aloud, sortable, and it matches what Jira has already taught this team to expect. The mockups, the
  navigation frames and QG-141 all already assume `REQ-####`.
- Three parts the mockup does not mention and a ticket must: **(a)** a sequence generator; **(b)** a **backfill**
  so existing requests get keys — otherwise the list shows a mix of keys and UUIDs for months; **(c)** a **route
  alias** so `/requests/REQ-1042` resolves *and* existing UUID links keep working.
- Copy button copies the **full deep link**, per QG-141's own wording, not the bare key.
- The raw UUID stays available on the detail page (QG-141 R1 keeps it as secondary) — this is an addition, not a
  replacement.
- **Blocks:** S7 (row → URL), QG-147 breadcrumbs (`← Requests / REQ-1042`), QG-141 L3's "search by REQ ID".

---

**S3 · Know what a request produced** — *the honesty fix; extends QG-150, partially supersedes QG-151*

- **Start by checking finding A.** If `outcome` / `outcome_summary` are already populated by the backend, this
  story is *"correct the derivation and surface it"*. If they are stored flags, this story's central rule is that
  they must be **recomputed at read time and never written as a status**.
- **The rule, stated so a dev can hold onto it:** *Outcome is a function of what the request produced. It is
  computed on read. Nothing writes it.* QG-151 is the live proof that a stored progress/status field drifts: a
  retried request shows a RUNNING header over a stale FAILED step.
- **Proposed derivation (needs dev confirmation of the mapping, and it must be total over the seven statuses):**

  | Derived Outcome | Condition |
  |---|---|
  | `Queued` | `status = pending` |
  | `Running · n of m` | `status = running` — n/m from `children_complete` / `children_total`, which already exist |
  | `n cases created` | `cases_count ≥ 1` and `status ∈ {awaiting_review, successful}` |
  | `No cases produced` | `cases_count = 0` and `status ∈ {awaiting_review, successful, failed}` |
  | `Closed` | `status ∈ {rejected, duplicate}`, or archived / voided |

  The third and fourth rows are the whole point: **`awaiting_review` with zero cases can no longer read as if a
  person were holding it up.** That is the exact failure recorded live on `#3ae938b9-e89` (18 Aug, 3h 38m).
- **Cases column (element 13) is a bug fix as much as a build.** The count already renders on the queue card from
  `children_total`; the live *TEST CASES counter shows 0* defect is root-caused in the handoff §7 to
  `setQueueParents(parents)` being called without counts, zeroing `_caseRunCounts`. The suggested safer fix is
  already written down: make `setQueueParents` update counts **only when the argument is supplied**.
- **Keep both Outcome and Cases** (the hand-out asks). One reads, one sorts; the sort — *"show me everything that
  generated nothing"* — is the lead's most valuable single click, and a sentence does not sort.
- **Element 6 filter:** Outcome becomes the primary filter chip; the shipped 7-value status filter moves behind a
  secondary control and stays intact on the detail page and in the API. Nothing is deleted. Column 12, filter 6 and
  the header count in element 2 must read **the same derived field, computed in one place**.
- **QG-150 keeps** its detail-page state-aware empty states; its Pending-vs-Awaiting-review distinction becomes the
  `Queued` vs `Cases created` rows above.

---

**S4 · Know if anything is waiting on me** — *decision 1 is settled; supersedes QG-152*

- **Scope is personal, keyed on the logged-in user's email** (PO, settled). Implementable today: `submitted_by` is
  an email on the request object, and the logged-in email is already in the DOM (`#auth-user-email`, finding C).
  There is no assignment concept anywhere in Harness and this story must not invent one.
- **Value list for v1 — two values only:** `n to review` (amber; cases generated, awaiting accept/reject) and
  `Fix & retry` (red; generation produced nothing). Both are computable from quest data alone. The third value,
  `n failing`, needs a case→run join and is deferred to **S5**.
- **Precedence when a row needs two things:** `Fix & retry` outranks `n to review`. Do not stack; one value per
  row, with the full set available on the detail page.
- **Naming — this resolves the hand-out's honesty worry.** Under personal scope:
  - the **chip** is person-scoped and stays **"Needs me"**;
  - the **column** is **row**-scoped and is renamed **"Action needed"** — it describes what the row is waiting on,
    regardless of who is looking. The hand-out's "Needs you" column header would be false whenever you are looking
    at someone else's row.
- **"A lead sees zero" — is that acceptable for v1?** **Yes, acceptable**, on one condition, and the mitigation is
  free:
  - the **column** is row-scoped, so a lead who switches the owner filter to *All requests* still sees, scans and
    sorts every row's action. No extra backend cost — the value has to be computed per row anyway;
  - only the **chip** and the **second header number** are personal;
  - the empty state must say so out loud: *"Nothing is waiting on you. 9 requests across the team need action —
    show all."* One sentence, one link, and the lead's job is served without reopening the decision.
- **Header count semantics (element 2), decided:** first number **follows the active filters**; second number is
  **personal and filter-independent**, computed over the whole set — otherwise "2 need you" drops to zero the
  moment you filter to a teammate, which destroys the point of reading it before you read a row. The second number
  is clickable and applies the *Needs me* chip.
- **Chip interaction, so it is testable:** *Needs me* = `submitted_by == me AND action_needed != none`. Turning it
  on overrides the owner filter and the owner control shows its state as locked; turning it off restores the
  previous owner selection.
- **Relationship to QG-152 — say it plainly: this story supersedes it.** QG-152 proposes a second, differently
  scoped counter strip on the same header. Two count widgets on one page will disagree within a sprint. Adopt
  QG-152's two good ideas — **counts are clickable and apply the matching filter**, and **counts respect the active
  creator filter** — and propose QG-152 be closed as superseded, or rescoped to its live-update half, which lands
  in **S10**. ⚠️ Note the contradiction in §10: the repo handoff §8 annotates QG-152 as *"shipped"* while Jira says
  **To Do**. Resolve that before writing either ticket.
- **No nav badge in v1.** The hand-out flags it as the only change it would make to the left nav, and the left nav
  is out of scope.

---

**S5 · Spot a failing case from the list** — *deferred; needs a dev estimate*

- Adds the third `Action needed` value, `n failing`, plus the matching filter value.
- **Why it is separate:** it needs a request → linked cases → last-run-status aggregate on every list row.
  `req.linkedCases` exists on the request object and `/api/platform/cases` carries `last_run`, but the case object
  observed on 6 Aug has **no request/quest reference**, so the join direction that exists is request→cases (QG-140,
  Done) and the aggregate has to be built. **I cannot judge that cost — mark it "needs a dev estimate" and do not
  size it.**
- Cross-link: QG-149 (cross-links to Cases, Runs & Knowledge) is the natural home for the "click `1 failing` → open
  `?tab=execution`" behaviour if this slice is cut.

---

**S6 · Read the row without opening it** — *frontend, plus one backend field*

- **Prompt (element 11): keep the raw prompt**, two-line clamp, widened column (D13). The slug alternative fails
  precisely where differentiation matters most: the spec slug is produced **per case, after generation succeeds**,
  so a request that produced nothing — the row you most need to tell apart — has no slug at all.
- Cheap mitigation for the sameness the hand-out honestly admits: **de-emphasise the boilerplate prefix**
  (`Project: aloha Go to workbench-app.lab.gend.vn`) in muted text rather than deriving a title. Mark this as an
  optional criterion the dev may drop if the prefix match proves fragile — it is a nice-to-have, not the story.
- **Age (element 16): use time since last state change**, not time since creation, and colour it red **only when
  the row also has something in `Action needed`**. An old, finished, fully-accepted request is not a problem and
  should not shout. Needs `last_status_change_at` denormalised onto the row (S1).
- **Row hover** must be visible in **both** themes. ⚠️ Known measured defect: `--surface-hover` is **identical to
  `--surface` in light mode**, so hover is invisible in Day. Either fix it in this story or reference the token
  defect explicitly; do not silently rely on a broken token.
- **Column set (element 3):** ship **one agreed set of seven** — Request · Prompt · Outcome · Cases · Action needed
  · Author · Age. **Do not build column configuration in v1** (D14) — but build the table on the **existing column
  registry** used by All cases (`48335c5`), so adding it later is small.
- ⚠️ **Reconcile the existing popover.** A *Customize fields* popover already exists on the request **Info panel**
  with 16 toggles. Two differently-scoped field pickers on one screen will confuse people. The ticket must state
  which one owns which surface.
- Sticky header when the list scrolls — reuse the **QG-158** implementation, do not re-specify it.

---

**S7 · Open a request as a page** — *frontend + routing*

- Whole row is the click target; the coloured key is only the affordance. With the checkbox cut there is no dead
  zone — every pixel does the same thing.
- `↑`/`↓` move focus, `Enter` opens. Middle-click and Ctrl/Cmd-click open in a new tab — free once the destination
  is a real URL, impossible with a modal.
- `Esc` and browser Back return to the list with **scroll position, filters and selection preserved**.
- **Sequencing constraint, and it is the important one:** this story navigates to **whatever detail surface exists
  today**. It does **not** remove the preview pane. The full-width seven-column layout arrives only when the detail
  page (out of scope, `Harness_Request_Navigation_Mockup.html` Frames 2a/2b/3) is built. A ticket that removes the
  pane before then deletes a working capability.
- **QG-156** ("no way to deselect a row") is dissolved by this design — with no persistent selection there is no
  stuck state. **Do not propose closing QG-156 on the strength of a future redesign**; it is a live bug on today's
  page and should be fixed on its own timeline.

---

**S8 · Find a request** — *extends QG-141 L2 + L3*

- **The hand-out's filter bar has no search box. That is a regression against QG-141 and should be corrected.**
  QG-141 L3 already specifies search over request body text and REQ ID, debounced, with no full-page refresh; and
  QG-139 asks for prompt-content search in the user's own words. See §6.
- ⚠️ **Check first:** the repo front-end snapshot already contains a *"Search requests…"* input on the queue filter
  bar (`QOps_Harness/index.html` lines 104–107). Neither the 20 Aug live check nor the API note mentions search
  among the shipped queue filters. **Confirm on the live page whether a search box exists today** — it changes this
  story from *build* to *make the existing box search the right things*.
- Add QG-141 L2's collapsible **Created between** range, ANDed with the other filters. It belongs in the same story
  as search because both need the same S1 query parameters, and both are "find the one I am thinking of".
- Put the whole filter state in the **URL query string**, so a filtered list is shareable and survives a refresh.
  This is the small addition that makes every other filter in the set worth more.

---

**S9 · See whose work it is, and pick a teammate** — *extends QG-141's access model*

- **The one real gap** the hand-out identified: *By email…* requires knowing the address in advance — fine for
  finding yourself, useless for reviewing a teammate. Replace it with a **picker populated from actual submitters**,
  **multi-select** (a lead often wants two people), sorted with the current user first.
- **Display name from SSO if available, raw local-part if not.** Do not assume: state it as a question for dev
  (Google SSO is the identity provider). If display names are not available, the column stays as it is and the
  ticket says so rather than pretending.
- Clicking the author name in the row applies the filter.
- **Naming:** use one word for the filter and the column. Recommend **"Submitted by"** — plainer than "Author" for
  a non-QA audience, and it matches the underlying field `submitted_by`.
- **Default scope is D10**, the QG-141 contradiction — see §6. Whatever is decided, the **empty state must be
  honest**, which also retires the long-standing complaint recorded in the handoff §7: *"'My requests' default
  empty state reads as broken for a user with no requests."*
- **Preserve QG-153.** Filter changes must reflect immediately with no full-page reload; that behaviour is already
  DEVELOPMENT COMPLETE and this story must not regress it.

---

**S10 · Trust that the list is current** — *supersedes QG-152's live-update half*

- Freshness stamp ("Updated 30s ago") on the right of the filter bar; a manual **Refresh** already exists and stays.
- **Counts refresh live; new rows are held behind a "N new requests — show" bar.** Silent insertion moves rows under
  a reader's cursor mid-scan.
- **This is not a preference — there is direct user evidence.** QG-139 records *"the page refresh rate is too fast,
  making it visually jarring."* This story is the proper home for that item, and the ticket should cite it.
- A row that changes underneath you is highlighted briefly, then settles.
- Live push vs polling is a dev choice; note that a NATS event bus already drives Execution steps (Spec 040, 31 Jul)
  so a push path may already exist. **Needs a dev estimate.**

---

**S11 · Filter by feature area** — *blocked; do not write a v1 ticket*

- **Missing prerequisite, not a design gap.** The `feature` field cannot carry a filter today: **203 distinct values
  across 313 cases, 165 used exactly once**, Risk alone split across 20 values, and ~202 of the values are
  **truncated case titles cut mid-word at ~47 characters** (`application-loads-without-redirect-loop-and-disp`).
  A filter over that list is a worse experience than no filter.
- The fix is the classification workstream — `VOCAB → CLASSIFY → BACKFILL` — which is itself blocked on the
  PO answering *"what is Phase A taxonomy?"* (Open_Items **D5**, 🔴 blocking). **This plan does not reopen that.**
- What this plan adds: **confirm the real character limit with dev before anyone designs a picker** (§8), and note
  that **QG-157 (Done)** settles where the value comes from — the author chooses it at submit and it is now a
  required field — so a *governed* picker at submit time would fix the list filter at source.

---

## 6. Reconciliation with QG-141

QG-141 is the closest existing ticket to this work and it conflicts with the hand-out in three places. All three
need resolving before tickets are drafted, or the ticket set will contradict a ticket already in the epic.

### 6.1 The default owner filter — a direct contradiction

- **QG-141 says**, quoted: *"Shared queue: every user sees all requests by default, with a **Mine** filter to narrow
  to their own. (Matches current behavior — no permission-based restriction on request visibility.)"*
- **The hand-out says**, verified live 20 Aug: *Filter by owner* offers `My requests` (**and it is the default**),
  `All requests`, `By email…`.
- **Who is right:** the evidence points to the hand-out. The repo front-end snapshot has
  `aria-selected="true"` on `My requests` (`QOps_Harness/index.html` line 83) and shows *"My requests"* as the
  trigger label; the handoff §7 records a standing complaint that *"'My requests' default empty state reads as
  broken for a user with no requests"*, which can only arise if it is the default; and **QG-153** — a bug about the
  *my-Request* filter click — presupposes it. **QG-141's parenthetical "(matches current behavior)" appears to be
  stale.**
- **Recommendation (D10): default to `My requests`,** and edit QG-141's access-model paragraph to match. Reasons:
  it is consistent with the now-settled personal scope of "you"; it matches what actually ships, so it is not a
  change at all; and the lead's job is protected by S4's row-scoped `Action needed` column plus a one-click *show
  all* in the empty state. **Note the important distinction QG-141 gets right and must be preserved:** this is a
  *default*, **not a permission**. Every user can still see every request. The ticket must say that explicitly, or
  a dev will implement visibility scoping.

### 6.2 The missing search box

The hand-out's filter bar has four chips and a freshness stamp — **no search**. QG-141 L3 specifies it, QG-139 asks
for it in the user's own words, and the Cases list shipped a debounced equivalent on 3 Aug. **The mockup dropped a
control that is already ticketed.** Recommendation: put it back, as **S8**, at the left of the filter bar. If a
search box already exists live (§5, S8 ⚠️), the story shrinks to fixing what it searches over.

### 6.3 The date-range filter the hand-out omits

QG-141 L2 — collapsible *Created between*, ANDed with the other filters — is not proposed anywhere in the hand-out.
It is not a conflict, it is an omission. Recommendation: keep it, in **S8**, at lower priority than search. It
partly overlaps the Age column (both answer "when"), but Age answers *how stale is this* and the date range answers
*what happened during that sprint* — different jobs, both worth having.

### 6.4 Also from QG-141, for the record

**R1** (friendly reference in the detail header, UUID kept as secondary) and **R2** (a Ticket key / Ticket URL
field) sit on the detail page and are out of this plan's scope. Worth knowing that `ticket_issue_key` and
`ticket_url` **already exist as request display fields** (`request-workbench-core.js` lines 20–21), so R2 may be
closer to done than QG-141 assumes.

---

## 7. Build order

```
S1  One queryable list            ← do first: biggest unknown, everything else sits on it
 ├─ S2  REQ-#### key              ← cheapest visible win; prerequisite for S7 and QG-147
 │   ├─ S7  Row → page            ← keeps the preview pane; navigates to today's detail
 │   └─ S8  Search + date range   (also needs S1 query params)
 ├─ S3  Outcome + Cases count     ← the honesty fix; includes a live bug fix
 │   └─ S4  Header count + Needs-me chip + Action needed
 │        ├─ S10 Freshness & live counts
 │        └─ S5  "n failing"      ← deferred, needs a dev estimate
 ├─ S6  Prompt · Age · column set · hover
 └─ S9  Submitted-by column + picker

S11 Feature filter                ← blocked on VOCAB/CLASSIFY/BACKFILL, itself blocked on Open_Items D5
```

**Three sequencing rules that are easy to lose:**

1. **Nothing removes the preview pane.** The full-width layout waits for the detail page, which is out of scope.
2. **S2 before S7.** Deep links, `Esc`-back and new-tab behaviour all need a real URL, and the URL needs the key.
3. **S3 before S4.** `Action needed` and the header count must read the same derived field as the Outcome column,
   computed in one place, or the page will disagree with itself — which is the very defect being fixed.

---

## 8. Two data problems that must survive into every ticket

**1 · Feature values truncated mid-word at ~47 characters.** Observed live 18 Aug and measured 6 Aug:
`application-loads-without-redirect-loop-and-disp`, `calendar-table-is-displayed-when-clicking-the-ca`. Two readings
and **dev must say which** before anyone designs a picker on it: (a) a storage/column limit is cutting the string,
or (b) — more likely on the evidence in the classification plan §2.2 — the value is *not truncated at all* but is
**a case title being written into `feature` by auto-detection**, and 47 characters is where the generator stops.
The two need different fixes. Either way the value cannot be a reliable filter key, because two different features
can collapse to the same string. **Confirm the real limit with dev. Mark it as verify-with-dev in the ticket; do
not guess a number.**

**2 · Outcome must be derived from output, never stored as a status flag.** If anyone writes it into a status
field it drifts out of step with reality and the page is back to today's failure — a request that produced zero
cases reading `Awaiting review`. **QG-151 is the live proof this drift already happens** (a retried request showing
a RUNNING header over a stale FAILED step), and `#3ae938b9-e89` is the live proof of the consequence. The rule for
the ticket: *computed on read, in one place, by one function; nothing writes it; the column, the filter and the
header count all call it.* And check finding **A** first — an `outcome` field already exists in the model, and if it
is stored, this rule is a correction, not a new build.

---

## 9. Explicitly out of scope

A reader may reasonably expect these and will not find them here.

| Not covered | Why |
|---|---|
| **The request detail page**, its Cases / Info / Execution / History tabs, the grouped case list and the **accept-or-reject flow** | The hand-out says so itself. Covered by `Harness_Request_Navigation_Mockup.html` Frames 2a/2b/3 and `Harness_Request_CaseFirst_Three_Designs.html`. The natural next session |
| **Bulk actions and the checkbox column** | API-blocked and already cut — §2.4. Every quest endpoint is single-id; there is no delete at all. Raise again only with a dev estimate attached. If bulk is ever wanted, the precedent to follow is `POST /api/quests/requeue-failed-duplicates` — **a button, not a checkbox** |
| **Removing the right-hand preview pane** | The proposal removes it, and that is what pays for the four new columns — but it cannot be removed before the detail page that replaces it exists. Sequencing constraint, §4 and §7 |
| **Hover peek** (a summary card without navigating) | The hand-out deliberately did not design it. Recommendation stands: do not build it up front; add it only if QA ask after living with the full detail page |
| **The left navigation**, including a "needs you" badge on the nav item | Out of scope in the hand-out; a nav badge would be the only change it makes to the nav and needs its own decision |
| **The New request dialog** — modal vs `/requests/new`, templates, prefill, request-mode copy | Element 4 exists and works. Mode clarity is **QG-146**. ⚠️ One live link: the hand-out proposes *Fix & retry* = *New request with the prompt prefilled*, but **BUG-1** (drafted, unfiled — *"New request opens pre-filled with a previous request and cannot be cleared"*) means prefill is currently a defect, not a feature. Do not specify prefill until BUG-1 is re-tested |
| **Any assignment / ownership model** | Harness has no assignment concept. The settled decision keys "you" to the logged-in email. No story here invents an assignee field |
| **Fixing the feature taxonomy itself** | That is the classification workstream (`VOCAB`/`CLASSIFY`/`BACKFILL`), blocked on Open_Items **D5**. S11 depends on it and does not duplicate it |
| **The Ticket key / Ticket URL field** (QG-141 R2) | Detail page. Noted in §6.4 because the fields already exist |
| **Notifications, email, digests** | Nothing in the hand-out proposes them and the header count is the in-app answer to the same need |

---

## 10. Decisions needed

Proposed as rows for `Harness/Documents/00_Active/Open_Items.md` §1. **Numbered from D10** to avoid colliding with
that file's existing D1–D6 *and* with the separate D1–D9 series in the 18 Aug UI/UX session handoff — the two
series already overlap and a third collision would be unreadable. None of these duplicates an item already on
either list.

| # | Question | Recommendation | Blocks | Notes |
|---|---|---|---|---|
| **D10** | **Default scope of the Requests list** — `My requests` or `All requests`? QG-141's description and the live system disagree | **`My requests`**, matching what ships; edit QG-141's access-model paragraph. It is a *default*, **not a permission** — everyone can still see everything | S9, S8, S4's empty state | §6.1. Requires an honest empty state, which also retires the handoff §7 complaint |
| **D11** | **Status, or Outcome?** (hand-out decision 2) | **Outcome becomes the primary list filter and column, derived on read; the shipped 7-value status filter moves to a secondary control and stays intact on the detail page and in the API.** Nothing is deleted | S3, S4 | Mapping table in §5/S3 needs dev confirmation. Check finding **A** first — an `outcome` field may already exist |
| **D12** | **Request key scheme** (hand-out decision 4 · QG-141 L1) | **Sequential, project-independent `REQ-####`.** Plus a backfill for existing requests and a UUID route alias | S2 → S7, QG-147 | Not a new decision — QG-141 already ticketed the key. Only sequential-vs-hash is open |
| **D13** | **Raw prompt or derived title?** (hand-out decision 3) | **Raw prompt**, two-line clamp, boilerplate prefix de-emphasised. The slug alternative is unavailable exactly on the rows that most need differentiating — a request that produced nothing has no spec slug | S6 | Accepts that rows look alike and that Outcome / Cases / Action needed / Age do the differentiating |
| **D14** | **Column configuration in or out of v1?** (hand-out decision 6) | **Out.** Ship one agreed seven-column set, built on the existing column registry so adding it later is small. **And decide which surface owns field configuration** — a *Customize fields* popover already exists on the request Info panel | S6 | The "cutting it is cheap" argument is now weaker: a column registry + prefs shipped on All cases (`48335c5`). The product argument still holds |
| **D15** | **Bulk actions** (hand-out decision 5) | **Confirmed out, for the record. API-blocked.** No re-litigation; raise again only with a dev estimate | — | Recorded so it is not re-proposed a third time |
| **D16** | **Defer `n failing` out of the Needs-me v1?** | **Yes, defer to S5.** The other two values ship from quest data alone; this one needs a request→case→run aggregate of unknown cost | S5 | **Needs a dev estimate before it can be scheduled — I am not guessing at it** |
| **D17** | **Ship the Feature filter in v1?** | **No.** 203 values / 165 single-use / ~202 truncated titles make it worse than no filter. It ships after `VOCAB`/`CLASSIFY`/`BACKFILL` | S11 | **Does not reopen** Open_Items D2 or D5 — it is a scheduling dependency on them |
| **D18** | **QG-152 — supersede, rescope, or is it already shipped?** | **Supersede** with S4 (counts) + S10 (live update), adopting its clickable-count and filter-respecting behaviour | S4, S10 | ⚠️ Blocked on a fact, not a judgement: the repo handoff §8 annotates QG-152 *"shipped"*, Jira says **To Do**. Resolve before drafting either ticket |

**Two questions for dev, not decisions** — needed before tickets can be sized:

1. **Does a queryable requests list endpoint exist today?** (S1 — the whole plan's biggest unknown.)
2. **What is the real limit behind the ~47-character feature values** — a storage limit, or the generator writing a
   truncated title? (§8.)

---

## 11. What I checked and did not find

**Jira.** I had **no Jira tools in this session** and made no calls. Every Jira fact above comes from the parent
session's queries of `gendvn.atlassian.net` on 21 Aug 2026, which I have treated as verified primary evidence. That
sweep covered Epic QG-138 and its 14 children plus the first 100 QG issues outside the epic ordered by created
descending, **reaching QG-46**; below that is older Aloha QA test-suite work (Peer Analysis, Cash Forecast, CRBM,
User Info) with no Harness-UI content, and it was not paged further. **So: a duplicate for any story above could in
principle exist below QG-46, but it is unlikely on the evidence of what that range contains.**

**Live system.** I could not reach it. `qops-harness.lab.gend.vn` uses Google SSO and needs the user's real Chrome;
the in-app browser has no session. Four things I would have checked and could not:

1. whether `outcome` / `outcome_summary` are actually **populated** on live requests, and whether they are derived
   or stored (finding **A** — the single most consequential unknown in this plan);
2. whether the live Requests queue already has a **search box** (finding in S8 — the repo snapshot has one, the
   20 Aug live check does not mention one);
3. whether **QG-152's count strip** is live on the queue header today (D18);
4. the current contents of the request Info panel's *Customize fields* popover (finding **C**, D14).

**Repository searches that came back empty.**

- **No `/openapi.json` copy anywhere in the repo** (`Harness/**/*openapi*` → no files). Everything I say about the
  API surface comes from the hand-out's 20 Aug verification and the `harness-quests-api` memory note, and the
  memory note carries a staleness warning. **Treat the API claims in S1 and §2.4 as needing dev confirmation.**
- **No sequence generator, no `REQ-####` minting logic** in `Harness/QOps_Harness/`. The only `REQ-` strings are
  cosmetic — `index.html` line 694 derives a display ref from a mock run id
  (`parent.runId.replace(/#q-/i, "REQ-")`). So the key genuinely does not exist yet, as QG-141 says.
- **No `assignee` field anywhere** in the front-end source or in the API notes. This corroborates the settled
  decision: personal scope keyed on email is the only thing implementable, and nothing in the codebase suggests
  otherwise.
- **No existing plan, story breakdown or column specification for the Requests list** in
  `00_Active/`, `01_Plans_and_Strategy/`, `02_Reviews_and_Analysis/` or `05_Session_Notes/`. The nearest artefacts
  are QG-141's mockup (`03_Mockups/Harness_Requests_Mockup.html`, L1–L3 / R1–R2 callouts) and the UXUI Review's
  Requests-page ticket index. **This is the first story-level breakdown of the list page.**
- **No record that the classification workstream has been filed in Jira.** Handoff §8: *"Nothing from the
  classification workstream is filed yet."* So S11's blocking prerequisite has no ticket to depend on.

**Calibration on the repo front-end snapshot.** `Harness/QOps_Harness/` is described in the handoff §10 as the
Harness front-end source, and it is the best repo evidence available — `request-workbench-core.js` even declares
itself kept in sync with a backend module. But it **demonstrably lags live in at least two measurable ways**: its
status filter offers four values (Completed / Running / Awaiting review / Queued) where the live filter offers
seven, and its New request dialog has **no Feature field** at all, where the live dialog has one that QG-157 has
since made a required dropdown. It also ships a *"Mock queue · 100 synthetic requests for scroll testing"* banner,
so some of what it renders is mock data. **Every finding drawn from it above is marked as needing live or dev
confirmation, and none of it should be quoted in a ticket as current behaviour without that check.** The one
mitigating fact: the 18 Aug live review found the Requests page is *"still the July build"* and *"the only screen
not modernised"* — which makes a July-era snapshot unusually likely to be accurate **for this page specifically**.

---

*Draft for BA review. Nothing here has been filed, created, commented on or transitioned in Jira or Confluence —
per D9, and per the standing rule that no agent has Jira write access.*
