# KS-1311 — Jira comment draft: live v2 findings (2026-12-14)

Genre B (cycle verdict). Not posted. Paste the block below into KS-1311.

---

**NOT READY: 5 issues, and P1 blocks sign-off.** The shared-scenario UI is live and mostly matches the design. The save rule does not.
Sandbox `aloha-v2.lab.gend.vn` · bundle `main-NAHL6T2V.js` · Chrome · 2026-12-14
Full report: `Aloha Modernization/01_UI_Rewrite_KS-1102/KS-1311_Retest_2026-12-14.md` §8

| # | Finding | Evidence |
|---|---|---|
| P1 | **Two save rules on one shared scenario.** Cash Forecast waits for Save Flows. On Risk, adding, cloning or removing a fund and picking a benchmark write to the scenario at once, with no Unsaved flag, no confirm and no revision check. Everyone it is shared with sees the change straight away. | Risk → + Add flow on Bi Haka C3. After a reload the library showed 3 flows and "Edited Dec 14". |
| P2 | The warning is wrong: "may not be kept after the page reloads". The Risk add **was** kept. | Add flow dialog and Risk footer |
| P3 | Unsaved Cash Forecast rows are dropped with no prompt when another screen opens. | Added 3 rows, opened Equity Beta: the saved set (2 rows) loaded. |
| P4 | The library's risk as-of (06/02/2026) differs from the Risk page's as-of (2026-12-11). | Scenarios → Bi Haka C3 warning |
| P5 | The Solovis asset class is tagged Manual, while the other Solovis fields are tagged Derived. | Cash Forecast → Show them, Citadel Kensington |

**Working:**
- Library groups with Cash / Beta / Risk badges.
- A "ready only" filter in each model's picker.
- Per-row Beta / Risk include boxes.
- Complete inputs, which asks only for the open model's fields.
- A "not rolled up yet" group in Risk.
- Equity Beta applies the saved flows.

**Still open for the PO (same as v1):** a same-day duplicate clone is allowed with no warning.

⚠️ Side effect: the P1 test wrote "QA Risk Fund Y" into Bi Haka C3. I removed it the same way. The set is back to 2 flows with all three badges ✓, but "Edited" now reads Dec 14.
⚠️ Not observed: the write request itself. Only `GET /cash-forecast/flow-sets/…` was captured, so the endpoint is unconfirmed.

**Next:** the PO decides the save rule (one Save, or instant) before P2 and P3 are fixed. A mockup with both rules switchable is at `Harness/Documents/06_Agent_Drafts/mockups/2026-12-14_ks-1311-suggested-ui/KS-1311_suggested-ui.html`.
