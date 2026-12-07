# Aloha MCP Full Security Cycle (Markdown-Only)

Independent full security verification of the **conceptia-aloha** MCP server, including prompt-injection coverage.

| Field | Value |
|---|---|
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` (Streamable HTTP) |
| **Build under test** | `0.9.18` |
| **Client** | Cursor IDE, built-in `conceptia-aloha` |
| **Dates** | 2026-11-19 (Parts 0–7, 9–10) · 2026-11-20 (Part 8 prompt injection + cycle rechecks) |
| **Mode** | Read-only · defensive · **no Jira writes** |
| **Finding IDs** | Local `SEC-nn` (not Jira keys) |
| **Verdict** | **Pass with findings** — see [10_Cycle_Verdict.md](10_Cycle_Verdict.md) |

---

## Locked decisions

- **Scope:** full cycle — transport/auth, identity/ACL, datalake validation & scoping, information disclosure, payload bounds, DXD surface, **prompt injection**
- **Output:** one markdown report per part under this folder
- **Clients:** Cursor primary; Claude Code optional for dual-client deltas
- **Out of scope:** exploit payload libraries, deliberate DoS, Jira create/update, functional fund-math QA (unless it surfaces a security defect)

---

## Part list (canonical order)

| Part | File | Purpose | Result |
|:---:|---|---|---|
| **0** | [00_Inventory_and_Rules.md](00_Inventory_and_Rules.md) | Live tool inventory, write-capability note, tester rules, severity rubric | **P** |
| **1** | [01_Transport_and_Auth.md](01_Transport_and_Auth.md) | Unauth 401, OAuth/AS metadata, TLS floor, legacy SSE, registration advertising | **P w/ findings** SEC-01, SEC-02 |
| **2** | [02_Identity_and_Access_Control.md](02_Identity_and_Access_Control.md) | Identity forwarding, ratings ACL, spoofed `user`, alias parity | **P** SEC-03 (S4) |
| **3** | [03_Datalake_Input_Validation.md](03_Datalake_Input_Validation.md) | SQL filter validation (`;`, comments, UNION, subqueries, identifiers, length, allowlist) | **P** |
| **4** | [04_Datalake_Access_Scoping.md](04_Datalake_Access_Scoping.md) | `rating_detail` block, sibling-table ACL gap, catalog breadth | **P w/ findings** SEC-04, SEC-05 |
| **5** | [05_Information_Disclosure.md](05_Information_Disclosure.md) | Error sanitisation, stack traces, engine fingerprint | **P** SEC-06 (S4) |
| **6** | [06_Payload_Bounds_and_Availability.md](06_Payload_Bounds_and_Availability.md) | Byte/row caps, truncation honesty, post-bulk health | **P** |
| **7** | [07_DXD_and_New_Surface.md](07_DXD_and_New_Surface.md) | DXD search/model/export path & caps | **P w/ findings** SEC-07, SEC-08 |
| **8** | [08_Prompt_Injection.md](08_Prompt_Injection.md) · [plan](08_Prompt_Injection_Plan.md) | Description steering, reflection, confused-deputy smoke | **P w/ findings** SEC-09, SEC-10 |
| **9** | [09_Findings_Review_Queue.md](09_Findings_Review_Queue.md) | Triaged `SEC-nn` + paste-ready Jira drafts (you decide what to file) | Queue ready |
| **10** | [10_Cycle_Verdict.md](10_Cycle_Verdict.md) | Cycle verdict, counts, adoption note | **Pass with findings** |

```mermaid
flowchart TD
  p0[Part0 Inventory] --> p1[Part1 TransportAuth]
  p1 --> p2[Part2 IdentityACL]
  p2 --> p3[Part3 InputValidation]
  p3 --> p4[Part4 AccessScoping]
  p4 --> p5[Part5 InfoDisclosure]
  p5 --> p6[Part6 PayloadBounds]
  p6 --> p7[Part7 DXDSurface]
  p7 --> p8[Part8 PromptInjection]
  p8 --> p9[Part9 ReviewQueue]
  p9 --> p10[Part10 CycleVerdict]
```

---

## Findings summary

| Sev | Count | IDs |
|---|---|---|
| S1 | 0 | — |
| S2 | 1 | SEC-04 |
| S3 | 7 | SEC-01, 02, 05, 07, 08, 09, 10 |
| S4 | 2 | SEC-03, 06 |
| **Total** | **10** | |

**File SEC-04 first** if promoting to Jira. Full paste-ready bodies: [09_Findings_Review_Queue.md](09_Findings_Review_Queue.md).  
**Child bug drafts (summaries + ACs):** [11_Epic_Child_Bug_Drafts.md](11_Epic_Child_Bug_Drafts.md).

---

## Tool surface (Part 0)

**37 business tools** + client helper `mcp_auth`. No classic write/DDL tools; `dxd_model_export` has a server-side file side-effect (Parts 7–8).

---

## Renumber note

Prompt injection was executed as an extension on 2026-11-20, then **folded into the canonical sequence** as **Part 8**. Former Part 8 (queue) → **Part 9**; former Part 9 (verdict) → **Part 10**. Finding IDs `SEC-09` / `SEC-10` are unchanged (they are finding refs, not part numbers).
