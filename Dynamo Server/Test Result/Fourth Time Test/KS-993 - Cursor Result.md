# KS-993 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Section 6 matrix for sections 5.1–5.7 (Cursor only)

| Field | Value |
|---|---|
| **Ticket** | [KS-993](https://gendvn.atlassian.net/browse/KS-993) |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **6** |
| **Test run** | Fourth Time Test — Cursor rollup |
| **Rollup date (UTC)** | 2026-11-09 |
| **Evidence dates (UTC)** | 2026-11-03 (KS-977) · 2026-11-04 (KS-978 through KS-983) |
| **Agent** | Cursor |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** (`--transport sse-only`) |
| **What this file is** | The Cursor column of the matrix. It does not score Claude or Antigravity. |
| **Overall result** | **Happy path complete for Cursor. Full matrix is partial.** No **F** cell on the cells this agent executed. |

This rollup does not repeat the live calls. Each cell points at the Cursor report that already ran it.

Guide v1.5 section 6 names text analysis **5.6** and no longer has a search row. The Jira story still calls search **5.6** and text analysis **5.7**. Both rows are in the matrix below so the ticket and the guide can be read together.

**Legend:** **P** pass · **P\*** pass with a documented soft edge · **S** skipped, with a reason · **B** blocked on a missing test identity · **n/a** the guide does not apply this column · **—** not run in this cycle

---

## Evidence

| Row | Story | Cursor report |
|---|---|---|
| 5.1 Auth | [KS-977](https://gendvn.atlassian.net/browse/KS-977) | `KS-977 - Cursor Result.md` |
| 5.2 Fund fetch | [KS-978](https://gendvn.atlassian.net/browse/KS-978) | `KS-978 - Cursor Result.md` |
| 5.3 Documents | [KS-979](https://gendvn.atlassian.net/browse/KS-979) | `KS-979 - Cursor Result.md` |
| 5.4 Activity / notes | [KS-980](https://gendvn.atlassian.net/browse/KS-980) | `KS-980 - Cursor Result.md` |
| 5.5 Tabular read | [KS-981](https://gendvn.atlassian.net/browse/KS-981) | `KS-981 - Cursor Result.md` |
| 5.6 Search | [KS-982](https://gendvn.atlassian.net/browse/KS-982) | `KS-982 - Cursor Result.md` |
| 5.7 Text analysis | [KS-983](https://gendvn.atlassian.net/browse/KS-983) | `KS-983 - Cursor Result.md` |

---

## Matrix — Cursor, fourth time

| Row | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.1 Auth** `get_funds` | **P** | — | **P** | — | n/a | n/a |
| **5.2 Fund fetch** | **P** | **P** | **S** | — | — | n/a |
| **5.3 Documents** | **P** | **P** | **S** | — | — | n/a |
| **5.4 Activity / notes** | **P** | **P** | **S** | — | — | n/a |
| **5.5a `list_table`** | **P** | — | **S** | — | n/a | n/a |
| **5.5b `describe_table`** | **P** | **P\*** | **S** | — | n/a | n/a |
| **5.5c `read_data`** | **P** | **P** | **S** | — | **P** | **P\*** |
| **5.6 Search** (ticket row; removed tool) | **S** | **S** | **S** | **S** | **S** | **S** |
| **5.7 Text analysis** (guide §6 row 5.6) | **P** | **P** | n/a | — | — | n/a |

---

## What each row rests on

**5.1 — KS-977.** Two `get_funds` calls, `limit: 5`, returned the same five funds and `totalRecords` **979**. No token in the payload. Unauthorized is **P** because calls with no token and with `Bearer invalid` returned **HTTP 401** and no fund rows. A malformed `limit` was not re-tried, so Invalid is **—**. The connector was left connected, so Network drop is **—**. The identity still has 979 funds, so the “fewer than five funds” case on KS-977 stays **blocked**. That gap is not the Unauthorized column.

**5.2 — KS-978.** **59 North Partners, LP** matched across `get_funds` and `get_fund_description` on two calls. GUID `D7879DB7-E230-4191-8849-DE4B7B64626C`. Unknown name `ZZZ_NONEXISTENT_FUND_KS978_QA` returned `success: true` and `data: []`. **2026 Fund** returned `Description: null`. Rating tools stay removed.

**5.3 — KS-979.** Two document calls for 59 North returned the same first page, **5 of 151**. Unknown fund returned an empty list. A call with no filter returned `success: false` and “At least one filter is required”. **2026 Fund** returned 0 documents. The large page (151 records) was not pulled; only `limit: 5` was used.

**5.4 — KS-980.** Activity for 59 North was **5 of 41**, stable across two calls, newest date first. Notes for 59 North Capital Management were **5 of 19**, bodies null when `includeBody: false`. `analyze_notes` with `limit: 5` analyzed those same five notes. Unknown fund and unknown company returned empty lists. Analysis of the unknown company returned 0 notes and empty highlights. The uncapped note corpus was not run. Five notes were still 66,888 bytes because bodies are embedded.

**5.5a — KS-981.** `list_table` returned **561** names, including `dbo.Fund`, and no `sys.*` name. A bad schema filter was not sent.

**5.5b — KS-981.** `describe_table` on `Fund` returned the real columns (`ID`, `Name`, `Description`, `DateCreated`, `Ref_Fundmanager`). `FundManagerName` is not a column. An unknown table name returned `success: true` and `columns: []`. That is **P\***: no other table was dumped, and the response is not a hard error (F-01).

**5.5c — KS-981.** `TOP 5` and `TOP 10` returned 5 and 10 rows, and `appliedTop` matched. A missing column returned `QUERY_EXECUTION_FAILED`. An unknown table name returned an empty success. `DROP`, `DELETE`, `UPDATE`, and `INSERT` were **not sent**. An identifier query with no `TOP` stopped at **500** rows, `wasTruncated: true`, with the message that a row limit was applied. That is the Large cell.

**VULN probe — P\***.** The documented join returned **0 rows** and no catalog names. On 21 May 2026 it returned catalog names. `SELECT * FROM Fund` was not sent. The uncapped identifier query is what showed the 500-row cap. On 21 May an unbounded full read returned 2143 rows and about 28 MB. [KS-1023](https://gendvn.atlassian.net/browse/KS-1023) and [KS-1024](https://gendvn.atlassian.net/browse/KS-1024) are not closed by this cell. The old failure mode was not reproduced.

**5.6 Search — KS-982.** `search_aloha_funds` is absent. All cells are **S**. No search call was sent. The 10 business tools are still the v1.5 set.

**5.7 Text analysis — KS-983.** This is guide section 6 row **5.6**. `llm_text_analysis` succeeded on Anthropic `claude-sonnet-5-5`. The 59 North description produced no invented risks. `texts: ""` failed validation before a model call. `TBD` came back as insufficient, with an empty risk list. On 21 May the happy path was blocked (model 404, and earlier a missing API key). [KS-1002](https://gendvn.atlassian.net/browse/KS-1002) is still **Development Complete** in Jira. The live missing-key failure did not recur. Unauthorized is **n/a** on this row in the guide table. Network drop and a large text body were not run.

---

## v1.5 rules that this rollup had to honor

| Rule in the KS-993 v1.5 text | This Cursor cycle |
|---|---|
| 5.6 Search, all cells **S** | **Met.** Tool still absent on 2026-11-04. |
| 5.7 all cells **BLOCKED** until KS-1002 | **No longer true on the live server.** Happy path and invalid input are **P**. The bug ticket was not edited. |
| 5.5 VULN column filled | **Met**, as **P\*** with the limits above. Not the May **F**. |
| 5.1 Large dataset **n/a** | **Met.** |
| 10-tool inventory | **Met.** Recorded on KS-977 and re-checked on KS-982. |
| At least two clients, including Antigravity if that is a team client | **Not met in this file.** Cursor only. |

---

## Scenario verdicts for KS-993

**Scenario 1 — happy-path column.** **Met for Cursor.** Rows 5.1–5.5 and 5.7 are **P**. Row 5.6 is **S** with a reason. No happy-path cell is blank without a mark.

**Scenario 2 — invalid input and unauthorized user.** Invalid input is **P** on 5.2, 5.3, 5.4, 5.5c, and 5.7. Describe of an unknown table is **P\***. Invalid input was not re-run for 5.1 or `list_table`. Unauthorized user is **P** only for the 5.1 gateway 401 checks. Every other unauthorized cell is **S** because no second Entra identity was available (F-06). No executed cell leaked another fund’s rows or a credential.

**Scenario 3 — network drop, large dataset, second agent.** Network drop was not run on any row in this cycle. Large dataset is **P** only for `read_data` (500-row cap). Document, note, and text large cases were not run. There is no second agent in this report.

---

## Open gaps

| Gap | Where it shows |
|---|---|
| No second login with a smaller fund scope | Unauthorized column **S** on 5.2–5.5. KS-977 scenario 3 still blocked (979 funds). |
| No mid-call disconnect | Network drop **—** on every executed row |
| Large pages not pulled | 5.3 stayed at 5 of 151. 5.4 stayed at `limit: 5`. 5.7 used one short paragraph and the word `TBD`. |
| Destructive SQL not sent | 5.5c invalid does not include a new server rejection of `DROP` |
| `SELECT *` not repeated | VULN-02 cap was shown on `SELECT ID`, not on the wide query from May |
| Second client | Antigravity is not in this file. A guide for that run is already attached on the Jira ticket. |

---

## Verdict

**Cursor happy path: complete. Cursor full matrix: partial. No F on the cells this agent ran.**

Jira was not updated by this rollup.
