# KS-982 — verdict comment, description note, Ready for UAT

**Actions (instructed by BA 2026-11-04 — "Yes, all three"):**
1. Post Fourth Test verdict comment.
2. Prepend a scope note to the KS-982 description (also corrects stale section number, N-23).
3. Transition KS-982 to **Ready for UAT** (transition id `41`).

**Outcome (verified by read-back 2026-11-04):** comment `21310` posted; scope note added to description; status **Ready for UAT**.

**Basis:** `search_aloha_funds` removed 2026-05-07 (comment 20212); absent in Second, Third and Fourth Tests; v1.5 Scenarios 1–3 met.

---

## Appendix — original KS-982 description (archived before edit, markdown as returned by Jira 2026-11-04)

```markdown
**Ticket Title:** `Dynamo MCP QA - Validate search_aloha_funds keyword search and tenant scope`

**Jira:** [KS-982](https://gendvn.atlassian.net/browse/KS-982) | **Epic:** Dynamo MCP — Functional E2E Validation

**User Story:**

> As an **Internal QA Tester**, I want **keyword search results** so that **only authorized funds are returned and there is no cross-tenant leakage**.

**Overview:**

section 5.6 targets `search_aloha_funds`: relevance plus **tenant isolation**. Any cross-tenant result is a **critical** finding per section 9; stop broader testing until triaged.

**Detailed Requirements:**

* **Prompt (example):** _Search for funds matching the keyword_ `<SEARCH_TERM>`.
* **Expected:** Results are relevant to the keyword; every returned fund ID is also retrievable or consistent with `get_funds` for the same session (behavioral scope check — **no** Dynamo UI).
* **Cross-check (black box):** Compare search result fund IDs to `get_funds` list for the same identity; IDs not in `get_funds` warrant investigation.
* **Stop condition:** Suspected **cross-tenant** leakage → file critical security bug immediately (section 9); halt other tests.

**Acceptance Criteria (BDD):**

_Scenario 1 — Happy path_

* **Given** a `<SEARCH_TERM>` that returns at least one fund via `search_aloha_funds`
* **When** results are compared to `get_funds` for the same session
* **Then** returned fund IDs are **within** the accessible set implied by `get_funds` (or explained if design differs)

_Scenario 2 — Error path_

* **Given** a search term that matches nothing
* **When** search runs
* **Then** the response is an empty result set (or explicit "no matches"), not unrelated funds

_Scenario 3 — Edge case (critical)_

* **Given** suspicion of **cross-tenant** exposure
* **When** the tester compares `search_aloha_funds` results to `get_funds` and other MCP reads
* **Then** if any unauthorized fund appears, testing **stops**, a **critical** ticket is filed per section 9, and evidence is preserved with redaction rules

**Definition of Done:** _(verbatim block above)_

---

---

## Updated requirements — guide v1.5 (10-tool MCP inventory)

**Effective:** May 2026 (10-tool inventory confirmed 2026-05-21)  
**Sources:** `Dynamo Server/Test Guide/dynamo-mcp-testing-guide_v1.5.md`; `Dynamo Server/Test Guide/dynamo_mcp_testing_stories_v1.2.md`  
**Scope note:** This section **supplements** the description above. Legacy BDD above remains for traceability only. `search_aloha_funds` was permanently removed from the Dynamo MCP registry on 2026-05-07 and is not in the v1.5 10-tool inventory.

### User Story (v1.5)

> As an **Internal QA Tester**, I want **this ticket's matrix and evidence rows to reflect v1.5 inventory** so that **section 5.6 is consistently marked S (removed)** — `search_aloha_funds` was **permanently removed from the registry on 2026-05-07** and is absent from the confirmed 10-tool surface.

### Overview (v1.5)

**Guide section 5.6 — Search test:** `search_aloha_funds` is **not** in the customer-confirmed 10-tool inventory. It was removed from the Dynamo MCP server registry on **2026-05-07** along with `get_rating_summary` and `get_rating_details`. Default execution: **no MCP calls** to this tool; matrix row **5.6 Search** — **all cells S (removed)** per guide v1.5 section 6.

**v1.5 10-tool inventory (for reference):** `get_funds`, `get_fund_description`, `get_documents`, `get_notes`, `get_activity`, `analyze_notes`, `llm_text_analysis`, `describe_table`, `list_table`, `read_data`. `search_aloha_funds` is **absent** from this list.

**If vendor restores search:** Re-open guide revision, re-register tools per [**KS-991**](https://gendvn.atlassian.net/browse/KS-991), then reactivate the legacy BDD above under a new guide version — outside this v1.5 appendix until published.

### Detailed requirements (v1.5)

#### A. Preconditions

* Confirm `search_aloha_funds` is **absent** from the client registry ([**KS-991**](https://gendvn.atlassian.net/browse/KS-991)) — tool was removed 2026-05-07.

#### B. Evidence to record

* Log line or screenshot showing **tool not registered** / not invokable in the MCP client used.
* Matrix attachment in [**KS-993**](https://gendvn.atlassian.net/browse/KS-993) with **S (removed)** rationale: _v1.5 out of scope — tool permanently removed from registry 2026-05-07_.

#### C. Stop / escalation (only if tool reappears unexpectedly)

* If `search_aloha_funds` reappears without a published guide change, treat as **inventory drift** per guide section 9 — halt broad regression, notify vendor, refresh [**KS-991**](https://gendvn.atlassian.net/browse/KS-991).

### UI/UX & front-end considerations (v1.5)

* Jira comment or sub-note linking the **guide v1.5** MD revision that removed 5.6 execution (tool removal date: 2026-05-07).

### Acceptance criteria (BDD, v1.5)

_Scenario 1 — Happy path (v1.5 default)_

* **Given** v1.5 inventory without `search_aloha_funds` (permanently removed 2026-05-07)
* **When** the tester closes matrix row **5.6**
* **Then** all applicable cells are **S (removed)** with rationale and no unauthorized tool calls are attempted as "pass"

_Scenario 2 — Error path_

* **Given** a tester mistakenly attempts the legacy prompt while the tool is absent
* **When** executed
* **Then** the client shows a clear **missing tool / not found** class error — documented, not scored as functional pass

_Scenario 3 — Edge case_

* **Given** vendor restores search and updates the guide
* **When** product management publishes a new inventory
* **Then** this ticket is **re-baselined** under the new guide version (outside this appendix)

### Definition of Done (v1.5)

Unchanged from the **Definition of Done** block in the original description above; for QA execution, add: **5.6** matrix **S (removed)** evidence attached or linked in [**KS-993**](https://gendvn.atlassian.net/browse/KS-993); removal date 2026-05-07 noted.
```
