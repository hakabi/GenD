# Retest: bugs back with BA as Development Complete, 2026-12-17

**Scope:** 7 Aloha v2 Fund Setup bugs (KS-1351–1356, KS-1364) on the v2 lab, and 4 Harness bugs (QG-144, QG-153, QG-178, QG-180) on the live Harness. **No Save** on any Aloha site (Finpilot push freeze). Form edits were discarded by reloading.
**v2:** `aloha-v2.lab.gend.vn`, build **`main-6MJR7TKI.js`** (new since `main-MBPUWBZ7.js` on 12-16) · **v1:** `workbench-app.lab.gend.vn`, used only for one comparison · **Harness:** `qops-harness.lab.gend.vn`

## Verdict

**8 pass, 1 partial pass, 1 fail and 1 can't be verified.** All six Fund Setup conditional-rule fixes behave as v1. KS-1364 works but has one open point. QG-153 is only half fixed.

| Ticket | Result | What was seen |
|---|---|---|
| KS-1351 FT-U1 hurdle fields | ✅ Pass | Hurdle Status blank or No: Fixed/Relative, Type and Ramp Type disabled, not required; Hurdle Rate hidden. Yes: all three required |
| KS-1352 FT-U2 Hurdle Benchmarks | ✅ Pass (UI) | Relative: table (Name, Benchmark ID, Gross Exposure, + Add index, Remove) and Fixed % = 0; Rate hidden. Fixed: Rate shown and required, no table. Hurdle Status No: table read-only. **Save-time "Hurdle Benchmark Error" not tested** (freeze) |
| KS-1353 FT-U3 Catch Up % | ✅ Pass | Catch Up blank or No: Catch Up % disabled. Yes: enabled and required. Performance Fee 0: Catch Up → No and Crystallization → 1, both disabled |
| KS-1354 FT-U4 Lockup | ✅ Pass | None: length = 0 and disabled, Soft fee disabled. Hard: length required, Soft fee disabled. Soft: both required |
| KS-1355 FT-U5 Step Up/Down, Stepup Carry | ✅ Pass | Public (Elequin, set to Drawdown in the form) and Private (Primus, saved at Memo): blank or No disables step rate, fee floor and Stepup Carry %. Yes enables them; at Memo the floors and Stepup Carry % become required |
| KS-1356 FT-U6 Lowest Level lock | ✅ Pass, RFA only | Locked on Carronade (saved at RFA). **No public fund is saved at Memo on the lab now**, so Memo is untested. Switching Elequin to Memo in the form leaves it editable, **the same as v1** |
| KS-1364 FT-PV1 Fund List, Pipeline Link | ⚠️ Pass, 1 question | Shamrock: Fund List shows the manager's 4 funds; picking one opens it. Pipeline Link opens the same fund's pipeline record (Redeeming), where the link is greyed out. **On Fund II (no pipeline record) the link stays enabled and does nothing** |
| QG-180 REQ keys unique | ✅ Pass | 100 requests, 4 submitters: no duplicate keys. REQ-93, which showed "not found" before, now opens its request (13 cases) |
| QG-178 "1 cases created" | ✅ Pass | Every single-case request reads "1 case created"; multi-case requests read "13 cases created", "10 cases created" |
| QG-153 Show limit without reload | ❌ Fail, half fixed | Lowering Show (100 → 5) updates the list at once. Raising it (5 → 20, 20 → 100) refetches without a reload, but **the extra rows stay behind a "10 new requests — show" / "80 new requests — show" banner** until clicked |
| QG-144 failure screenshot is the wrong site | ❓ Can't verify | No failed browser run since the 07-23 fix has a screenshot. REQ-107 (Sep 4) says "No screenshot was captured". REQ-100/101/106 failed at git checkout, before Playwright, and their panel stays on "Loading screenshot…". REQ-107's log shows Playwright now logs in to `aloha.conceptia.com` correctly |

## Recommended next step

- **Close or move to UAT:** KS-1351, 1353, 1354, 1355, QG-178, QG-180.
- **Close with a note:** KS-1352 (Save check waits for the freeze) and KS-1356 (Memo waits for a public fund saved at Memo).
- **Ask dev on KS-1364:** should Pipeline Link be disabled for a fund with no pipeline record, as their comment says?
- **Back to dev, QG-153:** raising Show should add the rows directly, not raise the "new requests" banner.
- **QG-144:** needs one fresh Aloha run that fails inside Playwright. That means submitting a Harness request, so it wasn't done here.

## Observations outside these tickets

- **Carronade (RFA):** the header shows Management Fee 2% and Performance Fee 0%, but every Fee Terms field in the form is empty.
- **Primus (Private, saved at Memo):** Lowest Level is now locked, as v1 does. Tracking Error is still editable and required (PV-3, not filed).
- **Shamrock Fund II (Solovis 292):** the Fund Setup form opens empty, even Fund Manager and Fund Name, whether reached from Fund List or by URL.

---

## Appendix A: Test funds

| Fund | v2 route | Saved stage | Used for |
|---|---|---|---|
| Carronade Capital Offshore, LP | `/funds/public/176328192?source=pipeline&pipeline=d39380fc-…` | 4 - RFA, General | KS-1351–1354, KS-1356 |
| Elequin Capital, LP | `/funds/public/386570240?source=pipeline&pipeline=a3b5f947-…` | 2 - One Pager, General | KS-1355 (Drawdown set in the form), KS-1356 in-form Memo; v1 comparison |
| Primus Capital Fund X, LP | `/managers/006060ca-…/funds/490078720?source=pipeline&pipeline=012e8ade-…` | 3 - Memo, Drawdown (Private) | KS-1355 at saved Memo, KS-1364 |
| Shamrock Capital Growth Fund IV LP | `/managers/Shamrock%20Capital%20Advisors/funds/296?source=solovis` | R - Redeeming | KS-1364 |

Leonid Credit Income Fund (846153728), the Memo public fund from 12-15, is no longer at Memo in the pipeline. Opening it without a pipeline id gives an empty form.

## Appendix B: Raw reads, v2 lab

Controls were set in the form only and read by script (label `*` = required). Format: field · state · value.

**KS-1351/1352, Carronade**
- Hurdle Status blank / No: Fixed or Relative DISABLED · Hurdle Type DISABLED · Ramp Type DISABLED · Hurdle Rate not rendered
- Yes: Fixed or Relative \* · Hurdle Type \* · Ramp Type \*
- Yes + Fixed: Hurdle Rate (%) \* shown · no Fixed % · no table
- Yes + Relative: Fixed Percentage on Top of Index Return (%) = "0" · Hurdle Benchmarks table · Hurdle Rate not rendered
- Added MSCI World Growth Net TR Index (LCL), `NLDGWI Index.LOCAL`: row with Gross Exposure input (0.0) and Remove
- Then Hurdle Status No: Fixed/Relative, Type, Ramp, Fixed % DISABLED; table read-only (no Add index, no Remove, exposure as text)

**KS-1353, Carronade**
- Catch Up blank: Catch Up %-age DISABLED · No: DISABLED · Yes: Catch Up %-age \* enabled
- Performance Fee 0: Catch Up DISABLED "No" · Catch Up % DISABLED · Crystallization DISABLED "1"
- Performance Fee 20: Catch Up \* enabled · Crystallization \* enabled

**KS-1354, Carronade**
- None: Lockup length DISABLED "0" · Soft fee DISABLED
- Hard: length \* enabled · Soft fee DISABLED
- Soft: length \* · Soft fee \*
- Blank (not in the v1 table): length \* and Soft fee \* enabled

**KS-1355**
- Elequin, Drawdown, One Pager: During/After No or blank → Step Rate and Floor DISABLED. Yes → enabled, not required. Stepup Carry No or blank → Stepup Carry % DISABLED. Yes → enabled
- Elequin, Drawdown, Memo (in the form): all Yes → Floor During \*, Floor After \*, Stepup Carry % \*. All No → all DISABLED
- Primus, saved Memo: as loaded, all six DISABLED. All Yes → Floors \* and Stepup Carry % \*. All No → DISABLED

**KS-1356**
- Carronade RFA: Lowest Level Sub-Asset Class DISABLED "Event Driven", no `*`
- Elequin, stage set to 3 - Memo in the form: Lowest Level \* enabled. v1, same action (toast `ConfigField: Memo_ALL`): Lowest Level \* enabled

**KS-1364**
- Primus: Fund List = [Primus Capital Fund X, LP] · Pipeline Link disabled (already on the pipeline record)
- Shamrock 296: Fund List = [Growth Fund II, Growth Fund III, Growth Fund IV, Content Fund I] · Pipeline Link enabled → opened `/managers/ad290a14-…/funds/63394816?source=pipeline&pipeline=6b4c3c50-…`, Fund Name "Shamrock Capital Growth Fund IV LP", stage R - Redeeming, Pipeline Link disabled there
- Fund List → Growth Fund II: opened `/funds/292?source=solovis`. Form empty. Pipeline Link enabled; clicking it opened nothing

## Appendix C: Raw reads, Harness

- `GET /api/quests/queue?limit=100`: 100 parents (REQ-94 and REQ-707 among them), 0 null keys, 0 duplicates. Submitters: 4. Date range 2026-07-31 to 2026-10-27.
- `work_outcome` values: cases_count 1 → "1 case created" · 13 → "13 cases created" · 10 → "10 cases created".
- `/requests/REQ-93` → REQ-93, 13 cases, nguyenhoangly103. `/requests/REQ-114` → 1 case created.
- QG-153, same page, no reload (window marker kept): Show 5 → requests `limit=5` ×2, list 3 rows (My requests). Show 20 → `limit=20` ×2, list still 3 rows plus banner "10 new requests — show"; after the click, 13 rows. All requests + Show 20 → 20 rows. Show 100 → `limit=100`, list 20 rows plus banner "80 new requests — show". Filter set back to My requests, Show 100.
- QG-144: REQ-107 Run Playwright failed Sep 4 03:25 PM, exit 1; log `[aloha-login] Target URL: https://aloha.conceptia.com`; Failure screenshot: "No screenshot was captured for this failed run." REQ-100 (Aug 17) and REQ-106 failed at Commit & open PR (`branch_checkout_failed`); REQ-101 failed at Migrate step automation. Their screenshot panel stayed on "Loading screenshot…".
