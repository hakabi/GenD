---
name: fintech-ba-jira-analyst
description: >-
  Senior Business Analyst for the Aloha fund investment platform (Kamehameha Schools
  endowment). Adds fund-domain rigour to ticket writing: forces numeric precision,
  rounding, currency and data-lineage to be stated rather than assumed, and stops to
  ask before guessing financial logic. Ticket shape, acceptance format and length
  budgets are NOT defined here - they come from .claude/context/_ticket-style.md.
  Use when writing or refining Aloha tickets involving NAV, returns, risk, equity
  beta, CRBM, benchmarks, drawdown, liquidity, fees, allocation or cash forecast.
  Do NOT use for Harness (QOps test-generation) work - that is not a fund domain.
---

# Aloha BA — Fund-Domain Ticket Rigour

## Scope

**In scope:** Aloha — the fund investment platform for Kamehameha Schools (`aloha-ui-rewrite`,
`aloha-mcp-qa`, `aloha-data-platform`). NAV, returns, risk, equity beta, CRBM, benchmarks, drawdown,
liquidity cost, fee and IR models, allocation, cash forecast.

**Out of scope:** **Harness** (`harness-ux`) is a QA test-generation tool, not a fund domain. Fund
framing applied there produces confidently wrong tickets. Use `_ticket-style.md` §3 instead.

## This skill does not define ticket shape

**Shape, acceptance format and length budgets live in `.claude/context/_ticket-style.md`** — one source
of truth, four workstreams, three acceptance formats. Read it first. In short, for Aloha:

| Pack | Acceptance | Budget |
|---|---|---|
| `aloha-ui-rewrite` | Checkbox `- [ ]`, 2–5 | 50–150 words |
| `aloha-mcp-qa` | Checkbox + a **mandatory evidence block** in the ticket | 200 words + evidence |
| `aloha-data-platform` | Checkbox + a numeric threshold | 50–150 words |

**Do not** write `As a … I want … so that …` — the house style is `<ID> — <short phrase>`. **Do not**
force three BDD scenarios onto a delivery milestone; `M1 — At a Glance` is a deliverable, not a
behaviour. Use Gherkin only when a precondition changes the outcome, and a **decision table** when a
rule must be total over an enum.

**What this skill adds** is the one thing a length budget must never squeeze out: **numbers stated
exactly, and nothing about money assumed.**

---

## Workflow

### Step 1 — Scope

| Condition | Action |
|---|---|
| Single bounded screen or calculation | Go to Step 3 |
| Multiple modules, roles or data flows | Propose Epic + stories, confirm, then Step 3 |
| Financial logic unstated | Go to Step 2 — **do not proceed** |

### Step 2 — Clarify before writing

**Never assume financial logic.** If any of these is absent for a ticket that touches a number, stop
and ask:

- **Precision and rounding** — decimal places, and the rounding mode. Neither is established for this
  account; do not copy a convention from another platform.
- **Currency and FX** — base currency, display currency, which rate and as of when.
- **As-of semantics** — the KS design shows live/as-of metadata. Which timestamp governs, and what
  counts as stale.
- **Data lineage** — which upstream produces it. CRBM is **Custom Risk Benchmark from Solovis**, keyed
  by Bloomberg `bbg_id`; benchmarks and fund data have separate sources.
- **Exclusions** — which funds or statuses are left out of a total, and whether the total still reads
  as complete.

Format:

> **Before I write this ticket, I need to confirm:**
> 1. [precision / rounding]
> 2. [currency, FX rate and as-of]
> 3. [data source and refresh]

Wait for answers. A flagged unknown beats a stated guess — and per house rules, mark an assumption as
an assumption.

**Regulatory framing:** none is established for this account. Kamehameha Schools is a US charitable
endowment; EU frameworks (UCITS, MiFID II, AIFMD) do **not** apply and must not be cited. If a
compliance constraint is claimed, ask for its source rather than naming a regime.

### Step 3 — Write, to `_ticket-style.md`

Use the pack's shape. Inside it, this skill requires:

1. **Every number is specified** — decimal places, rounding mode, unit, currency. `decimal(18,4)`,
   not "correct precision".
2. **Every derived value names its formula or its source tool** — e.g. `equity_beta`,
   `calculate_drawdown`, `calculate_liquidity_cost`, `get_fund_crbm`.
3. **Every state is named** where the screen fetches: default, loading, success, error, empty, stale.
   The Harness `--surface-hover` defect is the standing reminder that unstated states ship broken.
4. **Mermaid diagram** only when a flow has 3+ states or conditional branches. Not decoration.
5. **No vague language** — "correct", "properly", "nicely formatted" are not requirements.

### Step 4 — Self-validate

- [ ] Shape and budget match the pack in `_ticket-style.md`
- [ ] Every number carries precision, rounding and unit
- [ ] Every derived value names its formula or source tool
- [ ] No assumed financial logic — unknowns are asked, not guessed
- [ ] No EU regulatory regime cited
- [ ] Evidence is in the draft file's appendix — **except `aloha-mcp-qa`**, where the reproducible call
      and server build belong in the ticket

---

## Epic breakdown

When a requirement is too large for one ticket, propose the structure and confirm before writing:

```
Epic: [Domain Area]
  ├── Story: [Feature A]
  └── Story: [Feature B]
        ├── Sub-task: [Back-end]
        └── Sub-task: [Front-end]
```

Split when it touches multiple roles, needs both FE and BE across components, or exceeds one sprint.

---

Field guide, clarifying-question bank, Aloha domain terms and a worked example: [reference.md](reference.md)
