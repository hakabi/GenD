# KS-1343: PO decisions comment (draft)

**Status:** posted 2026-12-21 on KS-1343 as comment 21969 (ADF, mentions quan); edited the same day to point to mockup attachment 16036 (`mockups/2026-12-21_ks-1343-po-decisions/`)
**Source:** `Aloha Modernization/01_UI_Rewrite_KS-1102/Fund_Setup_UI_Rules_Recheck_2026-12-21.md`

---

**Three PO decisions are needed to close the Fund Setup recheck.** Rechecked 21 Dec on v2 lab `main-ADNQMMBG.js` against v1. Everything else that could be tested matches v1, apart from KS-1408.

1. **Control types (KS-1345 FT-1).** v2 uses different controls from v1:
   - High Water Mark and Hurdle Status are No/Yes selects; v1 uses checkboxes.
   - Autocompletes are plain selects, and Lowest Level is a flat list; v1 uses a tree.
   - Reason for Decline is a single-line input; v1 uses a textarea.

   Accept all as the v2 design, or name the ones that must match v1?
2. **Back Burner / Turned Down from One Pager (KS-1348 FT-4, UI-7).** v1 asks for Killed By and Reason for Decline in a popup. v2 shows both inline as required fields. Popup or inline?
3. **Custom Risk Benchmark CASH row (KS-1326).** On a Public Fund, v1 starts with `SBMMTB3 Index.USD`, beta 1, 100%; v2 shows no rows. Is the Public Fund in KS-1326's scope? If it is, the fix is not on this build yet.

Please reply here; I'll update the stories.

---

## Notes (not part of the comment)

- **Why on the epic:** the questions span KS-1345, KS-1348 and KS-1326; one thread keeps the answers together.
- **KS-1326:** Task, Internal Testing In Progress, assigned to Ly Nguyen (read 2026-12-21). Its title covers fund setup defaults, so the CASH row may already be in scope.
- **Left out on purpose:** whether v2's Sector accepts several values. That is a BA check, not a PO decision.
- **Format when posting:** send as ADF with a mention node for the PO, so the numbered list and bold survive.
