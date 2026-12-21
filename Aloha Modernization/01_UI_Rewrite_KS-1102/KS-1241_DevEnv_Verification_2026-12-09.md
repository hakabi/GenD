# KS-1241 — Developer environment check · 2026-12-09

Read-only walk of the seven KS-1241 areas. Nothing was saved, applied, run, uploaded, calculated, or moved. No Jira change.

The app under test is the developer build of Aloha v2. It is compared with the v2 sandbox and with v1 (the workbench-app sandbox). "v1" means that sandbox, not production and not the design mockup.

| Role | URL | What it is |
|---|---|---|
| **Developer v2** (under test) | `https://aloha-v2.conceptia.com` | Angular 22.3.2, bundle `main-L6EXH6LF.js`. API `https://api.workbench.conceptia.com` |
| **v2 sandbox** | `https://aloha-v2.lab.gend.vn` | Angular 22.3.2, bundle `main-R3YGZIKO.js`. API `https://workbench-api-sandbox.lab.gend.vn` |
| **v1 sandbox** | `https://workbench-app.lab.gend.vn` | Current Aloha. The functional reference |

The same account was signed in on all three. Endowment figures are as of **8 Dec 2026** unless a screen says otherwise. Observed 9 Dec 2026.

**How to read a difference.** The developer site is a different front-end bundle and a different API from the sandbox. A missing control is a UI gap. A different number, with the same control, is called out as data on `api.workbench.conceptia.com` until someone confirms the API should match the sandbox.

## 1. Result in one page

The developer shell, navigation, lists, fund page, models, and Fund Setup dialog are the same product as the v2 sandbox. The KS-1241 controls that were fixed on the sandbox are present here too: export, responsible names, commitment and unfunded, full-dollar NAV, the Oasis group row, conviction as High / Medium / Low, risk-model tabs, and the Equity Beta as-of time.

The differences that matter are data on the developer API, not missing screens.

| Area | Developer vs v2 sandbox | Developer vs v1 | Note |
|---|---|---|---|
| Shell and Total Endowment | Same headlines, same asset table, same Solovis report codes | Asset table matches. v1 prints Fixed Income beta as `(0.07)`; both v2s print `-0.07`. v1 unfunded card says `1.4 Billion`; both v2s say `$1.36B` | Risk-allocation percents differ by 0.01 because the risk run differs. See Risk Model |
| Pipeline list | Same stage cards, same columns, same names, export present | Same | Blank geography shows as `—` in v2 and blank in v1 |
| Pipeline dashboard | **Movement and selectivity differ** | Sandbox matches v1. Developer does not | Fund-count "Today" on both v2s follows the stage cards, not v1's dashboard column |
| Public and Private lists | Same dollars and betas. Top-level public group **order** differs | Dollars match. v1 list order differs from both v2s on private subgroups | Oasis group row is back on both v2s, same NAV as v1 |
| Fund page, fund 744 | Facts strip matches. **Team rating and historical risk-free rate do not** | Facts strip matches v1. Rating matches the sandbox (10.0), not the developer build (7.5) | Overview tab is v2-only |
| Risk Model | Same tabs, same category rows. **As-of time differs** | Sandbox as-of matches v1 | Developer `07:20 HST`, sandbox and v1 `16:42 HST` |
| Equity Beta | As-of time identical | As-of time identical | `12/08/2026 16:01 HST` |
| Cash Forecast | Same dollar block | Same dollar block | Sandbox and v1 open on scenario `Bi Haka C3`. Developer opens with no scenario selected |
| Fund Setup dialog | Same stage, same required marks, same three names in Primary Responsible | Stage and required marks line up with the 7 Dec pass | Dialog cancelled. Nothing saved |
| Settings | Dropdowns work (253 options, required). **Saved picks differ** | Sandbox picks match the 7 Dec v1/v2 check. Developer picks do not | Cancelled. Nothing applied |

## 2. Where the developer build differs

These are the items to look at before treating the developer environment as a copy of the sandbox.

### 2.1 Pipeline dashboard — movement and selectivity

Stage cards match on all three: RFA 5, Memo 2, One Pager 9, Pre-One Pager 86. Date range on both v2s is 2025-12-09 to 2026-12-09. v1 shows the same dates as 12/09/2025 and 12/09/2026.

The movement grid does not match.

| From \ count into One Pager / Pre-One Pager | Developer | v2 sandbox | v1 |
|---|---|---|---|
| Pre-One Pager → One Pager | 87 | 89 | 89 |
| One Pager → Pre-One Pager | 25 | 28 | 28 |
| New → Pre-One Pager | 169 | 172 | 172 |

Selectivity "New":

| Stage | Developer | v2 sandbox | v1 |
|---|---|---|---|
| Pre-One Pager | 177 | 180 | 180 |
| One Pager | 89 | 91 | 91 |
| Memo | 58 | 58 | 58 |

Decline counts match on all three (65 / 15 / 2). The other movement cells that were read match. The developer API is the one that is off, by 2 or 3 on those five cells.

Fund count "Today" is a separate, older point. Both v2s show the stage-card numbers (86 / 9 / 2 / 5, Back Burner 229). v1's dashboard column is still the other set (67 / 6 / 1 / 2, Back Burner 230). On 30 Nov, v2 was described as copying both of v1's figures. Today both v2s show one figure, the card figure, in the cards and in the table. That is the same on the developer build and the sandbox, so it is not new to this environment.

### 2.2 Risk Model — an earlier run on the same day

Output category rows (weights, expected return, risk, marginal risk) match across all three. Totals are 13.86% total risk and 6.96% expected real return.

| | Developer | v2 sandbox | v1 |
|---|---|---|---|
| As of | 2026-12-08 **07:20 HST** | 2026-12-08 **16:42 HST** | 2026-12-08 **16:42 HST** |
| Beta share of risk | 88.40% | 88.41% | 88.41% |
| Alpha share of risk | 11.60% | 11.59% | 11.59% |
| Version | v4.2 | v4.2 | Risk Model Dashboard |

The 0.01 point gap on the dashboard Risk Overview is this same run, not a separate rounding bug. Parameters were opened on the developer build only: As of Date and Benchmark As of Date both 2026-12-09, Cash Index FTSE 3 Month T-Bill, PE NAV method Original (Original / Adjusted). v1 parameters show the same dates, the same cash index, and Original. Nothing was saved or run. History filters were not opened.

### 2.3 Fund 744 (ACK Asset Partners II, LP) — rating and risk-free rate

Route used: `/funds/public/744?source=solovis` on both v2s. v1 route is `#/public-fund-details/744/solovis`.

The facts strip matches all three: Equity Hedge, Location blank, Hard Lockup blank, High Watermark Y, management fee 1.5%, performance fee 18%, inception 11/01/2005, KS inception 09/30/2021, as of 30 Nov 2026. Net return ITD is 11.4% on both v2s. Growth of $1 is $9.76 against a benchmark of $3.65. Checklist is 0/61. The autoscore table is identical (inception 7.22, 10 years 5.48, 5 years 5.00).

The team rating does not match.

| | Developer | v2 sandbox | v1 header |
|---|---|---|---|
| Edge / Org / Track | 7.5 / 7.0 / 8.0 | 10.0 / 10.0 / 10.0 | 10.0 / 10.0 / 10.0 |
| Overall | 7.5 | 10.0 | 10.0 |
| Conviction control | High / Medium / Low, value High, shown as 10.0 | Same | Slider counts were not re-checked; the history row shows 10.0 |
| Peer rank | #2 of 7 | #1 of 4 | Not on this v1 screen |

Conviction on both v2s is the select `#rating-conviction` (empty / High / Medium / Low), not a 0–10 slider. Edge, Org, and Track are still 0–10 sliders. That matches the 7 Dec recheck. The rating tab on both v2s says this user has not reviewed the fund, and both show the same demo history rows. The 7.5 versus 10.0 is the stored team rating on each API.

Historical risk-free rate on the Overview metrics table also differs. The return, alpha, fee, risk, IR, and tracking-error columns match. The risk-free column does not, and Sharpe moves with it.

| Window | Developer RF / Sharpe | v2 sandbox RF / Sharpe |
|---|---|---|
| ITD | 1.8% / 0.69 | 12.9% / (0.11) |
| Last 3 years | 4.6% / 0.13 | 19.7% / (0.64) |
| KS inception | 3.9% / 0.03 | 13.4% / (0.43) |

Both environments name the same risk-free series in config (`SBMMTB3 Index.USD`). The series values coming back are different. A 12.9% ITD T-bill rate is hard to reconcile with a 20-year bill history; the developer figure (1.8%) is the plausible one. This needs a data check, not a screen check. Projected net return also differs (developer 11.5%, sandbox 16.7%) because the projection uses the team rating.

### 2.4 Settings — saved index picks

Opened from the user menu. Three required dropdowns, 253 options each. Cancelled. Nothing applied.

| Field | Developer | v2 sandbox |
|---|---|---|
| Cash Index | FTSE 3 Month T-Bill Index | FTSE 3 Month T-Bill Index |
| Risk Free Rate | FTSE 3 Month T-Bill Index | Russell 1000 TR Quality Index |
| Equity Beta Benchmark | MSCI Europe Growth Net TR Index (EUR) | MSCI World Value Net TR Index (USD) |

The sandbox picks are the ones recorded on 7 Dec for both v1 and v2. The developer account on `api.workbench.conceptia.com` has different saved picks. The control itself is the same.

### 2.5 Cash Forecast — which scenario is selected

The dollar block is identical on all three, including derivative notional $60,906,055, fixed income $759,627,435, total cash $360,956,057, endowment cash $284,011,281, illiquid $5,730,070,925, total endowment NAV $14,241,477,793, policy illiquid 37.03%, beta 0.742.

Both v2s are Cash Forecast Model v2.7, last run 8 Dec 2026, with Dashboard, Historical Flows, Details, and Forecast Parameters.

v1 and the v2 sandbox open with scenario **Bi Haka C3** and two flows on screen (Bihaka 1a, Bihaka 1b). The developer build opens on **Select a scenario…**, with Add Flow and Save Flows disabled. The scenario list on the developer build was not opened, so this pass does not say the scenario is missing, only that it is not the one already selected. No flow was added, calculated, or saved.

### 2.6 Public list — group order

Collapsed Returns view, same numbers:

| Group | NAV | % FAD | Beta |
|---|---|---|---|
| Absolute Return | 3,846,377,811 | 27.4% | 0.306 |
| Public Equities | 3,964,247,776 | 28.2% | 0.865 |

Developer shows Absolute Return first, then Public Equities. That is v1's order. The sandbox shows Public Equities first. No sort arrow is set on either header. Values match.

## 3. Where both v2s differ from v1 in the same way

These are not specific to the developer build. They are recorded so a later pass does not treat them as new.

- **Headline strip on fund lists.** v1 re-scopes the strip: Public Fund shows equity beta 0.590 and NAV 7.81 billion; Private Fund shows equity beta 1.192 and NAV 5.13 billion. Neither v2 list shows that strip. The dashboard strip on both v2s stays at the total-endowment figures (NAV $14.06B, equity beta 74.2% / 0.742, risk 13.9%, illiquid 36.5%, unfunded $1.36B). Cash Balance is on the v2 dashboard only.
- **Fixed Income beta and negative NAV.** v1 uses parentheses: beta `(0.07)`, FX futures `(24,111,315)`. Both v2s use a leading minus: `-0.07`, `-24,111,315`.
- **Unfunded headline.** v1 says `1.4 Billion`. Both v2s say `$1.36B`. The Solovis report code on the link is the same (`CFF2FC6A-88BC-4904-A4FB-E8E5B814C5AD`), as are Liquidity, Return (Public), and Return (Private).
- **Private subgroup order.** Under Private Equity, v1 lists Venture Capital, Buyout, Distressed, Hawaii. Both v2s list Buyout, Venture Capital, Hawaii, Distressed. The four NAV / commitment / unfunded triples match v1 exactly.
- **Primary Responsible in Fund Setup.** Both v2s offer three names (David Ames, Lu (Kathy) Zheng, Jeff Heidsieck). The pipeline list itself shows a wider set of names. v1's control on the fund page is a search box, not this short list.
- **Pipeline "Show More Funds".** Both v2s collapse Pre-One Pager after a first page (76 more) and Back Burner (229 more). v1 shows the Pre-One Pager rows in one list. This was already a product note, not a bug.
- **Returns view and the fund Overview tab.** Present on both v2s, not on v1. Ratings remains the v1 list. Demo badges remain on Performance Summary, Top Funds, and Bottom Funds.
- **Model Detail** is still a tab on Equity Beta in both v2s.

## 4. What matches, by area

### Shell and dashboard

Developer `/dashboard` shows the same six cards as the sandbox: NAV $14.06B (private $5.13B, public $7.81B), cash $361.0M, risk 13.9%, equity beta 74.2% (private 1.19, public 0.59), illiquid 36.5%, unfunded $1.36B. v1's five figures for the same morning are equity beta 0.742, risk 13.9%, illiquid 36.5%, NAV 14.06 billion, unfunded 1.4 billion, dated December 08, 2026 16:01 HST.

Asset Overview, 11 columns, same seven asset rows and three policy rows. Financial Assets NAV 14,058,909,045. Fixed Income NAV 759,627,435. The only cell that is not identical to v1 is the sign format on Fixed Income beta.

Search, Owned by KS, Upload, Fund Setup, and Settings are in the top bar. Owned by KS was not toggled on this pass. Upload was not opened.

### Pipeline

Overview columns: Fund Name, Manager Name, Asset Class, Sub Assetclass 1, Geography, Responsible. Export Excel File is present. No `[object Object]`. First rows match v1, including Carronade Capital Offshore, LP / Jeff Heidsieck and KAB Equity Fund / Keeston Sutherland. Groups: RFA (5), Memo (2), One Pager (9), Pre-One Pager (86), Back Burner (229).

### Public and Private lists

Both v2s: Returns and Ratings, Group by Asset Class, Show Funds Only, My Ratings, Expand All, Export. Private adds Group by Manager and Manager - Sub. Returns columns include Commitment and Unfunded. NAV is full dollars.

Private Equity on all three: NAV 4,532,549,445, commitment 5,029,648,240, unfunded 873,483,121. Real Assets: 595,150,522 / 1,776,550,837 / 366,544,238. Subgroups Buyout, Venture Capital, Hawaii, and Distressed match v1's dollars.

Oasis with JPY Hedge is present on the developer build, the sandbox, and v1, at **467,393,125**. Children: Non-US DE FX Futures 24,111,315 (sign format differs) and Oasis Japan Strategic Fund Offshore Feeder Ltd 491,504,440. Non-US Developed Equity is 980,283,514 on all three. The 7 Dec gap (the group row missing from v2) is not present on either v2 today.

Sample fund betas match between the two v2s: ACK 0.702, 59 North 0.317, Altimeter 1.190, Encompass 0.000, RA Capital 1.170. ACK NAV today is 155,521,564.

Opening a public row in v1 uses the ↗ control and lands on `#/public-fund-details/<id>/solovis` (confirmed with Oasis Japan, id 586). The v2 deep link for 744 opens the fund page on both builds.

### Fund Setup dialog

Cancelled on both v2s.

Pipeline tab: status `1 - Pre-One Pager`, read-only. Required labels: Fund Manager, Primary Contact, Primary Contact Email, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class, Primary Responsible. Asset Class, L1, and L2 are present and read-only. Liquidity options: General, Tranche-Based, Drawdown.

Modeling, Public: Fund Type Public/Private. Asset Class, Level 1, and Level 2 are required and read-only. Modeling, Private: Fund List, `Fund Name 1 *`, Add Fund disabled until a name is entered, duplicate-name label present. Derived asset fields are absent on Private, as on v1.

v1 fund page for ACK opens on Fund Setup at stage `1 - Pre-One Pager`, with Save visible. Save was not clicked.

### Models

Equity Beta v3.1 on both v2s. Scenario Test as of **12/08/2026 16:01 HST** on the developer build, the sandbox, and v1. Prior day on both v2s is 12/07/2026 05:01 HST. Absolute Return beta 0.306 matches the public list. The 7-hour as-of gap from KS-1291 is not present.

Risk Model tabs on both v2s and on v1: Output, Parameters, History, Scenario Testing, plus Download Report.

## 5. Not observed

Left alone on purpose, same rule as the 7 Dec pass.

- Save, Apply, Run, Upload, Calculate Impact, Add Flow, and any stage move.
- Export file contents (the buttons are on the screens; the files were not downloaded).
- Owned by KS with a search such as Sequoia.
- Risk Model History filters, and a second pass of Parameters on the sandbox.
- Whether `Bi Haka C3` is in the developer scenario list, or only not selected.
- v1 Settings dialog today. The sandbox dialog matches the 7 Dec values, which were checked against v1 then.
- Empty conviction on an unrated fund (the 7 Dec PARTLY on KS-1298). Fund 744 opens on High in both v2s.
- Ratings Save, and duplicate-name refusal in Fund Setup.

## 6. Suggested next step

Do not file from this note. The UI of the developer build is in line with the sandbox. The follow-up is whether `api.workbench.conceptia.com` is supposed to serve the same pipeline movement, the same risk-model run, the same ACK team rating, the same risk-free history, and the same saved index settings as the sandbox. If it is, those five are data defects. If the developer API is a different dataset on purpose, the screen pass is clean.
