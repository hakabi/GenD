# KS-1094 — OAuth identity forwarding, recheck on 0.9.18

**Verdict: PASS on identity forwarding.** All three user-scoped tools now use the caller's identity, and the `user=` override is gone from `get_rating_details`. **Caveat:** "returns that user's own data" can't be shown, because this account has 0 rating rows. That positive check, and the S1 question, belong to [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s two-account comparison, which is still blocked on Q1.

Posted as KS-1094 comment `21286` (2026-10-30 10:06Z). It's the draft below, plus one line noting that Cursor independently shows the same ratings-tool results (KS-1186 run, 09:29Z). Ticket status unchanged at the time (Development Complete). **2026-11-02 07:13–07:14Z:** Ha Khoa Dinh (assignee) added PASS comment `21288` and moved the ticket Development Complete → In Progress → **Ready for UAT**. That comment doesn't carry the 0-rows / KS-1077 caveat.

| | |
|---|---|
| **Ticket** | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094), Development Complete · gates KS-1077 · related KS-1133, KS-1186 |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (test environment) |
| **Build** | `0.9.18` |
| **Client** | Claude Code desktop via the claude.ai `conceptia-aloha` connector. Cursor half not run |
| **Run window** | 2026-10-30, after 09:18Z |
| **Caller** | `binh.ha@conceptia.com` |
| **Override probe** | Used a nonexistent address (`qa.nonexistent.probe@conceptia.com`), so a working override couldn't return anyone's data |

## Results vs the ticket's Expected

| Check | 10-21 (`0.9.15`, 10-21 plan C5) | Today (`0.9.18`) |
|---|---|---|
| `get_user_info` returns the caller | ✓ | ✓ `binh.ha@conceptia.com` |
| `list_rating_details_by_user` resolves the caller and doesn't fail closed on missing identity | ✓ | ✓ `No rating detail rows found for this user` (identity resolved; 0 rows) |
| `get_rating_details` scoped to the caller | ✗ `user='None'` | **✓ `user='binh.ha@conceptia.com'`** |
| `user=` override ignored | ✗ the override was honoured | **✓ on `get_rating_details`:** a nonexistent `user` is ignored and the response still says `user='binh.ha@conceptia.com'`. **Inconclusive on `list_rating_details_by_user`:** its message doesn't echo the user |
| Returns the caller's own rows | — | **Not demonstrable:** the caller has 0 rows |

**On the open `MCP_DEFAULT_USER_EMAIL` question:** both ratings tools' descriptions now say *"Always scoped to the signed-in user (gateway identity); a user argument is not accepted."* They no longer mention a default-email fallback. **This is not proof the fallback is gone.** Only a request with no identity would show it, and a client can't send one.

## Still open (not KS-1094)

- **KS-1077's two-account comparison.** It needs two Azure AD accounts that both have `rating_detail` rows (Q1, BA asking QA/PO). It's the only test that settles S1.
- **KS-1186 AC2.** The datalake session runs as a different principal than the caller (2026-10-30), so per-user scoping relies on this MCP-layer identity being right. That makes this fix load-bearing.
- **`list_rating_details_by_user` doesn't echo the user it resolved.** S4 suggestion: echo it like `get_rating_details` does, so scoping is observable.
- **NEW-58 (was `NONE-1`) still reproduces on `0.9.18`:** omitted parameters are rendered as `type='None'` / `source='None'` in the not-found message. It was drafted on 10-21 and isn't filed yet (`KS-TBD`).

---

## Appendix — evidence

| Call | Response |
|---|---|
| `get_user_info {}` | `{"success": true, "data": {"email": "binh.ha@conceptia.com"}}` |
| `list_rating_details_by_user {"limit":3}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0` |
| `get_rating_details {"id":"500"}` | `success: false` · `No rating detail found for id='500' type='None' user='binh.ha@conceptia.com' source='None'` |
| `get_rating_details {"id":"500","user":"qa.nonexistent.probe@conceptia.com"}` | `success: false` · `No rating detail found for id='500' type='None' user='binh.ha@conceptia.com' source='None'`. **The override was ignored** |
| `list_rating_details_by_user {"limit":3,"user":"qa.nonexistent.probe@conceptia.com"}` | `success: true` · `No rating detail rows found for this user (gend_ks_db.rating_detail).` · `row_count: 0`. Can't tell which user was used |

10-21 baseline (from `Harness/Documents/06_Agent_Drafts/plans/2026-10-21_ks-1066-reverification_plan.md`, line 102): `get_rating_details {"id":"500"}` → `…user='None'…` ✗; with `user=<own email>` → user echoed. That partial result was never posted to KS-1094.

### Draft Jira comment for KS-1094

> **PASS — identity forwarding** · build `0.9.18` · Claude Code desktop via claude.ai `conceptia-aloha` connector · 2026-10-30
>
> - `get_user_info` → `binh.ha@conceptia.com`.
> - `list_rating_details_by_user {"limit":3}` → `No rating detail rows found for this user`. Identity is resolved and nothing fails closed.
> - `get_rating_details {"id":"500"}` → `…user='binh.ha@conceptia.com'…`. **On 10-21 (`0.9.15`) this was `user='None'`.**
> - **Override removed:** `get_rating_details` with `user` set to a nonexistent address still reports `user='binh.ha@conceptia.com'`.
>
> ⚠️ "Returns that user's own data" isn't demonstrable: this account has 0 rating rows. That check, and the S1 question, stay with KS-1077's two-account comparison (needs two accounts with rows). The tool descriptions no longer mention an `MCP_DEFAULT_USER_EMAIL` fallback, but a client can't prove the fallback is gone.
>
> S4 suggestion: `list_rating_details_by_user` should echo the resolved user, as `get_rating_details` does.
>
> Evidence: `Test Result/KS-1094 recheck 0.9.18 (2026-10-30).md`
