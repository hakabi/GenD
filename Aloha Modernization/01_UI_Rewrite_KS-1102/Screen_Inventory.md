# Screen Inventory — extracted from the customer handoff

**What is on each screen**, extracted from `source/index.html`. Companion to
[`Design_Reference.md`](./Design_Reference.md), which covers tokens, navigation and components.

**Why this exists:** the handoff is 1.88 MB and cannot be attached to Confluence or opened usefully. This
file carries what the team needs to size and build the milestones without it.

**Owner:** BA · **Extracted:** 21 August 2026 · **Source:** `source/index.html`

---

## 1. At a Glance — six KPI cards

The M1 screen ([KS-1106](https://gendvn.atlassian.net/browse/KS-1106)). Values below are the design's
sample data, not live figures — what matters is the **structure**.

| KPI | Sample | Sub-label | Split rows | Source line |
|---|---|---|---|---|
| **NAV** | `$14.69B` | Net Asset Value · Solovis | Private NAV `$8.51B` · Public NAV `$6.18B` | `ALOHA · SOLOVIS · AUG 07 2026` |
| **Cash Balance** | `$918.4M` | — | Endowment Cash `$472.0M` · Collateral Cash `$446.4M` | `ALOHA · CASH FORECAST · AUG 13 2026` |
| **Risk %** | `14.4%` | Annualized portfolio volatility | — | `ALOHA · RISK MODEL · AUG 07 2026` |
| **Equity Beta** | `76.4%` | Total Endowment · 0.764 | Private Equity Beta `1.19` · Public Equity Beta `0.84` | `ALOHA · AUG 07 2026` **✓ LIVE** |
| **Illiquid Assets** | `40.9%` | % of portfolio NAV | — | `ALOHA · SOLOVIS · AUG 07 2026` |
| **Unfunded Commitment** | `$1.2B` | Total unfunded commitments | — | `ALOHA · SOLOVIS · AUG 07 2026` |

### 🔴 KS-1106 under-specifies this screen

The ticket says: *"Implement Overview → At a Glance KPIs (NAV, Risk %, Equity Beta, Illiquid,
Unfunded)"* — **five** KPIs. The design has **six**.

| Gap | Detail |
|---|---|
| **Cash Balance is missing from the ticket** | A full KPI card with two split rows, sourced from Cash Forecast |
| **Split rows are not mentioned** | Three of the six carry a two-row breakdown beneath the headline number. That is additional layout and additional data wiring |
| **Per-KPI provenance is not mentioned** | Every card carries its own source-and-as-of line, and each may differ (`AUG 07` vs `AUG 13`). The ticket's *"Live/as-of metadata shown"* reads as one page-level stamp; the design has **six independent ones** |
| **A live indicator exists** | Equity Beta shows `✓ LIVE`. Nothing states when that appears or what drives it |

**Recommend refining KS-1106 before M1 starts.** As written, a developer would build five simple tiles and
miss roughly a third of the screen's data wiring.

`kpi-card` classes present: `kpi-row` · `kpi-card` · `kpi-lbl` · `kpi-val` · `kpi-sub` · `kpi-split` ·
`kpi-split-row` · `kpi-split-val` · `kpi-src`.

## 2. Cards by screen

Container ids are the design's own, useful when grepping the source.

| Screen | Container | Cards |
|---|---|---|
| **Risk** *(overview)* | `sec-body-risk` | Total Risk as of … — `ALOHA · RISK MODEL OUTPUT` |
| **Allocation** | `sec-body-allocation` | Asset Class Breakdown *(allocation by NAV)* · Beta by Asset Class *(Total FAD Policy)* |
| **Cash Forecast** *(overview)* | `sec-body-cashfc` | Cash Balance & Beta Projection *(12-month rolling)* · Fixed Income, Cash & Derivatives |
| **Performance → Summary** | `sec-body-perf` | Endowment Historical Returns — Total IMG / Private Equity / Public Equity / Absolute Return |
| **Bottom Funds** | `sec-body-bottomfunds` | Fund Returns & Ratings — toggle *Both / Returns / Ratings* |
| **Risk Model → Output** | `risk-tab-output` | Total Risk `ALOHA CRBM · v4.2` · Risk Allocation by Asset Class · Top Risk Contributors · Top Ten Contributors to Equity Beta Risk **(by Index)** · **(by Region)** · Top Ten Manager Contributors to Risk |
| **Risk Model → History** | `risk-tab-history` | Run History — last 5 runs |
| **Risk Model → Parameters** | `risk-tab-params` | *(container exists; no titled cards extracted)* |
| **Cash Model → Dashboard** | `cash-tab-dash` | Fixed Income, Cash and Derivatives · Cash Balance and Beta Projection · **Hypothetical Flows** *(+ New Scenario Set, + Add Flow)* · Projected Cash Flow Details · Forecast Parameters |
| **Cash Model → Historical Flows** | `cash-tab-hist` | Net Cash Flows · Historical Capital Calls and Distributions *(All / Private Equity / Real Assets)* · Private Equity · Real Assets |
| **Cash Model → Details** | `cash-tab-det` | Future Transaction Details · Upcoming Transactions *(Export CSV)* |
| **Beta Model → Scenario Test** | `beta-tab-scen` | As of … *(+ Add/Edit Funds)* · Prior Day Comparison |
| **Beta Model → Model Detail** | `beta-tab-detail` | Beta Estimates by Asset Class *(60-mo regression vs MSCI ACWI)* · Model Configuration `v3.1` · Beta History *(trailing 6 month-ends)* |
| **Performance sub-views** | `perf-view-periods` · `perf-view-pe-periods` · `perf-view-pub-periods` · `perf-view-ar-monthly` · `perf-view-hf-monthly` | Five period/frequency views. `hf-monthly` carries **Top Sharpe Ratios** `ALOHA LIVE` |
| **Top Funds** | `sec-body-topfunds` | Shares the Fund Returns & Ratings structure |

> **Performance has five sub-views**, selected via `perf-view-select`: total periods, PE periods, public
> periods, absolute-return monthly, hedge-fund monthly. The navigation shows one "Summary" entry, so this
> is **more screen than the sidebar suggests** — relevant when sizing that milestone.

## 3. Table structures — 19 distinct

The data density of this application. Column counts in brackets.

**Risk Model**

| Table | Columns |
|---|---|
| Risk allocation by category *(6)* | Category · Weight · Exp. Real Return · Risk · Marg. Risk · Risk Alloc. |
| Equity beta by index *(5)* | Index · % Weight of Equity Beta · Risk · Risk Alloc. % of Equity Beta Risk · Risk Alloc. % of Total Risk |
| Equity beta by region *(4)* | Region · % Weight of Equity Beta · % of Equity Beta Risk · % of Total Risk |
| Manager contributors *(3)* | Manager · % Weight of FAD · Risk Alloc. % of Total Risk |
| Asset class assumptions *(3)* | Asset Class · Expected Return · Risk |
| Correlation matrix *(8)* | Equity · Credit · Nominal Bond · TIPS · Real Assets · Equity Alpha · AR Alpha · PE/RA Alpha |
| IR / illiquidity *(3)* | Asset · Expected IR · Illiquidity Premium |
| Run history *(6)* | Run Date · Version · Total Risk · Exp. Real Ret. · Endowment Beta · Status |

**Cash Forecast**

| Table | Columns |
|---|---|
| Hypothetical flows *(7)* | In Model · Fund · Beta · Amount ($M) · Cash Settlement · Effective Date · Transaction Type |
| Projected cash flow *(5)* | Period · Est. Illiquid Daily Net Outflow · Actual Net Cap Calls/Dist · Orders · Trust Draw |
| Historical PE flows *(21)* | Date · Buyout & Growth Equity · Distressed & Credit · Hawaii Targeted · Venture Capital · Total PE — each with Call / Dist. / Net |
| Historical real assets *(13)* | Date · FAD Real Estate · Natural Resources · Total Real Assets — each with Call / Dist. / Net |
| Future transactions *(10)* | Investment · Asset Class · Trade Type · Category · Settlement · Effective · Amount · Beta · Beta Contrib. · Beta Impact ($) |

**Equity Beta Model**

| Table | Columns |
|---|---|
| Scenario test *(8)* | Asset · Beta · Expected Beta · Current NAV/MV · Scenario Flows ($M) · Scenario NAV · % of Endowment (Current) · % of Endowment (Scenario) |
| Prior day comparison *(9)* | Asset · Current NAV/MV · Dollar Change in NAV · NAV% · Beta · Change in NAV · Change in Beta *(grouped under "Actual" / "Impact on Total Endowment Beta Due to")* |
| Beta estimates *(6)* | Asset Class · Proxy Index · Beta · R² · NAV Wt. · Beta Contrib. |
| Beta history *(6)* | Month End · Endowment Beta · Policy Beta · Active Beta · Fit R² · In Range |

**Funds**

| Table | Columns |
|---|---|
| Fund returns & ratings *(11)* | # · Fund · Beta · NAV · % FAD · MTD · QTD · FYTD · 5 YR · Volatility · Sharpe |

> **The two widest tables are 21 and 13 columns**, both with grouped headers (a parent spanning
> Call/Dist./Net triplets). Grouped headers plus horizontal scroll is a real component, not a styling
> detail — worth its own line in M0's component work.

## 4. Charts — 🔴 a finding for M0

**All charts in the handoff are hand-built inline `<svg>`. 56 SVG elements; zero `<canvas>`.** No charting
library is referenced anywhere in the file.

KS-1105 (M0) says: *"Chart wrapper spike (reuse existing chart library)."* The design does not demonstrate
a library — it demonstrates bespoke SVG. **The spike therefore has a decision to make that the ticket does
not acknowledge:**

- Reproduce these visuals in the existing chart library — risks not matching the design exactly
- Port the SVG as components — matches exactly, but no library affordances (tooltips, responsiveness,
  accessibility) come for free
- A mix — library for standard charts, SVG for the bespoke ones

**Raise this before the spike starts**, not after. It changes what the spike is testing.

Visual components in the design:

| Component | Count | What it is |
|---|---|---|
| `rbar` *(+ `-track` `-fill` `-lbl` `-val` `-meta`)* | 21 | Horizontal risk-contribution bars. The most-used visual |
| `donut-wrap` *(+ `-big` `-sm` `-center` `-pos`)* | 2 | Allocation donuts, large and small variants |
| `retchart` | 5 | Return charts on the performance views |
| `rc-legend` / `rc-leg-item` | 9 / 27 | Chart legends |
| `runbar` | 10 | Action bars above model tables |

## 5. Summary of findings

| # | Finding | Affects |
|---|---|---|
| **S-1** | KS-1106 names 5 KPIs; the design has **6** (Cash Balance omitted), plus split rows and six independent source stamps | KS-1106 — refine before M1 |
| **S-2** | Charts are bespoke inline SVG, not a library. M0's "reuse existing chart library" is an open decision | KS-1105 — raise before the spike |
| **S-3** | Performance has **five sub-views** behind one sidebar entry | Milestone sizing |
| **S-4** | Two tables run 21 and 13 columns with grouped headers | M0 component work |
| **S-5** | `risk-tab-params` exists but has no titled cards in the source — content may be incomplete in the handoff | Confirm with KS |

S-1 and S-2 are the two worth acting on this week.
