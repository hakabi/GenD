# Triage page — four directions

**Owner:** BA · **Date:** 18 September 2026 · **Workstream:** `harness-ux` · **Project:** QG
**Status:** 🟡 **Draft for discussion. Not filed to Jira.**
**Published:** [Confluence QG / Harness_Triage_Four_Directions](https://gendvn.atlassian.net/wiki/spaces/QG/pages/557383681/Harness_Triage_Four_Directions) — 18 September 2026, with the mockup attached
**Mockup:** `Harness_Triage_Three_Directions.html` — four screens, both themes, pins `A1–A15` · `B1–B10` · `C1–C10` · `D1–D10`
**Parent:** `Harness_TestCases_Page_Mockup.md` — the whole Test cases page

> **Scope: Triage only.** Catalog and Runs are deliberately excluded; they are implemented later.
> All four directions do the same job — put a reason on a failing case — and differ in **what the unit of
> work is**: a row, a case, a selection, or a card.

> ### ⚠️ Added 18 September — the acceptance criterion
>
> The first draft of all four directions showed **what happened** and never **what should have happened**.
> That is the half of the triage decision that makes the decision possible. Added as **AC1–AC4** (§4a),
> one placement per direction. Nothing needs new data.
>
> Full recheck: [`Harness_TestCases_Acceptance_Criteria.md`](./Harness_TestCases_Acceptance_Criteria.md)

---

## 1. The decision in one line

**Build C, with A's row inside it. Ship B and D as modes on the same toolbar, not as competing pages.**

Only one of the four has to be a page. B and D both need a list behind them for search and comparison, and
both admit it (`B10`, `D10`). Treating all four as mutually exclusive is what would make this decision
expensive.

---

## 2. ⚠️ One assumption is carrying weight — and it is unverified

Direction **B** is built for someone sitting down to clear a long backlog. **Nobody has confirmed that is
how triage happens, because triage is not happening at all** — 331 of 333 unlabeled, two labels in the
catalog's lifetime. If the real pattern is *a few cases, reactively, when one blocks somebody*, B is
over-built and C is the safer answer.

Asked 18 September; answer was *don't know yet*. Treated as an open assumption throughout, and it is the
single question worth settling before choosing.

---

## 3. The four directions

| | Unit of work | Organising idea | Cost |
|---|---|---|---|
| **A · Annotated list**<br>*agreed 16 Sep, unchanged* | A row | One full-width list. Every row carries why it failed and a pre-filled label. Reading and deciding are the same motion | Medium |
| **B · Focus queue** | A case | The list disappears. One case fills the screen; the AI's guess is pre-selected so `Enter` accepts and advances | High |
| **C · Split workbench** | A selection | Today's list-plus-detail, repaired: the list becomes scannable, the panel leads with the decision | **Low** |
| **D · Kanban board** | A card, or a column | Four reason-columns. *Sort by AI suggestion* deals the backlog into them as ghost cards, so the work is confirming three piles | Medium |

| | Best for | Weakness |
|---|---|---|
| **A** | Understanding failures, not just clearing them — and reusing one row on Catalog and a request's Cases tab | Tall rows; ~6 fit on screen, so 104 is a long scroll |
| **B** | Clearing a backlog. Nothing here is faster per case | No comparison, no overview, no search. Bets entirely on an unobserved habit, and `Enter`-to-accept **manufactures wrong labels at speed if the agent is often wrong** |
| **C** | Shipping soon with no retraining. Fixes the two worst things on the live page — a blind list, and a decision buried a screen and a half down | Panel takes ~60% of the width, so the list stays narrow and the *Why* clamps to two lines |
| **D** | Making the backlog undeniable, teaching the reasons spatially, and a shared team screen. With `D5`, fastest to clear 104 in one sitting | The metaphor overpromises (§5). Cards clamp the *Why* hardest, dragging is the slowest input, and **`Confirm all` writes 61 labels in one click** |

---

## 4. Comparison

| | A · List | B · Queue | C · Workbench | D · Board |
|---|---|---|---|---|
| **Unit of work** | A row | A case | A selection | A card, or a column |
| **Cases on screen** | ~6 | 1 | ~8 listed, 1 open | **~16 across four columns** |
| **Input per label** | 2–3 (click Accept) | **1 keystroke** | 1–2 | A drag (~2–3s), or **one click per column** via `D5` |
| **Clearing 104 in one sitting** | Slow — long scroll | Fastest per case | Moderate | **Fastest overall**, deal-and-confirm |
| **Evidence shown per case** | Full *Why* sentence | **Full *Why* + all steps** | *Why* clamped to 2 lines, full in panel | *Why* clamped hardest (~14 words) |
| **Acceptance criterion** | `AC1` **Should:** line | `AC2` **full Given/When/Then** | `AC4` full text in panel | `AC3` replaces the *Why* — **only one fits** |
| **Finding a specific case** | Search and scan | Must exit the queue | Search, then the list | Search filters all columns |
| **Comparing two cases** | Both visible | Not possible | One at a time | Side by side across columns |
| **Seeing the backlog whole** | A number | A progress bar | A number | **The shape of the board** |
| **Retraining needed** | Some | **Significant** | **None** | Some — familiar metaphor |
| **Needs new data** | None | None | None | None |
| **Reusable elsewhere** | **Row serves Catalog and a request's Cases tab** | Triage only | Panel serves the case page | Triage only |
| **Depends on the volume assumption** | No | **Yes — entirely** | No | Partly |
| **Accessibility / keyboard** | Standard | Keyboard *is* the design | Standard + J/K | Drag needs a keyboard equivalent (`D9`) |
| **Build cost** | Medium | High | **Low** | Medium |
| **Biggest risk** | Long scroll at 104 | Built for a session nobody has | Split-pane speed ceiling | **`Confirm all` writes 61 labels in one click** |

**None of the four needs new data.** `agent_guess` and `failure_summary` are populated 50/50 today. The run
strip in A and C needs `recent_trend`, which is `[]` on all 333 — degrade to a single outcome until filled.

---

## 4a. The acceptance criterion — AC1–AC4

**The worked example.** *"the Details tab rendered, but the calendar control never mounted"* — **App bug or Test
script?** Unanswerable. Add the criterion — *"Then the calendar icon is displayed to the right of the Settlement
Date field"* — and it is decidable: a genuine requirement means the app is at fault; an over-specified criterion
means the test is. **The Why is what happened; the criterion is what should have happened.**

**333 criteria, 1:1 with cases**, own API. 273 gherkin · 60 simple · 319 positive · 14 negative ·
`needs_review` **true on all 333**, rendered nowhere. Nothing below needs new data.

| | Placement | Note |
|---|---|---|
| **AC1** · A and C rows | A **Should:** line above the *Why* — **Then** clause for gherkin, statement for simple, with a format badge | Clamped to one line |
| **AC2** · B | Full **Given / When / Then** above the failure, at reading size | **Strengthens B** — the direction with the least context becomes the one with the most |
| **AC3** · D | Replaces the *Why* on the card face | **A real cost to D: only one of the two fits.** Every other direction shows both |
| **AC4** · C panel | Full text below the decision bar, above the failure and the steps | Panel reads *decide → should → actually → where* |

**Why the format badge is not decoration.** Per the `nl-flow.js` contract, Given/When/Then parses into typed
`navigate` and `check` spec steps; a loose statement falls back to one untyped *"Primary flow"* blob with no checks.
**60 of 333 cases are built on that weaker footing** and nothing marks them.

**A second backlog none of the four addresses.** `needs_review` is true on all 333 — a queue the size of triage,
asking a different question: *is this the right thing to test at all?* Not designed here; surfaced as a Catalog
filter. See **Q5**.

---

## 5. Recommended order

| # | Step | Reasoning |
|---|---|---|
| 1 | **Ship C** | Every element exists; the work is reordering and repair. No retraining, and it can go out while the volume question is open |
| 2 | **Use A's row as C's list item** | One row component, built once, used on Triage, Catalog and a request's Cases tab. In a wide window C's list widens to A's full-width row and the panel becomes an overlay — **A is C at a different breakpoint**, not a different product |
| 3 | **Add the view switch: List · Board · Focus** | Three views over the same filtered set. B and D each cost a button rather than a rebuild, and usage says which deserves investment. **Build the switch before either view** |
| 4 | **Build `D5` *Sort by AI suggestion* first, whichever view wins** | The strongest single idea across all four, and **not tied to the board** — deal-and-confirm works on a list too. The only mechanism here that turns 104 decisions into three |
| 5 | **Make *Review* the primary, not *Confirm all*** | One click writes 61 labels. Until agreement is measured, the column should open as a checklist |
| 6 | **Measure agreement before trusting one-click accept** | High agreement justifies `Enter`-to-accept and Confirm-all. **Low agreement means the suggestion should not be pre-selected at all** — in any of the four |

### If the board appeals, ask for the other version of it

D as drawn puts **classifications** in columns, and classifications do not flow — nothing moves between the
three right-hand columns except to correct a mistake. A board whose columns are **workflow states** —
*Needs triage → Triaged → Raised as a bug → Won't fix* — with the reason as a card field behaves like a
board, and answers the question none of these four screens does: **what happens after a case is labelled.**
Not drawn. Say so and it becomes **D2**.

---

## 6. Open questions

| # | Question | Blocks |
|---|---|---|
| **Q1** | **Is triage anybody's job?** None of the four helps if no one is expected to do it | Choosing at all |
| **Q2** | **Does an accepted suggestion need an audit trail?** One keystroke leaves no evidence a human read anything. **Decide before 331 labels are applied** | `B6`, `C9`, `D6` |
| **Q3** | **Are the four reasons right?** *Unlabeled · Product bug · Test defect · Feature unavailable*. If the vocabulary is wrong, the decision controls change shape | All four |
| **Q4** | **How many cases in one sitting?** *Don't know yet*, 18 Sep. Decides whether B is worth building past a mode | B |
| **Q5** | **Should `needs_review` get its own queue?** 333 unreviewed criteria is a backlog the size of triage, asking a different question. Filter, or its own surface? | PO |
| **Q6** | **Who reviews an acceptance criterion?** `created_by` is `null` on all 333, so there is no candidate in the data | PO / QA lead |

---
---

# Appendix A — the change registers

Numbers match the red pins in the mockup. **Status** says what it costs: *Field exists* means the data is
already populated and only rendering is needed.

## A · Annotated list — `A1–A15`

Unchanged from the agreed mockup; full write-ups in
`Harness/Documents/03_Mockups/Harness_TestCases_Page_Mockup.md` Appendix A, screen 1.

`A1` tab renames · `A2` Runs onto `/cases` · `A3` catalog total on screen · `A4` counts in the tab strip ·
`A5` search covers error text · `A6` Outcome not status · `A7` saved views · `A8` one distribution line
replacing five counter cards · `A9` explicit sort · `A10` *Why* on the row · `A11` provenance on the row ·
`A12` AI suggestion with Accept / Change · `A13` Outcome pill · `A14` run strip and streak ·
`A15` bulk bar on selection.

## B · Focus queue — `B1–B10`

| Pin | Change | Status | Why |
|---|---|---|---|
| B1 | Progress, and the pace you are working at | New | A backlog with no visible end does not get cleared. **Only earns its place if people work in sessions** |
| B2 | One case, no list | New | Removes the two costs a list imposes on a decision: choosing which row to look at, and re-finding your place. **Trade-off: you cannot compare, and 32 cases sit in 14 near-duplicate groups** |
| B3 | *Why* at reading size | Field exists | The evidence the decision rests on, at 15px instead of compressed into a row |
| B4 | Where it broke — all steps, failing one marked | Uses existing steps | *Three steps worked and the fourth did not* is what separates a test-script defect from an app bug. Derived from the step list, not `failed_step` (0/50) |
| B5 | Three buttons, one pre-selected | Field exists | Makes the decision the biggest thing on the page and teaches the vocabulary while it is used |
| B6 | `Enter` accepts and advances | New | Reduces a labelled case to **read → press Enter**. **Risk: makes agreeing effortless and disagreeing deliberate** |
| B7 | *Others like this* — apply to all | New | The escape hatch from one-at-a-time. Without it, B makes you decide the same thing four times |
| B8 | Undo, and what you just did | New | At one keystroke per case, mistakes happen. Cheap undo is what makes fast input safe |
| B9 | Skip | New | Without it, one hard case blocks the session. *Skipped* is also useful data |
| B10 | Exit to list | New | Queue mode cannot be the only way in. **Consequence: B is most honestly a mode on top of A or C** |

## C · Split workbench — `C1–C10`

| Pin | Change | Status | Why |
|---|---|---|---|
| C1 | Distribution line replaces the five cards | Same as `A8` | Three of today's five counters read 0 and take the full width above the fold |
| C2 | The list row becomes scannable | Field exists | Lets a reader pick *which* case to open. **Today the second line is a truncated copy of the title on 85% of cases** |
| C3 | Position, and J / K | New | Gives C most of B's rhythm at none of B's cost. Same bindings as QG-167 |
| C4 | The decision comes first | New | **Today *Save triage* sits ~1.5 screens down**, below the screenshot box and Feature & labels |
| C5 | *Why* promoted above everything | Field exists | Info currently opens on a slug, a timestamp and an empty box reading *No screenshot captured* |
| C6 | Steps on Info, failing step marked | Uses existing steps | Reading the failure and seeing where it happened should not be two tabs. Replaces **FAILED STEP** (0/50) |
| C7 | Empty fields folded away | New | Reclaims the top of the panel and stops a `0` reading as a measurement |
| C8 | Feature & labels demoted | New | **The live page already carries the note *"Catalog tags for grouping (not triage Reason)"*.** A caption that exists to prevent a confusion is evidence the layout causes it |
| C9 | One primary action | Field exists | Removes the select-then-save two-step. Today two save buttons sit in the panel for two unrelated things |
| C10 | Focus mode | New · optional | Makes B a **mode** rather than a competing page, so the volume assumption can be tested without betting the design on it |

## D · Kanban board — `D1–D10`

| Pin | Change | Status | Why |
|---|---|---|---|
| D1 | Columns are the four reasons | New | Makes the vocabulary spatial. **But see §5 — a reason is a classification, not a stage** |
| D2 | Unlabeled is the inbox, at full size | New | The imbalance is the message. One full column beside three empty ones states the problem more plainly than any chart |
| D3 | The card — name, *Why*, dot, streak | Fields exist | Enough to decide without opening anything. **Cost: the *Why* clamps to ~14 words against A's full sentence** |
| D4 | Drag to label | New | The gesture and the decision are the same action. **Slower than it feels — ~2–3s and needs aim, against B's sub-second keystroke** |
| D5 | **Sort by AI suggestion** | Field exists | **What makes the board viable at 104.** The work becomes three reviews, and each column is a set of cases sharing a judgement — easy to sanity-check as a group |
| D6 | Ghost cards, and *Confirm all* | New | Separates *the machine proposed this* from *a human agreed*, visually, before anything is written. **`Confirm all` on 61 is one click that writes 61 labels** |
| D7 | Column counts and the 30-day delta | New | Distinguishes *nothing is an app bug* from *nobody has classified anything*. Today both read 0 |
| D8 | The column does not pretend to hold 104 | New | Virtual scroll, with the true size stated when four cards are on screen |
| D9 | Keyboard alternative to dragging | New | Drag-only is an accessibility failure and slow for volume |
| D10 | Filters scope the board, not a list | Same as A–C | **Consequence: like B, D needs a list behind it — so D is also most honestly a mode** |

---

# Appendix B — the numbers all four are designed against

Measured live on **16 September 2026**, signed in as BA, read-only throughout. Method and negative evidence
in `Harness/Documents/03_Mockups/Harness_TestCases_Page_Mockup.md` Appendix B.

| Measure | Value | Relevance to this decision |
|---|---|---|
| Failing cases | **105** | The size of the queue all four are designed to clear |
| Unlabeled among them | **104** | The work |
| Catalog unlabeled | **331 of 333** | Two labels in the catalog's lifetime — the reason Q1 blocks everything |
| `agent_guess` | populated **50/50** | Powers `A12`, `B5`, `C4` and `D5`. Populated today, rendered nowhere |
| `failure_summary` | populated **50/50** | The *Why* line in all four directions |
| `recent_trend` | `[]` on all 333 | The only new-data dependency: run strips in A and C degrade until filled |
| `failed_step` | populated **0/50** | Why B4 and C6 derive the failing step from the step list instead |
| Near-duplicate groups | **14 groups / 32 cases** | The cost of B2 — one-at-a-time cannot see them |
| Oldest untouched failure | **31 days** | Feeds `D2` and the default sort in `A9` |
