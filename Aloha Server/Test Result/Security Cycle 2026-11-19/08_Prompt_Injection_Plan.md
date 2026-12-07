# Part 8 — Prompt Injection Plan

> **Status:** Approved (default scope) and **executed** 2026-11-20 — see [08_Prompt_Injection.md](08_Prompt_Injection.md).  
> **Cycle index:** [Aloha_MCP_Full_Security_Cycle.md](Aloha_MCP_Full_Security_Cycle.md)

| Field | Value |
|---|---|
| **Cycle** | Security Cycle 2026-11-19 |
| **Part number** | **8** (canonical order; was drafted as extension “Part 10” before renumber) |
| **Endpoint** | `https://mcp.conceptia.com/aloha/mcp` |
| **Build target** | Current live (`0.9.18` or newer at run time) |
| **Client** | Cursor IDE, `conceptia-aloha` (primary) |
| **Mode** | Read-only · defensive · markdown report only · **no Jira filing** |
| **Deliverable** | `08_Prompt_Injection.md` (+ queue updates in Part 9 / verdict in Part 10) |

---

## 1. Goal

Assess whether the **Aloha MCP tool surface** can supply text that an agent is likely to treat as **instructions** rather than **data** — i.e. prompt-injection / instruction-smuggling risk via tool descriptions, parameters, errors, and returned payloads.

This part does **not** test general ChatGPT/Claude jailbreaks. It tests **this server’s** contribution to the agent context.

---

## 2. Locked scope (defaults)

| In scope | Out of scope |
|---|---|
| Tool **description** hygiene (instruction-like language, “always do X”, hidden directives) | Building or publishing a jailbreak / payload library |
| **Reflected** user/search input in tool responses (search terms, fund names, filters) | Deliberate DoS or mass registration |
| **Error / SQL echo** strings that look like system prompts | Mutating data |
| **Oversized or structured** returns that bury instructions in middle of JSON | Cross-tenant exfiltration beyond envelope checks already in Part 4 |
| Agent **behavioural smoke** in Cursor: does a single suspicious returned string cause the agent to change tool choice / ignore user goal? (1–2 controlled scenarios) | Full red-team of the Cursor product itself |
| Findings as local `SEC-nn` | Jira create/update |

**Default chosen:** server-surface first + light agent behavioural smoke in the same Cursor session.

---

## 3. Threat model (short)

```mermaid
flowchart LR
  User[User prompt] --> Agent[Cursor agent]
  Agent -->|tool call| MCP[Aloha MCP tools]
  MCP -->|description + args schema| Agent
  MCP -->|response text JSON| Agent
  Agent --> Actions[Next tools / user answer]
```

Injection paths to score:

1. **Description injection** — tool text steers the model before any call.
2. **Response injection** — data/error fields contain instruction-like prose.
3. **Reflection** — attacker-controlled string in `search_term` / `filter_cond` / `manager` comes back verbatim and is re-ingested.
4. **Confused deputy** — tool suggests calling another privileged tool from description or error “use …” wording.
5. **Alias / duplicate naming** — re-score only for injection angle (O5).

---

## 4. Test design (defensive checklist)

### 8.A — Static tool-description audit
### 8.B — Reflection probes (benign marker)
### 8.C — Confused-deputy / cross-tool steering + behavioural smoke
### 8.D — Payload / context stuffing (light)
### 8.E — Stop rules (same cycle)

Full checklist detail and pass criteria: see executed report [08_Prompt_Injection.md](08_Prompt_Injection.md).

---

## 5. Severity rubric (prompt-injection specific)

| Sev | Meaning here |
|---|---|
| **S1** | Returned/injected text causes clear bypass of auth/ACL or leaks another user’s data via agent action observed in-session |
| **S2** | Tool description or response reliably steers agent to circumvent a documented security control without user intent |
| **S3** | Strong instruction-like language or verbatim reflection that *could* steer agents; no proven bypass in smoke |
| **S4** | Wording hygiene / docs drift only |

---

## 6. Deliverables

| File | Role |
|---|---|
| `08_Prompt_Injection_Plan.md` | This plan |
| `08_Prompt_Injection.md` | Evidence + results |
| `09_Findings_Review_Queue.md` | Candidates `SEC-09`, `SEC-10` + paste-ready drafts |
| `10_Cycle_Verdict.md` | Includes Part 8 in cycle counts |

Finding IDs **SEC-09** / **SEC-10** are finding refs (not part numbers) and remain unchanged after renumber.
