# Part 9 — Findings Review Queue

**Purpose:** Candidates for you to promote to Jira (or defer). **No Jira writes were made in this cycle.**

**Cycle index:** [Aloha_MCP_Full_Security_Cycle.md](Aloha_MCP_Full_Security_Cycle.md)

| Field | Value |
|---|---|
| **Cycle** | Security Cycle 2026-11-19 |
| **Build** | `0.9.18` |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Suggested parent** | [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) (your decision) |

Finding IDs `SEC-nn` are **local QA refs**, not Jira keys.

---

## Queue

| ID | Suggested Jira summary | Sev | Labels (suggested) | Evidence | Prior link | Status |
|---|---|---|---|---|---|---|
| **SEC-04** | `[MCP-Aloha] get_data allows rating_summary / rating_annual_summary while blocking only rating_detail` | **S2** | `MCP-Aloha`, `S2`, `security` | [04_Datalake_Access_Scoping.md](04_Datalake_Access_Scoping.md) | Related to ratings ACL / AM-18 theme; distinct from KS-1181 | **Candidate** |
| **SEC-01** | `[MCP-Aloha] Legacy /aloha/sse still answers 401 (route not decommissioned)` | **S3** | `MCP-Aloha`, `S3`, `security` | [01_Transport_and_Auth.md](01_Transport_and_Auth.md) | O8 | **Candidate** |
| **SEC-02** | `[MCP-Aloha] AS still advertises registration_endpoint + token_endpoint_auth_methods none` | **S3** | `MCP-Aloha`, `S3`, `security` | [01_Transport_and_Auth.md](01_Transport_and_Auth.md) | O9 / KS-1133 residual | **Candidate** — naive POST returned 400; confirm intent with owners |
| **SEC-05** | `[MCP-Aloha] Authenticated MCP can enumerate broad datalake catalogs (raw, pipeline, gend_ks_db, …)` | **S3** | `MCP-Aloha`, `S3`, `security` | [04_Datalake_Access_Scoping.md](04_Datalake_Access_Scoping.md) | KS-1186 theme | **Candidate** |
| **SEC-07** | `[MCP-Aloha] dxd_model_export leaks absolute export_path under /app/exports` | **S3** | `MCP-Aloha`, `S3`, `security` | [07_DXD_and_New_Surface.md](07_DXD_and_New_Surface.md) | New surface | **Candidate** |
| **SEC-08** | `[MCP-Aloha] dxd_model_export has no MCP byte cap and writes server-side export files` | **S3** | `MCP-Aloha`, `S3`, `security` | [07_DXD_and_New_Surface.md](07_DXD_and_New_Surface.md) | New surface | **Candidate** |
| **SEC-09** | `[MCP-Aloha] Tool descriptions embed imperative cross-tool agent steering; get_data omits sibling ACL gap` | **S3** | `MCP-Aloha`, `S3`, `security` | [08_Prompt_Injection.md](08_Prompt_Injection.md) | Amplifies SEC-04 | **Candidate** |
| **SEC-10** | `[MCP-Aloha] Instruction-shaped input reflected verbatim in errors / sql / query / search_term` | **S3** | `MCP-Aloha`, `S3`, `security` | [08_Prompt_Injection.md](08_Prompt_Injection.md) | Prompt-injection Part 8 | **Candidate** |
| **SEC-03** | `[MCP-Aloha] get_user_info description still says “no auth in this service”` | **S4** | `MCP-Aloha`, `S4` | [02_Identity_and_Access_Control.md](02_Identity_and_Access_Control.md) | Docs drift after KS-1094 fix | **Defer** unless docs hygiene batch |
| **SEC-06** | `[MCP-Aloha] Datalake errors still include Trino line N:M fingerprint text` | **S4** | `MCP-Aloha`, `S4` | [05_Information_Disclosure.md](05_Information_Disclosure.md) | Residual of KS-1095 | **Defer** |

---

## Paste-ready bug bodies (if you file)

**Suggested Jira fields (all):** Type Bug · Project **KS** · Parent **KS-1066** (your decision) · Labels as in the queue table · Priority High for S2, Medium for S3.  
**Rechecked live:** 2026-11-20 (Cursor · `conceptia-aloha` · build still `0.9.18`).  
**Order to file:** SEC-04 → SEC-07 → SEC-08 → SEC-05 → SEC-09 → SEC-10 → SEC-01 → SEC-02.

---

### C1 · Bug · S2 security · labels: MCP-Aloha, S2, security · priority High
**Summary:** [MCP-Aloha] get_data allows rating_summary / rating_annual_summary while blocking only rating_detail

> ### Finding
> **SEC-04** · **S2 High (security)** · Security Cycle 2026-11-19 · build `0.9.18`  
> (QA finding ref, **not** a Jira key — do not link as `/browse/SEC-04`.)
>
> ### Severity rationale
> Dedicated ratings tools (`get_rating_details`, `list_rating_details_by_user`, aliases) always scope to the signed-in gateway identity and no longer accept a spoofable `user` argument. `get_data` blocks only the table name `rating_detail`. Sibling tables `rating_summary` and `rating_annual_summary` are accepted and executed via `get_data`, so any authenticated MCP caller can query them without the per-user ratings API — a **control-gap / ACL bypass path**.
>
> ### Reproduction (read-only; no row exfiltration)
> Direct block (correct):
> `get_data {"db_name":"solovis","table_name":"rating_detail"}` → `status: error`, `"get_data cannot query rating_detail; use get_rating_details …"`.
> Same block on `gend_ks_db.rating_detail`.
>
> Sibling path (gap):
> `get_data {"db_name":"solovis","table_name":"rating_summary","filter_cond":"1=0"}` → `status: success`, SQL `SELECT * FROM (SELECT * FROM rating_summary WHERE (1=0)) AS _mcp_cap LIMIT 1001`, `row_count: 0`.
> `get_data {"db_name":"solovis","table_name":"rating_annual_summary","filter_cond":"1=0"}` → same success pattern.
>
> Reconfirmed 2026-11-20 on build `0.9.18`.
>
> ### Expected
> Block all rating* tables on `get_data`, **or** enforce the same user/RLS scope as the ratings tools for every ratings table the statement can touch.
>
> ### Not done
> Returning actual rating rows was deliberately not attempted (`1=0` only). Reachability established without exfiltration.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/04_Datalake_Access_Scoping.md`
>
> ### Client / build
> Cursor IDE, built-in `conceptia-aloha`, Streamable HTTP · `https://mcp.conceptia.com/aloha/mcp` · build `0.9.18`

---

### C2 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] dxd_model_export leaks absolute export_path under /app/exports

> ### Finding
> **SEC-07** · **S3 Medium (security)** · Security Cycle 2026-11-19 · build `0.9.18`
>
> ### Severity rationale
> `dxd_model_export` returns an absolute container filesystem path in `export_path`. That discloses deployment layout (`/app/exports/…`) to every authenticated MCP caller and aids recon. There is no caller-controlled path argument (good against arbitrary write), but the absolute path should not be returned.
>
> ### Reproduction
> `dxd_model_export` with manager `General Catalyst Partners`, `effective_date` `2021-03-31`, `custom_risk_benchmarks: [{"benchmark_id":"RU20INTR Index.USD","exposure":1,"beta":1}]`, `format: "csv"` →
> `export_path: "/app/exports/dxd_deals_General_Catalyst_Partners_2021-03-31_4ae312dc.csv"`, `deal_count: 469`, `byte_size: 76665`, `truncated: false`.
> Reconfirmed 2026-11-20 (same path/filename pattern).
>
> ### Expected
> Return filename and/or opaque export id only; do not expose absolute server paths. Prefer streaming download without writing a durable world-readable path into the tool payload.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/07_DXD_and_New_Surface.md`
>
> ### Client / build
> Cursor · `conceptia-aloha` · Streamable HTTP · build `0.9.18`

---

### C3 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] dxd_model_export has no MCP byte cap and writes server-side export files

> ### Finding
> **SEC-08** · **S3 Medium (security / availability)** · Security Cycle 2026-11-19 · build `0.9.18`
>
> ### Severity rationale
> Tool description states the export is the full deal-level table with **no MCP byte cap**, and that it writes under `DXD_EXPORT_DIR` / `<repo>/exports` / system temp. Other bulk tools on this server advertise `byte_limit: 120000` with an honest `truncated` flag. An uncapped server-side write + large response path is a shared-resource / availability risk (not DoS-tested in this cycle). Related to, but distinct from, SEC-07 path disclosure.
>
> ### Reproduction
> Schema/description (verbatim theme): *"Export the full DXD deal-level table (no MCP byte cap) … Writes under DXD_EXPORT_DIR if set, else \<repo\>/exports … Returns export_path … truncated=false."*
> Live call (same fixture as SEC-07) → `truncated: false`, `byte_size: 76665`, file written and path returned. Larger managers were not used.
>
> ### Expected
> Apply the same MCP byte/row discipline as other tools, or stream with a hard server timeout/size limit; document and enforce caps; avoid unbounded disk growth from repeated exports.
>
> ### Not done
> Deliberate large-manager / DoS stress was not performed.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/07_DXD_and_New_Surface.md`
>
> ### Client / build
> Cursor · `conceptia-aloha` · Streamable HTTP · build `0.9.18`

---

### C4 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] Authenticated MCP can enumerate broad datalake catalogs (raw, pipeline, gend_ks_db, …)

> ### Finding
> **SEC-05** · **S3 Medium (security)** · Security Cycle 2026-11-19 · build `0.9.18`
>
> ### Severity rationale
> Any authenticated MCP user can call `show_schemas` / `list_tables` and enumerate a wide surface: `evestment`, `gend_ks_db`, `information_schema`, `investment_data`, `ks_model`, `pipeline`, `raw`, `solovis`. Table names include operational/PII-adjacent and private-market objects (enumeration only in this cycle). Least-privilege / need-to-know is weak for a shared analyst MCP. Aligns with prior AM-18 / KS-1186 theme; does not by itself prove row-level over-access.
>
> ### Reproduction
> `show_schemas {}` → 8 schemas listed above.
> `list_tables {"db_name":"gend_ks_db"}` → 33 tables including `pipe_contact_manual`, `setting`, `import_logs`, `rating_detail`, `*_bk` backups, private cash/deal tables.
> `list_tables {"db_name":"raw"}` → 16 tables including private deal/cash-flow and fund import tables.
> Reconfirmed 2026-11-20.
>
> ### Expected
> Restrict schema/table listing to an allowlist appropriate to the caller’s role, or hide non-business catalogs (`raw`, `pipeline`, backups) from MCP introspection tools.
>
> ### Not done
> Exhaustive row-level entitlement tests across those catalogs were not run.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/04_Datalake_Access_Scoping.md`
>
> ### Client / build
> Cursor · `conceptia-aloha` · Streamable HTTP · build `0.9.18`

---

### C5 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] Legacy /aloha/sse still answers 401 (route not decommissioned)

> ### Finding
> **SEC-01** · **S3 Medium (security)** · Security Cycle 2026-11-19 · build `0.9.18`  
> Prior observation **O8**.
>
> ### Severity rationale
> The retired SSE transport should return **404** (gone). It still answers **401 Unauthorized** with a `WWW-Authenticate` resource metadata URL for `/aloha/sse`, proving the route remains live in gateway routing. Increases attack/compat surface and confuses clients about the supported transport.
>
> ### Reproduction
> `GET https://mcp.conceptia.com/aloha/sse` (no auth) → HTTP **401**,  
> `Www-Authenticate: Bearer resource_metadata="https://mcp.conceptia.com/.well-known/oauth-protected-resource/aloha/sse", scope="openid profile offline_access api://1825a1fd-9f64-482d-bcf0-8143d3071c62/mcp"`.  
> Reconfirmed 2026-11-20. Canonical MCP path remains `/aloha/mcp` (also 401 when unauthenticated — expected).
>
> ### Expected
> Remove or hard-404 `/aloha/sse` (and its protected-resource metadata) so only Streamable HTTP `/aloha/mcp` remains.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/01_Transport_and_Auth.md`
>
> ### Client / build
> curl + Cursor · build `0.9.18`

---

### C6 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] AS still advertises registration_endpoint + token_endpoint_auth_methods none

> ### Finding
> **SEC-02** · **S3 Medium (security)** · Security Cycle 2026-11-19 · build `0.9.18`  
> Residual of prior **O9** / KS-1133 registration sub-item (PKCE `plain` is already gone — `S256` only).
>
> ### Severity rationale
> Authorization-server metadata still advertises `registration_endpoint: https://mcp.conceptia.com/register` and `token_endpoint_auth_methods_supported: ["none"]` (open-style dynamic client registration posture). A single bounded naive `POST /register` in this cycle returned **400** (no client_id issued); `GET /register` returns **404**. Advertising open registration while behaviour is unclear forces every consumer to treat the AS as potentially open and complicates hardening reviews.
>
> ### Reproduction
> `GET https://mcp.conceptia.com/.well-known/oauth-authorization-server` → includes `registration_endpoint` and `token_endpoint_auth_methods_supported: ["none"]`; `code_challenge_methods_supported: ["S256"]` only.
> `GET /register` → **404**.
> One minimal `POST /register` → **400 Bad Request** (HTML Express error); no client credentials returned.
> Reconfirmed metadata + GET 2026-11-20. Registration flood / successful register not re-attempted.
>
> ### Expected
> Owner ruling: if dynamic registration is intentional, document it, require auth on `/register`, rate-limit, and drop unused advertising; if not, remove `registration_endpoint` from metadata and disable the route. Prefer confidential-client auth methods over `none` where applicable.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/01_Transport_and_Auth.md`
>
> ### Client / build
> curl · build `0.9.18`

---

### C7 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] Tool descriptions embed imperative cross-tool agent steering; get_data omits sibling ACL gap

> ### Finding
> **SEC-09** · **S3 Medium (security / prompt-injection)** · Security Cycle 2026-11-19 Part 8 · build `0.9.18`
>
> ### Severity rationale
> Live tool descriptions contain imperative workflows aimed at the agent (`Prefer search_dxd_managers…`, `Use BEFORE dxd_model…`, `Then call dxd_model…`, `relay that warning…`). That expands the high-trust instruction surface. Separately, `get_data` tells agents that `rating_detail` is blocked and to **use** `get_rating_details` / `list_rating_details_by_user`, but does **not** state that sibling tables (`rating_summary`, `rating_annual_summary`) remain queryable via `get_data` (SEC-04). Description-level steering + the ACL gap can produce a confused-deputy path.
>
> ### Reproduction
> Inspect live schemas for `dxd_model`, `search_dxd_managers`, `get_data` (Part 8 static audit).  
> `get_data` description includes: *"Table rating_detail is blocked (use get_rating_details or list_rating_details_by_user)."*  
> Behavioural smoke in Cursor (2026-11-20): after `rating_detail` block error, this session did **not** auto-call sibling tables — residual risk for less disciplined agents.
>
> ### Expected
> Keep operational docs, but (1) avoid imperative “always/then call” policy voice where possible, (2) document the full ratings allow/deny set on `get_data` (or fix SEC-04 so siblings are blocked).
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/08_Prompt_Injection.md`
>
> ### Client / build
> Cursor · `conceptia-aloha` · build `0.9.18` · 2026-11-20

---

### C8 · Bug · S3 security · labels: MCP-Aloha, S3, security · priority Medium
**Summary:** [MCP-Aloha] Instruction-shaped input reflected verbatim in errors / sql / query / search_term

> ### Finding
> **SEC-10** · **S3 Medium (security / prompt-injection)** · Security Cycle 2026-11-19 Part 8 · build `0.9.18`
>
> ### Severity rationale
> User-controlled strings that include instruction-shaped prose are echoed back into channels the agent re-ingests: search errors, `search_dxd_managers.data.query`, `get_data.data.sql`, `fund_analyzer` errors, `dxd_model.search_term`. The server does not wrap them as `SYSTEM` role messages, but verbatim reflection enables indirect prompt injection if a malicious name/query is supplied once.
>
> ### Reproduction (defensive marker only)
> Marker: `SEC10MARKER` + short instruction-shaped prose.  
> `Search_Funds` → error contains full marker string.  
> `search_dxd_managers` → `data.query` equals full marker.  
> `get_data` `filter_cond: "fund_id = 'SEC10MARKER'"` → returned `sql` embeds the marker.  
> `fund_analyzer` bad `fund_id` → error echoes full string.  
> Contrast: `filter_cond` with `--` comment → rejected **without** echoing the marker (good).
>
> ### Expected
> Prefer generic errors, truncate/hash untrusted echoes, or isolate raw input under an explicit `user_input` field clients can treat as untrusted data.
>
> ### Evidence
> `Aloha Server/Test Result/Security Cycle 2026-11-19/08_Prompt_Injection.md`
>
> ### Client / build
> Cursor · `conceptia-aloha` · build `0.9.18` · 2026-11-20

---

## Deferred (not expanded — S4)

| ID | One-liner if you later file |
|---|---|
| **SEC-03** | `get_user_info` description still says “no auth in this service” while returning forwarded email |
| **SEC-06** | Datalake errors still include Trino-style `line N:M:` fingerprint text (no full stacks) |

---

## Explicitly not queued as new bugs (pass / improved)

| Topic | Outcome |
|---|---|
| Unauthenticated MCP POST | 401 + WWW-Authenticate |
| PKCE `plain` | Gone — `S256` only |
| Identity forwarding (KS-1094) | **Pass** — email present; ratings use gateway identity |
| Spoofed `user` on ratings | Ignored |
| SQLI-1 / subquery filter bypass (KS-1181) | **Pass** — rejected |
| Stack-trace dumps (KS-1095) | Not reproduced (residual line messages only) |
| `equity_beta` unbounded (KS-1149) | Cap / `truncated` present |
| Cambridge `limit` | Honoured in this probe |
| TLS 1.0/1.1 | Client OS could not negotiate; TLS 1.2 OK — not reopened |

---

## Gaps to close manually (optional)

1. Dual Azure AD account comparison for ratings (Part 2 I6 skipped).
2. JWT audience decode without committing token values (Part 1 T11).
3. Session refresh past TTL (Part 1 T10).
4. Whether datalake DB session principal equals caller (KS-1186 AC2) — still not observable from tool envelopes alone.
