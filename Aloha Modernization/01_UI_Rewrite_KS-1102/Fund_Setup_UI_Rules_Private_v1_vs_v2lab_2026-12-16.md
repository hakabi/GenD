# Fund Setup tab, Private Fund: UI rules, v1 sandbox vs v2 lab (KS-1350)

**Date:** 2026-12-16 · **Scope:** fields, required marks, conditional fields, stage options, locks. **No Save** (Finpilot push freeze). Private Fund (Drawdown) only.
**v1:** `workbench-app.lab.gend.vn`, `main.510a0b84dfbed95a.js` · **v2:** `aloha-v2.lab.gend.vn`, **`main-MBPUWBZ7.js`** (new since the Public run on `main-NAHL6T2V.js`) · both open the same manager, fund and pipeline ids

> **Corrected 2026-12-23.** PV-2 and PV-3 are **withdrawn**: v1 does not lock Lowest Level or Tracking Error on Private. The script misread v1's class dropdown, and Tracking Error is locked by asset class (KS-743). One bug was missed: Business Address. See [the recheck](Fund_Setup_UI_Rules_Private_Recheck_2026-12-23.md). Every statement below that v1 always locks these two fields is wrong.

## Verdict

**Fields, required-by-stage sets, stage options and the lock list: at parity**, with two exceptions that run through every stage: **Lowest Level Sub-Asset Class and Tracking Error are never editable on v1's Private tab, but both are editable and required on v2.** v2 also has **no Fund List dropdown**. The Drawdown conditional rules are missing, as on Public (KS-1355). Result: 3 new bugs, 1 existing bug to widen, and 2 open questions carried over.

| # | Area | v1 rule (expected) | v2 lab | Result | Sev |
|---|---|---|---|---|---|
| PV-1 | Fund List | Fund List dropdown above the form: pick any fund of the manager; fills Fund Name. **Pipeline Link** button beside it (KS-670) | **No Fund List and no Pipeline Link.** No fund switcher on the tab or in the sidebar. Fund Name is editable until One Pager, locked at Memo and RFA, as in v1 | ❌ missing field | Med |
| ~~PV-2~~ **withdrawn** | Lowest Level Sub-Asset Class | **Disabled at every stage** (Pre-One Pager, One Pager, Memo, RFA, Redeeming). Marked `*` only while it can't be edited | **Editable and required at every stage**; changes Asset Class, L1 and L2 | ❌ | Med |
| ~~PV-3~~ **withdrawn** | Tracking Error | **Disabled at every stage and never required** on Private | **Editable at every stage; required from One Pager** (One Pager, Memo, RFA) | ❌ | Med |
| PV-4 | Drawdown conditionals: Step Up/Down During and After, Stepup Carry | blank or No: step rate, fee floor, Stepup Carry % disabled. Yes: enabled | Always enabled; from Memo the floors and Stepup Carry % are always required | ❌ same as KS-1355 | Med |
| PV-5 | Back Burner / Turned Down | From a fund saved at Memo: **popup**, Killed By \* and Reason for Decline \*. From Pre-One Pager: **no** decline fields | From Memo: **inline** Killed By \* and Reason \*. From Pre-One Pager: no decline fields. Same 3 Killed By options | ⚠️ same PO question as KS-1348 | Low |
| PV-6 | Custom Risk Benchmark default | Coalesce Fund II shows a CASH row (SBMMTB3 Index.USD, beta 1, 100%) | Empty table, total exposure 0.0% | ⚠️ Q3 / KS-1326 | — |
| P-1 | Field inventory, Drawdown | 42 fields + Fund List | Same 42 fields (some renamed: "Charged On", "Step Rate", "Sub Asset Class L1/L2"). Fund Pipeline Status shown as a field | ✅ apart from PV-1 | — |
| P-2 | Required by stage | Appendix A | Same, plus PV-2, PV-3, PV-4 | ✅ | — |
| P-3 | Stage options | Saved at Pre-One Pager: 3, 4 disabled · One Pager: 4 disabled · Memo: all enabled · RFA: control disabled | Same at all four | ✅ | — |
| P-4 | Locks at Memo and RFA | Appendix B | Same, apart from PV-2 and PV-3 | ✅ | — |
| P-5 | Dropdown options | Step Up/Down No/Yes · Stepup Carry No/Yes · Charged On · Carry Gross/Net · Killed By (3) | Same | ✅ | — |

**(Withdrawn 2026-12-23, no PO answer needed.)** Private differs from Public in v1, on purpose or not, in two ways: Tracking Error is editable and required (from One Pager) on Public but locked on Private, and Lowest Level is editable until Memo on Public but always locked on Private. PV-2 and PV-3 assume v1 Private is the rule. **Confirm with the PO before filing**, because v2 may have copied the Public rule deliberately.

**Observation, outside the tab rules:** the v2 manager header shows "KS commitment $78.5M · Current KS NAV $167.7M" for both Primus Capital (1 pipeline fund, no KS investment in v1) and Coalesce Capital. Worth a check under KS-1155.

**Not covered:**
- Save, reload and push (freeze).
- Required sets at Back Burner, Turned Down and RFA in v1. v1 needs Apply in the popup, which was avoided. The RFA set was read from a fund saved at RFA.
- Private funds with a liquidity type other than Drawdown. All pipeline Private funds checked are Drawdown.
- Re-running the Public bugs (KS-1351 to KS-1356) on the new v2 build.

## How it was tested

- Each fund was opened in both apps with the same manager, fund and pipeline ids.
- The stage, Step Up/Down and Stepup Carry were changed in the form only. All `*` labels, disabled controls and stage options were read by script.
- Nothing was saved. Popups were closed with Cancel. Each form was set back to its saved stage.

| Fund | Manager | Fund id | Saved stage | Used for |
|---|---|---|---|---|
| Coalesce Fund II | Coalesce Capital | 361744384 | 1 - Pre-One Pager | Stage matrix 0, 1, 2, T; conditionals; stage options; CRBM |
| GSP 6.0 | Garnett Station Partners | 382220288 | 2 - One Pager | Required set, stage options |
| Primus Capital Fund X, LP | Primus Capital | 490078720 | 3 - Memo | Stage matrix 0–4, T; Memo locks; BB/T popup |
| Spectrum Equity XI-A, L.P. | Spectrum Equity | 80369664 | 4 - RFA | RFA locks, stage control |
| Shamrock Capital Growth Fund IV LP | Shamrock Capital Advisors | 296 (Solovis) | R - Redeeming | Fund List, Redeeming locks |

v1 route: `#/private-fund-details/<managerId>/pipeline/<fundId>/<pipelineId>` · v2 route: `/managers/<managerId>/funds/<fundId>?source=pipeline&pipeline=<pipelineId>`.

---

## Appendix A — Required fields by stage, Drawdown (v1; v2 matches apart from PV rows)

**Pre-One Pager, Back Burner, Turned Down (from Pre-One Pager):** Fund Manager · Primary Contact · Fund Name · Fund Liquidity Type · Lowest Level Sub-Asset Class (shown `*` but disabled) · Primary Responsible. v2 also marks Fund Pipeline Status.

**One Pager adds:** Primary Contact Email · Sector · Geography. **v2 also marks Tracking Error (PV-3).**

**Memo adds:** Description · Mgt Fee During Investment Period · its "On" · Step Up/Down During · Mgt Fee After Investment Period · its "On" · Step Up/Down After · GP Carry · Carry Gross or Net · Preferred Return · Catch Up · Stepup Carry. On a fund saved at Memo, the locked fields lose their `*` in v1. **v2 also marks Mgt Fee Floor During/After and Stepup Carry % (PV-4), Tracking Error (PV-3) and Lowest Level (PV-2).**

**RFA adds:** LPAC Seat.

**Back Burner / Turned Down from Memo:** v1 asks for Killed By and Reason for Decline in a popup. v2 adds them to the required list inline.

## Appendix B — Lock sets

**v1, saved at Memo (Primus) and RFA (Spectrum), the same list:**
- **Locked:** Fund Manager, Business Address, Primary Contact, Primary Contact Email, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class, Asset Class, L1, L2, Primary/Secondary Responsible, Target Close Date, Docs Due Date, Reporting Currency, Funding Amount, Closed Size, Vintage, Tracking Error. At RFA also the stage control.
- **Editable:** Fund List, Business Phone, Description, Sector, Geography, LPAC Seat, the fee terms, the carry terms, Fund Term, Investment Period. Step rate, fee floor and Stepup Carry % are disabled by their conditionals.

**v2, same funds:** the same locked list, **minus Lowest Level Sub-Asset Class and Tracking Error** (both editable and required). Step rate, fee floor and Stepup Carry % are enabled (PV-4). At RFA, every stage option is disabled.

**v1, saved at Pre-One Pager and One Pager:** only Lowest Level, Asset Class, L1, L2 and Tracking Error are locked, plus the conditional fields. v2 locks only Asset Class, L1 and L2.

## Appendix C — Conditional checks, raw (Coalesce Fund II, unsaved)

| Control | Option | v1 dependent fields | v2 dependent fields |
|---|---|---|---|
| Step Up/Down During | blank / No | rate, floor [disabled] | rate, floor enabled |
| Step Up/Down During | Yes | rate, floor enabled | rate, floor enabled |
| Stepup Carry | blank / No | Stepup Carry % [disabled] | Stepup Carry % enabled |
| Stepup Carry | Yes | Stepup Carry % enabled | Stepup Carry % enabled |
| Stage | 0 or T, fund saved at Pre-One Pager | no popup; required = Pre-One Pager set | no decline fields; same set |
| Stage | 0 or T, fund saved at Memo | popup: Killed By \*, Reason for Decline \*, Cancel / Apply | inline Killed By \*, Reason for Decline \* |

v1 config toasts seen: `Redeeming_Drawdown`, `Memo_ALL`, `OnePager_Drawdown`, `Backburner_Drawdown`.
