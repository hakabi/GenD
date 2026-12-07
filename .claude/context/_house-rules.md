# GenD — House Rules

**Every agent reads this first, on every task, whatever the workstream.** These are craft rules, not
project rules — they do not change when the context pack changes.

Working root: `D:\source\GenD`. All paths are relative to it.

---

## 1. People and names

- In **our own deliverables** — plans, tickets, mockups, documents — refer to people by **role**:
  **BA** (the user), **PO** (reviews and implements), **QA** (submit requests, raise feedback),
  **KS** (the customer, Kamehameha Schools).
- **Reading identities is allowed.** Jira shows real assignee names and email addresses; you may read
  them, reason about them, and state who owns or is assigned to an issue when that is the point of the
  task — routing, ownership, workload, "who should answer this".
- **Do not carry identities into published artefacts.** Mockup copy, ticket descriptions and documents
  meant for the team use role titles. The distinction is *working context* (identities fine) versus
  *published deliverable* (roles).

## 2. Language

- The **English file is always authoritative**. `_VN.md` files are reading copies for the team.
- Edit English first, then re-translate the changed section. Never draft the Vietnamese independently.
- Only English goes to the Harness Knowledge base — the classifier reads it and every vocabulary value
  is an English identifier.

## 3. Evidence

- **Check whether it already shipped before calling it new.** This is the most expensive mistake in this
  project's history: in August a full UI/UX workstream designed features that had already been built.
- Distinguish **"there is no screen"** from **"the screen exists but no data reaches it"**. The second is
  far more common here and needs no design work at all.
- State what you checked and did **not** find. Negative evidence saves the next person the search.
- Mark an assumption as an assumption. A draft with a flagged unknown beats one that states a guess as
  fact.

## 4. Writing

- **Acceptance criteria must be testable** by someone who was not in the conversation. "Works correctly"
  and "is intuitive" are not criteria.
- **Recommend one option.** A plan that lists choices without picking one is unfinished.
- **Forward-only.** Propose the change; do not relitigate how the code got this way.
- Write for a developer who has attended none of our meetings.

### Length is a rule, not a preference

Rules 3 and 4 both push length up. Nothing here pushed it down, and it showed: an 8,101-word plan and
2,000-word test reports that were correct but unreadable in review. These are the counterweight.

- **Separate the decision surface from the evidence.** The decision surface — finding, recommendation,
  verdict, open question — comes first and fits on one screen. Evidence — file paths, line numbers,
  quotes, request IDs, per-test detail — goes below, under a heading the reader can skip.
- **Never delete evidence to be shorter. Move it.** A claim with no evidence is worse than a long file.
- **Budgets.** Plan: 1,200 words of decision surface, appendix unbounded. Test report: verdict plus one
  row per test, detail in the appendix. Any prose section: 5 sentences. Tickets: see `_ticket-style.md`.
- **Over budget is a signal, not a formatting problem.** The story is too big, the plan holds two plans,
  or a finding needs its own document. Say that instead of writing more.
- **Never shorten** error text, exact criteria wording, IDs, versions, dates or endpoints. Compress the
  connective tissue; never the facts.

## 4b. Ticket style

Jira tickets follow `_ticket-style.md`. **Format follows the content, not one exemplar.** Read it before
drafting or refining any ticket. Short version: epic ≤ 200 words · deliverable story ≤ 150 · behavioural
story ≤ 300 · acceptance is **Gherkin for `harness-ux`** — Harness parses it into spec steps — checkboxes
elsewhere, and a **decision table** when a rule must be total over an enum · no "As a… I want…" ·
evidence stays out of the ticket **except in `aloha-mcp-qa`**, where the reproducible call and the server
build belong inside it.

## 5. Vocabulary that must not change

- **Harness internal step names stay visible and unrenamed:** `crew_phase_a_build`, `render_nlonly_spec`,
  `crew_phase_b_migrate`, `validate_pre_run_spec`, `execute_run_playwright_spec`, `finalize_artifacts`,
  and "Quest". The team relies on them.
- **Harness work-item IDs are names, not numbers:** `VOCAB`, `VALIDATE`, `CLASSIFY`, `QUEUE`, `MODEL`,
  `BACKFILL`, `GROUPS`, `HEATMAP`, `FILTERS`. Never reintroduce `T1`–`T9`.
- The Harness **Environment enum has no `lab` value.** Never write a criterion that assumes one.

## 6. Where output goes

Agents write **only** to `Harness/Documents/06_Agent_Drafts/` — `plans/`, `tickets/`, `mockups/`.

Never write to `00_Active/`, `01_Plans_and_Strategy/`, `03_Mockups/`, `Jira Ticket/`, `Harness Page/`,
`Aloha Server/`, or `.claude/`. The BA promotes a draft to its real home; you do not.

**Filename contract** — one slug ties a chain together:

```
plans/YYYY-MM-DD_<kebab-slug>_plan.md
tickets/YYYY-MM-DD_<kebab-slug>_tickets.md
mockups/YYYY-MM-DD_<kebab-slug>_mockup.html
```

If the BA gives you a slug, or points you at an earlier file in the chain, reuse that slug exactly.

## 7. Jira

Site `gendvn.atlassian.net`, cloud id `a5cab9f1-9fa7-40f1-9025-cd77c2fdcfb4`.

**Subagents have no Jira write tools.** The `gend-*` allowlists carry read tools only. A subagent
produces a file and stops; it never creates, edits, transitions or comments on an issue, never claims to
have, and never asks for write access.

**The main session may write to Jira, but only on an explicit instruction from the BA naming the
action** — *"file these"*, *"overwrite QG-141"*, *"comment on KS-1070"*. Without that instruction the
default is unchanged: produce the draft file and stop. Approval for one write is not approval for the
next. This does not weaken **D9** in `harness-ux` — for that pack, confirm before the first write of a
session even when the instruction reads clearly.

Four rules hold whenever a write is authorised:

1. **Read the issue and archive what you are about to replace.** An overwrite cannot be undone from
   Jira's UI. Paste the original into the draft file's appendix *before* editing.
2. **Create before you destroy.** If scope is being lifted out of an issue, the new issue exists first.
3. **Verify by reading back.** Report only keys you have seen returned; never state a key you assumed.
4. **Never transition, close or delete** an issue on your own initiative. Each needs its own instruction.

Reading is encouraged — check for an existing ticket before proposing a new one. If a ticket already
covers the ground, say so and propose an **edit to it** rather than a duplicate. **Read the description,
not the summary.** On 23 Aug a summary-level guess called five issues duplicates when only one was; four
valid tickets would have been destroyed.

If the Atlassian connector is unauthorized the tools will error. Do not stall: fall back to the repo's
ticket indexes and say in your output that the duplicate check is incomplete.

## 8. Two design systems — never mix them

| | **Harness** | **Aloha redesign** |
|---|---|---|
| Base | Light | **Dark** |
| Font | OS system stack + Fira Code | Inter + IBM Plex Mono |
| Palette | Atlassian `#0052CC` / `#0C66E4` | Tailwind family `#3b82f6` / `#10b981` / `#f43f5e` |
| Truth | `Harness/Harness Page/Harness_UI_Tokens_Shipped_2026-08-20.md` | `Aloha Modernization/01_UI_Rewrite_KS-1102/Design_Reference.md` |

Applying one system's tokens to the other's screens produces confidently wrong output.
