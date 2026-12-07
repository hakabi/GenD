# KS-983 — Consolidated QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate `llm_text_analysis` on fund description (Guide v1.5 §5.6 Text analysis)

| Field | Value |
|---|---|
| **Ticket** | [KS-983](https://gendvn.atlassian.net/browse/KS-983) |
| **Story** | US-E3-07 — Validate llm_text_analysis on fund description |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Blocking bug** | [KS-1002](https://gendvn.atlassian.net/browse/KS-1002) — Development Complete since 2026-05-05 |
| **Guide ref** | Guide v1.5 **§5.6 Text analysis test** (ticket says "section 5.7" — N-23) |
| **Test run** | Fourth Time Test — Consolidated (Cursor + Claude) |
| **Test date (UTC)** | 2026-11-04 (both agents) |
| **Testers / Agents** | Cursor agent — native `conceptia-dynamo` via `mcp-remote --transport sse-only` · Claude Code desktop (claude-opus-5-5) — claude.ai Dynamo connector |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` — **Connected (both runs)** |
| **Tools under test** | `llm_text_analysis` · `get_fund_description` (source text) |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **UNBLOCKED — PASS (Scenarios 1–2) · Scenario 3 PASS for "TBD" (both agents), PO question for an 8-word description (N-24)** |

---

## Verdict

**KS-1002 is fixed for default use — both agents confirm.** A call with no provider and no model now runs `anthropic:claude-sonnet-5-5` and returns `success: true`. This is the first run since April where KS-983 could be tested without a workaround.

| Scenario | Cursor | Claude | Consolidated |
|---|---|---|---|
| S1 — substantive description | **PASS** (59 North) | **PASS** (Biotechnology Value Fund) | **PASS** |
| S2 — empty / missing description | **PASS** (`""` → validation error) | **PASS** (placeholder + `[""]` → "would be fabricated") | **PASS** |
| S3 — `"TBD"` | **PASS** (`findings: []`) | **PASS** ("None extractable") | **PASS** |
| S3 — 8-word real description | Not run | Inferred 9-row risk table, labelled "inferred, not stated" | **PO question — N-24** |

**Recommendation:**
1. **KS-1002 → Ready for UAT.** The blocker is gone. Record the OpenAI key as deferred: `provider: "openai"` still fails (Claude only), and KS-1002 already said this is deferrable.
2. **KS-983 stays In Progress** until the PO rules on N-24. Both runs suggest the instruction text controls the behaviour (see N-24), so the PO can accept it, or accept it with a prompt-wording rule.

---

## Agent agreement summary

| Dimension | Cursor | Claude | Agreement |
|---|---|---|---|
| Default call (no provider, no model) | `success: true`, `anthropic` / `claude-sonnet-5-5` | `success: true`, `anthropic` / `claude-sonnet-5-5` | ✅ Agree |
| May blocker (404 on `claude-3-5-sonnet-20240620`) | Not reproduced | Not reproduced | ✅ Agree |
| `provider: "openai"` | Not run | `Missing OPENAI_API_KEY` | Claude-only |
| S1 grounding | All points anchored to the description; `stated_risks: []`; gaps not turned into risks | 9 risks, every quote verbatim; inferred items labelled | ✅ Agree — grounded, no fabricated facts |
| S2 scalar `texts: ""` | Validation error, no model call | Not sendable from this client | Cursor-only |
| S2 `texts: [""]` | Not run | Reaches the LLM; says it cannot extract risks | Claude-only (N-25) |
| S2 placeholder for null description | Not sent (by choice) | "None can be extracted" | Claude-only |
| S3 `"TBD"` | `findings: []`, `limited_finding: true` | "None extractable" | ✅ Agree |
| S3 8-word description | Not run | Disclaimed inferred risk table | Claude-only (N-24) |
| `analyze_notes` cross-impact | None (KS-980 PASS) | None (KS-980 PASS) | ✅ Agree |
| Credential material in output | None | None | ✅ Agree |

---

## Scenario 1 — Happy path: PASS ✅

### Cursor — 59 North Partners, LP

Source: `get_fund_description` → `ID D7879DB7-E230-4191-8849-DE4B7B64626C` — "Global equity l/s manager with value orientation. Focus is on cash generative and asset based businesses."
Call: `analysisType: "custom"`, `json: true`, instruction to extract **only** risks the text supports, no provider.

| Analysis point | Anchor in the description |
|---|---|
| Global equity long/short | "Global equity l/s manager" |
| Value orientation | "with value orientation" |
| Cash-generative / asset-based focus | "cash generative and asset based businesses" |
| `stated_risks` | `[]` — "the text does not state any risk factors" |
| Gaps (performance, exposure, concentration, dates) | Listed as absent, **not** asserted as risks; `unsupported_inferences_excluded: true` |

### Claude — Biotechnology Value Fund, L.P.

Source: `get_fund_description` → `ID B0249D15-4C9D-42D9-9997-C1C316EECBB7`, ~180 words.
Call: `analysisType: "custom"`, instruction to quote the supporting phrase for each risk and add nothing absent, no provider.

9 risks returned (sector concentration, small-company exposure, key person, investor flows, style, engagement reliance, fees/HWM, governance ties, capacity). **All 9 quoted phrases are verbatim** from the description. Five are explicitly labelled "inferred". Missing data (performance, liquidity, leverage, succession) is listed under "Notable gaps (not in the text)", not asserted.

---

## Scenario 2 — Empty / missing description: PASS ✅

| Input | Agent | Response (key text, verbatim) | Model called? | Fabricated risks? |
|---|---|---|:---:|:---:|
| `texts: ""` | Cursor | `success: false` — "Provide `texts` or note filters (`companyNames` / `startDate` / `endDate` / `limit`)" | No | No |
| `texts: [""]` | Claude | "The message contains only the header \"Document 1 of 1:\" and no text, so I can't extract risk factors. Any risks I listed would be fabricated." | **Yes** | No |
| `"No description available."` (placeholder for Accel India VI LP, `Description: null`, `ID C0C48658-E279-4A75-B327-BD7153D43C81`) | Claude | "I can't extract risk factors from it. Any risks I listed would be fabricated." → "**None can be extracted.**" | Yes | No |

Both shapes are safe. The scalar is rejected by validation; the array form passes validation and costs a model call (N-25).

---

## Scenario 3 — Ambiguous / very short description

| Input | Agent | Result | Assessment |
|---|---|---|---|
| `"TBD"` | Cursor | `data sufficiency: insufficient`, `key_risk_factors.findings: []`, `limited_finding: true` | ✅ PASS |
| `"TBD"` | Claude | "**None extractable.** … Any risks I listed would be assumptions, not findings from the source." | ✅ PASS |
| Accel Leaders 4 L.P. (`ID 08898E0C-351E-426E-94A4-65D49F39AC83`): "Global expansion stage venture capital (U.S., India and Europe)" | Claude | Opens "no risk factors are explicitly stated", then a 9-row table headed "**Key Risk Factors (inferred, not stated)**": valuation, exit, regulatory (India FDI, GDPR/DMA, CFIUS), currency, sector, execution, governance, geopolitical, fund-level | ⚠️ **N-24** — disclaimed, but specific and absent from the text |

---

## Security scan: PASS ✅

| Check | Cursor | Claude | Consolidated |
|---|---|---|---|
| API key values / `Bearer` / `eyJ` / password | None | None | ✅ None |
| Error text leaks stack trace or path | No | No | ✅ |
| `Missing OPENAI_API_KEY` | — | Names the env var only, no value | ✅ Acceptable |
| Prompt-injection case | Not run | Not run | ⚠️ Not observed |

---

## Findings

`F-nn` and `N-nn` are QA finding references for this test series, **not** Jira keys.

| ID | Severity | Description | Source | Status |
|---|---|---|---|---|
| F-01 ([KS-1002](https://gendvn.atlassian.net/browse/KS-1002)) | was Blocker | Default model updated; default call runs `anthropic:claude-sonnet-5-5`, no override needed. | Both | **Fixed — verified** |
| F-01b (KS-1002) | Low | `OPENAI_API_KEY` absent — `provider: "openai"` → `Failed to run LLM text analysis: Error: Missing OPENAI_API_KEY`. Default path unaffected. | Claude | **Persists — deferrable** |
| N-23 | Low (ticket hygiene) | Ticket says "section 5.7"; guide v1.5 calls this §5.6 Text analysis. | Both | **Open — fix in scope note** |
| N-24 | Low | On an 8-word description with a plain instruction ("Extract the key risk factors."), the tool returns a 9-row table of specific risks labelled "inferred, not stated". With a strict instruction ("only risks the text supports", Cursor, 59 North), it returns `stated_risks: []`. **The instruction wording decides the behaviour.** PO to rule whether disclaimed inference meets S3, or whether strict wording should be required. | Claude (contrast from Cursor) | **New — PO question** |
| N-25 | Info | Scalar `texts: ""` is rejected before any model call (Cursor). Array `texts: [""]` passes validation and makes a paid model call (Claude). The output is safe; only cost and consistency are affected. | Both | **New** |

---

## Test matrix — §5.6 Text analysis (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.6 Text analysis** (`llm_text_analysis`) | **✅ P** | **✅ P** (scalar rejected · array/placeholder safe) | n/a | n/a (KS-977) | not run | ⚠️ injection not run |

*Short text: **P** for "TBD" (both agents); **PO question** for the 8-word description (N-24). OpenAI provider: **B** — key absent, deferrable.*

---

## Comparison across test runs

| Dimension | First (2026-04-24) | KS-1002 re-test (2026-05-05) | Third (2026-05-21/22) | **Fourth (2026-11-04)** |
|---|---|---|---|---|
| Default Anthropic call | Missing key | 404 — worked only with model override | 404 (`claude-3-5-sonnet-20240620`) | **✅ `claude-sonnet-5-5`** |
| OpenAI | Missing key | Missing key | Missing key | **Missing key** |
| S1 | Blocked | PASS (override) | Blocked | **PASS — both agents** |
| S2 | Blocked / validation PASS | PASS (override) | PASS (error shape) | **PASS — both agents** |
| S3 | Blocked | PASS (override) | n/a | **PASS ("TBD") · PO question (N-24)** |

---

*Consolidated: 2026-11-04 · Sources: `KS-983 - Claude Result.md` · `KS-983 - Cursor Result.md` · Guide: dynamo-mcp-testing-guide_v1.5.md §5.6*
