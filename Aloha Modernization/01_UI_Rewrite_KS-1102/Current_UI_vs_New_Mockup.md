# Current Aloha UI vs New Mockup — Peer Comparison

**Compared:** the live application at `https://aloha.conceptia.com/#/endowment`, signed in as Binh Ha and
driven in Chrome on **24 August 2026** — against [`mockups/index.html`](./mockups/index.html), served
locally and exercised in the same browser.

**Owner:** BA · **Bears on:** [KS-1102](https://gendvn.atlassian.net/browse/KS-1102) ·
[KS-1103](https://gendvn.atlassian.net/browse/KS-1103) · [KS-1104](https://gendvn.atlassian.net/browse/KS-1104)

> **The mockup is the KS handoff.** `mockups/index.html` is byte-identical to `source/index.html` apart
> from line endings. This is the customer's design, not a GenD-authored alternative — every gap below is a
> gap in *their* design, and every one is a question to take back to them.

---

## Verdict

**The mockup is not a re-skin of today's Aloha. It redesigns the read-only analytics and drops the write
half of the application entirely.**

Counting destinations: **7 production destinations have no counterpart in the mockup, 7 mockup
destinations have no counterpart in production, and 4 overlap.**

Two consequences for KS-1102:

1. **The epic's four "known gaps" understate the difference by a wide margin.** The real gap is a whole
   category of work — fund creation, fund editing, file and data loading, manager records, pipeline
   stages, and global model settings. None of it exists in the design.
2. **Two mockup screens are wrong, not merely different.** Public Funds and Private Funds display
   total-endowment KPIs instead of scoped ones.

### One finding outside the UI comparison that changes the epic

KS-1102 frames the work as **AngularJS → Angular 22**. The live application reports `ng-version 14.0.7`
and is built on **PrimeNG** (`p-tabview`, `p-dropdown`, `p-autocomplete`, `p-dialog`, `p-toast`), shipped
as a single 5.14 MB `main.015d9fbab0887a0a.js`. **It is not AngularJS.** Either a separate legacy
application exists that is not the one at this URL, or the epic's premise — and the estimate resting on
it — needs revisiting. **Confirm before M0 starts.**

---

## Navigation — the two applications side by side

| | **Production (live)** | **Mockup** |
|---|---|---|
| Model | **Two levels** — scope tabs over content tabs | **One level** — left sidebar, 4 groups, 12 destinations |
| Level 1 — scope | Total Endowment · Public Fund · Private Fund · Pipeline | none |
| Level 2 — content | Overview · Cash Forecast · Return (Public) · Return (Private) · Risk · **Liquidity** · **Scenario Test** | Overview · Performance · Models · Portfolio |
| Global filter | **Owned by KS** checkbox, under the search box, on every screen | none |
| Theme | Light only | **Dark default**, light override |
| Fund navigation | Search → autocomplete → **opens the fund in a new browser tab** | none — funds are a table on a page |
| Session control | Avatar menu → **Log Out** | none |
| Page chrome | Logo · Search · user · Upload · Fund Setup · **settings gear** | Sidebar: logo · live chip · nav · user row · **Dark Mode switch**. Top bar: Search · user · Upload · Fund Setup · **sun icon** |

> **Added 24 Aug, from the production screenshots.** The two-level structure was missed in the first
> version of this document, because the live session rendered only the app shell and the route table does
> not contain the content tabs. The seven content tabs are the real navigation of production, and the
> mockup's twelve sidebar items map onto them only loosely — `Return (Public)` and `Return (Private)` have
> no clean counterpart, and `Liquidity` has none at all.

### Destination-level gap

| Only in production (7) | Only in the mockup (7) | In both (4) |
|---|---|---|
| Pipeline · Managers · Manager detail · Fund Editor · Data Loading · Manager Data Loading · File Upload | Risk *(overview)* · Allocation · Cash Forecast *(overview)* · Performance Summary · Top Funds · Bottom Funds · Equity Beta Model | Endowment ↔ At a Glance · Public Fund ↔ Public Funds · Private Fund ↔ Private Funds · Fund detail ↔ Risk Model / Cash Forecast Model |

---

## The nine differences that matter

| # | Difference | Verdict |
|---|---|---|
| **D1** | The mockup has **no write path at all**. Production creates and edits funds, loads four XLSX feeds, and syncs to Dynamo | 🔴 Scope decision for KS |
| **D2** | **Model parameters are centralised in production, distributed per model in the mockup** — and **Risk Free Rate is absent** | 🟠 Changed, plus one missing parameter |
| **D3** | **Public Funds and Private Funds show total-endowment KPIs**, not scoped ones | 🔴 Design defect |
| **D4** | **Scope switching is gone.** Production's 4 tabs rescope the same 5 metrics | 🔴 Interaction lost |
| **D5** | **Total Unfunded Commitments is a live Solovis deep link** in production, plain text in the mockup | 🟠 Integration lost |
| **D6** | **Owned by KS** is a real global filter; the mockup's "My Ratings" is not the same control | 🟠 Confirms G4 is real |
| **D7** | **Two different scenario tools.** `Scenario Test` is relocated into Equity Beta Model; the Risk Model's fourth sub-tab **`Scenario Testing` is missing entirely** | 🔴 **The epic was right** |
| **D8** | **Pipeline is a real staged workflow** (5 stages), not just a page | 🟠 Confirms G2 is real |
| **D9** | The mockup's **light theme is incomplete** — the top bar is hard-coded dark | 🟡 Fix in M0 |

### D1 — The write half is missing

Production's `+ Fund Setup` opens a full create dialog with a **Modeling / Pipeline** mode toggle and up
to nine fields, seven of them required, ending in **Save**. Behind it sit the `fund-editor`,
`file-upload`, `data-loading` and `manager-data-loading` routes, four XLSX loaders, **Replace / Merge**
load modes, and a **Sync with Dynamo** action. In the mockup, `⬆ Upload` and `+ Fund Setup` are rendered
as buttons with no destination behind them. **This is the single largest gap and it is not on the epic's
list.**

### D2 — Global Settings

The gear in production opens **Cash Index**, **Risk Free Rate** and **Equity Beta Benchmark** — three
required selectors with Cancel / Apply that drive calculations across the whole application. The mockup's
equivalent is `<button aria-label="Settings" onclick="return false;">`, drawn as a sun and inert.

> **Corrected 24 Aug, from the rendered mockup.** The first version of this section said the three
> parameters had no home in the design. That is wrong. The design **distributes** them instead of
> centralising them: `CASH INDEX *` = *FTSE 3 Month T-Bill Index · SBMMTB3 Index.USD* is an editable field
> in **Risk Model → Parameters**, and `Benchmark: ACWI` is displayed read-only in **Equity Beta → Model
> Detail**. **Risk Free Rate is genuinely absent.** The real difference is centralised-vs-distributed, plus
> one missing parameter — not a missing screen.

### D3 — Scoped KPIs are not scoped

Production rescopes five metrics per tab: Public Fund NAV **7.41 Billion**, Private Fund NAV **5.85
Billion**, Total Endowment **14.62 Billion**. The mockup's Public Funds screen repeats the endowment strip
— **$14.69B NAV, 14.4% Risk, 76.4% Equity Beta** — above a public-only fund table. Either the KPI strip
should be scoped or it should not be on those screens; as drawn it is misleading.

### D7 — Scenario Test, corrected

[`Gap_Analysis_Design_vs_Prod.md`](./Gap_Analysis_Design_vs_Prod.md) concluded that Scenario Testing was
**relocated, not removed**. That holds — but it is also **narrowed**. Production carries named scenarios
with save and delete, plus Run Mode, Run Time, User, Original/Adjusted, High/Low and Growth Assumption.
The mockup's Equity Beta → Scenario Test offers Test Scenario Input, Calculate Scenario, Reset Flows and
Print.

> 🔴 **RETRACTED and rewritten 24 Aug, from the production screenshots.** Both earlier versions of this
> section were wrong, because they merged **two different production screens** into one.
>
> | | **`Scenario Test`** | **`Scenario Testing`** |
> |---|---|---|
> | Where | Top-level **content tab**, beside Liquidity | The Risk Model's **fourth sub-tab** |
> | Level | Asset class, endowment-wide | **Fund level** — every fund, with its Manager |
> | Actions | Test Scenario Input · Print · Search · + Add/Edit Funds | **Reset to default · Save · Run** |
> | Extra columns | — | Tracking Error · Benchmark · Short Account · Alpha Correlation |
> | In the design? | **Yes** — reproduced almost exactly inside Equity Beta Model, Prior Day Comparison included | **No. Absent entirely** |
>
> The save/name/delete this section attributed to `Scenario Test` was never on that screen — it belongs to
> `Scenario Testing`. Production's own `Scenario Test` tab has no Save either, so the design is **not**
> narrowing it.

**The two questions for KS:**

1. Is moving `Scenario Test` into the Equity Beta Model deliberate? *(Content matches; only the location
   changed. Low risk.)*
2. **Where does the Risk Model's `Scenario Testing` go?** Fund-level benchmark assignment, tracking error,
   alpha correlation and short-account flags have no home in the design at all. **KS-1102's original
   wording — "prod has 4 tabs; design has 3" — was correct**, and
   [`Gap_Analysis_Design_vs_Prod.md`](./Gap_Analysis_Design_vs_Prod.md) has had its G1 verdict reverted to
   match.

---

## Where the KPI strip lands

The endowment screen is the one both sides implement, so it is the cleanest comparison.

| | **Production** | **Mockup** |
|---|---|---|
| Metrics | 5 | **6** — adds **Cash Balance** |
| Layout | one horizontal strip inside a tab | six cards, then three full analytic sections on the same scroll |
| Breakdown rows | none | 3 of 6 carry two split rows |
| Provenance | one stamp for the row — `August 21, 2026 15:01 HST` | **six independent** source-and-as-of lines |
| Live indicator | none | `✓ LIVE` on Equity Beta |
| Unfunded | hyperlink into a Solovis report | plain text |
| Below the strip | nothing | Risk Overview · Cash Forecast · Asset Allocation |

This confirms finding **S-1** in [`Screen_Inventory.md`](./Screen_Inventory.md): **KS-1106 names five KPIs
and the design has six.** It adds two items KS-1106 does not mention — the Solovis deep link, and the fact
that At a Glance is a **long scrolling page**, not a tile dashboard.

---

## What to do next

| Priority | Action |
|---|---|
| **1** | Settle the platform question (Angular 14 vs AngularJS) with KS **before** M0 estimates are committed |
| **2** | Take **D1 and D2** to KS as one scope conversation: is the write half in or out of the rewrite? |
| **3** | Raise **D3** as a design correction — it needs no decision, only a fix |
| **4** | Re-ask **G1** as the two-part question in **D7** |
| **5** | Close **E1/E2** on the old gap analysis. This document verifies the production side for the app shell and the endowment screen only; deep screens still rest on July screenshots |

---

# Appendix — Evidence

## A1. How the live side was established

Chrome, real session (`Binh Ha`), 24 August 2026. Route table read from the shipped bundle; screens
exercised by clicking. Environment read from `assets/config/env.js`:

```
apiUrl            https://api.workbench.conceptia.com
provider          CONCEPTIA
listFeatureBeta   pipeline|cashforecast
betaBenchmarkId   SPTR Index.USD
cashFactsetId     SBMMTB3 Index.USD
rfrateId          SBMMTB3 Index.USD
```

Auth is Azure AD / MSAL — `azureTenantId` and `azureClientId` are present in `env.js`.

## A2. Production route table (verbatim, from `main.015d9fbab0887a0a.js`)

```
""                                                login
endowment                                         public-fund
public-fund-details/:fundId/:fundSource           private-fund
private-fund-details/:managerId/:managerSource/:fundId
private-fund-details/:managerId/:managerSource    pipeline
managers                                          managers/:managerId/:managerSource
fund/:fundId/:activeTabIndex                      fund/:fundId/:fundSource/:activeTabIndex
fund-editor                                       fund-editor/:fundType/:fundId
data-loading                                      manager-data-loading
file-upload                                       **
```

Angular `14.0.7`; bundle 5,261 KB. Component tags observed in the DOM: `app-root`, `app-header`,
`app-search-fund`, `app-navbar`, `app-endowment-summary`, `app-nav-summary`, `app-public-fund-summary`,
`p-autocomplete`, `p-checkbox`, `p-avatar`, `p-menu`, `p-tabview`, `p-tabpanel`, `p-toast`,
`p-confirmdialog`, `p-dialog`.

## A3. Endowment screen — live values, 24 Aug 2026

Stamp on every row: `August 21, 2026 15:01 HST`.

| Tab | Equity Beta | Risk | % Illiquid Asset | NAV | Total Unfunded Commitments |
|---|---|---|---|---|---|
| Total Endowment | 0.757 | 14.3% | 40.0% | 14.62 Billion | 1.2 Billion |
| Public Fund | 0.591 | 14.3% | 40.0% | 7.41 Billion | 1.2 Billion |
| Private Fund | 1.167 | 14.3% | 40.0% | 5.85 Billion | 1.2 Billion |
| Pipeline | *(empty panel)* | | | | |

> Risk, % Illiquid Asset and Unfunded are **identical across all three scopes** while Equity Beta and NAV
> differ. Worth a separate question to the product owner — a data-scoping question, not a design one.

`Total Unfunded Commitments` is an `<a>` to
`kamehameha.gateway.solovis.com/ReportData/ViewReport?reportCode=CFF2FC6A-88BC-4904-A4FB-E8E5B814C5AD`.

## A4. Fund Setup dialog — field inventory

**Mode: Modeling**

| Field | Required | Control |
|---|---|---|
| Fund Type | — | dropdown — `Private Fund` · `Public Fund` |
| Fund Manager | ✱ | dropdown |
| Fund Name | ✱ | textarea |
| Lowest Level Sub-Asset Class | ✱ | dropdown |
| Asset Class | ✱ | derived, read-only |
| Fund Sub Asset Class Level 1 | ✱ | derived, read-only |
| Fund Sub Asset Class Level 2 | ✱ | derived, read-only |

**Mode: Pipeline** — adds `Primary Contact: First, Last` ✱, `Fund Liquidity Type` ✱ (`General` ·
`Illiquid`), `Primary Responsible` ✱, and a stage selector defaulting to `1 - Pre-One Pager`. The
asset-class derivation fields become optional. Actions: **Cancel** · **Save**.

**Pipeline stages:** `0 - Back Burner` · `1 - Pre-One Pager` · `2 - One Pager` · `3 - Memo` · `4 - RFA`

**Pipeline list columns:** Fund Name · Manager Name · Asset Class · Sub Assetclass 1 · Geography ·
Responsible · Pipeline Status

## A5. Global Settings dialog

| Field | Required | Value observed |
|---|---|---|
| Cash Index | ✱ | FTSE 3 Month T-Bill Index |
| Risk Free Rate | ✱ | FTSE 3 Month T-Bill Index |
| Equity Beta Benchmark | ✱ | MSCI Europe Growth Net TR Index (EUR) |

Actions: **Cancel** · **Apply**.

## A6. Production capability strings with no mockup counterpart

Extracted from the shipped bundle. Presence of a string is evidence the capability ships; it is not
evidence of where it appears on screen.

> **Corrected 24 Aug.** The first version of this table was built from the production bundle alone, and
> assumed the mockup lacked anything the bundle named. That produced false entries. Removed after checking
> the rendered mockup: **`Last 3 Months Historical Pacing`, `Last 12 Months Historical Pacing` and
> `Manual Pacing`** are all present, as options on an `Illiquid Pacing Method` field in the Cash Forecast
> Model; **`Buffer`** is present as *Minimum Buffer ($ Millions)* and *Minimum Notional Buffer (%)*; and
> **`Export to Excel`** has counterparts in `Download Report`, `Download Excel` and `Export CSV`.
> **Every remaining row below was re-checked against the rendered mockup, not only the bundle.**

| Area | Strings |
|---|---|
| **Data loading** | `INDEX - XLSX` · `Cambridge Benchmarks - XLSX` · `Solovis Ratings - XLSX` · `PipeLine Setup - XLSX` · `Replace` · `Merge` · `Current Data` · `All Data On Table` |
| **Integrations** | `Sync with Dynamo` · `AllFiledSendToDynamo` · `FindNode` · `Albourne` · `Evestment` · `Solovis` · `Cambridge` |
| **Fund terms** | `Lockup` · `Lockup length (months)` · `Liqudity Frequency` *(sic)* · `Hurdle Type` · `Hurdle Rate (%)` · `HurdleBenchmark` · `Ramp Type` · `FeeTermModelParameter` · `Hard Hurdle` · `Soft Hurdle` · `NAV Dependent` · `Performance Dependent` |
| **Due diligence** | `Key person` · `Retention of key personnel` · `Stable, diversified LP base` · `Strong reputation among LPs` · `Employee owned` · `Single flagship product` · `GP investment vs. net worth` · `GP investment vs. excess fee income` · `Appropriate sharing of economics` · `Organizational complexity` |
| **Risk scenarios** | `My Scenario` · `Run Mode` · `Growth Assumption` · `Failed to delete risk scenario.` · `Risk model calculated successfully.` · `No funds available to run scenario.` |
| **Cash forecast** | `My Flows` · `Team Flows` |
| **Periods** | `KS Inception` · `Last 1 Year` · `Last 3 Years` · `Last 5 Years` · `Last 7 Years` · `Last 10 Years` |

Strings **absent** from the production bundle but present in the mockup: `At a Glance`, `Top Funds`,
`Bottom Funds`, `Equity Beta Model`, `Model Detail`, `Run History`, `Dark Mode`.

**Also removed from the table above on 24 Aug**, having been found in the rendered mockup: `Trust Draw`
(a Trade Type option in Cash Forecast → Details), `Cash Closing` and `Closing Risk` (chart legend items on
the Cash Balance & Beta Projection chart), and `Original` / `Adjusted` (options on *PE NAV Estimation
Methodology* in Risk Model → Parameters). `Run Mode` stays — its two apparent matches were the substring
in **Run Mode**`l`. `Solovis` also appears once in the mockup, but as a provenance label on the NAV card,
not as an integration.

> 🔴 **My "G3 correction" was itself wrong — retracted 24 Aug.** This paragraph used to argue that
> Liquidity is only a fee-and-terms section of the fund model and not a page, because there is no
> `liquidity` route in the bundle. **That inference was invalid.** `Liquidity` **is** one of production's
> seven **content tabs**, sitting between Risk and Scenario Test — visible in both
> `Scenario Test Tab.jpg` and `Risk Tab with Scenario Testing.jpg`. Content tabs are not routes, which is
> why the route table never showed it. **G3 in the gap analysis was right; my retraction of it was the
> error.** The tab's contents have still never been captured — see §A9.

## A7. Fund returns table — column-by-column

| Production | Mockup |
|---|---|
| Fund Name · Manager Name · Asset Class · Benchmark · Beta · Est Daily NAV · % of FAD · MTD · QTD · FYTD · 3 Years · 5 Years · 10 Years · Today | Fund · NAV · % FAD · Beta · MTD · QTD · FYTD · **BM FYTD** · 3 YR · 5 YR · 10 YR |

Dropped: **Manager Name**, **Benchmark**, **Est Daily NAV**, **Today**. Added: **BM FYTD**.
Mockup controls: `Returns / Ratings` toggle · `My Ratings` checkbox · `Expand All` · `Collapse All`.

## A8. Light-theme defect (D9)

With `data-theme="light"` applied in the mockup:

| Element | Computed background | Correct? |
|---|---|---|
| `body` | `rgb(238, 242, 247)` — `--bg` | ✅ |
| `nav.sidebar` | `rgb(255, 255, 255)` — `--bg2` | ✅ |
| top bar | `rgba(13, 17, 23, 0.95)` — **hard-coded dark** | ❌ |

The top bar does not use a token. Fix during M0 token work; it is not a question for KS.

## A9. ⚠️ What this document does **not** verify

Fund detail, Pipeline content and Managers **could not be exercised live on this account**. Routes
`#/public-fund-details/535183/ALB`, `#/fund/535183/0` and the Pipeline tab panel all rendered the
application shell and nothing else, after full reloads and 15+ second waits. Only three API calls fire on
those routes — `GET /portfolio_page`, `POST /fund/summary_nav`, `GET /page/setting`.

Everything in this document about those screens comes from **bundle strings** and from the twelve
screenshots dated 2 July 2026 in `Harness/Aloha Page/`. **Clear this before the KS conversation** — either
with a differently-permissioned account or against the lab environment.

## A10. Reproducing this comparison

Run from `01_UI_Rewrite_KS-1102/mockups/`:

```bash
python -m http.server 8899 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8899/index.html`. Opening `index.html` directly from disk also works. The live
side needs the user's real Chrome — the Azure AD session does not exist in the in-app browser.
