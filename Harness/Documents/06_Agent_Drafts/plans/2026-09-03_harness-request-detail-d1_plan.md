# Request Detail page — D1 case-first · implementation plan

**Owner:** BA · **Date:** 3 September 2026 · **Workstream:** `harness-ux` · **Status:** filed 3 September 2026 — epic QG-171, stories QG-172 to QG-177. **Revised 4 September** against the
shipped QG-141/164/165: QG-179 added as a seventh story, QG-178 raised as a bug under QG-169
**Design source:** `Harness/Documents/03_Mockups/Harness_Request_CaseFirst_Three_Designs.html` → **D1**
**Companion spec:** `Harness_Request_List_As_Built.html` (the Requests list, eight issues under QG-169)

---

## Recommendation

**Six stories under a new epic, `Harness Request Detail as Built`.** Cases becomes the default view of
`/requests/{key}`; Info, Execution and History stay as secondary tabs. **Read-only in v1** — no accept,
no merge, no reject. The view degrades to a single `Unclassified` group and omits the purpose line until
QG-168 and classification land, so it ships now and improves on its own.

Six is the count because the page has six separable parts: **the route, the header strip, the grouped
list, the degraded states, the link out to a case, and the link back to the list.** Merging any two
produces a story over the 300-word behavioural budget.

## Decisions taken — 3 September

| Question | Decision |
|---|---|
| Where the list page runs | **Dev branch, not deployed.** Lab still shows the old queue; `/requests/REQ-1042` is 404 |
| Where D1 sits | **Cases is the default view.** Request collapses to a header strip |
| v1 scope | **Read-only display.** The approval workflow is a separate epic, not this one |
| Before the data exists | **Degrade gracefully and ship.** One `Unclassified` group; no purpose line when null |

## What the mockup shows that cannot be built in v1

This is the gap between D1 and the system. **Six mockup elements have no data behind them** — each one
would be an invented field or a new state machine, not a layout.

| In the mockup | Why it cannot ship | What v1 shows instead |
|---|---|---|
| `3 need you`, `12 ready to create` | No proposed/accepted state exists on a case | Counts by **last-run outcome** — passed, failed, never run |
| Amber rail, `needs a decision` group | Same — that state is the approval workflow | Group by `category` only |
| Status dot: ready / duplicate / conflict | Same | Dot reflects the **last run**: passed, failed, never run |
| `Accept all 12 ready`, `Accept group` | Writes a state that does not exist | Omitted. Own epic |
| `Extends 0042`, `Duplicate`, `Similar 91%` | The Spec 039 ANN dedup verdict is **not exposed on the case API** | Omitted. Cheap to add later — see backlog |
| `P1` / `P2` / `P3` | **There is no priority field** on a Harness case | Omitted |
| Left nav `Repository · Proposed · Failed` | Nav frozen by the 19 Aug decision | Live nav, unchanged |

**Consequence for the design record.** D1 as drawn is not the specification of record for this page. It
needs the same treatment the list got — an *as-built* mockup drawn against fields that exist. That is BA
work, listed under follow-ups below, and it should exist before a developer opens QG-174.

## The connection between the two pages

The user's stated concern, and the part most likely to drift. **Five contracts hold the pages together.**

| # | Contract | Owned by |
|---|---|---|
| 1 | The list's `Cases` column and the detail's `cases produced` are **the same value from the same field** — `cases_count` | QG-177, depends QG-141 |
| 2 | The list's `Outcome` string and the strip's Outcome are **the same derived function**, not two implementations | QG-173, depends QG-141 |
| 3 | A row on the list opens `/requests/{key}` **on the Cases view**, not on Info | QG-172 + QG-177 |
| 4 | Browser Back returns to the list with **filters, search and scroll intact** | QG-177, alongside QG-167 |
| 5 | When QG-166 deletes the right-hand pane, the **Linked test cases** block dies with it — this view is its replacement, and no second differently-shaped list of a request's cases survives | QG-177 |

Contract 5 is the one that gets forgotten. Without it Harness ends up with two case lists per request
that disagree.

## The six stories

| ID | Delivers | Depends on |
|---|---|---|
| **QG-172 · CASEFIRST** | Cases is the fourth tab and the landing view; `?tab=cases` | QG-165 |
| **QG-173 · STRIP** | Header strip: key, one-line prompt, Outcome, author, age, counts, inherited labels stated once | QG-141, QG-172 |
| **QG-174 · MANIFEST** | The grouped case list — group headers that **collapse**, row anatomy, full names never truncated | QG-172, QG-168 (soft) |
| **QG-175 · GAPS** | Unclassified grouping, missing purpose, no cases, and a decision table total over all seven request statuses | QG-174 |
| **QG-176 · OPENCASE** | A row opens that case in the catalog, keyed on `case_id`, with a way back | QG-174 |
| **QG-177 · ROUNDTRIP** | The five contracts above, as testable rules | QG-141, QG-165, QG-166 |
| **QG-179 · CRITERIA** | The request's acceptance criteria in a collapsed bar above the manifest | QG-172, QG-165 |

**QG-174 is the fullest story** — seven Gherkin scenarios against a cap of eight, after collapsible group
headers were added on 3 September. It has room for nothing else. The next rule that lands on the grouped
list splits it, and the natural seam is *rendering the manifest* against *navigating it*.

## Sequence

`QG-141 → QG-165 → QG-172 → QG-173 → QG-174 → QG-175`, then `QG-176` and `QG-177` in parallel. `QG-166` runs alongside and only
meets this work at contract 5. **QG-168 is not a blocker** — QG-174 renders the purpose line when it exists
and omits it when it does not, which is exactly what QG-175 specifies.

## Open questions

1. ~~New epic, or under QG-169?~~ **Closed 3 September** — filed as new epic **QG-171**.
2. **Does the dev branch already contain a Cases tab?** If it does, QG-172 is a change to it rather than an
   addition, and its acceptance needs rewording. Worth ten minutes with the developer. **Still open.**
3. ~~Permission to file.~~ **Closed 3 September** — the BA authorised filing; epic and six stories created.

## Follow-ups that are not tickets

- Draw `Harness_Request_Detail_As_Built.html` against real fields, replacing D1 as the record.
- Add a divergence-register row: *the mockup's approval workflow does not exist in the product.*
- Backlog: expose the Spec 039 ANN dedup verdict on the case API, which unlocks the conflict badges.

---

## Evidence

**Live state, measured 3 September 2026 on `qops-harness.lab.gend.vn`, signed in.**

- `/requests` renders the **old** layout — `QUEUE` heading present, no `REQ-\d{3,}` key anywhere in the
  body, no `Needs you` column, `document.querySelectorAll('th')` returns an empty list.
- `fetch('/requests/REQ-1042')` → **HTTP 404**, 22-byte body, final URL unchanged. The route does not exist.
- Request detail pane tabs are **Info · Execution · History**. Info carries, in order: *Test request*
  (prompt), *Request ID*, *Request attributes* (status, request mode, created time, created by, request
  source), *Linked test cases*, *Next step* with a **Retry** button, and a *Customize fields* control.
- `Linked test cases` markup: `h3.request-workbench__section-title` + count badge, inside
  `.request-workbench__section`. Observed content for request `#adff95cd-a53`: one case, `Direct test`,
  UUID `b0ead3be-61f0-4066-b920-e47b0d12ede8`, `FAILED` pill, plus the raw commit-failure text.
- `Test cases › All cases` reports **333 cases**. Columns: `Case │ Feature │ Project │ Triage │ Last run`.
  `Triage` reads `unlabeled` on every visible row. No priority column exists, and no priority value
  appears in the case workbench.
- `feature` values are still truncated case titles — e.g.
  `application-loads-without-redirect-loop-and-disp` for a 135-character case name.

**Jira, read 3 September 2026.** Epic **QG-169** *Harness Request List as Built*, status To Do, seven
children: QG-141, QG-152, QG-164, QG-165, QG-166, QG-167, QG-168, QG-170 — all **To Do**. QG-165's
description states the page ships with Info, Execution and History *"moved across unchanged"* and that
*"The Cases tab is **out of scope**"*, which is the slot QG-172 fills.

**Documented constraints applied.**

- `Harness_Case_Classification_Plan.md` §8 row D9 — `feature` is populated with the truncated case title
  for ~202 of 287 cases at the time of writing.
- `Harness_UIUX_Session_Handoff_2026-08-19.md` line 43 — the left navigation stays exactly as it is today.
- `Harness_Release_Log.md` §2 — Spec 039 shipped `feat(039): ANN Given shortlist in layered dedup search`;
  the verdict exists in the engine but is not surfaced in the UI or on the case API.
- `.claude/context/harness-ux.md` §7 — acceptance in this pack is Gherkin because
  `Harness/QOps_Harness/js/nl-flow.js` line 85 parses it into spec steps.

**Precedent for remembering collapsed groups per user (QG-174, added 3 September).** A per-user field
preference mechanism already exists and is keyed on the signed-in email:
`qops.request.infoFields.<email>` in `localStorage`, with `prefsUserKey()` reading the lowercased email
from a `#auth-user-email` element and falling back to `"local"` —
`Harness/QOps_Harness/js/request-workbench-core.js` lines 13, 42–47, 57–86. The platform separately
shipped a column registry plus prefs plus a *Configure columns* popover on All cases (`48335c5`, 6 Aug).
QG-174's collapsed-group memory copies that mechanism rather than introducing a second one.
