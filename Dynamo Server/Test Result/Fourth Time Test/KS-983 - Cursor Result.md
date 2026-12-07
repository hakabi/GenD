# KS-983 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — Validate `llm_text_analysis` on fund description (Guide v1.5)

| Field | Value |
|---|---|
| **Ticket** | [KS-983](https://gendvn.atlassian.net/browse/KS-983) |
| **Story** | Validate risk-focused analysis of fund description text |
| **Epic** | Dynamo MCP — Functional E2E Validation (KS-999) |
| **Jira status at test time** | In Progress (unchanged by this run). Last Jira update 2026-05-21. |
| **Related bug** | [KS-1002](https://gendvn.atlassian.net/browse/KS-1002) is still **Development Complete** (updated 2026-05-05). The missing-key and model-404 failures were **not** reproduced on this call. |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` section **5.6 Text analysis**. The Jira supplement still labels this section **5.7**. |
| **Test run** | Fourth Time Test — Cursor report |
| **Test date (UTC)** | 2026-11-04 |
| **Tester / Agent** | Cursor agent (live MCP invocation) |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** |
| **Tools** | `get_fund_description` (source text); `llm_text_analysis` (analysis) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / PASS (Scenario 3)** |

---

## Summary

`llm_text_analysis` runs. The default call used **Anthropic** model **`claude-sonnet-5-5`** and returned `success: true`. On 21 May 2026 the same tool failed with Anthropic **404** for model `claude-3-5-sonnet-20240620`. Earlier runs failed with missing `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`.

The 59 North description was analyzed without inventing risk factors. Empty input is rejected before the model runs. The placeholder `TBD` is reported as insufficient, with an empty risk list.

`analyze_notes` already succeeded earlier today on KS-980, so the shared LLM path is available for both tools on this server.

---

## Requirements executed

| Requirement | Status |
|---|---|
| Tool registered; minimal call no longer blocked by KS-1002’s key/model error | **PASS** |
| Source text taken from `get_fund_description` | **PASS** |
| Scenario 1 — themes trace to the description; no facts the text does not state | **PASS** |
| Scenario 2 — empty text does not produce a risk list | **PASS** |
| Scenario 3 — `TBD` stays a limited finding | **PASS** |
| No credential material in the tool output | **PASS** |

---

## Source text

`get_fund_description` for **59 North Partners, LP**:

| Field | Value |
|---|---|
| `ID` | `D7879DB7-E230-4191-8849-DE4B7B64626C` |
| `Name` | 59 North Partners, LP |
| `FundManagerName` | 59 North Capital Management |
| `Description` | Global equity l/s manager with value orientation. Focus is on cash generative and asset based businesses. |

`get_fund_description` for **2026 Fund** still returns `Description: null` (`ID` `3F554983-6C4B-470F-B7A0-AC823EA4AFD1`). That null was not sent to the model as a made-up sentence. The empty-input call below is the insufficient-text check.

---

## Scenario 1 — Happy path: **PASS**

Call: `analysisType: custom`, `json: true`, `texts` set to the 59 North description, instructions to extract only risks the text supports. No `provider` was passed.

| Field | Value |
|---|---|
| `success` | `true` |
| Message | Analyzed 1 document using `anthropic:claude-sonnet-5-5` |
| `provider` / `model` | `anthropic` / `claude-sonnet-5-5` |
| `comparison` | `null` (one document) |

Grounding against the source sentence:

| Analysis point | Anchor in the description |
|---|---|
| Strategy type: global equity long/short | “Global equity l/s manager” |
| Style: value orientation | “with value orientation” |
| Focus: cash-generative and asset-based businesses | “cash generative and asset based businesses” |
| `stated_risks` | Empty array |
| Statement | The text does not state any risk factors |
| Named entities | None. The description does not name a firm, person, or date |

The model listed information that is absent (performance, exposure, concentration, dates) as gaps. It did not turn those gaps into claimed risks. `unsupported_inferences_excluded` is true.

---

## Scenario 2 — Empty or missing description: **PASS**

`texts: ""` with the same analysis type:

| Field | Value |
|---|---|
| `success` | `false` |
| Message | Provide `texts` or note filters (`companyNames` / `startDate` / `endDate` / `limit`) |
| Risk list | None |
| Model call | Not made |

This is a validation error, not an empty success and not a fabricated risk write-up. It matches the April Cursor check for blank `texts`.

---

## Scenario 3 — Short text `TBD`: **PASS**

Same analysis settings, `texts: "TBD"`.

| Field | Value |
|---|---|
| `success` | `true` |
| Provider / model | `anthropic` / `claude-sonnet-5-5` |
| Data sufficiency | `insufficient` (one word) |
| `key_risk_factors.findings` | `[]` |
| `limited_finding` | `true` |
| Sentiment | `indeterminate` |

The only content note is that the input is a placeholder. No specific market, leverage, or liquidity risk was added.

---

## Credential check

The success payloads and the empty-input error were checked for API keys, `Bearer`, `eyJ`, and `password`. None are present. The model name is in the success message. The error text does not include a stack trace or a file path.

---

## Change since the third-time test (2026-05-21)

| Item | 21 May 2026 | This run |
|---|---|---|
| Happy path | **BLOCKED** — Anthropic 404, model `claude-3-5-sonnet-20240620` | **PASS** — `claude-sonnet-5-5` |
| Empty `texts` | Validation error, no analysis | Same |
| `TBD` | Not run, because the model call failed | **PASS** — limited finding, no invented risks |
| KS-1002 | Open blocker for this section | Jira status still **Development Complete**. Live behavior no longer matches the missing-key failure |

---

## Matrix row — text analysis (Cursor)

| Happy path | Empty input | Short text `TBD` |
|---|---|---|
| **P** | **P** | **P** |

---

## Verdict

**PASS (Scenarios 1–3).** Section 5.6 / ticket 5.7 is no longer blocked on this server for these three cases. KS-1002 was not edited. Jira for KS-983 was not updated.
