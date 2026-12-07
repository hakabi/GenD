# Aloha v2 — BA parity test, starting with Fund Setup

**Status:** Draft · **Date:** 2026-11-12 · **Pack:** `aloha-ui-rewrite` · **Parent epic:** KS-1102

## Recommendation

1. **Start with the global Fund Setup dialog (KS-1116).** It is `Development Complete`, and a read-only look today already shows **8 field-level gaps** against v1 (table below).
2. **Then test the Fund Setup tab on the fund detail pages (KS-1158 · KS-1163).** QA marked both PASSED on 2026-11-05, but by **code audit of the JS bundle**, not by saving a fund. Nobody has tested the business rules yet.
3. **Do not test KS-1190 yet.** It is `To Do` and already owns "Fund Setup, Rating and Checklist parity" on the detail pages. Before filing a detail-page gap, check KS-1190's scope so it isn't filed twice.
4. **Create one tracking epic, `Aloha v2 — BA parity review vs v1`**, with one Story per feature area (Fund Setup first). File each gap as a **Bug** linked `relates to` the dev ticket that owns it. This gives you and QA one list to recheck. Open question Q1 covers the alternative.

## Naming — read before writing any ticket

| Term in this plan | Means | URL |
|---|---|---|
| **v1** | Current Aloha, sandbox | `https://workbench-app.lab.gend.vn/#/endowment` |
| **v2** | Angular 22 rewrite, sandbox | `https://aloha-v2.lab.gend.vn/dashboard` |

⚠️ The older repo and Confluence comparison pages use "V1" and "V2" for the two **mockups**, and "Aloha" for production. Write **"v1 (workbench-app)"** in every ticket so dev doesn't read it as the mockup.

## Parity rule — what counts as a bug

| v2 differs from v1 in… | File? | Severity |
|---|---|---|
| A function is missing or does nothing (save, validation, sync, stage change) | **Bug** | High |
| Data is saved wrong, lost, or not reflected in v1 | **Bug** | High |
| A field, option or required marker is missing | **Bug** | Medium |
| A label differs and changes meaning ("Responsible" vs "Primary Responsible") | **Bug** | Low |
| Layout, colour or card grouping only | **No.** That is the redesign | — |
| v2 has something v1 lacks | **No bug.** Note it for PO | — |

This follows KS's answer A4 (24 Aug): *"functionality of those features should remain the same."*

## Fund Setup — three surfaces in scope

| # | Surface | v1 location | v2 location | Dev ticket | Status | Test now? |
|---|---|---|---|---|---|---|
| S1 | **Global Fund Setup dialog**: Pipeline tab | Top bar → Fund Setup → Pipeline | Top bar → Fund Setup → Pipeline | KS-1116 | Development Complete | **Yes, first** |
| S2 | **Global Fund Setup dialog**: Modeling tab (Public / Private) | Top bar → Fund Setup → Modeling | Top bar → Fund Setup → Modeling | KS-1116 | Development Complete | **Yes, first** |
| S3 | **Fund Setup tab** on Public Fund / Private Manager detail page | Search → fund → Fund Setup tab | Search → fund → Fund Setup tab | KS-1158 · KS-1163 (KS-1190 later) | Internal Testing In Progress | **Yes, second** |
| — | Pipeline list reflects a newly created fund | Pipeline tab | `/pipeline` | KS-1171 | Internal Testing In Progress | Check during S1 |

## Gaps already observed — 2026-11-12, read-only, nothing saved

| ID | Surface | v1 (expected) | v2 (actual) |
|---|---|---|---|
| G1 | S1 | **Pipeline stage selector**, default `1 - Pre One Pager` | No stage selector |
| G2 | S1 | `Primary Contact Email` field | Missing |
| G3 | S1, S2 | Derived read-only `Asset Class`, `Fund Sub Asset Class Level 1`, `Level 2` after choosing the sub-asset class | Missing |
| G4 | S1, S2 | `Fund Manager *` is a **select** with existing managers | Free-text box. Risks duplicate managers (v1 rule KS-745) |
| G5 | S1 | `Primary Responsible *` | Label is `Responsible`. Primary/Secondary semantics unclear (KS-928, KS-943) |
| G6 | S2 | Required markers `*` on Fund Manager, Fund Name, Sub-Asset Class, Asset Class, L1, L2 | No `*` visible on Modeling tab |
| G7 | S2 | Fund Type option `Public Fund` | `Public`. Check that the Private option and its Fund List section exist (KS-758) |
| G8 | S1, S2 | `Lowest Level Sub-Asset Class *` | `Sub-Asset-Class`. Label only, Low |

G1 and G3 match what the 2026-09-11 comparison recorded as KS answer A4 "partly done". They are **still open two months later**, and no open ticket under KS-1102 covers them. **Verify G6 on the Pipeline tab** (not yet checked).

## Test sequence

| Step | What | Writes data? | Output |
|---|---|---|---|
| 0 | Confirm with dev **which branch is deployed** on v2 sandbox. It runs one branch at a time (dev comment on KS-1171). Record it in every bug | No | Branch name in the session log |
| 1 | **Field inventory**, S1 + S2 + S3, v1 beside v2: every field, option list, default, required marker, read-only state | No | Inventory table (appendix A) |
| 2 | **Validation**: Save with each required field empty; save a duplicate fund name (KS-844); a duplicate manager (KS-745) | No, if validation blocks it | Bugs |
| 3 | **Happy-path create**: one Pipeline fund, one Public modeling fund, one Private modeling fund. Name them `ZZ BA TEST <yyyymmdd> <n>` | **Yes**, approved (Q2) | Did it save? Does it appear in v2 Pipeline / Public / Private lists? **Does it appear in v1?** |
| 4 | **Detail-page Fund Setup tab (S3)**: edit and save each section; stage changes and their required fields (KS-660, KS-797, KS-907); lock rules (KS-783, KS-776); Turned Down popup (KS-805, KS-885) | **Yes**, approved (Q2) | Bugs, plus "out of KS-1190 scope?" note |
| 5 | ~~Dynamo sync~~: **not testable**, no Dynamo on sandbox (Q3). List KS-702 / KS-751 / KS-804 as untested in step 6 | — | Caveat line |
| 6 | **Hand to QA**: Story comment, cycle-verdict shape (`_ticket-style.md` §11 B) | — | QA rechecks every linked bug |

Steps 1–4 can all run now. Step 0 (which branch is deployed) still comes first.

## Bug shape — `aloha-ui-rewrite`

```markdown
Summary: [v2 parity] Fund Setup — Pipeline tab has no pipeline stage selector

## Problem
v2 creates a pipeline fund with no stage choice. v1 lets the user pick the stage, default `1 - Pre One Pager`.

### Steps
1. v1 (workbench-app) → Fund Setup → Pipeline: stage selector is shown above General.
2. v2 → Fund Setup → Pipeline: no stage selector.

### Expected
- [ ] Stage selector present with the same options and default as v1
- [ ] Saved fund lands in the chosen stage in v2 `/pipeline` and in v1 Pipeline

### Environment
v2 branch `<branch>` · v1 workbench-app · 2026-11-12 · screenshots v1 + v2 attached

### Relates to
KS-1116
```

Labels: `aloha`, `aloha-v2`, `v2-parity`, `fund-setup`. **One gap per bug.** Bundle Low label-only gaps (G8) into one bug per surface.

## Decisions (BA, 2026-11-12)

| # | Decision |
|---|---|
| Q1 | **New parity epic** `Aloha v2 — BA parity review vs v1`. One Story per feature area. Each Bug links `relates to` the owning dev ticket |
| Q2 | **Saving test funds is allowed** on both sandboxes. BA cleans up the `ZZ BA TEST <yyyymmdd> <n>` records afterwards |
| Q3 | **No Dynamo on sandbox.** Step 5 cannot run here. Record Dynamo sync as `⚠️ Not observed` in the QA handoff. ⚠️ **Superseded in part:** KS-1239 shows the v1 sandbox now pushes fund setup to **Finpilot staging**. Confirm with PO before any Save in v1 (Q6) |
| Q4 | **Scope = S1 + S2 + S3**: global dialog plus the detail-page Fund Setup tab |

## Still open

| # | Question | Default |
|---|---|---|
| Q5 | Same user role and permissions on v1 and v2 sandboxes? A permission difference looks like a missing feature | Assume same; record the account in each bug |
| Q6 | Saving in v1 sandbox pushes to **Finpilot staging** (KS-1239). May BA test funds go there, and can they be deleted? | No Save in v1; save in v2 only |
| Q7 | Does **KS-1239** (To Do, port of the Finpilot fund setup) cover the global dialog? If so, it owns G2, G4 and G5 | Ask dev via comment C1 before filing those |

---

## Appendix A — v1 baseline sources (Fund Setup)

Every Fund Setup rule in v1 came from these tickets. **Read each ticket's description before using it as an expected result.** Only summaries were read for this plan.

| Rule area | Tickets |
|---|---|
| Epics | KS-662 Pipeline — Fund Setup · KS-786 (Fund Setup tab fields) |
| Required fields by stage | KS-660 · KS-797 · KS-907 · KS-893 |
| Lock rules | KS-783 · KS-776 |
| Turned Down / declined | KS-805 · KS-826 · KS-885 · KS-871 (VOID) |
| Dynamo sync | KS-702 · KS-751 · KS-778 · KS-804 · KS-753 · KS-955 (VOID) |
| Manager / fund duplicates | KS-745 · KS-844 |
| Responsible users | KS-928 · KS-943 |
| Asset-class derivation | KS-746 · KS-752 · KS-754 · KS-743 · KS-758 |
| Field changes | KS-771 · KS-782 · KS-785 · KS-806 · KS-808 · KS-834 · KS-838 |
| Past regressions to retest | KS-730 (Sector/Geo blank on tab switch) · KS-846 (fields not saved) · KS-777 |

## Appendix B — v2 tickets under KS-1102 (read 2026-11-12)

**Fund-Setup related:** KS-1239 Port ks-webapp Finpilot fund setup (To Do, created 2026-11-12) · KS-1240 Finpilot iframe tab (To Do) · KS-1116 M11 Global chrome (Development Complete) · KS-1155 / KS-1156 detail pages (Internal Testing In Progress) · KS-1158 Private Manager Fund Setup tab · KS-1163 Public Fund Fund Setup tab · KS-1190 full parity (To Do) · KS-1171 Pipeline (Internal Testing, QA "Partially Fixed").

KS-1163 dev comment, 2026-09-10: covered by KS-1158's PR #33, a shared `FundProfile` component, **"pure restyle"** with the same fields and bindings. So S3 should match v1 field for field. Any missing field there is a regression, not a design choice.

QA comments on KS-1155 / 1156 / 1158 / 1163 (2026-11-06) cite `chunk-Dp6m4PhS.js` code audit as evidence. No save or round-trip is recorded.

**Rest of the tree (for later feature areas):** M0–M4, M7, M8, M10, M11, M12 Development Complete · M5, M9, M13 VOID · M6 In Progress · KS-1151–1154, 1168–1178 fixes · KS-1197–1204 Shared Scenarios 1–8 · KS-1207–1208, 1211–1213 Risk scenario · KS-1217–1228 aloha-web bugs. 68 children in total. JQL: `project = KS AND (parent = KS-1102 OR parent in (KS-1155, KS-1156, KS-1116, KS-1190))`.

## Appendix C — Observation log, 2026-11-12

- v2 `/dashboard` → Fund Setup → **Pipeline**: Fund Manager Name (text) · Primary Contact · Fund Name · Fund Liquidity Type (General / Tranche-Based / Drawdown) · Sub-Asset-Class (25 options, Emerging Markets Buyout … Cash in Transit) · Responsible · Cancel / Save.
- v2 → Fund Setup → **Modeling**: Fund Type (`Public`) · Fund Manager Name (text) · Fund Name · Sub-Asset-Class · Cancel / Save. No `*` markers visible.
- v1 `#/endowment` → Fund Setup → **Pipeline**: stage select `1 - Pre One Pager` · General: Fund Manager * (select) · Primary Contact: First, Last * (select) · Primary Contact Email · Fund Name * · Fund Liquidity Type * (General) · Lowest Level Sub-Asset Class * · Asset Class · Fund Sub Asset Class Level 1 · Level 2 (read-only) · Primary Responsible * · Cancel / Save.
- v1 → Fund Setup → **Modeling**: Fund Type (`Public Fund`) · General: Fund Manager * (select) · Fund Name * · Lowest Level Sub-Asset Class * · Asset Class * · Fund Sub Asset Class Level 1 * · Level 2 * · Cancel / Save.
- **Not checked:** Private Fund variant of Modeling (either app) · v2 Pipeline-tab required markers · any Save · the S3 detail-page tab · option-list equality for Sub-Asset Class and Liquidity Type in v1.
- Both dialogs closed with Close / Cancel. Nothing saved.
