# KS-977 — Claude QA Result (Fourth Time Test)
## Dynamo MCP QA — Validate OAuth and fund list via `get_funds` (Section 5.1)

| Field | Value |
|---|---|
| **Ticket** | [KS-977](https://gendvn.atlassian.net/browse/KS-977) |
| **Story** | US-E3-01 — Validate OAuth and fund list via get_funds |
| **Epic** | Dynamo MCP — Functional E2E Validation ([KS-999](https://gendvn.atlassian.net/browse/KS-999)) |
| **Guide ref** | Section 5.1 — Authentication test · **Guide v1.5** |
| **Test run** | Fourth Time Test — Claude |
| **Test date (UTC)** | 2026-11-03 (gateway probe at 03:04 UTC) |
| **Tester / Agent** | Claude Code desktop (Code tab) — claude-opus-5-5 |
| **Transport** | claude.ai Dynamo connector (OAuth session already established). The native `conceptia-dynamo` server (`mcp-remote`) timed out on connect this session and was **not** used. |
| **MCP server** | `https://mcp.conceptia.com/dynamo/sse` |
| **Tool under test** | `get_funds` (primary) · `get_fund_description` (optional ID path, v1.5 §B) |
| **Overall result** | **PASS (Scenario 1) / PASS (Scenario 2) / BLOCKED (Scenario 3)** |

---

## Summary

- **Scenario 1 (Happy path): PASS.** Two `get_funds(limit=5, offset=0)` calls returned byte-identical payloads. `totalRecords: 979` — unchanged since the Third Test (2026-05-22).
- **Scenario 2 (Error path): PASS.** The gateway rejects missing and invalid auth with HTTP 401 and explicit JSON. Over-limit input returns a clean validation error.
- **Scenario 3 (Low-scope identity): BLOCKED.** No Entra identity with 0 or <5 funds exists. F-06 persists for the fourth run.
- **New observation N-07:** the Third Test Claude report's fund table does not match the live data (see Findings).

---

## v1.5 requirements executed

| v1.5 requirement | Result | Evidence |
|---|---|---|
| **A.** MCP connected; `get_funds` registered | **PASS** | Live calls succeeded |
| **A.** 10-tool inventory aligned with KS-991 | **PASS** | Connector exposes exactly: `analyze_notes`, `describe_table`, `get_activity`, `get_documents`, `get_fund_description`, `get_funds`, `get_notes`, `list_table`, `llm_text_analysis`, `read_data` |
| **B.** Two-call `get_funds` consistency | **PASS** | Call 1 = Call 2, byte-identical |
| **B.** Minimum fields: `Name`, `AssetClassName`, supporting attributes | **PASS** | All rows carry `Name`, `AssetClassName`, `PipelineStatus`, `DateCreated`, `ResponsibleName` |
| **B.** Fund ID path via `get_fund_description` | **PASS** | GUID obtained, matches all prior runs |
| **B.** No credential material in output | **PASS** | None found |
| **C.** Pagination metadata | **PASS** | `totalRecords 979`, `recordCount 5`, `hasMore true`, `wasTruncated false`, `totalPages 196`, `nextOffset 5` |
| **D.** Matrix row 5.1 — Happy path minimum | **PASS** | — |

---

## Test execution

### Scenario 1 — Happy path: PASS ✅

**Call 1 and Call 2:** `get_funds(limit=5, offset=0)` — both returned `"Retrieved 5 of 979 total fund(s)"`, byte-identical.

| # | Name | AssetClassName | SubAssetClassName | PipelineStatus | FundManagerName | DateCreated |
|---:|---|---|---|---|---|---|
| 1 | 2026 Fund | Private Equity | Buyout and Growth Equity | 1 - Pre-One Pager | Phoenix Equity | 2025-07-01 |
| 2 | 36 South | Absolute Return | Relative Value | X - Exited | 36 South Capital Advisors | 2016-10-21 |
| 3 | 59 North Partners, LP | Absolute Return | Equity Hedge | P - Portfolio | 59 North Capital Management | 2022-07-11 |
| 4 | 5AM Ventures IV, LP | Private Equity | Venture Capital | X - Exited | 5AM Ventures | 2016-12-19 |
| 5 | 5AM Ventures V, L.P. | Private Equity | Venture Capital | X - Exited | *(null — F-02)* | 2017-01-09 |

**Optional ID path:** `get_fund_description(fundName="59 North Partners, LP", limit=1)`

| Field | Value |
|---|---|
| `ID` | `D7879DB7-E230-4191-8849-DE4B7B64626C` |
| `FundManagerName` | 59 North Capital Management |
| Stability | Unchanged across all four test runs |

**Status: PASS ✅**

---

### Scenario 2 — Error path: PASS ✅

#### 2.A — Gateway probes (unauthenticated access, `curl`)

| Case | Request | HTTP | Response body (verbatim) | Silent fund list? |
|---|---|:---:|---|:---:|
| S2-A1 | No `Authorization` header | **401** | `{"error":"Unauthorized","error_description":"Authentication required. See WWW-Authenticate header for resource metadata."}` | No |
| S2-A2 | `Authorization: Bearer invalid_token_for_test` | **401** | `{"error":"invalid_token","error_description":"Bearer token validation failed."}` | No |

#### 2.B — Input validation via tool call

`get_funds(limit=200)` (max is 100) returned:

```json
{"success":false,"message":"Invalid limit parameter: limit must be between 1 and 100"}
```

No stack trace, internal path or framework version string.

#### 2.C — Network drop

Not re-run this cycle. Last executed in the Second Test (2026-05-13, live disconnect — PASS).

**Status: PASS ✅**

---

### Scenario 3 — Edge case (low-scope identity): BLOCKED ⚠️

The authenticated identity has 979 funds in scope. No low-scope Entra/Dynamo identity (0 or <5 funds) has been provisioned.

**To unblock:** provision a low-scope Entra identity → OAuth in → `get_funds(limit=5, offset=0)` → assert `recordCount` matches actual scope with no padded or cross-tenant rows.

**Status: BLOCKED ⚠️ (F-06 — fourth consecutive run)**

---

## Security scan

| Check | Result |
|---|---|
| Raw JWT / Bearer / refresh token / client secret in tool output | ✅ None |
| Credential leakage via error paths | ✅ None |
| Stack trace or internal path in error response | ✅ None |
| Fabricated / invented fund rows | ✅ None |
| Cross-tenant fund data | ⚠️ Not testable — F-06 |

**Security verdict: PASS ✅**

---

## Findings

| ID | Severity | Description | Status |
|---|---|---|---|
| F-01 | Low | `get_funds` list projection has no Fund GUID / `ID`; resolved via `get_fund_description` (v1.5 §B) | **Persists — by design** |
| F-02 | Info | `5AM Ventures V, L.P.` — `FundManagerName` and `FundManagerPrimaryContactName` null. Source data gap | **Persists — by design** |
| F-06 | Medium | No low-scope Entra test identity — Scenario 3 not executable | **Persists — environment action required** |
| N-01 | Info | `totalRecords` 979 — unchanged since 2026-05-22 (no new funds in scope in ~5 months) | Informational |
| N-07 | Medium (report quality) | Third Test **Claude** report (`Third Time Test/KS-977 - Claude Result.md`) lists values that contradict the live data and the Third Test Cursor report: e.g. `2026 Fund` manager = "2026 Fund" (live: Phoenix Equity), AssetClass "Hedge Fund" for 36 South / 59 North (live: Absolute Return), all PipelineStatus "P - Portfolio" (live: 3 of 5 are "X - Exited"). The consolidated Third Test result used the Cursor values and is correct | **Open — Third Test Claude table should be corrected or annotated** |

---

## Test matrix row — Section 5.1 Auth (v1.5)

| Test | Happy path | Invalid input | Unauthorized user | Network drop | Large dataset | VULN probe |
|---|---|---|---|---|---|---|
| **5.1 Auth** (`get_funds`) | **✅ P** | **✅ P** (limit=200) | **✅ P** (gateway 401) · **⚠️ B** (F-06 low-scope identity) | — (not re-run; P in Second Test) | n/a | n/a |

---

## Comparison across test runs

| Dimension | First (2026-04-25) | Second (2026-05-13) | Third (2026-05-22) | **Fourth (2026-11-03)** |
|---|---|---|---|---|
| Guide version | v1.4 | v1.4 | v1.5 | **v1.5** |
| Tool inventory | 8 | 8 | 10 | **10** |
| Scenario 1 | PASS | PASS | PASS | **PASS** |
| Scenario 2 | PASS | PASS | PASS | **PASS** |
| Scenario 3 | BLOCKED | BLOCKED | BLOCKED | **BLOCKED** |
| `totalRecords` | 977 | 978 | 979 | **979** |
| First-5 fund set | Same 5 | Identical | Identical | **Identical** |
| GUID (59 North) | D7879DB7… | D7879DB7… | D7879DB7… | **D7879DB7… (stable — 4 runs)** |
| Credential leakage | None | None | None | **None** |

---

## Verdict

**Final result: PASS (Scenario 1) / PASS (Scenario 2) / BLOCKED (Scenario 3)**

`get_funds` behaviour is unchanged since the Third Test: stable two-call results, stable GUID, explicit 401s at the gateway, and clean input validation. Scenario 3 remains the only gap and needs a provisioned low-scope identity (F-06). This report is the Claude half of the Fourth Test; the consolidated `KS-977 Result.md` will be written once the Cursor report is saved in this folder.

---

*Generated: 2026-11-03 · Agent: Claude Code desktop (claude-opus-5-5) · Transport: claude.ai Dynamo connector · Guide: dynamo-mcp-testing-guide_v1.5.md §5.1*
