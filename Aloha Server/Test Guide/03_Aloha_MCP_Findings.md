# Aloha MCP — Findings and Evidence Index

> **What this file is.** The canonical index of every finding ID across all Aloha MCP testing, **and** the per-ticket map from a Jira issue to the evidence behind it. Living document — update it whenever a finding is raised, filed, deferred or closed.
> **Scope:** `https://mcp.conceptia.com/aloha/mcp` · all cycles, not just [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Last updated:** 2026-09-29 — re-test against build `0.9.11` / gateway `ks_0.163`. NEW-27 **Fixed**; NEW-28, NEW-30 **partially fixed, still reproducing**; **NEW-29 now client-dependent** (Claude Code fails, Cursor passes, same build). NEW-43…47 issued (NEW-44/45/46/47 filed as KS-1181/1182/1183/1187); KS-1071 AC5 dual-client diff **Pass**.
> **Last live server check:** 2026-09-24 12:46 UTC · build **`0.9.11`**, healthy, process start ≈2026-09-22T09:09Z. ⚠️ **`0.9.7` findings not re-tested in this pass still describe a superseded build** — NEW-31…NEW-42 are unverified against `0.9.11`.
> **Update 2026-10-12** — re-test of the 9 dev fixes on build `0.9.13` / gateway `ks_0.170`: KS-1132, 1135, 1181, 1182, 1183, 1187, 1188 **PASS**; KS-1133 4/5 pass, headline split to KS-1196 → Ready for UAT; KS-1134 (NEW-29): **PASS**. `refreshToken` persisted for Claude Code, and silent renewal proven 65 min past expiry with no sign-in (comments 21171 + 21172). All 9 tickets now **Ready for UAT**. NEW-49…NEW-54 issued and filed as KS-1191…KS-1196. Report: `Test Result/Retest 0.9.13 — verification report (2026-10-12).md`.
> **Update 2026-10-14** — re-test of KS-1191…KS-1196 on build `0.9.14` / gateway `ks_0.172`: KS-1192, 1193, 1194, 1195 **PASS** → Ready for UAT; KS-1191 PASS on the leak, known limitation left with dev (status unchanged); KS-1196 **blocked** on the Entra admin (token still Graph-audience with `Files.Read.All`). NEW-55 filed as KS-1205. Report: `Test Result/Retest 0.9.14 — KS-1191 to KS-1196 verification (2026-10-14).md`.
> **Update 2026-10-21** — re-test of the 10-20 dev fixes on **staging** `mcp.conceptia.com`, build `0.9.15` (BA scope is staging only; production left to QA). KS-1136 **PASS**. KS-1196 (NEW-54) **PASS on staging**: fresh token `aud` = gateway app, `scp` = `mcp` only, no `Files.Read.All`; accepted by staging. KS-1134 refresh token still persisted under the new app. KS-1136 and KS-1196 → **Ready for UAT** (comments 21204, 21205); production re-check left to QA. NEW-56 filed as [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) (S4, Cambridge date format differs between the list and exact/nearest paths). Report: `Test Result/Retest 0.9.15 — KS-1136 and KS-1196 verification (2026-10-21).md`.
> **Next free finding ID:** **NEW-57**

> **This file replaces `Findings Register.md`** and adds the per-ticket index below. Merged 2026-08-25 as part of the 7-files-to-3 consolidation. Companions: `01_Aloha_MCP_Test_Plan.md` (plan + ticket drafts) · `02_Aloha_MCP_Tool_Reference.md` (tools, parameters, rules R1–R12).

---

## Start here — per-ticket evidence index

**Reviewing a ticket? This table is the whole map.** One evidence file per story per cycle; each contains the consolidation *and* both raw client halves.

### The 15 stories

| Ticket | Story | Cycle 1 (`0.9.5`) | Cycle 2 (`0.9.7`) | Evidence | Retest comment |
|---|---|---|---|---|---|
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | Connect two MCP clients, complete OAuth | Pass w/ findings | **FAIL** — 3 of 6 ACs unmet | `KS-1070 {1st,2nd} Test Result.md` | `20824` |
| [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) | Tool inventory and catalog quality | Pass w/ findings | Pass w/ findings | `KS-1071 {1st,2nd} Test Result.md` | `20839` |
| [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) | Fund search and resolution | Pass w/ findings | Pass w/ findings | `KS-1072 {1st,2nd} Test Result.md` | `20840` |
| [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | `fund_analyzer` | **FAIL** | **Pass w/ findings** ⬆ | `KS-1073 {1st,2nd} Test Result.md` | `20841` |
| [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) | Returns and performance | **FAIL** | **FAIL** | `KS-1074 {1st,2nd} Test Result.md` | `20842` |
| [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) | Benchmark and CRBM | Pass w/ findings | **FAIL** ⬇ | `KS-1075 {1st,2nd} Test Result.md` | `20843` |
| [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) | Fee, IR and liquidity | Pass w/ findings | Pass w/ findings | `KS-1076 {1st,2nd} Test Result.md` | `20844` |
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) | Ratings and user scoping | **BLOCKED** | **BLOCKED** — 2nd account never provisioned | `KS-1077 {1st,2nd} Test Result.md` | `20845` |
| [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) | Datalake introspection | **FAIL** | **FAIL** | `KS-1078 {1st,2nd} Test Result.md` | `20846` |
| [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) | Error quality | **FAIL** — 72.7–76.2% | **FAIL** — 65.6% | `KS-1079 {1st,2nd} Test Result.md` | `20847` |
| [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | Auth, TLS, transport, session | Pass w/ findings | **FAIL** ⬇ — TLS measured for the first time | `KS-1080 {1st,2nd} Test Result.md` | `20848` |
| [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) | Payload limits | Pass w/ findings | Pass w/ findings | `KS-1081 {1st,2nd} Test Result.md` | `20849` |
| [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) | Agent usability and tool selection | Pass w/ findings | Pass w/ findings | `KS-1082 {1st,2nd} Test Result.md` | `20850` |
| [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) | Findings triage | Pass | Pass w/ findings ⬇ | `KS-1083 {1st,2nd} Test Result.md` | `20851` |
| [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) | Evidence pack and verdict | Pass | Pass (story) · **FAIL** (cycle) | `KS-1084 {1st,2nd} Test Result.md` | `20852` |

Paths: `Test Result/KS-10xx 1st Test Result.md` and `Test Result/2nd Test/KS-10xx 2nd Test Result.md`. Each has **Part 1 consolidated · Part 2 Claude half · Part 3 Cursor half**.

### Cycle-1 bugs — KS-1085 … KS-1096

Two testers verified all twelve **blind** in cycle 2, then checked the Jira board. **The correlation is exact.**

| Ticket | Finding | Cycle-2 verdict | Action | Disposition comment |
|---|---|---|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | O1+O2+O3 | **Fixed** — all three limbs | **Close** | `20833` |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | NEW-5 | **Fixed** | **Close** ⚠️ title describes the *old* defect | `20834` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | *(none)* | **Fixed** — `unresolved_fund_ids` | **Close**, confirm `status` wording | `20835` |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | NEW-4 + NEW-10 | **Fixed** — schema `pattern` + calendar check | **Close** | `20836` |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | NEW-11 | **Fixed** — `unresolved_benchmark_ids` + `hint` | **Close** | `20837` |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | NEW-7 | Zeros gone; **still returns nothing** | **Re-scope, do not close** | `20838` |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | NEW-12/13 | Still reproducing — exactly 5 of 15 | Open | — |
| [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | NEW-17 | Still reproducing | Open ⚠️ use the `fund_ror` evidence | — |
| [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | *(none)* | Still reproducing | Open — **re-scope**, see §4 | — |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | O4 + NEW-15 | Still reproducing | Open — **gates KS-1077** | — |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | NEW-16 | Still reproducing — **leaks more than recorded** | Open | — |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | NEW-8 | Still reproducing — worse inside `fund_analyzer` | Open | — |

**All twelve still carry `resolution: null`.** The six fixed ones are ready to close and have not been closed.

### Cycle-2 bugs — KS-1132 … KS-1149

Filed 2026-08-25, all children of KS-1066, assigned to Bình Hà Khoa. Labels: `MCP-Aloha` · severity · `retest-2026-08` · plus `security` / `regression`. **Statuses have moved since filing — see the re-test table below.**

| Ticket | Finding | Summary | Sev | Found in |
|---|---|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | NEW-27 | Server accepts TLS 1.0 and TLS 1.1 | **S2 · security** | KS-1080 |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | NEW-28 | Endpoint accepts a Microsoft Graph audience token with `Files.Read.All` | **S2 · security** | KS-1070 |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | NEW-29 | No refresh token persisted — session dies after 75 minutes | **S2** | KS-1070, KS-1080 |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | NEW-30 | `smpublic_dashboard` fails on every call, V2 and V3 | **S2 · regression** | KS-1073 |
| [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | NEW-31 | `get_cambridge_benchmarks` `as_of_date` documented optional but required | **S2** | KS-1071, KS-1075 |
| [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | NEW-32 | `get_cambridge_benchmarks` `limit` ignored — 550 rows for `limit=2` | **S2** | KS-1071, KS-1081 |
| [KS-1138](https://gendvn.atlassian.net/browse/KS-1138) | NEW-22 | `search_crbm_index` starves phrases under any limit | **S2** | KS-1072, KS-1075 |
| [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | NEW-33 | `get_cambridge_benchmarks` exact-match params, no discovery path | S3 | KS-1071, KS-1075 |
| [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) | NEW-34 | `list_tables` returns raw Python `"unhashable type: 'dict'"` | S3 | KS-1078 |
| [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) | O10 | `smpublic_main_v3` non-functional over MCP (Flask context) | S3 | KS-1078 |
| [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | NEW-3 | `Search_Funds` returns 320 irrelevant funds for special characters | S3 | KS-1072 |
| [KS-1143](https://gendvn.atlassian.net/browse/KS-1143) | NEW-6 | `period_months` silently discards explicit dates | S3 | KS-1074 |
| [KS-1144](https://gendvn.atlassian.net/browse/KS-1144) | NEW-20 | `Search_Funds` omits `manager_name` | S3 | KS-1082 |
| [KS-1145](https://gendvn.atlassian.net/browse/KS-1145) | NEW-35 | `query_fund_manager` allowlist error no longer lists columns | S3 · regression | KS-1076 |
| [KS-1146](https://gendvn.atlassian.net/browse/KS-1146) | NEW-36 | Success message in the `error` field on top/bottom funds | S3 | KS-1074 |
| [KS-1147](https://gendvn.atlassian.net/browse/KS-1147) | NEW-37 | `fee_model` slice `.dt` accessor error on the default call | S3 | KS-1073 |
| [KS-1148](https://gendvn.atlassian.net/browse/KS-1148) | NEW-38 | Omitted component counted as failed — `success_rate 0.0` | S4 | KS-1073 |
| [KS-1149](https://gendvn.atlassian.net/browse/KS-1149) | NEW-39 | `equity_beta` unbounded — 665 funds, 72 KB, no `limit` | S3 | KS-1074, KS-1081 |

**Four of these eighteen were known in cycle 1, deferred without a ticket, and re-found from scratch in cycle 2 at full cost** — KS-1140, KS-1142, KS-1143, KS-1144. Nothing in Jira recorded they were already known. **That is what deferring without a register row costs.**

#### Re-test pass — 2026-09-24, app build `0.9.11`, gateway `ks_0.163`

Dev remediation landed 2026-09-24; four S2s re-tested the same day. **Three of the four dev "fixed" claims were partial.** Client: Claude Code desktop, native HTTP, endpoint `https://mcp.conceptia.com/aloha/mcp`.

| Ticket | Finding | Verdict | What still reproduces | Action taken | Comment |
|---|---|---|---|---|---|
| [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | NEW-27 | **Fixed** | — TLS 1.0/1.1 now rejected with `SSL alert number 70` | → *Ready for UAT* | `21029` |
| [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | NEW-28 | **Partial — fails** | Graph-audience token with `Files.Read.All` still accepted; `WWW-Authenticate` still advertises bare-origin `resource`. PKCE `plain` and `/register` rate limit **are** fixed | → *In Progress* | `21030` |
| [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | NEW-29 | **Client-dependent** — Claude Code **fails**, Cursor **passes** | Same gateway process (start 2026-09-28 14:15:02Z): Claude Code has no `refreshToken` and dies at TTL (behavioural + artifact); Cursor renews silently 118 min past TTL. Gateway forwards `offline_access`; refresh reaches Cursor but not Claude Code. Ownership fork open (gateway vs client) | → *In Progress* | `21032`, `21089`, `21090`, `21091` |
| [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | NEW-30 | **Partial — fails** | 1- and 2-period windows still `Length mismatch … new values have 3 elements`, V2 **and** V3. ≥3 periods and the 12-period `'str' object has no attribute 'loc'` **are** fixed | → *In Progress* | `21031` |

**Not re-tested in this pass:** KS-1136 … KS-1149 (NEW-31…NEW-39, NEW-3, NEW-6, NEW-20, NEW-22, O10). They remain `0.9.7` evidence and are unverified against `0.9.11`.

**Second deployment lag.** `mcp.ksbeimc.com` runs the same gateway codebase on a pre-fix build — per dev comments `21017`/`21018` it still advertises PKCE `plain`, omits `offline_access`, and has no `/register` rate limit. NEW-28 and NEW-29 therefore remain fully open on that host. Upgrade is planned after `mcp.conceptia.com` UAT.

**Production residue from this pass:** 12 dynamic client registrations left on `mcp.conceptia.com` — `GenD-QA-KS1133-probe` ×10 (rate-limit probe), `GenD-QA-NEW43-probe-A`/`-B`. No cleanup endpoint was used; flagged for the gateway owner.

### Known but deliberately unfiled

| Finding | What | Why not filed |
|---|---|---|
| **NEW-40** (`ENV-2`) | Not-found returned as `status: "success"` with the exception as data | Fold into the KS-1079 remediation |
| **NEW-41** | SQL echo on **all five** datalake tools, not just `query_fund_manager` | Needs an owner ruling, not a unilateral bug — generalises NEW-23 on [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **NEW-42** (`DUP-REG`) | Two MCP registrations share one URL; tools answer via the connector while the native path reads authenticated and is not | Process/test-validity, not product |
| **`GATE-1`** | Solovis `investor_gate_pct` = 0.0 for fund 500, but two tools report `gate: 1.0` | ⚠️ **No ticket and no register row yet — needs both** |
| NEW-9, NEW-14, NEW-18, NEW-19, O5 | Carried from cycle 1, re-confirmed unchanged | Deferred at triage; see §2 and §3 |

### Where the rest of the evidence lives

| Artefact | Path |
|---|---|
| Cycle-2 session handoff | `Test Result/2nd Test/Claude Session Handoff 2026-08-25.md` |
| Cycle-2 comment drafts + Draft ID ↔ key mapping | `Test Result/2nd Test/_Jira comment drafts.md` |
| Cycle-1 compilation — **frozen**, annotated 2026-08-25 | `Test Guide/KS-1066 All Findings and Bugs Report.md` — per-bug repro detail (§2.1–§2.12), post-cycle probe evidence (§6.2), dead-link sweep (§4.3) |
| Cycle-1 session handoff | `Test Result/Claude Session Handoff.md` |
| Raw capture files (10) | `Test Result/logs/` |
| Retest of KS-1086…KS-1090 on 0.9.7 | `Test Result/KS-1086-1090 Retest 0.9.7.md` |

⚠️ **The cycle-1 triage sheet is stale** — it indexes ~30 of ~60 known findings and carries no staleness marker. For `0.9.7`, use `Test Result/2nd Test/KS-1083 2nd Test Result.md` §10.

---


## 1. Read this first — the four ID namespaces

Four different ID families are in circulation and they are **not** interchangeable. Confusing them is what produced the dead `browse/NEW-18` and `browse/AM-12` links found in live Jira.

| Family | Meaning | Is it a Jira key? | Where defined |
|---|---|:--:|---|
| **`O1`–`O10`** | Pre-cycle observations from the 2026-08-05 probe | **No** | `Test Guide/01_Aloha_MCP_Test_Plan.md` §3.2 |
| **`AM-01`–`AM-15`** | Draft story IDs, mapped to real keys on creation | **No** | `Test Guide/01_Aloha_MCP_Test_Plan.md` §mapping |
| **`NEW-nn`** | Findings discovered during execution | **No** | This file |
| **`KS-nnnn`** | Real Jira issues (stories, bugs, epic) | **Yes** | `gendvn.atlassian.net`, project `KS` |

> ⚠️ **Never write `https://gendvn.atlassian.net/browse/NEW-18` or `/browse/AM-12`.** There is no `NEW` or `AM` project in this Jira instance — those URLs 404. Write the ID as plain text and, if it has one, link its real `KS-nnnn` ticket instead.

**Note on the Test Guide files:** neither `01_Aloha_MCP_Test_Plan.md` nor `01_Aloha_MCP_Test_Plan.md` contains any `NEW-nn` ID. Both were written 2026-08-05, before execution, and reference only `O1`–`O10` and `AM-01`–`AM-15`. This is correct — they are design documents and should **not** be retrofitted with execution findings. Use this register instead.

---

## 2. NEW-nn findings register

**Status values:** `Filed` = has a Jira bug · `Deferred` = triaged S3/S4, consciously not filed (P3) · `Draft` = found post-cycle, not yet triaged or filed

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|---|:--:|---|---|
| **NEW-1** | Antigravity self-reported `mcp-remote` transport, violating the native-HTTP requirement of AC1 | *(process)* | KS-1070 | S4 | — | Deferred |
| **NEW-2** | Antigravity's Jira inventory used "33 files / 34 entries" wording and an off-by-one "23 vs 24" classification label. Headline 34 / 0 writes / 3 duplicates still agrees, but the report is **not** treated as a third schema-diff peer | *(process / reporting)* | KS-1071 | Low | — | Deferred — *"optional clarifying Jira comment; not required to close the tool-surface question"* |
| **NEW-3** | `Search_Funds("!@#$%")` returns **320 irrelevant funds** as a success — no `limit`, no truncation flag. **The slot is now filled**: assigned retrospectively 2026-08-25 when the finding was finally ticketed, closing the gap traced in §6.2 | `Search_Funds` | KS-1072 | S3 | [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | **Filed** 2026-08-25 — 2 cycles deferred |
| **NEW-4** | Malformed `start_date` / `end_date` accepted without validation | `fund_analyzer` | KS-1073 | S2 | [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | **Filed** — re-confirmed 2026-08-12 |
| **NEW-5** | `search_term` silently overrides an explicit valid `fund_id` | `fund_analyzer` | KS-1073 | S2 | [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | **Filed** |
| **NEW-6** | Supplying both `period_months` and explicit dates silently discards the dates. **Proven unambiguously 2026-08-22**: a 2020-01-01 → 2026-07-31 request with `period_months: 3` returned a 2026-05-30 → 2026-07-31 window. Reproduced on `calculate_annualized_returns`; same conditional pattern on the top/bottom tools | `calculate_annualized_returns`, `get_top_funds_by_returns`, `get_bottom_funds_by_returns` | KS-1074 | S3 | [KS-1143](https://gendvn.atlassian.net/browse/KS-1143) | **Fixed** — verified `0.9.11` 2026-09-30: all three tools reject the combo (`"Provide either period_months or start_date/end_date, not both"`); explicit dates alone honoured (comment 21101) → Ready for UAT |
| **NEW-7** | Returns all zeros — non-functional in both run modes (~695 funds) | `intraday_fund_returns` | KS-1074 | S2 | [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | **Filed** |
| **NEW-8** | Statistics computed over full fund history, not the requested window | `calculate_drawdown` | KS-1074 | S2 | [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | **Filed** — widened 2026-08-11, see §4 |
| **NEW-9** | Inverted-date error quality inconsistent and misleading across 3+ tools | multiple | KS-1074/75/79 | S3 | — | Deferred |
| **NEW-10** | Date `pattern` constraint applied inconsistently across schema | multiple | KS-1074 | S3 | — | Deferred — **root cause of KS-1088**, see §4 |
| **NEW-11** | Silent empty success when a name is passed where a `bbg_id` is expected | `get_benchmark_history` | KS-1075 | S2 | [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | **Filed** |
| **NEW-12 / NEW-13** | 5 of 15 fields renamed between the two tools — defaults do not compose | `get_fee_model_defaults` → `fee_model` | KS-1076 | S2 | [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | **Filed** |
| **NEW-14** | `asset_class_0` vs `asset_class_1` surfaced under generic key names | multiple | KS-1076 | S3 | — | Deferred |
| **NEW-15** | User-scoped ratings fail closed — no identity reaches the service | `list_rating_details_by_user` | KS-1077 | S2 | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | **Filed** (merged with O4) |
| **NEW-16** | Invalid input leaks full Trino/Java stack trace + MongoDB catalog prefixes | `describe_table` | KS-1078 | S2 | [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | **Filed** |
| **NEW-17** | `truncated: false` returned even when the 1000-row cap is hit | `get_data` | KS-1078/81 | S2 | [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | **Filed** |
| **NEW-18** | Omit-filter calls take a consistent ~86–90 s (latency, not correctness) | `get_fund_crbm` | KS-1081 | S3 | — | Deferred — *"document timeouts"* |
| **NEW-19** | Cursor returns `MCP error -32001` timeout where Claude Code succeeds | `get_liquidity_parameters` | KS-1081 | S3 | — | Deferred — *"align timeouts"* |
| **NEW-20** | Stripped search tools omit `manager_name`; undocumented output-shape gap. Dual-client 2026-08-23: `Search_Funds("Citadel Advisors")` → 9 funds, none carrying `manager_name`, one of them *ANTAEUS INTERNATIONAL INVESTMENTS, LTD.* | `Search_Funds`, `search_funds` | KS-1082 | S3 | [KS-1144](https://gendvn.atlassian.net/browse/KS-1144) | **Filed** 2026-08-25 — 2 cycles deferred |
| **NEW-21** | Windows < 12 months return the *cumulative* return in the `annualized_return` field; ≥ 12 months annualize correctly. Label does not distinguish | `calculate_annualized_returns` | post-cycle 2026-08-11 | S3 | [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | **Draft** — confirming |
| **NEW-22** | Multi-name query with a `limit` silently starves one search phrase to zero results; no truncation flag. **Two-client confirmed 2026-08-23.** `NEW-22-EXT` (new this cycle, same ticket): the **single-name** case starves too — `names: "S&P 500"`, `limit: 5` returns five sector sub-indices and not the head index. Limit is applied *before* relevance ordering | `search_crbm_index` | post-cycle 2026-08-11; EXT re-test 2026-08-23 | S2 | [KS-1138](https://gendvn.atlassian.net/browse/KS-1138) | **Filed** 2026-08-25 — closes this line on [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **NEW-23** | Raw generated SQL echoed in the **success** payload — contradicts the "no raw SQL" AC | `query_fund_manager` | post-cycle 2026-08-11 | S3 | [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | **Draft** — confirming |
| **NEW-24** | `truncated` completeness signal has three different behaviours across three tools | catalog-wide | post-cycle 2026-08-11 | S3 | [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | **Draft** — confirming |
| **NEW-25** | Matches against `fund_id` as well as fund name, contradicting its parameter description; no `matched_on`, no `limit`, no truncation flag | `Search_Funds` | post-cycle 2026-08-12 | S3 | [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | **Draft** — confirming |
| **NEW-26** | **Tool surface drifted 34 → 35 on build 0.9.7.** New tool `get_cambridge_benchmarks` (Cambridge Associates private-market benchmarks, `ks_model.cambridge_benchmark`) was absent from the drift baseline with no QA coverage of any kind. **Closed 2026-08-25:** covered by the 2nd cycle, captured in `Test Guide/02_Aloha_MCP_Tool_Reference.md`, and its three defects filed as NEW-31/32/33 below | `get_cambridge_benchmarks` + catalog-wide | re-test 2026-08-19 | S3 | — | **Closed** — superseded by NEW-31/32/33 |

### 2nd cycle, build `0.9.7` — NEW-27 … NEW-42 (issued 2026-08-25)

All two-client confirmed unless the row says otherwise. Local cycle-2 labels (`TLS-1`, `CB-1`, `DASH-1` …) are given in the Finding column because the 2nd-cycle reports use them throughout; **the `NEW-nn` ID is the canonical one.**

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|---|:--:|---|---|
| **NEW-27** | **`TLS-1`** — server completes TLS 1.0 and TLS 1.1 handshakes and serves full application responses over both. RFC 8996 says MUST NOT. Cycle 1 could not measure this at all | *(transport)* | KS-1080 | S2 | [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) | **Fixed** — verified `0.9.11`, 2026-09-24 |
| **NEW-28** | **Audience confusion / token pass-through** — token presented to the endpoint has `aud` = Microsoft Graph and `scp` including `Files.Read.All`, far wider than the advertised `openid profile user.read`. Carries O9's PKCE `plain` and open `/register` as sub-items | *(auth)* | KS-1070 T12 | S2 | [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) | **Filed** — security · ⚠️ re-test `0.9.11` **still reproduces**; PKCE/`register` sub-items fixed |
| **NEW-29** | **`AC5-FAIL`** — no `refreshToken` persisted; access token TTL **75 min**; 8 of 8 cold starts outside the window rejected. Scope lacks `offline_access` yet the AS advertises a `refresh_token` grant it never provisions | *(auth)* | KS-1070, KS-1080 | S2 | [KS-1134](https://gendvn.atlassian.net/browse/KS-1134) | **Filed** · ⚠️ re-test `0.9.11` (2026-09-29) now **client-dependent**: Claude Code still fails (no `refreshToken`, dies at ~92-min TTL), Cursor **passes** (silent renewal past TTL) on the **same gateway process**. Gateway forwards `offline_access`; ownership fork open — gateway withholds refresh from Claude's token request, or Claude's client drops it. Decisive test = raw `/oauth/token` response for the Claude flow |
| **NEW-30** | **`DASH-1`** — `smpublic_dashboard` fails on **every** call, V2 and V3, all window lengths, with raw pandas exceptions. Worked on `0.9.5`; **likely introduced by the fixes that closed KS-1085/1086/1088** | `fund_analyzer` | KS-1073 | S2 | [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) | **Filed** — regression · ⚠️ re-test `0.9.11` **narrowed to 1–2-period windows**, both API paths |
| **NEW-31** | **`CB-1`** — `as_of_date` documented optional but functionally required; omitting it returns a bare `KeyError` repr after ~77–79 s | `get_cambridge_benchmarks` | KS-1071, KS-1075 | S2 | [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | **Filed** |
| **NEW-32** | **`CB-3`** — `limit` silently ignored on the only working path: `limit: 2` → **550 rows / 1,147,397 bytes**, byte-identical on both clients. The only tool in the catalog that advertises a `limit` and ignores it | `get_cambridge_benchmarks` | KS-1071, KS-1081 | S2 | [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | **Fixed** — verified `0.9.11` 2026-09-30: `limit:2` exact-date path → `row_count 2`, `truncated true` (comment 21096) → Ready for UAT |
| **NEW-33** | **`CB-2`** — `asset_class` / `geography` are exact-match with no discovery path; wrong labels return `success` + `row_count: 0`. Real vocabulary recoverable only by querying `ks_model.cambridge_benchmark` directly | `get_cambridge_benchmarks` | KS-1071, KS-1075 | S3 | [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | **Filed** |
| **NEW-34** | **`LIST-1`** — invalid `db_name` returns raw Python `"unhashable type: 'dict'"`. Was the unnumbered §3 row; ID assigned 2026-08-25 on filing | `list_tables` | KS-1078 | S3 | [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) | **Fixed** — verified `0.9.11` 2026-09-30: not-found → structured message, malformed → identifier error, no raw `dict` (comment 21097) → Ready for UAT. ⚠️ doubly-quoted table names persist (cosmetic) |
| **NEW-35** | **`ERR-REG-1`** — the allowlist error no longer lists column names, pointing at the Python constant `FUND_MANAGER_MCP_ALLOWED_COLUMNS` and a count instead. **A regression in the catalog's reference error**, which KS-1079 held up as the template. Tool description ("64 columns") also now contradicts its own error ("31 allowed names") | `query_fund_manager` | KS-1076 | S3 | [KS-1145](https://gendvn.atlassian.net/browse/KS-1145) | **Filed** — regression |
| **NEW-36** | **`ENV-1`** — success prose returned in the top-level `error` field on a `status: success` response: `"error": "Successfully retrieved top 5 funds by returns"` | `get_top_funds_by_returns`, `get_bottom_funds_by_returns` | KS-1074 | S3 | [KS-1146](https://gendvn.atlassian.net/browse/KS-1146) | **Filed** |
| **NEW-37** | **`FEE-1`** — `fee_model` slice fails on the default call: `"Can only use .dt accessor with datetimelike values"`. Second of the two failing components; probably NEW-30's root-cause class | `fund_analyzer` | KS-1073 | S3 | [KS-1147](https://gendvn.atlassian.net/browse/KS-1147) | **Filed** |
| **NEW-38** | **`SUMMARY-1`** — a deliberately omitted component is counted as `failed_components: 1`, `success_rate: 0.0`. Misreports an intentional omission as a failure | `fund_analyzer` | KS-1073 | S4 | [KS-1148](https://gendvn.atlassian.net/browse/KS-1148) | **Fixed** — verified `0.9.11` 2026-09-30: all-slices-off → `failed_components: 0` (was 1) (comment 21102) → Ready for UAT. ⚠️ minor: `success_rate 0` over 0 components |
| **NEW-39** | **`BETA-1`** — no required params and no `limit`: 665 funds / 72,365 bytes, spooled to file on both clients. Values are correct; the payload is not | `equity_beta` | KS-1074, KS-1081 | S3 | [KS-1149](https://gendvn.atlassian.net/browse/KS-1149) | **Filed** — KS-1093 class |
| **NEW-40** | **`ENV-2`** — a not-found is returned as `status: "success"` with the exception carried as data. The mirror image of NEW-36 — same envelope-discipline defect from the other end | datalake tools | KS-1078 | S3 | — | **Resolved on `0.9.11`** (verified 2026-09-30): `get_data` (bad table / bad column) and `show_schemas` (bad catalog) now return `status: error`, not success-wrapped. ⚠️ residual: their error *messages* leak the same truncated raw Trino JSON as KS-1095 (status correct, message not sanitized). Only surviving success-wrapped-error is the `get_cambridge_benchmarks` **timeout** → KS-1182. Not filed (envelope defect gone) |
| **NEW-41** | **`NEW-23-EXT`** — the SQL echo NEW-23 records for `query_fund_manager` is **systemic**: all five datalake tools echo generated SQL on success, including the `_mcp_cap` wrapper | five datalake tools | KS-1078 | S3 | [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | **Draft** — generalises NEW-23; owner ruling still needed |
| **NEW-42** | **`DUP-REG`** — two MCP registrations share one URL: the `claude.ai conceptia-aloha` connector (Connected) and the native `conceptia-aloha` entry (Needs authentication). Tools respond via the connector while the native path reads as authenticated and is not. **A tester can misattribute which transport produced any given evidence** | *(test validity)* | KS-1070, KS-1080 | S3 | — | **Deferred** — process, not product. Verify which path the 2026-08-07 evidence used |

### Re-test pass, build `0.9.11` / gateway `ks_0.163` — NEW-43 (issued 2026-09-24)

Single-client (Claude Code desktop, native HTTP). **Not two-client confirmed** — treat as Draft until a second client reproduces it.

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|:--:|:--:|---|---|
| **NEW-43** | **`REG-1`** — `/register` does not issue distinct clients. **All 12 registrations in this pass returned one `client_id`**, and it is the same id the native Claude Code connection already holds, so dynamic registration confers no client separation and any rate limit or revocation is collective. Second limb: when `client_uri` is omitted the response is filled with a hardcoded `"client_uri": "https://cursor.sh"`; a supplied value is echoed correctly. Found while probing NEW-28's open-`/register` sub-item | *(auth)* | NEW-28 re-test | **S3** | — | **Draft** — candidate sub-item of [KS-1133](https://gendvn.atlassian.net/browse/KS-1133), owner ruling needed |

⚠️ **Not established:** whether a shared `client_id` is the gateway's deliberate single-app design (all clients fronting one Entra app registration) or an unintended collision. That distinction decides the severity and is a dev-side question. The `cursor.sh` default is cosmetic on its own; it is recorded because it suggests the registration path was built against one client and not generalised.

### 3rd cycle, build `0.9.11` — NEW-44 … NEW-46 (issued 2026-09-28/29)

Datalake tools (4) exposed for this cycle; full 34-tool surface swept. Client: Claude Code desktop, native HTTP.

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|:--:|:--:|---|---|
| **NEW-44** | **`SQLI-1`** — `get_data` `filter_cond` accepts a `SELECT` subquery; the `rating_detail` block (applied only to top-level `table_name`) is bypassed by `fund_id IN (SELECT … FROM rating_detail)`, which executes (`status: success`). Confirmed read-only with `AND 1=0` (no rows exfiltrated). Keyword blocklist cannot make an arbitrary WHERE fragment safe | `get_data` | 3rd cycle | **S2** | [KS-1181](https://gendvn.atlassian.net/browse/KS-1181) | **Filed** 2026-09-29 → quan |
| **NEW-45** | **`CB-TIMEOUT`** — `get_cambridge_benchmarks` times out on populated combinations; a backend timeout is wrapped as `status: success`, `row_count: 1`, `benchmarks:[{"message":"execution error:query timed out"}]`. Empty/bad-value paths work. Blocks verification of KS-1136/KS-1137 | `get_cambridge_benchmarks` | 3rd cycle | **S2** | [KS-1182](https://gendvn.atlassian.net/browse/KS-1182) | **Filed** 2026-09-29 → quan |
| **NEW-46** | **`AVAIL-1`** — full server unresponsiveness (every tool + unauthenticated static `/.well-known`, 30 s timeout) immediately after two NEW-45 timeouts on 2026-09-28; process restarted (uptime start 08:05Z → 14:15Z). **Causation not proven** — needs server logs for 10:31–10:37Z. Not reproduced deliberately (would be a DoS test) | *(platform)* | 3rd cycle | **S1** | [KS-1183](https://gendvn.atlassian.net/browse/KS-1183) | **Filed** 2026-09-29 → quan |

**3rd-cycle stories filed 2026-09-29** (assigned Bình): AM-16 → [KS-1184](https://gendvn.atlassian.net/browse/KS-1184) · AM-17 → [KS-1185](https://gendvn.atlassian.net/browse/KS-1185) · AM-18 → [KS-1186](https://gendvn.atlassian.net/browse/KS-1186). Add to the Draft ID ↔ Jira map in `01_Aloha_MCP_Test_Plan.md`.

_Filing note: the Atlassian connector threw `403 "app not installed"` on all writes for part of 2026-09-29, then recovered. All 3rd-cycle bugs (KS-1181/1182/1183), stories (KS-1184/1185/1186), 11 verification comments, and 9 → Ready for UAT transitions were completed after recovery. Draft-of-record: `Test Result/3rd Test/Jira Filing Queue.md`._

### 3rd cycle re-test verdicts — cycle-1/cycle-2 tickets (build `0.9.11`)

**Every functional bug re-tested is fixed.** The remainder are security/availability/error-hygiene, tracked above.

| Ticket | Finding | Verdict | Note |
|---|---|---|---|
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | NEW-7 | **FIXED** | `intraday_fund_returns` → honest `data_available:false`, not fake zeros (already *Ready for UAT*) |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | fee compose | **FIXED** | `get_fee_model_defaults` aliases forward into `fee_model` (already *Ready for UAT*) |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | NEW-8 | **FIXED** | `calculate_drawdown` respects window |
| [KS-1138](https://gendvn.atlassian.net/browse/KS-1138) | NEW-22 | **FIXED** | `search_crbm_index` phrase representation |
| [KS-1139](https://gendvn.atlassian.net/browse/KS-1139) | NEW-33 | **FIXED** | bad values → error lists known vocabulary |
| [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | NEW-3 | **FIXED** | special-char-only search rejected |
| [KS-1144](https://gendvn.atlassian.net/browse/KS-1144) | NEW-20 | **FIXED** | `manager_name` present |
| [KS-1145](https://gendvn.atlassian.net/browse/KS-1145) | NEW-35 | **FIXED** | allowlist error lists 31 columns |
| [KS-1146](https://gendvn.atlassian.net/browse/KS-1146) | NEW-36 | **FIXED** | success prose in `message`, not `error` |
| [KS-1147](https://gendvn.atlassian.net/browse/KS-1147) | NEW-37 | **FIXED** | `fee_model` no `.dt` error |
| [KS-1149](https://gendvn.atlassian.net/browse/KS-1149) | NEW-39 | **FIXED** | `equity_beta` honours `limit` |
| [KS-1136](https://gendvn.atlassian.net/browse/KS-1136) | NEW-31 | **BLOCKED** | omit-path no longer errors, but populated queries time out (NEW-45) — happy path unverifiable |
| [KS-1137](https://gendvn.atlassian.net/browse/KS-1137) | NEW-32 | **FIXED** (2026-09-30) | `limit:2` on the exact-date path → `row_count: 2` (was 550), `truncated: true`. → Ready for UAT, comment 21096. (Omit-path list still gated by KS-1182, separate path) |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | NEW-16 | **PARTIAL — still fails** | Re-confirmed live 2026-09-30 (comment 21098) → back to *In Progress*. Fixed: no `status:success` wrap, 21-frame stack gone, Trino **version** stamp gone, `mongodb.` prefix gone. Still: raw Trino error **truncated not sanitized** — leaks `Trino`, `errorCode`, `errorName`, `errorType`, `failureInfo`; not agent-consumable. Fix lead: adopt `list_tables`' clean pre-check message |

PASS verification comments posted and all 9 *Development Complete* tickets (KS-1096, 1138, 1139, 1142, 1144, 1145, 1146, 1147, 1149) transitioned to **Ready for UAT** on 2026-09-29. KS-1089 and KS-1091 were already *Ready for UAT* (comment only).

**NEW-47** (`CAT-1`, S4) — filed 2026-09-29 as [KS-1187](https://gendvn.atlassian.net/browse/KS-1187) → quan. Catalog-quality: `fee_model` desc says "15 parameters" but 16 are required; `get_liquidity_parameters.include_all_funds` and `list_rating_details_by_user.limit` declare no machine-readable `default`. Surfaced by the KS-1071 AC5 dual-client schema diff (Claude §10 vs `Test Result/3rd Test/Cursor tool dump 0.9.11.json`, byte-identical). **KS-1071 AC5 → Pass** (was Partial).

**NEW-48** (`CAT-2`, S2) — filed 2026-09-29 as [KS-1188](https://gendvn.atlassian.net/browse/KS-1188) → quan. `calculate_drawdown` response-quality (found during KS-1096 UAT, two-client): (1) `top_3_losses` padded with **gains** when a window has <3 down months — S2 wrong data; (2) `return_type: gross` → raw Python `TypeError` (KS-1095 class) — S3; (3) `fourth_worst_drawdown` sentinel `0.0` vs `null` across funds — S4. KS-1096 itself verified **fixed** (window scoping correct, denominator arithmetic two-client: comments 21079 Claude, 21094 Cursor).

### Re-test of dev fixes, build `0.9.13` / gateway `ks_0.170` — NEW-49 … NEW-54 (issued 2026-10-12)

Client: Claude Code desktop 2.1.295 via the claude.ai `conceptia-aloha` connector, plus OpenSSL 3.5.9 / curl 8.22.0. NEW-49…52 first seen 2026-10-09 and re-confirmed 2026-10-12. Single-client.

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|:--:|:--:|---|---|
| **NEW-49** | `/oauth/token` forwards a refresh token without the `mcpgw_rt.` prefix to Azure and returns Azure's raw `AADSTS9002313` body (trace + correlation IDs). The sealed-token client binding does not cover this path | *(auth)* | KS-1134 re-test | S3 | [KS-1191](https://gendvn.atlassian.net/browse/KS-1191) | **Filed** 2026-10-12 → quan |
| **NEW-50** | Dashboard `fund_info.incep_date` = window start (`2025-08-31` vs `liquidity_cost` `2020-12-29` in the same response); every "Since Inception" metric is window-scoped | `fund_analyzer` | KS-1135 re-test | S3 | [KS-1192](https://gendvn.atlassian.net/browse/KS-1192) | **Filed** 2026-10-12 → quan |
| **NEW-51** | 2-period window returns `Beta` 307.58 (SBMMTB3) / 25.45 (LEGATRUU) and `Correlation_Since_Inception` 1.0 for every index instead of `N/A` | `fund_analyzer` | KS-1135 re-test | S3 | [KS-1193](https://gendvn.atlassian.net/browse/KS-1193) | **Filed** 2026-10-12 → quan |
| **NEW-52** | Dashboard `Drawdown_Metrics` mixes `0.0`, `null`, `"N/A"` for absent drawdowns — the KS-1188 item-3 defect on a second surface | `fund_analyzer` | KS-1188 re-test | S4 | [KS-1194](https://gendvn.atlassian.net/browse/KS-1194) | **Filed** 2026-10-12 → quan |
| **NEW-53** | `registry.conceptia.com` completes TLS 1.0 and 1.1 handshakes (`ECDHE-RSA-AES128-SHA`); its Traefik router lacks `mcp-tls12` | *(platform)* | KS-1132 re-test | **S2** | [KS-1195](https://gendvn.atlassian.net/browse/KS-1195) | **Filed** 2026-10-12 → quan |
| **NEW-54** | **Split from NEW-28 headline:** tokens still Graph-audience; `MCP_API_SCOPE` not enabled (needs Entra "Expose an API" + admin consent) | *(auth)* | KS-1133 split | **S2** | [KS-1196](https://gendvn.atlassian.net/browse/KS-1196) | **Filed** 2026-10-12 → quan. KS-1133 → Ready for UAT |

**Re-test 2026-10-14, build `0.9.14` / gateway `ks_0.172`:**

| ID | Ticket | Result |
|---|---|---|
| NEW-49 | KS-1191 | PASS on the leak. Known limitation: the gateway's own `client_id` path still forwards raw tokens to Azure. Status left with dev |
| NEW-50 | KS-1192 | PASS → Ready for UAT. Open KS question: `incep_date` (Solovis 2020-12-29) vs "since inception" scope (returns from 1995-07-31) |
| NEW-51 | KS-1193 | PASS → Ready for UAT. Gap → NEW-55 |
| NEW-52 | KS-1194 | PASS → Ready for UAT |
| NEW-53 | KS-1195 | PASS → Ready for UAT |
| NEW-54 | KS-1196 | BLOCKED on Entra admin; token still `aud` Graph with `Files.Read.All` |
| **NEW-55** | [KS-1205](https://gendvn.atlassian.net/browse/KS-1205) | **New, S3:** dashboard `Autoscore` `ir`/`autoscore` still numeric below the 12-period minimum (`0.2739` / `0.5670` / `0.9933` at 1 / 2 / 11 months, `autoscore 5`). **Filed** 2026-10-14 → quan |

| **NEW-56** | [KS-1210](https://gendvn.atlassian.net/browse/KS-1210) | **New, S4 (2026-10-21, staging `0.9.15`):** `get_cambridge_benchmarks` `exact`/`nearest` paths return `as_of_date`/`first_transaction_period` as `YYYY-MM-DD 00:00:00.000`; the `list` path returns `YYYY-MM-DD`. **Filed** 2026-10-21 → quan |

**Totals:** NEW-1 … NEW-56, **56 IDs issued** across 55 rows — NEW-12/NEW-13 share one.
**40 Filed · 9 Deferred · 6 Draft · 1 Closed.** **Next free finding ID: NEW-57.**

Cycle 2 filed **18 bugs in one batch**, [KS-1132](https://gendvn.atlassian.net/browse/KS-1132) … [KS-1149](https://gendvn.atlassian.net/browse/KS-1149), all children of [KS-1066](https://gendvn.atlassian.net/browse/KS-1066), assigned to Bình Hà Khoa, status *To Do*. Labels: `MCP-Aloha` · severity (`S2`/`S3`/`S4`) · `retest-2026-08` · plus `security` / `regression`.

> **The DEFER-1 lesson, in numbers.** Four of those 18 — NEW-3, NEW-6, NEW-20 and LIST-1/NEW-34 — were found in cycle 1, deferred **without a ticket**, and then **re-found from scratch by cycle 2 at full cost**, because nothing in Jira recorded they were already known. Deferring is fine; deferring without a register row and a ticket is what makes the work repeat.

---

## 3. Findings that were triaged but never given a NEW-nn

These appear in the KS-1083 triage sheet with no finding ID. **They are not tracked by the NEW-nn series** — assign IDs from NEW-43 onward if they need to be referenced. Two rows were given IDs and filed on 2026-08-25 and now live in §2.

| Finding | Tool | Source | Sev | Ticket | Status |
|---|---|---|:--:|---|---|
| Silent empty success on invalid `fund_id` | `get_fund_returns` | KS-1074 | S2 | [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | Filed |
| No byte cap on omit-filter and wide responses | catalog-wide | KS-1081 | S2 | [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | Filed |
| Elasticsearch special-character raw body | search tools | KS-1072 | S3 | [KS-1142](https://gendvn.atlassian.net/browse/KS-1142) | **→ now NEW-3, Filed 2026-08-25.** ⚠️ The ticket covers the `"!@#$%"` → 320-funds half only; the **raw Elasticsearch body** from the longer character set was not re-run this cycle and is still unverified on `0.9.7` — re-check it with [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) |
| Raw Python `unhashable type: 'dict'` error | `list_tables` | KS-1078 | S3 | [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) | **→ now NEW-34, Filed 2026-08-25** |
| Error catalogue below the 80% Actionable+Informative bar | catalog-wide | KS-1079 | S3 | — | Deferred |
| 15-param discoverability | `fee_model` | KS-1082 | S3 | — | Deferred (overlaps KS-1091) |
| `start_date` has no default | `fund_analyzer` | KS-1082 | S3 | — | Deferred |
| Incomplete manager search | `query_fund_manager` | KS-1082 | S3 | — | Deferred |
| No timed stop→start→no-reauth restart log *(recorded as "AC5-gap")* | *(process)* | KS-1070 | Low | — | Deferred |

---

## 4. Amendments to filed bugs

Findings that **widen or re-scope an already-filed ticket** rather than standing alone. Track these — a fix scoped to the original wording would leave the defect partly live.

| Ref | Ticket | Amendment | Raised |
|---|---|---|---|
| **NEW-8 / KS-1096-A** | [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | Filed as *"headline metrics reference dates outside the window"*. Live re-test shows **every statistic except `total_periods` is computed over the fund's full 348-month history**. A fix correcting only the date fields would leave `number_down_months`, `top_3_losses` and the drawdown magnitudes wrong | 2026-08-11 |
| **NEW-4 / KS-1088-A** | [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Root cause identified: `start_date` / `end_date` carry **no `pattern`** in the schema while `custom_start_date_1/2` and `custom_end_date_1/2` all do. Merges with **NEW-10** as one fix. Regex alone is insufficient — `2026-13-45` matches it and needs a server-side calendar check | 2026-08-12 |

**Open on KS-1088.** One case is still unmeasured: a malformed date against a **valid** fund — does `fund_analyzer` succeed over an undefined window, or crash? The 2026-08-12 probe used an ambiguous `search_term` deliberately to keep the response small; the valid-fund path returns ~600 KB (O3 / KS-1093). Run it with response-to-file capture before closing KS-1088.

### 4.0 Scope decision and tickets created, 2026-08-14

**Option 2 was chosen: the 12 bugs stay under [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)**, which now stays open through remediation rather than closing as a verification-only epic. Its description carries two AC sets — Part A (verification, substantially done) and Part B (remediation and re-test, the actual close trigger).

| Key | Type | Parent | Purpose |
|---|---|---|---|
| [KS-1098](https://gendvn.atlassian.net/browse/KS-1098) | Epic | — | Re-test cycle against a remediated build; carries report §7's five revisions. **`blocks` KS-1066** |
| [KS-1099](https://gendvn.atlassian.net/browse/KS-1099) | Story | KS-1098 | Script the 34-tool smoke pass — do it before the re-test runs |
| [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) | Story | KS-1066 | Two-client confirmation of NEW-21…NEW-25, then file or dismiss |

**Remediation is under way.** Six of the 12 bugs moved to *In Progress* assigned to `quan`: KS-1091, KS-1092, KS-1093, KS-1094, KS-1095, KS-1096 — both P0s included. No new build had shipped at the last `health_check` (2026-08-12, still `0.9.5`), so nothing is re-verified.

~~**Two confirmed defects remain unfiled**, consciously, as of 2026-08-14: `smpublic_main_v3` / O10 non-functional over MCP (KS-1078's own AC requires a defect for it), and `list_tables` raw Python `unhashable type: 'dict'` on an invalid `db_name`.~~ **Both filed 2026-08-25** — [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) (O10) and [KS-1140](https://gendvn.atlassian.net/browse/KS-1140) (NEW-34). The KS-1066 description still lists them under *Known gaps carried openly* and should be updated.

### 4.1 Ticket-hygiene items — open, not findings

Housekeeping on the tickets themselves. Tracked here so they are not lost between cycles; none is a product defect.

| Item | Detail | Source |
|---|---|---|
| **KS-1085 is owned by another QA — do not align it** | It carries **no `S2` label** (labels are empty) and Jira priority **Medium**, where its eleven siblings carry `S2`/`MCP-Aloha`/`AM-14` and priority High. Its reporter and assignee are **Ha Khoa Dinh**; all eleven others are Bình Hà Khoa. **Decision 2026-08-14: leave it as filed and treat it as an independent ticket.** The metadata gap is recorded, not a defect to fix. When counting "12 S2 bugs", remember KS-1085 will not match an `S2` label filter — [KS-1083](https://gendvn.atlassian.net/browse/KS-1083)'s triage comment is the authority on the set, not Jira labels | Verified live 2026-08-14 |
| **~7 dead links deliberately left** | In comments authored by Ha Khoa Dinh: KS-1071 `20722`, KS-1075 `20747`, KS-1076 `20748`, KS-1078 `20750`, KS-1081 `20753`. **Spot-verified live 2026-08-14:** KS-1078 comment `20750` still contains working `browse/NEW-16` and `browse/NEW-17` markdown links. Editing another person's comment was judged out of scope — raise with them or authorise a second pass | Report §4.3 + live check |

> ✅ **Resolved 2026-08-14 — the `AM-12` question is closed.** An earlier revision of this section flagged a contradiction: report §4.3 lists KS-1084 as clean while report §7 says literal `[AM-12](…/browse/AM-12)` links are *"still present in live ticket descriptions"*. **KS-1084's live description was read directly and is clean** — the safe-usage bullet correctly links [KS-1081](https://gendvn.atlassian.net/browse/KS-1081). §4.3 is right; **report §7's closing recommendation is stale**. No action needed; do not re-raise.

### 4.2 Cycle-2 filing pass, 2026-08-25

**18 bugs filed under [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)** — the Part C set from `Test Result/2nd Test/_Jira comment drafts.md` (15) plus FEE-1, SUMMARY-1 and BETA-1, which the drafts had not listed. Mapping in §2. Two decisions worth recording:

* **NEW-22 was filed as its own bug ([KS-1138](https://gendvn.atlassian.net/browse/KS-1138)), not folded into KS-1100.** KS-1100's own acceptance criteria require confirmed findings to be *"filed as `[MCP-Aloha] Bug: …` under this epic"*, so the separate ticket **is** what closes that line. **KS-1100 stays open** for NEW-21, NEW-23, NEW-24 and NEW-25.
* **NEW-27 and NEW-28 are security findings filed in KS**, labelled `security`, because this site has no separate security project. Route them to a security review rather than the normal QA queue.

**Deliberately not filed:** NEW-40 and NEW-42 (see §2), and the cycle-1 deferrals the 2nd cycle re-confirmed unchanged — NEW-9, NEW-14, NEW-18, NEW-19 and O5.

**Before verifying [KS-1100](https://gendvn.atlassian.net/browse/KS-1100)'s NEW-25, fix its wording.** The mechanism on file is wrong: `Search_Funds` matches `fund_id` on the **solovis index only** — ALB ids are not matched (`Search_Funds("104766")` → *"No funds found"*, although ALB fund 104766 exists and `Search_Funds("Citadel Investment")` returns it). Dual-client confirmed 2026-08-23. Verification must cover a solovis id **and** an ALB id, or it tests the wrong thing.

**Follow-on bookkeeping, still open:**

| Item | Where |
|---|---|
| KS-1066 description still lists O10 and LIST-1 under *Known gaps carried openly* — both are now filed | [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) |
| Six bugs verified fixed still carry `resolution: null` — KS-1085, 1086, 1087, 1088, 1090 close; KS-1089 re-scope | Jira |
| KS-1083 triage sheet's "ES special-char raw body" row still has an empty Bug-key column | §6.2 |
| `KS-1086`'s title describes the **old** defect — anyone verifying by title will misread it | Jira |

---

## 5. Pre-cycle observations O1–O10 — final disposition

All ten **confirmed**; none by-design or not-reproducible. Defined in `Test Guide/01_Aloha_MCP_Test_Plan.md` §3.2.

> **The severities below are canonical — two other documents disagree with them, and neither supersedes this table.**
> - `01_Aloha_MCP_Test_Plan.md` §7.4 cites O1/O5/O7 as S3 and O6/O10 as S4. Those are **pre-cycle illustrations** of the rubric, written 2026-08-05 before any of the ten was executed. Execution moved **O1 to S2** (the ambiguous-resolution crash makes a primary tool unusable) and **O10 to S3**.
> - `Test Result/KS-1066 …Report.md` §3 rates O5/O9 "Medium", O6 "Low/Medium", O8 "Low" and O10 "Confirmed Fail". That report says so itself: those items never went through formal S1–S4 triage in KS-1083, so the words are descriptive, not rubric values. This table assigns the S-numbers.
> - **O4 is the one to read carefully.** Plan §7.4 lists it as "S1 *if confirmed*" and plan §11.1 makes a confirmed S1 on user scoping an automatic Fail. It was confirmed — but it **fails closed** (empty result + explicit "no identity" message) rather than serving one user another's data, so the automatic-S1 clause never fired. It is **S2**. The cycle's Fail verdict rests on the smoke pass rate (≈73% vs the 80% bar), not on O4.

| ID | Observation | Sev | Ticket / tracking |
|---|---|:--:|---|
| **O1** | `fund_analyzer` silently resolves ambiguous `search_term` to top ES hit | S2 | [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) — re-reproduced 2026-08-12 (resolved to `986`; top hit unstable day to day) |
| **O2** | `start_date` does not scope the returned series | S2 | [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) |
| **O3** | ~600 KB payload with all slices off; no server cap | S2 | [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) + [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) |
| **O4** | No identity forwarded despite completed OAuth | S2 | [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — still reproduces 2026-08-12 |
| **O5** | Three duplicate tool alias pairs | S3 | — deferred (catalog debt) |
| **O6** | `fund_id` type inconsistent: string vs number across search tools | S4 | — tracked in KS-1072 |
| **O7** | Failure detail as Python `dict` repr, not JSON | S3 | **FIXED on 0.9.7** — the original dict-repr defect is gone. ⚠️ A *new* raw-Python-in-errors problem exists in the same tool via NEW-30; they are two items, not one |
| **O8** | Legacy `/aloha/sse` answers 401, not 404 | S3 | — owner disposition open (plan §9 Q7) |
| **O9** | PKCE `plain` advertised; `/register` open with auth method `none` | S3 | folded into [KS-1133](https://gendvn.atlassian.net/browse/KS-1133) (NEW-28) as sub-items; owner disposition still open (plan §9 Q6) |
| **O10** | `smpublic_main_v3` non-functional over MCP | S3 | [KS-1141](https://gendvn.atlassian.net/browse/KS-1141) — **Fixed** on `0.9.11`: tool **removed from catalog** (dev's option), confirmed absent two-client 2026-09-29/30 (comment 21099) → Ready for UAT |

---

## 6. Known numbering defects in this series

Recorded so nobody re-derives them.

1. ~~**Only NEW-3 was never issued — NEW-2 exists.**~~ **Resolved 2026-08-25: NEW-3 is now issued** and points at the KS-1072 special-character finding, exactly as §6.2 recommended, filed as [KS-1142](https://gendvn.atlassian.net/browse/KS-1142). NEW-2 remains a real KS-1071 finding that never reached the KS-1083 triage sheet because it is a reporting-quality note about another client's Jira comment, not a product defect. **The series is now whole** — every ID NEW-1 … NEW-42 is issued.
2. **NEW-1 was double-assigned.** `KS-1070 1st Test Result.md` uses NEW-1 for the Antigravity `mcp-remote` transport issue; `KS-1072 1st Test Result.md` and `KS-1072 1st Test Result.md` independently use **NEW-1** for the Elasticsearch special-character raw-body leak. Two different findings, same ID. This register's NEW-1 is the KS-1070 one (the reading the KS-1083 triage sheet takes).
3. **NEW-19 was briefly double-assigned.** `KS-1082 1st Test Result.md` used NEW-19 for the `manager_name` output-shape finding; the consolidated report remapped that to **NEW-20** and reserved NEW-19 for the Cursor liquidity timeout. Searching the repo for NEW-19 returns both.
4. **NEW-12 and NEW-13 are one finding** raised independently by two clients, never merged into a single ID.
5. **Nine triaged findings carry no ID at all** (§3). NEW-nn is therefore *not* a complete index of the cycle's findings — the KS-1083 triage sheet is.
6. **Dead `browse/NEW-nn` links in live Jira — swept 2026-08-12.** 52 removed from 20 locations. Remaining: ~7 in comments authored by another QA (Ha Khoa Dinh), deliberately left. Detail in `Test Guide/KS-1066 All Findings and Bugs Report.md` §4.3.

### 6.1 Why the numbering broke — the ID scheme changed mid-cycle

The gaps and collisions all trace to one cause: **`NEW-nn` was not a single global counter.** Three schemes ran in sequence, and nobody reconciled them.

| Stories | Scheme in use | Evidence |
|---|---|---|
| KS-1070, KS-1071 | **Running global counter**, one finding per story | KS-1070 → `NEW-1`; KS-1071 → `NEW-2` |
| KS-1072 | **Counter reset per story**, plus a Cursor-only prefixed scheme | Claude called its finding `NEW-1` *again*; Cursor called the same class of finding `NEW-S1` |
| KS-1073 onward | **Prefixed per-story IDs (Cursor) mapped to a resumed global series** | Cursor `NEW-P1`, `NEW-D1`, `NEW-D2` → consolidated as `NEW-5`, *(unmapped)*, `NEW-4` |

The KS-1073 consolidator resumed the global series at **NEW-4**, i.e. it assumed NEW-1, NEW-2 and NEW-3 were already consumed. NEW-1 and NEW-2 genuinely were. **NEW-3 was not** — it was the slot the KS-1072 finding would have taken had that story continued the counter instead of resetting it.

### 6.2 NEW-2 and NEW-3 — full trace

**NEW-2 exists.** It is a real finding, and it *is* Antigravity-related:

> *"Antigravity Jira inventory used '33 files / 34 entries' wording and an off-by-one '23 vs 24' label — headline 34 still agrees, but not a peer schema-diff"* — Low (reporting) — `KS-1071 1st Test Result.md`

Its consequence was that Antigravity's KS-1071 inventory was **not counted as a third schema-diff peer**; the 34-tool / 0-write / 3-duplicate conclusion rests on Cursor ↔ Claude Code only. It never appears in the KS-1083 triage sheet because triage covered **product defects**, and NEW-2 is a reporting-quality note about another client's Jira comment. That absence is what made it look unissued.

**NEW-3 was never written.** The finding that belongs in the slot is the KS-1072 Elasticsearch special-character behaviour, which exists under two other labels instead:

| Client | Label used | Finding |
|---|---|---|
| Claude Code | `NEW-1` *(collision — see §6 item 2)* | Stronger special-char set returns a **raw Elasticsearch body** — index UUID, node id, dated index name |
| Cursor | `NEW-S1` | `Search_Funds("!@#$%")` returns **320 funds** instead of empty or an error |

Both were carried into KS-1083 triage as the single unnumbered row **"ES special-char raw body · KS-1072 · S3 · Deferred"** — with an empty Bug-key column and no `NEW-nn`. So the finding survived; only its ID did not.

**Answer to "did NEW-2/NEW-3 come from the Antigravity tester?"** — Half. **NEW-2 yes**, it is entirely about Antigravity's reporting, as is NEW-1. **NEW-3 no** — it is a numbering artefact of the KS-1072 counter reset, and the underlying finding came from Cursor and Claude Code, not Antigravity.

~~**If you want the series made whole:**~~ **Done, 2026-08-25.** `NEW-3` was assigned retrospectively to the ES special-character finding and filed as [KS-1142](https://gendvn.atlassian.net/browse/KS-1142). §2 and §3 both now carry it. **Remaining bookkeeping:** the `KS-1083` triage sheet's unnumbered "ES special-char raw body" row still has an empty Bug-key column — add `NEW-3` / `KS-1142` there.

**One half of the finding is still unverified.** KS-1142 covers Cursor's `Search_Funds("!@#$%")` → 320 funds. Claude Code's half — the **longer** character set returning a raw Elasticsearch body with index UUID, node id and dated index name — was **not re-run in cycle 2**. It is a KS-1095-class leak and should be re-probed when KS-1095 is verified. Do not treat KS-1142 as closing both halves.

---

## 7. Related: documented behaviour rules (not findings)

`Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` §4 lists **R1–R11** — behaviours the server documents in its own schema that have **no test case** in any story. They are not defects; they are untested documented behaviour. Highest-value: **R1** (top/bottom funds silently exclude any fund with a data gap), **R2** (`include_liquidity_cost: false` switches the dashboard from V3 to V2), **R7** (contradictory `gate` defaults between `calculate_liquidity_cost` and `fund_analyzer`).

**Two of them touch open findings directly, so read them before writing a fix or a re-test:**

- **R2 ↔ O3 / KS-1085.** O3's headline measurement ("all slices off → ~613 KB") was taken with `include_liquidity_cost: false`, which R2 says silently switches the dashboard from load_data **V3 to V2**. The 613 KB figure is therefore from a *different code path* than the default all-slices-on call. Any payload-cap fix must be validated on both paths.
- **R11 ↔ NEW-22.** `search_crbm_index.split_commas` defaults **true**, so a single string containing commas is silently split into separate OR phrases. That is the same OR-semantics machinery that lets `limit` starve one phrase to zero rows in NEW-22. Likely one fix, not two — carried onto [KS-1138](https://gendvn.atlassian.net/browse/KS-1138).

**R12 — added 2026-08-21 from the 2nd cycle.** `get_cambridge_benchmarks.use_nearest` defaults **true**, silently substituting the nearest prior as-of date. Same silent-substitution class as R1 and R11, and like them it has **no test case**. Read it alongside NEW-31/32/33 before writing a fix for that tool.

### 7.1 Verified-correct behaviour — do not re-derive

Recorded because the natural assumption is the opposite, and re-testing costs time.

| Behaviour | Evidence |
|---|---|
| **Date-window scoping is per-tool, not globally broken.** `get_fund_returns` and `calculate_crbm_returns` both scoped correctly (all returned rows inside the requested window); `calculate_drawdown` did not. Which tools honour the window **cannot be predicted from the catalog** — it has to be asserted per tool | Report §6.3, probe 2026-08-11 |
| **`calculate_annualized_returns` arithmetic is correct.** NEW-21 is a *disclosure* defect, not a maths error: sub-annual windows returning the cumulative figure is likely intentional and GIPS-conformant (annualizing under one year is prohibited). The ≥ 12-month path annualizes correctly — verified against a manual compounding | Report §6.2, NEW-21 evidence |
| ⚠️ ~~**The 34-tool surface has not drifted.**~~ **Stale — superseded 2026-08-19.** True of `0.9.5` only. `0.9.7` serves **35** tools; `get_cambridge_benchmarks` was added and nothing was removed. Canonical baseline is now `Test Guide/02_Aloha_MCP_Tool_Reference.md`. A 2026-08-20 Cursor dump showing 34 was a **dump artefact**, not a per-client difference — both clients see 35 | Report §6.1 · 2nd cycle KS-1071 |
| **Fixture fund 500 still resolves cleanly**, exactly 1 result, source `solovis` | Report §6.1 · re-confirmed 0.9.7 |
| **`calculate_annualized_returns` values reconcile against an independent source.** 12-month fund 500 → 18.676671%, matching manual compounding of the 12 monthly nets from `get_fund_returns`. `get_fund_returns` and the `fund_analyzer` slice agree **to 10 decimal places** across two code paths | 2nd cycle KS-1074 §8 |
| **R1 gap-exclusion is now disclosed**, not silent: the response states `total_funds_analyzed: 49` vs `total_funds_with_data: 70` with `history_completeness`. The exclusion still happens — it is now visible | 2nd cycle KS-1074, KS-1082 |
| ⚠️ **The cycle-1 safe-usage guidance contains a false line.** *"Do not expect the `include_*` flags to shrink `fund_analyzer`"* is **wrong on 0.9.7** and discourages a control that now works — all-slices-off went from 613 KB to ~30 lines. Correct it before reusing that guidance | 2nd cycle KS-1081 §8 |

---

## 8. How to maintain this file

1. **New finding?** Take the next free ID from the header, add a row to §2, bump *Next free finding ID*.
2. **Filed a bug?** Set Status to `Filed` and add the `KS-nnnn` link. Never link the NEW-nn itself.
3. **Deferred at triage?** Set Status to `Deferred` and record the disposition wording verbatim from the triage sheet.
4. **Widened an existing bug?** Add to §4 rather than minting a new ID — and say what a too-narrow fix would miss.
5. **Writing in Jira?** NEW-nn goes in as plain text. Link only the real `KS-nnnn`.

### Source documents

| Document | Role |
|---|---|
| `Test Result/2nd Test/KS-10xx 2nd Consolidated report.md` ×15 | ⭐ **2nd cycle, build 0.9.7** — dual-client consolidation per story. Source for NEW-27…NEW-42 and for every 2026-08-25 disposition in this file |
| `Test Result/2nd Test/_Jira comment drafts.md` | Parts A/B/C + the **Draft ID ↔ Jira key mapping** for KS-1132…KS-1146 |
| `Test Result/2nd Test/Claude Session Handoff 2026-08-25.md` | 2nd-cycle session handoff — corrections made, operational gotchas, open items |
| `Test Result/2nd Test/KS-1083 2nd Test Result.md` §10 | **2nd-cycle triage index** — use this, not the cycle-1 sheet, which indexes ~30 of ~60 findings |
| `Test Result/KS-1083 1st Test Result.md` | Cycle-1 master triage table — every finding with severity, reproducibility, disposition. **Stale for cycle 2** |
| `Test Result/KS-1083 1st Test Result.md` | NEW-nn → ticket mapping (12-row bug inventory) |
| `Test Guide/KS-1066 All Findings and Bugs Report.md` | **Frozen** cycle-1 compilation — §4 deferred set, §6 post-cycle re-verification, §7 revised recommendation with cycle-2 outcomes annotated. Superseded for current state by this file |
| `Test Result/KS-10xx {Claude,Cursor,Consolidated}.md` | Per-story raw evidence — where each NEW-nn originates. KS-1083 and KS-1084 have Cursor + Consolidated only, no Claude file |
| `Test Result/logs/` | 10 raw capture files (`KS-1072_special_chars.txt`, `KS-1073_baseline_slices_off.txt`, …). Confirmed present 2026-08-14 |
| `Test Guide/02_Aloha_MCP_Tool_Reference.md (§10)` | Full tool + parameter schema capture; §4 documented-behaviour rules R1–R11 |
| `Test Guide/01_Aloha_MCP_Test_Plan.md` | Pre-cycle design — O1–O10, fixtures, severity rubric. **Contains no NEW-nn** |
| `Test Guide/01_Aloha_MCP_Test_Plan.md` | Pre-cycle ticket drafts — AM-01…AM-15. **Contains no NEW-nn** |
