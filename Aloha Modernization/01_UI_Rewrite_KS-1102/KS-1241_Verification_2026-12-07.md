# KS-1241 — BA verification of Development Complete bugs · 2026-12-07

v2 sandbox `aloha-v2.lab.gend.vn` vs v1 sandbox `workbench-app.lab.gend.vn`. Read-only unless stated. Nothing saved.

**Rule applied:** PASS → verdict comment + assign Ly Nguyen. FAIL / PARTLY → verdict comment + assign quan + move to In Progress. A criterion that needs a write (Save, Apply, stage move) is marked ⚠️ Not observed and held for the BA.

## Verdicts

| Key | Code | Verdict | Action | Note |
|---|---|---|---|---|
| KS-1272 | PL-1 | PASS | Ly | Done earlier today |
| KS-1273 | PL-2 | PASS | Ly | Done earlier today |
| KS-1274 | PF-1 | PASS | Ly | Done earlier today |
| KS-1298 | FD-2 | PARTLY | quan, In Progress | Comment 21589; recheck after fix 21614 → still PARTLY, comment 21616. ★ Rate dialog has no empty Conviction |
| KS-1275 | PF-2 | PASS | Ly | Comment 21590. Two managers show `—` vs v1 `0` |
| KS-1277 | PF-4 | PASS | Ly | Comment 21591 |
| KS-1278 | PF-5 | PASS | Ly | Comment 21592 |
| KS-1279 | PF-6 | PASS | Ly | Comment 21594 PARTLY; recheck after fix 21613 → PASS, comment 21621. Headers = v1 |
| KS-1280 | PF-7 | PASS | Ly | Comment 21593 |
| KS-1281 | FD-1 | PASS | Ly | Comment 21595. Location / Hard Lockup blank in both apps |
| KS-1286 | SH-1 | PASS | Ly | Comment 21596. Add Filter omitted (inert in v1); PO to accept |
| KS-1287 | SH-2 | PASS | Ly | Comment 21597 |
| KS-1288 | SH-3 | PASS | Ly | Comment 21598 |
| KS-1289 | SH-4 | PASS | Ly | Comment 21599. Apply not observed |
| KS-1290 | SH-5 | PASS | Ly | Comment 21600 |
| KS-1291 | MD-1 | PASS | Ly | Comment 21601 |
| KS-1282 | RM-1 | PASS | Ly | Comment 21602 |
| KS-1283 | RM-2 | PASS | Ly | Comment 21603 |
| KS-1284 | RM-3 | PASS | Ly | Comment 21604. Save Params / Run not observed |
| KS-1285 | RM-4 | PASS | Ly | Comment 21605 |
| KS-1292 | PF-8 | PASS | Ly | Comment 21617. PO decided 2026-12-04 (comment 21568): Overview source. Earlier "held" missed that decision |
| KS-1243 | FS-1 | PASS | Ly | Comment 21606. Read-only `1 - Pre-One Pager` shown; save at that stage not observed |
| KS-1244 | FS-2 | PASS | Ly | Comment 21607 PARTLY; recheck after fix 21615 → PASS, comment 21619 |
| KS-1246 | FS-3 | PASS | Ly | Comment 21608 PARTLY; recheck after fix 21618 → PASS, comment 21620. Email required per BA decision 2026-11-26 |
| KS-1260 | FS-4 | PASS | Ly | Comment 21609. Stage menu identical to v1; move not observed |
| KS-1262 | FS-6 | PASS | Ly | Comment 21610. Fund List + Add Fund present; duplicate-name / Save not observed |

## Evidence

Per-ticket observations, appended as each is checked.

### KS-1275 PF-2
- Commitment and Unfunded after NAV in Returns and Ratings, all three groupings.
- Asset-class group totals identical to v1. Group by Manager: 156 rows identical except Kamehameha Schools and Pershing LLC (`—` in v2, `0` in v1).

### KS-1277 PF-4
- Show Funds Only: 75 funds, no group rows, opens sorted by name; NAV sorts both ways across all funds. Expand All disabled; mode persists into Ratings.

### KS-1278 PF-5
- Three modes present; group totals identical to v1 in each. v2 adds a parent manager row above sub rows (v1 flat `Manager - Sub`). Sequoia parent 453.6M vs subs 445.7M also in v1.

### KS-1279 PF-6
- Public Ratings file: 16 columns, same order as v1, all headers renamed to on-screen short labels. Rows 87 vs v1 88 (v1 group row "Oasis with JPY Hedge" 478,826,865 missing from v2 list and export — list gap, not export defect).
- Private, Manager - Sub, All Data On Table: v1 `163` rows × 19 cols (includes a blank `" "` column); v2 `705` rows × 18 cols. v2 writes every tree row incl. funds; v1 writes list-level rows only. Headers renamed as Public, plus Track Record → TR, Overall Rating → Total Rating.
- v2 file name: `Private Funds_2026-12-07-11-07-35_AllTable.xlsx`.

### KS-1280 PF-7
- Full dollars on both lists; ACK `151,583,472` = v1.

### KS-1292 PF-8
- Public fund rows: ACK 0.702, 59 North 0.317, Altimeter 1.190, Encompass 0.000, RA Capital 1.170 — all = Equity Beta Model / v1 Scenario Test. Private fund rows blank.
- Group rows v2: Absolute Return 0.307, Public Equities 0.865, Private Equity 1.177, Buyout and Growth Equity 1.043, Venture Capital 1.219, Distressed and Credit 0.923, Real Assets 0.921.
- v1 Overview: 0.31 / 0.87 / 1.18 / 0.92 — matches. v1 Scenario Test (ticket's example): PE 1.227, VC 1.288, Buyout 1.055 / 1.014, Distressed 0.921 — does not match. Ticket Notes already ask PO which source.

### KS-1281 FD-1
- v2 `/funds/public/744?source=solovis` facts strip: Equity Hedge · Location — · Hard Lockup — · High Watermark Y · Mgmt 1.5% · Perf 18% · 11/01/2005 · 09/30/2021. v1 header identical, Location / Hard Lockup blank.
- Old deep link `/reports/public-fund/744/solovis` now lands on a blank page (route renamed).
- Alpha Europe Long Only (728118272): Hard Lockup `No` in both apps — a real value, not mentioned in comment 21595.

### KS-1286 SH-1
- `/dashboard` Asset Overview vs v1 `#/endowment` Overview: 11 columns, 7 asset rows, 3 policy rows; every cell identical except Fixed Income beta `-0.07` vs `(0.07)`.
- Current Data export: v2 `Total Endowment_2026-12-07-11-12-27_CurrentTable.xlsx`, 11×11, same values as v1 file; v2 negatives `(0.6%)`, v1 `-0.6%`; v2 `100.0%`/`0.0%`, v1 `100%`/`0%`.
- v1 Add Filter clicked: no panel, no overlay, table unchanged.

### KS-1287 SH-2
- Query `Sequoia`. v2 unticked 115 funds → ticked 33 (Sequoia Capital 32, HongShan 1). v1 unticked 11 entities → ticked 3 (HongShan S, Sequoia Capital S, Sequoia Capital P). Both reset to unticked afterwards.

### KS-1288 SH-3 / KS-1290 SH-5
- djb2 of full href, v2 anchors vs v1 (`window.open` hook for tabs, anchor for Unfunded): Unfunded `8c8ba43`, Liquidity `6ffaf55d`, Return (Public) `2a54f99c`, Return (Private) `96da0f60` — all equal. v2 links `target=_blank`.

### KS-1289 SH-4
- v2: 3 selects, required, values FTSE 3 Month T-Bill Index / Russell 1000 TR Quality Index / MSCI World Value Net TR Index (USD); 253 options each, sorted-list hash `61edb9cb`.
- v1: same three values; Cash Index suggestions 252, + current pick → hash `61edb9cb`. Both dialogs cancelled.

### KS-1291 MD-1
- Scenario Test as-of `12/04/2026 16:01 HST` in both; v1 header `December 04, 2026 16:01 HST`. Prior Day Comparison `12/03/2026 05:01 HST` in both.

### KS-1282 RM-1
- Run 2026-12-04 07:20 HST in both. Normalised row hashes (10 rows each): by Index `d5546ba6`, by Region `6ae1b153`, by Manager `2efd363d` — identical. Allocation chart labels identical. Past run 2026-11-27: by Index `511abdcb`, by Manager `46aac66c` in both.

### KS-1283 RM-2
- Default From/To 11/27/2026 → 12/07/2026 both; 6 runs both. From 11/01: 22 runs both (12/04 … 11/04). v2 Run mode Scenario Testing 0, Regular 22, Only Owner 0, Clear → 6 / All / unticked / default range.

### KS-1284 RM-3 / KS-1285 RM-4
- v2 `#risk-model-pe-nav-method` = Original, options Original / Adjusted; v1 PE NAV Method = Original.
- Basic Settings both: As of Date * · Benchmark As of Date (no *) · Cash Index *; both dates 12/07/2026 in both apps. Nothing saved or run.

### KS-1243 FS-1
- v2 Fund Setup → Pipeline shows stage `1 - Pre-One Pager`, read-only (criterion 2 met). Dev comment says all six stages are offered — the dialog does not show that.
- Criterion 1 (fund saved at Pre-One Pager, appears in that `/pipeline` group) needs a Save: not observed.

### KS-1244 FS-2
- Pipeline tab: Emerging Markets Growth Equity → Asset Class Private Equity, L1 Buyout and Growth Equity, L2 Growth Equity (matches v1).
- Modeling (Public) tab: no Asset Class / L1 / L2 fields. v1 shows all three, marked `*`.

### KS-1246 FS-3
- Pipeline: Primary Contact has no `*` (v1 `Primary Contact: First, Last *`); Primary Contact Email no `*`.
- Modeling (Public): required asset fields absent (see KS-1244).
- Save-with-empty-field message not observed.

### KS-1260 FS-4
- v2 stage menu on Alpha Europe Long Only: 0 Back Burner · 1 Pre-One Pager ★ · 2 One Pager · 3 Memo (disabled) · 4 RFA (disabled) · T Turned Down. v1 menu read today: identical. Menu closed with Escape; no move.

### KS-1262 FS-6
- Modeling → Private: Fund List, `Fund Name 1 *`, Add Fund disabled until name filled. Section title "Private Equity Information" missing (cosmetic).
- Duplicate-name refusal and Save not observed. Both dialogs cancelled.

### New finding — raised as KS-1313 PF-9
- Seen during KS-1279: v2 Public list and export lack v1 group row "Oasis with JPY Hedge" (478,826,865).
- Re-checked 2026-12-07, Group by Asset Class. v1: group row under Public Equities, after Non-US Developed Equity; children Non-US DE FX Futures (24,207,065) and Oasis Japan Strategic Fund Offshore Feeder Ltd 503,033,931. Non-US Developed Equity 978,081,093 = its five funds 499,254,228 + group 478,826,865.
- v2 (Expand All): no group row; both members listed directly under Non-US Developed Equity (978,081,093). FX Futures shows as `-24,207,065` with star and fund link.
- Filed Medium, labels aloha / aloha-v2 / portfolio / v2-parity; Jira default-assigned quan, To Do.

### KS-1292 PF-8 — resolved
- Comment 21568 (2026-12-04, relayed by quan): PO chose the Overview list's source for group rows; Scenario Test must not affect the lists. v2 matches that source at v1's 2 decimals. PASS, assigned Ly.

### KS-1298 FD-2 — recheck of fix 21614
- v2 Rating tab `#rating-conviction`: options (empty) / High / Medium / Low; ACK value High; fund 463 empty.
- v2 Team Rating History Conviction column = v1 popup Team Rating History: fund 463 2023 5.9, 2022 4.0; ACK 2026 10.0, 2024 10.0, 2022 6.1.
- v2 list ★ Rate dialog `#rating-dialog-conviction`: High / Medium / Low only. ACK opens High; 59 North (unrated) opens **Low**. v1 dialog offers empty.
- No Save in either app; dialogs closed with Close.

### KS-1244 FS-2 — recheck of fix 21615
- v2 Modeling (Public): `Asset Class *`, `Fund Sub Asset Class Level 1 *`, `Fund Sub Asset Class Level 2 *`, all `readOnly`.
- Picks, v2 = v1: Equity Hedge → Absolute Return / Equity Hedge / Equity Hedge; US Growth Equity → Private Equity / Buyout and Growth Equity / Growth Equity. v2 also: Emerging Markets Buyout → PE / Buyout and Growth Equity / Buyout; Non-US Developed Equity → Public Equities / Non-US Developed Equity ×2.
- Modeling (Private): derived fields absent, as v1. Both dialogs cancelled.

### KS-1246 FS-3 — recheck of fix 21618
- v2 Pipeline: Fund Manager *, Primary Contact *, Primary Contact Email *, Fund Name *, Fund Liquidity Type *, Lowest Level Sub-Asset Class *, Primary Responsible *.
- v1 Pipeline at 1 - Pre-One Pager: Primary Contact Email not marked. v2 requires it per BA decision 2026-11-26 (ticket description).
- Save refusal not observed.

### KS-1279 PF-6 — recheck of fix 21613
- v2 `Public Funds_2026-12-07-13-20-19_AllTable.xlsx` (Ratings, by Asset Class): 87 rows × 16: Asset | Est Daily NAV | Edge Rating | Org Rating | TR Rating | Total Weighted Rating | Conviction | Tracking Error | Gross Manager IR | Gross Manager Alpha | Risk Adj Strategy Alpha | Gross Total Alpha | Fees | Liquidity Cost | Net Total Alpha | Net IR.
- v2 `Private Funds_2026-12-07-13-20-37_AllTable.xlsx` (Ratings, by Asset Class): 551 rows × 18: Asset | NAV | Commitment | Unfunded | Edge | Org | Track Record | Overall Rating | Conviction | … | Net IR.
- v1 `Private Fund_2026-12-07-06-21-18_AllTable.xlsx` (by Asset Class): 182 rows × 19, same headers plus a blank column after Track Record.
