# Aloha v2 Conceptia — main-feature test

**Observed:** 9 Dec 2026, about 21:00–21:24 ICT  
**Account on screen:** Binh Ha  
**Result:** The daily jobs work. A signed-in user can read the endowment, find a fund, open Pipeline, and open the three models. Three areas are still marked demo. No data was saved, applied, run, or uploaded.

Nothing in this note is filed to Jira.

## Environment

| | |
|---|---|
| App | [https://aloha-v2.conceptia.com](https://aloha-v2.conceptia.com) |
| API called by the app | `https://api.workbench.conceptia.com` |
| Bundle | `main-L6EXH6LF.js` |
| Signed in | Yes. The top bar shows **Binh Ha**. The email is not printed on the shell |
| Theme at the start | Dark. It was switched to light, reloaded, and the light theme was still on. It was then put back to dark |
| Dashboard date | Total Endowment · Dec 09, 2026 |

**How to read a result**

- **Pass** — a signed-in user can finish the job, and the screen shows endowment data.
- **Fail** — the control is there, but the job breaks.
- **Not implemented** — the entry is missing, or the screen says demo / no real data.
- **Not run** — the step would change shared data, and it was not approved for this pass.
- **Needs your answer** — the screen did something that can be read two ways. It is not marked pass or fail.

## 1. Result in one page

| Feature | Result |
|---|---|
| Sign-in and shell | **Pass** |
| At a Glance | **Pass** |
| Public Funds and Private Funds | **Pass** |
| Fund page, read | **Pass**, with two items that need your answer |
| Pipeline | **Pass** |
| Risk Model, Cash Forecast, Equity Beta, read | **Pass** |
| Search and Owned by KS | **Pass** |
| Fund Setup dialog, up to Save | **Pass**. Save was not clicked |
| Settings, view | **Pass**. Apply was not clicked |
| Upload dialog, before a file | **Pass**. No file was sent |
| Excel export | **Pass** |
| Performance Summary, Top Funds, Bottom Funds | **Not implemented** (demo badge) |
| Equity Beta Model Detail | **Not implemented** (demo badge). The tab is still there |
| Finpilot on ACK | **Not implemented** for this fund |
| Risk Model Scenario Testing Delete | **Not implemented** |
| Writes W1–W7 | **Not run** |

## 2. P0 — what a user needs every day

### 2.1 Sign-in and shell — Pass

Microsoft sign-in was already active. The sidebar reaches At a Glance, Risk, Allocation, Cash Forecast, Summary, Top Funds, Bottom Funds, Risk Model, Cash Forecast Model, Equity Beta Model, Scenarios, Public Funds, Private Funds, and Pipeline.

The top bar has Search, Owned by KS, the user, Upload, Fund Setup, and Settings. The footer shows IMG Team · Endowment Portal and the theme switch.

The theme switch changes the page. After a reload, light mode was still on (`Light Mode ON`, page background `#eef2f7`). Dark mode was restored before the rest of the test.

### 2.2 At a Glance — Pass

Route: `/dashboard`. Six cards, each with a figure and a source line.

| Card | Figure | Source line |
|---|---|---|
| NAV | **$14.09B** | Private $5.15B · Public $7.82B · Aloha · Solovis |
| Cash Balance | **$364.4M** | Endowment $285.5M · Collateral and Offset $70.2M · In transit $8.7M · Aloha · Cash Forecast · Dec 09, 2026 |
| Risk % | **13.9%** | Aloha · Risk Model |
| Equity Beta | **74.2%** (0.742) | Private 1.19 · Public 0.59 · Aloha |
| Illiquid Assets | **36.6%** | Aloha · Solovis |
| Unfunded Commitment | **$1.36B** | Aloha · Solovis |

The Equity Beta card does not print a date on its source line. The other cards do, or they name the system.

**Asset Overview** is on the same page. Financial Assets NAV is **14,087,886,494**. The table has the asset rows and three policy rows, plus Export Excel File. Fixed Income beta is **-0.07**.

**Links under the unfunded card.** Each one is a real Solovis link and opens in a new tab. They were not followed through the Solovis sign-in.

| Link | Report code |
|---|---|
| Unfunded Commitment | `CFF2FC6A-88BC-4904-A4FB-E8E5B814C5AD` |
| Liquidity Report | `1E1AF2CD-FF26-42AE-95CA-93F6EC37964C` |
| Return (Public) | `9C2E7345-7CD0-4D60-9AFC-A2641ECAC239` |
| Return (Private) | `CC44C494-16C5-4652-AE54-CD950FDF4016` |

**Risk Overview** on the dashboard matches the Risk Model: total risk **13.86%**, expected real return **6.96%**, beta share of risk **88.40%**, as of Dec 08, 2026.

**Allocation** shows 491 funds and total NAV $14.09B.

**Cash block on the dashboard** (source Aloha · IMG Cash Forecast, Dec 09, 2026): derivative notional $51,168,540, fixed income $758,698,390, total cash $364,351,963, illiquid $5,730,070,925, total endowment NAV **$14,241,477,793**, policy illiquid **37.03%**, beta 0.742.

The Cash Forecast Model page, opened later in the same session, shows the same cash pieces and the same illiquid dollars, but total endowment NAV **$14,234,785,839** and policy illiquid **37.05%**. That gap is in the "Needs your answer" list. It is not a missing screen.

### 2.3 Find a fund — Pass

**Public Funds** (`/funds/public`)

- Returns and Ratings both render. Ratings columns include Edge, Org, TR, Total Rating, Conv, and the alpha columns.
- Group by Asset Class and Show Funds Only both work. Expand All and Collapse All work.
- Show Funds Only listed **75** funds, sorted by name.
- A row opens the fund in a new tab. ACK Asset Partners II, LP opened `/funds/public/744?source=solovis`.
- Sample on the Returns view, Absolute Return then Public Equities: NAV **3,848,020,533** (beta 0.306) and **3,967,117,772** (beta 0.864).
- Oasis with JPY Hedge is present at **467,515,390**, with Non-US DE FX Futures **-24,111,315** and Oasis Japan Strategic Fund Offshore Feeder Ltd.
- ACK on the flat list: NAV **155,232,687**, beta **0.702**, Edge 7.5, Org 7.0, Track 8.0, total 7.5, conviction 10.0.

**Private Funds** (`/funds/private`)

- Returns view includes **Commitment** and **Unfunded**.
- Private Equity: NAV **4,555,042,704**, commitment **5,029,648,240**, unfunded **873,483,121**.
- Real Assets: NAV **594,655,131**, commitment **1,776,550,837**, unfunded **366,544,238**.
- Group by Asset Class expands to subgroups (Buyout and Growth Equity first under Private Equity) and to funds (**542** fund rows when fully expanded).
- Group by Manager expands a manager into its funds (5AM Ventures shows Fund IV and Fund V).
- Manager - Sub adds a level under the manager. Accel Management splits into Accel (India) and Accel (US & Europe), then the funds.
- Collapse All returns the list to group rows only.
- Clicking Hillhouse Fund V Feeder LP does open a page, in a new tab. The page is the **manager** workspace, not a single-fund header. See "Needs your answer".

### 2.4 Fund page, read — Pass, with two open points

**ACK Asset Partners II, LP** (`/funds/public/744?source=solovis`), as of 11/30/26, overall **7.5**, Solovis.

Header facts: Equity Hedge, location blank, hard lockup blank, high watermark Y, management fee 1.5%, performance fee 18%, inception 11/01/2005, KS inception 09/30/2021.

| Tab | What a user gets |
|---|---|
| Overview | Net return ITD **11.4%**. Growth of $1 is **$9.76** against a benchmark of **$3.65**. Checklist 0/61. Peer rank **#2 of 7**. Autoscore 7.22 / 5.48 / 5.00. Projected net return **11.5%**. ITD risk-free rate **1.8%**, Sharpe **0.69** |
| SM Public Model | Real output. Last run **12/09/26 21:03**. Export to Excel is on the tab. Model Output and Model Parameters are both there. This pass did not change parameters |
| Peer Analysis | Opens. No peers selected (0/20). Equity hedge names are offered (59 North, Deep Track, Encompass, RIEF). Save was not clicked |
| Rating | Edge, Org, and Track are 0–10 sliders at **7.5 / 7.0 / 8.0**. Conviction is a list: empty, High, Medium, Low. The value is **High**, shown as 10.0. The page says this user has not reviewed the fund. Save was not clicked |
| Checklist | 0/61, four groups (Edge 15, Organization 24, Track Record 13, Other Issues 9). Choices are on the questions. Save is disabled until an answer changes. Nothing was answered |
| Finpilot | The tab opens and says **Finpilot link is not available.** Recorded as not implemented for this fund |
| Fund Setup | The tab opens. The fields are blank, including Fund Name and pipeline status. See "Needs your answer" |

**Rating history is demo data.** The history table has a column **NOTE DEMO**. The rows are labelled K. Wong DEMO and IMG Committee DEMO. The team-history block says Strategy median DEMO. The live scores above that table are not demo.

Opening the fund and moving across tabs did not save a rating.

### 2.5 Pipeline — Pass

Route: `/pipeline`. Deal flow date Dec 09, 2026.

Stage cards: RFA **5**, Memo **2**, One Pager **9**, Pre-One Pager **86**.

**Overview.** Columns are Fund Name, Manager Name, Asset Class, Sub Assetclass 1, Geography, Responsible. Responsible shows a person's name. The first RFA row is Carronade Capital Offshore, LP / Jeff Heidsieck. There is no `[object Object]`. Blank geography is an em dash. Pre-One Pager stops at **Show More Funds (76 more)**. Back Burner stops at **Show More Funds (229 more)**.

Clicking Carronade opens the fund in a new tab: `/funds/public/176328192?source=pipeline`. The page title is the fund name.

**Dashboard.** Date range 2025-12-09 to 2026-12-09.

| | Today |
|---|---|
| Pre-One Pager | 86 |
| One Pager | 9 |
| Memo | 2 |
| RFA | 5 |
| Back Burner | 229 |
| Turned Down | 273 |

Movement cells that were called out this morning are unchanged: Pre-One Pager → One Pager **87**, One Pager → Pre-One Pager **25**, New → Pre-One Pager **169**. Selectivity "New" is **177 / 89 / 58**. Decline is **65 / 15 / 2**.

### 2.6 Models, read path — Pass

No Run, Calculate, Add Flow, or Save was used.

**Risk Model** (`/models/risk-model`), v4.2, last run Dec 08, 2026.

- Output opens on total risk **13.86%** and expected real return **6.96%**, as of **2026-12-08 07:20 HST**.
- The output also has Risk Allocation by Asset Class, Top Risk Contributors, Top Ten by Index, and Top Ten by Region. Download Report is on the tab.
- Parameters: As of Date and Benchmark As of Date are both **2026-12-09**. Cash Index is **FTSE 3 Month T-Bill Index**. PE NAV Estimation Methodology is present and set to **Original** (the other choice is Adjusted). Save Params and Run are on the tab. Neither was clicked.
- History: From **2026-11-29**, To **2026-12-09**, Run mode (All / Regular / Scenario Testing), Only Owner, and Clear. Columns are As of Date, User, Run Mode, Run Time, Total Risk, Exp. Real Ret., Link. Seven regular runs are listed in that window, all user **system**, all at **07:20 HST**. The latest is 2026-12-08, total risk 13.86%.
- Scenario Testing opens on as-of choices and a shared-scenario picker ("Select a scenario…", New scenario, Save as…). Reset to default, Save, Run, Reset Flows, and Calculate Scenario are on the tab. None was clicked. There is **no Delete** control.

**Cash Forecast Model** (`/models/cash-forecast-model`), v2.7, last run Dec 09, 2026.

- Dashboard shows the dollar block in section 2.2, a 12-month chart, projected cash-flow rows by month, and hypothetical flows.
- No scenario is selected. The list contains two scenarios, both marked read-only:
  - **Hypotheticals** — Euan Beer, 1 flow, Aug 26
  - **Jerry test** — Jerry Luo, 1 flow, Jul 17
- **Bi Haka C3 is not in the list.** Add Flow and Save Flows stay disabled until a scenario is chosen. Calculate Impact is enabled. Nothing was added or saved.
- Historical Flows has Start Date and End Date, and two charts (net cash flows, and capital calls and distributions). Private Equity and Real Assets tables are on the page.
- Details has asset class, trade type, transaction category, and a settlement-date range. **79** transactions, total amount **-$554,405,560**, net beta impact **-$34,855,604**. The upcoming-transaction table has the ten columns (investment through beta impact). Export CSV is present. Filters were not applied.
- Forecast Parameters opens as a dialog: illiquid pacing (last 3 months, last 12 months, manual), minimum buffer, minimum notional buffer. Apply, Apply with Hypothetical Flows, and Close. It was closed. Nothing was applied.

**Equity Beta Model** (`/models/equity-beta-model`), v3.1.

- Scenario Test is the default tab. As of **12/09/2026 04:01 HST**.
- The asset table includes Non-US Developed Equity, Real Assets, Private Equity, and Total Cash. Total Cash is expanded into the cash lines. Scenario flows are zero. Absolute Return beta **0.306** matches the public list.
- Prior Day Comparison is as of **12/08/2026 05:01 HST** and includes Non-US Developed Equity.
- Reset Flows and Add/Edit Funds are present. Neither was clicked. The scenario picker was not changed.
- **Model Detail is still a tab.** It is badged **Demo only, no real data.** See section 4.

## 3. P1 — used often

### 3.1 Search and Owned by KS — Pass

Search for **Sequoia** from the top bar returned a dropdown of **115** names (HongShan names that used to be Sequoia, and Sequoia Capital funds).

Owned by KS, with the same search, narrowed that list to **33** names, starting with Sequoia Capital funds. Clearing Owned by KS restored **115**. The search box was then cleared. The checkbox was left off.

### 3.2 Fund Setup dialog — Pass up to Save

Opened from the top bar. Cancelled. Nothing was saved.

**Pipeline tab**

- Status is **1 - Pre-One Pager**, and the field is read-only.
- Required labels: Fund Manager, Primary Contact, Primary Contact Email, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class, Primary Responsible.
- Choosing Domestic Equity filled the read-only derived fields: Asset Class **Public Equities**, L1 **Domestic Equity**, L2 **Domestic Equity**.
- Liquidity choices: General, Tranche-Based, Drawdown.
- Primary Responsible offers David Ames, Lu (Kathy) Zheng, and Jeff Heidsieck.

**Modeling tab**

- Public: Fund Manager, Fund Name, Lowest Level Sub-Asset Class, and the three asset-class fields are required. The asset-class fields are the derived ones.
- Private: Fund List is present. The label says **Fund Name cannot be the same**. Fund Name 1 is required. Add Fund stays disabled until a name is typed, then it enables. Derived asset-class fields are not on the Private form.
- Two rows were given the same unsaved name (`ZZ BA TEST duplicate`). The standing label is the only warning. No field turned into an error, and Save stayed enabled. Save was not clicked, so this pass does not say whether a save would reject the duplicate.

### 3.3 Settings — Pass as a view

Opened from the user menu → Settings. Cancelled. Nothing was applied.

Three required dropdowns, **253** options each.

| Field | Value on screen |
|---|---|
| Cash Index | FTSE 3 Month T-Bill Index |
| Risk Free Rate | FTSE 3 Month T-Bill Index |
| Equity Beta Benchmark | MSCI Europe Growth Net TR Index (EUR) |

### 3.4 Upload — Pass as a dialog

Opened and cancelled. No file was chosen, so the choices that appear only after a file (Replace / Merge, current vs all data, Sync with Dynamo) were **not on screen**.

File types offered before a file is chosen:

- INDEX - XLSX
- Cambridge Benchmarks - XLSX
- Solovis Ratings - XLSX
- PipeLine Setup - XLSX

### 3.5 Export — Pass

Each list has Export Excel File and a menu: **Current Data** and **All Data On Table**. The files below were opened. They are Excel files and they contain the names from the screen.

| Export | File | What is inside |
|---|---|---|
| Pipeline, Current Data | `Pipeline_2026-12-09-21-23-01_CurrentTable.xlsx` (4,581 bytes, 95 text cells) | Carronade, KAB Equity, Jeff Heidsieck, Spectrum, Pre-One Pager. This is the rows on screen, not the rows behind Show More |
| Pipeline, All Data On Table | `Pipeline_2026-12-09-21-23-26_AllTable.xlsx` (16,394 bytes, 632 text cells) | The full table, including the rows behind Show More |
| Public, Current Data | `Public Funds_2026-12-09-21-23-55_CurrentTable.xlsx` | The two collapsed groups (Absolute Return is in the file). ACK is not, because the groups were collapsed |
| Public, All Data On Table | `Public Funds_2026-12-09-21-23-56_AllTable.xlsx` (485 text cells) | ACK Asset Partners II and Oasis are in the file |
| Private, All Data On Table | `Private Funds_2026-12-09-21-24-13_AllTable.xlsx` (38,365 bytes, 1,953 text cells) | Hillhouse, Commitment, and Unfunded are in the file |

The files are in the Downloads folder from this session. They are test output, not part of the repo.

## 4. Not implemented

These are recorded here and not treated as defects to file.

| Screen | What the user sees | What a user would have expected |
|---|---|---|
| Performance Summary | The chart and the high/low cards render, and the section says **Demo only, no real data** | A finished performance view the user can trust |
| Top Funds | Ten rows render under **Demo only, no real data** | A live ranking |
| Bottom Funds | Rows render under **Demo only, no real data** | A live watch list |
| Equity Beta → Model Detail | The tab is still in the model. It says **Demo only, no real data**. The weights on that table (for example Private Equity 48%) are not the live allocation | Either a live model detail, or no tab, if the decision still stands to remove it |
| ACK → Finpilot | **Finpilot link is not available.** | A link that opens Finpilot for the fund |
| ACK → Rating history | The current scores are live. The history rows and the team-median block are marked **DEMO** | History of real reviews |
| Risk Model → Scenario Testing | Save, Run, and Reset are present. **Delete is not** | A way to delete a scenario, if that control is still in scope |

## 5. Writes

These change data on `api.workbench.conceptia.com` for everyone on that API. None was approved for this pass. None was done.

| Gate | What it would change | This pass |
|---|---|---|
| W1 Fund Setup Save | Create `ZZ BA TEST 20261209 1` on Pipeline | **Not run.** The dialog was filled only far enough to see the fields, then cancelled |
| W2 Settings Apply | Change one index, then put the original value back | **Not run.** Values were read and the dialog was cancelled |
| W3 Upload | Send a file, with Replace or Merge, and possibly Sync with Dynamo | **Not run.** Default for this test is not to upload. No file was named |
| W4 Rating Save | Save Edge / Org / Track / Conviction. Not allowed on ACK | **Not run.** ACK was only opened. No test fund exists yet, because W1 was not run |
| W5 Risk Model Run | A new run, visible to other users. As of date on Parameters is 2026-12-09 | **Not run** |
| W6 Equity Beta Calculate or Add/Edit funds | Recalculate the scenario, or add a fund into it | **Not run** |
| W7 Cash Forecast Add Flow or Save Flows | Add Flow is disabled until a scenario is chosen. The only scenarios in the list are Hypotheticals and Jerry test, both read-only | **Not run.** Bi Haka C3 is not available to select |

## 6. Needs your answer

These are not marked pass or fail.

1. **ACK Fund Setup tab.** On the fund page, Fund Setup opens with empty fields (fund name, stage, asset class, responsible). The top-bar dialog for a *new* fund is filled correctly and was cancelled. Should an existing Solovis fund show its saved setup on this tab?
2. **Private row click.** Hillhouse Fund V opens the manager page for HHLR Advisors (`/managers/.../funds/396`). The header is the manager (5 funds, KS NAV $94.3M, as of 09/30/26). Fund V is not named. Several blocks say there is no deal, fund, or cash-flow data. Is the manager workspace the intended fund screen for private funds?
3. **Two endowment NAV figures in one session.** The dashboard cash block says total endowment NAV **$14,241,477,793** (policy illiquid 37.03%). The Cash Forecast Model page says **$14,234,785,839** (37.05%). The cash and illiquid components match. Which figure should a user trust?
4. **Duplicate fund names.** The Private modeling list says names cannot match. Typing the same name twice did not mark the fields, and Save stayed enabled. Save was not clicked. Should the dialog block Save before anything is sent?
5. **Upload after a file is chosen.** Replace / Merge and Sync with Dynamo were not on the dialog, because no file was chosen. Say if a named test file should be used later. This pass will not upload unless you name the file and the option.
6. **Peer Analysis benchmark on ACK.** The benchmark name shows **S&P 500 Index**. The benchmark id next to it is **MSGEUNTR Index.EUR**. Those two do not describe the same index. Worth a look before anyone saves that screen.
7. **Data questions carried from this morning, still visible.** They are not new UI gaps.
   - Risk Model as-of is still **2026-12-08 07:20 HST**, and History shows that run as user `system`.
   - ACK team rating is still **7.5 / 7.0 / 8.0**.
   - ACK ITD risk-free rate on this API is **1.8%** (Sharpe 0.69).
   - Saved index settings are still Cash and Risk Free = FTSE 3 Month T-Bill, Equity Beta Benchmark = MSCI Europe Growth Net TR (EUR).
   - Pipeline movement is still the developer-API set (87 / 25 / 169 and selectivity 177 / 89 / 58).
   - Cash Forecast does not list **Bi Haka C3**. The morning note could not say whether it was missing or only not selected. It is missing from the list.

## 7. Out of scope, and left as found

- No Jira change.
- The lab sandbox and v1 were not re-tested.
- Production `aloha.conceptia.com` was not opened.
- The Scenarios page in the sidebar was not opened as its own screen. The shared list was read from Cash Forecast.
- Solovis report links were checked as links, not signed into.
- Dark mode was restored after the theme check.
- Owned by KS was left unchecked. Search was cleared. Every dialog that was opened was cancelled.
