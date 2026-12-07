# KS-1241: Modeling tab check and Primary Contact Email correction

**Status:** Filed and applied on 2026-11-26 · **Date:** 2026-11-26

**Filed:** FS-6 = **KS-1262** (Bug, parent KS-1241, relates to KS-1116, KS-758, KS-1239 and KS-1246). Attachments: #15852 `R3_v1_modeling_private` and #15853 `R3_v2_modeling_private`.
**KS-1246:** description edited (Private Fund required list added, email wording corrected, KS-1262 added to Relates to). Link to KS-1262 added. #15854 `R3_v1_modeling_public` attached. Old text archived at `…_evidence/KS-1246_archive_2026-11-26_v2.md`. All read back; no status was changed.
**Mockups 2026-11-26 (r2):**
- **New:** KS-1262 #15855 `2026-11-26_ks-1262_fs-6-private-fund-list_mockup.png`.
- **KS-1246 #15856:** adds the Modeling Public and Private views and the "being made required" email wording.
- **KS-1242 #15857:** corrected email wording, plus a Private note pointing to KS-1262.
- **KS-1241 #15858:** adds a KS-1262 row and the corrected email row.
- **Superseded:** the same day's first versions, KS-1246 #15849, KS-1242 #15850 and KS-1241 #15851, were permanently deleted at the BA's request; the API confirmed only the r2 versions remain. Local copies are kept in `06_Agent_Drafts/mockups/`. · **Pack:** `aloha-ui-rewrite`

## Verdict

**The Modeling tab has one new gap: the Private fund type.** In v1, choosing Private changes the form to a Private Equity layout with a **Fund List** that can hold several funds under one manager. In v2, choosing Private changes nothing; the same four fields stay. The Public Modeling tab's gaps are already covered by KS-1244, KS-1246 and KS-1239.

**Primary Contact Email:** the v1 UI still shows it **without** `*` (checked 2026-11-26, after the sandbox came back). So KS-1246's wording "is now required in the v1 sandbox" is ahead of v1. Proposed fix: say it is *being made required* (BA decision).

| Modeling tab check | v1 | v2 | Status |
|---|---|---|---|
| Fund Type options | Public Fund · Private Fund | Public · Private | Same meaning; wording only, not a bug |
| Public: fields | Fund Manager *, Fund Name *, Lowest Level Sub-Asset Class *, Asset Class *, L1 *, L2 * | Fund Manager Name, Fund Name, Sub-Asset-Class | Covered by KS-1244 and KS-1246 |
| Public: Fund Manager | Select existing | Free text | Covered by KS-1239 (dev confirmed the dialog is in scope) |
| **Private: layout** | "Private Equity Information" + "Fund List - Fund Name cannot be the same" | Same 4 fields as Public | **New gap → FS-6** |
| **Private: several funds** | Fund Name 1 * plus **Add Fund** | One Fund Name | **New gap → FS-6** |
| **Private: Save** | Disabled until the required fields are filled | Enabled | **FS-6** (required markers stay in KS-1246) |

**Proposed:** file **FS-6** (High, missing function) · edit **KS-1246** with the Private required list and the email wording · add a v2/v1 screenshot to each.

---

## FS-6 — Bug · High

**Summary:** `FS-6 — Fund Setup dialog, Modeling tab: Private fund type has no Fund List`
**Labels:** `aloha`, `aloha-v2`, `v2-parity`, `fund-setup` · **Links:** relates to KS-1116, KS-758, KS-1239

```markdown
**Severity:** High

## Problem

In v1, choosing **Private Fund** on the Modeling tab switches the form to a private-manager layout: a **Private Equity Information** section (Fund Manager, Lowest Level Sub-Asset Class) and a **Fund List** where the user adds one or more funds under that manager. In v2, choosing **Private** changes nothing. The form keeps the Public fields and only one Fund Name.

### Steps

1. v1 (workbench-app): top bar → Fund Setup → Modeling → Fund Type **Private Fund**. The Fund List shows `Fund Name 1 *` and **Add Fund**. Save stays disabled until the required fields are filled.
2. v2: top bar → Fund Setup → Modeling → Fund Type **Private**. The same 4 fields remain. There is no Fund List and no Add Fund.

### Expected

- [ ] Choosing Private shows the Private Equity Information section and the Fund List, as in v1
- [ ] The user can add more than one fund, and two funds in the list can't have the same name
- [ ] Saving creates the manager with every fund in the list

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-26

### Relates to

KS-1116 · KS-758 · KS-1239

### Parent

KS-1241
```

*≈ 150 words. Checkbox 3 is ⚠️ not observed in either app: nothing was saved, because a save may reach Finpilot staging.*

---

## KS-1246 — proposed edit

Two changes to the description. Archive the live text first.

1. **Required in v1 → Modeling**, split by type:
   - `Modeling (Public Fund): Fund Manager, Fund Name, Lowest Level Sub-Asset Class, Asset Class, Fund Sub Asset Class Level 1, Level 2`
   - `Modeling (Private Fund): Fund Manager, Lowest Level Sub-Asset Class, Fund Name 1 (each fund in the Fund List)`
2. **Update note**, replacing the 2026-11-26 line:
   > **Update 2026-11-26:** Primary Contact Email is being made required (BA decision). The v1 UI doesn't mark it yet. v2 should mark and enforce it when KS-1239 adds the field to the dialog.

---

## Evidence

All checks on 2026-11-26 in Chrome, read only. The only actions were form choices: Fund Type set to Private in both apps, and one Add Fund click in v1, which added no row before a name was entered. Both dialogs were cancelled; nothing was saved.

- **v1 Pipeline tab labels:** `Fund Manager *`, `Primary Contact: First, Last *`, `Primary Contact Email` (no `*`), `Fund Name *`, `Fund Liquidity Type *`, `Lowest Level Sub-Asset Class *`, Asset Class, Level 1, Level 2, `Primary Responsible *`.
- **v1 Modeling, Public Fund:** `Fund Manager *`, `Fund Name *`, `Lowest Level Sub-Asset Class *`, `Asset Class *`, `Fund Sub Asset Class Level 1 *`, `Fund Sub Asset Class Level 2 *`. Fund Type options are `Private Fund` and `Public Fund`. `R3_v1_modeling_public_2026-11-26.png`.
- **v1 Modeling, Private Fund:** headings `Private Equity Information` and `Fund List - Fund Name cannot be the same`. Labels `Fund Manager *`, `Lowest Level Sub-Asset Class *`, `Fund Name 1*`. Button `Add Fund`. Save `disabled: true`. `R3_v1_modeling_private_2026-11-26.png`.
- **v2 Modeling, Private:** set with the keyboard; the select reads `Private`. Labels are unchanged (Fund Type, Fund Manager Name, Fund Name, Sub-Asset-Class). Inputs are `fund-setup-modeling-manager`, `-fund-name` and `-asset-class`. There is no Add Fund button, and Save is enabled. `R3_v2_modeling_private_2026-11-26.png`.
- **Baseline tickets:** KS-758 (Fund Setup Button, Private Fund's Modeling tab: rules and the Fund List rebuild), KS-745 and KS-754 (Private Modeling tab fields). Not reread today.
