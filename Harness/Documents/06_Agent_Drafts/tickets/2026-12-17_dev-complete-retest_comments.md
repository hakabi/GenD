# Verification comments: Development Complete retest, 2026-12-17

**Status: posted 2026-12-17 04:17 UTC (comments 21844–21854).** Passed tickets left at Development Complete and assigned to Ly Nguyen (QA decides the next status); KS-1364 and QG-153 to quan. One comment per ticket, genre A (Verification) or C (Blocked) of `_ticket-style.md` §11. Source: `Aloha Modernization/01_UI_Rewrite_KS-1102/Dev_Complete_Bug_Retest_2026-12-17.md`.

| Ticket | Verdict | Proposed next status | Assign to |
|---|---|---|---|
| KS-1351 | PASS | Ready for UAT | — |
| KS-1352 | PASS (Save check not observed) | Ready for UAT | — |
| KS-1353 | PASS | Ready for UAT | — |
| KS-1354 | PASS | Ready for UAT | — |
| KS-1355 | PASS | Ready for UAT | — |
| KS-1356 | PASS at RFA (Memo not observed) | Ready for UAT | — |
| KS-1364 | PASS + 1 question | Leave at Development Complete | quan, for the answer |
| QG-180 | PASS | Done | — |
| QG-178 | PASS | Done | — |
| QG-153 | FAIL | In Progress | quan |
| QG-144 | BLOCKED | Leave at Development Complete | — |

QG tickets are `harness-ux`: confirm once more before the first Jira write of the session (D9).

---

## KS-1351

**PASS** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Carronade Capital Offshore, LP (176328192, saved at RFA) → Fund Setup → Fee Terms
Hurdle Status: blank → No → Yes
```
→ Blank or No: Hurdle Fixed or Relative, Hurdle Type and Ramp Type disabled and not required; Hurdle Rate hidden. Yes: all three required.

Matches v1. Changed in the form only; nothing saved. Results: `Aloha Modernization/01_UI_Rewrite_KS-1102/Dev_Complete_Bug_Retest_2026-12-17.md`.

---

## KS-1352

**PASS (UI)** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Carronade Capital Offshore, LP (176328192, RFA) → Fund Setup → Fee Terms
Hurdle Status Yes → Hurdle Fixed or Relative: Fixed → Relative → + Add index (MSCI World Growth Net TR Index (LCL))
Hurdle Status → No
```
→ Fixed: Hurdle Rate (%) required, no table. Relative: Hurdle Benchmarks table (Name, Benchmark ID, Gross Exposure, + Add index, Remove), Fixed Percentage = 0, Hurdle Rate hidden. Hurdle Status No: table read-only, other hurdle fields disabled.

⚠️ Not observed: the "Hurdle Benchmark Error" check. It runs on Save, which is frozen (Finpilot push freeze).

---

## KS-1353

**PASS** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Carronade Capital Offshore, LP (176328192, RFA) → Fund Setup → Fee Terms
Catch Up: blank → No → Yes
Performance Fee: 0 → 20
```
→ Catch Up blank or No: Catch Up %-age disabled. Yes: enabled and required. Performance Fee 0: Catch Up set to No and Crystallization to 1, both disabled. Performance Fee 20: both enabled and required again.

Matches v1. Nothing saved.

---

## KS-1354

**PASS** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Carronade Capital Offshore, LP (176328192, RFA) → Fund Setup → Liquidity
Lockup: None → Hard → Soft
```
→ None: Lockup length set to 0 and disabled; Soft Lockup Redemption Fee disabled. Hard: length required; Soft fee disabled. Soft: both required.

Matches v1. Nothing saved.

---

## KS-1355

**PASS** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Public:  Elequin Capital, LP (386570240, One Pager) → Fund Setup → Liquidity Type set to Drawdown in the form; stage 2, then 3
Private: Primus Capital Fund X, LP (490078720, saved at Memo) → Fund Setup
Step Up / Down During, Step Up / Down After, Stepup Carry: blank → No → Yes
```
→ Blank or No: step rates, fee floors and Stepup Carry % disabled on both tabs. Yes: enabled; at Memo the two floors and Stepup Carry % are required.

Matches v1 on both tabs. Nothing saved.

---

## KS-1356

**PASS at RFA** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Carronade Capital Offshore, LP (176328192, saved at RFA) → Fund Setup → Classification
```
→ Lowest Level Sub-Asset Class disabled, no `*`.

⚠️ Not observed: a public fund saved at Memo. None is at Memo on the lab now (Leonid has left Memo). Switching Elequin to 3 - Memo in the form leaves the field editable, and v1 does the same, so that is parity.

---

## KS-1364

**PASS, one question** · v2 lab `main-6MJR7TKI.js` · Chrome (Claude in Chrome) · 2026-12-17

```
Shamrock Capital Advisors → Shamrock Capital Growth Fund IV LP (296, Solovis) → Fund Setup
Pipeline Link; then Fund List → Shamrock Capital Growth Fund II, L.P. → Pipeline Link
```
→ Fund List shows the manager's 4 funds; picking one opens it. On Fund IV, Pipeline Link opens its pipeline record (63394816, R - Redeeming), where the link is disabled. On Fund II (292) the link is enabled and clicking it opens nothing.

**Question:** your comment says the link is disabled for a non-pipeline record. Should Fund II show it disabled?

---

## QG-180

**PASS** · live Harness, build not shown in the UI · Chrome (Claude in Chrome) · 2026-12-17

```
GET https://qops-harness.lab.gend.vn/api/quests/queue?limit=100
https://qops-harness.lab.gend.vn/requests/REQ-93
```
→ 100 requests from 4 submitters: 0 duplicate keys, 0 empty keys. `/requests/REQ-93` opens REQ-93 (13 cases); it showed "not found" on 2026-10-23.

---

## QG-178

**PASS** · live Harness, build not shown in the UI · Chrome (Claude in Chrome) · 2026-12-17

```
GET https://qops-harness.lab.gend.vn/api/quests/queue?limit=100   → work_outcome by cases_count
https://qops-harness.lab.gend.vn/requests/REQ-114
```
→ `cases_count` 1 → "1 case created" on every such request; 10 → "10 cases created"; 13 → "13 cases created". REQ-114 header and list row read "1 case created".

---

## QG-153

**FAIL** · live Harness, build not shown in the UI · Chrome (Claude in Chrome) · 2026-12-17

```
/requests · My requests · Show 100 → 5 → 20
/requests · All requests · Show 20 → 100
```
→ Each change sends `GET /api/quests/queue?limit=<new>` with no page reload. Lowering Show updates the list at once. Raising it does not: the list stays at 3 rows (then 20) under a banner "10 new requests — show" ("80 new requests — show"). The rows appear only after the banner is clicked.

The stale-limit cause is fixed, but the banner now holds the rows back, so the list still does not reflect the choice right away.

---

## QG-144

**BLOCKED** · live Harness · 2026-12-17

Cannot verify: no failed Aloha run since the 07-23 fix has a failure screenshot. REQ-107 (Sep 4) says "No screenshot was captured for this failed run", though its log targets `https://aloha.conceptia.com`. REQ-100, 101 and 106 failed before Playwright ran.

**Unblocks when:** an Aloha request fails inside Run Playwright. **Owner:** QA, by submitting one. **Gate for:** closing QG-144.
