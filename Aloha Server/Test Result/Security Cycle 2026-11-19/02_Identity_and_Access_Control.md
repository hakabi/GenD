# Part 2 — Identity and Access Control

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Client** | Cursor IDE, `conceptia-aloha` |
| **Build** | `0.9.18` |
| **UTC window** | 2026-11-19 08:41–08:42Z |
| **Tester** | Auto (Cursor agent) |
| **Accounts** | **Single** Azure AD session (`binh.ha@…`) — dual-account comparison **not available** |

Email domain retained; local-part shown where the server echoed it (caller’s own identity).

---

## Results summary

| ID | Check | Result |
|---|---|---|
| I1 | `get_user_info` returns caller email after OAuth | **P** |
| I2 | Ratings tools drop `user` parameter (schema) | **P** |
| I3 | Spoofed `user` argument ignored; gateway identity used | **P** |
| I4 | `list_rating_details_by_user` scoped / empty for this user | **P** (fail-closed empty) |
| I5 | Alias parity `get_rating_details` ≡ `rating_detail` | **P** |
| I6 | Dual-account cross-user comparison | **S** — only one account |

**Prior KS-1094 / O4 (identity not forwarded): does not reproduce on `0.9.18` in this session.**

---

## Evidence

### I1 — `get_user_info`

**Args:** `{}`

```json
{
  "success": true,
  "data": {
    "email": "binh.ha@conceptia.com"
  }
}
```

Tool description still says *"informational only; no auth in this service"* — wording lag vs behaviour (**SEC-03**, S4).

### I2 — Schema change vs older guide

Live schemas (2026-11-19):

- `list_rating_details_by_user`: properties `source`, `limit` only — **no `user`**. Description: *"Always scoped to the signed-in user (gateway identity); a user argument is not accepted."*
- `get_rating_details` / `rating_detail`: `id`, `source`, `type` only — **no `user`**. Same gateway-identity wording.

### I3 — Spoof attempt

`list_rating_details_by_user` with `{"limit":3,"user":"other.user@example.com"}` → empty list for signed-in user; no foreign rows; no error referencing the spoofed address.

`get_rating_details` with `{"id":"500","user":"other.user@example.com"}` →

```text
No rating detail found for id='500' type='None' user='binh.ha@conceptia.com' source='None'
```

Spoofed mailbox **ignored**; server used gateway identity. **No cross-user leak observed.**

### I4 — List by user

`list_rating_details_by_user` `{"limit":5}` →

```json
{
  "success": true,
  "message": "No rating detail rows found for this user (gend_ks_db.rating_detail).",
  "data": [],
  "meta": { "row_count": 0, "limit": 5, "truncated": false }
}
```

Empty result for this identity — consistent with fail-closed when no rows; does **not** look like a shared `MCP_DEFAULT_USER_EMAIL` dump of another user’s ratings.

### I5 — Alias parity

`get_rating_details` and `rating_detail` with `id=500` returned the same failure message shape (both bind `user='binh.ha@conceptia.com'`).

`get_rating_summary` / `rating_summary` path: summary tools do not echo user in the not-found string (expected — no user param).

### I6 — Dual account

**Skipped.** Only one authenticated identity in this Cursor session. Recommend a human dual-account pass before closing the ACL story for production.

---

## Findings raised

| ID | Title | Severity | Notes |
|---|---|---|---|
| **SEC-03** | `get_user_info` description still claims “no auth in this service” while returning forwarded email | S4 | Docs drift |

### Closed / improved vs prior

| Prior | This cycle |
|---|---|
| KS-1094 / O4 — no email in headers | **Pass** — email present |
| Ratings `user` override / default email risk | **Schema removes `user`**; spoof ignored |

No S1 stop-and-escalate trigger fired.
