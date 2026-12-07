# Aloha BA — Reference Guide

Ticket shape, acceptance format and length budgets: **`.claude/context/_ticket-style.md`**. This file
carries only what is specific to the Aloha fund domain.

---

## 1. Worked example — a delivery milestone

`aloha-ui-rewrite`, matching the shipped KS-1106 shape. 118 words.

```markdown
## M1 — At a Glance (first KS review)

Implement Overview -> At a Glance KPIs (NAV, Risk %, Equity Beta, Illiquid, Unfunded) wired to
existing APIs. Deliver on staging for KS comparison.

NAV `decimal(18,4)`; Risk % and Illiquid/Unfunded `decimal(5,2)`; Equity Beta `decimal(6,4)`.
Rounding mode: **confirm with dev — not established for this account.** Each KPI shows its as-of
timestamp; a value older than the fund's own refresh cycle renders in the stale style.

### Acceptance

- [ ] Matches design layout/tokens (functional + brand)
- [ ] Each KPI shows value, unit and as-of timestamp at the stated precision
- [ ] Stale values are visually distinct and still show the last known number
- [ ] Excel cases rewritten for this screen
- [ ] Playwright coverage for KPI load and the stale path

### Parent

KS-1102
```

**Why it stays short:** the numbers are exact, the unknown is flagged as an unknown, and nothing is
padded to fill a section. The rounding mode is asked for, not invented.

## 2. When a fuller spec is warranted

Only when the ticket defines a **calculation or a stateful flow**, not for a screen build. Add only the
sections that carry content:

| Section | Add it when |
|---|---|
| **Formula** | The ticket defines a derived value. Give the expression, the inputs, and the source tool |
| **States** | The screen fetches. Name default / loading / success / error / empty / stale |
| **Mermaid** | The flow has 3+ states or conditional branches |
| **Exclusions** | Rows or funds are omitted from a total, and the total could read as complete |

Never add a section to be thorough. An empty section is worse than an absent one.

## 3. Field guide

| Field | Common mistake | Correct |
|---|---|---|
| Summary | "Fix fund display" | `M5 — Performance Summary (all chart sub-views)` |
| Numbers | "Show balance correctly" | "`decimal(18,4)`, rounding mode TBC — confirm with dev" |
| Derived values | "Calculate beta" | "`equity_beta` over the selected window; name the benchmark" |
| Benchmarks | "Compare to benchmark" | "CRBM from Solovis, keyed by Bloomberg `bbg_id`" |
| As-of | "Show latest data" | "Display the as-of timestamp; stale above [threshold — confirm]" |
| Compliance | "Must meet MiFID II" | Do not cite EU regimes. Ask for the source of the constraint |
| Acceptance | Three BDD scenarios on a milestone | Checkboxes for delivery; Gherkin only where a precondition changes the outcome |
| Evidence | Pasted into the description | Draft file appendix — **except `aloha-mcp-qa` findings** |

## 4. Clarifying-question bank

### Numbers
- Decimal places, and the **rounding mode**? Neither is established for this account.
- Unit and currency — and if converted, which FX rate, as of when?
- Minimum / maximum bounds, and behaviour at zero or null?

### Derived values
- Which formula, over which window, against which benchmark?
- Which tool produces it — `equity_beta`, `calculate_annualized_returns`, `calculate_drawdown`,
  `calculate_liquidity_cost`, `calculate_crbm_returns`, `fee_model`, `ir_model`?
- Is it computed on read or stored? *(The Harness Outcome defect is the standing example of a stored
  derived value drifting out of step with reality.)*

### Data and freshness
- Which upstream — fund administrator, Solovis, Cambridge benchmarks, Bloomberg?
- Real-time, intraday or end-of-day batch?
- What as-of timestamp governs the screen, and what counts as stale?

### Scope and exclusions
- Which fund statuses are excluded, and does the total still read as complete?
- Public vs private funds — same treatment?
- Owned-by-KS filter — in or out? *(Listed as a known gap vs production on KS-1102.)*

### UI
- Is there an approved design in `Design_Reference.md`? *(Design claims must trace to it, not to
  memory and not to Harness tokens.)*
- Empty, error and stale states — what does each say?

## 5. Aloha domain terms

| Term | Meaning | Confidence |
|---|---|---|
| NAV | Net Asset Value | Standard |
| CRBM | **Custom Risk Benchmark**, sourced from Solovis; benchmark weights keyed by Bloomberg `bbg_id` (`index_id` in components), plus optional fund beta metadata | Verified in repo |
| Equity Beta | Sensitivity to the equity benchmark; Aloha has an Equity Beta Model with Scenario Test and Model Detail views | Verified — KS-1114 |
| Illiquid / Unfunded | Two of the five At a Glance KPIs | Verified — KS-1106 |
| Cambridge benchmarks | Third-party benchmark set (`get_cambridge_benchmarks`) | Verified — tool exists |
| Drawdown · Liquidity cost · Fee model · IR model | Aloha MCP calculations, each with its own tool | Verified — tools exist |
| Rounding convention | **Not established for this account** | ⚠️ Ask, never assume |
| Regulatory regime | **Not established.** KS is a US charitable endowment; UCITS / MiFID II / AIFMD do not apply | ⚠️ Ask, never cite |

## 6. Epic breakdown

| Indicator | Single ticket | Epic + stories |
|---|---|---|
| One screen, one data entity, one sprint | ✅ | — |
| Multiple roles, or FE + BE across components | — | ✅ |
| Touches a calculation *and* a screen *and* an API contract | — | ✅ |

Propose the breakdown and confirm before writing individual tickets.

## 7. Definition of done

There is no account-wide DoD written down. The acceptance lines that recur across the shipped KS-1102
children are the closest thing, and they are already criteria — put them in `### Acceptance`, not in a
separate boilerplate block:

- Matches the design layout and tokens
- Excel manual cases rewritten for the screen
- Playwright / QOps Harness coverage
- Delivered to staging for KS review

**Do not paste a generic DoD** ("80% unit test coverage", "reviewed by one peer"). None of it is
established here, and a fixed checklist repeated on every ticket is exactly the padding the length
budgets exist to remove. If the team adopts a real DoD, it belongs in `_house-rules.md` once — not in
every ticket.
