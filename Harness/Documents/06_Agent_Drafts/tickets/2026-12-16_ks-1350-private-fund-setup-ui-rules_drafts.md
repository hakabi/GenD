# KS-1350 — Private Fund tab UI rules · ticket drafts

**Status:** rev 2 (2026-12-23): **PV-2 and PV-3 withdrawn** (test error), **PV-7 filed as [KS-1430](https://gendvn.atlassian.net/browse/KS-1430)** (parent KS-1343, Relates KS-1350/KS-760, assignee quan by Jira default, sprint 7 - Aloha v2) · **C3 posted over comment 21747** · **recheck doc attached to KS-1350 (attachment 16038)**; 16018 is still there · **PV-1 filed 2026-12-16 as [KS-1364](https://gendvn.atlassian.net/browse/KS-1364)** (parent KS-1343, 4 labels, Relates KS-670/KS-1158/KS-1350, sprint 7 - Aloha v2, assignee Bình Hà Khoa for review; Jira had defaulted it to quan) · **C1 posted on KS-1355 (comment 21746), C2 posted on KS-1350 (comment 21747)** 2026-12-16 · **Result doc attached to KS-1350 (attachment 16018; replaced 16016, which had the wrong Fund Name sentence)** · **Mockup attached to KS-1364 (attachment 16017)** · KS-1364 description corrected 2026-12-16 (Fund Name sentence) · **Date:** 2026-12-16 · **Pack:** `aloha-ui-rewrite` · **Parent:** [KS-1343](https://gendvn.atlassian.net/browse/KS-1343)
**Result doc:** `Aloha Modernization/01_UI_Rewrite_KS-1102/Fund_Setup_UI_Rules_Private_v1_vs_v2lab_2026-12-16.md`

## Decide before filing

1. **PV-2 and PV-3 are withdrawn.** v1 does not lock these fields on Private. C3 replaced comment 21747 on 2026-12-23. Attachment 16018 on KS-1350 still has the old claim.
2. **PV-4 is not a new bug.** Post C1 on KS-1355 to widen it to Private, rather than filing a duplicate.
3. **Assignee.** KS-1351 to KS-1356 went to quan. Use the same for PV-1 to PV-3?

## Drafts

| Draft | Type | Summary | Sev | Links |
|---|---|---|---|---|
| PV-1 → [KS-1364](https://gendvn.atlassian.net/browse/KS-1364) | Bug | FT-PV1 — Private Fund Setup tab: no Fund List dropdown or Pipeline Link | Medium | parent KS-1343 · relates KS-1350, KS-670 |
| ~~PV-2~~ withdrawn | Bug | FT-PV2 — Private Fund Setup tab: Lowest Level Sub-Asset Class editable and required | Medium | parent KS-1343 · relates KS-1350, KS-1356 |
| ~~PV-3~~ withdrawn | Bug | FT-PV3 — Private Fund Setup tab: Tracking Error editable and required | Medium | parent KS-1343 · relates KS-1350 |
| PV-7 → [KS-1430](https://gendvn.atlassian.net/browse/KS-1430) | Bug | FT-PV7 — Fund Setup tab: Business Address has no address completion and loses line breaks | Medium | parent KS-1343 · relates KS-1350, KS-760 |
| C3 → posted 21747 | Edit | on KS-1350: replace comment 21747 | — | — |
| C1 → posted 21746 | Comment | on KS-1355: same rule gap on Private | — | — |
| C2 → posted 21747 | Comment | on KS-1350: verdict | — | — |

Labels on each bug: `aloha`, `aloha-v2`, `v2-parity`, `fund-setup`.

---

## PV-1 — Bug

**Summary:** `FT-PV1 — Private Fund Setup tab: no Fund List dropdown or Pipeline Link`

```markdown
**Severity: Medium.** A user can't switch between a manager's funds on the Fund Setup tab, as v1 allows.

## Problem

v1 shows a **Fund List** dropdown above the form, listing every fund of the manager, with a **Pipeline Link** button beside it. Picking a fund loads it and fills Fund Name (KS-670). v2 has neither, and there is no fund switcher on the tab or in the sidebar. Fund Name is a text field, editable at Pre-One Pager and One Pager and locked at Memo and RFA, as in v1. It cannot be used to switch funds.

### Steps

1. v1: open Shamrock Capital Advisors → Fund Setup (fund 296, 4 funds). The Fund List dropdown shows Shamrock Capital Growth Fund IV LP and the other funds.
2. v2 lab: open the same manager and fund → Fund Setup. No Fund List and no Pipeline Link.

### Expected

- [ ] Fund List dropdown lists the manager's funds and defaults to the open fund
- [ ] Picking a fund loads its setup and fills Fund Name
- [ ] Pipeline Link shown as in v1

### Environment

v2 aloha-v2.lab.gend.vn `main-MBPUWBZ7.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · manager Shamrock Capital Advisors, fund 296; Coalesce Capital, fund 361744384 · 2026-12-16 · no Save

### Relates to

KS-670 · KS-1158 · KS-1350

### Parent

KS-1343
```

---

## PV-2 — Bug (WITHDRAWN 2026-12-23, do not file)

**Summary:** `FT-PV2 — Private Fund Setup tab: Lowest Level Sub-Asset Class editable and required`

```markdown
**Severity: Medium.** A Private fund can be re-classified from the tab at any stage, which v1 blocks.

## Problem

On the Private tab, v1 keeps Lowest Level Sub-Asset Class disabled at every stage: Pre-One Pager, One Pager, Memo, RFA and Redeeming. v2 makes it editable and required at every stage. Asset Class, L1 and L2 are derived from it, so they change too. On Public, v1 allows edits until Memo (KS-1356 covers the Memo/RFA part).

### Steps

1. v1: open Coalesce Fund II (fund 361744384, saved at Pre-One Pager) → Fund Setup. Lowest Level is greyed out.
2. v2 lab: same fund. Lowest Level is an enabled select marked `*`.
3. Same result on GSP 6.0 (One Pager), Primus Capital Fund X (Memo) and Spectrum Equity XI-A (RFA).

### Expected

- [ ] Private tab: Lowest Level Sub-Asset Class read-only at every stage, as in v1
- [ ] Asset Class, L1 and L2 stay read-only

### Environment

v2 aloha-v2.lab.gend.vn `main-MBPUWBZ7.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · funds 361744384, 382220288, 490078720, 80369664 · 2026-12-16 · no Save

### Relates to

KS-1356 · KS-758 · KS-1350

### Parent

KS-1343
```

---

## PV-3 — Bug (WITHDRAWN 2026-12-23, do not file)

**Summary:** `FT-PV3 — Private Fund Setup tab: Tracking Error editable and required`

```markdown
**Severity: Medium.** From One Pager, a Private fund needs a Tracking Error that v1 neither asks for nor lets the user change.

## Problem

On the Private tab, v1 keeps Tracking Error disabled at every stage and never marks it required. v2 makes it editable at every stage and required from One Pager (One Pager, Memo, RFA). On Public, v1 does require it from One Pager, so v2 may have copied the Public rule.

### Steps

1. v1: open GSP 6.0 (fund 382220288, saved at One Pager) → Fund Setup. Tracking Error is greyed out, no `*`.
2. v2 lab: same fund. Tracking Error is enabled and marked `*`.
3. Same on Primus Capital Fund X (Memo), Spectrum Equity XI-A (RFA) and Shamrock fund 296 (Redeeming, editable).

### Expected

- [ ] Private tab: Tracking Error read-only at every stage
- [ ] Not required at any stage

### Environment

v2 aloha-v2.lab.gend.vn `main-MBPUWBZ7.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · funds 382220288, 490078720, 80369664, 296 · 2026-12-16 · no Save

### Relates to

KS-743 · KS-1350

### Parent

KS-1343
```

---

## C1 — Comment on KS-1355

```markdown
**Same gap on Private Fund Setup (2026-12-16, v2 `main-MBPUWBZ7.js`).** Coalesce Fund II (fund 361744384), Drawdown:
- Step Up/Down During No or blank: v1 disables the step rate and the fee floor. v2 leaves both enabled.
- Stepup Carry No or blank: v1 disables Stepup Carry %. v2 leaves it enabled.
- From Memo, v2 also marks the floors and Stepup Carry % required (Primus Capital Fund X, 490078720; Spectrum Equity XI-A, 80369664).

Please fix both tabs together. Details: Private result doc, Appendix C.
```

## C2 — Comment on KS-1350

Posted text differs from this draft: PV-2/PV-3 lines say "bug drafted, held for PO decision", a PO-question line was added, and "Result doc attached" became the doc filename (not attached).

```markdown
**Private Fund tab UI rules, v1 sandbox vs v2 lab, 2026-12-16 (no Save).** Field inventory, required-by-stage sets, stage options and the Memo/RFA lock list match v1, with these gaps:
- No Fund List or Pipeline Link: KS-1364.
- Lowest Level Sub-Asset Class editable and required at every stage: <PV-2>.
- Tracking Error editable, and required from One Pager: <PV-3>.
- Drawdown conditionals missing: same as KS-1355.
- Back Burner / Turned Down inline instead of a popup: same PO question as KS-1348.
- Custom Risk Benchmark default row missing: same as Q3 / KS-1326.

Not covered: Save, non-Drawdown Private funds. Result doc attached.
```

---

## PV-7 — Bug (filed 2026-12-23 as KS-1430)

**Summary:** `FT-PV7 — Fund Setup tab: Business Address has no address completion and loses line breaks`

```markdown
**Severity: Medium.** Users can't complete an address on v2, and saved addresses are hard to read.

## Problem

In v1, Business Address is a multi-line box with a "Perform address completion" button. v2 has a single-line box and no button, on both the Private and Public tabs. Addresses saved on several lines run together on v2.

### Steps

1. v1: open GSP 6.0 (fund 382220288) → Fund Setup. Type `1600 Amphitheatre Pkwy` in Business Address and click the yellow button. The field changes to "1600 Amphitheatre Parkway, Mountain View, CA 94043-1351, USA", with the message "The address is complete".
2. v2 lab: same fund, same text. There is no button, and no suggestions appear.
3. Open Coalesce Fund II (fund 361744384). v1 shows each address line on its own line. v2 shows "36th FloorNew York, NY 10158United States of America".

### Expected

- [ ] Business Address has the address completion button on Private and Public, as in v1
- [ ] The button completes the address and shows v1's message
- [ ] A saved multi-line address keeps its line breaks on screen
- [ ] The button is disabled when Business Address is locked (Memo, RFA)

### Environment

v2 aloha-v2.lab.gend.vn `main-LFB2ESHE.js` · v1 workbench-app sandbox · funds 382220288, 361744384, Public 386570240 · 2026-12-23 · form only, no Save

### Relates to

KS-760 · KS-1350

### Parent

KS-1343
```

**Note:** KS-760, which specified the button, has status VOID, but the button works on the v1 sandbox today.

## C3 — Replacement for comment 21747 on KS-1350 (posted 2026-12-23, with KS-1430 and the doc name filled in)

```markdown
**Private Fund tab UI rules, v1 sandbox vs v2 lab, corrected 2026-12-23 (no Save, v2 `main-LFB2ESHE.js`).** Nine Private funds compared across Pre-One Pager, One Pager, Memo, RFA, Back Burner, Turned Down, Exited and Zero Balance. Fields, required marks and locks match v1, with these gaps:

* Business Address has no address completion and loses line breaks: <PV-7>.
* Custom Risk Benchmark default row missing: same as Q3 / KS-1326.
* Back Burner / Turned Down inline instead of a popup: same PO question as KS-1348.

**Correction:** the 2026-12-16 version said v1 locks Lowest Level and Tracking Error on Private at every stage. That was a test error. Private follows the same rules as Public, so no PO decision is needed.

**PO question:** 36 Private funds are saved with the group "Buyout and Growth Equity" as Lowest Level. v1 shows L2 = Buyout and Tracking Error 14. v2 shows L2 = Buyout and Growth Equity and a blank Tracking Error. Which should v2 show?

Fixed since 2026-12-16: KS-1364, KS-1355. Not covered: Save.
```
