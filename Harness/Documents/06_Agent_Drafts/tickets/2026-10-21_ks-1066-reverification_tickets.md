# KS-1066 — Jira drafts from the 2026-10-21 re-verification (staging `0.9.15`)

> **Source report:** `plans/2026-10-21_ks-1066-reverification_plan.md` · **Cursor evidence:** `Aloha Server/Test Result/KS-1066 Cursor Retest 0.9.15 2026-10-21.md`
> **Status:** drafts only. **Nothing has been posted, created, transitioned or linked.** Each item needs the BA's explicit instruction.
> `NEW-nn`, `GATE-1`, `NONE-1` are QA finding references, **not** Jira keys.

## Read first: open points before filing

1. **GATE-1 is reversed from earlier notes.** Raw Solovis `investor_gate_pct` for fund 500 is **`null`** (queried 06:52 UTC). `get_liquidity_parameters` returning `1.0` matches its documented default. The defect is that **`get_fee_model_defaults` reports `0.0`**. NEW-57 is drafted that way round. The report's Appendix D and the Cursor file both say "0.0 is not missing"; that wording is wrong and is corrected in the report.
2. **NEW-60 reads more naturally as a QA story** (DXD tool coverage) than a dev bug. It is drafted as a finding because you asked for bugs; the alternative is AM-19 under KS-1066.
3. **NEW-61 has no live reproduction, deliberately.** The evidence is the tool's own schema text, on both clients. Calling the tool needs written authorisation.
4. **Claude client version** was not captured this session. The metadata lines say "Claude Code desktop, native HTTP". Add the version before posting if you have it.

## Mapping

| Draft | Type | Target | Sev | Labels | Assignee | Link |
|---|---|---|---|---|---|---|
| C-1138 | Comment (A · Verification, FAIL) | KS-1138 | — | — | — | — |
| C-1092 | Comment (A · Verification, PASS) | KS-1092 | — | — | — | — |
| NEW-57 | Bug | new, parent KS-1066 | S3 | `MCP-Aloha` `S3` `retest-2026-10` | dev | Relates KS-1091, KS-1076 |
| NEW-58 | Bug | new, parent KS-1066 | S4 | `MCP-Aloha` `S4` `retest-2026-10` | dev | Relates KS-1079, KS-1077 |
| NEW-59 | Bug | new, parent KS-1066 | S3 | `MCP-Aloha` `S3` `retest-2026-10` | dev | Relates KS-1147, KS-1148 |
| NEW-60 | Bug | new, parent KS-1066 | S3 | `MCP-Aloha` `S3` `retest-2026-10` `catalog-quality` | dev | Relates KS-1071 |
| NEW-61 | Bug | new, parent KS-1066 | **S2** | `MCP-Aloha` `S2` `retest-2026-10` `security` | dev | Relates KS-1093; blocks NEW-60 coverage of the export tool |
| REG | Register patch | `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md` | — | — | BA applies | — |

---

## C-1138 — comment on KS-1138

```markdown
**FAIL on the truncation-flag limb — recommend back to In Progress.** Phrase representation still passes · build `0.9.15` (staging `mcp.conceptia.com`) · Claude Code desktop, native HTTP, 04:05–04:06 UTC · Cursor 3.26.13, native HTTP, 04:22–04:24 UTC · 2026-10-21

​```json
{"names":["S&P 500","MSCI World"],"match_mode":"any","limit":4}
​```
→ `row_count: 4` (2 per phrase), **`truncated: false`**

Same call with `"limit":40` → `row_count: 30`, `truncated: false`. So 26 matches were cut and the flag stayed false. The single-phrase case flags correctly (`"S&P 500"`, `limit 2` → `truncated: true`). Identical on both clients. This ticket's Expected asks for *"a truncation flag whenever rows are dropped"*, and the tool's description promises the same.

⚠️ Not observed: production. The 09-29 PASS checked representation only.
```

*(≈ 110 words.)*

## C-1092 — comment on KS-1092

```markdown
**PASS — the flag is honest; the 2026-09-28 FAIL was the byte cap firing.** Recommend Ready for UAT · build `0.9.15` (staging `mcp.conceptia.com`) · Claude Code desktop, native HTTP, 04:04 UTC · Cursor 3.26.13, native HTTP, 04:22–04:24 UTC · 2026-10-21

​```json
{"db_name":"solovis","table_name":"fund_manager"}
​```
→ `row_count: 45`, `truncated: true`, `byte_limit: 120000`, rows ≈ 119 KB

`fund_beta` (unfiltered) → `row_count: 724`, `truncated: true`, rows ≈ 119.6 KB. `filter_cond "fund_id = '52'"` → `row_count: 1`, `truncated: false`. Identical row counts on both clients. Both `true` results stop one row short of 120,000 bytes, which is the KS-1093 cap.

⚠️ Not observed: the 1000-row branch. The byte cap fires first on every table tried. The response does not say which cap fired.
```

*(≈ 105 words.)*

---

## NEW-57 — Bug

**Summary:** `[MCP-Aloha] Bug: get_fee_model_defaults reports a null Solovis investor gate as 0.0`

```markdown
### Finding

**S3 Medium (misleading data)** · Found in the [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) re-verification on build `0.9.15` · Canonical id: **NEW-57** (formerly the unfiled `GATE-1`)

`NEW-57` is an internal QA finding reference, not a Jira key.

### Severity rationale

For fund 500, Solovis holds no investor gate (`null`). `get_fee_model_defaults` returns `investor_gate_pct: 0.0`. A 0% gate means **nothing can be redeemed**, which is the opposite of "no gate recorded". `get_liquidity_parameters` reports `gate: 1.0` for the same fund, following its documented default for a missing value. So two tools present two different numbers, and the one presented as Solovis data is invented.

### Reproduction (2026-10-21, staging `https://mcp.conceptia.com/aloha/mcp`)

​```json
query_fund_manager {"fields":["fund_id","investor_gate_pct"],"fund_ids":["500"]}
​```
→ 06:52:32Z · `investor_gate_pct: null`

​```json
get_fee_model_defaults {"fund_id":"500"}
​```
→ 04:05:42Z · `fee_parameters.investor_gate_pct: 0.0`

​```json
get_liquidity_parameters {"fund_id":"500"}
​```
→ 04:06:30Z · `liquidity_parameters.gate: 1.0` (documented: *"gate defaults to 1.0 when missing from Solovis"*)

### Actual

`get_fee_model_defaults` converts a missing Solovis value to `0.0`.

### Expected

A missing value is returned as `null`, or as the documented default with a flag saying it is a default. It is never returned as a Solovis value.

### Acceptance

- [ ] `get_fee_model_defaults {"fund_id":"500"}` returns `investor_gate_pct: null` while Solovis holds `null`
- [ ] Funds with a real Solovis gate return it unchanged
- [ ] The same null-handling is checked for the other numeric fee fields in the same payload

### Related

[KS-1091](https://gendvn.atlassian.net/browse/KS-1091) (fee defaults) · [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) (story where it was first seen, as `GATE-1`)

### Client / build

Claude Code desktop, native HTTP + Cursor 3.26.13, native HTTP (values `1.0` vs `0.0` identical on both) · build `0.9.15` · observed 2026-10-21 04:05–06:52Z. The raw `null` was queried on Claude only.
```

## NEW-58 — Bug

**Summary:** `[MCP-Aloha] Bug: rating tools print Python None as literal text in user-facing messages`

```markdown
### Finding

**S4 Low (error quality)** · Found in [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) / [KS-1079](https://gendvn.atlassian.net/browse/KS-1079), re-confirmed on build `0.9.15` · Canonical id: **NEW-58** (formerly the unfiled `NONE-1`)

`NEW-58` is an internal QA finding reference, not a Jira key.

### Severity rationale

Omitted optional parameters appear as the string `'None'` in not-found messages. An agent reads `user='None'` as a user literally named "None", and the message leaks Python internals. It is cosmetic for a human reader, but misleading when [KS-1094](https://gendvn.atlassian.net/browse/KS-1094)'s identity limb is being diagnosed, because `user='None'` is exactly what that bug looks like.

### Reproduction (2026-10-21, staging `https://mcp.conceptia.com/aloha/mcp`)

​```json
get_rating_summary {"id":"99999999"}
​```
→ 04:06Z · `"No rating summary found for id='99999999' type='None' source='None'"`

​```json
get_rating_details {"id":"99999999"}
​```
→ 04:06Z · `"No rating detail found for id='99999999' type='None' user='None' source='None'"`

### Actual

Omitted parameters render as `'None'`.

### Expected

Omitted parameters are left out of the message, or rendered as `(not set)`.

### Acceptance

- [ ] Neither call above contains the text `'None'`
- [ ] `rating_summary` / `rating_detail` aliases behave the same

### Related

[KS-1079](https://gendvn.atlassian.net/browse/KS-1079) (error quality) · [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) (identity limb on `get_rating_details`)

### Client / build

Claude Code desktop, native HTTP + Cursor 3.26.13, native HTTP (identical strings) · build `0.9.15` · observed 2026-10-21 04:06Z (Claude), 04:22–04:24Z (Cursor)
```

## NEW-59 — Bug

**Summary:** `[MCP-Aloha] Bug: fund_analyzer fee_model slice reports success but computes nothing`

```markdown
### Finding

**S3 Medium (silent non-result)** · First noted re-testing [KS-1135](https://gendvn.atlassian.net/browse/KS-1135) on `0.9.13`, re-confirmed on build `0.9.15` · Canonical id: **NEW-59**

`NEW-59` is an internal QA finding reference, not a Jira key.

### Severity rationale

With `include_fee_model: true` (the default), the slice returns `status: "success"` and `result: null`, with a note that the calculation is not implemented. `analysis_summary` counts it as a successful component, giving `success_rate: 100.0`. An agent sees a fully successful analysis that silently contains no fee result.

### Reproduction (2026-10-21, staging `https://mcp.conceptia.com/aloha/mcp`)

​```json
fund_analyzer {"fund_id":"500","start_date":"2026-06-01","end_date":"2026-07-31","include_liquidity_cost":false,"include_ir_model":false,"include_fee_model":true,"include_crbm_details":false,"include_crbm_returns":false,"include_drawdown_analysis":false,"include_fund_returns":false,"fee_model_periods":2}
​```
→ 04:06:12Z · `components.fee_model.status: "success"`, `data.result: null`, `data.note: "FeeModel.calculate_fees is not implemented; use the fee_model MCP tool with these parameters."` · `analysis_summary`: `successful_components 2`, `failed_components 0`, `success_rate 100.0`

### Actual

A component that computes nothing is reported and counted as a success.

### Expected

Either the slice computes fees (the standalone `fee_model` tool already does), or it returns `status: "omitted"` / `"not_implemented"` and is excluded from the success count, and the `include_fee_model` description says so.

### Acceptance

- [ ] The call above returns a fee result, **or** a non-success status that is not counted in `successful_components`
- [ ] The `include_fee_model` description matches the behaviour

### Related

[KS-1147](https://gendvn.atlassian.net/browse/KS-1147) (fee slice `.dt` error, fixed) · [KS-1148](https://gendvn.atlassian.net/browse/KS-1148) (component counting)

### Client / build

Claude Code desktop, native HTTP + Cursor 3.26.13, native HTTP (identical) · build `0.9.15` · observed 2026-10-21 04:06Z (Claude), 04:22–04:24Z (Cursor)
```

## NEW-60 — Bug

**Summary:** `[MCP-Aloha] Bug: three DXD tools added to the catalogue without notice or QA coverage (34 → 37)`

```markdown
### Finding

**S3 Medium (catalogue quality / test validity)** · Found in the [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) AC5 dual-client diff on build `0.9.15` · Canonical id: **NEW-60**

`NEW-60` is an internal QA finding reference, not a Jira key.

### Severity rationale

The last QA capture (`0.9.11`, 2026-09-29) recorded 34 tools. Build `0.9.15` serves **37**: `dxd_model`, `dxd_model_export` and `search_dxd_managers` are new. No ticket, release note or comment in this epic announced them, and none has been tested. The same thing happened at `0.9.7` (34 → 35, `get_cambridge_benchmarks`). That tool later produced five bugs (KS-1136, 1137, 1139, 1182, 1189).

### Reproduction (2026-10-21, staging `https://mcp.conceptia.com/aloha/mcp`)

`tools/list` on both clients → **37 tools, identical names**. Compared with the `0.9.11` surface, the additions are `dxd_model`, `dxd_model_export` and `search_dxd_managers`.

### Actual

Tools ship to the endpoint under test with no change notice.

### Expected

Each catalogue change is announced on KS-1066 (tool names, read/write nature, owner) before or when it is deployed.

### Acceptance

- [ ] Dev comments on KS-1066 listing the three tools, their purpose, and whether each writes anything
- [ ] QA coverage for the two read-only DXD tools is raised as a story under KS-1066
- [ ] Future catalogue changes carry the same notice

### Related

[KS-1071](https://gendvn.atlassian.net/browse/KS-1071) (inventory) · NEW-61 (`dxd_model_export` writes files)

### Client / build

Claude Code desktop, native HTTP (~04:00Z) + Cursor 3.26.13, native HTTP (04:22Z) · build `0.9.15` · 2026-10-21
```

## NEW-61 — Bug

**Summary:** `[MCP-Aloha] Bug: dxd_model_export writes uncapped files on the server and returns the server path`

```markdown
### Finding

**S2 High (security · write-capable tool)** · Found in the [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) catalogue diff on build `0.9.15` · Canonical id: **NEW-61**

`NEW-61` is an internal QA finding reference, not a Jira key.

### Severity rationale

This is the first tool on the server that **writes**. Every caller can create files on the server's disk, with no byte cap, and receive the filesystem path back. The KS-1066 QA cycle is authorised for **read-only** testing on the basis that *"a schema audit of all 34 found no write-capable tool"*. That basis no longer holds. The tool also advertises a separate HTTP route, `POST /tools/dxd_model/export`, whose authentication has not been assessed.

### Reproduction (2026-10-21, staging `https://mcp.conceptia.com/aloha/mcp`)

**Not executed: no write authorisation.** Evidence is the tool's own `tools/list` description, verbatim, identical on both clients:

> "Export the full DXD deal-level table (no MCP byte cap) as a CSV or JSON file. … Writes under DXD_EXPORT_DIR if set, else <repo>/exports (not process cwd), else system temp. Returns export_path, deal_count, filename, truncated=false. … HTTP: POST /tools/dxd_model/export for a file download."

### Actual

The tool writes server-side files of unbounded size and returns `export_path`.

### Expected

No MCP tool writes to the server filesystem. Large results are paginated or streamed back to the caller within a cap, and no server path is returned. Any download route requires the same authentication as `/aloha/mcp`.

### Acceptance

- [ ] Dev states in writing whether the tool writes files today, where, and whether files are ever cleaned up
- [ ] The tool no longer writes server-side files, **or** the owner records an accepted-risk ruling on KS-1066
- [ ] Responses contain no server filesystem path
- [ ] `POST /tools/dxd_model/export` rejects an unauthenticated request with `401`

### Related

[KS-1093](https://gendvn.atlassian.net/browse/KS-1093) (byte cap) · NEW-60 (catalogue drift) · [KS-1066](https://gendvn.atlassian.net/browse/KS-1066) read-only authorisation

### Client / build

Claude Code desktop, native HTTP (~04:00Z) + Cursor 3.26.13, native HTTP (04:22Z) · build `0.9.15` · 2026-10-21 · **tool not called**
```

---

## REG — patch for `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md`

The BA applies this; agents do not write to `Aloha Server/`. Replace `KS-TBD` with the real keys after filing.

**1. Add under line 9 (header block):**

```markdown
> **Update 2026-10-21 (2)** — full re-verification of all 63 KS-1066 children on staging `0.9.15`, two clients (Claude Code desktop native HTTP + Cursor 3.26.13 native HTTP, identical values). 38 of 44 bugs hold. **KS-1138 fails its truncation-flag limb** (reopen). **KS-1094 partial**: `get_rating_details` ignores forwarded identity. **KS-1092 PASS**: the 09-28 FAIL was the 120 KB byte cap. KS-1095, KS-1205 still fail (two-client); KS-1210 still fails. Catalogue **34 → 37** (3 DXD tools). NEW-19 not reproducible. NEW-57…NEW-61 issued. Reports: `Harness/Documents/06_Agent_Drafts/plans/2026-10-21_ks-1066-reverification_plan.md`, `Test Result/KS-1066 Cursor Retest 0.9.15 2026-10-21.md`.
```

**2. Line 10:** `**Next free finding ID:** **NEW-62**`

**3. §2 row NEW-19, Status column:** `**Closed — not reproducible** on 0.9.15 (Cursor, 2026-10-21: ≈15–19 s, no timeout)`

**4. §2 rows NEW-21, NEW-23, NEW-25, Status column:** append `· re-confirmed two-client on 0.9.15, 2026-10-21; awaiting PO ruling`. Add to NEW-21: `arithmetic proof: compounded = 7.859931%, annualized = 16.337647%`. Add to NEW-25: `also matches manager name`.

**5. §2 row NEW-24, Status column:** append `· 0.9.15: get_data and query_fund_manager flags honest; only search_crbm_index multi-phrase remains (KS-1138)`

**6. "Known but deliberately unfiled" table:** delete the `GATE-1` row; add a line under the table: `GATE-1 → NEW-57, NONE-1 → NEW-58 (filed 2026-10-21).`

**7. Append after the NEW-56 row:**

```markdown
### Re-verification, staging `0.9.15` — NEW-57 … NEW-61 (issued 2026-10-21)

Two-client: Claude Code desktop native HTTP + Cursor 3.26.13 native HTTP, identical values.

| ID | Finding | Tool(s) | Source | Sev | Ticket | Status |
|---|---|---|:--:|:--:|---|---|
| **NEW-57** | (was `GATE-1`) Solovis `investor_gate_pct` is `null` for fund 500; `get_fee_model_defaults` returns `0.0`. `get_liquidity_parameters` returns its documented `1.0` default | `get_fee_model_defaults` | KS-1076 | S3 | KS-TBD | **Filed** 2026-10-21 |
| **NEW-58** | (was `NONE-1`) omitted params rendered as `'None'` in not-found messages | `get_rating_summary`, `get_rating_details` | KS-1077/1079 | S4 | KS-TBD | **Filed** 2026-10-21 |
| **NEW-59** | `fund_analyzer` `fee_model` slice returns `success`, `result: null`, *"FeeModel.calculate_fees is not implemented"*; counted as successful | `fund_analyzer` | KS-1135 re-test | S3 | KS-TBD | **Filed** 2026-10-21 |
| **NEW-60** | Catalogue drift 34 → 37 with no notice: `dxd_model`, `dxd_model_export`, `search_dxd_managers`; no QA coverage | catalog-wide | KS-1071 AC5 | S3 | KS-TBD | **Filed** 2026-10-21 |
| **NEW-61** | `dxd_model_export` writes uncapped server-side files, returns `export_path`; separate `POST /tools/dxd_model/export` route. First write-capable tool; **not called** | `dxd_model_export` | KS-1071 AC5 | **S2** | KS-TBD | **Filed** 2026-10-21 — security |
```

**8. Totals line:** `NEW-1 … NEW-61, **61 IDs issued** across 60 rows — NEW-12/NEW-13 share one. **45 Filed · 8 Deferred · 6 Draft · 2 Closed.** **Next free finding ID: NEW-62.**`
*(Was 40 · 9 · 6 · 1 for 56 IDs. Changes: +5 Filed, NEW-19 Deferred → Closed.)*
