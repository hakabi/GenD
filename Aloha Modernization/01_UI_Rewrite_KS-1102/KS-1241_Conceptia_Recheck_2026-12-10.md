# KS-1241 recheck — Aloha v2 on Conceptia

**Date:** 10 December 2026, afternoon ICT  
**Site:** https://aloha-v2.conceptia.com  
**Signed in as:** Binh Ha  
**Build on Conceptia:** `main-L6EXH6LF.js` (the same build as the 9 December Conceptia check)  
**Sandbox follow-up:** https://aloha-v2.lab.gend.vn, build `main-NOV5Z5XA.js`, same afternoon. Only the four Conceptia gaps were rechecked there.  
**Epic:** [KS-1241](https://gendvn.atlassian.net/browse/KS-1241) Aloha v2 parity review — BA check against v1  
**Source of the expected result:** each bug’s Expected lines, plus the latest Jira comment  
**Nothing was filed or commented in Jira.**

This pass checks the live Conceptia site against the tickets. It does not reopen v1, and it does not repeat the 7 December sandbox sign-off. Where a ticket says “the same as v1”, this report says whether Conceptia shows the control and the value, and it says when v1 was not opened today.

## How to read the result

| Result | Meaning |
| --- | --- |
| Pass | The expected behaviour is on Conceptia today. |
| Not met | Conceptia does not do what the Expected lines say. |
| Partial | Part of the Expected lines was seen. The rest was not. |
| Not run | The check would change shared data (Save, Apply, Run, a new scenario, a rating). It was left alone. |
| Void | The product owner closed the ticket. It is not treated as a failure. |
| Story open | A parent story or an API story. Still To Do in Jira. |

Shared data was not changed. A correlation cell was typed to `0.61` only to see the mirror, then the page was reloaded without Save Params. Fund Setup was cancelled. Settings was cancelled. Filters that only change the list on screen were toggled and put back.

## What the site was showing

Dashboard date **Dec 09, 2026**. Pipeline deal flow is labelled **Dec 10, 2026**.

| Figure | Value |
| --- | --- |
| NAV | $14.06B (private $5.13B, public $7.81B) |
| Financial Assets row | 14,064,132,962 |
| Cash | $364.1M (endowment $278.6M, collateral $77.1M, in transit $8.4M) |
| Risk | 13.9% on the card; 13.87% on the model output |
| Equity beta | 74.3% / 0.743 |
| Illiquid | 36.5% |
| Unfunded | $1.36B |
| Risk model run | 2026-12-09 07:20 HST, user `system`, Regular |
| Cash forecast | v2.7, last run Dec 09, 2026 |
| Equity beta scenario | As of 12/09/2026 16:01 HST; prior day 12/08/2026 05:01 HST |

Pipeline today: Pre-One Pager 86, One Pager 9, Memo 2, RFA 5, Back Burner 229, Turned Down 273.

The 9 December epic comment says nine QA failures were reviewed. Two of those matter here. Top Funds and Bottom Funds are demo by design, and they are still badged **Demo only, no real data**, as is Performance Summary and Equity Beta Model Detail. The same comment says an unknown fund id should show **Fund not found**. Conceptia does not show that message. See KS-1304.

Jira comments dated 10 December say later pull requests are on the **lab sandbox** (`aloha-v2.lab.gend.vn`), not that they were promoted to Conceptia. This build name has not changed since 9 December, which fits what the three Not met tickets show.

## Bugs

### Fund Setup

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1243 FS-1 | A new fund shows stage Pre-One Pager | **Pass.** In the header Fund Setup dialog the stage is read-only `1 - Pre-One Pager`. Save was not pressed. |
| KS-1244 FS-2 | Asset class is derived from the lowest sub-asset class | **Pass.** Choosing Domestic Equity filled Asset Class `Public Equities`, L1 `Domestic Equity`, L2 `Domestic Equity`. Those three boxes are read-only. The dialog was cancelled. |
| KS-1246 FS-3 | Required fields are marked and enforced | **Pass for the marks.** Fund Manager, Primary Contact, Primary Contact Email, Fund Name, Fund Liquidity Type, Lowest Level Sub-Asset Class, and Primary Responsible are marked `*`. Save was not pressed, so the refusal message was not seen. |
| KS-1260 FS-4 | Stage can move for stages 0–3, with only the KS-893 moves enabled. RFA stays locked | **Pass.** `2026 Fund` (Pre-One Pager) has the stage enabled. Back Burner, Pre-One Pager, One Pager, and Turned Down can be chosen. Memo and RFA are greyed out. Carronade Capital Offshore, LP is RFA and the whole stage control is locked. No stage was saved. |
| KS-1261 FS-5 | The Dynamo badge shows that fund’s own status, or no badge if there is no status | **Partial.** Carronade and 2026 Fund show no `P-PORTFOLIO` badge. A fund that does have a Dynamo status was not opened, so the “shows its own status” half was not seen. |
| KS-1262 FS-6 | Private modeling has a Fund List, and duplicate names are refused | **Pass for the list.** Fund Type Private shows “Fund List - Fund Name cannot be the same”, Fund Name 1, and Add Fund. Duplicate-name refusal and Save were not run. |

**Observation, not scored as FS-4.** On ACK Asset Partners II, LP (`/funds/public/744?source=solovis`) the Fund Setup tab opens with Fund Name, stage, asset class, and responsible empty. The stage menu is enabled and lists 0 through RFA plus Turned Down, but nothing is selected. The pipeline funds above do load their saved setup. ACK is a Solovis fund, not the Pre-One Pager case FS-4 describes.

### Pipeline

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1272 PL-1 | Responsible is a person, not `[object Object]` | **Pass.** Examples: Jeff Heidsieck, Daniel Jenkins, David Ames, Keeston Sutherland, Andrew Stevenson. No `[object Object]`. |
| KS-1273 PL-2 | Export Excel File is offered | **Pass for the control.** Export Excel File is on Overview. The file was not downloaded again today. The 9 December download on this same build did contain the table. |
| KS-1309 | Every decline reason, with its count, under Pre-One Pager, One Pager, and Memo | **Not met.** Selectivity Metrics has one Decline row per stage and no reason names: New 176 / 89 / 58 and Decline 65 / 15 / 2. There is no control to open the reasons. The sandbox has the same shape. See the sandbox section. |

### Public and Private lists

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1274 PF-1 | A row opens the fund page | **Pass.** ACK opens `/funds/public/744?source=solovis`. Francisco Partners Agility II opens `/managers/Francisco%20Partners/funds/309?source=solovis`. |
| KS-1275 PF-2 | Commitment and Unfunded, in full dollars | **Pass.** Private Equity 4,539,825,111 commitment 5,029,389,076 unfunded 873,003,520. A fund row, Francisco Partners Agility II, is 15,232,578 / 15,000,000 / 2,460,000. |
| KS-1276 PF-3 | Headline strip on the fund lists | **Void.** Product owner, 4 December: the strip stays on At a Glance only. The lists do not show that strip. |
| KS-1277 PF-4 | Group by Asset Class and Show Funds Only | **Pass.** Both controls are on Public Funds. |
| KS-1278 PF-5 | Group by Asset Class, Group by Manager, Manager - Sub | **Pass.** All three are on Private Funds. |
| KS-1279 PF-6 | Export on both lists | **Pass for the control.** Export Excel File is on both. The file was not downloaded again today. |
| KS-1280 PF-7 | NAV in full dollars | **Pass.** ACK is 155,030,443, not a rounded $M figure. Group rows are full dollars too. |
| KS-1292 PF-8 | Public fund beta from the equity beta model; group beta from the overview source; private fund beta blank | **Pass.** ACK beta 0.702. Group rows: Absolute Return 0.306, Public Equities 0.865, Private Equity 1.179, Real Assets 0.920. On Francisco Partners Agility II the Beta cell is empty. |
| KS-1313 PF-9 | Oasis with JPY Hedge group, NAV equal to its members, and in the export | **Pass for the screen.** The group is inside the public list at 458,870,902, with Non-US DE FX Futures −24,111,315 and Oasis Japan Strategic Fund Offshore Feeder Ltd 482,982,217. Those two sum to the group. The 478,826,865 figure in the ticket is the 7 December sandbox snapshot, not today’s book. The export file was not downloaded again today. |

### Fund page

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1281 FD-1 | Location, Hard Lockup, High Watermark | **Pass.** ACK shows Strategy Equity Hedge, Location —, Hard Lockup —, High Watermark Y, fees 1.5% / 18%, inception 11/01/2005, KS inception 09/30/2021. The 7 December sign-off already recorded Location and Hard Lockup as blank in v1 as well. A fund with those two filled was not opened. |
| KS-1298 FD-2 | Conviction is High / Medium / Low, or empty | **Pass for the control.** ACK’s Conviction is a list: empty, High, Medium, Low. The saved value is High, shown as 10.0 “Counts as High”. Save was not pressed. Rating History is still labelled NOTE DEMO. |
| KS-1317 | With nothing saved, the private manager report uses United States and the first asset class, and the date is filled. Overview should ask only for a custom risk benchmark | **Not met on Conceptia.** Francisco Partners (`/managers/Francisco%20Partners/funds/309?source=solovis`) still says “Choose a Cambridge comparison and a custom risk benchmark in Model Parameters.” On Single Manager, Asset Class and Geography both start on a blank choice. Buyout and United States are in the lists and are not selected. Effective date is filled: 2026-09-30. No benchmark was added. **Met on the sandbox** for this same manager. See the sandbox section. |

### Risk Model

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1282 RM-1 | Five breakdowns, with v1’s columns and the same values | **Pass for the blocks.** Output shows Risk Allocation by Asset Class, Top Risk Contributors, Top Ten by Index, Top Ten by Region, and Top Ten Manager Contributors. Allocation is 83.4 / 1.5 / 0.3 / 0.0 / 3.1 / 1.7 / 1.4 / 8.6. Values were not compared with v1 today. |
| KS-1283 RM-2 | From, To, run mode, Only Owner, Clear, and more than five runs | **Pass.** From 2026-11-30, To 2026-12-10, run mode All / Regular / Scenario Testing, Only Owner, Clear. Columns include User, Run Mode, Run Time, and Open. Eight Regular runs by `system` are listed, from 11/30 through 12/09. A Scenario Testing run by another user is not in that list. |
| KS-1284 RM-3 | PE NAV method, with Original and Adjusted, saved and used by Run | **Pass for the control.** Parameters shows Original and Adjusted. The value is Original. Save Params and Run were not pressed. |
| KS-1285 RM-4 | As of Date and Benchmark As of Date filled on load | **Pass.** Both load as 2026-12-10. As of Date is required. The output on screen is still the 9 December run, which is the last saved run, not the parameter date. |
| KS-1301 RM-5 | Returns, correlations, and the other parameter blocks can be edited. The matrix mirrors. Save and Run use the edit | **Pass for editing.** Expected Return and Risk, the correlation matrix, and the section headings are on the page. Upper-triangle cells accept input. The diagonal and the lower triangle are disabled. Changing Equity to Credit from 0.6 to 0.61 and leaving the cell set Credit to Equity to 0.61. The page was reloaded and Save Params was not pressed. Cash Index has a search box (`risk-cash-search`) showing FTSE 3 Month T-Bill Index. Save, Run, and Load Default Params were not pressed. |
| KS-1302 RM-6 | Download Report, Save Report, and Run Model | **Partial.** Output has Download Report. It was not downloaded, and it was not compared with v1. Run Model and Save Report are not on the Output tab. The ticket allows Run Model to be removed if v1 has no such button. v1 was not opened, so that half is not closed. |
| KS-1307 RM-7 | The four Fund Management filters change the list, including in combination | **Partial.** The four controls are there: Fund Management, No Benchmark, Short Account, Change Funds, Manual Funds. Ticking No Benchmark took the list from 38 flow rows to 0, and unticking restored 38. The other three, and ticking more than one, were not tried. v1’s matching rules were not compared. |
| KS-1308 RM-8 | Add, clone, and remove a fund, and pick a benchmark | **Not confirmed.** With no scenario selected, those actions are not on the page. The scenarios offered are read-only: Kathleen 5.26.2026 (Kathleen Bui), Hypotheticals (Euan Beer), and Jerry test (Jerry Luo). After Jerry test is selected there is still no Add flow, Clone, or Remove. The 4 December comment says those actions appear on a scenario you own, and that keeping them after a reload waits on KS-1311. A new scenario was not created. |

### Shell and Total Endowment

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1286 SH-1 | Asset Overview table, policy rows, Add Filter, and export | **Pass for the table.** Columns match the ticket. Seven asset-class rows and three policy rows are there (Total FAD Policy Index, 70% MSCI ACWI IMI / 30% Barclays Global Agg, CPI-U + 5%). Export Excel File is offered and was not downloaded again today. Add Filter was not on this table. The 7 December sign-off already left Add Filter out because v1’s control did nothing on the lab. |
| KS-1287 SH-2 | Owned by KS limits search | **Pass.** Sequoia: 115 results, then 33 with Owned by KS ticked, then 115 again after it was cleared. The box was left unticked and the search was cleared. |
| KS-1288 SH-3 | Liquidity, Return (Public), Return (Private) | **Pass for the links.** All three open in a new tab. Report codes: Liquidity `1E1AF2CD-FF26-42AE-95CA-93F6EC37964C`, Return Public `9C2E7345-7CD0-4D60-9AFC-A2641ECAC239`, Return Private `CC44C494-16C5-4652-AE54-CD950FDF4016`. Solovis itself was not signed into. |
| KS-1289 SH-4 | Three required dropdowns, current choice shown. Apply saves | **Pass for the dropdowns.** Each has 253 options and is required. Current choice: Cash Index FTSE 3 Month T-Bill Index (`SBMMTB3 Index.USD`), Risk Free Rate the same index, Equity Beta Benchmark MSCI Europe Growth Net TR Index (EUR) (`MSGEUNTR Index.EUR`). The dialog was cancelled. Apply was not pressed. The 7 December sandbox note had different saved names. That is the saved setting on each environment, not a missing dropdown. |
| KS-1290 SH-5 | Unfunded card opens the Solovis report | **Pass for the link.** The card uses report code `CFF2FC6A-88BC-4904-A4FB-E8E5B814C5AD` and `target=_blank`. The report was not opened. |
| KS-1303 | Saved settings actually change the pages that use them | **Not run.** Apply was not pressed. The current values above are what the dialog loads. |
| KS-1304 | A failed request shows a message, names the action, and can be closed. Pages that already have their own message are not given a second one | **Not met on Conceptia for the unknown-fund case.** `/funds/public/99999999` opens a fund page whose name is `99999999`, with dashes for the facts and the line “Model results unavailable.” It does not say “Fund not found”. A manager address that the site cannot load (`/managers/Pamlico%20Capital`, and the Pamlico id with no fund) shows the text `400 - Unknown Error` in the manager info block. **Met on the sandbox** for the unknown-fund case. See the sandbox section. |
| KS-1305 | Old `#/…` bookmarks | **Void.** Product owner, 4 December: old v1 bookmarks are not kept. Not treated as a failure, and not retested. |
| KS-1316 | A public fund row in Asset Overview opens `/funds/public/:id?source=solovis`. A private fund row opens the manager fund page. Cash and group rows stay plain | **Not met on Conceptia.** Biotechnology Value Fund, L.P. (`overview-row-148`) is plain text. The cursor is not a pointer, there is no link, and clicking it stays on the dashboard. Group rows and the cash group stay plain, which is what the ticket wants for those rows. **Met on the sandbox.** See the sandbox section. |

### Cash Forecast and Equity Beta

| Key | Expected, in short | Result on Conceptia |
| --- | --- | --- |
| KS-1291 MD-1 | Equity beta as-of matches v1, including the other stamps | **Not compared with v1.** Conceptia Scenario Test says **As of 12/09/2026 16:01 HST**. Prior Day Comparison says **12/08/2026 05:01 HST**. On 9 December this same screen showed 04:01 HST for the 9 December stamp, so the stamp on Conceptia has moved. v1 was not opened, so the original “7 hours earlier” gap was not remeasured. |
| KS-1306 | Download Excel works, with v1’s layout and the v2 file name | **Pass for the download.** The button is enabled (`data-testid=cash-forecast-model-download`). It saved `Cash Forecast Report_2026-12-10-14-56-56_Report.xlsx` (51,070 bytes, three worksheets). The columns were not compared with v1. The name follows the dated v2 export pattern. It uses `Report` rather than `CurrentTable`. |

## Stories still open

These are not bugs. They stay To Do in Jira. The site notes below are context only.

| Key | Status | What the latest comment says | What Conceptia shows |
| --- | --- | --- | --- |
| KS-1241 | To Do | 9 December: PR #139 covers the search Escape key and “Fund not found”. Top and Bottom Funds stay demo. Risk correlation 1.5 and the cash-buffer signs match v1 unless the BA wants them stricter. | Unknown fund id does not say “Fund not found” (KS-1304). Top Funds, Bottom Funds, Performance Summary, and Equity Beta Model Detail are still **Demo only, no real data**. |
| KS-1242 | To Do | Fund Setup parity story. | The FS bugs above. Creating a fund was not done. |
| KS-1266 | To Do | Pipeline parity story. | PL-1 and PL-2 pass. KS-1309 does not. |
| KS-1267 | To Do | Fund list parity story. | The PF bugs above pass, except the void PF-3. |
| KS-1268 | To Do | Fund page parity story. | FD-1 and FD-2 pass on the controls. KS-1317 does not. |
| KS-1269 | To Do | Risk Model parity story. | RM-1 through RM-5 and the history filters pass on screen. RM-8 was not confirmed. |
| KS-1270 | To Do | Shell parity story. | SH-1 through SH-5 pass on screen. KS-1304 and KS-1316 do not. |
| KS-1271 | To Do | Cash Forecast and Equity Beta parity story. | Download Excel works. The as-of comparison with v1 was not made. Model Detail is still demo. |
| KS-1311 | To Do | Shared-scenario API to add, clone, and remove a fund. Latest comment, 8 December: backend and frontend pull requests are ready for review. Saving those edits waits on this API. | No scenario owned by this user was created, so the save warning was not on screen. |
| KS-1318 | To Do | Cash Forecast should fall back to today when dates cannot be read, as ks-webapp does. PR #143 is in review. Two other differences are waiting on a product call. | The model opened on the Dec 09 run. A missing-date fallback was not on screen. |

## Lab sandbox check of the four gaps

Checked 10 December 2026, after the Conceptia pass, on https://aloha-v2.lab.gend.vn. Signed in as Binh Ha. Build `main-NOV5Z5XA.js`. The dashboard is the same book as Conceptia: Dec 09, 2026, NAV $14.06B. Nothing was saved, and no benchmark was added.

| Key | Sandbox result |
| --- | --- |
| KS-1316 | **Met.** Asset Overview fund rows are links that open in a new tab. Biotechnology Value Fund, L.P. is `/funds/public/477?source=solovis`. YC II LP is `/managers/Y%20Combinator%20%28YC%29/funds/280?source=solovis`. The expanded table had 10 public fund links and 137 private fund links. Total Cash and the three policy rows have no link. |
| KS-1317 | **Met on the same manager Conceptia failed.** Francisco Partners overview says “Add a custom risk benchmark in Model Parameters to compare the funds.” It does not ask for a Cambridge comparison. Single Manager has Asset Class **Buyout** (5 options, no blank), Geography **United States** (64 options), and effective date **2026-09-30**. The report still does not run until a custom risk benchmark is added, which is the remaining step in the ticket. |
| KS-1304 | **Met for the unknown-fund case.** `/funds/public/99999999` titles the page “Fund not found” and the body says “This fund could not be found.” The same message appears for a real id with no source, `/funds/public/744`. The working ACK address still needs `?source=solovis`. The message is the page content. It is not a toast that names the failed action and can be closed, which is the wider wording in the ticket. |
| KS-1309 | **Not met.** Selectivity Metrics is the same shape as Conceptia: New 179 / 91 / 58 and Decline 65 / 15 / 2. No decline reason names, and nothing to expand. The New counts differ from Conceptia by a few funds. The Decline counts are the same. |

KS-1316, KS-1317, and the “Fund not found” message are on the sandbox build and not on Conceptia’s `main-L6EXH6LF.js`. KS-1309 is open on both.

## What was deliberately not done

These change shared data, or they need v1 or Solovis open beside Conceptia.

1. Save Params, Load Default Params, and Run on the Risk Model.
2. Settings Apply, including the KS-1303 check that a saved setting changes the pages that use it.
3. Saving a rating, a stage move, or a new fund.
4. Creating a scenario in order to see Add, Clone, and Remove (KS-1308).
5. Opening v1 beside Conceptia for KS-1291 and for the “same values as v1” lines.
6. Signing into Solovis to read the four report links.

## Bottom line

On the Conceptia build, the Fund Setup dialog, the pipeline names and export, the public and private lists, the fund header, the conviction list, the risk output, the risk history, the editable risk parameters, search, the Solovis links, and Cash Forecast Download Excel match the tickets that were signed off on the sandbox in early December.

Four Development Complete bugs do not match their Expected lines on Conceptia. The sandbox check splits them:

- **KS-1316, KS-1317, and KS-1304** are met on the lab sandbox (`main-NOV5Z5XA.js`) and not on Conceptia (`main-L6EXH6LF.js`). Conceptia has not picked up those fixes.
- **KS-1309** is not met on either site. Selectivity Metrics still shows one Decline total per stage.
