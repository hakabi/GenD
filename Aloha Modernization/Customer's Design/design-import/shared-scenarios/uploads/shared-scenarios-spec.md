# Shared Scenarios — Functional Spec

**Aloha · Cash Forecast · Equity Beta · Risk Model**
Draft v1 · 8/12/2026 · KS IMG

---

## 1. The problem

Each model owns its own hypothetical-flow UI and its own storage. A scenario built in Cash Forecast can't be opened in Risk, so the same trade gets re-keyed three times and the three answers drift apart. Cash Forecast is the only model with saving and sharing.

The reason it hasn't been unified is that the models need different inputs:

| Field | Cash Forecast | Equity Beta | Risk Model |
|---|:--:|:--:|:--:|
| Fund | ● | ● | ● |
| Amount (signed, $M) | ● | ● | ● |
| Asset Class | ○ | ● | ● |
| Beta | ● | ● | — |
| Cash Settlement Date | ● | — | — |
| Effective Date | ● | — | — |
| Transaction Type | ● | — | — |
| Tracking Error | — | — | ● |
| Custom Risk Benchmark | — | — | ● |
| Short Account Indicator | — | — | ● |
| Alpha Correlation | — | — | ● |

● required ○ derived from the fund record

## 2. The approach

**One scenario record holds the union of all fields. Each model validates only its own slice.**

A scenario is not "a cash scenario" or "a risk scenario" — it's a set of flows that any model can read. What differs is *readiness*: a scenario is ready for a model when every included flow has that model's required fields filled.

Three rules make this workable:

1. **Ask for as little as possible.** Most missing fields can be resolved without the user. For a fund we already hold, beta, asset class, tracking error, benchmark, short indicator and alpha correlation all exist in the fund master — Aloha fills them and labels them as derived. Only genuinely new funds require input.
2. **When input is needed, ask once and keep it.** Completing risk fields inside the Risk Model writes them back onto the shared scenario. The scenario is permanently richer; nobody is asked again.
3. **Every value shows where it came from.** Derived, proxy, or manual. A user who opens someone else's scenario needs to know which numbers are assumptions before trusting the output.

## 3. Data model

```
Scenario
  id, name, owner, created_in_model, as_of_date, description
  visibility: private | shared | team
  flows[]

Flow
  id
  fund_ref            → existing fund id, or null for a prospective fund
  fund_name           → free text when fund_ref is null
  asset_class         → required for Beta + Risk; defaults from fund_ref
  amount_musd         → signed. positive = add, negative = subtract
  include_in: { cash: bool, beta: bool, risk: bool }
  params: {
    beta, cash_settlement_date, effective_date, transaction_type,
    tracking_error, custom_risk_benchmark, short_account, alpha_correlation
  }
  provenance: { <param>: derived | proxy | manual }
  proxy_fund_ref      → optional; the fund this flow is modeled after
```

**Sign convention.** One signed `amount_musd` across all models replaces the per-model add/subtract conventions. Cash Forecast keeps its transaction type separately; the sign is the sign.

**Include-in-model.** Cash Forecast's existing "Include in Model" checkbox generalizes to three toggles. A trust draw belongs in the cash run but not in risk; a short overlay belongs in risk but has no cash settlement. Excluded flows are ignored by that model's readiness check.

## 4. Readiness

Computed per model, per scenario, on every read:

- **Ready** — all included flows have the model's required fields.
- **Needs input — N flows** — some flows are missing fields the model requires.
- **Not applicable** — no flows included for that model.

Shown as a chip trio wherever a scenario appears: `Cash ✓ · Beta ✓ · Risk ⚠ 2`. The scenario picker can filter to "ready for this model" but never hides incomplete scenarios by default — completing one is a two-click job, and hiding them recreates the silo.

## 5. Resolution ladder

When a model needs a field the flow doesn't have, Aloha works down this ladder before showing the user anything:

**1. Fund record** — the fund is in the portfolio, so pull its live values (beta, asset class, tracking error, custom risk benchmark, short indicator, alpha correlation). Labeled **Derived**. Stays linked: if the fund's tracking error is restated, the scenario picks it up on next run.

**2. Proxy fund** — the fund is new, so the user picks one existing fund to model it after. One choice fills every risk and beta field at once. Labeled **Proxy**, each value individually editable afterward.

**3. Asset class default** — no proxy chosen: fall back to the asset class's median tracking error, its policy benchmark, alpha correlation 0.00, short = No. Labeled **Default**, and flagged more loudly than the other two because it's the weakest assumption.

**4. Manual** — the user types a value. Labeled **Manual**, pinned with who and when.

Dates work differently, since Risk and Beta are point-in-time and carry no dates. A scenario built in Risk that moves to Cash Forecast gets: effective date = scenario as-of date, settlement = effective + 2 business days, transaction type = Trade Order. All three are pre-filled and editable, never blank.

## 6. Completing a scenario

When a user opens a scenario that isn't ready for the current model, a banner appears above the flow table:

> **2 of 6 flows need risk inputs.** Meridian Pacific Opportunities Fund II and Kaimana Credit Partners are new funds with no risk profile. **[Complete risk inputs]**

The completion sheet shows **only the missing fields, only for the flows that are missing them**. Fields that resolved automatically are summarized in one line ("4 flows resolved from fund data") and not shown as work.

Per flow, the sheet leads with the proxy picker — *Model this fund like…* — because one dropdown answers four questions. Below it, the four fields, pre-filled from the proxy and editable.

Saving writes back to the scenario. The banner is replaced by `Risk ✓` and the model runs.

**If the scenario is someone else's:** parameter completion is an enrichment, not an edit. It saves to the shared scenario and is attributed ("Risk inputs added by Jerry, 8/12/2026"), with the owner notified. Changing flows — amounts, funds, adding or removing rows — requires edit rights or creates a copy. This distinction matters: enrichment is additive and safe, flow edits change everyone's answer.

### 6.1 When the banner appears

The banner is bound to **readiness state, not to the selection event**. It renders whenever the loaded scenario is incomplete for the current model, and clears the moment the last gap closes. Binding it to the dropdown alone would miss the cases where readiness changes mid-session:

- a flow is added by hand for a fund with no master record
- a shared scenario is enriched or edited by a teammate while it's open
- a fund is restated or removed from the master, so a scenario that was ready yesterday isn't today
- a flow is re-included after having been unchecked

Two cases where it stays quiet:

- **Empty scenario.** A new scenario with no flows has nothing to complete. A banner here is nagging, not guidance.
- **Excluded flows.** Unchecking a flow for this model is a legitimate way to resolve a gap. Readiness ignores excluded flows entirely.

### 6.2 When the popup opens

Never on load. Selecting an incomplete scenario shows the banner and the ⚠ markers and stops there — people open scenarios to read them, or to run the flows that *are* complete, and a modal firing unbidden gets in the way of both.

| Moment | Behavior |
|---|---|
| Browsing the scenario library | Readiness chips only |
| Scenario loads, incomplete | Banner + ⚠ cells in the table. No popup |
| Click the banner, a ⚠ cell, or **Complete inputs** | Popup opens |
| Click **Calculate impact** with gaps remaining | Popup opens and the run is blocked |
| Scenario is ready | No banner, no markers |

The **Calculate impact** case is the one interruption worth forcing. Until that point the missing values don't affect anything on screen; at that point they change the answer, so running against blanks or silent zeros is the outcome to prevent. The block clears by filling the values or by excluding the incomplete flows from this model — both are valid, and the popup offers both.

### 6.3 Entry points and container

One component, three entry points: the banner, any ⚠ cell in the flow table, and the **Fill missing inputs** button on the Scenarios page. Opening from a ⚠ cell scopes the popup to that flow, with a *show all incomplete flows* link to widen it; the other two open the full set.

Container follows volume. Up to four incomplete flows it's a centered popup over the dimmed table — light, and reads as "answer this and go." Beyond four it becomes a side sheet, because a tall modal hides the table the user is checking their entries against. Same content and same logic either way; only the shell changes.

## 7. Compatibility warnings

Not every mismatch is a missing field. Before running, Aloha flags:

- **Dates outside the model's horizon.** "3 flows settle after 12/31/2026. The risk model is point-in-time as of 8/12/2026 — include them anyway?" Options: include all, include only flows effective on or before the as-of date.
- **Stale manual values.** A manually entered tracking error more than 90 days old, or one where the fund now has a real value, shows a stale marker with a one-click refresh to the derived value.
- **Prospective funds in a cash run.** New funds have no settlement history; the cash model gets a default T+2 that the user should confirm.

## 8. Where scenarios live

A **Scenarios** page becomes the home for the object itself — list, coverage matrix, sharing, version history — reachable from all three models. Each model keeps its inline picker and inline editing for quick work; the Scenarios page is where you pre-fill a scenario for every model at once before an IC meeting.

The coverage matrix on that page is flows × models, showing status per cell. It's the fastest way to see "this scenario is one tracking error away from being usable everywhere."

## 9. Naming

Current UI says "Hypothetical Flows" in Cash Forecast and "Test Scenario Input" in the Beta and Risk tabs. Standardize on:

- **Scenario** — the saved object (replaces "Scenario Set")
- **Flow** — one row inside it
- **Scenario library** — the picker
- **Ready / Needs input** — readiness language, used identically in all three models

## 10. Phasing

**Phase 1 — shared storage.** One scenario table, union schema, readiness chips, picker in all three models. Missing fields resolve from the fund record or block with a clear message. Ships the core value: build once, open anywhere.

**Phase 2 — completion popup.** Proxy picker, asset class defaults, provenance labels, write-back.

**Phase 3 — scenarios page.** Coverage matrix, version history, enrichment attribution, compatibility warnings, cross-model comparison (same scenario's cash, beta and risk impact side by side).

## 11. Open questions

- Should a scenario pin its as-of date, or always run against today's portfolio? Pinning makes results reproducible for IC minutes; floating keeps scenarios reusable. Recommendation: store as-of at creation, let the user re-base with one click, show which is in effect.
- Do we need per-flow permissions, or is scenario-level sharing enough? Recommendation: scenario-level only.
- Does the Beta model need its own `include_in` toggle, or does it always mirror Risk's inclusion set?
- Should completing risk inputs on a *shared* scenario notify the owner, or is the attribution label enough?
