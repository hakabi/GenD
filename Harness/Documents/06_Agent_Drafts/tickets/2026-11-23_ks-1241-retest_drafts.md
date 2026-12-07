# KS-1241 retest: proposed Jira updates

**Status:** All filed and posted on 2026-11-23 · **Date:** 2026-11-23

**Filed:** FS-4 = **KS-1260** (relates to KS-1190, KS-893, KS-1239) · FS-5 = **KS-1261** (relates to KS-1190). Both have parent KS-1241, and both were read back. KS-1242 now relates to KS-1240.
**Comments posted:** R1 on KS-1243 (21459), KS-1244 (21460) and KS-1246 (21461) · V1 on KS-1242 (21462) · C2 on KS-1239 (21463) · C3 on KS-1171 (21464).
**Mockups attached 2026-11-24** (PNG, light theme, generated from the HTML in `06_Agent_Drafts/mockups/2026-11-24_ks-*_mockup.html`): KS-1241 #15835 · KS-1242 #15836 · KS-1243 #15837 · KS-1244 #15838 · KS-1246 #15839 · KS-1260 #15840 · KS-1261 #15841. Each ticket has exactly 1 attachment, confirmed through the API. **Evidence screenshots attached 2026-11-24:** KS-1243 #15842, KS-1244 #15843 and KS-1246 #15844 (`R2_v2_dialog_empty-save`) · KS-1260 #15845 (`R2_v2_…stage-disabled`) and #15846 (`R2_v1_…stage-menu`) · KS-1171 #15847 (`R2_v2_pipeline_responsible-object`) · KS-1242 #15848 (`RULE_v1_fund-setup-tab_new-fund_stage-options`, for Q-PO1). All confirmed through the API.
**Primary Contact Email now required, 2026-11-26** (the BA's statement that the v1 sandbox now requires it). ⚠️ Not observed: the v1 sandbox API returned `Http failure response … 0 Unknown Error` and the dialog wouldn't open.
- **KS-1246:** description updated, adding Primary Contact Email to v1's Pipeline required list, an update note, an acceptance clause, and KS-1239 in Relates to. A link to KS-1239 was added. Old text archived at `2026-11-12_aloha-v2-fund-setup-parity_evidence/KS-1246_archive_2026-11-26.md`.
- **New mockups attached:** KS-1246 #15849 (email required, footer "6 required fields") · KS-1242 #15850 (email `*`) · KS-1241 #15851 (v1 column "Required *", ticket "KS-1239 · KS-1246"). The 2026-11-24 versions (#15839, #15836, #15835) were permanently deleted from Jira on 2026-11-26 at the BA's request; the API confirmed they're gone. Local copies remain in `06_Agent_Drafts/mockups/2026-11-24_*`.
- **No change needed:** KS-1243, KS-1244, KS-1260, KS-1261 (none mentions the field). In KS-1242, the field appears only in the cycle 2 verdict comment, which isn't edited.
**Changed from the drafts:** "Screenshot attached" became "Screenshot to follow", because the Jira tool can't upload files. V1 adds one line on the Q-PO1 partial answer. No status was changed. · **Pack:** `aloha-ui-rewrite` · **Earlier batch:** `2026-11-12_aloha-v2-fund-setup-parity_tickets.md`

## Verdict

**v2's Fund Setup dialog hasn't changed since 2026-11-12. All three bugs still reproduce.** The progress is on the **fund page's Fund Setup tab** (KS-1190, live since 2026-10-30). It now matches v1 on required markers, derived asset-class fields, Primary Contact Email and Primary Responsible. The retest also found **2 new gaps** and **1 data gap**.

| Ticket | Retest 2026-11-23 | Proposed change |
|---|---|---|
| KS-1241 epic | — | No description edit. Story status goes in the KS-1242 comment |
| KS-1242 FS story | Detail tab (S3) now tested | Post cycle verdict **V1** · add Relates to KS-1240 |
| KS-1243 FS-1 stage | ❌ Still no stage in the dialog | Comment **R1** |
| KS-1244 FS-2 asset class | ❌ Dialog still lacks the fields · ✅ detail tab has them | Comment **R1** |
| KS-1246 FS-3 required | ❌ No markers, `Save failed.` on both tabs · ✅ detail tab has markers | Comment **R1** |
| **New FS-4** | ❌ Detail tab: stage control disabled for a Pre-One Pager fund | File **Bug FS-4**, High |
| **New FS-5** | ❌ Detail tab badge `DYNAMO · P-PORTFOLIO` on a Pre-One Pager fund | File **Bug FS-5**, Low |
| KS-1239 | Dev confirmed 2026-11-18 it covers the dialog. Still To Do | Comment **C2**: empty Primary Contact on the detail tab, is that in scope? |
| KS-1171 | ❌ `/pipeline` Responsible column shows `[object Object]` | Comment **C3**, since KS-1171 is still in Internal Testing |

**Not tested:** whether v2 saves a new fund at Pre-One Pager (KS-1243 checkbox 1). That needs a real Save. The v2 backend may push to Dynamo or Finpilot staging, so it waits for the PO's OK on test data (plan Q6).

**Filing order:** FS-4 → FS-5 (parent KS-1241) → links → R1 on 3 bugs → V1 on KS-1242 → C2 → C3.

---

## FS-4 — Bug · High

**Summary:** `FS-4 — Fund page, Fund Setup tab: stage control disabled, user cannot move a Pre-One Pager fund`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup` · **Links:** relates to KS-1190, KS-893, KS-1239

```markdown
**Severity:** High

## Problem

On a pipeline fund's Fund Setup tab, v2 shows the stage `1 - Pre-One Pager` in a disabled control, so the user cannot move the fund. v1 lets the user move it, limited by the current stage (KS-893).

### Steps

1. v1: open Alpha Europe Long Only (fundId 728118272) → Fund Setup. Open the stage menu. Back Burner, One Pager and Turned Down are enabled, Memo and RFA are greyed out, and a star marks the current stage.
2. v2: open `/reports/public-fund/728118272/pipeline` → Fund Setup. The Fund Pipeline Status control is disabled.

### Expected

- [ ] Stage control enabled for stages 0–3 and Turned Down, as in v1
- [ ] Menu offers only the moves KS-893 allows from the current stage, with the others greyed out
- [ ] RFA and the portfolio stages stay locked (KS-674, KS-776)

### Environment

v2 sandbox, build of 2026-11-20 · v1 sandbox · observed 2026-11-23

### Relates to

KS-1190 · KS-893 · KS-1239

### Parent

KS-1241
```

*≈ 150 words. The v2 list also offers P, R, Z, X and `I - Internal`, which Aloha must never set (KS-674). It's moot while the control is disabled, so it's left out of acceptance; recheck it when the control is enabled.*

---

## FS-5 — Bug · Low

**Summary:** `FS-5 — Fund page, Fund Setup tab: Dynamo badge shows P-PORTFOLIO for every fund`
**Labels:** as FS-4 · **Links:** relates to KS-1190

```markdown
**Severity:** Low

## Problem

The General section's header badge reads `DYNAMO · P-PORTFOLIO` on a Pre-One Pager fund, and also on an RFA fund. The badge doesn't reflect the fund's stage.

### Steps

1. v2: `/reports/public-fund/728118272/pipeline` → Fund Setup. The fund is at `1 - Pre-One Pager`, but the badge reads `DYNAMO · P-PORTFOLIO`.
2. Same on `/reports/public-fund/176328192/pipeline` (an RFA fund).

### Expected

- [ ] Badge shows the fund's current stage, or is removed if it has no data source

### Environment

v2 sandbox, build of 2026-11-20 · observed 2026-11-23

### Relates to

KS-1190

### Parent

KS-1241
```

*v1 has no such badge, so this is a v2-only element. Kept as a Bug because it shows wrong data, not just a layout difference.*

---

## R1 — Retest comment, same text on KS-1243, KS-1244, KS-1246

```markdown
**BA retest 2026-11-23** · v2 sandbox, build of 2026-11-20

Still reproduces in the **top-bar Fund Setup dialog**: no change since 2026-11-12. Screenshot attached.

The fund page's **Fund Setup tab** (KS-1190) already has the expected behaviour: required `*` markers, read-only Asset Class / Sub Asset Class L1 / L2, and `Lowest Level Sub-Asset Class`. The dialog can reuse it.
```

*About 60 words. On KS-1243, add this line: "Checkbox 1 (saved at Pre-One Pager) is not tested yet. It needs a real Save and is waiting for the PO's OK on test data."*

---

## V1 — Cycle verdict on KS-1242

```markdown
**BA cycle 2 verdict** · 2026-11-23 · v2 build of 2026-11-20 vs v1 sandbox

**Dialog (Pipeline and Modeling tabs): ❌ not at parity, unchanged since cycle 1.** KS-1243, KS-1244 and KS-1246 still reproduce. Manager search, contact email and responsible label are covered by KS-1239 (dev, 2026-11-18).

**Fund page Fund Setup tab: 🟡 mostly at parity.**
- ✅ Required markers, derived asset-class fields, Primary Contact Email, Primary Responsible
- ❌ Stage cannot be moved → new **FS-4**
- ❌ Badge shows P-PORTFOLIO for every fund → new **FS-5**
- ⚠️ Primary Contact is empty where v1 shows a name, asked on KS-1239

**Not observed:** Save on any surface, because test data may reach Dynamo or Finpilot staging. Private Manager tab, and the Modeling tab's `Private` option (KS-758).

**Open for PO:** stage choices for a new fund (comment above).
```

*≈ 140 words. Replace FS-4 and FS-5 with the real keys after filing.*

---

## C2 — Comment on KS-1239

```markdown
**Follow-up from BA retest** · 2026-11-23

On the fund page's Fund Setup tab, **Primary Contact** is empty in v2 but filled in v1 for the same fund (Alpha Europe Long Only, fundId 728118272: v1 shows "Drew Dickson"). Is reading the primary contact part of KS-1239's Finpilot read? If not, BA will file it under KS-1241.
```

---

## C3 — Comment on KS-1171

```markdown
**BA check** · v2 sandbox · 2026-11-23

`/pipeline` → Overview: the **Responsible** column shows `[object Object]` on every row. v1's Pipeline tab shows the name, for example "Daniel Jenkins" for Alpha Europe Long Only. Screenshot attached.
```

---

## Evidence

All checks on 2026-11-23 in Chrome. v1 and v2 both signed in through the existing Microsoft session; no credentials were entered. Nothing was saved, except empty Save clicks in the v2 dialog, which were rejected.

- **Dialog:** the inputs are the same 6 `fund-setup-pipeline-*` fields with no `required` attribute. Labels: Fund Manager Name, Primary Contact, Fund Name, Fund Liquidity Type, Sub-Asset-Class, Responsible. No stage text. Empty Save showed `Save failed.` Modeling tab: Fund Type (Public/Private), Fund Manager Name, Fund Name, Sub-Asset-Class (26 options). `R2_v2_dialog_empty-save_2026-11-23.png`.
- **v2 detail tab, Carronade (176328192, RFA):** 25+ labels with `*`, Asset Class / Sub Asset Class L1 / L2 read-only, and `fundpipelinestatus` disabled at `4 - RFA`, which is correct (RFA locks). `R2_v2_detail-tab_carronade_markers_2026-11-23.png`.
- **v2 detail tab, Alpha Europe Long Only (728118272, Pre-One Pager):** the `select#fundpipelinestatus` is `disabled: true`. Options are blank, 0–4, P, R, Z, X, T and `I - Internal`. Badge `DYNAMO · P-PORTFOLIO`. Primary Contact empty. `R2_v2_detail-tab_alpha-europe_stage-disabled_2026-11-23.png`.
- **v1, same fund:** the stage split-button is enabled. The menu has Back Burner, Pre-One Pager (★), One Pager and Turned Down enabled; Memo and RFA carry `p-disabled`. Primary Contact "Drew Dickson". PipelineId and Finpilot ids are present. `R2_v1_detail-tab_alpha-europe_stage-menu_2026-11-23.jpg`. This answers part of Q-PO1: KS-893 applies to funds already in the pipeline.
- **Pipeline:** in v2 `/pipeline`, the Responsible column has 25 visible cells reading `[object Object]`. On v1's Pipeline tab, the same rows show "Jeff Heidsieck" and "Daniel Jenkins". `R2_v2_pipeline_responsible-object_2026-11-23.jpg`.
- **Jira, read 2026-11-23:** KS-1239 comment 21411 (dev, 2026-11-18) confirms the dialog is in scope and the three C1 items will be added; status To Do. KS-1190 Development Complete, comment 21410. KS-1240 deployed 2026-11-20, comment 21443. No replies on KS-1243, KS-1244 or KS-1246.
