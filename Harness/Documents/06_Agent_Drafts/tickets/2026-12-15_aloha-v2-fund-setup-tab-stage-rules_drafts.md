# Aloha v2 — Fund Setup tab UI rules · ticket drafts

**Status:** rev 3 **filed 2026-12-15**, all assigned to Bình Hà Khoa, labels set, links added and read back · **Date:** 2026-12-15 · **Pack:** `aloha-ui-rewrite`
**Result doc (attach to E2):** `Aloha Modernization/01_UI_Rewrite_KS-1102/Fund_Setup_UI_Rules_v1_vs_v2lab_2026-12-15.md`
**Plan:** `plans/2026-12-15_aloha-v2-fund-setup-tab-stage-rules_plan.md`

## Decide before filing

1. **Scope changed on 2026-12-15:** UI rules only (fields, required marks, conditional fields, stage options, locks) on the **Public Fund** Fund Setup tab. **Save is out of scope.** The Finpilot push freeze holds, and nothing in this batch needs a save.
2. **UI-7 needs a PO answer before it becomes a bug.** v1 asks Killed By / Reason for Decline in a **popup** when moving to Back Burner or Turned Down. v2 shows them as inline fields. Is the popup required, or is inline acceptable?
3. **Held for later (save scope):** FT-B3 (Primary Responsible lost after Save), the dialog findings, and the save/reload story. Their text is kept at the end of this file.

**Attachments (2026-12-15):** result doc on KS-1343 (id 15999); mockups on KS-1343, KS-1346 to KS-1349 and KS-1351 to KS-1356 (see `mockups/2026-12-15_ks-1343-fund-setup-ui-rules/jira-attachments.json`). KS-1343 is linked to KS-1102 (Relates), not parented, because KS-1102 is an Epic.

## Drafts

| ID | Type | Summary | Severity | Parent · links |
|---|---|---|---|---|
| E2 → [KS-1343](https://gendvn.atlassian.net/browse/KS-1343) | Epic | Aloha v2 Fund Setup tab — UI rules vs v1 (Public Fund) | — | relates to KS-1102, KS-1241 |
| FT-0 → [KS-1344](https://gendvn.atlassian.net/browse/KS-1344) | Story | FT-0 — Shared test funds and no-save rules | — | E2 |
| FT-1 → [KS-1345](https://gendvn.atlassian.net/browse/KS-1345) | Story | FT-1 — Field inventory by liquidity type | — | E2 · relates to KS-1163, KS-1190 |
| FT-2 → [KS-1346](https://gendvn.atlassian.net/browse/KS-1346) | Story | FT-2 — Required fields by stage | — | E2 · relates to KS-1163, KS-1190 |
| FT-3 → [KS-1347](https://gendvn.atlassian.net/browse/KS-1347) | Story | FT-3 — Conditional fields | — | E2 · relates to KS-1163, KS-1190 |
| FT-4 → [KS-1348](https://gendvn.atlassian.net/browse/KS-1348) | Story | FT-4 — Stage options, Back Burner and Turned Down | — | E2 · relates to KS-1260 |
| FT-5 → [KS-1349](https://gendvn.atlassian.net/browse/KS-1349) | Story | FT-5 — Field locks at Memo and RFA | — | E2 · relates to KS-1190 |
| FT-6 → [KS-1350](https://gendvn.atlassian.net/browse/KS-1350) | Story | FT-6 — Private Fund tab UI rules | — | E2 · relates to KS-1158 |
| U1 → [KS-1351](https://gendvn.atlassian.net/browse/KS-1351) | Bug | FT-U1 — Fund Setup tab: hurdle fields enabled and required when Hurdle Status is No | High | E2 · tests FT-3 |
| U2 → [KS-1352](https://gendvn.atlassian.net/browse/KS-1352) | Bug | FT-U2 — Fund Setup tab: Hurdle Relative has no Hurdle Benchmarks table | High | E2 · tests FT-1, FT-3 |
| U3 → [KS-1353](https://gendvn.atlassian.net/browse/KS-1353) | Bug | FT-U3 — Fund Setup tab: Catch Up %-age not disabled unless Catch Up is Yes | High | E2 · tests FT-3 |
| U4 → [KS-1354](https://gendvn.atlassian.net/browse/KS-1354) | Bug | FT-U4 — Fund Setup tab: Lockup type doesn't control Lockup length and Soft fee | Medium | E2 · tests FT-3 |
| U5 → [KS-1355](https://gendvn.atlassian.net/browse/KS-1355) | Bug | FT-U5 — Fund Setup tab, Drawdown: Step Up/Down and Stepup Carry don't control their fields | Medium | E2 · tests FT-3 |
| U6 → [KS-1356](https://gendvn.atlassian.net/browse/KS-1356) | Bug | FT-U6 — Fund Setup tab: Lowest Level Sub-Asset Class editable at Memo and RFA | Medium | E2 · tests FT-5 |

**Filing order:**
1. E2.
2. FT-0 to FT-6, parent E2.
3. U1 to U6, parent E2.
4. Links. Read each key back before linking.
5. Attach the result doc to E2.

The KS create screen has no Priority field, so severity is the first line of each bug. Labels everywhere: `aloha`, `aloha-v2`, `v2-parity`, `fund-setup`.

---

## E2 — Epic

**Summary:** `Aloha v2 Fund Setup tab — UI rules vs v1 (Public Fund)`
**Links:** relates to KS-1102, KS-1241 · **Assignee:** Bình Hà Khoa

```markdown
## Goal

Prove that the Fund Setup tab on a v2 Public Fund shows the same fields, required marks, conditional fields, stage options and locks as v1, at every stage from Pre-One Pager to RFA. Each gap is filed as a Bug under this epic.

## Scope

* v2 = aloha-v2.lab.gend.vn (bugs filed here) · v1 = workbench-app.lab.gend.vn sandbox (expected result). Both open the same fund ids
* Public Fund first, for General, Tranche-Based and Drawdown. Private Fund follows in FT-6
* UI rules only. Save is out of scope, and nothing is saved on any site while the Finpilot push freeze holds
* The header Fund Setup dialog is out of scope; KS-1242 owns it
* A difference in layout or styling is not a Bug

## Sequence

FT-0 -> FT-1 -> FT-2 -> FT-3 -> FT-4 -> FT-5 -> FT-6

## Assignee

Bình Hà Khoa
```

---

## FT-0 — Story

**Summary:** `FT-0 — Shared test funds and no-save rules`

```markdown
## FT-0 — Shared test funds and no-save rules

List the existing funds used for UI checks, one per saved stage and liquidity type. Because v1 and the v2 lab share data, the same fund id opens in both. Stage and field changes are made in the form only and never saved.

### Acceptance

- [ ] One Public Fund each saved at Pre-One Pager, One Pager, Memo and RFA, with ids listed here
- [ ] At least one General, one Tranche-Based and one Drawdown fund in the list
- [ ] v1 and v2 build names recorded at the start of each test day
- [ ] The rule "change in the form, never press Save; close popups with Cancel" is written here

### Parent

KS-1343
```

---

## FT-1 — Story

**Summary:** `FT-1 — Field inventory by liquidity type`

```markdown
## FT-1 — Field inventory

For each liquidity type, the v2 tab shows the same fields, in the same sections and with the same kind of control, as v1. Fields that v1 shows only after a choice (for example the Hurdle Benchmarks table) are counted under FT-3.

### Acceptance

- [ ] General and Tranche-Based: every v1 field is on v2 (v1 has 46)
- [ ] Drawdown: every v1 field is on v2 (v1 has 42); Fee Terms swap to the Drawdown block
- [ ] Each dropdown offers the same options as v1
- [ ] Control-type differences (checkbox vs select) are listed and accepted by the PO

### Relates to

KS-1163 · KS-1190

### Parent

KS-1343
```

---

## FT-2 — Story

**Summary:** `FT-2 — Required fields by stage`

```markdown
## FT-2 — Required fields by stage

For each stage and liquidity type, v2 marks the same fields as required as v1. Method: open the fund, pick the stage in the form, and compare the `*` labels in both apps. The expected sets are in the attached result doc, Appendix A.

### Acceptance

- [ ] Pre-One Pager, One Pager and Memo match for General, Tranche-Based and Drawdown
- [ ] Back Burner, Turned Down and RFA required sets are recorded for both apps
- [ ] Every extra or missing `*` has a Bug or is explained by an FT-3 rule

### Relates to

KS-1163 · KS-1190 · KS-660 · KS-797 · KS-907

### Parent

KS-1343
```

---

## FT-3 — Story

**Summary:** `FT-3 — Conditional fields`

```markdown
## FT-3 — Conditional fields

A field that depends on another field's answer is shown, hidden, disabled or required the same way as in v1. Every option of each controlling field is tried.

### Acceptance

- [ ] Hurdle Status, and Hurdle Fixed or Relative, control the hurdle fields and the Hurdle Benchmarks table as in v1
- [ ] Catch Up controls Catch Up %-age as in v1
- [ ] Lockup (None, Hard, Soft) controls Lockup length and Soft Lockup Redemption Fee as in v1
- [ ] Drawdown: Step Up/Down During and After, and Stepup Carry, control their fields as in v1
- [ ] Lowest Level Sub-Asset Class shows the same sections and Tracking Error default as v1 (KS-743)

### Relates to

KS-1163 · KS-1190 · KS-743 · KS-834

### Parent

KS-1343
```

---

## FT-4 — Story

**Summary:** `FT-4 — Stage options, Back Burner and Turned Down`

```markdown
## FT-4 — Stage options and decline fields

From each saved stage, the stage control offers the same options as v1. Choosing Back Burner or Turned Down asks for Killed By and Reason for Decline as in v1.

### Acceptance

- [ ] Saved at Pre-One Pager, One Pager and Memo: enabled and greyed options match v1
- [ ] Saved at RFA: the stage control is read-only
- [ ] Back Burner and Turned Down ask for Killed By and Reason for Decline, with the same options, in the form the PO chooses (popup or inline)

### Relates to

KS-1260 · KS-893 · KS-805 · KS-885

### Parent

KS-1343
```

---

## FT-5 — Story

**Summary:** `FT-5 — Field locks at Memo and RFA`

```markdown
## FT-5 — Locks at Memo and RFA

A fund saved at Memo or RFA locks the same fields as v1, and the rest stay editable. The v1 sets are in the attached result doc, Appendix B.

### Acceptance

- [ ] Saved at Memo: locked and editable fields match v1, for General and Drawdown
- [ ] Saved at RFA: locked and editable fields match v1
- [ ] Locked fields can't be changed by any route, including Copy from model parameters

### Relates to

KS-783 · KS-776 · KS-1190

### Parent

KS-1343
```

---

## FT-6 — Story

**Summary:** `FT-6 — Private Fund tab UI rules`

```markdown
## FT-6 — Private Fund tab

Repeat FT-1 to FT-5 on the Private Fund details page.

### Acceptance

- [ ] FT-1 to FT-5 each run on Private Funds, with a verdict recorded here
- [ ] Fund List shows the same fields as v1 (KS-670, KS-758)

### Relates to

KS-1158 · KS-1155

### Parent

KS-1343
```

---

## U1 — Bug · High

**Summary:** `FT-U1 — Fund Setup tab: hurdle fields enabled and required when Hurdle Status is No`

```markdown
**Severity: High.** Every General or Tranche-Based fund needs hurdle data at every stage, even with no hurdle.

## Problem

Hurdle Fixed or Relative, Hurdle Rate (%), Hurdle Type and Ramp Type are always enabled and marked required, whether Hurdle Status is No, Yes or blank. In v1, Fixed or Relative, Type and Ramp are disabled and Hurdle Rate is hidden until Hurdle Status is ticked.

### Steps

1. v2 lab: open Elequin Capital, LP (id 386570240) → Fund Setup.
2. Set Hurdle Status to No. The four fields stay enabled and marked `*`.
3. v1: open the same fund id → Fund Setup. With Hurdle Status unticked, the fields are disabled and Hurdle Rate is hidden.

### Expected

- [ ] Hurdle Status No or blank: Fixed or Relative, Type and Ramp disabled and not required; Hurdle Rate hidden
- [ ] Hurdle Status Yes: Fixed or Relative, Type and Ramp required
- [ ] Applies at every stage

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 386570240 · 2026-12-15 · no Save

### Relates to

KS-1163 · KS-1190

### Parent

KS-1343
```

---

## U2 — Bug · High

**Summary:** `FT-U2 — Fund Setup tab: Hurdle Relative has no Hurdle Benchmarks table`

```markdown
**Severity: High.** A relative hurdle can't be described on v2: the benchmark fields don't exist.

## Problem

With Hurdle Fixed or Relative = Relative, v2 still shows Hurdle Rate (%) as required and shows no benchmark fields. In v1, Relative hides Hurdle Rate and shows a **Hurdle Benchmarks** table (Name, Benchmark ID, Gross Exposure, + to add a row) and Fixed Percentage on Top of Index Return (%), default 0. In v2, Fixed Percentage is shown for every choice.

### Steps

1. v2 lab: open fund 386570240 → Fund Setup. Set Hurdle Status Yes, then Hurdle Fixed or Relative to Relative.
2. Hurdle Rate (%) stays, marked `*`. No Hurdle Benchmarks table appears.
3. v1: same fund, tick Hurdle Status, choose Relative. The table appears and Hurdle Rate is hidden.

### Expected

- [ ] Fixed: Hurdle Rate (%) shown and required; no benchmarks table
- [ ] Relative: Hurdle Benchmarks table and Fixed Percentage on Top of Index shown; Hurdle Rate hidden
- [ ] The table lets the user add and remove rows as in v1 (KS-834)

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 386570240 · 2026-12-15 · no Save

### Relates to

KS-834 · KS-1163

### Parent

KS-1343
```

---

## U3 — Bug · High

**Summary:** `FT-U3 — Fund Setup tab: Catch Up %-age not disabled unless Catch Up is Yes`

```markdown
**Severity: High.** From One Pager on, a fund without catch-up still needs a Catch Up %-age.

## Problem

Catch Up %-age (if Soft) is always enabled, and from One Pager it is always marked required, whatever Catch Up says. In v1 it is disabled while Catch Up is blank or No. It is enabled only for Yes, and v1's One Pager required list leaves it out unless Catch Up is Yes.

### Steps

1. v2 lab: open fund 386570240 → Fund Setup. Pick stage 2 - One Pager in the form.
2. Set Catch Up to No. Catch Up %-age stays enabled and marked `*`.
3. v1: same fund and stage, Catch Up No. Catch Up %-age is greyed out.

### Expected

- [ ] Catch Up blank or No: Catch Up %-age disabled and not required
- [ ] Catch Up Yes: Catch Up %-age enabled
- [ ] Same for General and Tranche-Based

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 386570240 · 2026-12-15 · no Save

### Relates to

KS-1163 · KS-1190

### Parent

KS-1343
```

---

## U4 — Bug · Medium

**Summary:** `FT-U4 — Fund Setup tab: Lockup type doesn't control Lockup length and Soft fee`

```markdown
**Severity: Medium.** From Memo, users must fill lockup fields that don't apply.

## Problem

On v2, Lockup length (months) and Soft Lockup Redemption Fee % stay enabled and required for every Lockup choice. In v1:

- **None:** sets Lockup length to 0 and disables both fields.
- **Hard:** requires Lockup length and disables the Soft fee.
- **Soft:** requires both fields.

### Steps

1. v2 lab: open fund 386570240 → Fund Setup. Pick stage 3 - Memo in the form.
2. Set Lockup to None, then Hard. Both fields stay enabled and marked `*`.
3. v1: same fund and stage. None greys both fields and sets the length to 0; Hard greys the Soft fee.

### Expected

- [ ] None: Lockup length 0 and disabled; Soft fee disabled
- [ ] Hard: Lockup length required; Soft fee disabled
- [ ] Soft: both required

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 386570240 · 2026-12-15 · no Save

### Relates to

KS-1163 · KS-704

### Parent

KS-1343
```

---

## U5 — Bug · Medium

**Summary:** `FT-U5 — Fund Setup tab, Drawdown: Step Up/Down and Stepup Carry don't control their fields`

```markdown
**Severity: Medium.** At Memo, a Drawdown fund needs a fee floor and a step-up carry % even when neither applies.

## Problem

On v2, the step rate and the Mgt Fee Floor (During and After) are always enabled, and the floor is always required. Stepup Carry % is also always required. In v1, Step Up/Down No or blank disables the rate and the floor; Yes enables the rate and makes the floor required. Stepup Carry No or blank disables Stepup Carry %; Yes makes it required.

### Steps

1. v2 lab: open Leonid Credit Income Fund, L.P. (id 846153728, Drawdown, saved at Memo) → Fund Setup.
2. Set Step Up/Down During Period to No and Stepup Carry to No. The floor and Stepup Carry % stay marked `*`.
3. v1: same fund. With No or blank, the rate, the floor and Stepup Carry % are greyed.

### Expected

- [ ] Step Up/Down No or blank: rate and floor disabled, not required. Yes: rate enabled, floor required
- [ ] The same for the After Investment Period fields
- [ ] Stepup Carry No or blank: Stepup Carry % disabled. Yes: required

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 846153728 · 2026-12-15 · no Save

### Relates to

KS-1163 · KS-1190

### Parent

KS-1343
```

---

## U6 — Bug · Medium

**Summary:** `FT-U6 — Fund Setup tab: Lowest Level Sub-Asset Class editable at Memo and RFA`

```markdown
**Severity: Medium.** A fund already at Memo or RFA can be re-classified, which v1 blocks.

## Problem

On a fund saved at Memo or RFA, v2 locks the same fields as v1, except Lowest Level Sub-Asset Class. That field stays editable and required. Asset Class, L1 and L2 are derived from it, so they change too. In v1 it is locked at both stages.

### Steps

1. v2 lab: open Carronade Capital Offshore, LP (id 176328192, saved at RFA) → Fund Setup.
2. Lowest Level Sub-Asset Class is editable. Fund Manager, Fund Name and Liquidity Type are locked.
3. v1: same fund. Lowest Level Sub-Asset Class is locked.
4. Same result on fund 846153728, saved at Memo.

### Expected

- [ ] Saved at Memo: Lowest Level Sub-Asset Class locked
- [ ] Saved at RFA: Lowest Level Sub-Asset Class locked

### Environment

v2 aloha-v2.lab.gend.vn `main-NAHL6T2V.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · funds 176328192, 846153728 · 2026-12-15 · no Save

### Relates to

KS-783 · KS-776

### Parent

KS-1343
```

---

## Evidence

Full tables: result doc, Appendices A–C.

- **U1, U3, U4.** v2 values were set in the form on fund 386570240 at stage 3 - Memo, and each label's `*` and disabled state was read by script. For Hurdle Status No, all four hurdle fields were `*` and enabled. For Catch Up No and Yes, Catch Up % was `*` and enabled. For Lockup None, Hard and Soft, the length and Soft fee were `*` and enabled.
  - v1, same fund: Lockup None → `[DIS] Lockup length = 0, [DIS] Soft fee`; Hard → `*length, [DIS] Soft fee`; Soft → both `*`.
  - v1 code: `hurdleStatus_onDataChanged`, `catchUp_onDataChanged`.
- **U2.** v2 Relative: Hurdle Rate `*` still shown, and the page text has no "Hurdle Benchmark". v1 Relative (QA fund 174086606, since deleted): Hurdle Rate hidden; "Hurdle Benchmarks" table with Name, Benchmark ID, Gross Exposure and +; Fixed Percentage default 0. v1 code: `hurdleFixed_onDataChanged`.
- **U5.** v1, fund 846153728:
  - Step During blank → rate and floor `[DIS]`; Yes → rate enabled, floor `*`; No → both `[DIS]`.
  - Stepup Carry blank → % `[DIS]`; Yes → % `*`.
  - v2: No and Yes both give rate enabled, floor `*`, Stepup Carry % `*`.
- **U6.**
  - v1 RFA: stage button disabled; Lowest Level among the locked fields.
  - v2 RFA: Fund Pipeline Status disabled, all options greyed; Lowest Level editable and `*`.
  - v2 Memo (846153728): Lowest Level editable and `*`; v1 locked.

---

## Held for the save scope (not filed now)

FT-B3 below, and the plan's dialog findings B4, B5, B6 and B8. File them when the Finpilot push freeze lifts and save testing is back in scope.

### FT-B3 — Bug · High (held)

**Summary:** `FT-B3 — Fund Setup tab: Primary Responsible not kept after Save`

```markdown
**Severity: High.** A required field is lost on every save, so the next save is refused until the user picks it again.

## Problem

Primary Responsible is saved, but it is empty when the page is reloaded, and also when the same fund is opened in v1. This happened on 2 of 2 saves, at Pre-One Pager and at One Pager. Every other field on the tab was kept.

### Steps

1. v2: open a Public Fund → Fund Setup. Set Primary Responsible to David Ames and fill the other required fields.
2. Press Save. The toast says "Data Has Been Saved and Pushed to Finpilot".
3. Reload the page and open Fund Setup again.
4. Primary Responsible is empty. Pressing Save now says it is required. The v1 page for the same fund id also shows it empty.

### Expected

- [ ] Primary Responsible shows the saved person after a reload
- [ ] Secondary Responsible is kept the same way
- [ ] A new fund's Primary Responsible defaults to the signed-in user (KS-1326)

### Environment

v2 aloha-v2.lab.gend.vn, build `main-NAHL6T2V.js` · fund Binh Khoa 01, id 74245749 · v1 read-back on workbench-app sandbox · observed 2026-12-15

### Relates to

KS-1239 · KS-1314 · KS-1326

### Parent

KS-1343
```

*KS-1314 is Dev Complete and touches the same two fields. The bug still shows on the lab build above, so file it and link KS-1314.*

---

**FT-B3 evidence.** Save 1 at Pre-One Pager on `/funds/public/2886?source=manual` opened `/funds/public/74245749?source=pipeline&pipeline=f5f87a02529a`. After a reload, Primary Responsible was empty; the v1 page `#/public-fund-details/74245749/pipeline/f5f87a02529a` showed it empty too. Set to David Ames again, Save 2 at One Pager succeeded. v1 read-back: stage 2 - One Pager, TE 5, fees 2 / Quarterly / 20, Catch Up Yes 0, Sector Financials, Geography United States, **Primary Responsible empty**.
