# Aloha v2 — section parity (after Fund Setup) · ticket drafts

**Status:** All filed 2026-11-30, assigned to Bình Hà Khoa · **Date:** 2026-11-30 · **Pack:** `aloha-ui-rewrite` · **Epic:** KS-1241 · **Source:** `Aloha Modernization/01_UI_Rewrite_KS-1102/V2_Parity_Rebaseline_2026-11-30.md`

## Decide before filing

1. **Don't file the Risk Scenario Testing Delete gap (re-baseline RM-e).** [KS-1207](https://gendvn.atlassian.net/browse/KS-1207) already builds Save, Reset to default and **Delete**, and is in Internal Testing. Re-check after it deploys. File a bug only if Delete is still missing then.
2. **Dropped two re-baseline rows as not bugs.** PL-c (`Show More Funds`) is what [KS-1171](https://gendvn.atlassian.net/browse/KS-1171) asked for. RM-f (Run on Output) is in KS-1112's scope, and Parameters still has Run. Both are now PO notes. The re-baseline's 23 bugs become **20**.
3. **PF-7 (rounded NAV) needs a PO ruling.** v1 shows full dollars, v2 shows `$151.6M`. If PO calls this a design choice, drop it.
4. **SH-1 has no owning dev ticket.** Nothing under KS-1102 covers the v1 Overview asset table. KS-1110 (Performance Summary) is VOID. PO needs to say where it belongs, or confirm it is out of scope.
5. **Sequence edit on KS-1241.** The epic's Sequence line reads `Fund Setup -> Pipeline -> Public / Private Funds -> Models (order to confirm)`. Proposed: `Fund Setup -> Pipeline -> Public / Private Funds -> Fund page -> Risk Model -> Shell and Total Endowment -> Cash Forecast and Equity Beta`.

## Drafts

| ID | Type | Summary | Sev | Relates to | Jira |
|---|---|---|---|---|---|
| PL | Story | PL — Pipeline parity, v2 vs v1 | — | KS-1171 · KS-1117 | **KS-1266** |
| PL-1 | Bug | PL-1 — Pipeline, Overview list: Responsible column shows `[object Object]` | High | KS-1171 | **KS-1272** |
| PL-2 | Bug | PL-2 — Pipeline, Overview list: no Export Excel File | Medium | KS-1171 | **KS-1273** |
| PF | Story | PF — Public and Private Funds lists parity, v2 vs v1 | — | KS-1115 · KS-1178 · KS-1226 | **KS-1267** |
| PF-1 | Bug | PF-1 — Public and Private Funds: clicking a fund row does nothing | High | KS-1115 · KS-1190 | **KS-1274** |
| PF-2 | Bug | PF-2 — Private Funds: Commitment and Unfunded columns missing | High | KS-1115 | **KS-1275** |
| PF-3 | Bug | PF-3 — Public and Private Funds: no headline figures | Medium (corrected, was High; see Correction below) | KS-1115 · KS-1106 | **KS-1276** |
| PF-4 | Bug | PF-4 — Public Funds: no Group by Asset Class / Show Funds Only | Medium | KS-1115 | **KS-1277** |
| PF-5 | Bug | PF-5 — Private Funds: no Group by Asset Class / Group by Manager / Manager - Sub | Medium | KS-1115 | **KS-1278** |
| PF-6 | Bug | PF-6 — Public and Private Funds: no Export Excel File | Medium | KS-1115 | **KS-1279** |
| PF-7 | Bug | PF-7 — Public and Private Funds: Est Daily NAV rounded to $M | Low | KS-1115 | **KS-1280** |
| FD | Story | FD — Fund page parity (all tabs except Fund Setup), v2 vs v1 | — | KS-1190 · KS-1155 · KS-1156 | **KS-1268** |
| FD-1 | Bug | FD-1 — Fund page header: Location, Hard Lockup and High Watermark missing | Medium | KS-1190 · KS-1156 | **KS-1281** |
| RM | Story | RM — Risk Model parity, v2 vs v1 | — | KS-1112 · KS-1207 · KS-1208 | **KS-1269** |
| RM-1 | Bug | RM-1 — Risk Model, Output: five risk breakdowns missing | High | KS-1112 | **KS-1282** |
| RM-2 | Bug | RM-2 — Risk Model, History: no filters, three columns, last 5 runs only | High | KS-1112 | **KS-1283** |
| RM-3 | Bug | RM-3 — Risk Model, Parameters: PE NAV Estimation Methodology missing | High | KS-1112 | **KS-1284** |
| RM-4 | Bug | RM-4 — Risk Model, Parameters: As of Date missing from Basic Settings | Medium | KS-1112 | **KS-1285** |
| SH | Story | SH — Shell and Total Endowment parity, v2 vs v1 | — | KS-1116 · KS-1117 · KS-1106 | **KS-1270** |
| SH-1 | Bug | SH-1 — Total Endowment: Overview asset table missing | High | KS-1106 (owner to confirm) | **KS-1286** |
| SH-2 | Bug | SH-2 — Top bar: Owned by KS filter missing | Medium | KS-1117 | **KS-1287** |
| SH-3 | Bug | SH-3 — Total Endowment: no way to open Return (Public), Return (Private) or Liquidity | Medium | KS-1117 | **KS-1288** |
| SH-4 | Bug | SH-4 — Settings: free-text boxes instead of pre-filled dropdowns | Medium | KS-1116 | **KS-1289** |
| SH-5 | Bug | SH-5 — Headline figures: Unfunded Commitments not linked | Low | KS-1106 | **KS-1290** |
| MD | Story | MD — Cash Forecast and Equity Beta Models parity, v2 vs v1 | — | KS-1113 · KS-1177 | **KS-1271** |
| MD-1 | Bug | MD-1 — Equity Beta, Scenario Test: as-of time 7 hours earlier than v1 | Medium | KS-1177 · KS-1173 | **KS-1291** |
| Q-PO2 | Comment on PL | Which Pre-One Pager count is right, 87 or 67? | — | — | **Posted** on KS-1266, comment 21484 |

**All tickets:** labels `aloha`, `aloha-v2`, `v2-parity` plus the area label given under each one. Bugs carry their severity as the first line, because the KS create screen has no Priority field.

**Filing notes (2026-11-30):** 26 issues created, each read back: right type, parent KS-1241, assignee Bình Hà Khoa, summary as drafted. 40 `Relates` links created. Q-PO2 posted. No issue transitioned. Decisions 3 to 5 above are still open; the KS-1241 Sequence line was **not** edited.

**Filing order (as run):** stories → bugs (parent KS-1241) → `relates to` links → post Q-PO2 on PL. Read each key back before linking (house rule §7.3).

---

## PL — Story

**Summary:** `PL — Pipeline parity, v2 vs v1` · **Area label:** `pipeline`

```markdown
## PL — Pipeline parity

Test the Pipeline page in v2 against v1 (workbench-app) on the sandboxes, and file each gap as a Bug under this epic. Covers the headline stage counts, the Overview list (columns, stage groups, search, export, row click) and the Dashboard tab (dates, Fund Count, Pipeline Movement, Selectivity Metrics).

### Acceptance

- [ ] v1 vs v2 control and column inventory recorded for both tabs
- [ ] Dashboard values compared for the same date range
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1171 · KS-1117

### Parent

KS-1241
```

---

## PL-1 — Bug · High

**Summary:** `PL-1 — Pipeline, Overview list: Responsible column shows [object Object]` · **Area label:** `pipeline`

```markdown
**Severity:** High

## Problem

On v2's Pipeline Overview list, every row's Responsible cell shows `[object Object]` instead of the person's name. v1 shows the name, for example `Jeff Heidsieck` for Carronade Capital Offshore, LP.

### Steps

1. v1: Pipeline → Overview. Responsible shows names.
2. v2: `/pipeline` → Overview. Every Responsible cell shows `[object Object]`.

### Expected

- [ ] Responsible shows the same name as v1 for every fund
- [ ] Sorting and search on Responsible use the name

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1171

### Parent

KS-1241
```

---

## PL-2 — Bug · Medium

**Summary:** `PL-2 — Pipeline, Overview list: no Export Excel File` · **Area label:** `pipeline`

```markdown
**Severity:** Medium

## Problem

v1's Pipeline Overview list has an **Export Excel File** button with a dropdown. v2's list has no export.

### Steps

1. v1: Pipeline → Overview. Export Excel File is above the list on the right.
2. v2: `/pipeline` → Overview. There is no export control.

### Expected

- [ ] v2 offers Export Excel File on the Overview list
- [ ] The file has the same columns and stage groups as v1's

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1171

### Parent

KS-1241
```

---

## Q-PO2 — Comment on PL (question for PO)

```markdown
**Question for PO: Pre-One Pager count** · v1 and v2 sandboxes · 2026-11-30

On the Pipeline page, the header shows **87** funds at `1 - Pre-One Pager`. The Dashboard tab's Fund Count shows **67** for Today. v1 and v2 both show these two numbers.

Which one is right? If they count different things (for example, Back Burner funds still tagged Pre-One Pager), please say what each counts, and we'll label them in v2.

Not a v2 parity bug, because v2 matches v1.
```

---

## PF — Story

**Summary:** `PF — Public and Private Funds lists parity, v2 vs v1` · **Area label:** `portfolio`

```markdown
## PF — Public and Private Funds lists parity

Test the Public Funds and Private Funds lists in v2 against v1 (workbench-app) on the sandboxes, and file each gap as a Bug under this epic. Covers headline figures, grouping modes, columns, My Ratings, export, row click and the ratings dialog. The Returns view is new in v2 and is a PO note, not a parity item.

### Acceptance

- [ ] v1 vs v2 column and control inventory recorded for both lists
- [ ] Rating values compared for one public and one private fund
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1115 · KS-1178 · KS-1226

### Parent

KS-1241
```

---

## PF-1 — Bug · High

**Summary:** `PF-1 — Public and Private Funds: clicking a fund row does nothing` · **Area label:** `portfolio`

```markdown
**Severity:** High

## Problem

In v1, clicking a fund row opens the **ratings dialog** (Ratings · Rating History · Team Rating History), and the ↗ icon at the end of the row opens the fund page in a new tab. In v2, clicking a fund row does nothing and there is no ↗ icon. The fund page exists (`/reports/public-fund/<id>/<source>`), but the lists don't lead to it. KS asked for this on 24 Aug (A7).

### Steps

1. v1: Public Fund → Show Funds Only → click ACK Asset Partners II, LP. The ratings dialog opens. Click ↗ on the row. The fund page opens.
2. v2: `/public-funds` → Ratings → Expand All → click ACK Asset Partners II, LP. Nothing happens.

### Expected

- [ ] Clicking a fund row opens the fund page, as on v2's Pipeline list
- [ ] The ratings dialog, with its three tabs, can still be opened from the list
- [ ] Same on Private Funds

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30 · ⚠️ Private list row not clicked

### Relates to

KS-1115 · KS-1190

### Parent

KS-1241
```

---

## PF-2 — Bug · High

**Summary:** `PF-2 — Private Funds: Commitment and Unfunded columns missing` · **Area label:** `portfolio`

```markdown
**Severity:** High

## Problem

v1's Private Fund list shows **Commitment** and **Unfunded** next to NAV. For example, Private Equity: NAV `4,493,477,081`, Commitment `5,031,738,740`, Unfunded `888,352,569`. v2's Private Funds list has neither column in either view.

### Steps

1. v1: Private Fund. Columns: Asset · NAV · Commitment · Unfunded · Edge · Org · Track Record · ...
2. v2: `/private-funds` → Returns, then Ratings. Neither view has Commitment or Unfunded.

### Expected

- [ ] Commitment and Unfunded shown on the Private Funds list, at group and fund level
- [ ] Values match v1 for the same as-of date

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115

### Parent

KS-1241
```

---

## PF-3 — Bug · High

**Summary:** `PF-3 — Public and Private Funds: no headline figures` · **Area label:** `portfolio`

```markdown
**Severity:** High

## Problem

In v1, the Public Fund and Private Fund pages show the headline figures (Equity Beta, Risk, % Illiquid Asset, NAV, Total Unfunded Commitments), re-scoped to that list. Public Fund shows Beta `0.583` and NAV `7.55 Billion`. v2's Public Funds and Private Funds pages show no headline figures. KS asked for them on every screen on 24 Aug (A6).

### Steps

1. v1: Public Fund. The headline shows Beta `0.583`, NAV `7.55 Billion`.
2. v2: `/public-funds`. No headline figures.

### Expected

- [ ] Both lists show the headline figures
- [ ] Each figure is scoped to the list, matching v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115 · KS-1106

### Parent

KS-1241
```

---

## PF-4 — Bug · Medium

**Summary:** `PF-4 — Public Funds: no Group by Asset Class / Show Funds Only` · **Area label:** `portfolio`

```markdown
**Severity:** Medium

## Problem

v1's Public Fund list has two modes: **Group by Asset Class** (tree) and **Show Funds Only** (flat list of funds, sortable across all groups). v2 has only the tree, with Expand All and Collapse All.

### Steps

1. v1: Public Fund → Show Funds Only. Funds are listed flat and sort across groups.
2. v2: `/public-funds`. There is no flat mode.

### Expected

- [ ] v2 offers Group by Asset Class and Show Funds Only
- [ ] Sorting in Show Funds Only works across all funds

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115

### Parent

KS-1241
```

---

## PF-5 — Bug · Medium

**Summary:** `PF-5 — Private Funds: no Group by Asset Class / Group by Manager / Manager - Sub` · **Area label:** `portfolio`

```markdown
**Severity:** Medium

## Problem

v1's Private Fund list has three grouping modes: **Group by Asset Class**, **Group by Manager** and **Manager - Sub**. v2 groups by asset class only.

### Steps

1. v1: Private Fund. Three mode buttons above the list.
2. v2: `/private-funds`. Only Expand All and Collapse All.

### Expected

- [ ] v2 offers the same three grouping modes
- [ ] Group totals match v1 in each mode

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115

### Parent

KS-1241
```

---

## PF-6 — Bug · Medium

**Summary:** `PF-6 — Public and Private Funds: no Export Excel File` · **Area label:** `portfolio`

```markdown
**Severity:** Medium

## Problem

v1's Public Fund and Private Fund lists each have **Export Excel File** with a dropdown. v2's lists have no export. KS-1115 lists export in its scope.

### Steps

1. v1: Public Fund. Export Excel File is above the list on the right.
2. v2: `/public-funds` and `/private-funds`. No export control.

### Expected

- [ ] Both v2 lists offer Export Excel File
- [ ] The file has the same columns as v1's

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115

### Parent

KS-1241
```

---

## PF-7 — Bug · Low · PO ruling first

**Summary:** `PF-7 — Public and Private Funds: Est Daily NAV rounded to $M` · **Area label:** `portfolio`

```markdown
**Severity:** Low

## Problem

v1 shows Est Daily NAV in full dollars (`151,583,472` for ACK Asset Partners II, LP). v2 rounds it (`$151.6M`), so analysts can't read the exact figure from the list.

### Steps

1. v1: Public Fund → ACK Asset Partners II, LP. Est Daily NAV `151,583,472`.
2. v2: `/public-funds` → same fund. NAV `$151.6M`.

### Expected

- [ ] v2 shows the full value, or shows it on hover, as PO decides

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115

### Parent

KS-1241
```

---

## FD — Story

**Summary:** `FD — Fund page parity (all tabs except Fund Setup), v2 vs v1` · **Area label:** `fund-page`

```markdown
## FD — Fund page parity

Test the fund page in v2 against v1 (workbench-app) on the sandboxes, and file each gap as a Bug under this epic. Covers the header and the Rating, Checklist, Model, Peer Analysis and Finpilot tabs, for one public fund and one private manager. Fund Setup is covered by KS-1242. The new Overview tab is a PO note.

### Acceptance

- [ ] v1 vs v2 field and control inventory recorded per tab
- [ ] Rating and Model values compared for one fund
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1190 · KS-1155 · KS-1156

### Parent

KS-1241
```

---

## FD-1 — Bug · Medium

**Summary:** `FD-1 — Fund page header: Location, Hard Lockup and High Watermark missing` · **Area label:** `fund-page`

```markdown
**Severity:** Medium

## Problem

v1's fund page header shows Strategy, Hard Lockup, Inception Date, KS Inception Date, Location, Performance Fee, Management Fee, High Watermark and the four ratings. v2's header is one line (`Equity Hedge · Inception 11/05 · KS since 09/21 · 1.5% / 18% · Quarterly`). It has no **Location**, **Hard Lockup** or **High Watermark**.

### Steps

1. v1: open ACK Asset Partners II, LP (`#/public-fund-details/744/solovis`). High Watermark: `Y`.
2. v2: `/reports/public-fund/744/solovis`. The three fields are not shown.

### Expected

- [ ] v2's header, or the Overview tab, shows Location, Hard Lockup and High Watermark
- [ ] Values match v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1190 · KS-1156

### Parent

KS-1241
```

---

## RM — Story

**Summary:** `RM — Risk Model parity, v2 vs v1` · **Area label:** `risk-model`

```markdown
## RM — Risk Model parity

Test the Risk Model in v2 against v1 (workbench-app → Total Endowment → Risk) on the sandboxes, and file each gap as a Bug under this epic. Covers Output, Parameters, History and Scenario Testing. Runs and saves are not part of this pass. The shared scenario picker is a PO note.

### Acceptance

- [ ] v1 vs v2 chart, table and control inventory recorded per tab
- [ ] Output values compared for the same as-of date
- [ ] Scenario Testing re-checked after KS-1207 deploys
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1112 · KS-1207 · KS-1208

### Parent

KS-1241
```

---

## RM-1 — Bug · High

**Summary:** `RM-1 — Risk Model, Output: five risk breakdowns missing` · **Area label:** `risk-model`

```markdown
**Severity:** High

## Problem

v1's Output tab shows six blocks. v2 shows only the first.

* Total Risk as of date (table): in v2 ✓
* **Risk Allocation by Asset Class** (chart): missing
* **Top Risk Contributors** (chart): missing
* **Top Ten Contributors to Equity Beta Risk, by Index** (table): missing
* **Top Ten Contributors to Equity Beta Risk, by Region** (table): missing
* **Top Ten Manager Contributors to Risk** (table): missing

### Steps

1. v1: Total Endowment → Risk → Output. All six blocks show.
2. v2: `/models/risk-model` → Output. Only Total Risk shows.

### Expected

- [ ] All five missing blocks shown, with v1's columns
- [ ] Values match v1 for the same as-of date

### Environment

v2 sandbox, Risk Model v4.2 · v1 sandbox · observed 2026-11-30

### Relates to

KS-1112

### Parent

KS-1241
```

---

## RM-2 — Bug · High

**Summary:** `RM-2 — Risk Model, History: no filters, three columns, last 5 runs only` · **Area label:** `risk-model`

```markdown
**Severity:** High

## Problem

v1's History tab (History Risk Report) filters by **From/To date**, **Run mode** and **Only Owner**, has **Clear**, and lists every run with As of Date · User · Run Mode · Run Time · Link (Open). v2's Run History has no filters, shows only Run Date · Total Risk · Exp. Real Ret., and stops at the last 5 runs. There is no way to open an older report.

### Steps

1. v1: Risk → History. Filters, five columns, and an Open link per run.
2. v2: `/models/risk-model` → History. Three columns, 5 rows, no filters.

### Expected

- [ ] From/To, Run mode and Only Owner filters, plus Clear
- [ ] User, Run Mode, Run Time and a link to open each run's report
- [ ] All runs available, not only the last 5

### Environment

v2 sandbox, Risk Model v4.2 · v1 sandbox · observed 2026-11-30

### Relates to

KS-1112

### Parent

KS-1241
```

---

## RM-3 — Bug · High

**Summary:** `RM-3 — Risk Model, Parameters: PE NAV Estimation Methodology missing` · **Area label:** `risk-model`

```markdown
**Severity:** High

## Problem

v1's Parameters tab has **PE NAV Settings → PE NAV Estimation Methodology**, a dropdown that feeds the model run. In v2, the PE NAV Settings section expands but is empty, so the user can't set the method before Run.

### Steps

1. v1: Risk → Parameters → PE NAV Settings. The PE NAV Estimation Methodology dropdown shows.
2. v2: `/models/risk-model` → Parameters → expand PE NAV Settings. The section is empty.

### Expected

- [ ] PE NAV Estimation Methodology shown, with the same options as v1
- [ ] The chosen value is saved by Save Params and used by Run

### Environment

v2 sandbox, Risk Model v4.2 · v1 sandbox · observed 2026-11-30

### Relates to

KS-1112

### Parent

KS-1241
```

---

## RM-4 — Bug · Medium

**Summary:** `RM-4 — Risk Model, Parameters: As of Date missing from Basic Settings` · **Area label:** `risk-model`

```markdown
**Severity:** Medium

## Problem

v1's Basic Settings has **As of Date \***, Benchmark As of Date and Cash Index \*. v2's Basic Settings has only Benchmark As of Date \* and Cash Index \*. Benchmark As of Date is also blank (`—`).

### Steps

1. v1: Risk → Parameters → Basic Settings. Three fields.
2. v2: `/models/risk-model` → Parameters → Basic Settings. As of Date is missing.

### Expected

- [ ] As of Date \* shown in Basic Settings, as in v1
- [ ] Benchmark As of Date is filled in on load, as in v1

### Environment

v2 sandbox, Risk Model v4.2 · v1 sandbox · observed 2026-11-30

### Relates to

KS-1112

### Parent

KS-1241
```

---

## SH — Story

**Summary:** `SH — Shell and Total Endowment parity, v2 vs v1` · **Area label:** `global-chrome`

```markdown
## SH — Shell and Total Endowment parity

Test the top bar and the Total Endowment views in v2 against v1 (workbench-app) on the sandboxes, and file each gap as a Bug under this epic. Covers Search, Owned by KS, Upload, Settings, the headline figures, and v1's Overview, Return and Liquidity tabs. Demo-badged panels (Performance Summary, Top Funds, Bottom Funds) are skipped until dev finishes them.

### Acceptance

- [ ] v1 vs v2 control inventory recorded for the top bar and each Total Endowment tab
- [ ] Upload checked up to the options shown after a file is chosen, without uploading
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1116 · KS-1117 · KS-1106

### Parent

KS-1241
```

---

## SH-1 — Bug · High · owner to confirm

**Summary:** `SH-1 — Total Endowment: Overview asset table missing` · **Area label:** `global-chrome`

```markdown
**Severity:** High

## Problem

v1's Total Endowment → Overview has an asset table: Asset · Benchmark · Beta · Est Daily NAV · % of FAD · MTD · QTD · FYTD · 3 Years · 5 Years · 10 Years. It has one row per asset class, policy-benchmark rows under them, a lag footnote, **Add Filter** and **Export Excel File**. v2 has no equivalent anywhere.

### Steps

1. v1: Total Endowment → Overview. The table is below the charts.
2. v2: `/dashboard`. No asset table with these columns.

### Expected

- [ ] v2 shows the table, with the same columns and policy-benchmark rows
- [ ] Add Filter and Export Excel File work as in v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1106 (owner to confirm)

### Parent

KS-1241
```

---

## SH-2 — Bug · Medium

**Summary:** `SH-2 — Top bar: Owned by KS filter missing` · **Area label:** `global-chrome`

```markdown
**Severity:** Medium

## Problem

v1 has an **Owned by KS** checkbox under Search. v2's Search has no such filter. KS asked to keep it on 24 Aug (A5). KS-1117's dev comment of 8 Sep says it is not built, and that the search service defaults the flag to false.

### Steps

1. v1: any page. Owned by KS sits under Search.
2. v2: any page. No Owned by KS.

### Expected

- [ ] Owned by KS shown under Search
- [ ] Ticking it limits search results as in v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1117

### Parent

KS-1241
```

---

## SH-3 — Bug · Medium

**Summary:** `SH-3 — Total Endowment: no way to open Return (Public), Return (Private) or Liquidity` · **Area label:** `global-chrome`

```markdown
**Severity:** Medium

## Problem

v1's Total Endowment has **Return (Public)**, **Return (Private)** and **Liquidity** tabs. Each opens its Solovis report in a new tab. v2 has no entry point for any of them. For Liquidity, KS asked on 24 Aug for "a small box below the 6 boxes that says 'Liquidity Report'" (A2). KS-1117's dev comment of 8 Sep says Liquidity is not built.

### Steps

1. v1: Total Endowment → click Return (Public), Return (Private), Liquidity. Each opens a Solovis report in a new tab.
2. v2: `/dashboard`. No such links.

### Expected

- [ ] A Liquidity Report box below the six headline boxes, opening the same report as v1
- [ ] Return (Public) and Return (Private) reachable, opening the same reports as v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1117

### Parent

KS-1241
```

---

## SH-4 — Bug · Medium

**Summary:** `SH-4 — Settings: free-text boxes instead of pre-filled dropdowns` · **Area label:** `global-chrome`

```markdown
**Severity:** Medium

## Problem

v1's Settings dialog has three required dropdowns, filled with the current choice: **Cash Index \*** (`FTSE 3 Month T-Bill Index`), **Risk Free Rate \*** and **Equity Beta Benchmark \***. v2's Settings dialog has three empty free-text boxes, with ticker placeholders (`SBMMTB3 Index.USD`) and no required marks. The user can't see the current setting or pick a valid index.

### Steps

1. v1: top bar → gear. Three filled dropdowns, Cancel and Apply.
2. v2: top bar → sun icon → Settings. Three empty text boxes.

### Expected

- [ ] Three dropdowns, with the same options as v1, showing the current choice
- [ ] All three marked required; Apply saves as in v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30 · dialogs closed without Apply

### Relates to

KS-1116

### Parent

KS-1241
```

---

## SH-5 — Bug · Low

**Summary:** `SH-5 — Headline figures: Unfunded Commitments not linked` · **Area label:** `global-chrome`

```markdown
**Severity:** Low

## Problem

In v1, **Total Unfunded Commitments** in the headline figures links to its Solovis report. In v2, the Unfunded Commitment card is plain text. KS asked to keep the link on 24 Aug (B8).

### Steps

1. v1: Total Endowment. Click `Total Unfunded Commitments`. The Solovis report opens in a new tab.
2. v2: `/dashboard`. The Unfunded Commitment card is not clickable.

### Expected

- [ ] The card opens the same Solovis report as v1, in a new tab

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1106

### Parent

KS-1241
```

---

## MD — Story

**Summary:** `MD — Cash Forecast and Equity Beta Models parity, v2 vs v1` · **Area label:** `models`

```markdown
## MD — Cash Forecast and Equity Beta Models parity

Test the Cash Forecast Model and the Equity Beta Model in v2 against v1 (Total Endowment → Cash Forecast and Scenario Test) on the sandboxes, and file each gap as a Bug under this epic. The 2026-11-30 re-baseline found both close to parity. This pass confirms the open items: NET BETA IMPACT, and shared scenario sets for a second user. Model Detail and the Scenarios page are PO notes.

### Acceptance

- [ ] v1 vs v2 inventory recorded for all three Cash Forecast tabs and Scenario Test
- [ ] NET BETA IMPACT and shared scenario sets checked in both builds
- [ ] Every gap filed as a Bug linked to its owning dev ticket
- [ ] Cycle verdict posted here for QA, untested areas marked `⚠️ Not observed`

### Relates to

KS-1113 · KS-1177

### Parent

KS-1241
```

---

## MD-1 — Bug · Medium

**Summary:** `MD-1 — Equity Beta, Scenario Test: as-of time 7 hours earlier than v1` · **Area label:** `models`

```markdown
**Severity:** Medium

## Problem

For the same data, v1's Scenario Test shows `As of 11/27/2026 16:01 HST`. v2's Equity Beta Model shows `As of 11/27/2026 09:01 HST`. The 7-hour gap suggests v2 converts the time zone twice. Users may think v2's data is older than it is.

### Steps

1. v1: Total Endowment → Scenario Test. `As of 11/27/2026 16:01 HST`. The page header also shows `16:01 HST`.
2. v2: `/models/equity-beta-model` → Scenario Test. `As of 11/27/2026 09:01 HST`.

### Expected

- [ ] v2 shows the same as-of date and time as v1
- [ ] Other as-of stamps in v2 checked for the same offset

### Environment

v2 sandbox, Equity Beta v3.1 · v1 sandbox · observed 2026-11-30

### Relates to

KS-1177 · KS-1173

### Parent

KS-1241
```

---

## Evidence

All observed 2026-11-30 in Chrome, signed in as BA, read-only. Dialogs (ratings, Settings, Upload) were opened and closed without saving. Full inventory: `Aloha Modernization/01_UI_Rewrite_KS-1102/V2_Parity_Rebaseline_2026-11-30.md`.

**PL-1.** v2 `/pipeline` Overview, page text: `Carronade Capital Offshore, LP	Carronade Capital Management LP	Absolute Return	Event Driven	—	[object Object]`. The same on all visible rows. v1 `#/pipeline`, same row: `Jeff Heidsieck`.

**PL-2.** v1 controls on the Pipeline Overview: `Overview`, `Dashboard`, `Export Excel File`. v2: `Overview`, `Dashboard`, `Show More Funds (77 more)`, `Show More Funds (229 more)`.

**PF-1.** v2 row element for ACK Asset Partners II has `cursor: default`, no anchor and no click handler effect. A v2 Pipeline row click opens `/reports/public-fund/176328192/pipeline` in a new tab, so the fund route works. v1 ↗ opens `#/public-fund-details/744/solovis` in a new tab.

**PF-2.** v1 Private headers: Asset · NAV · Commitment · Unfunded · Edge · Org · Track Record · Overall Rating · Conviction · Tracking Error · Gross Manager IR · Gross Manager Alpha · Risk Adj Strategy Alpha · Gross Total Alpha · Fees · Liquidity Cost · Net Total Alpha · Net IR. v2 Ratings view: NAV · EDGE · ORG · TR · TOTAL RATING · CONV · TRACK ERR · GROSS IR · GROSS MGR ALPHA · STRAT ALPHA · GROSS ALPHA · FEES · LIQ COST · NET ALPHA · NET IR. v2 Returns view: NAV · % FAD · BETA · MTD · QTD · FYTD · BM FYTD · 3 YR · 5 YR · 10 YR.

**PF-3.** v1 Public Fund header: `0.583 Equity Beta · 13.7% Risk · 36.7% % Illiquid Asset · 7.55 Billion NAV · 1.4 Billion Total Unfunded Commitments`. v2 `/public-funds` page text starts at `Fund Returns & Ratings`.

**PF-4 / PF-5 / PF-6.** v1 Public buttons: `Group by Asset Class`, `Show Funds Only`, `Export Excel File`. v1 Private: `Group by Asset Class`, `Group by Manager`, `Manager - Sub`, `Export Excel File`. v2 both: `Returns`, `Ratings`, `My Ratings`, `Expand All`, `Collapse All`.

**PF-7 and the value check.** ACK Asset Partners II, LP. v1: `151,583,472 · 10.0 · 10.0 · 10.0 · 10.0 · 10.0 · 13.0% · 1.00 · 13.0% · 3.3% · 16.3% · (5.5%) · (0.2%) · 10.6% · 0.81`. v2: `$151.6M` then identical values.

**FD-1.** v1 header text: `Strategy: Equity Hedge · Hard Lockup: · Inception Date: 11/01/2005 · KS Inception Date: 09/30/2021 · Location: · Performance Fee: 18% · Management Fee: 1.5% · High Watermark: Y`. v2: `Equity Hedge · Inception 11/05 · KS since 09/21 · 1.5% / 18% · Quarterly`. Tab parity: v1 Fund Setup · Rating · Checklist · Model · Peer Analysis · Finpilot. v2 Overview · SM Public Model · Peer Analysis · Fund Setup · Rating · Checklist (0/61) · Finpilot.

**RM-1.** v1 Output table headers listed in the re-baseline appendix. v2 Output text ends at the `Total FAD 175.23% 6.91% 13.72% 13.72% 100.00%` row. Both builds show the same Total Risk values.

**RM-2.** v1 History: `From · To · Run mode · Only Owner · Clear`; rows such as `2026-11-27 system Regular 2026-11-27 07:20 HST Open`. v2: `Run History · LAST 5 RUNS`, rows such as `2026-11-27 13.72% 6.91%`.

**RM-3 / RM-4.** v1 Parameters text: `As of Date * · Benchmark As of Date · Cash Index * · ... PE NAV Settings · PE NAV Estimation Methodology`. v2: `BENCHMARK AS OF DATE * · CASH INDEX *`. PE NAV Settings expanded (▼) with no child controls (screenshot of the Parameters tab, 2026-11-30).

**SH-1.** v1 Overview controls: `Add Filter`, `Export Excel File`. Table rows: Financial Assets, Private Equity, Public Equities, Absolute Return, Fixed Income, Real Assets, Total Cash, then policy rows `Total FAD Policy Index`, `70% MSCI ACWI IMI, 30% Barclays Global Agg`, `CPI-U + 5%`, and the footnote `*Total Policy Benchmark is reported on a lag for PE and RA components.` v2 `/dashboard` tables: Risk Overview, Top Performing Funds (Demo), Bottom Performing Funds (Demo).

**SH-2 / SH-3.** KS answers of 24 Aug 2026, recorded in `Aloha_vs_V1_vs_V2_Comparison.md`: A5 "Yes please still include". A2 "Just have small box below the 6 boxes, that says 'Liquidity Report'". KS-1117 comment 20935 (dev, 2026-09-08): Liquidity "not built", Owned by KS "not built … the search service silently defaults this flag to false". In v1, clicking Return (Public), Return (Private) or Liquidity opened a `gateway.solovis.com` sign-in tab.

**SH-4.** v1 Settings: `Cash Index *` = `FTSE 3 Month T-Bill Index`, `Risk Free Rate *`, `Equity Beta Benchmark *` (dropdowns), Cancel, Apply. v2 Settings: three `INPUT type=text`, `value=""`, placeholders `SBMMTB3 Index.USD`, `R1FQF Index.USD`, `MIWO000V Index.USD`. Cancel, Apply, Close.

**SH-5.** v1 anchor `Total Unfunded Commitments` → `kamehameha.gateway.solovis.com/ReportData/ViewReport?...` (query string not copied). v2 `/dashboard` anchors are sidebar links only.

**MD-1.** v1 `#/endowment?tab=Scenario Test`: `As of 11/27/2026 16:01 HST`, header `November 27, 2026 16:01 HST`. v2 `/models/equity-beta-model`: `As of 11/27/2026 09:01 HST`.

**Dropped and held.** RM-e: KS-1207 scope "Delete: `DELETE /fund/scenario_risk?as_of_date=`, only while the rows are 'My Scenario'" (Internal Testing). PL-c: KS-1171 Expected "provide a 'Show More Funds' button". RM-f: KS-1112 scope "Include Run Model"; v2 Parameters still shows `Save Params · Load Default Params · Run`.

---

## Correction 2026-11-30 — PF-3 (KS-1276) follows KS answer A6

**Applied 2026-11-30:** KS-1276 description replaced (read back). Mockups `KS-1276_PF-3_headline-figures_r2.png`, `KS-1267_A/B_..._r2.png` and `KS-1274_PF-1_row-click_r2.png` uploaded; the r1 files remain attached and are marked superseded in comments 21492, 21489 and 21490 (edited in place). QA guide `KS-1241_QA_Guide_r2.md` uploaded; comment 21497 edited. Not deleted: the r1 attachments.

**Why:** KS answered A6 on 24 Aug 2026: *"Should remain the same regardless of what screen you are on."* The headline figures are therefore **global**. The filed PF-3 asked for v1's per-list scoping (Public 0.583 / 7.55 Billion), which contradicts A6. Whether the figures should appear on Public/Private at all is still an open KS question (`Aloha_vs_V1_vs_V2_Comparison.md` line 346). Severity lowered from High to Medium. Side finding: A7 (*"When you click the row, it should open the Fund Screen like it currently does."*) settles PF-1's row-click question in favour of opening the fund page.

**Archived KS-1276 description, as filed:**

```markdown
**Severity:** High

## Problem

In v1, the Public Fund and Private Fund pages show the headline figures (Equity Beta, Risk, % Illiquid Asset, NAV, Total Unfunded Commitments), re-scoped to that list. Public Fund shows Beta `0.583` and NAV `7.55 Billion`. v2's Public Funds and Private Funds pages show no headline figures. KS asked for them on every screen on 24 Aug (A6).

### Steps

1. v1: Public Fund. The headline shows Beta `0.583`, NAV `7.55 Billion`.
2. v2: `/public-funds`. No headline figures.

### Expected

- [ ] Both lists show the headline figures
- [ ] Each figure is scoped to the list, matching v1

### Environment

v2 sandbox · v1 sandbox · observed 2026-11-30

### Relates to

KS-1115 · KS-1106

### Parent

KS-1241
```

---

## PF-8 — filed 2026-11-30 as KS-1292 (Medium)

Found while building the PF-4 Returns-view mockup. Public Funds → Returns shows fund Beta 0.03–0.08; v2 Equity Beta Model and v1 Scenario Test agree on the real values (59 North 0.317, ACK 0.702, Altimeter 1.190, Encompass 0.000, RA Capital 1.170; v1 data as of 2026-11-30 04:01 HST). Parent KS-1241, assignee BA, labels aloha/aloha-v2/v2-parity/portfolio, relates to KS-1115, KS-1178, KS-1277 (read back). KS-1277 comment 21493 edited to point to it. ⚠️ Private Funds Returns view not checked.

---

## PF-8 widened 2026-11-30 (KS-1292) — Private Returns view checked

**Checked, not a bug:** BM FYTD = FYTD on every private row. v1's Endowment Historical Returns chart shows identical Return and Benchmark bars for Private Equity and for Real Assets at every period (QTD … 10 Years), so private benchmarks equal actual returns in v1 too (lagged-benchmark convention). v2 matches v1.

**Confirmed, added to KS-1292:** the Returns view leaves Beta blank on every group row (Public and Private). v1 shows asset-class and sub-asset-class betas in Scenario Test (as of 2026-11-30 05:01 HST): Absolute Return 0.304, Private Equity 1.227, Venture Capital 1.288, Buyout 1.055, Growth Equity 1.014, Distressed and Credit 0.921, Hawaii Targeted Investment 1.520, Real Assets 0.919. v1 has no fund-level beta for private funds (Private Equity expands to sub-asset classes, not funds), so blank private fund rows are not a parity gap. Note: v1's Overview table shows Private Equity Beta 1.18, not 1.227; the other classes agree (Absolute Return 0.30, Real Assets 0.92).

**Archived KS-1292 description, as filed:** the PF-8 text filed earlier in this session (fund-level table for 59 North, ACK, Altimeter, Encompass, RA Capital; two Expected checkboxes; environment note "⚠️ Private Funds Returns view not checked").

---

## FD-2 — filed 2026-12-01 as KS-1298 (Medium)

Conviction on the fund page Rating tab: v1 dropdown (empty · High · Medium · Low, read from ACK's ratings dialog 2026-11-30, closed without saving); v2 0–10 slider with one decimal, "Excluded from total", "Counts as High". Side note: v1's Public Fund list shows Conviction as a number (ACK 10.0) while ACK's v1 dialog opened with nothing selected. Parent KS-1241, assignee BA, labels aloha/aloha-v2/v2-parity/fund-page, relates to KS-1190, KS-1156, KS-1268 (read back). KS-1268 comment 21499 edited to point to it. The KS-1268 mockup image still tags Rating as "Not filed".
