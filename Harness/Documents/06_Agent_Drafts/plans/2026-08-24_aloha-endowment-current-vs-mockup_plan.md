# Current Aloha vs rewrite mockup — peer-to-peer comparison

**Pack:** `aloha-ui-rewrite` · **Epics:** [KS-1102](https://gendvn.atlassian.net/browse/KS-1102), [KS-1103](https://gendvn.atlassian.net/browse/KS-1103), [KS-1104](https://gendvn.atlassian.net/browse/KS-1104)  
**Owner:** BA · **Date:** 24 August 2026  
**Status:** draft for KS conversation — live production session was not available (Microsoft login). Production side is verified from the 1–2 July 2026 screenshots in `Harness/Aloha Page/`, not from a signed-in 24 Aug session.

---

## Verdict

The mockup is not a restyle of the current Endowment page. It **changes the information architecture**: production is *pick a universe, then pick a function*; the mockup is *pick a function for the whole endowment*.

Until KS accepts or rejects that flip, M1 (At a Glance) is specifying a **new landing page**, not a rebuild of today’s Overview.

**Recommendation:** take one KS conversation in this order — (1) IA flip, (2) four epic gaps plus Total Endowment as context, (3) Overview tree / filter / export, (4) Risk Scenario Testing vs Equity Beta Scenario Test. Do not start M1 layout until (1) and (3) are answered.

---

## What was checked

| Source | What it is | Result |
|---|---|---|
| [aloha.conceptia.com/#/endowment](https://aloha.conceptia.com/#/endowment) | Live production | Redirected to Microsoft login. **Did not sign in.** |
| `Harness/Aloha Page/*.jpg` | Production screens, captured **1–2 July 2026** | 12 screens: Total Endowment, Public, Private, Pipeline, Risk (+ 3 sub-tabs), Scenario Test, Cash Forecast (3 tabs) |
| `Aloha Modernization/01_UI_Rewrite_KS-1102/mockups/index.html` | Rewrite mockup named by the BA | Opened locally 24 Aug 2026. Dark theme default. 12 sidebar destinations. |
| KS-1102 description | Four “known gaps” | Confirmed against screenshots. One is **misstated** (Scenario Testing). One extra gap is **Total Endowment as a first-class tab**. |

**Assumption:** July screenshots still match production chrome and IA. Numeric values will have moved; structure is what this document compares.

The earlier [`Gap_Analysis_Design_vs_Prod.md`](../../../Aloha%20Modernization/01_UI_Rewrite_KS-1102/Gap_Analysis_Design_vs_Prod.md) rested on **filenames**. This file replaces that for the production side.

---

## 1. The structural change (read this first)

```
Production IA                         Mockup IA
─────────────                         ─────────
L1 universe (always visible)          L1 function (sidebar groups)
  Total Endowment                       Overview: At a Glance · Risk · Allocation · Cash Forecast
  Public Fund                           Performance: Summary · Top Funds · Bottom Funds
  Private Fund                          Models: Risk · Cash Forecast · Equity Beta
  Pipeline                              Portfolio: Public Funds · Private Funds
L2 function (tabs under the universe)
  Overview · Cash Forecast
  Return (Public) · Return (Private)
  Risk · Liquidity · Scenario Test
L3 (Risk only)
  Output · Parameters · History
  Scenario Testing                    (no L1 universe; endowment is the app)
```

In production, **Public Fund → Risk** and **Total Endowment → Risk** are the same Risk module scoped to a different NAV. In the mockup there is no universe switcher, so that scoping behaviour is unspecified.

That is the single decision that determines whether today’s tickets describe a rebuild or a different product.

---

## 2. Peer-to-peer map

| # | Production (today) | Mockup destination | Verdict |
|---|---|---|---|
| P1 | **Total Endowment** L1 tab + hero strip | Implied: the whole app is the endowment. Page subtitle “Total Endowment” on At a Glance | **Absorbed, not rebuilt as a tab.** Possible 5th gap |
| P2 | **Public Fund** L1 tab (fish icon, scoped KPIs, same L2 tabs) | **Portfolio → Public Funds** — fund list + ratings, not a scoped copy of Overview | **Repurposed.** Universe context is gone; a holdings list replaces it |
| P3 | **Private Fund** L1 tab (turtle icon, scoped KPIs) | **Portfolio → Private Funds** — list with Commit / Unfunded | **Repurposed**, same as P2 |
| P4 | **Pipeline** L1 tab | *No destination* | **Gap G2 — missing** |
| P5 | **Overview** L2 — returns bar + allocation pie + **hierarchical asset tree** | Split: At a Glance (6 KPI cards) + Allocation (donut + beta bars) + Performance Summary (bar only) | **Broken apart.** The tree does not land on At a Glance |
| P6 | **Cash Forecast** L2 — Dashboard / Historical Flows / Details | **Overview → Cash Forecast** (summary) **and** **Models → Cash Forecast Model** (full 3 tabs) | **Split into glance + model.** Tab names match |
| P7 | **Return (Public)** L2 | **Performance → Summary** dropdown *Public Equity* | **Relocated** into one Summary screen with five views |
| P8 | **Return (Private)** L2 | **Performance → Summary** dropdown *Private Equity* | **Relocated**, same |
| P9 | **Risk** L2 — Risk Model Dashboard | **Overview → Risk** (total-risk table only) **and** **Models → Risk Model** (Output / Parameters / History) | **Split into glance + model.** Output content largely preserved |
| P10 | Risk **Scenario Testing** (4th Risk sub-tab) — TE, BM, Short Account, Change/Manual Funds, Save/Run | *No Risk fourth tab* | **Not the same as Equity Beta Scenario Test.** See §4 |
| P11 | **Liquidity** L2 | *No destination* | **Gap G3 — missing** |
| P12 | **Scenario Test** L2 — Test Scenario Input + Prior Day Comparison | **Models → Equity Beta Model → Scenario Test** | **Relocated, content matches.** Print + Add/Edit Funds preserved |
| P13 | Header KPIs (Beta, Risk, % Illiquid, NAV, Unfunded) — **per universe** | **At a Glance** — six cards, **endowment-level**, each with its own source/as-of | **Reshaped.** Cash Balance is new. Universe-scoped KPIs are gone |
| P14 | Search + **Owned by KS** checkbox | Search only | **Gap G4 — missing** |
| P15 | Add Filter + Export Excel on Overview tree | Not on At a Glance / Allocation. Cash Details has Export CSV | **Filter/export of the holdings tree is missing** |
| P16 | Upload · + Fund Setup · Settings gear | Same chrome; **no screens behind them** | Entry points only (already flagged in Design Reference) |
| P17 | Light theme, aloha seal, top tabs | Dark default, KSBE IMG sidebar, theme toggle | Visual system change (tokens in Design Reference) |

---

## 3. Production capabilities with no mockup home

These are in the live app (screenshot-backed). KS-1102 already named G2–G4. P1 and P15 are extra.

| ID | Capability | Evidence | What “in scope” would mean | What “out of scope” would mean |
|---|---|---|---|---|
| **G2** | **Pipeline** as a first-class universe | `Pipeline Page.jpg` | A 13th sidebar item, or a state of Portfolio | Pipeline users lose a workplace at cutover |
| **G3** | **Liquidity** tab | Present on every universe’s L2 bar (Total / Public / Private screenshots) | A 13th destination, or a card under Overview → Risk / Cash | Liquidity analysis has no screen |
| **G4** | **Owned by KS** filter | Under the header search on every screenshot | A control on Portfolio (and possibly Performance) lists | KS-owned vs non-KS holdings cannot be sliced in the new UI |
| **G5** | **Total Endowment as a selectable universe** | `Total Endownment Page.jpg`; L1 tab on every screen | Keep a universe switcher, or accept “the app is the endowment” | Public/Private scoped dashboards go away (see P2/P3) |
| **G6** | Overview **holdings tree** (Asset, Benchmark, Beta, Est Daily NAV, % of FAD, MTD–10Y) + Add Filter + Export Excel | All three Overview screenshots | Must live on Allocation, Public/Private Funds, or a new screen | The primary working table of today’s Overview is not in M1 |
| **G7** | Risk **Scenario Testing** (risk-model what-if: TE, BM, Short Account, correlations, Save/Run) | `Risk Tab with Scenario Testing.jpg` | Fourth Risk Model tab, **or** a distinct tool from Equity Beta Scenario Test | Confusing it with P12 builds the wrong screen |

**G1 on the epic is wrong as written.** Production has *two* scenario surfaces:

1. **Scenario Test** (L2 tab) ≈ mockup Equity Beta Scenario Test. Same tables: Scenario Flows, Scenario NAV, % of Endowment, Prior Day Comparison.
2. **Risk → Scenario Testing** (L3) ≠ that. Different columns, different actions (Save / Run / Reset to default).

Ask KS whether (2) moves, stays on Risk, or is retired — not whether “scenario testing was forgotten.”

---

## 4. Mockup capabilities that are new vs production

| Mockup screen | What it adds | Production counterpart |
|---|---|---|
| **At a Glance** — 6 KPI cards with split rows and per-card lineage | Cash Balance; Private/Public NAV split; Private/Public Equity Beta split; ✓ LIVE on Equity Beta | Header shows 5 KPIs without Cash, without splits, without per-metric source lines |
| **Top Funds** / **Bottom Funds** | Ranked FYTD tables (10 / watch list), badge “10” | No dedicated screens; extremes are not a destination |
| **Performance Summary** — five views in one dropdown | Total IMG, PE, Public Equity, AR monthly, HF monthly | Return (Public) and Return (Private) are separate L2 tabs. Hedge Fund vs Absolute Return split is **called out in the mockup as unresolved in the data** |
| **Public / Private Funds** — ratings-first lists + **My Ratings** | Edge / rating columns; Commit + Unfunded on Private | Overview tree is returns-first (MTD–10Y). Rating exists as a dialog in the test taxonomy, not as this grid |
| **Theme toggle** | Dark default, light override | Light only |
| **Per-card as-of** (e.g. NAV 7 Aug vs Cash 13 Aug) | Stale/live is a first-class UI idea | One timestamp on the universe hero (e.g. 1 Jul 18:39 HST) |

KS-1106 (M1) still names **five** KPIs. The mockup has **six**. Cash Balance, split rows, and six independent source stamps are not in the ticket. That finding from Screen Inventory still stands.

---

## 5. Screen-by-screen: same job, different shape

### 5.1 Chrome

| | Production | Mockup |
|---|---|---|
| Brand | aloha + KS seal | KSBE IMG · Investment Management Group |
| Nav | Horizontal L1 + L2 tabs | 236px left sidebar, four groups |
| Search | Centre; Owned by KS under it | Top bar; no ownership filter |
| Identity | Signed-in user chip | Sidebar “IMG Team / Endowment Portal” **and** a different top-bar user chip |
| Actions | Upload, + Fund Setup, gear | Same labels; destinations not designed |
| Theme | Light, blue primary | Dark `#0d1117`, Tailwind-family tokens, Inter + IBM Plex Mono |

Upload and Fund Setup must not be treated as M0/M1 work. They are chrome only.

### 5.2 Landing / Overview

Production Overview (Total Endowment, Public, and Private share this layout):

- Hero: universe name, as-of, five KPIs.
- Left: Endowment Historical Returns — Return vs Benchmark — QTD, FYTD, 3Y, 5Y, 10Y. Sleeve dropdown (e.g. Financial Assets).
- Right: Asset Class Breakdown pie (PE 40.9%, AR 24.9%, … Total Cash 2.9% in the July capture).
- Tree: expandable Asset / Benchmark / Beta / Est Daily NAV / % of FAD / MTD / QTD / FYTD / 3Y / 5Y / 10Y.
- Add Filter, Export Excel.
- Footer rows: Total FAD Policy Index; 70% MSCI ACWI IMI / 30% Barclays Global Agg; CPI-U + 5%.
- Note: policy benchmark lag for PE and RA.

Mockup At a Glance (nav label) / Overview (page title — **internal naming clash**):

- Six KPI cards only in the first viewport.
- Risk Overview, Cash Forecast, Allocation, Performance, Top/Bottom are **separate sidebar items**, not one scroll.

**Gap for M1:** a developer building “today’s Overview in new clothes” will ship the tree and the pie. A developer building the mockup will ship six cards and **omit the tree**. Those are different stories.

### 5.3 Allocation

Production pie sits on Overview. Mockup Allocation is its own screen: donut + legend (NAV %) and Beta by Asset Class bars (Total FAD Policy). Class mix is the same idea; layout and NAV % in the mockup sample differ from the July pie (e.g. PE 36.9% vs 40.9%) — treat as sample data, not a requirements change.

### 5.4 Cash Forecast

| | Production | Mockup model |
|---|---|---|
| Tabs | Dashboard · Historical Flows · Details | Dashboard · Historical Flows · Details |
| Left stack | FI, Cash & Derivatives (notional, FI, cash, beta) | Same job; labels “Fixed Income, Cash & Derivatives” |
| Chart | Cash Closing + Closing Risk, ~12 months | Same; plus a written forecast narrative |
| Hypothetical flows | + New Scenario Set, + Add Flow, Calculate Impact, Save Flows | Present on Dashboard |
| Historical | Net flows + PE / Real Assets Call–Dist–Net (wide grouped headers) | Same structure (21- and 13-column tables in the handoff) |
| Details | Upcoming transactions | Upcoming Transactions + **Export CSV** |

Closest like-for-like rebuild in the whole set. Overview → Cash Forecast is a **summary duplicate** of part of the model Dashboard — confirm with KS whether both stay.

### 5.5 Risk

Production Risk (Output) already matches the mockup Risk Model Output: Total Risk table (Category, Weight, Exp. Real Return, Risk, Marg. Risk, Risk Alloc.), allocation pie, top contributors bar, top ten by index / region / manager. Parameters in production (As of, Benchmark as of, Cash Index, exclude dates, PE NAV method, expected return/risk, alpha matrices, 8×8 correlation, IR / illiquidity, Save / Load default / Run) appear in the mockup as collapsible panels.

| | Production | Mockup |
|---|---|---|
| Sub-tabs | Output · Parameters · History · **Scenario Testing** | Output · Parameters · History |
| Overview Risk | Same dashboard under L2 | Short “Risk Overview” table only; full dashboard is under Models |

### 5.6 Scenario Test (Equity Beta) — the matching pair

Production L2 Scenario Test and mockup Equity Beta → Scenario Test share:

- As-of + search + Add/Edit Funds  
- Columns: Asset, Beta, Expected Beta, Current NAV/MV, Scenario Flows ($M), Scenario NAV, % Endowment current / scenario  
- Prior Day Comparison (Actual vs impact on total endowment beta)  
- Print  

This is **not** Risk Scenario Testing.

### 5.7 Public / Private holdings

Production: universe-scoped Overview tree (returns across periods, benchmarks, Est Daily NAV).

Mockup Public Funds: Fund, NAV, % FAD, Beta/Edge, then rating fields; **My Ratings** checkbox hides performance columns.

Mockup Private Funds: adds **Commit** and **Unfunded**.

KS must say whether Portfolio lists replace the Overview tree or sit beside it. They are not the same grid.

---

## 6. Visual and UX differences (not scope, still delivery)

| Topic | Production | Mockup | Note |
|---|---|---|---|
| Density | One Overview holds chart + pie + full tree | Functions are separate routes | Fewer pixels per screen; more clicks between jobs |
| Colour | Light grey/white, blue actions, red negatives | Dark surfaces, `--up` / `--dn` | Do not use Harness Atlassian tokens |
| Charts | Chart.js-style bars/pies in production | Handoff is **inline SVG** (56 SVGs, no canvas) | M0 chart-wrapper spike is an open decision (Screen Inventory S-2) |
| Universe icons | Building / fish / turtle | None | Branding of Public vs Private as “places” is dropped |
| Radius | Production controls look ~4px | Handoff is ad hoc 2–9px | Q6 — pick a scale in M0 |

---

## 7. What this means for the tickets already assigned

| Ticket / milestone | Risk if we ignore this comparison |
|---|---|
| **KS-1105 M0** — route skeleton in sidebar order | Correct **if** KS accepts function-first IA. Wrong if KS wants L1 universes kept |
| **KS-1106 M1** — At a Glance KPIs | Builds a **new** home page. Does not replace today’s Overview tree. Cash Balance + splits + six as-of lines still missing from the ticket |
| Risk Model milestone | Output/Parameters/History can track production. **Do not** implement “3 tabs” as “Scenario Testing deleted” without KS on G7 |
| Cash Forecast milestone | Safe to treat as like-for-like plus Overview summary card |
| Public / Private | Spec as **new list screens**, not as Public Fund / Private Fund Overview |
| KS-1103 / KS-1104 | Out of this UI comparison. Pipeline and Liquidity **data** may still exist in Mongo/Airflow even if the UI omits them — dropping the screen is not dropping the pipeline |

---

## 8. Questions for KS (one conversation, this order)

The epic already asked Q1–Q4. After looking at the screens, the list is:

1. **IA:** Is the new product function-first (sidebar) with no Total / Public / Private / Pipeline switcher?
2. **G7 / Q1 restated:** Risk Scenario Testing (Save/Run, TE, BM) — keep on Risk, merge into Equity Beta Scenario Test, or retire?
3. **G2 Pipeline, G3 Liquidity, G4 Owned by KS:** in, later, or out?
4. **G6:** Where does the Overview holdings tree + Add Filter + Export Excel live?
5. **G5:** If (1) is yes, Public/Private **scoped dashboards** (same Overview/Risk/Cash for a sleeve) are gone — confirm that is intended.

Do not ask these as five meetings. One working session with this file on the table.

---

## Appendix A — Production screenshot index

All under `Harness/Aloha Page/`. Captured 1–2 July 2026. Used for structure only; do not copy personal names from the images into tickets.

| File | Universe | L2 / L3 | Used for |
|---|---|---|---|
| `Total Endownment Page.jpg` | Total Endowment | Overview | P1, P5, G5, G6 |
| `Public Page.jpg` | Public Fund | Overview | P2, P5 |
| `Private Page.jpg` | Private Fund | Overview | P3, P5 |
| `Pipeline Page.jpg` | Pipeline | (module) | G2 |
| `Cash Forecast Dashboard Tab.jpg` | Public (in capture) | Cash Forecast → Dashboard | P6 |
| `Cash Forecast Historical Flows Tab.jpg` | Public | Historical Flows | P6 |
| `Cash Forecast Details Tab.jpg` | (same module) | Details | P6 |
| `Risk Tab.jpg` | Public | Risk → Output | P9 |
| `Risk Tab with Parameters subtab.jpg` | Total Endowment | Parameters | P9 |
| `Risk Tab with History subtab.jpg` | | History | P9 |
| `Risk Tab with Scenario Testing.jpg` | | Scenario Testing | **G7** |
| `Scenario Test Tab.jpg` | Public | Scenario Test | P12 — distinct from G7 |

## Appendix B — Mockup sidebar (as rendered 24 Aug 2026)

**Overview:** At a Glance · Risk · Allocation · Cash Forecast  
**Performance:** Summary · Top Funds (badge 10) · Bottom Funds  
**Models:** Risk Model · Cash Forecast Model · Equity Beta Model  
**Portfolio:** Public Funds · Private Funds  

Footer: IMG Team · Endowment Portal · Dark Mode ON.  
Top bar: Search · user chip · Upload · Fund Setup · Settings.

Page title on the landing view is **Overview**; the nav item is **At a Glance**. Align the label before M1.

## Appendix C — KPI pairing (M1)

| Production header (per universe) | Mockup At a Glance card | Gap |
|---|---|---|
| NAV (e.g. Total 14.95B / Public 7.05B / Private 6.50B) | NAV $14.69B + Private / Public split | Split is new; universe scoping is gone |
| — | **Cash Balance** $918.4M + Endowment / Collateral | **Not in KS-1106** |
| Risk % | Risk % 14.4% | Like-for-like at endowment level |
| Equity Beta | Equity Beta 76.4% + Private / Public split | Split is new |
| % Illiquid Asset | Illiquid Assets 40.9% | Like-for-like |
| Total Unfunded Commitments | Unfunded Commitment $1.2B | Like-for-like |

Each mockup card has its own `ALOHA · SOURCE · DATE` line. Equity Beta can show **✓ LIVE**. Production uses one hero timestamp.

## Appendix D — Related files

- Design tokens and nav: `Aloha Modernization/01_UI_Rewrite_KS-1102/Design_Reference.md`
- Mockup contents: `Aloha Modernization/01_UI_Rewrite_KS-1102/Screen_Inventory.md`
- Epic gaps (design-side only, now superseded on production): `Gap_Analysis_Design_vs_Prod.md`
- Open questions Q1–Q4, E1–E2: `Aloha Modernization/00_Program/Open_Questions.md`
