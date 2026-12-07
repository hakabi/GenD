# Claude Code Session Handoff — Aloha v2 parity review (KS-1241), 2026-11-30 → 2026-12-01

> **Epic:** [KS-1241](https://gendvn.atlassian.net/browse/KS-1241) · **Sessions:** 2026-11-30 and 2026-12-01 · **BA:** Bình Hà Khoa via Claude Code desktop
> **v1** = `workbench-app.lab.gend.vn` (reference) · **v2** = `aloha-v2.lab.gend.vn` (under test) · sandboxes only
> **Before this session:** Fund Setup (story KS-1242, bugs FS-1 … FS-6) was already filed. This session covered every other section.

---

## 1. What this session did

| # | Work | Result |
|---|---|---|
| 1 | Re-baselined every v2 section against v1 | `V2_Parity_Rebaseline_2026-11-30.md` (this folder) |
| 2 | Drafted, then filed, 6 stories + 20 bugs under KS-1241, all assigned to the BA | KS-1266 … KS-1291 · drafts in `Harness/Documents/06_Agent_Drafts/tickets/2026-11-30_ks-1241-section-parity_drafts.md` |
| 3 | Filed 2 more bugs found while making mockups | **KS-1292** PF-8 (Returns view Beta) · **KS-1298** FD-2 (Conviction scale) |
| 4 | Added mockups (PNG attachment + pointer comment) | PL, PF, FD and RM stories and all their bugs · see §4 |
| 5 | QA guide for the epic | `KS-1241_QA_Guide_r4.md` attached to KS-1241 (earlier r1–r3 deleted from Jira) |
| 6 | Corrected PF-3 (KS-1276) to KS answer A6 | Headline figures are **global**, not re-scoped per list; severity High → Medium |
| 7 | Posted PO question on KS-1266 | Pre-One Pager count: header 87 vs Dashboard 67 (comment 21484) |

## 2. BA rulings this session — keep applying them

1. **UI first:** check that controls and fields exist, plus one value check per screen. Panels badged *Demo only* are skipped (dev is still building them).
2. **KS-approved redesigns and v2-only features are PO notes, not bugs.**
3. **BA account only**; no multi-role testing yet.
4. **KS answers override v1 parity.** A6 (*"Should remain the same regardless of what screen you are on."*) and A7 (*"When you click the row, it should open the Fund Screen like it currently does."*) are already applied.
5. **Every ticket is filed under KS-1241 and assigned to Bình Hà Khoa.** Each bug starts with `**Severity:**`, because KS has no Priority field on create.
6. Mockups are uploaded as attachments. When one is replaced, upload an `_r2` and delete the old file **only after the BA confirms**.

## 3. Ticket map (all To Do, 2026-12-01)

| Code | Story | Bugs |
|---|---|---|
| FS Fund Setup | KS-1242 | KS-1243, 1244, 1246, 1260, 1261, 1262 (earlier session) |
| PL Pipeline | [KS-1266](https://gendvn.atlassian.net/browse/KS-1266) | KS-1272 PL-1 `[object Object]` (H) · KS-1273 PL-2 export (M) |
| PF Public/Private lists | [KS-1267](https://gendvn.atlassian.net/browse/KS-1267) | KS-1274 PF-1 row click (H) · 1275 PF-2 Commitment/Unfunded (H) · 1276 PF-3 headline (M) · 1277 PF-4 Public modes (M) · 1278 PF-5 Private modes (M) · 1279 PF-6 export (M) · 1280 PF-7 NAV rounding (L) · **1292** PF-8 Beta column (M) |
| FD Fund page | [KS-1268](https://gendvn.atlassian.net/browse/KS-1268) | KS-1281 FD-1 header fields (M) · **1298** FD-2 Conviction (M) |
| RM Risk Model | [KS-1269](https://gendvn.atlassian.net/browse/KS-1269) | KS-1282 RM-1 Output blocks (H) · 1283 RM-2 History (H) · 1284 RM-3 PE NAV (H) · 1285 RM-4 As of Date (M) |
| SH Shell / Total Endowment | [KS-1270](https://gendvn.atlassian.net/browse/KS-1270) | KS-1286 SH-1 Overview table (H) · 1287 SH-2 Owned by KS (M) · 1288 SH-3 Return/Liquidity links (M) · 1289 SH-4 Settings (M) · 1290 SH-5 Unfunded link (L) |
| MD Cash Forecast + Equity Beta | [KS-1271](https://gendvn.atlassian.net/browse/KS-1271) | KS-1291 MD-1 as-of time 7 h early (M) |

**Totals:** 7 stories · 28 bugs (9 High, 15 Medium, 4 Low). Every bug carries `relates to` links to its owning KS-1102 dev ticket.

## 4. Mockups — what is attached where

| Ticket(s) | Attached | Source folder (`Harness/Documents/06_Agent_Drafts/mockups/…`) |
|---|---|---|
| KS-1266, 1272, 1273 | story + PL-1 + PL-2 | `2026-11-30_ks-1266-pipeline/` |
| KS-1267 | A + B `_r2` (public / private target) | `2026-11-30_ks-1267-portfolio/` |
| KS-1274 … 1280 | one each (1274, 1276 as `_r2`); 1277 and 1278 also have a **Returns-view** mockup | same |
| KS-1268, 1281, 1298 | story + FD-1 + FD-2 | `2026-12-01_ks-1268-fund-page/` |
| KS-1269, 1282 … 1285 | story + RM-1 … RM-4 | `2026-12-01_ks-1269-risk-model/` |
| **Not yet** | SH (KS-1270, 1286–1290), MD (KS-1271, 1291), PF-8 (KS-1292) | — |

Render recipe: headless Chrome `--screenshot` of the HTML. Upload in the user's Chrome: Jira ticket → the hidden `media-picker` file input → `file_upload`.

## 5. Open items for the next session

| # | Item | Owner | Next step |
|---|---|---|---|
| 1 | **PF-3 · KS-1276**: should the headline strip appear on Public / Private Funds at all? | **KS** | A6 doesn't say. Ask before dev builds |
| 2 | **PF-7 · KS-1280**: full-dollar NAV or rounded + hover? | PO | Two options in the mockup |
| 3 | **SH-1 · KS-1286**: no owning dev ticket for the v1 Overview asset table | PO | Assign or rule out of scope |
| 4 | **PF-5 · KS-1278**: how do returns roll up to a manager row? | PO | Suggested NAV-weighted |
| 5 | **PF-8 · KS-1292**: v1 has two Private Equity betas (Overview 1.18, Scenario Test 1.227) | PO | Pick the source |
| 6 | **FD-2 · KS-1298**: keep v1's High/Medium/Low, or the slider with a mapping? | PO | Also check how v1 stores Conviction (list shows 10.0) |
| 7 | **KS-1266**: Pre-One Pager 87 vs 67 | PO | Question already posted |
| 8 | KS-1241 Sequence line | BA | Proposed: FS → PL → PF → FD → RM → SH → MD. Not edited yet |
| 9 | Risk Scenario Testing **Delete** button | dev | Built in KS-1207. Recheck under KS-1269 when deployed; file only if still missing |
| 10 | Mockups for SH, MD, PF-8 | BA / Claude | Same pattern as §4 |
| 11 | ⚠️ Not yet observed | QA / BA | Export file contents (PL-2, PF-6) · Upload options after file pick (SH) · Private list row click (PF-1) · v1 manager rows expand? (PF-5) · NET BETA IMPACT and shared scenario sets (MD) · Location/Hard Lockup with real data (FD-1) |
| 12 | Commit this session's files | BA | Nothing is committed (see §7) |

## 6. Findings checked and dropped — don't re-raise

* **BM FYTD = FYTD on private rows:** v1's chart shows identical Return and Benchmark for Private Equity and Real Assets, so it's v1's convention.
* **No Risk input on the Equity row** (Risk Parameters): v1 has the same.
* **`Show More Funds` on Pipeline:** KS-1171 asked for it.
* **Run Model on the Risk Output tab:** in KS-1112's scope.
* **Blank Beta on private fund rows:** v1 has no fund-level private beta. Only the group rows are in PF-8.

## 7. Environment notes

* **Sessions expire.** On 2026-12-01 both v1 ("Session Expired") and v2 (`/sign-in-error`) had logged out. v1 re-signed silently via *Login with Microsoft Account*. **v2 was not re-signed**; the BA must sign in to v2 before the next live check.
* Sandbox data moves daily (e.g. ACK NAV 151.6M → 153.1M), so mockups state their read date.
* Atlassian MCP connector is on the **deprecated v1 endpoint** (removal 2027-03-01). Reconnect it via `https://mcp.atlassian.com/v2/mcp`.
* Assignee on KS-1241, KS-1267 and KS-1274 was changed to **Ly Nguyen** by someone else after filing.
* **Uncommitted files from this session:**
  * `Aloha Modernization/01_UI_Rewrite_KS-1102/`: `V2_Parity_Rebaseline_2026-11-30.md`, `KS-1241_QA_Guide*.md`, this handoff
  * `Harness/Documents/06_Agent_Drafts/tickets/2026-11-30_ks-1241-section-parity_drafts.md`
  * `Harness/Documents/06_Agent_Drafts/mockups/2026-11-30_ks-1266-pipeline/`, `2026-11-30_ks-1267-portfolio/`, `2026-12-01_ks-1268-fund-page/`, `2026-12-01_ks-1269-risk-model/`

## 8. Key references

| What | Where |
|---|---|
| Section-by-section differences | `V2_Parity_Rebaseline_2026-11-30.md` |
| Ticket drafts, archives of edited descriptions, filing notes | `…/tickets/2026-11-30_ks-1241-section-parity_drafts.md` |
| QA guide (codes, recheck steps, verdict template) | `KS-1241_QA_Guide.md` (= r4 on Jira) |
| KS 24 Aug answers (A1 … D2) | `Aloha_vs_V1_vs_V2_Comparison.md` line 50+ · Confluence FINDS page 553943043 |
| Ticket house style | `.claude/context/_ticket-style.md` |
