# Aloha Web UI — Current vs. V1 Mockup vs. V2 Mockup

**Status:** Released · **Published:** 2026-09-11 · **Owner:** Bình Hà Khoa (BA)

| | What it is | Where |
|---|---|---|
| **Aloha** | Current production UI, lab instance | `https://workbench-app.lab.gend.vn/#/endowment` |
| **V1** | First mockup, 21 Aug 2026 | `01_UI_Rewrite_KS-1102/mockups/index.html` |
| **V2** | Built implementation | `https://aloha-v2.lab.gend.vn/dashboard#glance` |

Source notes: [Aloha Web UI: V1 vs. V2 Comparison](https://gendvn.atlassian.net/wiki/spaces/FINDS/pages/553549825/Aloha+Web+UI+V1+vs.+V2+Comparison) (Confluence, FinDS).
KS confirmations: [2026-08-24 — Design Review: Questions for KS](https://gendvn.atlassian.net/wiki/spaces/QG/pages/540901379/2026-08-24+Design+Review+Questions+for+KS) (Confluence, QA-GENERIC) — re-read 2026-09-11, unchanged.

Sections I–VII follow the FinDS notes. Section 0 and Section VIII are new findings from this pass.

**Presence legend:** ✅ present · ⚠️ present but different · ❌ absent

**`KS 24 Aug` column** — whether the row is covered by a KS confirmation, and whether V2 has delivered it:

| Mark | Meaning |
|---|---|
| `A5 ✅` | KS confirmed this item — **done** in V2 |
| `A5 ⚠️` | KS confirmed this item — **partly done**, or done differently from what KS asked |
| `A5 ❌` | KS confirmed this item — **not done** in V2 |
| `A5 ?` | KS confirmed this item — **cannot verify** from outside |
| `—` | **No KS ruling.** Not raised in the 24 Aug review — needs a new decision |

---

## Verdict

V1 reproduces Aloha closely and adds new screens. **V2 is a partial build of V1**, not a superset: it keeps
V1's shell and adds real data plus named scenarios, but drops a large amount of content that exists in
**both** Aloha and V1 — most severely in Risk Model → Output, Cash Forecast → Historical Flows, and
Cash Forecast → Details.

**Against KS's 24 Aug confirmations, V2 has delivered 2 of 20 items outright.** Thirteen are not done,
four are partly done, one cannot be checked from outside.

**And most of what this V1-vs-V2 pass found is not covered by any KS ruling at all.** The 24 Aug review
asked about the gap between Aloha and V1. It never asked about the gap between V1 and V2 — which is where
almost all of Sections I, II, IV, V.A/B and VI now sit. Those rows carry `—` below and need a fresh decision.

---

## KS confirmation scoreboard — 24 Aug 2026

All 20 items KS answered, checked against V2 as at 2026-09-11.

| # | Area | What KS asked for | V2 today | Status |
|---|---|---|---|---|
| **A1** | Risk Model | *"Yes, please include the Scenario Testing Tab."* Plus: the tab KS added reflects a **new shared-scenario methodology** — shared scenarios across Cash, Equity Beta and Risk Model; a separate spec was promised. | 4th tab present, fund-level, with `+ New scenario` / `Save as…` / rename / delete | ✅ **Done** — and the shared-scenario capability appears to be in |
| **A2** | Liquidity | *"Just have small box below the 6 boxes, that says 'Liquidity Report'."* | No such box anywhere | ❌ **Not done** |
| **A3** | Pipeline | *"Just updated the design to include it on the side."* | In the sidebar — but as **deal-flow analytics** (stage counts, movement matrix, selectivity metrics) with a 6th stage `Turned Down`. No fund list with the production columns. | ⚠️ **Done differently** |
| **A4** | Fund Setup · Upload | *"Mockup of the popup … functionality of those features should remain the same."* | Both dialogs open. Upload collapses the 4 loaders into one dropdown and **drops Replace/Merge, Current Data / All Data On Table and Sync with Dynamo**. Fund Setup drops the derived asset-class fields and the Pipeline Stage selector. | ⚠️ **Partly done** |
| **A5** | Owned by KS | *"Yes please still include."* | Absent | ❌ **Not done** |
| **A6** | Headline figures | *"Should remain the same regardless of what screen you are on."* | Global on `/dashboard` — but **absent entirely** on Public Funds / Private Funds | ⚠️ **Partly done** |
| **A7** | Opening a fund | *"When you click the row, it should open the Fund Screen like it currently does."* | Fund rows are not clickable; no fund detail screen | ❌ **Not done** |
| **B1** | Not-ready states | *"Good with your assumption"* — neutral placeholder + spinner | `Loading…` on first paint and `—` in tables, but no defined not-calculated state | ⚠️ **Partly done** |
| **B2** | Top / Bottom Funds | *"Let's just have them as a placeholder for now."* | **Both screens fully built** with ranked tables, badged "Demo only, no real data" | ❌ **Not done** — opposite of what was asked |
| **B3** | Performance Summary | *"Let's just have them as a placeholder for now."* | **Panel fully built** (FYTD High/Low, Top Volatility, Median Return, Top Sharpe), badged "Demo only" | ❌ **Not done** — opposite of what was asked |
| **B4** | Cash Forecast graphs | *"Please match the graphs to how it is currently displayed in Aloha today."* | Historical Flows has **no charts at all** — replaced by a 4-row summary table | ❌ **Not done** |
| **B5** | My Flows / Team Flows | *"Keep it as you have it today."* | No such distinction anywhere in the Cash Forecast Model | ❌ **Not done** |
| **B6** | Fund table columns | *"Please put back Manager Name, Benchmark, Estimated Daily NAV."* | None of the three present. V2 also **lost V1's benchmark-under-fund-name line**, so Benchmark is now gone entirely | ❌ **Not done** |
| **B7** | Filter | *"Yes please add filtering."* | Only Returns/Ratings, My Ratings, Expand All, Collapse All | ❌ **Not done** |
| **B8** | Unfunded Commitments | *"Yes please keep the link."* | Plain text | ❌ **Not done** |
| **C1** | Settings icon | *"Keep the function of current settings button and change to suitable icon."* | Still a **sun** icon. `aria-label="Settings menu"` was added, but **clicking does nothing** | ❌ **Not done** |
| **C2** | Sidebar env chip | *"You can remove it."* | Gone | ✅ **Done** |
| **C3** | Model Detail tab | *"No need to include that. Removed in updated UI."* | **Model Detail tab still present** in Equity Beta Model | ❌ **Not done** |
| **D1** | Two identities | *"We are good with your suggestion"* — one identity, in the top bar | `IMG Team · Endowment Portal` still in the sidebar footer alongside the top-bar user | ❌ **Not done** |
| **D2** | Corner radii | *"We are good with your suggestion"* — 2 / 4 / 8 / 10 + circles | Not measurable from outside | ? **Unverified** |

**Totals — ✅ Done 2 · ⚠️ Partly / differently 4 · ❌ Not done 13 · ? Unverified 1**

---

## 0. Shell and navigation *(new — not in the FinDS notes)*

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Navigation model | Two levels: 4 **scope tabs** over 7 **content tabs** | Left sidebar, 4 groups / 12 items, one scrolling page | Left sidebar, 5 groups / 13 items, separate routes per model | — |
| Scope tabs | Total Endowment · Public Fund · Private Fund · Pipeline | ❌ | ❌ | — |
| Content tabs | Overview · Cash Forecast · Return (Public) · Return (Private) · Risk · Liquidity · Scenario Test | ❌ (re-cut as sidebar items) | ❌ | — |
| **Liquidity** | ✅ own content tab | ❌ | ❌ | **A2 ❌** |
| **Scenario Test** | ✅ own content tab, endowment-level | ⚠️ moved inside Equity Beta Model | ⚠️ moved inside Equity Beta Model | — |
| **Pipeline** | ✅ scope tab (4th) | ❌ | ⚠️ sidebar section — deal-flow analytics, not a fund list | **A3 ⚠️** |
| Headline figures | Equity Beta · Risk · % Illiquid Asset · NAV · Total Unfunded Commitments (5) | NAV · Cash Balance · Risk % · Equity Beta · Illiquid Assets · Unfunded Commitment (6) | Same 6 as V1 | — |
| Headline scoping | **Re-scopes** per scope tab (Public Fund beta 0.581 vs Total 0.728) | Global | Global; absent entirely on Public/Private Funds pages | **A6 ⚠️** |
| **Total Unfunded Commitments** | ✅ hyperlink → Solovis report | ❌ plain text | ❌ plain text | **B8 ❌** |
| **Owned by KS** | ✅ checkbox under search | ❌ | ❌ | **A5 ❌** |
| Settings icon | ✅ gear, opens settings | ⚠️ sun icon | ⚠️ sun icon, `aria-label="Settings menu"`, **click does nothing** | **C1 ❌** |
| Upload | ✅ | ⚠️ button, no dialog | ✅ dialog — drag/drop + File Type dropdown (4 types) | **A4 ⚠️** |
| Fund Setup | ✅ | ⚠️ button, no dialog | ✅ dialog — Pipeline / Modeling tabs | **A4 ⚠️** |
| Identity on screen | Binh Ha + avatar (once) | Thuyen Nguyen (top bar) **+** IMG Team · Endowment Portal (sidebar) | Binh Ha (top bar) **+** IMG Team · Endowment Portal (sidebar) | **D1 ❌** |
| Data-provenance marking | ❌ | ❌ | ✅ "Demo only, no real data" badge + amber dashed border | — |
| Corner radius scale | — | 9 ad-hoc values | not measurable externally | **D2 ?** |

---

## I. Cash Forecast Model → Historical Flows

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| **Start Date / End Date** | ✅ `08/31/2025` – `09/30/2026` | ✅ | ❌ | — |
| **Net Cash Flows** chart | ✅ | ✅ | ❌ | **B4 ❌** |
| **Historical Capital Calls and Distributions** chart | ✅ + `All / Private Equity / Real Assets` dropdown | ✅ | ❌ | **B4 ❌** |
| **Private Equity** table | ✅ Date + Buyout & Growth · Distressed & Credit · Hawaii Targeted · Venture Capital · Total PE, each × Call / Distribution / Net (16 cols, 14 rows) | ✅ | ❌ | — |
| **Real Assets** table | ✅ Date + FAD Real Estate · Natural Resources · Total Real Assets, each × Call / Distribution / Net (10 cols, 14 rows) | ✅ | ❌ | — |
| What V2 shows instead | — | — | One table, `LAST 4 MONTHS`: Period · Capital Calls · Distributions · NAV · Unfunded | — |

> **Confirms note I in full.** KS ruled on the **charts** (B4 — match Aloha). The date range and the two
> breakdown tables were never put to KS and have no ruling. This is the single largest gap in the build.
> **Question: carry the whole V1 tab across as-is?**

---

## II. Cash Forecast Model → Details

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Panel title | Future Transaction Details | Future Transaction Details | *(none)* | — |
| Asset Class filter | ✅ | ✅ | ✅ | — |
| Trade Type filter | ✅ | ✅ | ✅ | — |
| **Transaction Category** filter | ✅ | ✅ | ⚠️ labelled `Category` | — |
| **Settlement Date FROM / TO** | ✅ | ✅ | ❌ | — |
| **Hypothetical Flows** filter toggle | ✅ | ❌ | ❌ | — |
| Apply / Reset | Apply Filters · Reset | ✅ | Reset · Apply | — |
| Table name | **Upcoming Transaction** | Upcoming Transactions | **Line Item Detail** | — |
| Table columns | **10** — Investment · Asset Class · Trade Type · Category · Settlement Date · Effective Date · Amount · Beta · Beta Contribution · Beta Impact ($) | **10** (same) | **3** — Item · Category · Amount | — |
| Rows returned | 40 | — | 5 | — |
| Export CSV | ✅ | ✅ | ✅ | — |
| Pagination | ✅ Showing 1 to 40 of 40, page size 50 | ✅ | ✅ Showing 1 to 5 of 5 | — |
| Total Transactions | ✅ 40 | ✅ | ✅ 5 | — |
| Total Amount | ✅ −$397,004,375 | ✅ | ✅ $7.12B | — |
| **Net Beta Impact** | ✅ $57,687,802 | ✅ | ❌ | — |

> **Confirms note II. No KS ruling on any row here** — this whole screen sits in the V1→V2 gap.
> Correction to the note: V2's Line Item Detail has **3** columns, not 2. The table is also a different
> object — Aloha and V1 list *transactions*; V2 lists *balance line items* (Payden US Treasury,
> Endowment Cash, Collateral and Offset Cash, Cash in Transit, Policy Illiquid NAV).

---

## III. Endowment Historical Returns

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Location | Overview content tab | Performance → Summary | Performance → Summary | — |
| Chart type | Grouped **vertical** bars | Grouped vertical bars | Same as V1 | — |
| Series | Return vs Benchmark | Endowment (Net) vs Policy Benchmark | Same as V1 | — |
| Periods on x-axis | QTD · FYTD · 3 Years · 5 Years · 10 Years | Same | Same | — |
| **Selector** | **Asset-class picker** — `Financial Assets` (chart title mirrors the choice) | **View picker** — Total IMG · Private Equity · Public Equity · Absolute Return Historical Returns · Hedge Fund Historical Returns | Same as V1 | — |
| Y-axis label | `Percentage` | — | — | — |
| Companion panel | Asset Class Breakdown pie + Asset/Benchmark table | FYTD High · FYTD Low · Top Volatility · Median Return · Top Sharpe Ratios | Same as V1, badged "Demo only" | **B3 ❌** |

> **Confirms note III.** The chart *type* is the same; what differs is the **selector semantics** — Aloha
> filters by asset class, the mockups switch between five different composites. Two different products.
> **KS's B4 answer ("match the graphs to Aloha today") was scoped to capital calls and distributions.
> Worth asking whether it extends to this chart too.**

---

## IV. Projected Cash Flow Details

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Location | Cash Forecast → Dashboard | Cash Forecast Model → Dashboard | Same | — |
| Columns | ⚠️ **not verified** | Period · Est. Illiquid Daily Net Outflow · Actual Net Cap Calls/Dist · Orders · Trust Draw | Same 5 | — |
| Granularity | ⚠️ **not verified** | **Month** (`September 2026` …) | **Month** (`September 2026` …) | — |

> **Open — could not verify.** The Cash Forecast → Dashboard panel would not finish rendering on the lab
> account during this pass (Appendix A). V1 and V2 are monthly and identical to each other; whether Aloha
> offers week/date granularity stands as an open question. No KS ruling.

---

## V. Equity Beta Model

### A — Scenario Test, "As of Date" table

| Row | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Absolute Return | ✅ | ✅ | ✅ | — |
| Domestic Equity | ✅ | ✅ | ✅ | — |
| Emerging Markets Equity | ✅ | ✅ | ✅ | — |
| Fixed Income | ✅ | ✅ | ✅ | — |
| Global Equity | ✅ | ✅ | ✅ | — |
| **Non-US Developed Equity** | ✅ | ✅ | ❌ | — |
| Private Equity | ✅ | ✅ | ✅ | — |
| Real Assets | ✅ | ✅ | ✅ | — |
| Total Cash | ✅ expandable → 7 child accounts | ✅ | ✅ collapsed | — |
| **Scenario Cash** | ✅ **inside** Total Cash | ✅ **own top-level row** | ❌ | — |
| Total Endowment | ✅ | ✅ | ✅ | — |
| **Category count** | **10** | **11** | **9** | — |

Columns are identical in all three: Asset · Beta · Expected Beta · Current NAV/MV · Scenario Flows (in millions) · Scenario NAV · % of Endowment (Current) · % of Endowment (Scenario).

Actions — Aloha: `Print` · `Test Scenario Input` · `Add/Edit Funds`. V1: `Test Scenario Input` · `Print` · `Calculate Scenario` · `Reset Flows`. V2: all five.

### B — Scenario Test, Prior Day Comparison

| Row | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Absolute Return · Domestic Equity · Emerging Markets Equity · Fixed Income · Global Equity · Private Equity · Total Cash · Total Endowment | ✅ | ✅ | ✅ | — |
| **Non-US Developed Equity** | ✅ | ✅ | ❌ | — |
| **Real Assets** | ✅ | ✅ | ❌ | — |
| **Category count** | **10** | **10** | **8** | — |

V2 columns: Asset · Current NAV/MV · Dollar Change in NAV · Beta · Change in NAV · Change in Beta
(last two grouped under *Actual Impact on Total Endowment Beta Due To*).

> **Confirms note V.** Aloha's Prior Day Comparison panel was empty on the lab account, so the Aloha
> column here is carried from the FinDS note rather than re-observed. **No KS ruling on category coverage.**

### C — Model Detail tab

| | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Model Detail tab | ❌ **does not exist** | ✅ Beta Estimates by Asset Class · Model Configuration · Beta History | ✅ **still present** | **C3 ❌** |

> **Confirms note V.B, and this one has a clear KS ruling.** KS wrote *"I removed that Model Detail
> section. No need to include that. Removed in updated UI."* — **V2 still has the tab. Straightforward fix.**

---

## VI. Risk Model

| | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Sub-tabs | Output · Parameters · History · **Scenario Testing** (4) | Output · Parameters · History (**3**) | All **4** | **A1 ✅** |

### A — Output tab

| Section | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| As of Date + Download Report | ✅ | ✅ + Run Model | ✅ + Run Model | — |
| 4 KPI tiles (Total Risk · Exp. Real Return · Beta Risk · Alpha Risk) | ❌ | ✅ | ✅ | — |
| Total Risk as of *date* table (11 rows) | ✅ | ✅ | ✅ | — |
| **Risk Allocation by Asset Class** | ✅ | ✅ | ❌ | — |
| **Top Risk Contributors** | ✅ **vertical** bars | ⚠️ **horizontal** bars | ❌ | — |
| **Top Ten Contributors to Equity Beta Risk (by Index)** | ✅ | ✅ | ❌ | — |
| **Top Ten Contributors to Equity Beta Risk (by Region)** | ✅ | ✅ | ❌ | — |
| **Top Ten Manager Contributors to Risk** | ✅ | ✅ | ❌ | — |

> **Confirms note VI.A.** V2 carries 1 of Aloha's 6 Output sections. **No KS ruling** — A1 covered the
> Scenario Testing tab only, not the Output tab's contents.

### B — Parameters tab

| Section | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Layout | All sections expanded on one page | All expanded | **7 collapsed accordions** | — |
| **As of Date** `*` | ✅ | ❌ | ❌ | — |
| Benchmark As of Date | ✅ | ✅ | ✅ | — |
| Cash Index `*` | ✅ FTSE 3 Month T-Bill Index – SBMMTB3 Index.USD | ✅ | ✅ | — |
| Dates to Exclude from Proxy | ✅ Date Selection + Dates to Exclude | ✅ | ⚠️ collapsed, "none selected" | — |
| **PE NAV Estimation Methodology** | ✅ dropdown | ✅ dropdown | ❌ **accordion will not expand** | — |
| Expected Return and Risk (5 asset classes) | ✅ | ✅ | ⚠️ collapsed | — |
| Manager Alpha Assumptions (Equity / AR / PE-RA, High-Low) | ✅ | ✅ | ⚠️ collapsed | — |
| Asset Class Correlation Matrix 8 × 8 | ✅ | ✅ | ⚠️ collapsed | — |
| Expected IR and Illiquidity Premium | ✅ | ✅ | ⚠️ collapsed | — |
| Save Params · Load Default Params · Run | ✅ | ✅ | ✅ | — |

> **Confirms note VI.B**, plus two findings: only **Basic Settings** opens in V2 — the other six accordions
> are inert — and the **`As of Date` field is missing from both mockups**, the field that drives which day
> the model runs for. **No KS ruling on either.**

### C — History tab

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Table name | **History Risk Report** | Run History | Run History | — |
| Filters | ✅ From · To · Run mode · Only Owner · Clear | ❌ | ❌ | — |
| Columns | As of Date · **User** · **Run Mode** · **Run Time** · **Link** | Run Date · **Version** · **Total Risk** · **Exp. Real Ret.** · **Endowment Beta** · **Status** | Run Date · Total Risk · Exp. Real Ret. | — |
| Column count | 5 | 6 | **3** | — |
| Rows | 8+ (date-range driven) | — | **capped at `LAST 5 RUNS`** | — |
| Open a past report | ✅ `Open` link per row | ❌ | ❌ | — |

> **Confirms note VI.C.** Three different tables with almost no overlap — only the date column is common.
> **⚠️ Carried from the FinDS note:** if V1's shape is adopted, five new columns appear and **there is
> currently no source for `Version`.** Aloha's `User` / `Run Mode` / `Link` disappear in both mockups —
> losing the ability to reopen a past run. **No KS ruling.**

---

## VII. Public Funds / Private Funds tables

| Element | Aloha | V1 | V2 | KS 24 Aug |
|---|---|---|---|---|
| Location | Public Fund / Private Fund **scope tabs** | Portfolio → Public Funds / Private Funds | Same as V1 | — |
| Presentation | Asset tree: asset class → sleeve → fund | Fund Returns & Ratings tree | Same as V1 | — |
| Columns | Asset · **Benchmark** · Beta · **Est Daily NAV** · % of FAD · MTD · QTD · FYTD · 3 Years · 5 Years · 10 Years | Fund · NAV · % FAD · Beta · MTD · QTD · FYTD · **BM FYTD** · 3 YR · 5 YR · 10 YR | Same as V1 | **B6 ❌** |
| **Manager Name** | ❌ on this screen | ❌ | ❌ | **B6 ❌** |
| **Benchmark** | ✅ own column | ⚠️ second line under fund name | ❌ **dropped entirely** | **B6 ❌** |
| **Est Daily NAV** | ✅ | ❌ | ❌ | **B6 ❌** |
| Private: Commit / Unfunded columns | ❌ | ✅ | ❌ | — |
| **Mode Group — Public** (Group by Asset Class · Show Funds Only) | ✅ | ❌ | ❌ | — |
| **Mode Group — Private** (Group by Asset Class · Group by Manager · Manager-Sub) | ✅ | ❌ | ❌ | — |
| Returns / Ratings toggle | ❌ | ✅ | ✅ | — |
| My Ratings checkbox | ❌ | ✅ | ✅ | — |
| Expand All / Collapse All | ❌ | ✅ | ✅ | — |
| **Control placement** | — | Toggle right of title, then My Ratings, Expand, Collapse | ⚠️ **spread across the header** — toggle left, My Ratings centred, Expand/Collapse far right | — |
| **Filter** | ✅ Add Filter | ❌ | ❌ | **B7 ❌** |
| Export Excel File | ✅ | ❌ | ❌ | — |
| Asset classes loaded | All (PE, AR, Public Equities, Real Assets, Fixed Income, Total Cash) | All | ⚠️ **only 2 each** — Public: Absolute Return + Public Equities; Private: Private Equity + Real Assets | — |
| Return data | ✅ populated | ✅ populated | ❌ **every return column shows `—`** | — |
| **Row opens fund detail** | ✅ | ❌ | ❌ | **A7 ❌** |

> **Confirms note VII**, with the Mode Group controls carried from the FinDS note — Aloha's Return (Public) /
> Return (Private) tabs would not load on the lab account this pass (Appendix A).
> **Three KS-confirmed items land on this screen — B6, B7 and A7 — and none is done.**

---

## VIII. Additional findings *(not in the FinDS notes)*

| # | Finding | Where | KS 24 Aug |
|---|---|---|---|
| 1 | **V2 adds named, shareable scenarios** — Risk → Scenario Testing has `+ New scenario`, `Save as…`, rename, delete; Cash Forecast → Dashboard has named scenario sets (`Kathleen 7.1.2026`, `Base Case 6.30.2026`) with `EDIT · DELETE · SHARE · DUPLICATE`. Neither Aloha nor V1 has this. | V2 only | **A1 ✅** — this is the shared-scenario methodology KS flagged |
| 2 | **"Demo only, no real data"** badge + amber dashed border marks unsourced panels. A useful device — worth adopting as a standard. | V2 only | — |
| 3 | **Risk Model Scenario Testing exists in Aloha and V2 but not V1** — V1 has 3 Risk sub-tabs. Logged as KS-1102. | V1 gap | **A1 ✅** |
| 4 | **`Owned by KS` lost in both mockups.** | V1 + V2 | **A5 ❌** |
| 5 | **`Liquidity` content tab lost in both mockups.** | V1 + V2 | **A2 ❌** |
| 6 | **Total Unfunded Commitments loses its Solovis hyperlink in both mockups.** | V1 + V2 | **B8 ❌** |
| 7 | **Two identities on screen in both mockups** — top-bar user *and* "IMG Team · Endowment Portal" in the sidebar footer. Aloha shows one. | V1 + V2 | **D1 ❌** |
| 8 | **Settings icon is a sun, not a gear, in both mockups**; in V2 it carries `aria-label="Settings menu"` but clicking it does nothing. | V1 + V2 | **C1 ❌** |
| 9 | **V2's Pipeline is a different product from Aloha's.** Aloha: a scope tab with a fund list. V2: deal-flow analytics — stage counts, a Pipeline Movement from/to matrix, Selectivity Metrics — plus a **6th stage, `Turned Down` (452)**, not in the documented 5-stage list. No fund list with the production columns (Fund Name · Manager Name · Asset Class · Sub Assetclass 1 · Geography · Responsible · Pipeline Status). | V2 | **A3 ⚠️** |
| 10 | **V2 headline figures do not appear on the Public/Private Funds pages at all** — Aloha re-scopes them, V1 keeps them global and visible. | V2 | **A6 ⚠️** |
| 11 | **Aloha's Overview asset table carries 3 benchmark comparison rows** (Total FAD Policy Index · 70% MSCI ACWI IMI 30% Barclays Global Agg · CPI-U + 5%) and the footnote *"Total Policy Benchmark is reported on a lag for PE and RA components"*. Neither mockup reproduces these. | V1 + V2 | — |
| 12 | **Aloha's `Est Daily NAV` is shown in full dollars** (`15,076,614,077`); both mockups round to `$14.69B` style. | V1 + V2 | **B6 ❌** |

---

## Open questions

### Already answered by KS — just needs building *(13 items)*

A2 · A5 · A7 · B2 · B3 · B4 · B5 · B6 · B7 · B8 · C1 · C3 · D1 — see the scoreboard above.
**No further customer input needed on these.** C3 (remove Model Detail) and D1 (remove the sidebar identity)
are the two cheapest.

### Partly done — confirm the interpretation with KS *(4 items)*

1. **A3 · Pipeline** — V2 built deal-flow analytics. Does KS also need the fund list with the production columns, and is `Turned Down` a 6th stage or a status?
2. **A4 · Upload** — is dropping Replace/Merge, Current Data / All Data On Table and Sync with Dynamo intended?
3. **A6 · Headline figures** — "the same on every screen" currently means *absent* on Public/Private Funds. Should they show there?
4. **B1 · Not-ready states** — confirm the neutral-placeholder pattern is what V2 should adopt.

### No KS ruling — new decisions needed *(from the V1↔V2 gap)*

5. **Cash Forecast → Historical Flows (I):** carry the whole V1 tab across — date range and both breakdown tables, as well as the B4 charts?
6. **Cash Forecast → Details (II):** restore the 10-column Upcoming Transaction table, Settlement From/To, the Hypothetical Flows filter and Net Beta Impact?
7. **Endowment Historical Returns (III):** does KS's B4 answer ("match Aloha today") extend to this chart's selector?
8. **Projected Cash Flow Details (IV):** does Aloha offer week/date granularity, or is monthly correct? *(unverified)*
9. **Risk Model → Output (VI.A):** restore the five missing sections?
10. **Risk Model → Parameters (VI.B):** fix the six inert accordions, and add the missing `As of Date` field?
11. **Risk Model → History (VI.C):** which table shape? If V1's, where does `Version` come from, and do we accept losing `User` / `Run Mode` / the `Open` link?
12. **Equity Beta → Scenario Test (V.A/B):** restore Non-US Developed Equity, Real Assets and Scenario Cash. Scenario Cash as its own row (V1) or nested inside Total Cash (Aloha)?
13. **Fund tables (VII):** restore Mode Group and Export Excel File? Benchmark as its own column or under the fund name?
14. **Fund tables data:** why do only 2 asset classes load per table, and why is every return column `—`?

---

## Appendix A — How this was checked, and what could not be

Walked live on 2026-09-11 in Chrome, signed in as Binh Ha.

**Aloha — verified live:** shell and scope tabs · headline strip · Overview (chart, pie, asset table) ·
Cash Forecast → Historical Flows · Cash Forecast → Details · Risk → Output / Parameters / History ·
Scenario Test (As of Date table).

**Aloha — could NOT load on this account:** `Return (Public)` · `Return (Private)` · `Liquidity` ·
`Cash Forecast → Dashboard` (never finished rendering) · `Prior Day Comparison` (rendered empty) ·
the `Public Fund` / `Private Fund` / `Pipeline` scope tabs (clicks did not switch the panel).
Only three API calls fire on these routes — `GET /portfolio_page`, `POST /fund/summary_nav`,
`GET /page/setting` — the same limitation recorded in `Current_UI_vs_New_Mockup.md` §A9.
For those areas this comparison uses the July 2026 screenshots in `Harness/Aloha Page/` and the FinDS notes,
and each such cell is marked. **Clear this with a differently-permissioned account before the comparison
is treated as final.**

**V1 — verified** by reading `mockups/index.html` directly (section line ranges, table headers, option lists).

**V2 — verified live:** dashboard · Risk Model (all 4 tabs) · Cash Forecast Model (all 3 tabs) ·
Equity Beta Model (both tabs) · Public Funds · Private Funds · Pipeline · Upload and Fund Setup dialogs.

**KS confirmations — re-read live 2026-09-11**, unchanged since the original answers. 20 answered items
(A1–A7, B1–B8, C1–C3, D1–D2).

## Appendix B — Reference figures observed

| | Aloha (2026-09-10) | V2 (2026-09-11) |
|---|---|---|
| Equity Beta | 0.728 | 0.754 |
| Risk | 14.2% | 14.2% |
| % Illiquid Asset | 39.0% | 40.2% |
| NAV | 15.08 Billion | $14.62B |
| Total Unfunded Commitments | 1.2 Billion | $1.22B |
| Total Risk / Exp. Real Return | 14.23% / 7.20% | 14.23% / 7.20% |

Risk Model output figures agree exactly between Aloha and V2. The headline NAV and beta differ —
worth confirming whether V2 is reading a different as-of date or a different scope.
