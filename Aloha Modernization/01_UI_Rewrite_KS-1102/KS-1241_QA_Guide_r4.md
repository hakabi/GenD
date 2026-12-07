# KS-1241 — QA guide: Aloha v2 parity review

**For:** QA rechecking the tickets under [KS-1241](https://gendvn.atlassian.net/browse/KS-1241) · **Owner:** Bình Hà Khoa (BA) · **Updated:** 2026-12-01, r4 (r2: PF-3 corrected to KS A6, PF-1 settled by KS A7; r3: PF-8 added; r4: PF-8 widened to Private, FD-2 added)

## 1. What this epic is

The BA used Aloha **v2** (the new Angular app) side by side with **v1** (the current app), the way a user would. Every function, field or rule that v1 has and v2 is missing, or gets wrong, is filed here as a **Bug**. Your job is to **recheck each Bug** against both apps, and confirm it is real, fixed or not fixed.

| Name | What it is | URL |
|---|---|---|
| **v1** | Current Aloha, lab sandbox. The reference: "what it should do" | `https://workbench-app.lab.gend.vn` |
| **v2** | New Aloha, lab sandbox. The app under test | `https://aloha-v2.lab.gend.vn` |

**Sandboxes only. Never production.** "v1" always means the workbench-app sandbox, **not** the V1 design mockup.

## 2. Codes used in this epic

Every ticket's summary starts with a code. The letters name the **area**, and the number names the **bug** in that area. For example, `PL-1` is Pipeline, bug 1.

| Code | Area | Story | Bugs | What the story covers |
|---|---|---|---|---|
| **FS** | **F**und **S**etup | [KS-1242](https://gendvn.atlassian.net/browse/KS-1242) | FS-1 … FS-6 | Top-bar Fund Setup dialog (Pipeline and Modeling tabs) and the Fund Setup tab on a fund page |
| **PL** | **P**ipe**l**ine | [KS-1266](https://gendvn.atlassian.net/browse/KS-1266) | PL-1, PL-2 | Pipeline page: stage cards, Overview list, Dashboard tab |
| **PF** | **P**ublic and Private **F**unds lists | [KS-1267](https://gendvn.atlassian.net/browse/KS-1267) | PF-1 … PF-8 | Portfolio → Public Funds and Private Funds lists |
| **FD** | **F**und **D**etail page | [KS-1268](https://gendvn.atlassian.net/browse/KS-1268) | FD-1, FD-2 | One fund's page: header and the Rating, Checklist, Model, Peer Analysis and Finpilot tabs. Fund Setup tab is under FS |
| **RM** | **R**isk **M**odel | [KS-1269](https://gendvn.atlassian.net/browse/KS-1269) | RM-1 … RM-4 | Output, Parameters, History, Scenario Testing |
| **SH** | **Sh**ell and Total Endowment | [KS-1270](https://gendvn.atlassian.net/browse/KS-1270) | SH-1 … SH-5 | Top bar (Search, Owned by KS, Upload, Settings), headline figures, v1's Total Endowment tabs |
| **MD** | **M**o**d**els: Cash Forecast and Equity Beta | [KS-1271](https://gendvn.atlassian.net/browse/KS-1271) | MD-1 | Cash Forecast Model (3 tabs) and Equity Beta Model |

**Where each area lives**

| Code | In v1 | In v2 |
|---|---|---|
| FS | Top bar → **Fund Setup** · fund page → **Fund Setup** tab | Top bar → **Fund Setup** · fund page → **Fund Setup** |
| PL | **Pipeline** scope tab | Sidebar → **Pipeline** (`/pipeline`) |
| PF | **Public Fund** / **Private Fund** scope tabs | Sidebar → **Public Funds** / **Private Funds** |
| FD | Fund list → ↗ icon on a row | `/reports/public-fund/<fundId>/<source>`. Pipeline rows open it; Public/Private rows don't yet (PF-1) |
| RM | **Total Endowment** → **Risk** tab | Sidebar → **Risk Model** |
| SH | Top bar · **Total Endowment** → Overview, Return (Public), Return (Private), Liquidity | Top bar · sidebar → **At a Glance** (`/dashboard`) |
| MD | **Total Endowment** → **Cash Forecast** and **Scenario Test** tabs | Sidebar → **Cash Forecast Model** and **Equity Beta Model** |

## 3. Words used in the tickets

| Term | Meaning |
|---|---|
| **Parity** | v2 does everything v1 does. Layout and styling may differ; function, fields, rules and values may not |
| **Bug** | v1 has it, and v2 is missing it or gets it wrong |
| **PO note** | v2 has something v1 doesn't, or KS asked for a redesign. **Not a Bug.** Don't fail a ticket for it |
| **Demo** | A v2 panel badged *"Demo only, no real data"* (Performance Summary, Top Funds, Bottom Funds today). Dev is still building it, so **skip it** |
| **⚠️ Not observed** | Something the BA could not check. It is open, neither passed nor failed. Check it if you can |
| **Severity** | First line of every Bug: **High** (a function or data is missing), **Medium** (a control or rule is missing), **Low** (format or link) |
| **Relates to** | The dev ticket under [KS-1102](https://gendvn.atlassian.net/browse/KS-1102) that owns the screen. Look there for the dev's own scope and notes |
| **Headline figures** | The figure cards at the top: Equity Beta, Risk, % Illiquid Asset, NAV, Total Unfunded Commitments. **Global in v2:** per KS A6 they keep the same values on every screen. v1 re-scopes some per list, and v2 must not copy that |
| **KS A1…D2** | Answers from KS (the customer) in the 24 Aug 2026 design review. For example, "KS A6" means KS confirmed item A6 |

## 4. How a ticket is written

**Story** (one per code): what was tested, and an **Acceptance** checklist for closing that area. A story closes once its bugs are done and its cycle verdict is posted.

**Bug** (one per gap). Same sections every time:

| Section | What it gives you |
|---|---|
| **Severity** | High / Medium / Low |
| **Problem** | What v1 does, and what v2 does instead |
| **Steps** | Numbered path to see it, in **v1** first, then **v2** |
| **Expected** | Checkboxes. **These are your pass criteria** |
| **Environment** | Builds and date observed |
| **Relates to** | Owning dev ticket |

**Mockups** are attached to the PL and PF tickets, named after the ticket (e.g. `KS-1272_PL-1_responsible-name.png`). If a file ends in `_r2`, **use that one**; the version without `_r2` is superseded. Each one shows **v2 today** next to **expected**. Numbered orange markers match the bug numbers. Values in mockups are real v1 values for 2026-11-27.

## 5. How to recheck a Bug

1. Open the Bug. Read **Problem** and **Expected**. Open the mockup if there is one.
2. Follow **Steps** in **v1** first, to see the reference behaviour.
3. Follow the same steps in **v2**.
4. Tick each **Expected** checkbox that passes. Compare **values** with v1 for the same fund and date, not only whether a control exists.
5. Post a verdict comment (template below).

**Verdict comment template**

```markdown
**PASS** | **FAIL** | **PARTLY** · v2 build <date or version> · v1 sandbox · <yyyy-mm-dd hh:mm>

| Expected | Result | Note |
|---|---|---|
| <checkbox 1 text> | Pass / Fail | <what you saw> |
| <checkbox 2 text> | Pass / Fail | |

⚠️ Not observed: <anything you couldn't check, or "none">
```

**Status:** PASS → move to Done, or tell the BA. FAIL → leave it open and add the comment. If the Bug itself is wrong (v1 doesn't do what it says), say so in the comment and tag the BA.

## 6. Rules while testing

- **Read-only by default.** Open dialogs, then **Cancel** or **close**. Don't click Save, Apply, Run, Upload or Delete unless the ticket needs it.
- **Fund Setup (FS) saves.** A Save in **v1** may push to **Finpilot staging**, an external system. Ask the BA before saving in v1. Name test funds `ZZ BA TEST <yyyymmdd> <n>`, and remove them afterwards.
- **Ratings dialog.** Opening and closing it is safe. **Save** changes the rating for everyone.
- **Layout and styling are not bugs.** A different place, colour or icon is fine, as long as the function and data are the same.
- **v1 sign-in.** If v1 shows *Login with Microsoft Account*, click it. Your existing session signs you in.
- **Some v1 tabs open Solovis.** Return (Public), Return (Private), Liquidity and the Unfunded link open a Solovis report in a new tab. A Solovis sign-in page there is expected.

## 7. Ticket index

| Key | Code | Summary | Sev | Mockup |
|---|---|---|---|---|
| [KS-1242](https://gendvn.atlassian.net/browse/KS-1242) | FS | Fund Setup parity, v2 vs v1 | Story | — |
| [KS-1243](https://gendvn.atlassian.net/browse/KS-1243) | FS-1 | Fund Setup dialog, Pipeline tab: new fund's stage not shown or confirmed (expected Pre-One Pager) | Low | — |
| [KS-1244](https://gendvn.atlassian.net/browse/KS-1244) | FS-2 | Fund Setup dialog: asset-class fields not derived from sub-asset class | Medium | — |
| [KS-1246](https://gendvn.atlassian.net/browse/KS-1246) | FS-3 | Fund Setup dialog: required fields not marked or enforced | Medium | — |
| [KS-1260](https://gendvn.atlassian.net/browse/KS-1260) | FS-4 | Fund page, Fund Setup tab: stage control disabled, user cannot move a Pre-One Pager fund | High | — |
| [KS-1261](https://gendvn.atlassian.net/browse/KS-1261) | FS-5 | Fund page, Fund Setup tab: Dynamo badge shows P-PORTFOLIO for every fund | Low | — |
| [KS-1262](https://gendvn.atlassian.net/browse/KS-1262) | FS-6 | Fund Setup dialog, Modeling tab: Private fund type has no Fund List | High | — |
| [KS-1266](https://gendvn.atlassian.net/browse/KS-1266) | PL | Pipeline parity, v2 vs v1 | Story | ✓ |
| [KS-1272](https://gendvn.atlassian.net/browse/KS-1272) | PL-1 | Pipeline, Overview list: Responsible column shows `[object Object]` | High | ✓ |
| [KS-1273](https://gendvn.atlassian.net/browse/KS-1273) | PL-2 | Pipeline, Overview list: no Export Excel File | Medium | ✓ |
| [KS-1267](https://gendvn.atlassian.net/browse/KS-1267) | PF | Public and Private Funds lists parity, v2 vs v1 | Story | ✓ ×2 |
| [KS-1274](https://gendvn.atlassian.net/browse/KS-1274) | PF-1 | Public and Private Funds: clicking a fund row does nothing | High | ✓ |
| [KS-1275](https://gendvn.atlassian.net/browse/KS-1275) | PF-2 | Private Funds: Commitment and Unfunded columns missing | High | ✓ |
| [KS-1276](https://gendvn.atlassian.net/browse/KS-1276) | PF-3 | Public and Private Funds: no headline figures | Medium | ✓ r2 |
| [KS-1277](https://gendvn.atlassian.net/browse/KS-1277) | PF-4 | Public Funds: no Group by Asset Class / Show Funds Only | Medium | ✓ |
| [KS-1278](https://gendvn.atlassian.net/browse/KS-1278) | PF-5 | Private Funds: no Group by Asset Class / Group by Manager / Manager - Sub | Medium | ✓ |
| [KS-1279](https://gendvn.atlassian.net/browse/KS-1279) | PF-6 | Public and Private Funds: no Export Excel File | Medium | ✓ |
| [KS-1280](https://gendvn.atlassian.net/browse/KS-1280) | PF-7 | Public and Private Funds: Est Daily NAV rounded to $M | Low | ✓ |
| [KS-1292](https://gendvn.atlassian.net/browse/KS-1292) | PF-8 | Public and Private Funds, Returns view: Beta column wrong or blank | Medium | — |
| [KS-1268](https://gendvn.atlassian.net/browse/KS-1268) | FD | Fund page parity (all tabs except Fund Setup), v2 vs v1 | Story | ✓ |
| [KS-1281](https://gendvn.atlassian.net/browse/KS-1281) | FD-1 | Fund page header: Location, Hard Lockup and High Watermark missing | Medium | ✓ |
| [KS-1298](https://gendvn.atlassian.net/browse/KS-1298) | FD-2 | Fund page, Rating tab: Conviction is a 0–10 slider instead of High / Medium / Low | Medium | — |
| [KS-1269](https://gendvn.atlassian.net/browse/KS-1269) | RM | Risk Model parity, v2 vs v1 | Story | — |
| [KS-1282](https://gendvn.atlassian.net/browse/KS-1282) | RM-1 | Risk Model, Output: five risk breakdowns missing | High | — |
| [KS-1283](https://gendvn.atlassian.net/browse/KS-1283) | RM-2 | Risk Model, History: no filters, three columns, last 5 runs only | High | — |
| [KS-1284](https://gendvn.atlassian.net/browse/KS-1284) | RM-3 | Risk Model, Parameters: PE NAV Estimation Methodology missing | High | — |
| [KS-1285](https://gendvn.atlassian.net/browse/KS-1285) | RM-4 | Risk Model, Parameters: As of Date missing from Basic Settings | Medium | — |
| [KS-1270](https://gendvn.atlassian.net/browse/KS-1270) | SH | Shell and Total Endowment parity, v2 vs v1 | Story | — |
| [KS-1286](https://gendvn.atlassian.net/browse/KS-1286) | SH-1 | Total Endowment: Overview asset table missing | High | — |
| [KS-1287](https://gendvn.atlassian.net/browse/KS-1287) | SH-2 | Top bar: Owned by KS filter missing | Medium | — |
| [KS-1288](https://gendvn.atlassian.net/browse/KS-1288) | SH-3 | Total Endowment: no way to open Return (Public), Return (Private) or Liquidity | Medium | — |
| [KS-1289](https://gendvn.atlassian.net/browse/KS-1289) | SH-4 | Settings: free-text boxes instead of pre-filled dropdowns | Medium | — |
| [KS-1290](https://gendvn.atlassian.net/browse/KS-1290) | SH-5 | Headline figures: Unfunded Commitments not linked | Low | — |
| [KS-1271](https://gendvn.atlassian.net/browse/KS-1271) | MD | Cash Forecast and Equity Beta Models parity, v2 vs v1 | Story | — |
| [KS-1291](https://gendvn.atlassian.net/browse/KS-1291) | MD-1 | Equity Beta, Scenario Test: as-of time 7 hours earlier than v1 | Medium | — |

**Totals:** 7 stories · 28 bugs (9 High, 15 Medium, 4 Low). All To Do on 2026-11-30.

## 8. Open items before or during recheck

**Waiting on PO. Don't pass or fail these until PO decides:**

| Ticket | Question |
|---|---|
| PF-7 · KS-1280 | Show full-dollar NAV (as v1) or keep `$151.6M` with the full value on hover? |
| PF-3 · KS-1276 | **KS:** should the headline strip appear on Public Funds and Private Funds at all? A6 doesn't say. If it does, it uses the same global values as At a Glance |
| SH-1 · KS-1286 | Which dev ticket owns the Overview asset table, or is it out of scope? |
| PL · KS-1266 | v1's Pipeline header says 87 Pre-One Pager funds; its Dashboard says 67. Which is right? (Not a v2 bug, since v2 copies both.) |
| FS-1 · KS-1243 | Stage choices for a new fund (question on KS-1242) |

**Settled by KS, no ruling needed:** PF-1 row click opens the fund page (KS A7: *"When you click the row, it should open the Fund Screen like it currently does."*).

**Held, not filed:** the Risk Model **Scenario Testing Delete** button. [KS-1207](https://gendvn.atlassian.net/browse/KS-1207) builds it and is in Internal Testing. Recheck it under RM (KS-1269) once KS-1207 is deployed, and file a bug only if Delete is still missing.

**⚠️ Not observed by the BA. Please check where you can:**

| Ticket | What to check |
|---|---|
| PL-2 · PF-6 | Which file v1 produces for **Current Data** vs **All Data On Table** |
| PF-1 | Clicking a row on the **Private** list |
| PF-5 | Whether v1's manager rows expand to show their funds |
| SH | Upload: the options shown after a file is chosen (Replace/Merge, Current Data / All Data On Table, Sync with Dynamo) |
| MD | NET BETA IMPACT on Cash Forecast → Details; shared scenario sets seen by a second user |

## 9. Known PO notes (not bugs)

These were seen and deliberately **not** filed. Don't raise them as bugs:

- v2-only features: Returns view on the fund lists, the fund page **Overview** tab, the **Scenarios** library page, the shared scenario picker, the **Cash Balance** headline card, and **Run Model** on the Risk Output tab.
- **Model Detail** tab in Equity Beta (KS asked to remove it; PO to follow up).
- `Show More Funds (n more)` on the Pipeline list (requested in KS-1171).
- Demo panels: Performance Summary, Top Funds, Bottom Funds.

---

**Source:** BA re-baseline of v2 against v1 on 2026-11-30 (`Aloha Modernization/01_UI_Rewrite_KS-1102/V2_Parity_Rebaseline_2026-11-30.md` in the BA repo). Questions → Bình Hà Khoa.
