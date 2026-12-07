# Requests list — build plan

**Pack:** `harness-ux` · **Slug:** `harness-requests-list-build` · **Epic:** QG-169 *Harness Request List as Built*
**Tickets:** `tickets/2026-08-23_harness-requests-list-build_tickets.md`
**Status:** ✅ Filed — QG-141, QG-152, QG-164, QG-165, QG-166, QG-167, QG-168, QG-170.

**The defect this fixes:** the Requests list reports the state of the machine, not the result of the work.
A request that produced zero cases sits reading `awaiting_review`, telling a human they are the bottleneck
when nothing was generated.

---

## Recommendation — 8 tickets

**Not one.** A single PR touching the API, two pages and routing cannot be part-shipped, and a bad review
blocks everything.

**Not one per column, and not split by layer** — the devs take whole slices, so layer splits only add handoffs.

**Split on shippability: every ticket must leave the app working.**

| ID | Ticket | What ships | Done when |
|---|---|---|---|
| **`OUTCOME`** · QG-141 | API — `key`, `outcome`, `action_needed`, `cases_count` | nothing visible | All 4 fields returned. A zero-case request returns `No cases produced`, **never** `awaiting_review` |
| **`DETAIL`** · QG-165 | Detail page at `/requests/{key}` — Info · Execution · History | a new page; old queue untouched | Loads by key, 3 tabs work, tab is in the URL |
| **`SWAP`** · QG-166 | Full-width list, right-hand detail pane deleted | the redesign | 7 columns, row click opens detail, back restores scroll + filters |
| **`COUNTS`** · QG-152 | Header counts; new rows held behind a *show new* bar | the header strip | Counts live, rows never move under the cursor |
| **`KEYNAV`** · QG-167 | Keyboard and browser navigation | feel | ↑↓ + Enter, Esc, middle-click. **Droppable** |
| **`SEARCH`** · QG-164 | Date filter and body-text search | finding a request | Needs only the key |
| **`PURPOSE`** · QG-168 | One-line purpose on every generated case | nothing visible | Every new case carries a non-empty sentence |
| **`PREFILL`** · QG-170 | *Fix & retry* opens New request prefilled | one creation path | Follow-on, **not v1** |
| **`CASES`** · not filed | Cases tab on the detail page | case review | 🔴 **Blocked** — layout not chosen, and needs `PURPOSE` |

## Why this order

**Build the destination before you delete the origin.** `DETAIL` is purely additive — the detail page can
live beside today's queue. That is what makes `DETAIL` and `SWAP` two mergeable tickets instead of one
atomic monster you cannot land safely.

```
 OUTCOME ──► DETAIL ──────► SWAP ──────► COUNTS ──► KEYNAV
   (api)     (additive)     (deletion)              (droppable)
     │
     ├──► SEARCH                    (parallel)
     └──► PURPOSE ──► CASES  🔴 blocked
```

`PREFILL` follows `SWAP`, and is not v1 — in `SWAP` the *Fix & retry* label is text only.

`PURPOSE` exists because the case-review screen renders a case as *name → one plain sentence → tags*, and
**nothing in Harness generates that sentence**. Without it the second line is empty on every row.

## Decisions taken

| Decision | |
|---|---|
| Request key | Sequential `REQ-1042` — sortable, sayable in standup |
| Outcome | Derived on read, never stored. `status` stays raw and is never displayed |
| Needs you | Personal — the signed-in user's own requests. Ordered table, first match wins |
| Author filter | The owner filter. `My requests` (default) / `All requests` / `By email…` |
| Author | The username Harness already holds |
| New rows | Counts live; rows held behind a *show new* bar |
| *Fix & retry* | Opens New request prefilled. **Never** `POST /api/quests/{id}/retry` |

**Still to decide:** which of the three case-review layouts to build. Blocks `CASES` only.

## Deliberately out of scope

| Cut | Why |
|---|---|
| Bulk actions / row checkbox | Every request endpoint takes one id, no delete endpoint exists, and the only `batch` route belongs to the case catalog |
| Feature filter | Live feature values are cut mid-word at ~47 characters. A filter on colliding keys is worse than no filter |
| Team-wide "Needs someone" | v1 is personal. Revisit once QA have used the page |

## The one risk worth naming

`SWAP` deletes the right-hand detail pane. If `DETAIL` shipped thin, QA lose the ability to read a request the day
`SWAP` lands.

**Guard: do not start `SWAP` until QA have used the `DETAIL` page for real work and said it is enough.**
