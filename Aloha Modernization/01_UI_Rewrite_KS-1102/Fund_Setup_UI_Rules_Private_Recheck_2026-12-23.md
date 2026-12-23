# Fund Setup tab, Private Fund: recheck, v1 sandbox vs v2 lab (KS-1350)

**Date:** 2026-12-23 · **Scope:** UI rules only, **no Save** (Finpilot push freeze) · **v2:** `main-LFB2ESHE.js` · **v1:** `workbench-app.lab.gend.vn`
**Corrects:** [Fund_Setup_UI_Rules_Private_v1_vs_v2lab_2026-12-16.md](Fund_Setup_UI_Rules_Private_v1_vs_v2lab_2026-12-16.md)

## Verdict

**The 16 December run missed one bug and raised two false ones.** Every stage in use on Private funds is now compared, and all field lists, required marks and locks match, apart from the rows below.

| # | Finding | v1 | v2 lab | Result |
|---|---|---|---|---|
| PV-7 | Business Address: address completion (KS-760) | Multi-line box with a "Perform address completion" button. `1600 Amphitheatre Pkwy` became the full address, with the message "The address is complete" | Single-line box, no button, no suggestions. Same on Public | ❌ **new bug, KS-1430**, missed on 16 Dec |
| PV-7 | Business Address: line breaks | Each address line on its own line | Lines run together: "36th FloorNew York, NY 10158United States of America" | ❌ same bug, KS-1430 |
| PV-8 | Funds saved with the group "Buyout and Growth Equity" as Lowest Level | L2 = Buyout, Tracking Error = 14, locked | L2 = Buyout and Growth Equity, Tracking Error blank, editable | ⚠️ **question for the PO** |
| PV-9 | Primus Business Address value | Blank | Shows an address | ⚠️ data source question for dev |
| PV-6 | Custom Risk Benchmark CASH row | Shown | Missing | ⚠️ already with the PO (KS-1326) |
| ~~PV-2~~ | Lowest Level "locked at every stage" on v1 | Editable until Memo, as on Public | Same | ✅ **withdrawn, test error** |
| ~~PV-3~~ | Tracking Error "locked at every stage" on v1 | Locked only for the classes in KS-743 | Same | ✅ **withdrawn, test error** |

**Why PV-2 and PV-3 were wrong:** the script read a hidden read-only input inside v1's class dropdown as a lock. All four pipeline funds checked also hold classes that KS-743 locks. There is no Private/Public difference, so the PO question about it can be dropped.

**PV-8, why it is a question:** the stored record says L2 = Buyout and Growth Equity, so v2 shows the data as stored and v1 shows something else. v1 does not let a user pick this group. 39 pipeline funds hold it: 36 Private and 3 Public, all Back Burner or Turned Down.

## Why Private has fewer bugs than Public

- **KS-1351 to KS-1354** are about General/Tranche-Based fields (hurdle, Catch Up %, Lockup). Nearly all Private funds are Drawdown and don't show them.
- **KS-1355 and KS-1356** also affected Private. They were filed once, under Public.
- **KS-1408** (Tracking Error auto-fill) works on both tabs on this build. The ticket is still To Do.

## Not covered

- Save, reload and push. Whether saving on v2 writes the joined-up address back is therefore unknown.
- Apply in the v1 Back Burner / Turned Down popup.
- Portfolio and Redeeming on a pipeline Private fund: none exists. Redeeming was read on Shamrock (Solovis) on 16 December.
- The v2 Fund Manager and Primary Contact search boxes: typing was not tested.

---

## Appendix A — Funds compared, both apps

| Fund | Fund id | Saved stage | Liquidity | Fields, marks and locks |
|---|---|---|---|---|
| Coalesce Fund II | 361744384 | 1 - Pre-One Pager | Drawdown | Match |
| DBAY Fund V | 273317742 | 1 - Pre-One Pager | **General** (new) | Match |
| GSP 6.0 | 382220288 | 2 - One Pager | Drawdown | Match |
| Primus Capital Fund X | 490078720 | 3 - Memo | Drawdown | Match; PV-9 |
| Spectrum Equity XI-A | 80369664 | 4 - RFA | Drawdown | Match |
| Atlas Fund V | 378785280 | **T - Turned Down** (new) | Drawdown | Match, stage options included |
| Sverica VII | 485046784 | **0 - Back Burner** (new) | Drawdown | Match except PV-8 |
| Platinum Equity VI | 184611840 | 0 - Back Burner | Drawdown | PV-8 only |
| Ironbridge II | 200694784 | **X - Exited** (new) | Drawdown | Match, stage control locked |
| First Reserve Fund XII | 358277120 | **Z - Zero Balance** (new) | Drawdown | Match, stage control locked |
| Elequin Capital (Public) | 386570240 | 2 - One Pager | General | PV-7 and KS-1408 only |

## Appendix B — Class mapping

All 25 selectable classes were picked in both apps on Sverica VII. Asset Class, L1 and L2 are identical.

| L2 | Tracking Error, both apps |
|---|---|
| Buyout | 14, locked |
| Growth Equity | 16, locked |
| US / Non-US / Emerging Markets Venture Capital | 20, locked |
| Natural Resources | 14, locked |
| FAD Real Estate | 12, locked |
| Hawaii Targeted Investment | 16, locked |
| All others | Editable |

Moving from a listed class to an unlisted one: v1 keeps the old number, v2 clears it. KS-743 has the user fill it in, so v2 is not at fault.

## Appendix C — Conditionals on v2 Private

Step Up/Down During and After, Stepup Carry, Hurdle, Lockup and Catch Up all enable and disable their dependent fields as v1 does. Sector and Geography accept several values.
