# Fund Setup tab, Public Fund: UI rules, v1 sandbox vs v2 lab

**Date:** 2026-12-15 · **Scope:** fields, required marks, conditional fields, stage options, locks. **No Save** (Finpilot push freeze). Public Fund only.
**v1:** `workbench-app.lab.gend.vn`, `main.510a0b84dfbed95a.js` · **v2:** `aloha-v2.lab.gend.vn`, `main-NAHL6T2V.js` · both open the same fund ids (shared data)

## Verdict

**Fields and required-by-stage sets: at parity.** **Conditional rules: not built in v2.** Every field that v1 enables, disables, shows or hides based on another field's answer is always shown, enabled, and usually required on the lab. That makes 5 rule bugs, plus 1 lock gap and 1 PO question.

| # | Area | v1 rule (expected) | v2 lab | Result | Sev |
|---|---|---|---|---|---|
| UI-1 | Hurdle Status | Unticked: Fixed/Relative, Type, Ramp disabled, Hurdle Rate hidden. Ticked: those become required | Always enabled and required, for No, Yes or blank | ❌ | High |
| UI-2 | Hurdle Fixed or Relative | Fixed: Hurdle Rate (%) shown and required. Relative: Hurdle Rate hidden; **Hurdle Benchmarks table** (Name, Benchmark ID, Gross Exposure, +) and Fixed % on Top of Index shown | Hurdle Rate and Fixed % always shown, Rate always required. **No Hurdle Benchmarks table** | ❌ missing field | High |
| UI-3 | Catch Up (General / Tranche) | Blank or No: Catch Up %-age disabled, not required. Yes: enabled, required | Always enabled and required | ❌ | High |
| UI-4 | Lockup | None: Lockup length set to 0 and disabled, Soft fee disabled. Hard: length required, Soft fee disabled. Soft: both required | Length and Soft fee always enabled and required | ❌ | Med |
| UI-5 | Drawdown Step Up/Down (During, After) and Stepup Carry | Step Up/Down blank or No: step rate and fee floor disabled. Yes: rate enabled, floor required. Stepup Carry blank or No: Stepup Carry % disabled. Yes: required | Rate and floor always enabled; floor and Stepup Carry % always required | ❌ | Med |
| UI-6 | Locks at Memo and RFA | Lowest Level Sub-Asset Class locked | Editable and required at Memo (Leonid) and RFA (Carronade) | ❌ | Med |
| UI-7 | Back Burner / Turned Down | From a fund saved at One Pager: choosing 0 or T opens a **popup**, "Killed By \*" and "Reason for Decline \*", with Cancel / Apply | **No popup.** Killed By and Reason for Decline appear as required fields inside the Classification section. Same 3 Killed By options | ⚠️ ask PO | Low |
| P-1 | Field inventory | General/Tranche 46 fields, Drawdown 42 | Same fields. v2 adds Fund Pipeline Status as a field (v1: stage control) and shows Hurdle Rate / Fixed % always (UI-1, UI-2) | ✅ | — |
| P-2 | Required by stage, General | Pre-One Pager 6 · One Pager +9 · Memo +17 (Appendix A) | Same, plus the conditional extras in UI-1, UI-3, UI-4 | ✅ | — |
| P-3 | Required by stage, Tranche-Based | Same as General | Same as General | ✅ | — |
| P-4 | Required by stage, Drawdown | Pre-One Pager 6 · One Pager +4 · Memo +20 | Same, plus the extras in UI-5 | ✅ | — |
| P-5 | Stage options | Saved at One Pager: 0, 1, 2, 3, T enabled, 4 disabled. Saved at RFA: stage control disabled | Same | ✅ | — |
| P-6 | Lock set at RFA (General) and Memo (Drawdown) | Appendix B | Same, apart from UI-6 | ✅ | — |
| P-7 | Dropdown options | Lockup None/Hard/Soft · Sidepocket 100%/50% · Charged On Committed/Invested Capital · Carry Gross/Net · Step/Stepup No/Yes · Killed By (3) | Same | ✅ | — |

**Design differences, not bugs:** High Water Mark and Hurdle Status are checkboxes in v1 and No/Yes selects in v2. Responsible, Sector and similar fields are search boxes in v1 and selects in v2.

**Not covered:**
- Required sets at Back Burner, Turned Down and RFA. v1 needs Apply in the popup, which was avoided.
- The v2 popup behaviour from a fund saved at Pre-One Pager. In v1 it shows no popup.
- Sub-asset class → sections shown and Tracking Error default (KS-743).
- Custom Risk Benchmark default row.
- Private funds.

## How it was tested

- Each fund was opened in both apps at the same id.
- Fund Liquidity Type and the stage were changed in the form only. All labels with `*`, all disabled controls and all visible fields were read by script.
- Each controlling field was set to every option.
- Nothing was saved. Popups were closed with Cancel.

| Fund | id | Saved stage | Used for |
|---|---|---|---|
| Elequin Capital, LP | 386570240 | 2 - One Pager, General | Stage × liquidity matrix (stages 1, 2, 3), conditionals, BB/T popup |
| Leonid Credit Income Fund, L.P. | 846153728 | 3 - Memo, Drawdown | Memo lock set, Drawdown conditionals |
| Carronade Capital Offshore, LP | 176328192 | 4 - RFA | RFA lock set |

---

## Appendix A — Required fields by stage (v1, matched by v2 apart from UI rows)

**Pre-One Pager, all liquidity types:** Fund Manager · Primary Contact · Fund Name · Fund Liquidity Type · Lowest Level Sub-Asset Class · Primary Responsible. v2 also marks Fund Pipeline Status, and the 4 hurdle fields for General/Tranche (UI-1).

**One Pager, General/Tranche, adds:** Primary Contact Email · Sector · Geography · Tracking Error · Management Fee · Management Fee Paid · Performance Fee · Catch Up · Crystallization Every X Years. v2 also marks Catch Up %-age (UI-3).

**One Pager, Drawdown, adds:** Primary Contact Email · Sector · Geography · Tracking Error. No fee fields.

**Memo, General/Tranche, adds:** Business Address · Description · Secondary Responsible · Target Close Date · Docs Due Date · Reporting Currency · Funding Amount · Closed Size · Vintage · Lockup · Lockup length · Liquidity Frequency · Notice Days · Investor Gate · Soft Lockup Redemption Fee % · Receipt Days · Holdback.

**Memo, Drawdown, adds:** Business Address · Description · Secondary Responsible · Target Close Date · Docs Due Date · Reporting Currency · Funding Amount · Closed Size · Vintage · Mgt Fee During Investment Period · its "On" · Step Up/Down During · Mgt Fee After Investment Period · its "On" · Step Up/Down After · GP Carry · Carry Gross or Net · Preferred Return · Catch Up · Stepup Carry. v2 also marks Mgt Fee Floor During/After and Stepup Carry % (UI-5).

## Appendix B — Lock sets

**v1 RFA, Carronade:**
- **Locked:** Fund Manager, Business Address, Primary Contact, Primary Contact Email, Fund Name, Fund Liquidity Type, **Lowest Level Sub-Asset Class**, Asset Class, L1, L2, Primary/Secondary Responsible, Target Close Date, Docs Due Date, Reporting Currency, Funding Amount, Closed Size, Vintage, and the stage control. Catch Up % and the hurdle fields are disabled by their conditionals.
- **Editable:** Business Phone, Description, Sector, Geography, LPAC Seat, Tracking Error, Fee Terms, Liquidity fields.

**v2 RFA, Carronade:** the same lock list, plus Fund Pipeline Status, **minus Lowest Level Sub-Asset Class** (editable, required). LPAC Seat is required at RFA.

**v1 Memo, Leonid (Drawdown):** the same locked list as RFA, minus the stage control. Step rate, fee floor and Stepup Carry % are disabled by their conditionals. **v2 Memo:** the same, apart from Lowest Level Sub-Asset Class (editable) and the UI-5 fields.

## Appendix C — Conditional checks, raw

| Control | Option | v1 dependent fields | v2 dependent fields |
|---|---|---|---|
| Lockup | None | length = 0 [disabled], Soft fee [disabled] | length \*, Soft fee \* |
| Lockup | Hard | length \*, Soft fee [disabled] | length \*, Soft fee \* |
| Lockup | Soft | length \*, Soft fee \* | length \*, Soft fee \* |
| Catch Up | blank / No | Catch Up % [disabled] | Catch Up % \* |
| Catch Up | Yes | Catch Up % enabled | Catch Up % \* |
| Hurdle Status | No / blank | F/R, Type, Ramp [disabled]; Rate hidden | F/R \*, Rate \*, Type \*, Ramp \*, Fixed % shown |
| Hurdle F/R | Relative | Hurdle Benchmarks table + Fixed % (default 0); Rate hidden | Rate \* still shown; no benchmarks table |
| Step Up/Down During | blank / No | rate, floor [disabled] | rate enabled, floor \* |
| Step Up/Down During | Yes | rate enabled, floor \* | rate enabled, floor \* |
| Stepup Carry | blank / No | Stepup Carry % [disabled] | Stepup Carry % \* |
| Stepup Carry | Yes | Stepup Carry % \* | Stepup Carry % \* |
| Sidepocket Probability | 50% | no dependent change | no dependent change |
| Stage | 0 or T (fund saved at One Pager) | popup: Killed By \*, Reason for Decline \*, Cancel / Apply | inline Killed By \*, Reason for Decline \* in Classification |

The Hurdle Status, Fixed/Relative and Catch Up rows for v1 come from QA fund 174086606 (since deleted) and fund Elequin. Code: `hurdleStatus_onDataChanged`, `hurdleFixed_onDataChanged`, `catchUp_onDataChanged`.
