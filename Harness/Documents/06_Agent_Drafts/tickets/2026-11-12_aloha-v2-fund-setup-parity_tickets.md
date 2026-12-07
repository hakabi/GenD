# Aloha v2 — Fund Setup parity · ticket drafts

**Status:** All filed (FS-3 on 2026-11-13) · **Date:** 2026-11-12 · **Pack:** `aloha-ui-rewrite` · **Plan:** `plans/2026-11-12_aloha-v2-fund-setup-parity_plan.md`

## Decide before filing

1. **The v1 sandbox pushes to Finpilot staging when you save.** KS-1239 (created today) says ks-webapp `deploy-sandbox` fund setup "reads and writes Finpilot", with success message `Data Has Been Saved and Pushed to Finpilot`. So "no Dynamo on sandbox" is true, but the sync target is now **Finpilot staging**, an external system. Test funds saved in v1 will land there, and we may not be able to delete them. **Confirm with PO before any Save in v1.** Saving in v2 is likely safe until KS-1239 lands; confirm with dev.
2. **KS-1239 may already own three gaps** (G2, G4, G5). It ports the ks-webapp `fund-setup.component.ts` into v2, which covers manager search, contact email and responsible rules. To avoid duplicates, **C1 asks dev** whether the global dialog is in scope, rather than filing three bugs.
3. **FS-3 is not ready to file.** v2's Pipeline tab required markers and the Save-with-empty-fields behaviour are unverified. The v2 session expired during the check (`/sign-in-error`). Run step 2 of the plan first.

## Drafts

| ID | Type | Summary | Severity | Jira |
|---|---|---|---|---|
| E1 | Epic | Aloha v2 parity review — BA check against v1 (workbench-app) | — | **KS-1241** · relates to KS-1102 |
| FS | Story | FS — Fund Setup parity, v2 vs v1 | — | **KS-1242** · parent KS-1241 |
| FS-1 | Bug | FS-1 — Fund Setup dialog, Pipeline tab: new fund's stage not shown or confirmed (expected Pre-One Pager) | Low (was High; corrected 2026-11-13) | **KS-1243** · parent KS-1241 · relates to KS-1116, KS-1171, KS-713, KS-644, KS-893 |
| FS-2 | Bug | FS-2 — Fund Setup dialog: asset-class fields not derived from sub-asset class | Medium | **KS-1244** · parent KS-1241 · relates to KS-1116 |
| FS-3 | Bug | FS-3 — Fund Setup dialog: required fields not marked or enforced | Medium | **KS-1246** · parent KS-1241 · relates to KS-1116, KS-907 · filed 2026-11-13 |
| C1 | Comment on KS-1239 | Scope check: does the global dialog belong to this story? | — | **Posted**, comment id 21407 |

**Filing notes (2026-11-12):** The KS create screen has no Priority field, so severity is written as the first line of each bug description. The bugs have no screenshots attached yet. The branch is still `<fill in>` in both bugs. No issue was transitioned.

**Held, not drafted:** G7b — whether v2's Modeling tab has a Private option with v1's Fund List section (KS-758). Not checked in either app.

**Filing order:** E1 → FS (parent E1) → FS-1, FS-2 (parent E1) → link each as described → post C1. Read each key back before linking (house rule §7.3).

---

## E1 — Epic

**Summary:** `Aloha v2 parity review — BA check against v1 (workbench-app)`
**Labels:** `aloha`, `aloha-v2`, `v2-parity` · **Links:** relates to KS-1102 · **Assignee:** BA

```markdown
## Goal

BA checks **Aloha v2** (`aloha-v2.lab.gend.vn`) against **v1** (`workbench-app.lab.gend.vn`) as a user would, and files every missing function, field or rule as a Bug. v2 must do everything v1 does; layout and styling from the redesign are not bugs. This runs independently of QA, and QA rechecks every Bug filed here. Sandbox only. No production.

## Scope

* One Story per feature area, Fund Setup first
* Each Bug links `relates to` the KS-1102 ticket that owns the feature
* "v1" means the workbench-app sandbox, not the V1 mockup
* Something v2 has and v1 lacks is a note for PO, not a Bug

## Sequence

Fund Setup -> Pipeline -> Public / Private Funds -> Models (order to confirm)
```

*≈ 120 words.*

---

## FS — Story

**Summary:** `FS — Fund Setup parity, v2 vs v1`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup`

```markdown
## FS — Fund Setup parity

Test Fund Setup in v2 against v1 (workbench-app) on the sandboxes, and file each gap as a Bug under this epic. Covers the global Fund Setup dialog (Pipeline and Modeling tabs) and the Fund Setup tab on the Public Fund and Private Manager pages.

### Acceptance

- [ ] v1 vs v2 field inventory recorded for the dialog and both detail-page tabs
- [ ] Validation, create and edit run with `ZZ BA TEST <yyyymmdd> <n>` funds, removed afterwards
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1116 · KS-1158 · KS-1163 · KS-1190 · KS-1239

### Parent

<E1>
```

*≈ 95 words.*

---

## FS-1 — Bug · High

**Summary:** `FS-1 — Fund Setup dialog, Pipeline tab: no pipeline stage selector`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup` · **Links:** relates to KS-1116, KS-1171

```markdown
## Problem

v2 creates a pipeline fund with no choice of stage. v1 shows a stage selector above General, default `1 - Pre One Pager`.

### Steps

1. v1 (workbench-app): top bar → Fund Setup → Pipeline. The stage selector is above General.
2. v2: top bar → Fund Setup → Pipeline. There is no stage selector.

### Expected

- [ ] Stage selector shown, with the same options and default as v1
- [ ] A fund saved at a chosen stage appears under that stage in v2 `/pipeline`

### Environment

v2 sandbox, branch `<fill in>` · v1 sandbox · observed 2026-11-12 · v1 and v2 screenshots attached

### Relates to

KS-1116 · KS-1171

### Parent

<E1>
```

*≈ 85 words. KS's answer A4 recorded this gap on 2026-09-11. It is still open.*

### FS-1 correction, 2026-11-13. Applied to KS-1243 on 2026-11-13.

The summary and description were replaced, and a link to KS-713 was added. All three were read back. The old text is archived at `2026-11-12_aloha-v2-fund-setup-parity_evidence/KS-1243_archive_2026-11-13.md`. Status is unchanged (To Do).

v1's stage control is **disabled** and fixed at `1 - Pre-One Pager`, so v1 offers no stage choice either. This matches KS-713: the top-bar popup creates pipeline funds "Default to Pre-One Pager Status". The real gap is narrower: v2 doesn't show the stage, and it's unverified whether v2 saves new funds at Pre-One Pager.

**Proposed summary:** `FS-1 — Fund Setup dialog, Pipeline tab: stage not shown, Pre-One Pager default unverified`

```markdown
**Severity:** Low. Raise to High if checkbox 1 fails.

## Problem

v1's Fund Setup dialog shows the stage `1 - Pre-One Pager` above General, read-only, so every pipeline fund created there starts at Pre-One Pager (rule from KS-713). v2's dialog shows no stage. It is not yet known which stage v2 saves the new fund at.

### Steps

1. v1 (workbench-app): top bar → Fund Setup → Pipeline. The stage shows `1 - Pre-One Pager` and cannot be changed.
2. v2: top bar → Fund Setup → Pipeline. No stage is shown.

### Expected

- [ ] A fund created from v2's Pipeline tab is saved at `1 - Pre-One Pager` and appears in that group on v2 `/pipeline`
- [ ] The dialog shows the stage `1 - Pre-One Pager`, read-only, as in v1

### Environment

v2 sandbox, branch `<fill in>` · v1 sandbox · observed 2026-11-13

### Relates to

KS-1116 · KS-1171 · KS-713

### Parent

KS-1241
```

*Evidence: v1 DOM, 2026-11-13. The `p-splitbutton` that holds `1 - Pre-One Pager` has both its default button and its menu button `disabled: true`. Screenshot: `2026-11-12_aloha-v2-fund-setup-parity_evidence/FS-1_v1_stage-locked-pre-one-pager.png`. Related rules: KS-713, the popup creates pipeline funds at Pre-One Pager. KS-778, unlocked fields push from Aloha to Dynamo on every Save, at any stage. KS-896, at Pre-One Pager or One Pager nothing syncs back from Dynamo. KS-893, a fund's stage can be changed only on its Fund Setup tab, with options set by its current stage. No ticket found says Pre-One Pager is the only stage pushed to Dynamo.*

### FS-1 rewrite for dev, 2026-11-13. Applied to KS-1243 on 2026-11-13.

The summary and description were replaced and a link to KS-893 was added; all were read back. The text it replaced is archived at `2026-11-12_aloha-v2-fund-setup-parity_evidence/KS-1243_archive_2026-11-13_v2.md`. Status is still To Do. After the edit, Jira showed the BA as assignee. Before, it showed dev; this edit didn't touch that field.

Explains the inferred rule and makes a suggestion, and says plainly that no ticket locks the stage in the popup.

**Summary:** `FS-1 — Fund Setup dialog, Pipeline tab: new fund's stage not shown or confirmed (expected Pre-One Pager)`

```markdown
**Severity:** Low. Raise to High if checkbox 1 fails.

## Problem

v1's Fund Setup dialog shows the stage `1 - Pre-One Pager` on the Pipeline tab, and the control is disabled. v2 shows no stage, and we haven't confirmed which stage v2 saves a new fund at.

## Rule (inferred, PO to confirm)

No ticket says "lock the stage in the popup". The lock in v1 follows from three Done tickets:

* **KS-713:** the Pipeline option defaults to Pre-One Pager and has only the fields required at Pre-One Pager.
* **KS-644:** a fund not yet in Dynamo starts at Pre-One Pager.
* **KS-893:** stage moves happen later, on the fund's Fund Setup tab.

So Pre-One Pager is the only valid starting stage. One Pager needs fields the popup doesn't have, and Back Burner or Turned Down means declining the fund (KS-885).

## Suggestion

* Set the stage to `1 - Pre-One Pager` in code. The user doesn't choose it.
* Show the stage read-only, so the user knows where the fund lands.
* Keep stage changes on the fund's Fund Setup tab only.

### Expected

- [ ] A fund created from v2's Pipeline tab is saved at `1 - Pre-One Pager` and appears in that group on `/pipeline`
- [ ] The dialog shows `1 - Pre-One Pager`, read-only

### Environment

v2 sandbox, branch `<fill in>` · v1 sandbox · observed 2026-11-13

### Relates to

KS-1116 · KS-1171 · KS-713 · KS-644 · KS-893

### Parent

KS-1241
```

*≈ 240 words with headings and the key list, or about 170 without the Rule section, which serves as the evidence block. Change from the live version: the Rule and Suggestion sections are added, Steps is dropped (Problem now covers it), and KS-893 is added to Relates to. Applying it needs a summary and description edit plus one new link, KS-893. Archive the live text first.*

**Stage-control rules in Jira** (searched 2026-11-13: 81 tickets matching stage, pipeline status, Pre-One Pager, Dynamo with lock/disable/push, or Fund Setup with dropdown/stage; every description and comment was scanned)

| Ticket | Rule | Applies to |
|---|---|---|
| KS-644 (Done, 2023-10) | A fund "that has not been uploaded to Dynamo: The default state is Pre-One Pager". A fund already in Dynamo shows its current state from the Dynamo API | Fund Setup tab |
| KS-713 (Done, 2024-02) | The popup "only include fields required at the Pre-One Pager Status". Pipeline option: "Default to Pre-One Pager Status" | **Top-bar popup** |
| KS-674 (Done, 2023-12) | Aloha can select only 0 Back Burner to 4 RFA. "Only Dynamo can update pass 4 - RFA". At P/R/Z/X the status is locked | Fund Setup tab |
| KS-776 (Done, 2024-06), comments 11973 and 11974 | Once saved at RFA, the pipeline status locks in Aloha. Changes after that are made in Dynamo | Fund Setup tab |
| KS-783 (Done, 2024-06) | Memo locks the same fields as RFA, except the stage dropdown. At Turned Down the stage stays unlocked | Fund Setup tab |
| KS-893 (Done, 2025-03) | The stage dropdown offers only moves allowed from the current stage; the rest are greyed out. From Pre-One Pager: Back Burner, Turned Down, One Pager. RFA: locked | Fund Setup tab |
| KS-896 (Done, 2025-04), comments 13235 and 13237 | Users run the pipeline in Aloha up to Memo/RFA, then ops take over in Dynamo. At Pre-One Pager or One Pager nothing syncs back from Dynamo | Sync |
| KS-778 (Done, 2024-06) | Every Save pushes the unlocked fields from Aloha to Dynamo, at any stage. Only locked fields sync back overnight | Sync |

**No ticket explicitly says "disable the stage control in the popup".** The disabled control in v1 follows from KS-713 plus KS-644. **Inference, not stated in any ticket:** the popup collects only the Pre-One Pager required fields, so it can't let a user create a fund at One Pager or later. Back Burner and Turned Down count as declining a fund (KS-885), which makes no sense for a new one. That leaves Pre-One Pager as the only valid stage, which is why the control is fixed.

**Was stage switching ever allowed in the popup? No ticket says so** (searched 2026-11-13). The JQL matched any of: `Fund Setup button`, `Fund Set Up button`, `Fund Setup popup`, `Fund Setup pop-up`, `Fund Setup dialog`, `manual fund`, `Fund Purpose`, `+ Fund Setup`, `Fund Setup screen`, `main page` or `new fund` in any text, or `Fund Setup` in the summary. It returned 165 tickets from 2021 to 2026, across 2 pages. Every description and comment was scanned for stage words next to switch, select, change, default, disable or lock.

| When | Ticket | What it says about the popup |
|---|---|---|
| 2023-08 | KS-599 (Done) | The webapp gets a Fund Setup modal that creates Public and Private funds. Pipeline stages didn't exist yet |
| 2023-10 | KS-644 (Done) | Stage rules are added, but on the **Fund Setup tab**. A fund not yet in Dynamo defaults to Pre-One Pager |
| 2024-02 | KS-713 (Done) | The popup gets Modeling and Pipeline options. Pipeline "Default to Pre-One Pager Status". Only fields required at Pre-One Pager are included. In comment 11743 the PO asks to keep only those required fields: "We want to make it simple to create a new fund", and users fill the rest on the fund's own page |
| 2024-03 | KS-724 (Done) | Follow-up to KS-713. It unlocks **Fund Liquidity Type** in the popup. Stage isn't mentioned |
| 2024-03 to 04 | KS-727, KS-745, KS-746, KS-754, KS-758 (Done) | Changes to the popup's Modeling tab. Stage isn't mentioned |
| 2025-02 | KS-871 (VOID) and KS-885 (Done) | A different "popup": the decline-reason dialog on the Fund Setup tab. Not the top-bar dialog |

**Conclusion:** the stage in the top-bar popup has been fixed at Pre-One Pager since KS-713 created the Pipeline option. No ticket allowed switching it and later took that back. Every stage-switch rule (KS-893, KS-674, KS-776, KS-783, KS-885) is about the **Fund Setup tab** on the fund page. Local docs agree: `Dynamo Server/API/Current API/pipeline_api_in_use.md` lists `PREONE: '1 - Pre-One Pager'` and lists no locked fields at "New / Pre-One Pager / One Pager". Not checked: Confluence, and the ks-webapp git history, which isn't in this workspace.

**Rule check, 2026-11-13.** The rule as stated by BA: "only Dynamo can create other states for a fund, and Aloha only creates funds at Pre-One Pager".

| Part of the rule | Verdict | Source |
|---|---|---|
| Aloha can set only some stages | **Confirmed, but wider than stated.** Aloha can move a fund across 0 Back Burner, 1 Pre-One Pager, 2 One Pager, 3 Memo, 4 RFA, and T Turned Down (added later) | KS-751 (Done): "Aloha can move a fund status from 0 - 4. Dynamo can move a fund status from 0 - T". KS-674. KS-805 adds T to Aloha's dropdown. KS-893 sets the allowed moves |
| Only Dynamo sets the stages after RFA | **Confirmed.** P Portfolio, R Redeeming, Z Zero Balance and X Exited are set in Dynamo only. Once a fund is saved at RFA, its stage locks in Aloha | KS-674: "Only Dynamo can update pass 4 - RFA". KS-776 comments 11973 and 11974. API doc §5.6: RFA and the portfolio stages lock every field |
| Funds created in Dynamo come into Aloha at their Dynamo stage | **Confirmed.** The nightly import creates any Dynamo fund that Aloha doesn't have yet, at whatever stage Dynamo holds | API doc §7.1 `POST /pipeline/import`: "New fund → Mongo: create". KS-644: a fund already in Dynamo shows the stage the Dynamo API returns |
| Aloha creates new funds only at Pre-One Pager | **Not true. Only the top-bar popup is fixed at Pre-One Pager.** Observed in v1 on 2026-11-13: on the Fund Setup tab of a fund not yet in Dynamo, the stage starts at Pre-One Pager but the control is enabled. All six options are selectable: 0 Back Burner, 1 Pre-One Pager, 2 One Pager, 3 Memo, 4 RFA, T Turned Down. **None is greyed out, which differs from KS-893's moves from Pre-One Pager.** So a user can first save a fund to Dynamo at One Pager, Memo or RFA, subject to that stage's required fields. Not saved, so whether the server accepts it is ⚠️ not observed | KS-713 (popup). KS-644 (tab default). KS-893 (allowed moves). KS-686 comment 11621. Fund checked: manual public fund `HKB1`, fundId 1225, empty PipelineId, `#/public-fund-details/1225/manual`. Menu items read from the DOM: 6 `p-menuitem`, none `p-disabled`. Screenshot: `2026-11-12_aloha-v2-fund-setup-parity_evidence/RULE_v1_fund-setup-tab_new-fund_stage-options.png` |
| Sync direction by stage | At 0–4, Aloha's data wins. At P–T, Dynamo's data wins. Only locked fields sync back from Dynamo overnight | KS-751, KS-778, KS-896 |

**Corrected wording:** *Aloha creates and moves pipeline funds from Back Burner through RFA, plus Turned Down. Only Dynamo moves a fund past RFA (Portfolio, Redeeming, Zero Balance, Exited). The top-bar popup always creates a fund at Pre-One Pager. A fund's own Fund Setup tab can first send it to Dynamo at any stage from Back Burner to RFA, or Turned Down. Funds created in Dynamo come into Aloha overnight at their Dynamo stage.*

**Possible v1 gap, for PO:** KS-893 says that from Pre-One Pager only Back Burner, Turned Down and One Pager are allowed. For a fund not yet in Dynamo, v1 also offers Memo and RFA. Either KS-893 covers only funds already in the pipeline, or this is a v1 bug. Not a v2 parity item until PO decides.

### Q-PO1. Question for PO: stage choices for a fund not yet in Dynamo. Posted on KS-1242, 2026-11-23, comment id 21447.

*As posted, the last line reads "Screenshot to follow." The BA attaches the screenshot by hand, because the Jira tool can't upload files.*

*Where to send it: a comment on KS-1242 (FS story) or a direct message to PO. About 120 words. Attach `RULE_v1_fund-setup-tab_new-fund_stage-options.png`.*

```markdown
**Question for PO: stage choices for a new fund** · v1 sandbox · 2026-11-13

On a fund's **Fund Setup tab**, a fund not yet sent to Dynamo starts at `1 - Pre-One Pager`, and the stage menu offers all six stages: Back Burner, Pre-One Pager, One Pager, Memo, RFA, Turned Down.

KS-893 says that from Pre-One Pager only **Back Burner, Turned Down and One Pager** are allowed.

Which rule should v2 follow?

1. KS-893 applies here too. Memo and RFA should be greyed out, so v1 has a bug.
2. A new fund may start at any stage up to RFA. KS-893 covers only funds already in the pipeline.

The top-bar Fund Setup popup is not affected. It always creates at Pre-One Pager (KS-713).

Evidence: fund `HKB1` (fundId 1225, no Dynamo ID). Screenshot attached.
```

**Comment coverage, re-check 2026-11-13:** 874 unique comments were read across the three searches. Only KS-939 had its comments cut off (20 of 58); the other 38 were fetched separately and included. A second, looser scan flagged any comment that mentions the popup and a stage in the same text. It found 12, none about stage switching in the popup. JQL `text ~` also searches comments, so tickets that match only through a comment were already in the result sets. Limit: a comment that uses none of the search terms, in a ticket that also doesn't match, would not be found.

---

## FS-2 — Bug · Medium

**Summary:** `FS-2 — Fund Setup dialog: asset-class fields not derived from sub-asset class`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup` · **Links:** relates to KS-1116

```markdown
## Problem

In v1, choosing the Lowest Level Sub-Asset Class fills three read-only fields: `Asset Class`, `Fund Sub Asset Class Level 1` and `Fund Sub Asset Class Level 2`. The Modeling tab marks all three as required. v2 has only a `Sub-Asset-Class` dropdown on both tabs.

### Steps

1. v1 (workbench-app): Fund Setup → Pipeline, then Modeling. Pick a Lowest Level Sub-Asset Class.
2. v2: same path. Pick a Sub-Asset-Class.

### Expected

- [ ] Both tabs show Asset Class, Level 1 and Level 2, filled from the sub-asset class as in v1
- [ ] The dropdown label reads `Lowest Level Sub-Asset Class`
- [ ] A saved fund shows the same asset class in v1 and v2 fund lists

### Environment

v2 sandbox, branch `<fill in>` · v1 sandbox · observed 2026-11-12 · screenshots attached

### Relates to

KS-1116

### Parent

<E1>
```

*≈ 110 words. ⚠️ Not observed: whether v2 derives these on the server at save time. If it does, checkbox 3 passes and only the display gap remains.*

---

## FS-3 — Bug · Medium · verify before filing

**Summary:** `FS-3 — Fund Setup dialog: required fields not marked or enforced`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup` · **Links:** relates to KS-1116

**Verified 2026-11-13. Ready to file.** v2 marks nothing as required on either tab. An empty Save on either tab gives only `Save failed.` and doesn't say which field is missing. v1's own empty-Save behaviour was **not tested**, because a Save in v1 may push to Finpilot staging (decision 1). So the second checkbox asks for the fields to be named, not for v1's exact behaviour.

```markdown
**Severity:** Medium

## Problem

v2's Fund Setup dialog marks no field as required on either tab. Save with every field empty shows only `Save failed.` and doesn't say which field is missing. v1 marks its required fields with `*` and an orange border as soon as the dialog opens.

Required in v1:
* Pipeline: Fund Manager, Primary Contact: First, Last, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class, Primary Responsible
* Modeling: Fund Manager, Fund Name, Lowest Level Sub-Asset Class, Asset Class, Fund Sub Asset Class Level 1, Level 2

### Steps

1. v1 (workbench-app): top bar → Fund Setup. Required fields show `*` and an orange border.
2. v2: top bar → Fund Setup. No field is marked. Click Save with the fields empty → `Save failed.`
3. Repeat step 2 on the Modeling tab. Same result.

### Expected

- [ ] v2 marks the same required fields as v1 on both tabs
- [ ] Save with a required field empty names or highlights the missing field instead of `Save failed.`

### Environment

v2 sandbox, branch `<fill in>` · v1 sandbox · observed 2026-11-13

### Relates to

KS-1116 · KS-907

### Parent

KS-1241
```

---

## C1 — Comment on KS-1239

*Pointer genre, ≈ 95 words.*

```markdown
**Scope check from BA parity review** · v2 sandbox · 2026-11-12

The global Fund Setup dialog in v2 (KS-1116) differs from v1 (workbench-app) on three points this story's rules touch:

* `Primary Contact Email`: on v1's Pipeline tab, missing in v2
* `Fund Manager`: v1 is a searchable select of existing managers. v2 is free text, so every entry becomes a new manager with no id
* `Responsible`: v1 labels it `Primary Responsible *`

Does KS-1239 cover the dialog as well as the fund-page tab? If yes, please add these to **Done when**. If not, BA will file them under <E1>.
```

---

## Evidence

**E1 / FS.** The BA chose a separate parity epic over Bugs under KS-1102 on 2026-11-12. Duplicate check, JQL run 2026-11-12: `project = KS AND created >= "2026-08-01" AND (summary ~ "parity" OR summary ~ "fund setup" OR labels in ("v2-parity","fund-setup") OR text ~ "Primary Contact Email" OR text ~ "pipeline stage")`. It returned KS-1240, KS-1239, KS-1225, KS-1190, KS-1171, KS-1163, KS-1158, KS-1127, KS-1116 and KS-1102. **No existing parity epic.** None covers G1 or G3.

**FS-1.** Observed 2026-11-12 with Chrome, read-only, dialogs closed without saving. v1 `#/endowment` → Fund Setup → Pipeline: a stage select reading `1 - Pre One Pager` above the General heading. v2 `/dashboard` → Fund Setup → Pipeline: page text lists Fund Manager Name, Primary Contact, Fund Name, Fund Liquidity Type, Sub-Asset-Class, Responsible, Cancel and Save. No stage control. Prior record: `Aloha Modernization/01_UI_Rewrite_KS-1102/Aloha_vs_V1_vs_V2_Comparison.md` row A4: "Fund Setup drops the derived asset-class fields and the Pipeline Stage selector" (2026-09-11).

**FS-2.** v1 Pipeline shows `Asset Class`, `Fund Sub Asset Class Level 1` and `Fund Sub Asset Class Level 2` (no `*`). v1 Modeling shows `Asset Class *`, `Fund Sub Asset Class Level 1 *` and `Fund Sub Asset Class Level 2 *`. v2 Modeling: `find` returned `Fund Type` (combobox "Public"), `Fund Manager Name`, `Fund Name` and `Sub-Asset-Class` only. v2's sub-asset list has 25 options, from Emerging Markets Buyout to Cash in Transit. v1's list was not expanded, so option equality is unverified. Baseline tickets: KS-746, KS-752, KS-754.

**FS-3, re-check 2026-11-13** (Chrome, signed in as BA). v2 Pipeline: the DOM has inputs `fund-setup-pipeline-{manager,contact,fund-name,liquidity,asset-class,responsible}`, none with `required` or `aria-required`. No `*` is shown and Save is enabled. Empty Save on both tabs showed `Save failed.` The network capture showed no API call, so whether the save is rejected in the browser or by the server is ⚠️ not observed. Also not observed: whether v2 Save works with valid data. v1 Pipeline: `*` and an orange border on the 7 required fields when the dialog opens. Save is enabled and was not clicked. Screenshots are in `2026-11-12_aloha-v2-fund-setup-parity_evidence/`: `FS-3_v2_pipeline_empty-save.png`, `FS-3_v2_modeling_empty-save.png`, `FS-3_v1_pipeline_required-markers.png`. Side finding for G7b: v2 Modeling `Fund Type` offers `Public` and `Private`. Whether Private shows v1's Fund List section is still unchecked.

**FS-3, first pass 2026-11-12.** The v2 Modeling screenshot shows no `*` on any label. The v2 Pipeline tab was read as text only, so asterisks were not visible to the check. The re-check at 2026-11-12 hit `https://aloha-v2.lab.gend.vn/sign-in-error` ("We couldn't verify your session"). It was not retried: signing in is the BA's action. Baseline: KS-907, KS-660, KS-797.

**C1.** KS-1239 description (read 2026-11-12, status To Do): "Primary contact email reads `Email`, then falls back to `ContactInfo_Email`" · "A plain name string is a new manager with no id" · "Primary and secondary responsible cannot be the same person". Its reference list names ks-webapp `fund-setup.component.ts`. **Assumption:** in ks-webapp that component is the global popup, and the detail-page tab is `fund-profile` (per KS-1158). If so, KS-1239 already targets the dialog.

**Finpilot (decision 1).** KS-1239: "Port the Finpilot fund-setup behavior from ks-webapp (`deploy-sandbox`)… fund setup reads and writes Finpilot". KS-1225 comment from dev, 2026-11-02: "Done and deploy on sandbox". KS-1240 is the v2 copy of the Finpilot iframe tab (To Do).
