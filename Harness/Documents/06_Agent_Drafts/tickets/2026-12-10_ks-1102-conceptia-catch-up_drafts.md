# Aloha v2 Conceptia catch-up — ticket drafts

**Status:** Filed 2026-12-10. Assignee Bình Hà Khoa on KS-1321, KS-1322 and KS-1323. · **Date:** 2026-12-10 · **Pack:** `aloha-ui-rewrite` · **Parent programme:** KS-1102 · **Source:** `Aloha Modernization/01_UI_Rewrite_KS-1102/KS-1241_Conceptia_Recheck_2026-12-10.md`

## Decide before filing

1. **File the epic and two stories only.** KS-1304, KS-1316, KS-1317 and KS-1309 already exist, all Development Complete. A search on 10 Dec 2026 found no epic whose summary is a Conceptia catch-up.
2. **Leave those four bugs under KS-1241.** Link them. Do not reparent them and do not write a second bug.
3. **Return KS-1309 only.** The other three pass on the sandbox. They wait for CC-1, then a recheck on Conceptia.
4. **Decline-reason order is still the open line on KS-1309** (“most common first, PO to confirm”). This draft does not choose a new order.

## Drafts

| ID | Type | Summary | Relates to | Jira |
|---|---|---|---|---|
| CC | Epic | Aloha v2 Conceptia catch-up — 10 Dec recheck | KS-1102 · KS-1304 · KS-1309 · KS-1316 · KS-1317 | **KS-1321** |
| CC-1 | Story | CC-1 — Put the sandbox parity build on Conceptia | KS-1304 · KS-1316 · KS-1317 | **KS-1322** |
| CC-2 | Story | CC-2 — Selectivity Metrics lists every decline reason | KS-1309 | **KS-1323** |

**Labels:** `aloha`, `aloha-v2`, `v2-parity`. **Assignee:** BA.

**Filed 2026-12-10.** Jira rejected parent KS-1102 on an Epic (“Please select a valid parent issue”), so KS-1321 is a top-level epic, same shape as KS-1241, and relates to KS-1102. Stories parent KS-1321. Relates links created. KS-1309 comment 21655 posted and the bug moved Development Complete → To Do. KS-1304, KS-1316 and KS-1317 were not transitioned. Assignee on the three new issues: Bình Hà Khoa (`62c28945fa577c57c3b5e1be`). Ha Khoa Dinh was the other name match and was not used. Mockups updated 2026-12-10, light theme only. KS-1322 comment 21657 has three sheets in the KS-1241 shape (current, then expected): CC-1a fund not found, CC-1b overview links, CC-1c manager defaults, under `Harness/Documents/06_Agent_Drafts/mockups/2026-12-10_ks-1322-conceptia-promote/`. KS-1323 comment 21658 keeps the light sheet only. Reason names on the KS-1323 mockup are examples.

---

## CC — Epic

**Summary:** `Aloha v2 Conceptia catch-up — 10 Dec recheck`

```markdown
## Goal

Put the **sandbox parity build** on Conceptia and close the 10 Dec recheck. Success is Conceptia matching the sandbox on KS-1304, KS-1316 and KS-1317, and Selectivity Metrics listing every decline reason on both sites. A new bug for a ticket that already exists is a no-go.

## Scope

* Promote the current sandbox build to Conceptia
* Recheck KS-1304, KS-1316 and KS-1317 on Conceptia after that promote
* Finish KS-1309, the selectivity bug, on both sites
* Demo panels, Solovis Fund Setup, and any Save, Apply or Run stay out

## Sequence

CC-1 promote and recheck → CC-2 selectivity (KS-1309)

## Assignee

BA
```

### Parent

Jira would not accept an Epic under KS-1102. KS-1321 relates to KS-1102 instead.

---

## CC-1 — Story

**Summary:** `CC-1 — Put the sandbox parity build on Conceptia` · **Area label:** `v2-parity`

```markdown
## CC-1 — Conceptia on the sandbox parity build

Deploy the lab sandbox build to Conceptia. On 10 Dec 2026 the sandbox was `main-NOV5Z5XA.js` and Conceptia was `main-L6EXH6LF.js`. Recheck the three tickets that already pass on the sandbox. Those tickets stay the record.

### Acceptance

- [ ] Conceptia serves that sandbox build, or a later build that contains it
- [ ] KS-1304: `/funds/public/99999999`, and a real fund id with no `?source=`, both show "Fund not found" and "This fund could not be found."
- [ ] KS-1316: a public fund row opens `/funds/public/:id?source=solovis` in a new tab; a private fund row opens `/managers/:manager/funds/:id?source=solovis`; cash rows and policy rows have no link
- [ ] KS-1317: the overview asks only for a custom risk benchmark; Asset Class is the first class; Geography is United States; the effective date is filled

### Relates to

KS-1304 · KS-1316 · KS-1317

### Parent

KS-1321
```

---

## CC-2 — Story

**Summary:** `CC-2 — Selectivity Metrics lists every decline reason` · **Area label:** `pipeline`

```markdown
## CC-2 — Selectivity Metrics lists every decline reason

Return KS-1309. Pipeline Dashboard on Conceptia and the sandbox still shows one Decline total per stage and no reason names. The Expected lines already on KS-1309 are the rule, including the open order line. This story adds no second bug and no new sort.

### Acceptance

- [ ] KS-1309 is back in development and remains the only bug for this gap
- [ ] Every decline reason shows with its count under Pre-One Pager, One Pager and Memo
- [ ] Within a stage the order matches KS-1309 once the PO confirms it; until then the most common reason is first
- [ ] A stage with fewer reasons leaves the rest of its column blank
- [ ] Conceptia and the sandbox both pass those lines

### Relates to

KS-1309

### Parent

KS-1321
```

---

## Comment on KS-1309

Filed as comment 21655. KS-1309 is To Do.

```markdown
**FAIL — expected result not met on either site.** Conceptia `main-L6EXH6LF.js` · sandbox `main-NOV5Z5XA.js` · 2026-12-10

Pipeline → Dashboard → Selectivity Metrics. Columns: Pre-One Pager, One Pager, Memo.

| Site | New | Decline |
| --- | --- | --- |
| Conceptia | 176 / 89 / 58 | 65 / 15 / 2 |
| Sandbox | 179 / 91 / 58 | 65 / 15 / 2 |

One Decline row per stage. No reason name, and no control to open reasons.

Full report: `Aloha Modernization/01_UI_Rewrite_KS-1102/KS-1241_Conceptia_Recheck_2026-12-10.md`

**Next:** return KS-1309. No second bug.
```

## Evidence

### CC / CC-1

Checked 10 Dec 2026, signed in as the BA, no Save, Apply or Run.

| Check | Conceptia `main-L6EXH6LF.js` | Sandbox `main-NOV5Z5XA.js` |
| --- | --- | --- |
| KS-1304 unknown id | `/funds/public/99999999` renders a page named `99999999`. Line on screen: "Model results unavailable." | Page title "Fund not found". Body: "This fund could not be found." |
| KS-1304 real id, no source | Not checked | `/funds/public/744` shows the same "Fund not found" message. The working address is `/funds/public/744?source=solovis`. |
| KS-1316 | Biotechnology Value Fund, L.P. (`overview-row-148`) has no link. A click stays on the dashboard. | Biotechnology Value Fund, L.P. is `/funds/public/477?source=solovis`, new tab. YC II LP is `/managers/Y%20Combinator%20%28YC%29/funds/280?source=solovis`, new tab. 10 public links and 137 private links in the expanded table. Total Cash and the three policy rows have no link. |
| KS-1317 | Francisco Partners, `/managers/Francisco%20Partners/funds/309?source=solovis`. Overview: "Choose a Cambridge comparison and a custom risk benchmark." Asset Class and Geography start blank. Effective date 2026-09-30. | Same manager. Overview: "Add a custom risk benchmark in Model Parameters to compare the funds." Asset Class Buyout (5 options, no blank). Geography United States (64 options). Effective date 2026-09-30. No benchmark was added, so the report does not run. |

Assumption, marked as such: Buyout and United States on the sandbox are the KS-1317 defaults, not a saved setup. The same manager was blank on Conceptia the same afternoon, and the sandbox list has no blank first option. The acceptance therefore says "the first class", which was Buyout on this check, matching the note already on KS-1317.

Both sites showed the same book that afternoon: dashboard Dec 09, 2026, NAV $14.06B.

### CC-2

Selectivity text, nothing expandable, no reason titles:

* Conceptia: `New 176 / 89 / 58` and `Decline 65 / 15 / 2`
* Sandbox: `New 179 / 91 / 58` and `Decline 65 / 15 / 2`

KS-1309 status at drafting: Development Complete. Summary: "Pipeline Overview — Selectivity Metrics lists only the top decline reason."
