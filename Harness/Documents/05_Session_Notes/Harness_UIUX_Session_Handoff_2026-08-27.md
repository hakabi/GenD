# Harness UI/UX — Session Handoff, 27 August 2026

**Subject:** the Requests list rebuild. **Outcome:** epic **QG-169** *Harness Request List as Built*,
eight issues filed, one deliberately not filed.

**Read this first if you are picking the work up:** the build order is not optional, and the guard on
QG-166 is the single most important line in the epic.

---

## 0. Where it stands

| ID | Key | Delivers |
|---|---|---|
| `OUTCOME` | **QG-141** | API fields `key`, `outcome`, `action_needed`, `cases_count` |
| `DETAIL` | **QG-165** | The page a row opens, at `/requests/{key}` |
| `SWAP` | **QG-166** | The full-width list; right-hand detail pane deleted |
| `COUNTS` | **QG-152** | Header counts, live updates, new-row handling |
| `KEYNAV` | **QG-167** | Keyboard and browser navigation. **Droppable** |
| `SEARCH` | **QG-164** | Date filter, body-text search |
| `PURPOSE` | **QG-168** | Case purpose sentence. Blocks the Cases tab |
| `PREFILL` | **QG-170** | *Fix & retry* opens a prefilled New request. **Not v1** |
| `CASES` | — | **Not filed.** Blocked on a layout choice and on `PURPOSE` |

```
 OUTCOME ──► DETAIL ──────► SWAP ──────► COUNTS ──► KEYNAV
     │
     ├──► SEARCH                    (parallel)
     └──► PURPOSE ──► CASES  🔴 blocked
```

> **Guard: do not start QG-166 until QA have used the QG-165 detail page for real work.**
> The day QG-166 ships, the right-hand detail pane is gone — and with it the only place a request can
> currently be read.

## 1. Decisions taken

| Decision | |
|---|---|
| Request key | Sequential `REQ-1042` |
| Outcome | **Derived on read, never stored.** `status` stays raw and is never displayed |
| Needs you | Personal. Ordered table, first match wins: `fix_retry → failing → to_review → none` |
| Author filter | The owner filter — `My requests` (default) / `All requests` / `By email…` |
| Author column | The username Harness already holds. No display-name lookup |
| New rows | Counts live; rows held behind a *"3 new requests — show"* bar |
| *Fix & retry* | Opens New request prefilled. **Never** `POST /api/quests/{id}/retry` |
| Header counts | No *awaiting review* count — it duplicated *need you* |

**Cut deliberately:** bulk actions and the row checkbox · a Feature filter · column configuration ·
team-wide "Needs someone" · **the detail-page ticket reference** — dropped from QG-164 on 27 Aug 2026,
may be built later, but not in this epic.

## 2. Still open — one item

**Which of the three case-review layouts to build.** Drawn in
`03_Mockups/Harness_Request_CaseFirst_Three_Designs.html`. Blocks `CASES` only, and `CASES` is off the
critical path. Nothing else in the epic waits on it.

## 3. Three mistakes made this session — and what stops them recurring

**These are the reason several tickets now carry warnings. Do not undo them.**

**a. Two controls were designed onto a page that never had them.** A row **checkbox** and a
**Configure columns** button both came across from *Test cases › All cases*, where they genuinely ship.
Neither exists on `/requests`. The checkbox is additionally *impossible*: every request endpoint takes one
id, there is no delete endpoint at all, and the only `batch` route in the 141-route API belongs to the case
catalog. → **Check a control against the live page before specifying it.**

**b. Five tickets were called duplicates; only one was.** The guess came from the repo's ticket index.
Reading the descriptions live showed QG-147, QG-149, QG-150 and QG-151 cover different screens entirely —
applying the guess would have destroyed four valid tickets. → **Read the description, never the summary.**

**c. Mockups drifted off the shipped palette.** Files inherited a purple accent instead of the Atlassian
brand. Corrected against the measured tokens, both themes, with the *no shadows in dark mode* rule honoured.

## 4. Terminology fixed, because it misled

| Was | Now | Why |
|---|---|---|
| "preview pane" | **right-hand detail pane** | It is not a side panel. It fills most of `/requests` and carries Info · Execution · History. Calling it a preview made the QG-166 deletion sound minor |
| "owner filter" in scenarios | **Author filter** | That term appeared in no mockup, so a reviewer could not find the control the scenario referred to |

## 5. Files

**Current, in `03_Mockups/`:**

- `Harness_Request_List_As_Built.html` — **the specification of record.** 15 numbered elements, each
  pointing at the issue that owns it. No open questions remain in it
- `QG-141` · `QG-152` · `QG-164` · `QG-165` · `QG-166` · `QG-167` · `QG-168` `_mockup.html` — one per issue
- `Harness_Request_CaseFirst_Three_Designs.html` — the three layouts still to choose between

**Chain, in `06_Agent_Drafts/`:** `plans/2026-08-23_harness-requests-list-build_plan.md` and
`tickets/2026-08-23_harness-requests-list-build_tickets.md`. The tickets file mirrors Jira.

**Deleted:** ten earlier Requests-page designs. The epic is treated as **independent** — no artefact in it
references or reasons from superseded work, and that is deliberate. Do not reintroduce those references.

## 6. Process change

`_house-rules.md` §7 was rewritten. Subagents still have no Jira write tools. **The main session may write
to Jira, but only on an explicit instruction naming the action** — and when it does: archive what is about
to be replaced, create before destroying, verify by reading back, never transition or delete unasked.

## 7. Next steps

1. **Choose the case-review layout** — unblocks `CASES`, the only open item
2. **Start `OUTCOME` (QG-141)** — three of the seven columns render nothing until it lands
3. **Do not schedule QG-166 in the same sprint as QG-165.** The guard needs QA to have used the detail
   page for real work in between
4. Column configuration, if wanted later, is **its own ticket outside QG-169** — the All-cases popover
   already exists, so it is reuse, not build
