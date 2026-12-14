# KS-1311 — Shared scenario across Cash Forecast, Equity Beta and Risk

**Context pack:** aloha-ui-rewrite
**Date:** 2026-12-10
**Lab checked:** Aloha v1 `workbench-app.lab.gend.vn` and Aloha v2 `aloha-v2.lab.gend.vn`. No Save, Run, Calculate Impact, or Delete.

## Problem

KS-1311 asks one shared scenario to accept a fund from Cash Forecast, Equity Beta, or Risk. Each model already has its own screen, its own save, and its own required fields. Putting every field on one form makes the screen wrong for all three jobs, and a few rules disagree with each other.

## Recommendation

Keep the three model screens. Share the **flow rows** only.

A flow row is one cash transaction: fund, amount in $ millions, cash settlement date, effective date, transaction type, and include-in-model. The same fund may have many rows, including two on the same day. The Scenarios page is a library of those saved sets. It does not become the working table.

| Screen | What the analyst edits | What stays read-only |
|---|---|---|
| Scenarios | Open, copy, share, delete the set | No fund grid |
| Cash Forecast | The flow rows. Beta is editable only when the fund name is not in Solovis | Tracking error, benchmark, short, alpha |
| Equity Beta, Scenario Test | Scenario flows on the cash lines, and beta only inside Add/Edit Funds for a fund that is not already on the book | Class beta, expected beta, NAV |
| Risk, Scenario Testing | Scenario flows, tracking error, benchmark, short, alpha, for the as-of date | Cash dates and transaction type |

Cash-ready means every included row has amount, both dates, and a type. Beta-ready means every fund on the set has a beta (from the book, or typed because the name is new). Risk-ready means every fund on the set has tracking error, a benchmark, short, and alpha. A set may be saved before it is ready. Empty stays empty.

## What already exists

v1 Cash Forecast → Hypothetical Flows, scenario loaded **Bi Haka C3** (not saved during this pass):

- Columns: Include in Model, Fund (Solovis search, and the list still offers **+ Add New Fund**), Beta, Amount ($ Millions), Cash Settlement Date, Effective Date, Transaction Type, Clone, Remove.
- Bihaka 1a: beta 0.01, amount 51, both dates 07/21/2026, Trade Order. Bihaka 1b: beta 0.01, amount 6, settlement 06/16/2026, effective 06/18/2026, Trade Order. Beta is an enabled number box on both.
- A new row defaults beta 0, amount 0, type Trade Order, dates empty. Save Flows and Calculate Impact stay disabled until the row is complete. Adding the row marks the set Unsaved. Removing the row clears Unsaved. Nothing was saved.
- Choosing a Solovis fund from the list fills beta from that fund and disables the box. Citadel Kensington Global Strategies Fund Ltd. filled **0.24** and the input's `disabled` flag was true. A typed name such as Bihaka keeps the box white and editable (0.01). The screen does this with `disabled` when `fundSource === "solovis"`. A second row of the same Solovis fund is still a second row. The grid does not merge them.
- Details, filter off: **85** real transactions, 50 per page. Columns include Investment, Asset Class, Trade Type, Category, Settlement Date, Effective Date, Amount, Beta, Beta Contribution, Beta Impact ($). Bihaka is not in that list. Hypothetical Flows checked, then Apply Filters: **No transactions found**.

v1 Scenario Test, as of 12/09/2026 16:01 HST:

- Buttons: Print, Add/Edit Funds. Section title Test Scenario Input. No Calculate Scenario and no Reset Flows on this screen.
- Book columns are display: Beta, Expected Beta, Current NAV/MV, Scenario NAV, percents. Absolute Return beta 0.306. Scenario Flows is an input only on the cash child lines (10 inputs).
- Add/Edit Funds opens an empty table. Add more Funds inserts a row: asset class **Absolute Return**, fund name blank text, beta **0.00**, current NAV and scenario NAV shown as 0.00, scenario flows **0.00**. No Solovis search on that fund-name box. Closed without Save.

v1 Risk:

- Output is a calculated table (Equity - Beta 71.67%, Total FAD risk 13.87%). No fund form.
- Parameters: the only asterisks are **As of Date** and **Cash Index**. Benchmark As of Date has no asterisk. Expected return, risk, alpha matrices, correlation, IR, and illiquidity are filled (Equity expected return 0.05, risk 0.15). Dates to Exclude is empty. Buttons: Save Params, Load Default Params, Run. Not clicked.
- Scenario Testing: one draft, **Historical Scenario As of 2026-12-09**. Asterisk only on **As of Date**. Flags: No Benchmark, Short Account, Change Funds, Manual Funds. Reset to default, Save, and Run are enabled. Delete is disabled. Plus exists on Absolute Return, Fixed Income, and Total Cash. Private Equity, Public Equities, and Real Assets have no plus.
- A held fund (59 North Partners, LP) shows scenario flow input 0.00, tracking error input 0.140, benchmark link "70% FTSE 3 Month T-Bill, 30% Russell Midcap", short checkbox unchecked, alpha dropdown Low and enabled.

v2, same afternoon:

- `/models/scenarios` lists saved sets only (private, shared by me, shared with me). With nothing open it says to pick a scenario. There is no book table on that page.
- Equity Beta → Scenario Test with **Select a scenario…** still shows the book (Absolute Return 0.306, as of 12/09/2026 16:01 HST), plus Reset Flows and Add/Edit Funds.
- Risk → Scenario Testing with **Select a scenario…** still shows the book (RIEF tracking error 10.00%, benchmark 40% S&P 500, alpha Low).

## Answers to the ten points

1. **v2 Scenarios has no default book.** Confirmed for the library page. The default book is already on Equity Beta and on Risk Scenario Testing when no scenario is selected. Do not rebuild that book inside the library.
2. **Equity Beta uses the shared flow as scenario flows.** The class beta on the book is calculated. A flow contributes its amount. A new fund's beta is the number stored on the flow. The equity screen does not collect tracking error or dates.
3. **Two Solovis adds stay two rows.** v1 kept two Teng Yue rows. They are two transactions. The shared scenario shows both. Amounts are not added together into one fund line on the editor. Equity and Risk show the sum in the scenario-flows column.
4. **Beta is one number, edited in one case.** On Cash Forecast, a Solovis fund fills beta and the box is disabled. A name that is not in Solovis keeps the box editable. Scenario Test's book beta is display. Add/Edit Funds has a separate beta that defaults to 0.00. Store the Solovis beta as read-only. Type a beta only for a new name, and store that once.
5. **One fund, many transactions, is the cash model.** Each row has its own amount, two dates, and a type. Bihaka 1a already uses one settlement date and one effective date on a single row; nothing stops a second row on that same fund and day. That is a capital call and a trade, or two trades. Merging them would hide the type and the dates.
6. **Risk and Cash Forecast are different saves.** Risk Scenario Testing saves one dated book (flows, tracking error, benchmark, short, alpha). Those four are present on every held fund before the analyst types. Cash Forecast does not need a benchmark to price a cash movement. The shared store keeps the cash row without inventing a benchmark.
7. **Risk Dashboard required marks.** Output has no required inputs. Parameters marks As of Date and Cash Index. Scenario Testing marks As of Date. Tracking error, benchmark, short, and alpha are filled from the book and are not marked with an asterisk. They become required for a **new** fund when Risk is run, because a held fund already has them and a typed name does not.
8. **Scenario Test does not mark Beta or Scenario Flows as required.** Class beta is display. Scenario flows are editable on cash lines and start at 0. Add/Edit Funds defaults beta and scenario flows to 0.00 and does not set the HTML required flag. The shared rule should be: amount is required to keep a row; beta is required only for a non-Solovis name.
9. **Details does not currently follow the hypothetical set.** With Bi Haka C3 loaded, Details showed 85 real transactions and no Bihaka rows. Hypothetical Flows filter then returned no rows. Calculate Impact was not clicked. The 40-transaction figure is not the current count.
10. **Dates are required for a cash-ready row, and not for the other two models.** A new cash row cannot be saved while dates are empty (Save Flows stayed disabled). Risk and Equity Beta can show the fund with dates still empty. Do not block a Risk run on a missing settlement date, and do not block Cash Forecast on a missing benchmark.

## Options

**A. One dialog, every field.** Matches the wish for one Add Flow. The dialog is the problem the team already hit: cash users see risk fields, risk users see dates they do not use, and beta is asked twice.

**B. Three screens, one flow list.** Each screen edits only its columns. The library shows readiness. This is how v1 is already split, with the flow list as the shared piece.

**C. Share nothing until each model saves its own draft.** Avoids the field fight. It leaves KS-1311 undone: a fund added in Risk still disappears from Cash Forecast.

## Why B

v1 already proves the split. Cash Forecast is a transaction grid. Equity Beta is a book plus scenario flows. Risk is a dated book plus tracking error, benchmark, short, and alpha. v2 already shows the book on Equity Beta and Risk when no scenario is selected. The missing piece is a flow list those screens can read, not a fourth form.

## Build order

1. Flow row = fund identity (Solovis id, or a typed name) + amount + settlement + effective + type + include. Many rows per fund. No merge.
2. Beta stored on the fund inside the set, once. Editable only for a typed name. Solovis beta comes from the book and is shown, not typed.
3. Risk fields stored on the fund inside the set, edited only on Risk. Empty until Risk sets them.
4. Badges from those three completeness checks.
5. Scenarios page stays a library. Opening a row jumps to the model the analyst was using.
6. Details stays the cash transaction browser. Hypothetical rows appear there only as a filter on the selected set, after the cash calculate the screen already has.

## Decisions needed

| # | Proposal | Who |
|---|---|---|
| 1 | Two rows of one Solovis fund stay two transactions. Equity and Risk display the sum. | PO |
| 2 | Beta is edited only for a non-Solovis name, and only in one box. | PO |
| 3 | Settlement and effective are required for Cash-ready, and are allowed to be empty for Beta-ready and Risk-ready. | PO |
| 4 | Details' Hypothetical Flows filter should list the selected set's rows. Today it returns none. Confirm before treating that as a bug. | BA, after a Calculate Impact the lab owner is willing to run |

## What I checked and did not find

- No second scenario picker on v1 Scenario Test. Add/Edit Funds is local to that screen.
- No asterisk on tracking error, benchmark, short, or alpha in Risk Scenario Testing. The only asterisk there is As of Date.
- No merge when the same Solovis fund is chosen twice.
- The first Solovis select was read too early, off the autocomplete text rather than the fund row click. A proper select fills beta and sets `disabled` when the fund source is Solovis. That matches the KS-963 note of 16 June 2026.
- Calculate Impact, Save Flows, Save, Run, Delete, and Reset to default were not clicked.
- The new Teng Yue rows were removed. Bi Haka C3 was left as Bihaka 1a and Bihaka 1b, and the Unsaved flag was gone.
