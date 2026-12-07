# Acceptance criteria on the Test cases page — recheck and placement

**Owner:** BA · **Date:** 18 September 2026 · **Workstream:** `harness-ux` · **Project:** QG
**Status:** 🟡 **Draft. Not filed to Jira.**
**Supplements:** `Harness_TestCases_Page_Mockup.md` · `Harness_Triage_Four_Directions.md`
**Trigger:** BA observed that acceptance criteria matter on the Request page but are near-absent from the Test cases proposal.

> **The observation was correct.** Acceptance criteria appear **once** in the whole Test cases mockup — a section
> on the case page — and **not at all** in any of the four Triage directions. That is a real gap, and rechecking
> the live system shows it is a bigger one than it looked.

---

## 1. ⚠️ Correction — I got `category` wrong

Both published documents say the second grouping axis is empty:

> *"`category` is `default` ×333 — the second grouping axis is empty"*

**That is true of the case record and false of the system.** The real classification lives on the acceptance
criterion, one level down.

| Field | Value | |
|---|---|---|
| `case.category` | `default` on **333 of 333** | Dead field |
| `acceptance_criterion.category` | **positive 319 · negative 14** | The real one |
| Mismatch | **333 of 333** | Every case disagrees with its own AC |

There **is** a category axis. It is thin — two values, 96/4 — but it exists, it is populated on every case, and
the Catalog can group by it today. Pin 18 in the mockup (*Group by — degrades*) needs revising, and the
statement that category grouping is blocked should be withdrawn.

---

## 2. What the recheck found

Acceptance criteria are **first-class objects with their own API**, not a text field on a case.
`GET /api/platform/acceptance-criteria?app_project={aloha|harness}`

| Measure | Value | Consequence |
|---|---|---|
| Total acceptance criteria | **333** | Exactly one per case |
| Mapping | **1:1, perfectly clean** | 0 orphan ACs, 0 cases without an AC, 0 ACs covering more than one case |
| `format` | **273 gherkin · 60 simple** | 82% carry Given/When/Then; all 273 have all three parts populated |
| `category` | **319 positive · 14 negative** | The axis §1 says was missing |
| **`needs_review`** | **`true` on all 333** | **Not one acceptance criterion has ever been reviewed** |
| `feature` on the AC | empty string | Populated on the case, not the AC |
| `bindings` | `[]` on all | Unused |
| `created_by` / `updated_by` | `null` | No authorship recorded |

**Two un-worked queues, not one.** The proposal so far treats *331 cases unlabeled* as the backlog. There is a
second one of the same size, and it is a different job:

| Queue | Size | The question it asks |
|---|---|---|
| **Triage** | 331 unlabeled | *Why did this fail?* |
| **AC review** | **333 unreviewed** | *Is this the right thing to test at all?* |

---

## 3. Why this is not cosmetic — it breaks the Triage decision

A triager choosing between **App bug** and **Test script** is asking one question:

> *Did the application fail to do the right thing, or did the test check the wrong thing?*

**That question cannot be answered from the failure alone.** Take the live example in every mockup:

> **Why:** the Details tab rendered, but the calendar control never mounted — the locator resolved to zero nodes
> after a 30s wait.

App bug or test script? Unanswerable. Now add the criterion:

> **Should:** *Then the calendar icon is displayed to the right of the Settlement Date field.*

Now it is decidable. If that is a genuine requirement, the app is at fault. If the criterion over-specifies —
the icon moved, or was never required — the test is at fault.

**The Why is what happened. The AC is what should have happened. A triager needs both, and all four directions
gave them only one.** This is the gap.

---

## 4. Where it should appear

Mirroring **QG-179** on the Request page, which established: *the strip is which request · the manifest is what came
out · the criteria are what it was supposed to produce.* The same three-part split applies to a case.

| # | Surface | Placement | Behaviour |
|---|---|---|---|
| **AC1** | **Triage row (A) and list item (C)** | A second line directly under the *Why*, prefixed **Should:** | One line, clamped. Gherkin renders its **Then** clause; simple renders the statement. The pair reads *should / actually* |
| **AC2** | **Focus queue (B)** | Above the *Why*, at the same size | Full Given/When/Then when the format is gherkin. In B there is room, and the decision is the whole page |
| **AC3** | **Kanban card (D)** | Replaces the *Why* on the card face | A card fits ~14 words; the AC is the more decision-relevant half. *Why* moves to the expanded card |
| **AC4** | **Case page** | Its own block **above** the steps, below the failure callout | Full text. Gherkin renders as three labelled lines, not a paragraph |
| **AC5** | **Catalog** | A **Category** group-by option, sourced from the AC | positive / negative. This is §1's correction made usable |
| **AC6** | **Catalog gap bar** | Two new links | *333 acceptance criteria unreviewed* · *60 criteria in simple format* |
| **AC7** | **Search** | Include AC text in the one search box | Lets a reader find every case asserting a given behaviour, not just matching a title |

**Not proposed:** a fifth tab, an AC editor, or a link out to the Knowledge acceptance-criteria explorer. Read-only
everywhere in v1, matching QG-179's rule for the Request page.

### Format matters, and should be visible

A **simple**-format criterion is a weaker artefact than a **gherkin** one — per the `nl-flow.js` parser contract,
Given/When/Then parses into typed `navigate` and `check` spec steps, while a loose statement falls back to one
untyped *"Primary flow"* blob with no checks. **60 cases are built on that weaker footing.** Mark them in the
Catalog rather than hiding the distinction.

---

## 5. Recommendation

**Add AC1 and AC4 to whichever Triage direction is chosen — they are not optional.** Without the criterion the
App-bug / Test-script decision is a guess, and a page that asks for a guess will keep producing 331 unlabeled cases.

Then, in order:

| # | Step | Cost |
|---|---|---|
| 1 | **AC1 — `Should:` line on the row** | Low. The field is populated on all 333 |
| 2 | **AC4 — AC block on the case page**, above the steps | Low |
| 3 | **AC6 — the two gap links** | Low |
| 4 | **AC5 — group by category** from the AC | Low. Withdraws the "blocked" note on pin 18 |
| 5 | **AC7 — search covers AC text** | Low |
| 6 | **AC2 / AC3** — direction-specific, build with whichever wins | Medium |

---

## 6. Open questions

| # | Question | For |
|---|---|---|
| **Q7** | **Should `needs_review` get its own queue?** 333 unreviewed criteria is a real backlog, but it is a different job from triage and a fifth tab is a high price. Filter, or surface? | PO |
| **Q8** | **Who reviews an acceptance criterion?** The same person who triages, or the person who raised the request? `created_by` is `null` on all 333, so there is currently no candidate in the data | PO / QA lead |
| **Q9** | **Should the case-level `category` field be retired?** It disagrees with its own AC on 333 of 333 records. Two fields with the same name and different answers is worse than one | PO / dev |
| **Q10** | **Is 96% positive right?** 319 positive to 14 negative suggests generation is barely producing negative cases. That is a generation question, not a UI one — but the Catalog will make it visible | PO |

---

# Appendix — method

**18 September 2026**, signed in as BA, read-only. Nothing written, run or changed.

| Source | Used for |
|---|---|
| `GET /api/platform/acceptance-criteria?app_project=aloha` | 253 criteria |
| `GET /api/platform/acceptance-criteria?app_project=harness` | 80 criteria |
| `GET /api/platform/cases?view=all` | 333 cases, for the 1:1 join and the category mismatch |
| `GET /api/platform/cases/{case_id}` | The per-case `catalog.acceptance_criterion` object — richer than the list endpoint |

**Fields on an acceptance criterion:** `ac_id` · `app_project` · `format` · `category` · `statement` ·
`given_text` · `when_text` · `then_text` · `needs_review` · `created_at` · `updated_at` · `created_by` ·
`updated_by` · `feature` · `bindings` · `test_case_ids`.

**Negative evidence — checked and not found.**

- No acceptance criterion appears on the Triage list, the Catalog table, or any run row.
- On the live case panel the criterion appears **only on the Steps tab**, above the step list — not on Info, where
  the failure and the triage control are.
- `needs_review` appears in no rendered element anywhere in the UI.
- No endpoint found for reviewing or approving a criterion; `/api/platform/ac`, `/api/platform/ac-explorer` and
  `/api/platform/knowledge/ac-explorer` all return 404. The Knowledge sidebar has an **Acceptance criteria** link
  per project (`?view=ac-explorer`), which was not opened in this pass.
- `bindings` is `[]` on all 333; its purpose is unknown and was not investigated.
