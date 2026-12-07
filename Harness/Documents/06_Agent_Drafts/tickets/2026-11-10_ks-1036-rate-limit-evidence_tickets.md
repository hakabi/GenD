# KS-1036 — rate-limit evidence comment

**Action (instructed by BA 2026-11-10 — "Yes, comment KS-1036"):** post the first observed `RATE_LIMITED` evidence from the KS-988 Fourth Time Test (Cursor half). No status change.

Why: the UAT note (comment 21278, 2026-10-30) marked PASS but saw no `RATE_LIMITED` response, because each sandbox call opened a new session.

---

## Comment (as posted)

~~~markdown
**Throttle observed — PASS with one question (N-43)** — KS-988 Fourth Time Test · Cursor (`mcp-remote --transport sse-only`), one session · 2026-11-10 UTC · build not exposed by server

Method from comment 21251: 25 × `get_funds {"limit":1,"offset":0}` sent together in one session.

| Outcome | Count | Response |
| --- | --- | --- |
| Success | 23 | `success: true`, 1 of 979 |
| Limited | 2 | `success: false`, `error: "RATE_LIMITED"`, "Rate limit exceeded. Retry after 877 ms." (`retryAfterMs: 877`) / "… 465 ms." (`retryAfterMs: 465`) |

No crash, no stack trace, no fund row on the limited calls.

N-43 (Info): 2 limited, not the 5 that "calls from the 21st on" predicts. This fits a sliding 10 s window if the burst ran past 10 s; per-call timings were not recorded. Dev: is the window sliding or fixed?

⚠️ Not observed: per-user limits (per-session only, as noted in 21251).

Full report: `KS-988 - Cursor Result.md` on [KS-988](https://gendvn.atlassian.net/browse/KS-988).
~~~

## Posted (2026-11-10)

Comment **21399** on KS-1036; returned body matches the draft. No status change (KS-1036 stays Ready for UAT).
