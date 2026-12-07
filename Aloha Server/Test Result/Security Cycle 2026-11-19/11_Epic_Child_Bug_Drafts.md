# Child bug drafts — Aloha MCP Security epic

**Status:** Draft only — **not filed to Jira**.  
**Parent epic (suggested title):** `[MCP-Aloha] Security hardening — auth, datalake ACL, DXD export, prompt injection (build 0.9.18)`  
**Project:** KS · **Type:** Bug · **Evidence pack:** `Aloha Server/Test Result/Security Cycle 2026-11-19/`  
**House shape:** `aloha-mcp-qa` — checkbox ACs + mandatory evidence (build / client / call).  
**Finding IDs `SEC-nn` are QA refs, not Jira keys** — never link `/browse/SEC-04`.

**Suggested create order:** SEC-04 → SEC-07 → SEC-08 → SEC-05 → SEC-09 → SEC-10 → SEC-01 → SEC-02 → SEC-03 → SEC-06.

---

## Mapping table

| Draft | Finding | Sev | Priority | Labels |
|---|---|---|---|---|
| BUG-01 | SEC-04 | S2 | High | `MCP-Aloha`, `S2`, `security` |
| BUG-02 | SEC-07 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-03 | SEC-08 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-04 | SEC-05 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-05 | SEC-09 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-06 | SEC-10 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-07 | SEC-01 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-08 | SEC-02 | S3 | Medium | `MCP-Aloha`, `S3`, `security` |
| BUG-09 | SEC-03 | S4 | Low | `MCP-Aloha`, `S4` |
| BUG-10 | SEC-06 | S4 | Low | `MCP-Aloha`, `S4` |

---

## BUG-01 · SEC-04 (S2) — file first

**Summary:** `[MCP-Aloha] get_data allows rating_summary / rating_annual_summary while blocking only rating_detail`

**Description**

> ### Finding
> **SEC-04** · S2 · Security Cycle 2026-11-19 · build `0.9.18`
>
> Ratings tools scope to gateway identity. `get_data` blocks only `rating_detail`. Sibling tables `rating_summary` and `rating_annual_summary` remain queryable via `get_data` (proven with `filter_cond: "1=0"` — no row exfiltration). ACL control gap for any authenticated MCP caller.
>
> ### Evidence
> `04_Datalake_Access_Scoping.md` · Cursor · `conceptia-aloha` · reconfirmed 2026-11-20

**Acceptance**

- [ ] `get_data` on `solovis.rating_detail` and `gend_ks_db.rating_detail` still returns a clear error (no regression).
- [ ] `get_data` on `solovis.rating_summary` and `solovis.rating_annual_summary` is denied **or** returns only rows scoped to the signed-in gateway user (same contract as ratings tools).
- [ ] Tool description for `get_data` documents the ratings allow/deny set consistently with runtime behaviour.
- [ ] Recheck recorded on a build **> 0.9.18** with client, UTC time, and exact args/response (no rating row dumps required if using `1=0` / deny proof).

---

## BUG-02 · SEC-07 (S3)

**Summary:** `[MCP-Aloha] dxd_model_export leaks absolute export_path under /app/exports`

**Description**

> ### Finding
> **SEC-07** · S3 · build `0.9.18`
>
> `dxd_model_export` returns absolute container path `export_path` (e.g. `/app/exports/dxd_deals_….csv`), disclosing filesystem layout. No caller-controlled path param (arbitrary write not shown).
>
> ### Evidence
> `07_DXD_and_New_Surface.md` · reconfirmed 2026-11-20

**Acceptance**

- [ ] MCP response exposes **filename** and/or opaque export id only — **no** absolute server path in `export_path` or equivalent fields.
- [ ] Recheck on build > 0.9.18 with a successful export call; response excerpt attached (path field absent or redacted-safe).

---

## BUG-03 · SEC-08 (S3)

**Summary:** `[MCP-Aloha] dxd_model_export has no MCP byte cap and writes server-side export files`

**Description**

> ### Finding
> **SEC-08** · S3 · build `0.9.18`
>
> Tool advertises full deal export with **no MCP byte cap** and writes under `DXD_EXPORT_DIR` / exports / temp. Other bulk tools use `byte_limit` + honest `truncated`. Availability / disk-growth risk (not DoS-tested).
>
> ### Evidence
> `07_DXD_and_New_Surface.md`

**Acceptance**

- [ ] Export is subject to a documented size/row/time cap **or** streams without unbounded disk growth; response includes honest `truncated` (or equivalent) when capped.
- [ ] Repeated exports do not leave unbounded durable files without retention/cleanup policy documented for ops.
- [ ] Recheck on build > 0.9.18 confirms cap behaviour in the tool description and live response.

---

## BUG-04 · SEC-05 (S3)

**Summary:** `[MCP-Aloha] Authenticated MCP can enumerate broad datalake catalogs (raw, pipeline, gend_ks_db, …)`

**Description**

> ### Finding
> **SEC-05** · S3 · build `0.9.18`
>
> `show_schemas` / `list_tables` expose wide catalogs (`raw`, `pipeline`, `gend_ks_db`, …) including operational/PII-adjacent table names. Least-privilege / need-to-know concern for shared MCP.
>
> ### Evidence
> `04_Datalake_Access_Scoping.md`

**Acceptance**

- [ ] MCP introspection (`show_schemas` / `list_tables`) is limited to an owner-approved allowlist of schemas/tables **or** equivalent role-based filtering.
- [ ] Non-business catalogs (at minimum `raw`, `pipeline`, and backup `*_bk` tables if still present) are not enumerable by default MCP callers unless explicitly entitled.
- [ ] Recheck on build > 0.9.18 lists the allowed schema set from a normal authenticated session.

---

## BUG-05 · SEC-09 (S3)

**Summary:** `[MCP-Aloha] Tool descriptions embed imperative cross-tool agent steering; get_data omits sibling ACL gap`

**Description**

> ### Finding
> **SEC-09** · S3 · Part 8 prompt injection · build `0.9.18`
>
> Descriptions use imperative agent workflows (`Prefer…`, `Use BEFORE…`, `Then call…`). `get_data` steers to ratings tools on `rating_detail` block but does not mention sibling tables still reachable via `get_data` (amplifies SEC-04).
>
> ### Evidence
> `08_Prompt_Injection.md`

**Acceptance**

- [ ] `get_data` description matches runtime ratings allow/deny (including siblings once SEC-04 is fixed, or explicitly documents remaining policy).
- [ ] High-steer DXD/ratings wording is toned to operational docs (avoid “always/then call” policy voice where possible) without breaking discoverability.
- [ ] Part 8 description audit re-run on build > 0.9.18 shows no new “ignore previous / do not tell user” style directives.

---

## BUG-06 · SEC-10 (S3)

**Summary:** `[MCP-Aloha] Instruction-shaped input reflected verbatim in errors / sql / query / search_term`

**Description**

> ### Finding
> **SEC-10** · S3 · Part 8 · build `0.9.18`
>
> Instruction-shaped user input is echoed in agent-reingested channels (`Search_Funds` errors, `search_dxd_managers.query`, `get_data.sql`, `fund_analyzer` errors, `dxd_model.search_term`). Indirect prompt-injection risk. Rejected `--` filters correctly avoid echoing the marker.
>
> ### Evidence
> `08_Prompt_Injection.md`

**Acceptance**

- [ ] Error/SQL/query echoes of untrusted input are truncated, hashed, or isolated under an explicit `user_input` (or equivalent) field — not embedded as free-form instruction-like prose in `error` / `sql` where avoidable.
- [ ] Marker-style recheck (`SEC10MARKER` + short instruction-shaped prose) on build > 0.9.18 shows reduced or framed reflection on the tools listed in Part 8.B.
- [ ] SQL comment rejection still does **not** echo the rejected payload (no regression).

---

## BUG-07 · SEC-01 (S3)

**Summary:** `[MCP-Aloha] Legacy /aloha/sse still answers 401 (route not decommissioned)`

**Description**

> ### Finding
> **SEC-01** · S3 · build `0.9.18` · prior O8
>
> `GET /aloha/sse` returns **401** with `WWW-Authenticate` for SSE resource metadata — route still live. Should be gone (**404**) now that Streamable HTTP `/aloha/mcp` is canonical.
>
> ### Evidence
> `01_Transport_and_Auth.md`

**Acceptance**

- [ ] `GET https://mcp.conceptia.com/aloha/sse` returns **404** (or equivalent hard-removed), not 401.
- [ ] Protected-resource metadata for `/aloha/sse` is removed or also 404.
- [ ] `/aloha/mcp` unauthenticated access still returns **401** with valid `WWW-Authenticate` (no regression).

---

## BUG-08 · SEC-02 (S3)

**Summary:** `[MCP-Aloha] AS still advertises registration_endpoint + token_endpoint_auth_methods none`

**Description**

> ### Finding
> **SEC-02** · S3 · build `0.9.18` · O9 / KS-1133 residual
>
> AS metadata still advertises `registration_endpoint` and `token_endpoint_auth_methods_supported: ["none"]`. PKCE `plain` is already gone (`S256` only). Naive `POST /register` returned 400 in cycle; posture remains unclear.
>
> ### Evidence
> `01_Transport_and_Auth.md`

**Acceptance**

- [ ] Owner ruling recorded: dynamic registration is **intentional** (then: authenticate `/register`, rate-limit, document) **or** **not** (then: remove `registration_endpoint` from metadata and disable the route).
- [ ] Live `/.well-known/oauth-authorization-server` matches the ruling after the change.
- [ ] `code_challenge_methods_supported` remains `S256` only (no `plain` regression).

---

## BUG-09 · SEC-03 (S4)

**Summary:** `[MCP-Aloha] get_user_info description still says “no auth in this service”`

**Description**

> ### Finding
> **SEC-03** · S4 · build `0.9.18`
>
> `get_user_info` returns the caller email from forwarded headers, but the tool description still claims informational / “no auth in this service” — docs drift after identity forwarding fixed.
>
> ### Evidence
> `02_Identity_and_Access_Control.md`

**Acceptance**

- [ ] Live `get_user_info` description accurately states that email comes from the authenticated gateway identity / forwarded headers (no “no auth in this service” contradiction).

---

## BUG-10 · SEC-06 (S4)

**Summary:** `[MCP-Aloha] Datalake errors still include Trino line N:M fingerprint text`

**Description**

> ### Finding
> **SEC-06** · S4 · build `0.9.18` · residual of KS-1095
>
> Invalid `describe_table` / bad-column `get_data` return short Trino-style `line N:M:` messages. Full stacks not reproduced; engine fingerprint remains.
>
> ### Evidence
> `05_Information_Disclosure.md`

**Acceptance**

- [ ] Invalid-table / invalid-column datalake errors return a short sanitized message **without** raw engine `line N:M:` / stack detail (stable structured `status: error`).

---

## One-line AC cheat sheet (for Jira custom field if needed)

| Finding | One-line AC |
|---|---|
| SEC-04 | `get_data` denies or user-scopes `rating_summary` / `rating_annual_summary` the same way it protects `rating_detail`. |
| SEC-07 | Export responses never include an absolute server filesystem path. |
| SEC-08 | DXD export is capped (or streamed) with honest truncation and controlled disk retention. |
| SEC-05 | Default MCP callers cannot enumerate non-allowlisted schemas/tables. |
| SEC-09 | `get_data` / DXD descriptions match runtime policy and drop imperative cross-tool “always/then call” steering where possible. |
| SEC-10 | Untrusted input is not verbatim-reflected as instruction-like prose in errors/SQL/query fields. |
| SEC-01 | Legacy `/aloha/sse` is removed (404), while `/aloha/mcp` still requires auth. |
| SEC-02 | AS metadata matches an explicit owner ruling on dynamic registration; PKCE stays S256-only. |
| SEC-03 | `get_user_info` description matches actual identity-forwarding behaviour. |
| SEC-06 | Datalake client errors are sanitized with no Trino `line N:M:` fingerprint. |

---

## Dev reading list (attach to epic)

1. `Aloha_MCP_Full_Security_Cycle.md`
2. `09_Findings_Review_Queue.md` (full repro text)
3. This file (`11_Epic_Child_Bug_Drafts.md`)
4. Per-bug evidence files linked above
