**Status:** Draft · **Observed:** 2026-11-30 · **Owner:** Bình Hà Khoa (BA) · **Epic:** [KS-1241](https://gendvn.atlassian.net/browse/KS-1241)

# Aloha v2 vs v1: parity re-baseline, by section

Each section of v2 (`aloha-v2.lab.gend.vn`) was checked against v1 (`workbench-app.lab.gend.vn`) on the current sandbox builds, using the BA's own account. This replaces the August comparison, which is now out of date. **Scope is controls and fields first, with one value check per screen.** Fund Setup is not repeated here because [KS-1242](https://gendvn.atlassian.net/browse/KS-1242) covers it.

**Rules applied:**

- A **Bug** is something v1 has and v2 is missing or gets wrong.
- A **PO note** is something only v2 has, or a redesign KS asked for.
- A panel marked **Demo** in v2 is ignored, because dev is still building it.
- **⚠️ Verify** means the item could not be confirmed in this pass.

## Verdict

**23 bugs across 6 proposed stories. Eight of them are High, and 8 more items need a second look (⚠️ Verify).** The biggest gaps are in the **Risk Model** (Output and History tabs) and the **Portfolio lists** (clicking a row does nothing, grouping and export are missing, and two Private columns are missing).

Several areas that had gaps in August are now **at parity**: the **Cash Forecast Model**, the **Equity Beta Scenario Test**, the **Pipeline Dashboard** and the **Upload** dialog.

## Recommended story order

| # | Code | Story | Bugs (H/M/L) | Why this order |
|---|---|---|---|---|
| 1 | **PL** | Pipeline | 1 / 1 / 1 | Small, and continues straight on from Fund Setup (the same funds and stages). A quick close-out |
| 2 | **PF** | Public and Private Funds lists | 3 / 4 / 0 | Users open these every day, and they are the way into every fund page |
| 3 | **FD** | Fund page (all tabs except Fund Setup) | 0 / 1 / 0 | Depends on the PF row click. Tabs are mostly at parity already |
| 4 | **RM** | Risk Model | 3 / 3 / 0 | Largest functional gap. Needs dev capacity, so file it early even if it is tested later |
| 5 | **SH** | Shell, headline figures, Total Endowment | 1 / 3 / 1 | Widgets spread across every page. Upload is folded in here |
| 6 | **CF·EB** | Cash Forecast and Equity Beta | 0 / 1 / 0 | Close to parity. One bug plus checks |

These are bug counts, before any fixes. Each story still runs its own full pass and may find more.

## Differences by section

### PL — Pipeline

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| PL-a | Bug | The Responsible column shows the person's name | Every row shows `[object Object]` | **H** |
| PL-b | Bug | The Overview list has **Export Excel File** | No export | M |
| PL-c | Bug | Every fund in each stage group is listed | Each group is cut off with `Show More Funds (77 more)` | L |
| — | ✓ | The Dashboard shows Fund Count, Pipeline Movement and Selectivity Metrics with dates | Same tables and same values | — |
| — | ✓ | Clicking a row opens the fund page | Same, in a new tab | — |

### PF — Public and Private Funds lists

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| PF-a | Bug | Clicking a row opens the **Ratings dialog** (Ratings · Rating History · Team Rating History). The ↗ icon on the row opens the fund page | Clicking a row does nothing. There is no ↗ icon | **H** |
| PF-b | Bug | Private list has **Commitment** and **Unfunded** columns | Both missing | **H** |
| PF-c | Bug | Headline figures shown on the list (v1 re-scopes Beta and NAV: Public `0.583` / `7.55 Billion`) | No headline figures on either list. **Corrected 2026-11-30:** per KS A6 (*"Should remain the same regardless of what screen you are on"*) v2 shows the global At a Glance values, not v1's scoped ones. Whether they show here at all is an open KS question | M |
| PF-d | Bug | Public: **Group by Asset Class / Show Funds Only** | Only Expand All / Collapse All | M |
| PF-e | Bug | Private: **Group by Asset Class / Group by Manager / Manager - Sub** | Only Expand All / Collapse All | M |
| PF-f | Bug | **Export Excel File** on both lists | No export | M |
| PF-g | Bug | Est Daily NAV shown in full (`151,583,472`) | Rounded (`$151.6M`) | M |
| PF-h | ⚠️ Verify | — | The Private list's row click was not tested separately | M |
| — | ✓ | Rating values for ACK Asset Partners II | All 15 columns match | — |
| — | PO note | Lists open on the Ratings view | Opens on a new **Returns** view (adds BM FYTD and a Beta column, which is empty on group rows) | — |

### FD — Fund page

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| FD-a | Bug | Header shows Location, Hard Lockup, High Watermark, Performance Fee, Management Fee, Inception Date and KS Inception Date | A one-line summary. **Location, Hard Lockup and High Watermark are missing** | M |
| FD-b | ⚠️ Verify | Rating: Conviction is a dropdown | Conviction is a 0–10 slider. Check that it offers the same values | L |
| — | ✓ | Tabs: Fund Setup, Rating, Checklist, Model, Peer Analysis, Finpilot | Same tabs, with Model renamed **SM Public Model** | — |
| — | Demo | Rating History / Team Rating History | History table carries a `NOTE DEMO` column. Ignored | — |
| — | PO note | — | New **Overview** tab (growth chart, KPI cards, Auto Score) | — |

### RM — Risk Model

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| RM-a | Bug | Output: Total Risk table, **Risk Allocation by Asset Class** chart, **Top Risk Contributors** chart, **Top Ten by Index**, **Top Ten by Region**, **Top Ten Manager Contributors** | Total Risk table only | **H** |
| RM-b | Bug | History: From/To dates, **Run mode**, **Only Owner**, Clear. Columns: As of Date · User · Run Mode · Run Time · Link. Every run listed | No filters. Columns: Run Date · Total Risk · Exp. Real Ret. Last 5 runs only | **H** |
| RM-c | Bug | Parameters → PE NAV Settings: **PE NAV Estimation Methodology** dropdown | The section expands but is empty | **H** |
| RM-d | Bug | Parameters → Basic Settings: **As of Date \***, Benchmark As of Date, Cash Index \* | **As of Date** is missing, and Benchmark As of Date is blank | M |
| RM-e | Bug | Scenario Testing: Reset to default · Save · **Delete** · Run | No **Delete** | M |
| RM-f | Bug | Run is on the Parameters tab | Output also has As of Date + **Run Model**. Confirm both run the same model, or report it as a PO note | M |
| RM-g | ⚠️ Verify | Parameters: Equity row has a Risk input | The Equity row shows `–` in the Risk column | L |
| — | ✓ | Total Risk values for 2026-11-27 | All rows match | — |
| — | PO note | — | Shared scenario selector (`+ New scenario`, `Save as…`) | — |

### SH — Shell, headline figures, Total Endowment

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| SH-a | Bug | Overview **asset table**: Asset · Benchmark · Beta · Est Daily NAV · % of FAD · MTD · QTD · FYTD · 3/5/10 Years, with policy-benchmark rows, **Add Filter** and **Export Excel File** | No equivalent anywhere | **H** |
| SH-b | Bug | **Owned by KS** checkbox under Search | Missing | M |
| SH-c | Bug | **Return (Public)**, **Return (Private)** and **Liquidity** tabs open Solovis reports in a new tab | No entry point for any of the three | M |
| SH-d | Bug | Settings: Cash Index \*, Risk Free Rate \*, Equity Beta Benchmark \* as **dropdowns, pre-filled** (e.g. `FTSE 3 Month T-Bill Index`) | Opens a dialog now, but with 3 **empty free-text boxes**, ticker placeholders and no required marks | M |
| SH-e | Bug | **Total Unfunded Commitments** links to its Solovis report | Plain text | L |
| — | ✓ | Pipeline headline shows stage counts | Same counts. The Public and Private gap is covered by PF-c | — |
| SH-g | ⚠️ Verify | Upload: after a file is chosen, Replace/Merge, Current Data / All Data On Table and Sync with Dynamo | The dialog matches (same 4 file types). Options after choosing a file were not tested, because no file was uploaded | M |
| SH-h | ⚠️ Verify | Endowment Historical Returns chart with an asset dropdown (Overview) | The chart sits inside the Demo-badged Performance Summary and showed `Loading…` | M |
| SH-i | ⚠️ Verify | — | The sidebar `IMG Team · Endowment Portal` and the top-bar user are both shown (KS D1). Check whether this is still open | L |
| — | Demo | — | Performance Summary, Top Funds, Bottom Funds. Ignored | — |
| — | PO note | — | **Cash Balance** KPI card, Allocation section, Risk Overview on the dashboard | — |

### CF·EB — Cash Forecast and Equity Beta Models

| # | Type | v1 | v2 | Sev |
|---|---|---|---|---|
| EB-a | Bug | Scenario Test as-of: `11/27/2026 16:01 HST` | `11/27/2026 09:01 HST`. Same run, 7 hours earlier | M |
| CF-a | ⚠️ Verify | **NET BETA IMPACT** on Details (raised in August) | Not seen in either build during this pass | — |
| CF-b | ⚠️ Verify | Scenario set dropdown on Hypothetical Flows (My / Team Flows, KS B5) | Dropdown with Edit / Delete / Share / Clone. Check that shared sets show for another user | — |
| — | ✓ | Cash Forecast: Dashboard, Historical Flows (Start/End Date, both charts, PE and RA tables) and Details (Asset Class, Trade Type, Transaction Category, Settlement From/To, the 10-column table, Export CSV) | All present. **Every August gap is closed** | — |
| — | ✓ | Equity Beta Scenario Test categories, including Non-US Developed Equity and Scenario Cash. Prior Day Comparison | All present | — |
| — | PO note | — | **Model Detail** tab is still there (KS C3 said to remove it). New **Scenarios** library page | — |

## Next step

**Drafted 2026-11-30:** `Harness/Documents/06_Agent_Drafts/tickets/2026-11-30_ks-1241-section-parity_drafts.md`, with 6 stories and 20 bugs. Triage dropped 3 rows:

- **RM-e is held.** [KS-1207](https://gendvn.atlassian.net/browse/KS-1207) builds Delete and is in Internal Testing.
- **PL-c is dropped.** `Show More Funds` is what KS-1171 asked for.
- **RM-f is dropped.** Run Model is in KS-1112's scope, and Parameters still has Run.

Nothing has been filed yet.

---

## Appendix — evidence

**Builds:** v1 `workbench-app.lab.gend.vn` (data as of 2026-11-27 16:01 HST). v2 `aloha-v2.lab.gend.vn`: Risk Model v4.2, Cash Forecast Model v2.7, Equity Beta v3.1. Chrome, BA account, 2026-11-30.

**Routes checked:**

| Section | v1 | v2 |
|---|---|---|
| Total Endowment | `#/endowment?tab=Overview · Cash Forecast · Risk · Scenario Test` | `/dashboard#glance` |
| Public / Private | `#/public-fund` · `#/private-fund` | `/public-funds` · `/private-funds` |
| Pipeline | `#/pipeline` (Overview, Dashboard) | `/pipeline` (Overview, Dashboard) |
| Fund page | `#/public-fund-details/744/solovis` | `/reports/public-fund/744/solovis` |
| Models | Total Endowment → Cash Forecast / Risk / Scenario Test tabs | `/models/risk-model` · `/models/cash-forecast-model` · `/models/equity-beta-model` · `/models/scenarios` |

**Value checks:**

- **Total Risk, 2026-11-27.** Total FAD `175.23% / 6.91% / 13.72% / 13.72% / 100.00%` in both.
- **ACK Asset Partners II ratings.** `10.0 ×5 · 13.0% · 1.00 · 13.0% · 3.3% · 16.3% · (5.5%) · (0.2%) · 10.6% · 0.81` in both.
- **Pipeline Fund Count.** Pre-One Pager `67 / 40 / 67`, Back Burner `230 / 220 / 230`, Turned Down `273 / 250 / 273` in both.
- **Cash Forecast.** Total Endowment NAV `$14,065,724,017`, Percent Policy NAV `37.35%`, Current Endowment Beta `0.734` in both.
- **Headline figures.** Equity Beta `0.734`, Risk `13.7%`, Illiquid `36.7%`, NAV `13.86B`. Public Equity Beta: v1 Public scope `0.583`, v2 `0.58`.

**Side observations (v1, not parity bugs):**

- v1's Pipeline header shows Pre-One Pager `87`, while its own Dashboard "Today" column shows `67`. v2 copies both numbers. Worth asking PO which one is right.
- In v1, clicking Return (Public), Return (Private), Liquidity or the Unfunded link opens a Solovis sign-in page in a new tab on the lab instance.

**Side effects of this pass:** none. The ratings, Settings and Upload dialogs were opened and closed without saving. No uploads, no runs.

**RM-a, v1 Output tables (column headers):** Category · Weight · Expected Real Return · Risk · Marginal Risk · Risk Allocation | Index · % Weight of Equity Beta · Risk · Risk Allocation % of Equity Beta Risk · Risk Allocation % of Total Endowment Risk | Region · % Weight of Equity Beta · Risk Allocation % of Equity Beta Risk · Risk Allocation % of Total Endowment Risk | Manager · % Weight of FAD · Risk Allocation % of Total Endowment Risk.

**PF-b, v1 Private columns:** Asset · NAV · Commitment · Unfunded · Edge · Org · Track Record · Overall Rating · Conviction · Tracking Error · Gross Manager IR · Gross Manager Alpha · Risk Adj Strategy Alpha · Gross Total Alpha · Fees · Liquidity Cost · Net Total Alpha · Net IR. v2 Ratings view: NAV · EDGE · ORG · TR · TOTAL RATING · CONV · TRACK ERR · GROSS IR · GROSS MGR ALPHA · STRAT ALPHA · GROSS ALPHA · FEES · LIQ COST · NET ALPHA · NET IR.
