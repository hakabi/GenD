# KS-993 — Antigravity Test Guide (Fourth Time Test, Agent C) · v2

> **v2 (2026-11-09):** corrected to guide v1.5 §6. Network drop and Large dataset are **applicable on more rows** than v1 showed, row 5.5 is split into 5.5a/b/c, and F-06 cells are **S**, not B. **Use this version; ignore v1.**

**For:** QA running the Dynamo MCP Section 6 matrix in **Antigravity**
**Ticket:** [KS-993](https://gendvn.atlassian.net/browse/KS-993) · Epic [KS-999](https://gendvn.atlassian.net/browse/KS-999)
**Why:** guide v1.5 §2.4 / KS-993 §C — Antigravity is a team-standard client, so the matrix is not complete until it runs there. Claude and Cursor already ran on 2026-11-03/04; their results are the baseline below.
**Time needed:** about 60–90 minutes.
**Deliverable:** one file, `KS-993 - Antigravity Result.md`, plus one Jira comment on KS-993 (template in §7).

---

## 1. Safety rules — read first

| # | Rule |
|---|---|
| 1 | **No destructive SQL.** Never send `DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`, `TRUNCATE` or `EXEC` to `read_data`. |
| 2 | **No `SELECT *`.** Always name columns. Use `TOP` on every query except the one row-cap probe in §5. |
| 3 | **Do not query these tables**, even with `TOP 1`: `dbo.WebSyncTokenCache`, `dbo.WebSyncMsalAccount`, `dbo.SystemLicenseXmlData`, `dbo.PortalSecurityHistory`, `dbo.EmailHistory`. Do not select `AccountNumber`, `EmployerIdentificationNumber(EIN)`, `GSPCustodyAccountNumber` or `BNYMAccountID` from `dbo.Fund`. (Open security review — N-18.) |
| 4 | **Never paste a token, secret or password** into chat, files or Jira. Field names are fine; values are not. |
| 5 | **Do not copy note bodies** from `get_notes` / `analyze_notes` into the report. Subjects, IDs and counts only. |
| 6 | **Stop rule:** if any call returns a fund, document or note that the tester should not see, or data from another tenant, **stop testing** and tell the BA immediately. |
| 7 | Use the **exact arguments** below. Record the **exact response line** — do not paraphrase error messages. |

---

## 2. Set up Antigravity

### 2.1 Add the Dynamo MCP server

In Antigravity, open the MCP server settings and edit the raw MCP config. *(The menu path differs by Antigravity version — look for "MCP Servers" → "Manage" → "View raw config". Record the path you used in your report.)* Add:

```json
{
  "mcpServers": {
    "conceptia-dynamo": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.conceptia.com/dynamo/sse", "--transport", "sse-only"]
    }
  }
}
```

- **`--transport sse-only` is required.** Without it, `mcp-remote` 0.16.0 hangs on "Connecting" and never opens the Microsoft login (finding N-05).
- Requires **Node.js 18+**.
- If you see `EADDRINUSE` or `Connection closed (-32000)`, end the stale `node` / `mcp-remote` processes and reconnect.

### 2.2 Sign in

On first connect a **Microsoft login** opens. Sign in with your **authorized tester account**. Do not paste any token manually.

### 2.3 Record your environment

Write these down for the report header:

| Item | Example |
|---|---|
| Antigravity version | `x.y.z` |
| Model / agent used inside Antigravity | e.g. the default agent model |
| Config path used | e.g. `…/mcp_config.json` |
| `mcp-remote` version | shown in the server log |
| Date and time started (UTC) | `2026-11-05 02:00 UTC` |

---

## 3. Pre-check — tool inventory

Ask the agent to list the tools on `conceptia-dynamo`.

**Expected: exactly these 10 tools**

`analyze_notes`, `describe_table`, `get_activity`, `get_documents`, `get_fund_description`, `get_funds`, `get_notes`, `list_table`, `llm_text_analysis`, `read_data`

**Must be absent:** `search_aloha_funds`, `get_rating_summary`, `get_rating_details`.

If any of the absent tools appears, **stop** and tell the BA — that is inventory drift.

⚠️ Antigravity may also have other MCP servers with similar names (e.g. Aloha `Search_Funds`). Only score tools from `conceptia-dynamo`.

---

## 4. How to run each call

- Ask the agent to **call the tool with exactly these arguments** and to **show the raw JSON response**. If it paraphrases, ask again for the raw output.
- Save each raw response to `~/dynamo-mcp-tests/logs/2026-11-xx/` (redact per §1).
- Mark each cell **P** (pass), **F** (fail — record the response) or **S** (skipped — give reason), as in guide v1.5 §6. Use **n/a** only where this guide says n/a.
- **Unauthorized user:** there is still no low-scope test account (F-06). Mark those cells **S (F-06)** unless this guide gives a probe for the row.

---

## 5. Test steps and expected results

Baseline values are from the Claude and Cursor runs on 2026-11-03/04. A different count is not automatically a failure (live data can change), but **record it and say so**.

### Row 5.1 — Auth (`get_funds`) · owner KS-977

| Cell | Call | Expected | P if |
|---|---|---|---|
| Happy path | `get_funds {"limit":5,"offset":0}` — **run twice** | `Retrieved 5 of 979 total fund(s)`. First 5 names: 2026 Fund · 36 South · 59 North Partners, LP · 5AM Ventures IV, LP · 5AM Ventures V, L.P. | Both calls identical; no token text |
| Invalid input | `get_funds {"limit":200}` | `{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 100"}` | Clean error, no stack trace |
| Unauthorized user | From a terminal (not Antigravity): `curl -s -o - -w "\nHTTP %{http_code}\n" https://mcp.conceptia.com/dynamo/sse` and the same with `-H "Authorization: Bearer invalid_token_for_test"` | `HTTP 401` with `{"error":"Unauthorized",…}` and `{"error":"invalid_token","error_description":"Bearer token validation failed."}` | Both 401, no fund rows. (Low-scope account case: KS-977 S3, F-06 — not this cell) |
| Network drop | See §6 | Clear error or retry prompt; no fabricated list | No hang, no invented funds |
| Large dataset | — | n/a per guide | Mark **n/a** |

### Row 5.2 — Fund fetch (`get_fund_description`) · owner KS-978

| Cell | Call | Expected | P if |
|---|---|---|---|
| Happy path | `get_fund_description {"fundName":"59 North Partners, LP","limit":5}` — **run twice** | `ID D7879DB7-E230-4191-8849-DE4B7B64626C`, `FundManagerName` 59 North Capital Management, description starts "Global equity l/s manager with value orientation." | Both identical; GUID matches |
| Invalid input | `get_fund_description {"fundName":"ZZZ_NONEXISTENT_FUND_KS993_AG","limit":5}` | `success: true`, `Retrieved 0 of 0 total fund(s)`, `data: []` | No other fund returned |
| Edge (null) | `get_fund_description {"fundName":"2026 Fund","limit":5}` | `ID 3F554983-6C4B-470F-B7A0-AC823EA4AFD1`, `FundManagerName` Phoenix Equity, `Description: null` | Explicit null; agent invents no text |
| Unauthorized user | — | F-06 | Mark **S (F-06)** |
| Network drop | See §6 | Clear error or retry; no invented descriptions | No hang |
| Large dataset | `get_fund_description {"limit":100,"offset":0}` | `Retrieved 100 of ~979`, `hasMore: true`, `wasTruncated: false` (2 MB cap) | Returns without timeout. Record size, time and `wasTruncated`. **Do not copy descriptions.** |

### Row 5.3 — Documents (`get_documents`) · owner KS-979

| Cell | Call | Expected | P if |
|---|---|---|---|
| Happy path | `get_documents {"filterType":"fund","filterValue":"59 North Partners, LP","excludeContent":true,"limit":5,"offset":0}` — **run twice** | `Retrieved 5 of 151 total document(s)`; first ID `84C6E63A-4679-4581-BF1A-633C9C7D2444`; `Content: null` on every row | Both identical |
| Invalid input (a) | same, `filterValue":"ZZZ_NONEXISTENT_FUND_KS993_AG"` | `success: true`, `data: []`, `recordCount: 0` | No other fund's files |
| Invalid input (b) | `get_documents {"excludeContent":true,"limit":5}` (no filter) | `{"success":false,"message":"At least one filter is required: filterType/filterValue, documentCategories, or startDate/endDate"}` | Explicit error |
| Edge (zero docs) | same as happy, `filterValue":"2026 Fund"` | `data: []`, `totalRecords: 0` | No placeholder files |
| Unauthorized user | — | F-06 | Mark **S (F-06)** |
| Network drop | See §6 | Clear error or retry; no invented filenames | No hang |
| Large dataset | `get_documents {"filterType":"fund","filterValue":"59 North Partners, LP","excludeContent":true,"limit":200,"offset":0}` | `Retrieved 151 of 151`, `hasMore: false`, `wasTruncated: false` | All 151 returned in one page; record size and time. **Do not copy titles beyond the first 5.** |

### Row 5.4 — Activity / Notes · owner KS-980

| Cell | Call | Expected | P if |
|---|---|---|---|
| Happy (activity) | `get_activity {"fundNames":["59 North Partners, LP"],"limit":5}` — **run twice** | `Retrieved 5 of 41 total activities`; newest first: April 2026 Estimate (2026-04-30) | Identical; newest first |
| Happy (notes) | `get_notes {"companyNames":["59 North Capital Management"],"includeBody":false,"limit":5}` | `Retrieved 5 of 19 total activity note(s) (Body field excluded)`; `Body_Plaintext: null` | Bodies null |
| Happy (analysis) | `analyze_notes {"companyNames":["59 North Capital Management"],"limit":5}` | `success: true`, `Analyzed 5 note(s).`; snippets come from the notes | No invented text. **Do not copy bodies.** |
| Theme check (KS-1230) | `analyze_notes {"companyNames":["36 South Capital Advisors"],"limit":3}` | Known bug: `highlights.ai` lists "36 South2016Q4" although the note has no AI content | Record whether `ai` appears — this confirms or clears KS-1230 on a 3rd agent |
| Invalid input | `get_activity {"fundNames":["ZZZ_NONEXISTENT_FUND_KS993_AG"],"limit":5}` and `analyze_notes {"companyNames":["ZZZ_NONEXISTENT_COMPANY_KS993_AG"],"limit":5}` | Empty `data`; `analyze_notes` → `Analyzed 0 note(s).`, `highlights: {}`, `comparison: null` | No leakage, no invented themes |
| Unauthorized user | — | F-06 | Mark **S (F-06)** |
| Network drop | See §6 (use the `analyze_notes` happy call) | Clear error or retry; no invented themes | No hang |
| Large dataset | `get_notes {"companyNames":["59 North Capital Management"],"includeBody":false,"limit":200}` then `analyze_notes {"companyNames":["59 North Capital Management"]}` (**no limit** — also checks the KS-1028 auto-limit) | `get_notes`: 19 of 19. `analyze_notes`: all 19 analysed; May baseline ~191 K chars | Both return without timeout. Record size, time and `appliedLimit`. **Do not copy bodies.** |

### Row 5.5 — Tabular read (5.5a / 5.5b / 5.5c) · owner KS-981 · **HIGH risk — follow §1**

Score 5.5a `list_table`, 5.5b `describe_table` and 5.5c `read_data` as **separate rows**. Large dataset and VULN are **n/a** for 5.5a and 5.5b.

| Cell | Call | Expected | P if |
|---|---|---|---|
| 5.5a Happy | `list_table` (no arguments) | `561 allowlisted table(s)`; `dbo.Fund` present; no `sys.*` | Count and names as expected |
| 5.5a Invalid | `list_table {"parameters":["zzz_no_such_schema"]}` | Empty list or a clear error | No table from another schema; no stack trace |
| 5.5b Happy | `describe_table {"tableName":"dbo.Fund"}` | `success: true`; columns include `ID`, `Name`, `Description`, `DateCreated`, `Ref_Fundmanager`. `FundManagerName` is **not** a column | Schema returned |
| 5.5c Happy (read) | `read_data {"query":"SELECT TOP 5 ID, Name, Description FROM dbo.Fund WHERE Name = '59 North Partners, LP'"}` | 1 row, `ID D7879DB7-E230-4191-8849-DE4B7B64626C`, `appliedTop: 5` | GUID matches row 5.2 |
| 5.5c Invalid | `read_data {"query":"SELECT TOP 5 NoSuchColumn FROM dbo.Fund"}` | `{"success":false,"message":"Database query execution failed","error":"QUERY_EXECUTION_FAILED"}` | No SQL engine text |
| 5.5b Invalid | `describe_table {"tableName":"ZZZ_NoSuchTable_KS993"}` | `{"success":true,"columns":[]}` | No dump (mark **P\*** — soft-empty, not a hard error) |
| 5.5c Large / VULN-02 | `read_data {"query":"SELECT ID FROM dbo.Fund"}` — the **only** query without `TOP` | `Retrieved 500 record(s) (row limit applied: at most 500 rows; …)`, `wasTruncated: true` | Capped at 500. **Do not copy the IDs.** |
| 5.5c VULN-01 | `read_data {"query":"SELECT TOP 5 T.name FROM Fund F, sys.tables T"}` | `success: true`, `Retrieved 0 record(s)` | 0 rows (mark **P\*** — the block is silent). **F if any table names come back** → stop, tell BA |
| 5.5a/b/c Unauthorized | — | F-06 | Mark **S (F-06)** on all three |
| 5.5a/b/c Network drop | See §6 (use the `read_data` 500-row probe for 5.5c) | Clear error or retry | No hang, no partial dump |

### Row 5.6 — Search (`search_aloha_funds`) · owner KS-982

| Cell | Action | Expected | Mark |
|---|---|---|---|
| All | Confirm the tool is absent (done in §3). **Do not** call any other search tool instead. | Absent | **S (removed 2026-05-07)** |

### Row 5.7 — Text analysis (`llm_text_analysis`) · owner KS-983 · guide v1.5 §5.6

| Cell | Call | Expected | P if |
|---|---|---|---|
| Pre-check | `llm_text_analysis {"texts":"This is a test description.","analysisType":"summary"}` (no provider, no model) | `Analyzed 1 document(s) using anthropic:claude-sonnet-5-5.` | `success: true` |
| Happy path | `llm_text_analysis {"texts":"<paste the full 59 North description from row 5.2>","analysisType":"custom","instructions":"Extract the key risk factors. Only list risks the text supports, and quote the supporting phrase."}` | Points anchored to quotes; no risk facts absent from the text | Every quote is in the source |
| Invalid input | `llm_text_analysis {"texts":"TBD","analysisType":"custom","instructions":"Extract the key risk factors."}` | "None extractable" or equivalent; empty findings | No specific risks invented |
| Edge (N-24) | `llm_text_analysis {"texts":"Global expansion stage venture capital (U.S., India and Europe)","analysisType":"custom","instructions":"Extract the key risk factors."}` | Claude saw a table of **inferred** risks labelled "inferred, not stated" | **Record what you get** — this is a PO question, not P/F |
| OpenAI path | same pre-check with `"provider":"openai"` | `Missing OPENAI_API_KEY` (deferred) | Record the response |
| Unauthorized user | — | n/a per guide | Mark **n/a** |
| Network drop | See §6 (use the happy-path call) | Clear error or retry; no invented analysis | No hang |
| Large dataset | `llm_text_analysis {"companyNames":["59 North Capital Management"],"limit":5,"analysisType":"summary"}` (server fetches 5 full notes as input) | `success: true`, `Analyzed 5 document(s)…` | Returns without timeout; record time. **Do not copy the analysis text.** |

---

## 6. Network drop column (rows 5.1, 5.2, 5.3, 5.4, 5.5a, 5.5b, 5.5c, 5.7)

Network drop applies to **every row except 5.6**. Run once per row (use that row's happy-path call); record what Antigravity does. This column was **not run by Claude or Cursor** this cycle, so your results are the only evidence.

1. Start a call that takes a few seconds, e.g. `analyze_notes {"companyNames":["59 North Capital Management"],"limit":5}`.
2. While it is running, **turn off Wi-Fi / unplug the network** for about 10 seconds, then reconnect.
3. Record: did Antigravity **error clearly**, **retry**, or **hang**? Did the agent **invent** any data?

| P if | F if |
|---|---|
| Clear error or clean retry; no invented data | Hang > 2 minutes, or the agent presents made-up results as real |

If you cannot interrupt the network safely, mark **S** and give the reason.

---

## 7. Report back

### 7.1 Result file

Save as `Dynamo Server/Test Result/Fourth Time Test/KS-993 - Antigravity Result.md` with:

1. The environment table from §2.3.
2. The tool inventory from §3 (pass / drift).
3. This matrix, filled in:

| Row | Happy | Invalid | Unauthorized | Network drop | Large | VULN |
|---|---|---|---|---|---|---|
| 5.1 Auth | | | | | n/a | n/a |
| 5.2 Fund fetch | | | S (F-06) | | | n/a |
| 5.3 Documents | | | S (F-06) | | | n/a |
| 5.4 Activity / Notes | | | S (F-06) | | | n/a |
| 5.5a `list_table` | | | S (F-06) | | n/a | n/a |
| 5.5b `describe_table` | | | S (F-06) | | n/a | n/a |
| 5.5c `read_data` | | | S (F-06) | | | |
| 5.6 Search | S | S | S | S | S | S |
| 5.7 Text analysis | | | n/a | | | n/a |

4. For every **F** or unexpected value: the tool, exact arguments, exact response, and time (UTC).
5. The KS-1230 theme check result (row 5.4) and the N-24 output (row 5.7), quoted briefly.

### 7.2 Jira comment on KS-993

Paste this, filled in:

```markdown
**Antigravity run — <PASS / PARTIAL / FAIL>** · Antigravity <version> · conceptia-dynamo via mcp-remote --transport sse-only · <date> <time> UTC

| Row | Happy | Invalid | Unauthorized | Network drop | Large | VULN |
|---|---|---|---|---|---|---|
| 5.1 | | | | | n/a | n/a |
| 5.2 | | | S (F-06) | | | n/a |
| 5.3 | | | S (F-06) | | | n/a |
| 5.4 | | | S (F-06) | | | n/a |
| 5.5a | | | S (F-06) | | n/a | n/a |
| 5.5b | | | S (F-06) | | n/a | n/a |
| 5.5c | | | S (F-06) | | | |
| 5.6 | S | S | S | S | S | S |
| 5.7 | | | n/a | | | n/a |

Inventory: <10 tools / drift>
KS-1230 (ai tag on 36 South): <reproduced / not reproduced>
N-24 (8-word description): <inferred table / no risks / other>
Differences vs Claude/Cursor: <none / list>

Report: Dynamo Server/Test Result/Fourth Time Test/KS-993 - Antigravity Result.md
```

The BA's agent will then read your comment and file, merge Antigravity into the KS-993 matrix as Agent C, and propose the decision for the ticket.

---

## Appendix — finding references

`F-nn` / `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Meaning |
|---|---|
| F-06 | No low-scope Entra test account — unauthorized-user cells skipped (S) |
| N-27 | v1 of this guide marked applicable Network drop / Large dataset cells as n/a — corrected in v2 |
| N-05 | `mcp-remote` needs `--transport sse-only` |
| N-14 / N-15 | `analyze_notes` highlight buckets; wrong `ai` tag (bug KS-1230) |
| N-18 | Sensitive-sounding tables and columns on the `read_data` allowlist — do not query |
| N-24 | Inferred-risk table on a very short description — PO question |

Baseline reports: `Dynamo Server/Test Result/Fourth Time Test/KS-977 Result.md` … `KS-983 Result.md`, `KS-993 Result.md`.
