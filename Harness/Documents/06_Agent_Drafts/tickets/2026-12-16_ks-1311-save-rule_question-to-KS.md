# KS-1311 · Question to KS: when does a Risk edit reach the shared scenario?

Draft, 2026-12-16 · for: KS (customer) · from: BA · not sent

---

**Subject:** KS-1311 shared scenario: when should a Risk edit be saved?

Hi,

We have one question on your Shared Scenarios design (Dev Spec v2, 8/13/2026) before we sign off KS-1311.

On **Risk** (screen 5), the design says editing a flow "edits the shared scenario, since you own it", and the fill-inputs window (screen 7) says "saves in place". **Cash Forecast** and **Equity Beta** (screens 2 and 3) have a **Save Scenario** button.

**On Risk, when the owner adds, edits or removes a fund, or picks a benchmark, when should that change be saved to the shared scenario?**

- **A. Immediately.** Everyone the scenario is shared with sees it at once. This is how v2 works today.
- **B. When the owner clicks Save**, the same as Cash Forecast and Equity Beta. Until then the screen shows "Unsaved".

**Why we ask:** with A, one scenario has two save rules. A half-finished Risk edit reaches colleagues straight away, while unsaved Cash Forecast rows are lost if you switch screens.

**We recommend B.** One Save would cover all three models. Saving over a colleague's newer save would be refused, with an option to reload. That check is already built (PR 165 and PR 137).

**If B:** should Risk's existing Save button (the dated risk draft) stay a separate button from Save Scenario, or become the same one?

Thanks,
BA

---

## Evidence (not for sending)

- Customer spec: `Aloha Modernization/Customer's Design/design-import/shared-scenarios/Shared Scenarios - Dev Spec.dc.html` §6 and §8. Mockup `Aloha Shared Scenarios.dc.html` screens 2, 3, 5 and 7.
- Live v2 behaviour: KS-1311 comment 21709, finding P1 (sandbox bundle `main-NAHL6T2V.js`, 2026-12-14).
- Our proposal: PO review doc, question 1. Comparison card D1 in `mockups/2026-12-16_ks-1311-customer-vs-ours/`.
- Depends on the answer: P1 (bug or intended), P2 and P3 fixes, and PO question 1.
