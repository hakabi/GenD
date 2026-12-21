# Session handoff — KS-1311 shared scenario across Cash Forecast, Equity Beta and Risk

> **Ticket:** [KS-1311](https://gendvn.atlassian.net/browse/KS-1311) · parent [KS-1241](https://gendvn.atlassian.net/browse/KS-1241) · context pack `aloha-ui-rewrite`
> **Sessions:** 2026-12-09, 2026-12-10, written up 2026-12-11
> **v1** = `workbench-app.lab.gend.vn` · **v2** = `aloha-v2.lab.gend.vn` · sandboxes only
> **Read this first.** The working recommendation is in §2. The lab evidence is in §4. Do not re-walk the three models unless a decision in §6 changes.

---

## 1. What this session did

| # | Work | Result |
|---|---|---|
| 1 | Read KS-1311 against live v1 and v2 | Feasible on the existing cash-forecast flow set. No new store. |
| 2 | Built a local simulation of only this feature | `Harness/Documents/06_Agent_Drafts/mockups/2026-12-09_ks-1311-shared-scenario/KS-1311_shared-scenario-flows.html` |
| 3 | Added interactions on that page | Tabs, New scenario, Save, the scenario list, Open, Copy, Delete scenario, Delete fund, Add date, Delete date, search, Reset sample. Saves stay in this browser. |
| 4 | Answered how v1 sets Equity Beta | Book beta is calculated. A typed beta exists on Cash Forecast and inside Scenario Test → Add/Edit Funds. |
| 5 | Re-tested v1 and v2 against the ten points from the dev discussion | Plan: `Harness/Documents/06_Agent_Drafts/plans/2026-12-10_ks-1311-shared-scenario_plan.md` |
| 6 | Rechecked the Cash Forecast beta box after the BA said it was grey | Corrected. A Solovis fund fills beta and the box is disabled. |

Nothing was saved, run, calculated, or deleted on the lab. Unsaved test rows (Teng Yue, then Citadel) were removed. **Bi Haka C3** was left as Bihaka 1a and Bihaka 1b.

## 2. Recommendation — keep the three screens, share the flow rows

One dialog with every model's fields is the problem. Cash Forecast, Equity Beta, and Risk already do different jobs.

A shared flow row is one cash transaction:

- fund (Solovis id, or a typed name)
- amount in $ millions
- cash settlement date
- effective date
- transaction type
- include in model

The same fund may have many rows, including two on the same day. Do not merge them into one line. Equity Beta and Risk show the **sum** of those rows in Scenario Flows.

| Screen | The analyst edits | Stays read-only on that screen |
|---|---|---|
| Scenarios (v2 library) | Open, copy, share, delete the set | No fund grid. No default book. |
| Cash Forecast | The flow rows. Beta only when the name is not in Solovis | Tracking error, benchmark, short, alpha |
| Equity Beta → Scenario Test | Scenario flows on the cash lines. Beta only for a fund that is not already on the book | Class beta, expected beta, NAV |
| Risk → Scenario Testing | Scenario flows, tracking error, benchmark, short, alpha, for the as-of date | Cash dates and transaction type |

**Ready badges, not one required-field list:**

- **Cash-ready** — every included row has amount, both dates, and a type.
- **Beta-ready** — every fund on the set has a beta (from the book, or typed because the name is new).
- **Risk-ready** — every fund on the set has tracking error, a benchmark, short, and alpha.

A set may be saved before it is ready. A field the open screen does not collect stays empty. It is not defaulted to 0, High, or a benchmark.

## 3. How to continue in a new chat

```text
Continue KS-1311. Read @Aloha Modernization/01_UI_Rewrite_KS-1102/Claude Session Handoff 2026-12-11.md first.
Do not retest v1 unless I ask. Do not Save, Run, Calculate Impact, or Delete on the lab.
```

| Need | Also read |
|---|---|
| The recommendation, the ten answers, and the lab notes | `Harness/Documents/06_Agent_Drafts/plans/2026-12-10_ks-1311-shared-scenario_plan.md` |
| The clickable simulation | `Harness/Documents/06_Agent_Drafts/mockups/2026-12-09_ks-1311-shared-scenario/KS-1311_shared-scenario-flows.html` |
| Cash Forecast field rules (KS-963, 16 Jun 2026) | `Jira Ticket/adf_restore/KS-963_description.md` |
| Earlier parity handoff | `Claude Session Handoff 2026-12-01.md` in this folder |

## 4. What the lab showed — 2026-12-10

As-of on Total Endowment and Scenario Test: **12/09/2026 16:01 HST**. Equity beta headline **0.743**. Risk **13.9%**.

### Cash Forecast → Hypothetical Flows

Loaded set: **Bi Haka C3**. Columns: Include in Model, Fund, Beta, Amount ($ Millions), Cash Settlement Date, Effective Date, Transaction Type, Clone, Remove.

| Row | Beta | Amount | Settlement | Effective | Type | Beta box |
|---|---|---|---|---|---|---|
| Bihaka 1a | 0.01 | 51 | 07/21/2026 | 07/21/2026 | Trade Order | Editable. Typed name. |
| Bihaka 1b | 0.01 | 6 | 06/16/2026 | 06/18/2026 | Trade Order | Editable. Typed name. |

- The fund search lists Solovis funds (marked **S**) and still offers **+ Add New Fund**. KS-963 said that menu item was removed. It is still on the lab.
- A new row starts at beta 0, amount 0, type Trade Order, dates empty. **Save Flows** and **Calculate Impact** stay disabled until the row has a fund, an amount, both dates, and a type. Adding the row marks the set **Unsaved**. Removing it clears Unsaved.
- Selecting the fund **from the suggestion row** (the label under the **S**), not from the text the box already shows:
  - **Citadel Kensington Global Strategies Fund Ltd.** → beta **0.24**, input `disabled = true`. The box is grey and cannot be typed.
  - The code path is `onSelectFundForFlow`: beta comes from the fund, rounded to 2 decimals, and the template sets `disabled` when `fundSource === "solovis"`.
- Two rows of **Teng Yue Partners Offshore Fund, L.P.** stayed two rows. The grid does not add the amounts together.
- Transaction types in the dropdown: Trade Order, Capital Call, Distribution, Trust Draw.

### Cash Forecast → Details

Filter off: **85** real transactions, page size 50. Columns: Investment, Asset Class, Trade Type, Category, Settlement Date, Effective Date, Amount, Beta, Beta Contribution, Beta Impact ($). Bihaka is not in that list.

**Hypothetical Flows** checked, then Apply Filters: **No transactions found.** Calculate Impact was not clicked, so this is not yet a filed bug. The "about 40 real transactions plus the manual funds" description does not match this load.

### Equity Beta = v1 Scenario Test

Buttons on the lab: **Print**, **Add/Edit Funds**. The heading is Test Scenario Input. This screen has no scenario picker, no Calculate Scenario, and no Reset Flows.

The book is display: Beta, Expected Beta, Current NAV/MV, Scenario NAV, percents. Absolute Return beta **0.306**. **Scenario Flows** is an input only on the cash child lines (10 boxes). Class rows are not inputs.

Add/Edit Funds starts empty. **Add more Funds** inserts one row: asset class **Absolute Return**, fund name is a plain text box (no Solovis search), beta **0.00**, current NAV and scenario NAV shown as 0.00, scenario flows **0.00**. Closed without Save. HTML `required` is not set on those inputs.

### Risk

| Tab | What is required on the label | What the screen actually holds |
|---|---|---|
| Output | Nothing to type | Calculated table. Equity - Beta weight 71.67%. Total FAD risk 13.87%. |
| Parameters | **As of Date** *, **Cash Index** * | The rest is filled (Equity expected return 0.05, risk 0.15). Benchmark As of Date has no asterisk. Dates to Exclude is empty. Save Params, Load Default Params, Run — not clicked. |
| Scenario Testing | **As of Date** * only | One draft: **Historical Scenario As of 2026-12-09**. Flags: No Benchmark, Short Account, Change Funds, Manual Funds. Reset, Save, and Run are enabled. Delete is disabled until a draft exists. |

Plus (add a manual fund) is on **Absolute Return, Fixed Income, and Total Cash**. Private Equity, Public Equities, and Real Assets have no plus.

A held fund, 59 North Partners, LP: scenario flow input 0.00, tracking error input **0.140**, benchmark link **70% FTSE 3 Month T-Bill, 30% Russell Midcap**, short checkbox unchecked, alpha dropdown **Low** and enabled. Those four are already on the book. They are not blank fields the analyst must fill before the row exists. They matter when the fund is a **new name** and Risk is run.

### v2 the same afternoon

- `/models/scenarios` is a library only: Private, Shared by me, Shared with me. Nothing open says to pick a scenario. **There is no default book on this page.**
- Equity Beta → Scenario Test with **Select a scenario…** still shows the book (Absolute Return 0.306, same as-of as v1), plus Reset Flows and Add/Edit Funds.
- Risk → Scenario Testing with **Select a scenario…** still shows the book (tracking error, benchmark, alpha Low already filled).

So point 1 is true of the **Scenarios library**. It is not true of the Equity Beta or Risk model tabs.

## 5. The ten points from the dev discussion

| # | Point | What to do with it |
|---|---|---|
| 1 | v2 Scenarios has no default book; it only loads old flows | Leave the book on Equity Beta and on Risk. The library lists saved sets. Do not rebuild the book there. |
| 2 | How Equity Beta applies to a shared flow | The flow amount is the scenario flow. Class beta stays calculated. A new fund's beta is the one number stored on the flow. Equity Beta does not collect dates or tracking error. |
| 3 | Add the same Solovis fund twice | Two rows. Two transactions. Equity and Risk display the sum. Do not collapse to one fund line on the editor. |
| 4 | Cash Forecast and Equity Beta both set beta | Corrected after the recheck. Cash Forecast **locks** beta for a Solovis fund and **opens** it for a new name. Scenario Test's book beta is display. Add/Edit Funds has a second beta box that defaults to 0. Store beta once. Type it only for a new name. |
| 5 | Why one fund can have many transactions on one day | Each row has its own amount, two dates, and a type. Merging them would hide a capital call next to a trade. |
| 6 | Risk saves a whole dated table; Cash Forecast does not need a benchmark | Keep both saves. Do not invent a benchmark on a cash row. Do not require cash dates on a risk row. |
| 7 | Which Risk Dashboard fields are required besides benchmark | Output: none. Parameters: As of Date and Cash Index. Scenario Testing: As of Date. Tracking error, benchmark, short, and alpha are prefilled on held funds and are not marked with an asterisk. |
| 8 | Scenario Test requires Beta and Scenario Flows, shared by all three | The screen does not mark them required. Class beta is display. Scenario flows start at 0 on the cash lines. Amount is what makes a flow row real. Beta is required only for a non-Solovis name. |
| 9 | Details saves only from the Dashboard, and is daily transactions plus manual funds | Details showed the daily book (85 rows) and did **not** show Bihaka. The hypothetical filter returned no rows. Confirm only after someone is willing to click Calculate Impact. |
| 10 | Are settlement and effective required once the models are merged | Required for **Cash-ready**. Allowed to stay empty for Beta-ready and Risk-ready. A new cash row cannot be saved while the dates are empty. |

## 6. Decisions still open

| # | Proposal already written | Who |
|---|---|---|
| 1 | Two rows of one Solovis fund stay two transactions. Equity and Risk show the sum. | PO |
| 2 | Beta is edited only for a non-Solovis name, and only in one box. | PO |
| 3 | Settlement and effective are required for Cash-ready, and may stay empty for the other two badges. | PO |
| 4 | Details → Hypothetical Flows should list the selected set. Today it returns none. Do not file that until Calculate Impact is run on purpose. | BA |
| 5 | A save from one model writes only that model's fields and leaves every other field as it already is, including empty on a new fund. The simulation assumes yes. KS-1311 is written that way. | PO, if anyone still wants a default |

## 7. KS-1311 as understood on 2026-12-09 — recheck Jira before filing anything

Not re-read on 2026-12-11.

- Task, To Do, High, under KS-1241. Labels included aloha, aloha-v2, backend, v2-parity.
- PO decision 2026-12-04 (KS-1228 part B, KS-1308): Cash Forecast, Equity Beta, and Risk add a fund through one Add Flow dialog, and Risk add / clone / remove saves into the shared scenario.
- API shape discussed: `PUT /cash-forecast/flow-sets/:id`. No new endpoint. Backend PR 165 and frontend PR 137 were called ready for review and were **not** on the sandbox yet.
- Related: KS-1228 (one dialog, library groups), KS-1308 (Risk add / clone / remove), KS-1227 (benchmark list with beta and exposure). v1 weights need not sum to 100.
- Owner edits. A viewer of a shared set cannot change it. The per-owner scenario limit still applies.

The "one Add Flow dialog" in that PO line is the part this session argues against. Take §2 back to the PO before anyone builds a single form with every field.

## 8. Local simulation — what it already does

Open the HTML from disk. It is fake data, both themes, Aloha dark tokens. It is not the sandbox.

- Tabs and the sidebar: Scenarios, Cash Forecast, Equity Beta, Risk.
- **+ New scenario** asks for a name, a fund, and an amount, then the list shows that row.
- **Open** goes to Cash Forecast. **Delete** on a fund removes it from all three models. **Delete** on a scenario removes the set.
- **Copy** makes `Name_1`. Search filters the list. **Add date** / **Delete date** are cash-only.
- **Reset sample** restores the two sample sets and clears this browser's copy.
- A reader, and the sample set shared by another analyst, cannot edit.
- Assumption baked in: a save writes only the open model's fields.

## 9. Do not redo

- Do not design a fourth screen that repeats the Equity Beta book or the Risk book. Both already render with no scenario selected.
- Do not treat the first, wrong beta note ("Solovis beta stays editable at 0") as the finding. §4 is the correction.
- Do not click Save, Save Flows, Calculate Impact, Run, Reset to default, or Delete on either lab while checking this again.
- Do not put real names or email addresses from the scenario library into a mockup or a ticket.

## 10. Files from this session

| File | Role |
|---|---|
| This handoff | `Aloha Modernization/01_UI_Rewrite_KS-1102/Claude Session Handoff 2026-12-11.md` |
| Plan and the ten answers | `Harness/Documents/06_Agent_Drafts/plans/2026-12-10_ks-1311-shared-scenario_plan.md` |
| Simulation | `Harness/Documents/06_Agent_Drafts/mockups/2026-12-09_ks-1311-shared-scenario/KS-1311_shared-scenario-flows.html` |

Nothing from this session was committed.
