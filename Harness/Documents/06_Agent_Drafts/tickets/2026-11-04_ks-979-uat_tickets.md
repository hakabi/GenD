# KS-979 — verdict comment, description note, Ready for UAT

**Actions (instructed by BA 2026-11-04 — "Yes, all three"):**
1. Post Fourth Test verdict comment.
2. Prepend a v1.5 scope note to the KS-979 description (N-11).
3. Transition KS-979 to **Ready for UAT** (transition id `41`; the KS workflow has no Done transition).

**Basis:** Scenarios 1–3 PASS in four runs (2026-04-25, 2026-05-13, 2026-05-21/22, 2026-11-04). Unauthorized-user cell BLOCKED (F-06) — not one of the three ACs; covered by the PO decision on KS-977 comment 21292.

**Note being added (top of description):**

> **Scope note (2026-11-04):** Tested against **guide v1.5 §5.3** (10-tool inventory). The v1.4 supplement below remains accurate for `get_documents`; the only v1.5 change relevant here is the tool inventory — `get_documents` is unchanged. The unauthorized-user check needs a second Entra identity (F-06) and is tracked by the PO decision on [KS-977](https://gendvn.atlassian.net/browse/KS-977). QA complete on Scenarios 1–3 after four PASS runs (latest: Fourth Time Test, comment 21304).

**Outcome (verified by read-back 2026-11-04):** comment `21304` posted; note added to description; status **Ready for UAT**.

---

## Appendix — original KS-979 description (archived before edit, markdown as returned by Jira 2026-11-04)

```markdown
**Ticket Title:** `Dynamo MCP QA - List fund documents via get_documents`

**Jira:** [KS-979](https://gendvn.atlassian.net/browse/KS-979) | **Epic:** Dynamo MCP — Functional E2E Validation

**User Story:**

> As an **Internal QA Tester**, I want **document lists for** `<FUND_ID>` so that **filenames, types, and dates are coherent and repeatable (black box)**.

**Overview:**

section 5.3: validate `get_documents` metadata **via MCP only** — second call for same fund returns same identifiers; no external document portal comparison.

**Detailed Requirements:**

* **Prompt (example):** _List all documents associated with fund_ `<FUND_ID>`.
* **Expected:** List includes filenames, document types/categories, and dates; **repeat call** yields the same set (unless backend changed).
* **Scope:** Only documents the authenticated user may see for that fund.

**UI/UX & Front-End Considerations:**

* Sort order may vary — document sort rule used when comparing two calls.
* Agent output: Prefer tabular or bullet list; if agent paraphrases, request explicit list from tool output.
* **Empty state:** Agent must not invent filenames.

**Acceptance Criteria (BDD):**

_Scenario 1 — Happy path_

* **Given** a fund with at least one document returned by `get_documents`
* **When** the tester requests all documents for `<FUND_ID>` twice
* **Then** filenames, types, and dates are **consistent** between calls (stability check)

_Scenario 2 — Error path_

* **Given** an invalid `<FUND_ID>` or a fund outside the user's authorization
* **When** documents are requested
* **Then** the response is an error or an empty authorized list, never documents from another fund or tenant

_Scenario 3 — Edge case_

* **Given** a fund with **zero** documents
* **When** the tester lists documents
* **Then** the agent reports an empty list with **no** placeholder entries

**Definition of Done:** _(verbatim block above)_

---

---

## Updated requirements — guide v1.4 (8-tool MCP inventory)

**Effective:** May 2026 (customer confirmation)  
**Sources:** `Dynamo Server/Test Guide/dynamo-mcp-testing-guide_v1.4.md`; `Dynamo Server/Test Guide/dynamo_mcp_testing_stories_v1.2.md`  
**Scope note:** This section **supplements** the description above. It does **not** replace earlier text.

### User Story (v1.4)

> As an **Internal QA Tester**, I want **repeatable** `get_documents` metadata for an authorized fund so that **guide section 5.3 passes** on the **8-tool** surface without document-portal UI or invented filenames.

### Overview (v1.4)

Executes **guide section 5.3 — Document retrieval test** using `get_documents` only for document listing. Enumeration / runtime filter rules: [**KS-991**](https://gendvn.atlassian.net/browse/KS-991). **Out of scope:** ratings, Aloha search, `read_data`, `list_table`, `describe_table`.

`<FUND_ID>` in prompts: In MCP, fund scoping commonly uses **fund name string** with `filterType: fund` + `filterValue` (see [**KS-992**](https://gendvn.atlassian.net/browse/KS-992) cross-tool notes). Document the actual filter tuple used in evidence.

**Runtime rule:** At least **one** filter dimension is required (fund/company + value, categories, and/or date window)—zero-filter calls must return a **clear validation error**, not a silent success (**KS-991** schema vs runtime gap).

### Detailed requirements (v1.4)

#### A. Preconditions and dependencies

* Valid OAuth session; `get_documents` registered per [**KS-991**](https://gendvn.atlassian.net/browse/KS-991).
* Pick a fund identifier from `get_funds` / `get_fund_description` that is expected to have documents **or** document the **soft-empty** (`success: true`, `data: []`) outcome explicitly.

#### B. Document list and stability (5.3)

* **Prompt (example):** _List all documents associated with fund_ `<FUND_ID>`.
* **Parameters:** Use `filterType` / `filterValue` and/or `documentCategories` and/or `startDate`/`endDate`; set `excludeContent: true` unless content inspection is required—watch **2MB** cap in tool description.
* **Repeat call:** Same parameters **twice** in-session; compare stable keys (`ID`, `Title`, `Documentdate`, `Documentcategories`) and document sort order if ordering is not guaranteed.

#### C. Security and empty states

* **No** filenames or companies invented by the agent when the tool returns empty `data`.
* **Tenant scope:** Errors or empty authorized lists only—**no** cross-fund rows.

#### D. Matrix

* Guide **section 6** row **5.3 Documents** — align with [**KS-993**](https://gendvn.atlassian.net/browse/KS-993).

### UI/UX & front-end considerations (v1.4)

* Capture whether the agent surfaced **raw tool JSON** or paraphrased; prefer attaching JSON to Jira/QA repo per guide section 8.

### Acceptance criteria (BDD, v1.4)

_Scenario 1 — Happy path_

* **Given** a fund with at least one document visible via `get_documents`
* **When** the tester runs two identical listing calls
* **Then** stable identifiers and metadata fields match between calls (modulo documented ordering)

_Scenario 2 — Error path_

* **Given** invalid filter combination or inaccessible fund
* **When** documents are requested
* **Then** validation error or empty authorized result—**no** silent cross-tenant data

_Scenario 3 — Edge case_

* **Given** **zero** documents for the fund
* **When** listed
* **Then** `recordCount` / empty `data` is explicit and the agent adds **no** placeholder files

### Definition of Done (v1.4)

Unchanged from the **Definition of Done** block in the original description above; for QA execution, add: section **5.3** evidence stored (redacted) and matrix row updated in [**KS-993**](https://gendvn.atlassian.net/browse/KS-993) tracking.
```
