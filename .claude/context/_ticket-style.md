# GenD — Jira Ticket House Style

**Format follows the content, not the author.** A milestone delivery, a behavioural rule and a QA
finding are three different genres and want three different shapes. Read this file before drafting or
refining any ticket, then use the shape its workstream calls for.

Exemplars are **inlined below** on purpose: agents cannot reliably reach Jira, so the style must be
readable from disk.

---

## 1. Which shape, by workstream

| Workstream | Acceptance format | Why |
|---|---|---|
| **`harness-ux`** | **Gherkin** `Given / When / Then` | Harness **parses it natively** — see §3. AC is executable input, not prose |
| **`aloha-ui-rewrite`** | **Checkbox** `- [ ]` | M0–M13 are deliverable milestones. *"Excel cases rewritten"* is not a behaviour; Gherkin would be noise |
| **`aloha-mcp-qa`** | **Checkbox + a mandatory evidence block** | A finding without a reproducible call and a server build is not a finding |
| **`aloha-data-platform`** | **Checkbox + a numeric threshold** | POC stories ask *did we measure it, and what was the number* |

**Decision table** is the third shape, available in any pack. Use it when a rule must be **total over an
enum** — the Harness Outcome derivation covers seven statuses, and a table proves the coverage that
seven Gherkin scenarios only imply. See §4.

## 2. The discriminating rule

**Use Gherkin when the criterion has a precondition that changes the outcome. Otherwise write a
checkbox.**

- *"Turning the chip on overrides the owner filter; turning it off restores the previous selection"* —
  precondition changes outcome → **Gherkin**.
- *"Staging delivered for KS review"* — no meaningful `Given` → **checkbox**.

A criterion with a hollow `Given` is a checkbox wearing a costume. It costs three lines and buys
nothing.

## 3. Gherkin for `harness-ux` — the parser contract

`Harness/QOps_Harness/js/nl-flow.js` line 85, `parseGivenWhenThen()`. Criteria written to this contract
paste straight into a Harness request and become spec steps. Criteria that miss it fall back to a single
untyped `"Primary flow"` blob with no checks at all.

Three mechanics a ticket writer must respect:

1. **At least two `Given`/`When`/`Then`/`And` lines**, or the parser returns `null` and the fallback
   swallows the text.
2. Lines starting `Then` go to **`check`**. Lines starting `Given`/`When` go to **`navigate`**.
3. **`And` is ambiguous** — it lands in `check` only if it contains *verify*, *check*, *confirm*,
   *assert*, *visible* or *shows*. Otherwise it becomes a navigation step. Write `And the header shows
   …`, not `And the header has …`.

```markdown
### Acceptance

**Needs-me chip**
- Given I am signed in and two of my requests need action
- When I turn on the Needs me chip
- Then the owner filter is overridden and shows as locked
- And the list shows only my requests where `action_needed != none`

**Restoring the previous selection**
- Given the Needs me chip is on and the owner filter is locked
- When I turn the chip off
- Then the owner filter is restored to its previous selection
```

## 4. Decision table — for rules that must be total

```markdown
### Acceptance — derived Outcome

Outcome is computed on read. Nothing writes it. The column, the filter and the header count all call
the same function.

| Derived Outcome | Condition |
|---|---|
| `Queued` | `status = pending` |
| `Running · n of m` | `status = running` |
| `n cases created` | `cases_count ≥ 1` and `status ∈ {awaiting_review, successful}` |
| `No cases produced` | `cases_count = 0` and `status ∈ {awaiting_review, successful, failed}` |
| `Closed` | `status ∈ {rejected, duplicate}`, or archived / voided |

- [ ] The table is total over all seven status values
```

## 5. Budgets

| | Budget | Hard cap | Over budget means |
|---|---|---|---|
| Epic description | 200 words | 200 | The epic holds two programmes |
| **Deliverable** story (`aloha-ui-rewrite`, `aloha-data-platform`) | 50–150 words | 150 | Split it |
| **Behavioural** story (`harness-ux`) | 150–300 words | 300 | Split it |
| **Bug / finding** (`aloha-mcp-qa`) | 200 words + evidence block | — | — |
| Acceptance — checkbox | 2–5 | 5 | Split the story |
| Acceptance — Gherkin scenarios | 3–6 | 8 | Split the story |
| Prose before the first heading | 0–2 sentences | 2 | Move it into a section |
| Heading depth · bullet depth | `##` then `###` · flat | 2 levels · no sub-bullets | Flatten it |

Reference counts from the PO's programme tree: KS-1103 = 148 words, KS-1105 = 100, KS-1106 = 65,
KS-1123 = **50**. Those are *deliverable* stories, and 50 words is the right target for that genre. A
behavioural story with seven real rules is not the same animal — do not compress it into five checkboxes
and lose the rules.

## 6. Evidence

**Default: evidence does not go in the ticket.** No file paths, line numbers, quoted source or request
IDs inside a description. Evidence lives in an `## Evidence` appendix at the end of the draft file,
keyed by draft ID. The ticket carries the decision; the file carries the proof.

**Exception — `aloha-mcp-qa`.** For a finding or a bug, the evidence *is* the deliverable. Every finding
ticket must carry, in the ticket:

- the **reproducible call** — tool, arguments, observed response, expected response
- the **server build** (behaviour changed across `0.9.5` → `0.9.7`)
- the endpoint, and the date and time observed

Never abbreviate these. The `_house-rules.md` rule stands: compress connective tissue, never facts.

## 7. Epic shape

Unchanged from the PO's tree — no evidence contradicts it, and it works for all four packs.

```markdown
## Goal

One paragraph. What we are doing, where, and what decides success. **Bold the decisive noun.** State
the negative case in the same breath: "No-go = keep Mongo, no production DB change."

## Scope          <- or "## Constraints" for a POC or migration epic
* Flat bullets, one line each
* No sub-bullets, no evidence, no file paths

## Sequence
Program 1 (this epic) -> Program 3 (Postgres POC) -> Program 2 (Airflow)

## Known gaps vs production (confirm with KS)   <- optional, only for real unknowns
* Named, one line each

## Assignee
Bình Hà Khoa
```

Labels: 3–4, lowercase, kebab — `aloha`, `angular-22`, `ui-revamp`.

## 8. Story shape

**Deliverable story** — `aloha-ui-rewrite`, `aloha-data-platform`:

```markdown
## M1 — At a Glance (first KS review)

Implement Overview -> At a Glance KPIs (NAV, Risk %, Equity Beta, Illiquid, Unfunded) wired to
existing APIs. Deliver on staging for KS comparison.

### Acceptance

- [ ] Matches design layout/tokens (functional + brand)
- [ ] Live/as-of metadata shown
- [ ] Excel cases rewritten for this screen
- [ ] Playwright coverage for KPI load
- [ ] Staging delivered for KS review

### Parent

KS-1102
```

Add `### Deliverables` (flat bullets) only when the story ships many separate artefacts — see KS-1105.

**Behavioural story** — `harness-ux`: same skeleton, but the body states the rule in one or two
sentences, `### Acceptance` is Gherkin per §3, and a decision table replaces scenarios wherever a rule
must be total.

## 9. Rules that hold in every pack

1. **Summary is `<ID> — <short phrase>`.** `M0 — Angular 22 foundation, shell, auth, deploy, test
   harness`. `S4 — Know if anything is waiting on me`. Em dash, not a hyphen.
2. **No `As a … I want … so that …`.** Not one ticket in the reference tree uses it, and it spends
   twenty words on what the summary already says. If the user's job needs stating, quote it in one line
   in the body — *"Before I read a single row, tell me whether I have anything to do"* — which is how the
   Requests-list plan already does it.
3. **`### Parent` naming the epic key** closes every story.
4. **Bold sparingly** — the decisive word only, a few per ticket.
5. **Negative scope goes inline in Goal**, not in its own section, unless the boundary is genuinely easy
   to misread.
6. **Sequencing is one line**, with arrows.
7. **Never rename Harness vocabulary** to fit a budget — `crew_phase_a_build`,
   `execute_run_playwright_spec`, `render_nlonly_spec`, "Quest", `VOCAB`, `CLASSIFY`, `BACKFILL`. Length
   limits never justify abbreviating an identifier.

## 10. When the material will not fit

Do not widen the ticket. Do one of these and say which:

- **Split the story** — the usual answer when checkbox acceptance runs past five, or Gherkin past eight.
- **Put the analysis in the draft file** and let the ticket link to it.
- **Raise it as an open question at the top of your output file** — never bury a decision the BA has to
  make inside a ticket description.

## 11. Jira comments

A comment is **a pointer plus its proof**, not the report. The report lives in the repo; the comment
carries only what a later reader needs in order to decide, and to re-run the check themselves.

| Genre | What it is | Budget | Cap |
|---|---|---|---|
| **A · Verification** | One probe — does the fix hold? | 100 words | 120 |
| **B · Cycle verdict** | A story's whole test run | 250 words | 300 |
| **C · Blocked** | Why the work stopped | 60 words | 80 |

Longer than the cap means it is a report. Write the file, link it, and keep the comment to the verdict.

### Eight rules

1. **Verdict once**, on the first line. Never restate it at the bottom.
2. **Metadata is a line, not a sentence.** `**PASS** · build 0.9.7 · Claude Code CLI 2.1.228 native HTTP
   · 2026-08-19 03:07 UTC`. Build, client and timestamp are never optional.
3. **The call goes in verbatim, in a fence; the result on a `→` line.** A later QA must be able to copy
   and run it without reading anything else.
4. **One sentence of interpretation**, and only when the result is not self-evident.
5. **Caveats are never dropped.** Prefix them `⚠️ Not observed:` so they survive skim-reading.
6. **Future work is not comment content.** A list of things for QA to look at later, buried in a
   comment, is lost work. Raise each as a ticket or a Findings Register line, then carry **one line of
   links** in the comment.
7. **In a cycle verdict the *why* goes in the table row**, not in a narrative section under the table.
   This is what removes most of the length.
8. **Never print a secret.** Credential field *names* and JWT claim *names* may be discussed; no token,
   secret or claim *value* is ever pasted into Jira.

### A · Verification — the shape

```markdown
**PASS** · build `0.9.7` · Claude Code CLI 2.1.228, native HTTP · 2026-08-19 03:07 UTC

​```json
{"fund_id":"99999999","search_term":"Citadel Kensington Global Strategies","start_date":"2025-01-01"}
​```
→ `Fund '99999999' not found in Solovis or Elasticsearch`

Explicit `fund_id` beat a `search_term` that *would* have resolved to fund 500 — a stronger proof than
the happy-path case in the fix report. Schema now documents both directions.

⚠️ Not observed: `search_term_ignored: true` — this probe errored at lookup first. Side effect: the O7
Python-dict error repr is also fixed.
```

### B · Cycle verdict — the shape

```markdown
**FAIL — recommend reopening.** 3 of 6 ACs unmet · build `0.9.7` · Cursor + Claude Code CLI 2.1.228 · 2026-08-20
Full report: `Aloha Server/Test Result/2nd Test/KS-1070 2nd Consolidated report.md`

| AC | Prev | Now | Why |
|---|---|---|---|
| AC5 Survives restart | Partial | **Fail** | 8/8 cold starts `needsAuth`. No refresh token persisted — scope lacks `offline_access`, yet the server advertises `refresh_token` in `grant_types_supported` |

**Raised from this run:** KS-nnnn token `aud` mismatch (S1) · KS-nnnn refresh token never provisioned
**Still open:** KS-1094 (O4) · KS-1077 stays blocked
**Next:** reopen KS-1070 · KS-1071 may proceed
```

The Prev/Now/Why table is the strongest thing in this account's comment history — keep it. What goes is
the prose section that used to repeat the table's contents in paragraphs.

### C · Blocked — the shape

```markdown
**BLOCKED** · build `0.9.7` · 2026-08-20

Cannot run: two distinct Azure AD accounts are needed to prove user scoping; one exists.

**Unblocks when:** a second QA account is provisioned. **Owner:** PO. **Gate for:** KS-1077.
```

State what would unblock it and who owns that. A blocked comment without those two is a dead end.
