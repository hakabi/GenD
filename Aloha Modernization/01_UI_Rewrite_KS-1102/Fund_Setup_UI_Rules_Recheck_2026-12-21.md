# Fund Setup UI rules: recheck, v2 lab vs v1 (KS-1343)

**Date:** 2026-12-21 · **v2 lab:** `main-ADNQMMBG.js` · **v1 sandbox:** `main.510a0b84dfbed95a.js` (unchanged since 15 Dec)
**Scope:** Public Fund only. Changes were made in the form only: no Save, and popups were closed with Cancel (Finpilot freeze).
**Baseline:** `Fund_Setup_UI_Rules_v1_vs_v2lab_2026-12-15.md` (Appendix A has the required sets, Appendix B the lock sets)

## Verdict

**One new gap; everything else that could be tested matches v1.**

- **The gap:** v2 no longer auto-fills Tracking Error from Lowest Level Sub-Asset Class (KS-743).
- **Matches v1:** the field inventory, required sets (Pre-One Pager to Memo, and RFA), the other conditional rules, stage options, and the RFA locks.
- **Blocked:** no Public Fund is saved at Memo, and the freeze stops us creating one. The Memo checks in FT-4 and FT-5 are still open.

| Story | Result | What is still open |
|---|---|---|
| KS-1344 FT-0 | Partly met | No Public Fund at Memo; no Tranche-Based Public Fund at an active stage |
| KS-1345 FT-1 | 3 of 4 met | The PO has to accept the control-type differences |
| KS-1346 FT-2 | 2 of 3 met | v1's required set after the BB/T popup's Apply can't be read without pressing Apply |
| KS-1347 FT-3 | **4 of 5: Tracking Error default fails** | KS-743 auto-fill is missing on v2 |
| KS-1348 FT-4 | Met where testable | Memo not testable; the PO still has to choose popup or inline (UI-7) |
| KS-1349 FT-5 | Met where testable | Memo locks not testable |

## Results by story

### KS-1344 FT-0: test funds

| Saved stage | Fund | Fund id | Liquidity |
|---|---|---|---|
| Pre-One Pager | Alpha Europe Long Only | 728118272 | General |
| Pre-One Pager | Grays Peak | 146414080 | Drawdown |
| One Pager | Elequin Capital, LP | 386570240 | General |
| Memo | **none Public**; only Primus Capital Fund X (Private, Drawdown) | — | — |
| RFA | Carronade Capital Offshore, LP | 176328192 | General |

- **Tranche-Based:** every Tranche-Based Public Fund is at Back Burner (1), Exited (25) or Turned Down (4). I tested Tranche-Based rules by switching liquidity in the form.
- **Builds and no-save rule:** the builds are in the header above. The no-save rule is in the story.

### KS-1345 FT-1: field inventory

- **General / Tranche-Based:** all 46 v1 fields are on v2. v2 shows 47 because it labels Fund Pipeline Status as a field. ✅
- **Drawdown:** all 42 v1 fields are on v2, and the 16-field Drawdown block replaces Fee Terms. ✅
- **Dropdown options:** match v1 (Appendix A). Killed By has the same 3 options, but its two "Deal Team" options come in the opposite order. ✅
- **Control types the PO needs to accept:**
  - High Water Mark and Hurdle Status are No/Yes selects on v2; v1 uses checkboxes.
  - v2 uses plain selects where v1 uses autocompletes, and a flat list for Lowest Level where v1 uses a tree.
  - Reason for Decline is a single-line input on v2; v1 uses a textarea.
  - I did not check whether v2's Sector field accepts several values; v1 does.
- **Other differences:**
  - v2 has a third "Copy from model parameters" button, in Liquidity; v1 has no button there.
  - The v2 Custom Risk Benchmark table is empty. v1 shows a CASH row (`SBMMTB3 Index.USD`, beta 1, 100%) on the same fund. This matches the Private finding (PV-6 / KS-1326).

### KS-1346 FT-2: required fields by stage

| Stage | General & Tranche-Based (v1 / v2) | Drawdown (v1 / v2) |
|---|---|---|
| Pre-One Pager | 6 / 7 | 6 / 7 |
| One Pager | 15 / 16 | 10 / 11 |
| Memo | 32 / 33 | 30 / 31 |
| RFA, editable required (Carronade) | 18 / 18 | not available |
| Back Burner / Turned Down, saved at Pre-One Pager | 6 / 7 | 6 / 7 (Grays Peak) |
| Back Burner / Turned Down, saved at One Pager | popup: Killed By \*, Reason for Decline \* / inline: base 6 + both + status = 9 | not tested |

- **What v2's +1 is:** each v2 count includes Fund Pipeline Status. v1's stage control has no label. This is a layout difference, not a bug.
- **Where the v1 numbers come from:** today's live reads for General Memo (32), RFA (18) and BB/T from Pre-One Pager (6). The v1 Drawdown numbers come from the 15 Dec baseline (same v1 build).
- **Not recorded:** v1's required set after the BB/T popup's Apply, because pressing Apply isn't allowed.
- **Extra `*` on v2:** Tracking Error is required for the KS-743 classes, where v1 fills it in and locks it. This is the FT-3 gap.

### KS-1347 FT-3: conditional fields

- **Hurdle, Catch Up, Lockup, Drawdown Step Up/Down and Stepup Carry:** all match v1 (Appendix A). ✅
- **Lowest Level:** updates Asset Class, L1 and L2 the same way as v1. ✅
- **Tracking Error default ❌:**
  - v1: US Growth Equity gives 16 and Natural Resources gives 14. The field is locked and not required.
  - v2: Tracking Error stays blank, editable and required for all 8 classes tried.
- **New rule, same on both apps:** Performance Fee = 0 sets Catch Up = No and Crystallization = 1, and locks both. Any other value unlocks them. ✅

### KS-1348 FT-4: stage options, Back Burner and Turned Down

| Saved stage | Enabled on v1 | v2 | Match |
|---|---|---|---|
| Pre-One Pager (Grays Peak) | 0, 1, 2, T (3 and 4 greyed) | same | ✅ |
| One Pager (Elequin) | 0, 1, 2, 3, T (4 greyed) | same | ✅ |
| Memo | no Public Fund | — | not tested |
| RFA (Carronade) | split button disabled | select disabled | ✅ |

- **Back Burner / Turned Down from Pre-One Pager:** neither app asks for Killed By or a reason. ✅
- **Back Burner / Turned Down from One Pager:**
  - v1 opens a popup: Killed By \*, Reason for Decline \*, Cancel / Apply.
  - v2 shows the same two fields inline as required, with the same Killed By options.
  - **The PO still has to choose popup or inline (UI-7).**

### KS-1349 FT-5: locks at Memo and RFA

- **Memo:** not testable.
- **RFA (Carronade):**
  - The same 22 fields plus the stage control are locked on both apps, and the other 24 stay editable. ✅
  - Lowest Level is locked on both (the KS-1356 fix holds).
- **Copy from model parameters (form only):** no locked field changed on either app. ✅ The copied values differ slightly (Appendix A).

## Next steps

1. **Missing Tracking Error auto-fill (KS-743) on v2:** filed as **KS-1408** (FT-U7), assigned to quan.
2. **Memo checks and a saved Tranche-Based fund:** wait until the freeze lifts, or until KS moves a Public Fund to Memo.
3. **PO questions:**
   - Accept the control-type list (FT-1).
   - Popup or inline for Back Burner / Turned Down (UI-7).
   - The CASH default row (KS-1326).
4. **KS-1346:** its acceptance checkboxes show as plain `\[ \]` text. Resend them as ADF taskList items.

---

## Appendix A — Evidence

**Funds and routes** (both apps read `workbench-api-sandbox.lab.gend.vn`)

| Fund | v1 route | v2 route |
|---|---|---|
| Elequin | `#/public-fund-details/386570240/pipeline/a3b5f947-c2ef-4aec-b9ed-6dd6d0745fcf` | `/funds/public/386570240?source=pipeline&pipeline=a3b5f947-…` → Fund Setup |
| Carronade | `#/public-fund-details/176328192/pipeline/d39380fc-e5bb-4c94-a051-32efd3ad5c4d` | `/funds/public/176328192?source=pipeline&pipeline=d39380fc-…` |
| Grays Peak | `#/public-fund-details/146414080/pipeline/95ea6c9b-2b3c-4905-8c35-bf1f7599d23f` | `/funds/public/146414080?source=pipeline&pipeline=95ea6c9b-…` |

**Public pipeline by status and liquidity** (v2 `pipeline/pipefund`, 756 rows, 325 public): PreOnePager General 19 · PreOnePager Drawdown 3 · OnePager General 1 · RFA General 1 · Memo 0 · TrancheBased only at Backburner 1 / Exited 25 / TurnedDown 4. The only Memo fund in the pipeline is Primus Capital Fund X, LP (fund_private, Drawdown).

**v2 dropdown options:** Liquidity General / Tranche-Based / Drawdown · Lockup None / Hard / Soft · Catch Up, Hurdle Status, HWM No / Yes · Sidepocket 100% / 50% · Mgmt Fee Paid Monthly / Quarterly · Crystallization 10 options · Liquidity Frequency Quarterly, Monthly, Daily, Weekly, Yearly, Semi-Annually, 2-Year · Hurdle F/R Fixed / Relative · Step Up/Down and Stepup Carry No / Yes.

**Killed By options:**
- v1 popup: One-Pager Team Vote; Deal Team Following One-Pager, Following Team-Wide Manager Call; Deal Team Following One-Pager, Prior to Team-Wide Manager Call.
- v2 inline: blank; One-Pager Team Vote; Deal Team Following One-Pager, Prior to Team-Wide Manager Call; Deal Team Following One-Pager, Following Team-Wide Manager Call.

**Conditional rules on v2, all matching v1:**
- **Hurdle:**
  - Status blank or No: F/R, Type and Ramp disabled; Rate and Fixed % hidden.
  - Status Yes: F/R, Type and Ramp required.
  - Yes + Fixed: Hurdle Rate required.
  - Yes + Relative: Rate hidden, Fixed % = 0, Hurdle Benchmarks table shown.
- **Catch Up:** blank or No disables Catch Up %; Yes makes it required.
- **Lockup:**
  - None: length = 0 and disabled; Soft fee disabled.
  - Hard: length required; Soft fee disabled.
  - Soft or blank: both required.
- **Drawdown Step Up/Down and Stepup Carry:**
  - No: rates, floors and Stepup Carry % disabled.
  - Yes at One Pager: enabled, not required.
  - Yes at Memo: floors and Stepup Carry % required.

**Tracking Error after choosing a Lowest Level (form only):**

| Lowest Level | v1 | v2 |
|---|---|---|
| US Growth Equity | 16, locked, not required (AC PE; L1 Buyout and Growth Equity; L2 Growth Equity) | blank, editable, required; AC, L1 and L2 the same as v1 |
| Natural Resources | 14, locked, not required (AC Real Assets; L1 and L2 Natural Resources) | blank, editable, required |
| US VC, US Buyout, FAD Real Estate, Hawaii Targeted Investment, Event Driven, Relative Value | not read | blank, editable, required |

Both apps list all 25 Lowest Level classes on a Public Fund.

**RFA locks, Carronade, identical on both apps:**
- **Locked:**
  - Fund Manager, Business Address, Primary Contact: First, Last, Primary Contact Email, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class
  - Asset Class, Sub Asset Class L1, Sub Asset Class L2
  - Primary Responsible, Secondary Responsible, Target Close Date, Docs Due Date
  - Reporting Currency, Funding Amount, Closed Size, Vintage / Inception Year
  - Catch Up %-age, Hurdle Fixed or Relative, Hurdle Type, Ramp Type (locked by condition, because Catch Up and Hurdle Status are blank)
  - the stage control
- **Editable:** Business Phone, Description\*, Sector\*, Geography\*, LPAC Seat\*, Tracking Error\*, Management Fee\*, Management Fee Paid\*, Performance Fee\*, High Water Mark, Catch Up\*, Crystallization\*, Hurdle Status, Lockup\*, Lockup length\*, Liquidity Frequency\*, Notice Days\*, Investor Gate\*, Soft Lockup Redemption Fee %\*, Receipt Days\*, Holdback\*, Liquidity Note, Sidepocket Probability, Max % of Sidepocket Permitted.

**Copy from model parameters on Carronade (form only; reloaded afterwards):**

| Button | v1 changes | v2 changes |
|---|---|---|
| Tracking Error (v1) / Custom Risk Benchmark & Risk (v2) | Tracking Error 10 | Tracking Error 10 |
| Fee Term(s) | Mgmt Fee 2, Paid Monthly, Perf Fee 0, HWM checked, Catch Up No, Hurdle Fixed or Relative = Fixed (a disabled field) | Mgmt Fee 2, Paid Monthly, Perf Fee 0, HWM Yes, Catch Up No, Crystallization 1, Hurdle Status No |
| Liquidity (v2 only) | — | no change |

On v2, Catch Up and Crystallization were locked after the copy. Performance Fee = 0 causes this, and v1 does the same when the value is typed in.

**Custom Risk Benchmark, Elequin:**
- v1: CASH | SBMMTB3 Index.USD | beta 1 | 100%.
- v2: no rows; Total exposure 0.0%.

## Appendix B — Method

1. I found each fund in the v1 pipeline list (it opens in a new tab). On v2, I opened the same fund id with the same pipeline id, then the Fund Setup tab.
2. I read the stage options on v2 from the stage select, and on v1 from the split-button menu.
3. I changed the stage, liquidity, Lowest Level and Performance Fee in the form only. Every change was discarded by reloading the page.
4. I read required, locked and value for each label with a page script:
   - Required: the `.req` span on v2; `*` in the label on v1.
   - Locked: `disabled`, `readOnly` or `.p-disabled`.
5. On v1 I opened the BB/T popup, read it and closed it with Cancel. Apply and Save were never pressed.
6. The pipeline counts come from the v2 `pipeline/pipefund` response, read in the page.
