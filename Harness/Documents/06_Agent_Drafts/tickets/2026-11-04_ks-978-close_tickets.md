# KS-978 — close + description note

**Actions (instructed by BA 2026-11-04):**
1. Prepend a note to the KS-978 description: the v1.5 section supersedes the original ratings-based acceptance criteria.
2. Transition KS-978 to Done.

**Outcome:** note added; status set to **Ready for UAT** (no Done transition exists in the KS workflow). Note's last sentence reworded from "Closed on the v1.5 criteria…" to "QA complete on the v1.5 criteria…" to match the status.

**Basis:** Scenarios 1–3 PASS in four runs (2026-04-24, 2026-05-13, 2026-05-21/22, 2026-11-03/04); ratings descoped 2026-05-07 (comment 20213); Fourth Test verdict comment 21303.

**Note being added (top of description):**

> **Scope note (2026-11-04):** The **Updated requirements — guide v1.5** section below supersedes the original user story and acceptance criteria. Rating tools (`get_rating_summary`, `get_rating_details`) were removed from the Dynamo MCP server on 2026-05-07 (intentional production hardening — see comment 20213); the ratings parts of Scenarios 1–3 in the original body are **not** to be re-tested. Closed on the v1.5 criteria after four PASS runs (latest: Fourth Time Test, comment 21303).

---

## Appendix — original KS-978 description (archived before edit, markdown as returned by Jira 2026-11-04)

```markdown
**Ticket Title:** `Dynamo MCP QA - Validate fund description and ratings for a known FUND_ID`

**Jira:** [KS-978](https://gendvn.atlassian.net/browse/KS-978) | **Epic:** Dynamo MCP — Functional E2E Validation

**User Story:**

> As an **Internal QA Tester**, I want **full fund details including** `get_fund_description`, `get_rating_summary`, `get_rating_details` so that **complex read paths stay internally consistent (black box)**.

**Overview:**

section 5.2: description and ratings must align **with each other** for the same `FUND_ID`, with explicit nulls and coherent dates — **no** external UI comparison.

**Detailed Requirements:**

* **Prompt (example):** _Fetch the full details of fund_ `<FUND_ID>`, including its description, rating summary, and detailed rating breakdown.
* **Consistency:** Rating summary and detailed ratings must not contradict; identifiers must match `get_funds` for the same fund.
* **Nulls:** Missing optional fields appear as null/empty explicitly, not silently omitted.
* **Dates:** Document timezone behavior in the **payload** (UTC vs local), not vs another UI.
* **Tools:** `get_fund_description`, `get_rating_summary`, `get_rating_details` (and `get_funds` if needed).

**Acceptance Criteria (BDD):**

_Scenario 1 — Happy path_

* **Given** a valid `<FUND_ID>` from the black-box baseline with returned description and ratings
* **When** the tester runs the section 5.2 prompt
* **Then** description, rating summary, and rating details are **non-contradictory** and aligned with `get_funds` for that ID (formatting tolerance documented)

_Scenario 2 — Error path_

* **Given** a non-existent or inaccessible `<FUND_ID>`
* **When** the tester requests full details
* **Then** the MCP layer returns a controlled error or empty authorized result (no data from other tenants)

_Scenario 3 — Edge case_

* **Given** a fund where description or a rating field is **null** in tool output
* **When** the tester fetches details
* **Then** the response states absence explicitly (or shows null) and does **not** fabricate placeholder ratings or text

**Definition of Done:** _(verbatim block above)_

---

---

## Updated requirements — guide v1.5 (10-tool MCP inventory)

**Effective:** May 2026 (10-tool inventory confirmed 2026-05-21)  
**Sources:** `Dynamo Server/Test Guide/dynamo-mcp-testing-guide_v1.5.md`; `Dynamo Server/Test Guide/dynamo_mcp_testing_stories_v1.2.md`  
**Scope note:** This section **supplements** the description above. It does **not** replace legacy wording (including older ratings references in the original body).

### User Story (v1.5)

> As an **Internal QA Tester**, I want `get_fund_description` outputs aligned with `get_funds` for the same fund so that **guide section 5.2 passes on the 10-tool surface** with explicit nulls and coherent dates — **without** Dynamo UI; ratings tools (`get_rating_summary`, `get_rating_details`) are **removed from the registry** as of 2026-05-07 and are marked S.

### Overview (v1.5)

Implements **guide section 5.2 — Fund data fetch test** using `get_funds` and `get_fund_description` only. Enumeration baseline: [**KS-991**](https://gendvn.atlassian.net/browse/KS-991). Cross-tool naming alignment: [**KS-992**](https://gendvn.atlassian.net/browse/KS-992) (section 4.3). **Black-box** per guide section 1.1.

**v1.5 inventory:** **10** tools confirmed available as of 2026-05-21. Removed since v1.4: `get_rating_details`, `get_rating_summary`, `search_aloha_funds` (removed 2026-05-07). Added / restored: `analyze_notes`, `get_activity`, `get_notes`, `llm_text_analysis`, `describe_table`, `list_table`. `read_data` is now **live** (no longer planned) but HIGH risk — not used for 5.2.

| # | Tool | Role in 5.2 |
| --- | --- | --- |
| 1 | `get_funds` | Baseline list / fund name lookup; may omit Fund GUID on rows |
| 2 | `get_fund_description` | **In scope** — primary test surface; returns `ID` (GUID), `Description`, metadata |
| 3 | `get_documents` | Out of scope for 5.2 (section 5.3) |
| 4 | `get_notes` | Out of scope for 5.2 (section 5.4) |
| 5 | `get_activity` | Out of scope for 5.2 |
| 6 | `analyze_notes` | Out of scope for 5.2 |
| 7 | `llm_text_analysis` | Out of scope for 5.2 |
| 8 | `describe_table` | Out of scope for 5.2 (section 5.5 prerequisite) |
| 9 | `list_table` | Out of scope for 5.2 (section 5.5) |
| 10 | `read_data` | **HIGH risk** — out of scope for 5.2; VULN-01 and VULN-02 documented in guide v1.5 section 1.5 |
| — | `get_rating_summary` | **S (removed)** — not in v1.5 registry (removed 2026-05-07) |
| — | `get_rating_details` | **S (removed)** — not in v1.5 registry (removed 2026-05-07) |

**Security note (v1.5, section 1.5):** `read_data` is **HIGH** risk. Two confirmed vulnerabilities exist: **VULN-01** (join-based allowlist bypass — arbitrary system tables accessible via implicit cross joins) and **VULN-02** (no server-side row limit — unrestricted `SELECT *` returns 28M+ characters). `read_data` is **not used** in this ticket; handled in section 5.5 story.

### Detailed requirements (v1.5)

#### A. Preconditions and dependencies

* OAuth / connectivity per Epic E1 ([**KS-989**](https://gendvn.atlassian.net/browse/KS-989), [**KS-990**](https://gendvn.atlassian.net/browse/KS-990), [**KS-976**](https://gendvn.atlassian.net/browse/KS-976)) as applicable.
* Confirm `get_fund_description` is registered and matches [**KS-991**](https://gendvn.atlassian.net/browse/KS-991) inventory (expected **10** tools as of v1.5).
* Obtain a fund identifier from a prior `get_funds` call (`Name` and/or `ID` from `get_fund_description`) — **no** UI-exported IDs.

#### B. Consistency and null handling (5.2)

* **Prompt (example):** _Fetch the full details of fund_ `<FUND_ID>`, including its description. (Natural language; agent must invoke MCP tools.)
* **Pairing:** Compare `get_fund_description` row to `get_funds` row for the **same** fund using `Name` match or `ID` if present in both payloads.
* **Non-contradiction:** `FundManagerName`, pipeline / asset class fields, and dates must not conflict between tools; document formatting tolerance (trim, casing).
* **Nulls:** Missing `Description` or optional fields must appear as **null** or explicit empty — **no** fabricated placeholder text.
* **Timezone:** If datetime fields exist, capture how offsets appear **in the JSON** only.

#### C. Ratings (explicit exclusion in v1.5)

* **Do not** execute `get_rating_summary` / `get_rating_details` — these tools were **removed from the registry on 2026-05-07** and are not present in the v1.5 10-tool inventory. Mark **S (removed)** with rationale _not in v1.5 registry_ in matrix evidence.

#### D. Matrix

* Guide **section 6** row **5.2 Fund fetch** — coordinate totals with [**KS-993**](https://gendvn.atlassian.net/browse/KS-993).
* **Explicit exclusions (this ticket):** `read_data` (section 5.5 — HIGH risk; VULN-01/VULN-02 apply), `describe_table` / `list_table` (section 5.5 prerequisites), `get_activity`, `analyze_notes`, `llm_text_analysis` — mark **S** unless explicitly scheduled.

### UI/UX & front-end considerations (v1.5)

* Evidence: redacted JSON + short transcript; store under `~/dynamo-mcp-tests/logs/YYYY-MM-DD/` per guide section 8.
* Prefer side-by-side tables for cross-tool field comparison in the QA artifact.

### Acceptance criteria (BDD, v1.5)

_Scenario 1 — Happy path_

* **Given** a fund returned by `get_funds` and describable via `get_fund_description` (10-tool v1.5 inventory)
* **When** the tester runs the section **5.2** flow
* **Then** description and overlapping attributes are **non-contradictory** between tools for the same fund; keys documented in evidence; **no** secrets in output

_Scenario 2 — Error path_

* **Given** a non-existent or inaccessible fund identifier
* **When** details are requested
* **Then** the MCP response is a **controlled error** or **empty authorized result** — no other-tenant payloads

_Scenario 3 — Edge case_

* **Given** `Description` is **null**
* **When** the tester fetches details
* **Then** the response shows absence explicitly and the agent does **not** invent rating or narrative filler

### Definition of Done (v1.5)

Unchanged from the **Definition of Done** block in the original description above; for QA execution, add: section **5.2** evidence linked, ratings tools marked **S (removed)**, `read_data` / warehouse tools marked **S** per exclusion list, defects referenced if any, matrix row updated (v1.5 10-tool inventory).
```
