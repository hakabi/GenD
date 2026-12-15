# Aloha v2: Fund Setup tab on a Public Fund. Stage rules test plan and new epic

**Status:** Draft, rev 2 (lab baseline) · **Date:** 2026-12-15 · **Pack:** `aloha-ui-rewrite` · **Follows:** KS-1241 / KS-1242 (Fund Setup parity, dialog-focused)
**v1 (knowledge)** = `https://workbench-app.lab.gend.vn`, build `main.510a0b84dfbed95a.js`, no Save · **v2 (bugs)** = `https://aloha-v2.lab.gend.vn`, build `main-NAHL6T2V.js` · **Conceptia** = ignored
**Nothing was filed or commented in Jira.**

> **Scope change, 2026-12-15 (BA):** the epic now covers **UI rules only** (fields, required marks, conditional fields, stage options, locks) on the **Public Fund** tab. Save is out of scope. Results: `Aloha Modernization/01_UI_Rewrite_KS-1102/Fund_Setup_UI_Rules_v1_vs_v2lab_2026-12-15.md`. Drafts are at rev 3: epic E2, stories FT-0 to FT-6, bugs FT-U1 to FT-U6. The save-based findings below (B3–B8) are held.

> **🛑 Finpilot push freeze, from 2026-12-15 (dev, team chat).** The v1 sandbox, the v2 lab and Conceptia **all share one Finpilot**. KS has asked that objects we created be deleted, and dev has deleted the funds and companies QA created. **Until dev lifts the freeze, don't create funds and don't press Save on Fund Setup on any site.** This answers Q1. Every step below that needs a save waits.

## Recommendation

1. **Open a new epic, `Aloha v2 Fund Setup tab — stage rules test vs v1`.** Give it one story per rule area (below). KS-1242 covered the **dialog**. The **tab's business rules** are still untested.
2. **File three High bugs now** (B1–B3). **All three reproduce on the v2 lab today.** A user can't save a normal fund at Pre-One Pager or One Pager without entering false hurdle and catch-up data. **Primary Responsible is lost on every save.**
3. **Test method, once the freeze lifts: "save on lab, read in v1".** The lab and the v1 sandbox **share the same data**: the same fund ids open in both. Every lab save can be read back in v1, which is the best round-trip check. v1 itself is never saved.
4. **Expected results come from v1, in two layers.** Appendix A is v1's rule table read from its code. Appendix B is what v1 showed live today. A bug quotes the live row where one exists.
5. **Q1 is answered: the three sites share Finpilot, and pushes are frozen.** That explains why the lab Save attached to pipeline record **74245749**, created from Conceptia. B6 is now about matching by name only.

## What the lab run showed (v2 lab vs v1 sandbox)

Test fund **Binh Khoa 01**. It was created in the lab's header dialog (Modelling → Public; manual id **2886**). Its Fund Setup tab was saved at **1 - Pre-One Pager** and then **2 - One Pager**, and each save was read back in v1.

| # | Finding on v2 lab | v1 (expected) | Sev | Action |
|---|---|---|---|---|
| **B1** | Hurdle Fixed/Relative, Hurdle Rate, Hurdle Type and Ramp Type are **always required**, even with Hurdle Status No or blank. Save is blocked at every stage | Live: the four fields are disabled until Hurdle Status is ticked. Fixed shows Hurdle Rate; Relative shows a Hurdle Benchmarks table and Fixed % on top of index | **High** | File |
| **B2** | Catch Up **No** shows "This field is required" and blocks the One Pager save. Catch Up % stays enabled and required | Live: No is accepted, and Catch Up % greys out. v1 One Pager required list drops Catch Up % when No | **High** | File |
| **B3** | **Primary Responsible is empty after Save.** 2 of 2 saves; it's also empty when read in v1 | Value persists | **High** | File |
| B4 | A fund made in the dialog opens its tab with **Fund Name, Liquidity Type and Stage empty** | The same fund id in v1 shows Fund Name, Liquidity General and stage 1 - Pre-One Pager | Med | File after FT-1 |
| B5 | Tab manager search for "Binh Khoa" offers only **"Add as new"**, though that manager exists | No duplicate managers (KS-745) | Med | File after FT-1 |
| B6 | The first tab Save on manual fund 2886 **attached to the existing pipeline record 74245749** (same name) and moved it from One Pager back to Pre-One Pager. Search then shows two "Binh Khoa 01" records | ⚠️ v1 behaviour unknown; needs one v1 save, which is not allowed | Med | Ask dev (Q1) |
| B8 | Dialog stays open after "Saved." (double-save risk) | — | Low | Bundle in FT-1 |
| ~~B7~~ | Primary Contact required at Pre-One Pager | **v1 live requires it too.** Not a bug | — | Dropped |

**Freeze impact by story:** read-only checks (the `*` marks, conditionals, stage lists, v1 learning) continue, without pressing Save. FT-1, FT-6, FT-4 popups and FT-5 locks need a save and wait. B3 can't be retested until the freeze lifts.

**At parity:**
- Pre-One Pager required list (apart from B1) matches v1 live.
- One Pager required list matches v1 `OnePager_ALL` field for field, apart from the B1/B2 conditionals.
- Stage options match v1 live: from Pre-One Pager, Memo and RFA are greyed; from One Pager, only RFA is greyed.
- Asset class, L1 and L2 are derived and read-only. Sector and Geography are multi-select and kept on save. Fees, Catch Up %, Crystallization, hurdle values and Tracking Error all read back correctly in v1.
- Save shows "Data Has Been Saved and Pushed to Finpilot", and the badge shows `DYNAMO · 2-ONE PAGER`.

**Design differences, not bugs:** v1 uses checkboxes for Hurdle Status and High Water Mark; v2 uses No/Yes selects. v1 Primary and Secondary Responsible are search boxes; v2 uses selects.

**Not covered on the lab:** Memo and RFA (they need about 30 fields each), locks, Turned Down popup, Drawdown, Tranche-Based terms, Private Manager. v1 live knowledge for those is in Appendix B.

## v2 progress vs v1, by rule area

| Area | v1 source | v2 lab today | Owner ticket |
|---|---|---|---|
| Create from dialog | KS-713, KS-746 | ✅ derivation · ❌ B4, B5, B8 | KS-1116, KS-1239 |
| Required fields by stage | KS-660, KS-797, KS-907 | ✅ Pre-One Pager and One Pager lists · ⚠️ Memo, RFA, Drawdown not tested | KS-1163, KS-1190 |
| Conditional fields | KS-834, KS-833, KS-743 | ❌ B1, B2 · Relative's Hurdle Benchmarks table not checked | none yet |
| Stage moves | KS-893, KS-674 | ✅ from Pre-One Pager and One Pager | KS-1260 |
| Locks at Memo and RFA | KS-783, KS-776 | ⚠️ not tested (v1 live set in Appendix B, V4) | none yet |
| Turned Down / Back Burner popup | KS-805, KS-885 | ⚠️ not tested; v1 shows it only on Save | none yet |
| Save, reload, push | KS-778, KS-846, KS-804 | ✅ fees, Sector, Geography, hurdle, TE · ❌ B3, B6 | KS-1239, KS-1314 |
| Defaults (responsible, TE 10, USD) | KS-1326 | ❌ Primary Responsible not defaulted on a new fund · ⚠️ Custom Risk empty on the lab; v1 shows a CASH row for the same fund | KS-1326 |

## Proposed epic

**Summary:** `Aloha v2 Fund Setup tab — stage rules test vs v1`

**Goal:** Prove that a user can move a fund from Pre-One Pager to RFA on v2, with the same required fields, conditional fields, stage moves and locks as v1. Every gap is filed as a Bug under this epic.

**Scope:** the Fund Setup tab on the Public Fund page (General and Tranche-Based first, then Drawdown), then the Private Manager page. The dialog is out of scope; KS-1242 owns it.

**Rules:**
- **No create and no Save while the Finpilot freeze holds.** After that, saves happen on the v2 lab only, on `ZZ BA TEST <yyyymmdd> <n>` funds, and each one is logged, because it reaches Conceptia's Finpilot too.
- v1 is read-only and serves as the oracle and the read-back screen.
- Conceptia is out of scope.

| Story | What it proves | Size |
|---|---|---|
| **FT-0** Test data and environment | Test funds per liquidity type, build names, cleanup route, and Q1 answered | S |
| **FT-1** Create and first open | Dialog → tab carries every value; one fund, one manager (B4, B5, B6, B8) | S |
| **FT-6** Save, reload, push | Every field survives a lab save and reads back the same in v1 (B3) | S |
| **FT-2** Required fields by stage | Stage × liquidity type → required set (A1, B1–B3) | M |
| **FT-3** Conditional fields | Hurdle Status, Fixed/Relative, Catch Up, Lockup, Step-up Carry (B1, B2) | M |
| **FT-4** Stage moves and popups | Transition table (A2); Turned Down and Back Burner popups | M |
| **FT-5** Locks at Memo and RFA | Locked vs editable fields match v1 live (Appendix B, V4) | M |
| **FT-7** Private Manager tab | FT-2 to FT-6 again, with Drawdown terms and the Fund List | L |

Run order: FT-0 → FT-1 → FT-6 → FT-2 → FT-3 → FT-4 → FT-5 → FT-7. FT-6 goes early because a lost value (B3) makes every later result unreliable.

## How to run a stage test, if you've never done one

1. **Pick one row** of Appendix B (for example, One Pager × General). One row is one test.
2. **v1 first, no Save.** Open any v1 fund, change the stage, and read the `*` labels; v1 shows a `ConfigField: <Stage>_<ALL|Drawdown>` toast naming the rule set. Leave without saving.
3. **v2 lab: set the same stage and press Save with the fields empty.** The red fields are v2's required set. Any difference from step 2 is a finding.
4. **Fill only the required fields with plain values and Save.** If the save is refused, the message names the blocking field.
5. **Read it back twice:** reload the lab page, then open the same fund id in v1. An empty or changed value is a High bug (B3 is this kind).
6. **For each conditional field, try every option** and note *option → fields shown → fields required*, in v1 first, then on the lab.
7. **Record evidence as you go:** site, build (`main-*.js`), fund id from the URL, stage before and after, and a screenshot of the red fields or the toast.

## Open questions

| # | Question | Default |
|---|---|---|
| Q1 | ~~Do the lab, the v1 sandbox and Conceptia share one Finpilot?~~ **Answered 2026-12-15 by dev: yes, all share it with Conceptia. Finpilot pushes are frozen.** Still open: is attaching a manual fund to a pipeline record by name intended (B6)? | Ask with B6 after the freeze |
| Q2 | Dev deleted "the funds and companies QA created" (2026-12-15). **Checked read-only on 2026-12-15, after dev's cleanup:** the pipeline link is gone. In v1, `PipelineId`, `Finpilot id` and `managerId` are empty, and the v1 Pipeline grid no longer lists Binh Khoa 01 or any `QA_Auto_Fund_*`. **But the fund records still open:** lab and v1 2886 and 74245749; Conceptia 62 and 74245749. Each still shows the name, manager name "Binh Khoa" and header fees | Send dev the 5 links and ask whether the Aloha fund records should be deleted too |
| Q3 | Is the v1 CASH row in Custom Risk Benchmark saved data or a v1 default? It decides whether the lab's empty table is a bug | Ask dev, or check under KS-1326 |

---

## Appendix A — v1 rules, read from v1 code

Source: `main.510a0b84dfbed95a.js`, offsets ≈1 145 800–1 154 200 (stage tables) and ≈1 967 000 (change handlers). These are **v1 code, not PO statements**. Confirm against the named ticket before quoting.

### A1. Required by stage — General and Tranche-Based (`bs(stage, ALL)`)

**Base set, every stage (`e3`):** Fund Manager · Fund Name · Fund Liquidity Type · Primary Responsible · Lowest Level Sub-Asset Class · Asset Class · L1 · L2 (the last three are derived).
**Hurdle group (`Jy`), only while Hurdle Status = Yes:** Hurdle Fixed or Relative · Hurdle Type · Ramp Type · Hurdle Rate (Fixed only).

| Stage | Required on top of the base set |
|---|---|
| 0 Back Burner · T Turned Down · 1 Pre-One Pager | Primary Contact · hurdle group if Yes |
| 2 One Pager | + Primary Contact Email · Sector · Geography · Tracking Error · Management Fee · Mgmt Fee Paid · Performance Fee · Catch Up · Catch Up % (not when No) · Crystallization |
| 3 Memo | One Pager set + Business Address · Description · Docs Due Date · manager checklist · Closed Size · Vintage · Reporting Currency · Secondary Responsible · Target Close Date · Funding Amount · Lockup · Lockup Length · Liquidity Frequency · Notice Days · Investor Gate · Receipt Days · Holdback · Soft Lockup Redemption Fee |
| 4 RFA | Memo set + LPAC Seat |

Confirm with KS-660, KS-704, KS-797, KS-907, KS-785/KS-782.

### A2. Allowed stage moves (`ive`)

| From | Can move to |
|---|---|
| 0 Back Burner / T Turned Down | 1 · 2 · the other of 0/T |
| 1 Pre-One Pager | 0 · T · 2 |
| 2 One Pager | 0 · T · 1 · 3 |
| 3 Memo | 0 · T · 1 · 2 · 4 |
| 4 RFA | none (KS-776) |
| P · R · Z · X · I | read-only |

### A3. Other v1 code rules

- Incomplete address asks *"The address is incomplete. Do you want to continue saving the data?"* (KS-753, KS-1245).
- A value of 0 counts as filled; an empty value fails (`nV.required`). Email format is validated.

## Appendix B — v1 live observations, 2026-12-15 (no Save)

| # | Fund | Observation |
|---|---|---|
| V1 | QA_Auto_Fund_Pipeline_Public_14_12_2026_1_54_22_PM (174086606), Tranche-Based, Pre-One Pager | `*`: Fund Manager, Primary Contact, Fund Name, Liquidity Type, Lowest Level, Primary Responsible. Hurdle Status unticked → Fixed/Relative, Type, Ramp disabled, Hurdle Rate hidden. Ticked → those three become `*`. Fixed → Hurdle Rate `*`. Relative → Hurdle Benchmarks table (Name, Benchmark ID, Gross Exposure) + Fixed % on top of index (default 0). Catch Up blank or No → Catch Up % disabled; Yes → enabled. Stage list: 0, 1★, 2 enabled; 3, 4 greyed; T enabled |
| V2 | same fund, stage → One Pager (unsaved) | Toast `ConfigField: OnePager_ALL`. `*` = base + Primary Contact, Email, Sector, Geography, Primary Responsible, Tracking Error, Mgmt Fee, Fee Paid, Perf Fee, Catch Up, Crystallization, plus Hurdle F/R, Type, Ramp (status ticked). Catch Up % not `*` (Catch Up No) |
| V3 | QA_Auto_…_10_20_2026_3_11_32_PM_update (323039836), **Drawdown**, One Pager | `OnePager_Drawdown`: base + Contact, Email, Sector, Geography, Primary Responsible, Tracking Error only. Sections: General, Process, Custom Risk, Fee Term; no Liquidity. Stage list: 3 enabled, 4 greyed. `Memo_Drawdown` `*` adds: Business Address, Description, Secondary Responsible, Target Close, Docs Due, Reporting Currency, Funding Amount, Closed Size, Vintage, Mgt Fee During/After Investment Period (+ "On", Step Up/Down), Mgt Fee Floor After, GP Carry, Carry Gross or Net, Preferred Return, Catch Up, Stepup Carry, Stepup Carry % |
| V4 | HKB1 (manual 1225), **RFA** | Locked: Fund Manager, Business Address, Primary Contact, Email, Fund Name, Liquidity Type, Lowest Level, asset classes, Primary/Secondary Responsible, Target Close, Docs Due, Reporting Currency, Funding Amount, Closed Size, Vintage, Hurdle F/R, Type, Ramp, Lockup Length, Soft Lockup fee. Editable: Business Phone, Description, Sector, Geography, LPAC Seat, Tracking Error, fees, HWM, Catch Up, Catch Up %, Crystallization, Hurdle Status, Lockup, Liquidity Frequency, Notice Days, Investor Gate. Stage control not disabled (options not opened) |
| V5 | 174086606, stage → Turned Down (unsaved) | Toast `TurnedDown_ALL`; no popup on select. Popup is on Save (KS-885), so it's not observable read-only |
| V6 | Binh Khoa 01, read back after each lab save | After the Pre-One Pager save: lab values present, Primary Responsible empty, stage 1. After the One Pager save: stage 2; TE 5, fees 2 / Quarterly / 20, Catch Up Yes 0, Crystallization 1, hurdle Fixed 0 Hard NAV, Sector Financials, Geography United States; **Primary Responsible empty** |
| V7 | Custom Risk Benchmark, fund 174086606 | v1 shows a CASH row (SBMMTB3 Index.USD, beta 1, 100%). The lab shows an empty table for the same fund (Q3) |

## Appendix C — Lab run log, 2026-12-15 (`main-NAHL6T2V.js`)

| Step | Observation |
|---|---|
| QA fund 174086606 opened on the lab | Same fund as v1 (shared data). Stage `1 - Pre-One Pager ★`. Hurdle F/R, Rate, Type, Ramp marked `*` with Hurdle Status blank (B1) |
| Stage → One Pager, Catch Up No, Save empty | Errors: Sector, Geography, Mgmt Fee, Fee Paid, Perf Fee, **Catch Up**, Catch Up %, Crystallization, 4 hurdle, Tracking Error. Catch Up % `disabled: false` (B2). Left unsaved |
| Search "Binh Khoa" | Only "Ha Khoa Binh"; no Binh Khoa 01 on the lab before the run |
| Dialog → Modeling → Public: manager "Binh Khoa" (Add as new), name Binh Khoa 01, Domestic Equity, Save | "Saved."; dialog stayed open (B8). New tab `/funds/public/2886?source=manual` |
| Tab first open | Manager, Contact, Fund Name, Lowest Level, Primary Responsible, Liquidity and Stage all empty; stage list has all 6 options enabled (B4). v1 for id 2886: Fund Name, Liquidity General, stage 1 |
| Manager search "Binh Khoa" | Only "Add 'Binh Khoa' as new" (B5) |
| Fill Pre-One Pager set + hurdle workaround (Fixed, 0, Hard Hurdle, NAV Dependent), Save | Saved. Lab opened `/funds/public/74245749?source=pipeline&pipeline=f5f87a02529a` (B6). Badge `DYNAMO · 1-PRE-ONE PAGER` |
| Reload on lab | All kept except **Primary Responsible (empty)** (B3) |
| Stage → One Pager, fill set, Catch Up No, Save | Refused: Catch Up and Catch Up % required (B2) |
| Catch Up Yes, 0%, Save | "Data Has Been Saved and Pushed to Finpilot". Badge `DYNAMO · 2-ONE PAGER`. Stage list: only RFA disabled |
| v1 read-back of 74245749 | See Appendix B, V6 (Primary Responsible empty) |

**Data written by this run (lab, shared with the v1 sandbox):** manual fund 2886 and pipeline record 74245749 / `f5f87a02529a`, both "Binh Khoa 01". Manager "Binh Khoa" was added as new twice (dialog and tab). Contact YCombinator team. Stage 2 - One Pager. Pushed to Finpilot twice. No v1 save was made.

## Appendix D — Tickets gathered (Fund Setup)

| Group | Tickets |
|---|---|
| v2 open / in test | KS-1241 epic (To Do) · KS-1242 FS story (To Do) · KS-1239 Finpilot fund setup port (Internal Testing) · KS-1190 detail pages full parity (Internal Testing) · KS-1163 / KS-1158 tab restyle (Internal Testing) · KS-1268 (To Do) |
| v2 Dev Complete | KS-1243 · KS-1244 · KS-1246 · KS-1260 · KS-1261 · KS-1262 · KS-1314 responsible must differ · KS-1326 v1 defaults · KS-1116 |
| v1 epics | KS-662 Pipeline – Fund Setup · KS-786 New lockdown fields |
| v1 required by stage | KS-660 · KS-704 · KS-797 · KS-907 |
| v1 stages / moves | KS-644 · KS-674 · KS-713 · KS-893 · KS-896 |
| v1 locks | KS-667 · KS-776 · KS-783 |
| v1 Turned Down / Back Burner | KS-805 · KS-826 · KS-885 |
| v1 conditional / fee | KS-743 · KS-833 · KS-834 · KS-830 · KS-806 |
| v1 sync | KS-661 · KS-702 · KS-751 · KS-753 · KS-778 · KS-804 |
| v1 people / duplicates | KS-745 · KS-844 · KS-928 · KS-943 |
| v1 regressions to retest | KS-691 · KS-706 / KS-730 · KS-728 · KS-846 · KS-777 |
