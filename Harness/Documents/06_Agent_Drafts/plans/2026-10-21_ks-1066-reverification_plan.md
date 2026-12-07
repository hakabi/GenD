# KS-1066 — Re-verification of all 63 child tickets (staging, build `0.9.15`)

> **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) · **Date:** 2026-10-21, probes 04:03–04:08 UTC
> **Host:** `https://mcp.conceptia.com/aloha/mcp` — **staging** (BA scope; production left to QA)
> **Build:** app `0.9.15` via `health_check`, process start ≈ 2026-10-19T10:34Z · gateway `ks_0.172` (per dev)
> **Client:** Claude Code desktop, **native `conceptia-aloha`** server, Streamable HTTP. Client version not captured this session (last recorded: 2.1.295). TLS: OpenSSL 3.5.9.
> **Second client:** Cursor 3.26.13, built-in HTTP MCP client (no `mcp-remote`), probes 04:22–04:24 UTC, idle re-check 06:02 UTC, re-sign-in 06:12 UTC. Evidence: `Aloha Server/Test Result/KS-1066 Cursor Retest 0.9.15 2026-10-21.md`.
> **Status:** draft, **two-client reconciled** (updated after the Cursor run). **Nothing was written to Jira.**

`NEW-nn`, `GATE-1` and `NONE-1` are QA finding references, **not** Jira keys.

---

## 1. Verdict

**Not closable yet.** Both clients agree on every shared step, with identical values. **38 of 44 bugs hold as fixed** (KS-1092 now counts as fixed, per Q3). Six bugs are open. **One new risk:** the catalogue grew from 34 to 37 tools, and one of the new tools **writes files on the server** (§2.6). That breaks the read-only premise this epic was authorised on.

| Bucket | Count | Tickets |
|---|---|---|
| **Fixed, two-client** (both clients today) | 7 | KS-1092, 1134, 1140, 1141, 1187, 1193, 1196 |
| **Fixed, Claude today** (Cursor not required) | 27 | see Appendix A |
| **Fixed, not re-run today** (last PASS ≤ 10-14) | 4 | KS-1086, 1133, 1147 (standalone), 1183 |
| **Open, two-client confirmed** | 4 | **KS-1095**, **KS-1205**, **KS-1138** (flag limb → reopen), **KS-1094** (partial) |
| **Open, single-client** | 2 | KS-1210 (S4), KS-1191 known limitation (with dev) |
| **Stories** | 5 ready to roll up · 14 blocked | §4 |

## 2. What changed today

1. **KS-1138: the truncation-flag limb fails.** The ticket's Expected says *"a truncation flag whenever rows are dropped."* `search_crbm_index {"names":["S&P 500","MSCI World"],"match_mode":"any","limit":4}` returns 4 rows with `truncated: false`. The same query at `limit: 40` returns 30 rows. 26 matches were cut off unflagged. The single-phrase case flags correctly. The 09-29 PASS checked phrase representation only. **Recommend: reopen KS-1138, not a new ticket.**
2. **KS-1094 is partial.** Identity now reaches the service: `get_user_info` returns the caller's email, and `list_rating_details_by_user` resolves the user. But `get_rating_details {"id":"500"}` still reports `user='None'`. The override `user=<own email>` is honoured. One of the three user-scoped tools ignores the forwarded identity. It fails closed, so this stays S2, not S1.
3. **KS-1092: the 09-28 FAIL was a misread.** Both `truncated: true` results were the **120 KB byte cap**, not a missing filter. Unfiltered `fund_manager` returned 45 rows / 119,014 B. Unfiltered `fund_beta` returned 724 rows / 119,654 B. Filtered calls return `truncated: false`. The flag is honest. Gap: the 1000-row branch cannot be reached on any table tried, because the byte cap fires first. The response also does not say which cap fired. **Recommend: PASS. The missing reason field is an S4 note, not a blocker.**
4. **KS-1095 is unchanged since 09-30.** `describe_table`, `get_data` and `show_schemas` still return raw Trino JSON (`errorCode`, `errorName`, `failureInfo`) or a raw backend string.
5. **Unfiled items re-confirmed on both clients:** `GATE-1` (two tools disagree on fund 500's gate, 1.0 vs 0.0; **correction 06:52Z: raw Solovis is `null`, so `get_fee_model_defaults`' 0.0 is the invented value** — see NEW-57), `NONE-1` (`type='None' user='None'`), and the `fund_analyzer` `fee_model` slice reporting `success` with `result: null` (*"FeeModel.calculate_fees is not implemented"*). The Q4 condition is met, so they are ready to file.
6. **🔴 The catalogue drifted from 34 to 37 tools without any QA coverage.** The new tools are `dxd_model`, `dxd_model_export` and `search_dxd_managers`. Both clients list the **same 37 names**, so KS-1071 AC5 (dual-client diff) passes. None of the three tools appears in `02_Aloha_MCP_Tool_Reference.md`, which still says 34. **`dxd_model_export` writes a file on the server.** Its own description: *"Export the full DXD deal-level table (no MCP byte cap) as a CSV or JSON file … Writes under DXD_EXPORT_DIR if set, else <repo>/exports … else system temp. Returns export_path …"*. That makes three problems: (a) it is the first **write-capable** tool, which contradicts the epic's "no write-capable tool, read-only testing only" basis; (b) it bypasses the KS-1093 byte cap by design; (c) it returns a server filesystem path. **I did not call it.** Testing it needs written authorisation (Q6).

## 3. Cursor run: done (2026-10-21)

The Cursor run matched Claude on every shared step, with identical row counts, error strings and numbers. It also confirmed KS-1205 independently.

| # | Ticket | Cursor result | Note |
|---|---|---|---|
| C1 | KS-1070, KS-1134 | **PASS** | Sign-in under the new Entra app works. `health_check` succeeded after **97 min 52 s** idle with no sign-in prompt, and identity survived. The renewal is inferred from the token lifetime; tokens were not inspected, by design |
| C2 | KS-1196 | **PASS on behaviour** | A fresh sign-in at 06:12 showed **no consent screen**, and the session works with the correct email. Which scopes the existing grant holds is unproven from Cursor; Claude's 03:34Z token check (`aud` = gateway app, `scp` = `mcp`) remains the scope evidence. Optional: an Entra admin can check the gateway app's granted permissions |
| C3 | KS-1100 | all 4 reproduce | **New:** arithmetic proof for NEW-21. The six monthly returns compound to exactly 7.859931%, while the true annualised figure is 16.337647%. Also, the tool returns percent where `get_fund_returns` returns decimals, with no unit stated |
| C4 | KS-1138 | **FAIL** | 4 rows of 30 returned, `truncated: false` |
| C5 | KS-1094 | **Partial** | `get_rating_details` shows `user='None'`; the override works |
| C6 | KS-1095 / KS-1092 / KS-1185 | 1095 **FAIL**, 1092 **PASS** | 45 and 724 rows, byte cap. AM-17's Cursor half is done |
| C7 | KS-1071, KS-1187 | **PASS** | 37 = 37, names identical. KS-1187's three fields match. `smpublic_main_v3` is absent (KS-1141 holds) |
| C8 | NEW-19 | **Not reproducible** | About 15–19 s, no timeout. The call is slow and would fail under a client timeout below ~20 s |

## 4. Stories: what blocks each

**Ready to roll up (no open blocker): KS-1070, 1071, 1072, 1080, 1081.** Each needs a cycle-4 comment. KS-1072's one residual, NEW-25, is tracked on KS-1100.

| Story | Blocker | Owner |
|---|---|---|
| **KS-1077** ratings scoping | Needs **two distinct Azure AD accounts that both have rating rows**. The BA's account has **0 rows** | **BA asking QA/PO** (Q1) |
| KS-1073 `fund_analyzer` | KS-1205; fee slice not implemented (to file) | dev |
| KS-1074 returns | NEW-21 ruling (KS-1100) | PO |
| KS-1075 benchmarks | KS-1138 reopen; KS-1210 | dev |
| KS-1076 fee/IR/liquidity | `GATE-1` (to file) | dev |
| KS-1078 / KS-1079 datalake / errors | KS-1095; `NONE-1` (to file); NEW-41 ruling | dev; PO |
| KS-1082 tool selection | NEW-25 (KS-1100); **3 new DXD tools unassessed** | PO; QA |
| KS-1100 | Cursor leg **done**. Needs PO rulings on NEW-21 and NEW-23, then filing | PO |
| KS-1184 (AM-16) | Subquery AC passes (KS-1181). Boundary tests (2047/2048/2049 chars, identifier fuzz) not yet run | next session |
| KS-1185 (AM-17) | KS-1095 only (both client halves done) | dev |
| KS-1186 (AM-18) | Whether the datalake runs under the caller's identity or a shared service account is not established | PO / dev |
| KS-1083 / KS-1084 | Refreshed triage and the cycle-4 verdict, after filing | QA consolidation |

## 5. BA rulings (2026-10-21) and the one question still open

| # | Question | Ruling |
|---|---|---|
| Q1 | KS-1077: two Azure AD accounts that both have `rating_detail` rows | **BA will ask QA/PO.** KS-1077 stays blocked |
| Q2 | KS-1138 flag limb | **Reopen KS-1138.** Cursor has now confirmed the fail, so the condition is met. No new finding ID |
| Q3 | KS-1092 | **Accept PASS** on the byte-cap evidence, now two-client. S4 note: the response does not say which cap fired |
| Q4 | `GATE-1`, `NONE-1`, fee_model slice | **File as NEW-57, NEW-58, NEW-59.** Cursor has confirmed all three, so the condition is met |
| Q5 | KS-1085, 1086 and 1088 have been verified fixed since August but still sit in *Development Complete*. Move them to Ready for UAT? | **Open.** Jira write; needs the BA's instruction |
| Q6 | `dxd_model_export` writes server files. Raise it as a security finding (draft **NEW-61**, with drift as **NEW-60**) and get written authorisation before anyone calls it? | **Open.** Recommended: yes to both |

**Register:** NEW-19 → *Closed: not reproducible on 0.9.15*. Next free ID after the five above: **NEW-62**.

---

## Appendix A: Per-ticket result, all 63

Legend: **P** = PASS today on 0.9.15 · **P*** = PASS earlier on 10-21 (staging), not repeated · **H** = last PASS on an earlier build, not re-run today · **F** = fails · **B** = blocked.

### Bugs (44)

| Ticket | Jira status | Today | Evidence (call → result) |
|---|---|---|---|
| KS-1085 | Dev Complete | P | `fund_analyzer {"search_term":"Citadel Investment",…}` → `needs_disambiguation: true`, 4 candidates (986/4874/104766/200055) |
| KS-1086 | Dev Complete | H (0.9.10) | not re-run; every `fund_id:"500"` call today resolved `method: solovis_direct` |
| KS-1087 | Ready for UAT | P | `get_fund_returns {"fund_ids":["99999999"],…}` → `error`, *"None of the requested fund_ids exist in Solovis: ['99999999']…"* |
| KS-1088 | Dev Complete | P | `start_date "2026-13-45"` → *"start_date must be a valid YYYY-MM-DD date (got '2026-13-45')"*; inverted → *"start_date must be on or before end_date"* |
| KS-1089 | Ready for UAT | P | `intraday_fund_returns {"run_mode":"direct"}` → `data: []`, `data_available: false` |
| KS-1090 | Ready for UAT | P | `get_benchmark_history {"benchmark_ids":["MSCI World"]}` → `error`, names `index_id` |
| KS-1091 | Ready for UAT | P | `get_fee_model_defaults {"fund_id":"500"}` → aliases `mgt_fee`, `mgt_fee_freq`, `perf_fee`, `hwm_status`, `crystialized_paid` present |
| **KS-1092** | Dev Complete | **P (reverses 09-28)** | unfiltered `fund_manager` → 45 rows, 119,014 B, `truncated: true`; unfiltered `fund_beta` → 724 rows, 119,654 B, `truncated: true`; `filter_cond "fund_id = '52'"` → 1 row, `false`. Byte cap (120,000) explains both |
| KS-1093 | Ready for UAT | P | `get_fee_model_defaults {}` → *"get_fee_model_defaults requires fund_id, or include_all_funds=true…"*; `byte_limit: 120000` on datalake tools |
| **KS-1094** | Dev Complete | **Partial** | `get_user_info` → caller email ✓; `list_rating_details_by_user {"limit":3}` → *"No rating detail rows found for this user"* ✓; `get_rating_details {"id":"500"}` → *"…user='None'…"* ✗; with `user=<own email>` → user echoed ✓ |
| **KS-1095** | In Progress | **F** | `describe_table {"db_name":"not_a_real_db",…}` → `"Datalake query failed: {\"message\":{\"message\":\"line 1:1: Schema 'not_a_real_db' does not exist\",\"errorCode\":45,\"errorName\":\"SCHEMA_NOT_FOUND\",…\"failureInfo\":{\"type\":\"Trino 1:1: …"`; `get_data` bad table → same shape, `TABLE_NOT_FOUND`; `show_schemas {"catalog":"not_a_real_catalog_qa"}` → `"Unexpected non-list response for schema='information_schema': {\"message\": \"Unsupport 'SHOW SCHEMAS FROM not_a_real_catalog_qa' statement as query\"}"` |
| KS-1096 | Ready for UAT | P | `calculate_drawdown 500, 2024-01-01→2025-12-31` → `total_periods 24`, 4 down months, 0.1667 → denominator 24 |
| KS-1132 | Ready for UAT | P | `openssl s_client -connect mcp.conceptia.com:443 -tls1 / -tls1_1 -cipher 'DEFAULT@SECLEVEL=0'` → `alert number 70`, `Cipher (NONE)` |
| KS-1133 | Ready for UAT | H (0.9.13) | not re-run (auth probes) |
| KS-1134 | Ready for UAT | P* | 10-21: `refreshToken` persisted under the new app; renewal not re-timed. **Cursor leg: C1** |
| KS-1135 | Ready for UAT | P | 1-period and 2-period windows, fund 500 → `smpublic_dashboard success`, V2 |
| KS-1136 | Ready for UAT | P | `get_cambridge_benchmarks {"asset_class":"Venture","geography":"United States","limit":3}` → `lookup: list`, 3 rows, ~1 s |
| KS-1137 | Ready for UAT | P | exact path `limit 2` → `row_count 2`, `truncated true` |
| **KS-1138** | Ready for UAT | **F (flag limb)** | `{"names":["S&P 500","MSCI World"],"match_mode":"any","limit":4}` → 4 rows (2+2), `truncated: false`; `limit 40` → 30 rows. `limit 2` → `truncated: false`. Single phrase `"S&P 500"`, `limit 2` → `truncated: true` ✓ |
| KS-1139 | Ready for UAT | P | `asset_class "NotARealAssetClassQA"` → error listing 5 known values |
| KS-1140 | Ready for UAT | P | `list_tables {"db_name":"not_a_real_schema_xyz"}` → *"db_name 'not_a_real_schema_xyz' not found. Call show_schemas for valid names."* (doubly-quoted table names persist, cosmetic) |
| KS-1141 | Ready for UAT | H (0.9.11) | tool removed; not re-listed today (C7 covers it) |
| KS-1142 | Ready for UAT | P | `search_funds {"search_term":"@#$%"}` → *"…has no alphanumeric characters…"* |
| KS-1143 | Ready for UAT | P | `get_top_funds_by_returns` with both → *"Provide either period_months or start_date/end_date, not both"* |
| KS-1144 | Ready for UAT | P | `Search_Funds("500")` → `manager_name` on every row |
| KS-1145 | Ready for UAT | P | `query_fund_manager {"fields":["fund_id","not_a_real_column_qa"]}` → lists 31 allowed columns |
| KS-1146 | Ready for UAT | P | `get_bottom_funds_by_returns` → top-level `message`, no `error` key |
| KS-1147 | Ready for UAT | P (slice) / H (standalone) | `fund_analyzer` fee slice → no `.dt` error; **but `result: null`, note "not implemented"**: unfiled |
| KS-1148 | Ready for UAT | P | `analysis_summary` 2/2, `failed_components 0` |
| KS-1149 | Ready for UAT | P | `equity_beta {"limit":2}` → 2 rows, `truncated true` |
| KS-1181 | Ready for UAT | P | `filter_cond "fund_id IN (SELECT fund_id FROM rating_detail) AND 1=0"` → *"get_data cannot query rating_detail…"* |
| KS-1182 | Ready for UAT | P | populated Cambridge queries return in ~1 s |
| KS-1183 | Ready for UAT | H (0.9.13) | no stall during today's Cambridge calls; no availability poll run |
| KS-1187 | Ready for UAT | H (0.9.13) | schemas seen today agree: `fee_model` "all 15 required", `include_all_funds` default false, `limit` default 1000 |
| KS-1188 | Ready for UAT | P | 6-month window → `second/third_largest_loss null`; `return_type gross` → *"No gross return data for fund 500…"* |
| KS-1189 | Ready for UAT | P | list path: 3 distinct `(vintage, as_of_date)` rows, dates populated |
| KS-1191 | Dev Complete | H (0.9.14) | limitation with dev; not re-run |
| KS-1192 | Ready for UAT | P | `fund_info`: `incep_date 2020-12-29`, `returns_start_date 1995-07-31`, `since_inception_scope "window"`. KS question on the inception definition still open |
| KS-1193 | Ready for UAT | P | 1- and 2-period: Beta, IR, TE, Sharpe, correlation = `"N/A"` |
| KS-1194 | Ready for UAT | P | `Drawdown_Metrics` 2nd–4th = `null` |
| KS-1195 | Ready for UAT | P | `registry.conceptia.com` TLS 1.0/1.1 → `alert number 70` |
| KS-1196 | Ready for UAT | P* | 10-21 03:34Z token `aud` = gateway app, `scp` = `mcp`. **Cursor leg: C2** |
| **KS-1205** | To Do | **F** | 1 month → `Autoscore` `autoscore 5`, `ir 0.2739120263215417`; 2 months → `ir 0.5669901384372846`, `autoscore 5` |
| **KS-1210** | To Do | **F** | `as_of_date "2024-12-31"`, `limit 2` → `as_of_date "2024-12-31 00:00:00.000"`; list path → `"2021-03-31"` |

### Stories (19)

| Ticket | Jira status | State |
|---|---|---|
| KS-1070 | Dev Complete | **Ready to roll up**: both clients sign in under the new Entra app; Cursor renews after 97 min idle |
| KS-1071 | Dev Complete | **AC5 PASS**: 37 = 37 identical names. Catalogue drift 34 → 37 to register (NEW-60 draft) |
| KS-1072 | Dev Complete | ready to roll up: search bugs all P; NEW-25 still open via KS-1100 |
| KS-1073 | Dev Complete | open items: KS-1205, fee slice not implemented |
| KS-1074 | Dev Complete | open items: NEW-21 (KS-1100) |
| KS-1075 | Dev Complete | open items: KS-1138 flag, KS-1210 |
| KS-1076 | Dev Complete | open items: `GATE-1` unfiled |
| KS-1077 | Dev Complete | **B: Q1** |
| KS-1078 | Dev Complete | open items: KS-1095, NEW-41 ruling |
| KS-1079 | Dev Complete | open items: KS-1095, `NONE-1` |
| KS-1080 | Dev Complete | **Ready to roll up**: TLS (both hosts), renewal and audience all pass |
| KS-1081 | Dev Complete | ready to roll up: byte caps honest |
| KS-1082 | Dev Complete | open items: NEW-25 |
| KS-1083 | Dev Complete | needs a refreshed triage once Q2/Q4 are answered |
| KS-1084 | Dev Complete | needs the cycle-4 verdict after the Cursor reports |
| KS-1100 | To Do | Cursor leg done; NEW-21, 23, 25 reproduce on both clients, and NEW-24 is narrowed to KS-1138. Needs PO rulings (Appendix C) |
| KS-1184 | To Do | subquery AC now P (KS-1181); boundary ACs not run |
| KS-1185 | To Do | KS-1092 P, KS-1093 P, KS-1095 **F**, KS-1140 P, NEW-40 P. Both client halves done |
| KS-1186 | To Do | refusal AC P; per-user DB identity is a dev question |

## Appendix B: Prompt for the Cursor agent

Paste this into Cursor **after** reconnecting `conceptia-aloha` (sign in again; the 10-20 Entra change invalidated old sessions).

```text
You are verifying the Aloha MCP server (conceptia-aloha, https://mcp.conceptia.com/aloha/mcp, staging).
Read-only. Run each call exactly as written, in order. For every call record: UTC time, tool name,
exact arguments, and the exact response (verbatim; for big responses give status, row_count,
truncated, byte_limit, and the first 2 rows). Do not paraphrase error text. Never print tokens.
Start by stating your Cursor version and the MCP transport you are using (native HTTP or mcp-remote).

C1/C2 auth
 1. health_check {}
 2. get_user_info {}
 3. Note the time. Leave the session idle for at least 95 minutes WITHOUT signing in again,
    then run health_check {} once more. Report: did it succeed without a sign-in prompt?
 4. Did the sign-in consent screen list "Files.Read.All"? Which scopes did it list?

C3 KS-1100
 5. calculate_annualized_returns {"fund_ids":["500"],"start_date":"2024-01-01","end_date":"2024-06-30"}
 6. query_fund_manager {"fields":["fund_id","fund_name"],"extra_where":"1=1","limit":2}
 7. Search_Funds {"search_term":"500"}   -> report count, and whether fund_id 500, 5007, 5009 appear
 8. get_data {"db_name":"solovis","table_name":"fund_manager","filter_cond":"fund_id = '52'"}

C4 KS-1138
 9. search_crbm_index {"names":["S&P 500","MSCI World"],"match_mode":"any","limit":4}
10. search_crbm_index {"names":["S&P 500","MSCI World"],"match_mode":"any","limit":40}

C5 KS-1094
11. list_rating_details_by_user {"limit":3}
12. get_rating_details {"id":"500"}
13. get_rating_details {"id":"99999999","user":"<your own work email>"}

C6 KS-1095 / KS-1092 / AM-17
14. describe_table {"db_name":"not_a_real_db","table_name":"not_a_real_table"}
15. get_data {"db_name":"solovis","table_name":"not_a_real_table_qa","filter_cond":"fund_id = '500'"}
16. show_schemas {"catalog":"not_a_real_catalog_qa"}
17. list_tables {"db_name":"not_a_real_schema_xyz"}
18. get_data {"db_name":"solovis","table_name":"fund_manager"}   -> row_count, truncated, approx bytes
19. get_data {"db_name":"solovis","table_name":"fund_beta"}      -> row_count, truncated, approx bytes

C7 schema
20. List every tool name you see from this server, and the total count.
21. From the schemas: fee_model description text about "required parameters";
    get_liquidity_parameters.include_all_funds default; list_rating_details_by_user.limit default/min/max.
    Is smpublic_main_v3 present?

C8
22. get_liquidity_parameters {"fund_id":"500"}   -> elapsed seconds, and the "gate" value

Finish with a table: step | result | matches expectation? (yes/no/unclear).
```

## Appendix C: KS-1100 findings, today's raw results

| Finding | Call | Result on 0.9.15 |
|---|---|---|
| NEW-21 | `calculate_annualized_returns 500, 2024-01-01→2024-06-30` | `annualized_return: 7.859931`, `months_analyzed: 6`, `calculation_method: "precision_monthly_geometric_annualized"`. Cumulative labelled annualized. **Reproduces** |
| NEW-23 | `query_fund_manager … extra_where "1=1", limit 2` | `"sql": "SELECT fund_id, fund_name FROM fund_manager WHERE (1=1) LIMIT 2"` echoed on success. **Reproduces** |
| NEW-24 | three tools | `get_data` flag now honest (byte cap); `query_fund_manager` `truncated: true` under `limit 2`; `search_crbm_index` multi-phrase flag false when rows cut (= KS-1138). **Narrowed to search_crbm_index** |
| NEW-25 | `Search_Funds("500")` | `count: 161`; `500`, `5007`, `5009` (solovis) matched on id; no `matched_on`, no `limit`. Also matches manager name (*"Twillio Fund Europe 2013"* via manager *"500 Global"*). **Reproduces, wider** |

## Appendix D: Unfiled findings re-confirmed today

| Label | Call | Result |
|---|---|---|
| `GATE-1` | `get_liquidity_parameters {"fund_id":"500"}` vs `get_fee_model_defaults {"fund_id":"500"}` | `gate: 1.0` vs `investor_gate_pct: 0.0`. **Corrected 06:52Z:** `query_fund_manager {"fields":["fund_id","investor_gate_pct"],"fund_ids":["500"]}` → `investor_gate_pct: null`. So 1.0 is the documented default and correct; `get_fee_model_defaults` turns null into 0.0. The earlier "0.0 is not missing" wording, here and in the Cursor file, was wrong |
| `NONE-1` | `get_rating_summary {"id":"99999999"}` | *"No rating summary found for id='99999999' type='None' source='None'"* |
| fee slice | `fund_analyzer` 500, 2026-06-01→07-31, `include_fee_model: true` | `fee_model.status: "success"`, `result: null`, note *"FeeModel.calculate_fees is not implemented; use the fee_model MCP tool with these parameters."*; counted in `successful_components` |

## Appendix F: Catalogue drift and the write-capable tool (draft NEW-60 / NEW-61)

**Tool surface on 0.9.15: 37, identical on both clients.** Compared with the 34-tool `0.9.11` surface in `02_Aloha_MCP_Tool_Reference.md` §1, three tools were added: `dxd_model`, `dxd_model_export`, `search_dxd_managers`. A grep for `dxd` across `Test Guide/` finds **no match**, so there has been no QA coverage of any kind. This is the same pattern as NEW-26 (34 → 35 on 0.9.7).

`dxd_model_export` description, verbatim from `tools/list` (Claude native, 2026-10-21):

> *"Export the full DXD deal-level table (no MCP byte cap) as a CSV or JSON file. Same manager / effective_date / custom_risk_benchmarks resolution as dxd_model. Writes under DXD_EXPORT_DIR if set, else <repo>/exports (not process cwd), else system temp. Returns export_path, deal_count, filename, truncated=false. Use when dxd_model returns truncated deals or the user wants a downloadable full deal set. HTTP: POST /tools/dxd_model/export for a file download."*

| Concern | Why it matters | Proposed severity |
|---|---|---|
| Writes server-side files on every call | First write-capable tool. The epic's authorisation is read-only (*"A schema audit of all 34 found no write-capable tool"*). Repeated calls could fill the disk | S2 · security, pending a ruling |
| No byte cap, by design | Reverses KS-1093 for this tool | S3 |
| Returns `export_path` | Discloses the server filesystem layout to any caller | S3 |
| Separate HTTP route `POST /tools/dxd_model/export` | An unauthenticated or differently authenticated surface outside MCP; not assessed | unknown — needs a dev answer |

**Not done:** none of the three DXD tools was called. `search_dxd_managers` and `dxd_model` read as read-only and can be smoke-tested in a later session. `dxd_model_export` must not be called until written authorisation exists.

## Appendix E: Sources read

Jira: KS-1066 and all 63 children (status, comments), with full descriptions for KS-1077, 1100, 1138, 1184–1186, 1205 and 1210. Repo: `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md` (lines 1–300), `Test Result/Claude Session Handoff 2026-10-14.md`, `…2026-10-21.md`. Not read: the per-story 2nd-test result files (the index and comments were sufficient for status).
