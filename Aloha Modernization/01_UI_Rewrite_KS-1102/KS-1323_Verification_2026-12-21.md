# KS-1323 verification: Selectivity Metrics decline reasons, 2026-12-21

**Ticket:** [KS-1323](https://gendvn.atlassian.net/browse/KS-1323), CC-2. It was reassigned to the BA by quan on 18 Dec for verification.
**Sites:** v2 lab `aloha-v2.lab.gend.vn`, build **`main-ADNQMMBG.js`** (new since `main-CT62L7ID.js` on 18 Dec). v1 sandbox `workbench-app.lab.gend.vn`. Both call the same API, `workbench-api-sandbox.lab.gend.vn/pipeline/dashboard`.
**Scope:** I changed the date filter only and restored it to 2025-12-21 → 2026-12-21 on both sites. Conceptia was not checked because it has been out of scope since 15 Dec.

## Verdict

**PASS.** The v2 lab shows every reason the API returns, once each, under the right stage and with its count. Those counts add up to each stage's Decline total. The display matches v1 for the same dates.

| Check | Result |
|---|---|
| Reason rows match the API, range 2020-01-01 → 2026-12-21 | ✅ One Pager 6 of 6, Memo 4 of 4, Pre-One Pager 0 of 0 |
| Sum of reason counts = Decline | ✅ One Pager 102 = 102, Memo 20 = 20 |
| Shorter column leaves trailing cells blank | ✅ Memo rows 5–6 blank |
| Only Pre-One Pager, One Pager and Memo shown | ✅ |
| Order = API order (15 Dec PO decision, as v1) | ✅ v2 follows its response. v1 follows its own response. |
| Default range shows totals only | ✅ Both sites show New 179 / 95 / 57 and Decline 63 / 14 / 2, with no reasons in the API |
| v1 parity, same dates | ✅ Same totals, same reason set, same counts |

## Open points (not blocking)

- **API order is not stable.** v1 and v2 called the same endpoint with the same dates a minute apart and got the reasons back in different orders. In both responses Unknown was last. Under the 15 Dec PO decision that is acceptable, because both UIs show the order they receive. A fixed sort would be a new request to the PO.
- **Pre-One Pager:** the API returns no reasons for 482 declines. Both UIs leave the cells blank, as the 15 Dec PO decision says. Whether the backend should send reasons for this stage is a backend question.

---

## Appendix A: Raw reads, range 2020-01-01 → 2026-12-21

**Totals (both sites, both API responses):**

| Stage (API label) | New | Decline | Reasons |
|---|---|---|---|
| 1 - Pre-One Pager | 1125 | 482 | 0 |
| 2 - One Pager | 497 | 102 | 6 |
| 3 - Memo | 252 | 20 | 4 |

The response fields were `selectivityMetrics[]` with `stage`, `new`, `decline` and `declineReason[]`, and each reason had `kill_by` and `count`.

**v2 lab: API response order = displayed order**

| # | One Pager | Memo |
|---|---|---|
| 1 | Update Memo Team Vote — 1 | Deal Team Following Update Memo — 3 |
| 2 | Deal Team Following One-Pager, Prior to Team-Wide Manager Call — 2 | Update Memo Team Vote — 5 |
| 3 | Final Memo Team Vote — 1 | Final Memo Team Vote — 1 |
| 4 | Deal Team Following One-Pager, Following Team-Wide Manager Call — 3 | Unknown — 11 |
| 5 | One-Pager Team Vote — 10 | blank |
| 6 | Unknown — 85 | blank |

**v1 sandbox: API response order = displayed order**

| # | One Pager | Memo |
|---|---|---|
| 1 | Deal Team Following One-Pager, Following Team-Wide Manager Call — 3 | Update Memo Team Vote — 5 |
| 2 | One-Pager Team Vote — 10 | Final Memo Team Vote — 1 |
| 3 | Final Memo Team Vote — 1 | Deal Team Following Update Memo — 3 |
| 4 | Update Memo Team Vote — 1 | Unknown — 11 |
| 5 | Deal Team Following One-Pager, Prior to Team-Wide Manager Call — 2 | blank |
| 6 | Unknown — 85 | blank |

## Appendix B: Method

- I installed a read-only response capture in each page and compared it with the rendered table. The capture recorded `/pipeline/dashboard` responses.
- On v2, the native date input lost focus during the reload after each keystroke, so typing produced `0020-10-12`. I set the Start Date by script instead: the value setter followed by `input` and `change` events. On v1 I typed into the PrimeNG text field and pressed Enter.
- The v2 lab session had expired on first load, so the API returned 401 and the page went to `/sign-in-error`. **Sign in again** restored it through Microsoft SSO without a password.
