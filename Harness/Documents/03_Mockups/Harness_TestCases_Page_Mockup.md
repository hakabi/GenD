# Test cases page — redesign proposal

**Owner:** BA · **Date:** 16–18 September 2026 · **Workstream:** `harness-ux` · **Project:** QG
**Status:** 🟡 **Draft for discussion. Not filed to Jira.**
**Published:** [Confluence QG / Harness_TestCases_Page_Mockup](https://gendvn.atlassian.net/wiki/spaces/QG/pages/557350913/Harness_TestCases_Page_Mockup) — 18 September 2026, with both HTML files attached
**Mockup:** `Harness_TestCases_Page_Mockup.html` — 32 numbered changes, both themes
**Companion analysis:** `Harness_TestCases_Page_Redesign.html`
**Follow-on:** `Harness_Triage_Four_Directions.md` — Triage broken out into four competing layouts

> This file is the readable version of the mockup. The mockup is authoritative for layout; this is
> authoritative for reasoning. Every number was measured on the live system on **16 September 2026** via
> the UI and the read-only platform API. Nothing is carried over from an earlier document.

> ### ⚠️ Corrected 18 September — acceptance criteria, and `category`
>
> **Acceptance criteria were near-absent from the first draft** — one section on the case page, nothing on
> Triage. They are added as **AC1–AC7** (§3a, Appendix A). The Why is *what happened*; the criterion is
> *what should have happened*, and the App-bug / Test-script decision needs both.
>
> **And `category` was wrong here.** This document said the second grouping axis was empty because
> `case.category` is `default` ×333. True of the case record, **false of the system** — the acceptance
> criterion carries **positive 319 / negative 14** and disagrees with its own case on all 333.
> Category grouping is available today; the *blocked* note on pin 18 is withdrawn.
>
> Full recheck: [`Harness_TestCases_Acceptance_Criteria.md`](./Harness_TestCases_Acceptance_Criteria.md)

---

## 1. Decisions taken — 16 September

| | Decision |
|---|---|
| **Tab names** | Renamed **Triage · Catalog · Runs**. The old names describe states; these name the three jobs |
| **Route** | All three move onto `/cases?view=`. Runs leaves `/runs`, with a redirect so bookmarks keep working |
| **The credential outage** | A known platform bug, handled separately. It is **evidence** in this document, not the organising idea |
| **Output** | A proposal to discuss plus a visual mockup. Nothing filed |

---

## 2. The diagnosis

The three tabs are **three different applications sharing a sidebar** — different layouts, different row
grammar, different vocabulary — and one is not on the same route. But the deeper problem is that all three
render **one row per record** while the useful facts live one level up.

**The features are not the gap. Data reaching them is.** Three fields that would fix most of this page are
already populated and rendered nowhere; five more are rendered and never populated. Full measurement table
in **Appendix B**; the six that drive the design:

| Measure | Value | Consequence |
|---|---|---|
| `agent_guess` | populated **50/50** | **An agent guesses the triage reason every run. The UI never shows it** |
| `failure_summary` | populated **50/50** | Ships as the *Why:* line — buried inside a case's Info tab |
| `triage` | **331 of 333** unlabeled | Two labels applied in the catalog's lifetime |
| Distinct `feature` values | **220**, of which **186 are truncated case titles** | The only grouping axis is unusable — **1.5 cases per value** |
| `failed_step` · screenshots · steps · Allure | **0/50** each | **Data gaps, not rendering bugs.** Do not design around them |
| `recent_trend` | `[]` on all 333 | Flakiness cannot be shown until this is filled |

**The rule this imposes.** A field that is never populated must not render as `—` or `0`. An em dash reads
as *"we measured, and it was nothing"*; a zero reads as *"zero AI steps were used"*. Both are false. Either
populate it or label it **Not collected** — and hide it when it is never collected for anyone.

**One thing is genuinely good and must survive.** The **Why:** paragraph on a case's Info tab is a
plain-language explanation of the failure, populated on every run. It is the best element on the page and
sits three clicks deep. **It belongs on the row.**

---

## 3. The proposal

> Give all three tabs one shell, one row grammar and one vocabulary — then put a band above each list that
> states the situation, so the reader is not left to infer it from 105 rows.

| # | Move | What it does |
|---|---|---|
| **M1** | Group failures by cause, when they share one | An optional band folding failures with one signature into one row. Collapsed when no cluster exists. *Secondary — see decision 3* |
| **M2** | Turn `agent_guess` into one-click triage | Show the existing guess as a pre-filled suggestion to accept or override. The only realistic path from **331 unlabeled** to a labelled catalog |
| **M3** | One row, everywhere | Name → *Why* → chips → outcome → recency. The same row renders in Triage, Catalog and a request's Cases tab |
| **M4** | Collapse repeat runs | Consecutive runs of one case fold into one row with a pass/fail strip |
| **M5** | Say the total, and name the gaps | 333 cases · 12 never run · 32 near-duplicates · 331 unlabeled. None is displayed today |
| **M6** | Hide what is never collected | Label it *Not collected* or remove it until the pipeline fills it |
| **M7** | Put Runs on `/cases` | One route, one shell, one deep-link contract — **decided** |
| **M8** | **Show the acceptance criterion beside the failure** | *Should* and *actually*, together. Without it the App-bug / Test-script decision is a guess — see §3a |

---

## 3a. Acceptance criteria — AC1–AC7

**333 criteria, 1:1 with cases, no orphans either way.** 273 gherkin · 60 simple · 319 positive · 14 negative ·
`needs_review` **true on all 333**, rendered nowhere. Own API: `GET /api/platform/acceptance-criteria?app_project=…`.
Nothing below needs new data.

| # | Surface | Placement |
|---|---|---|
| **AC1** | Triage row | A **Should:** line above the *Why* — the **Then** clause for gherkin, the statement for simple, with a format badge |
| **AC2** | Focus queue *(direction B)* | Full **Given / When / Then** above the failure, at reading size |
| **AC3** | Kanban card *(direction D)* | Replaces the *Why* on the card face — **only one of the two fits** |
| **AC4** | Case page | Own block below the failure, above the steps. Gherkin renders as three labelled lines |
| **AC5** | Catalog | **Group by category**, sourced from the criterion. This is the correction above, made usable |
| **AC6** | Catalog gap bar | *333 criteria unreviewed* · *60 criteria in simple format* |
| **AC7** | Search | One box over name, case ID, error text **and** criterion text |

**Not proposed:** a fifth tab, a criterion editor, or a link out to the Knowledge acceptance-criteria explorer.
Read-only in v1 — the rule QG-179 set for the Request page.

**Why format matters.** Per the `nl-flow.js` contract, Given/When/Then parses into typed `navigate` and `check`
spec steps; a loose statement falls back to one untyped *"Primary flow"* blob with no checks. **60 cases are built
on that weaker footing** and nothing marks them.

**A second backlog.** `needs_review` on all 333 is a queue the size of triage asking a different question —
*is this the right thing to test?* Surfaced as a filter, not designed here. See **Q7**.

---

## 4. The consistency contract with the Request page

This is the part that must hold whichever visual direction wins. Each row is a pattern the Request work
already settled; Test cases should not re-answer any of them differently.

| Pattern | Settled by | Applied to Test cases as |
|---|---|---|
| **Route & deep link** | QG-165, QG-172 | `/cases?view=` for lists; `/cases/{case_id}?tab=` for a case |
| **Derived outcome** | QG-141 | Computed on read, raw `status` never shown. **Passed · Failed · Never run · Flaky** |
| **Header strip** | QG-173 | The health strip occupies that slot |
| **Grouped manifest** | QG-174 | By `feature`, collapsible, degrading to one *Unclassified* group — **and it will degrade, on 186 of 333** |
| **One-line purpose** | QG-168 | Same slot; on a failing case it carries the *Why* |
| **Gaps made visible** | QG-175 | Never run · unlabeled · near-duplicate · unclassified |
| **Round trip** | QG-176, QG-177 | Same, plus a back-link to the request via `quest_id` |
| **Keyboard** | QG-167 | Same bindings — j/k, Enter, Esc, Back |
| **Tokens** | Shipped 20 Aug | Identical. 3px radius, no shadows in dark, OS system font. Nothing is a capsule |

**One deliberate divergence.** The Request list **cut** the row checkbox and *Configure columns* — neither
existed on `/requests` and no batch endpoint backed them. On `/cases` both ship and a batch route exists.
**Keep them here.** Consistency means the same pattern where the same capability exists.

---

## 5. Recommended order

| # | Step | Cost | Why here |
|---|---|---|---|
| 1 | **Surface `agent_guess` as a suggested reason** | Low — field exists | Highest value per unit of work, and the only route from 331 unlabeled to a labelled catalog |
| 2 | **Why line on the row** | Low — field exists | Makes a failure list readable without opening every row. Also the shared row grammar steps 4–6 need |
| 3 | **Label or hide never-collected fields** | Low | Stops the UI asserting things that are not true — on the Dashboard as well as here |
| 4 | **Catalog health strip + gap bar** | Medium | Gives the catalog a total and names its own gaps |
| 5 | **Collapse repeat runs + request back-link** | Medium | `quest_id` is populated; the grouping is a read-side transform |
| 6 | **Near-duplicate band** | Medium | The only genuinely new computation, and the dedupe agent already exists |
| 7 | **Feature grouping** | **Blocked** | **Do not build until classification lands** — the tree would be 186 branches of one. Ship the *Unclassified* group and let it shrink |

**Not in scope, deliberately.** No *Danger zone* or delete on the row — that belongs on the case page,
below the fold. No coverage matrix — undrawable until `feature` and `category` carry real values. No
screenshot panel, AI-step counters or Allure link, because none is populated today.

---

## 6. Open questions

| # | Question | For |
|---|---|---|
| **Q1** | **Is triage anybody's job?** A faster control helps nobody if the task is unowned | PO / QA lead |
| **Q2** | **Does an accepted AI suggestion need an audit trail?** One click leaves no evidence a human read it. **Decide before 331 labels are applied** | PO |
| **Q3** | **Are the four reasons right?** *Unlabeled · Product bug · Test defect · Feature unavailable*. If the vocabulary is wrong, the decision controls change shape | PO |
| **Q4** | **What happens after a case is labelled?** A *Product bug* label raises no ticket, notifies nobody, changes nothing | PO |
| **Q5** | **What to do about the 32 near-duplicates?** Surface, block at generation, or leave. Policy, not build | PO |
| **Q6** | **Do nightly failures usually cluster?** Sizes M1. Needs a fortnight of history | Measurement |
| **Q7** | **Should `needs_review` get its own queue?** 333 unreviewed criteria is a real backlog, but a different job from triage and a fifth tab is a high price. Filter, or surface? | PO |
| **Q8** | **Who reviews an acceptance criterion?** `created_by` is `null` on all 333, so there is no candidate in the data | PO / QA lead |
| **Q9** | **Retire the case-level `category` field?** It disagrees with its own criterion on 333 of 333 | PO / dev |
| **Q10** | **Is 96% positive right?** 319 positive to 14 negative suggests generation is barely producing negative cases | PO |

---
---

# Appendix A — the 32 changes

Numbers match the red pins in the mockup. **Status** says what it costs: *Field exists* means the data is
already there and only rendering is needed.

## Screen 1 — Triage · `/cases?view=triage` · pins 1–15

| Pin | Change | Status | Why |
|---|---|---|---|
| 1 | Tabs renamed **Triage · Catalog · Runs** | Decided | The old names describe states, these name jobs |
| 2 | Runs moves onto `/cases?view=history` | Decided | Three tabs, one route, one deep-link contract |
| 3 | Catalog total always on screen | Field exists | Gives 105 failing a denominator. **No screen shows the total today** |
| 4 | Counts live in the tab strip | New | Switching tabs stops losing the numbers |
| 5 | Search covers error text | Field exists | `failure_summary` 50/50. Today the box is *ID or title…* and searches neither |
| 6 | Outcome filter, not status | New | One vocabulary across Requests and Test cases. **Never run** is new |
| 7 | Save this view | New | Replaces fixed counters with ones people choose |
| 8 | One distribution line | New | **Three of five counters read 0**; two of the rest say the same thing twice |
| 9 | An explicit sort | New | The list has no sort and no stated order. The case selected on load had last run **17 August** — a month old — while runs are nightly |
| 10 | **Why it failed, on the row** | Field exists | Reading a failure list should not require opening each failure |
| 11 | Provenance on the row | Field exists | `case_id`, `created_by`, `quest_id` all populated, all hidden or absent |
| 12 | **AI suggestion · Accept / Change** | Field exists | **The highest-value change on the page.** `agent_guess` 50/50, shown nowhere, 331 unlabeled |
| 13 | Outcome pill | New | Same four words as the filter and the Request list |
| 14 | Run strip and streak | **Needs data** | `recent_trend` is `[]` on all 333. Degrades to a single outcome until filled |
| 15 | Bulk bar on selection | New | Replaces the permanently greyed **Run (0)** in the header |

## Screen 2 — Catalog · `/cases?view=all` · pins 16–22

| Pin | Change | Status | Why |
|---|---|---|---|
| 16 | Health bar | Field exists | 333 / 216 / 105 / 12 in one line. **The tab shows no total and no aggregate today** |
| 17 | **Never run** as a first-class outcome | New | 12 cases have never executed. They render as `—` and cannot be filtered for |
| 18 | Group by, collapsible | **Degrades** | Ship it degraded — 186 of 220 feature values are truncated titles |
| 19 | *Worth your attention* gap bar | New | Four gaps the catalog can measure about itself, each a link that filters |
| 20 | Near-duplicate band · Keep one / Keep all | New | 14 groups, 32 cases. Reuses the verbs already on the review path |
| 21 | One honest **Unclassified** group | New | 186 groups of one is not grouping. One group of 186, labelled with its cause, is |
| 22 | Author and case ID on the row | Field exists | Replaces two dead columns — **Triage** reads `unlabeled` on 331 of 333, **Project** reads `aloha` on most |

## Screen 3 — Runs · `/cases?view=history` · pins 23–27

| Pin | Change | Status | Why |
|---|---|---|---|
| 23 | Collapse repeats | New | 50 runs cover **10 distinct cases**; five failed **eight nights each**. Today: fifty identical rows |
| 24 | The case name is the identity | New | Column 1 is a truncated run UUID; column 2 is a **raw UUID** when the case no longer resolves |
| 25 | Streak strip | New | *Failing since 8 Sep* and *failed once last night* must not look the same. Needs no new field |
| 26 | Back-link to the request | Field exists | `quest_id` 50/50. Closes the loop QG-147 / QG-149 exist to fix |
| 27 | *Not collected*, stated once | New | `failed_step` 0/50 · `screenshot_urls` 0/50 · `steps` 0/50 · `allure_launch_url` 0/50 · `telemetry_complete` false ×50 |

## Screen 4 — A case · `/cases/{case_id}?tab=` · pins 28–32

| Pin | Change | Status | Why |
|---|---|---|---|
| 28 | A case has a URL | New | Bookmarkable, pasteable. Same contract QG-165 gave a request |
| 29 | Breadcrumb and Previous / Next | New | A triager works a queue; returning to the list to pick the next case is one step too many |
| 30 | Why it failed, at the top | Field exists | Info currently opens on a slug, a timestamp and an empty box reading *No screenshot captured* |
| 31 | Failing step marked in place | Uses existing steps | Replaces the **FAILED STEP** field, populated 0/50 |
| 32 | Triage above the fold | Field exists | *Save triage* currently sits ~1.5 screens down, below the screenshot box and Feature & labels |

## Acceptance criteria — `AC1–AC7`, added 18 September

| Pin | Change | Status | Why |
|---|---|---|---|
| AC1 | **Should:** line on the Triage row | Field exists | Puts *should* directly above *actually*. **Without it the App-bug / Test-script call is a guess** |
| AC2 | Full Given/When/Then in the focus queue | Field exists | B has one case per screen and the most room of the four. Strengthens the direction that had the least context |
| AC3 | Criterion on the Kanban card face | **Trade-off** | A card fits ~14 words, so it displaces the *Why*. **Only one of the two fits** — a real cost to direction D |
| AC4 | Criterion block on the case page | Field exists | Live, the criterion renders **only on the Steps tab** — not on Info, where the failure and the triage control are |
| AC5 | Group by category, from the criterion | Field exists | Recovers the axis pin 18 wrongly called blocked. Also exposes **319 positive to 14 negative** |
| AC6 | Two more gap links | New | *333 criteria unreviewed* · *60 in simple format* — a second backlog the size of triage |
| AC7 | Search covers criterion text | Field exists | Finds every case asserting a behaviour, not every case whose title matches |

---

# Appendix B — the measurements

## B.1 Full table

| Measure | Value | Consequence |
|---|---|---|
| Cases in catalog | **333** | aloha 254 · harness 79. No screen shows this total |
| Distinct `feature` values | **220** | **186 are truncated case titles** (85%). 34 are real → **1.5 cases per value** |
| `case.category` | `default` ×333 | **Dead field.** The criterion carries the real one — **319 positive / 14 negative**, mismatched on all 333 |
| Acceptance criteria | **333**, 1:1 with cases | 273 gherkin · 60 simple · `needs_review` true on all 333 |
| `triage` | **331** unlabeled | Two labels applied in the catalog's lifetime |
| Last run | 216 passed · 105 failed · **12 never run** | Never-run has no home in the UI |
| Near-duplicate names | **14 groups / 32 cases** | One check written four ways sits as four cases |
| `agent_guess` | populated **50/50** | An agent guesses the triage reason every run. The UI never shows it |
| `failure_summary` | populated **50/50** | Ships as the *Why:* line — buried inside a case's Info tab |
| `quest_id` | populated **50/50** | The request back-link exists in the data |
| `created_by` | five people + an API token | Not shown by default; hidden behind *Configure columns* |
| `failed_step` | populated **0/50** | **FAILED STEP is a data gap, not a rendering bug** |
| `recent_trend` | `[]` on all 333 | Flakiness cannot be shown until this is filled |
| screenshots · steps · Allure | 0/50 each | Three panels that are always empty |
| `telemetry_complete` | `false` ×50 | The AI/Auto/AI-fallback zeros are **not measurements** |
| Runs sample | 50 runs across **10 distinct cases**; five failed 8 nights each | Executed history renders this as 50 identical rows |

## B.2 Method

**16 September 2026**, signed in as BA, read-only throughout. Nothing was run, saved, deleted or
re-triaged. Settings were not changed.

| Source | Used for |
|---|---|
| Live UI at `qops-harness.lab.gend.vn/cases?view=triage` and `?view=all`, and `/runs` | Layout, labels, counter values, panel ordering, filter contents |
| `GET /api/platform/cases?view=all` | 333 cases · 220 feature values · `category` · `triage` · `last_run` · `recent_trend` · `created_by` · near-duplicate grouping |
| `GET /api/platform/runs` (last 50) | `agent_guess` · `failure_summary` · `quest_id` · `failed_step` · `screenshot_urls` · `steps` · `allure_launch_url` · `telemetry_complete` · repeat-failure streaks |

**Method notes.**

- *Truncated title* is a heuristic: a `feature` value with **4 or more hyphens**. 186 of 220 matched.
  Hand-reading the remaining 34 confirmed them as genuine values (`auth`, `cash-forecast`, `risk`, …).
- *Near-duplicate* is a heuristic: case names normalised (lowercased, punctuation stripped, stop-words
  removed, tokens sorted) and grouped on exact match. **14 groups, 32 cases.** The largest holds four
  spellings of one check on the Pipeline Overview tab.
- The runs sample is the **50 most recent**, 8–16 September. It is not a random sample and should not be
  read as a long-run base rate.

**Negative evidence — checked and not found.**

- No catalog total is displayed on any Test cases screen.
- No sort control on the Triage list, and no stated ordering.
- No pagination control on Catalog; the table loads and scrolls.
- No link from a run to its case or its request anywhere in the UI.
- No screen anywhere states that a run failed at setup rather than at a test step.
- `agent_guess` appears in no rendered element on any of the three tabs.

**Identities.** Five people and an API token appear as `created_by` on the catalog. Per house rule 1 they
are referred to by role in this document and should be shown by role in any published mockup copy.
