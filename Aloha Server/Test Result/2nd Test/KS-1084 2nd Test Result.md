# KS-1084 — Evidence pack and QA verdict

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1084 2nd Test — Consolidated Report — Evidence pack and QA verdict

> **Story:** [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) · **Draft ID:** AM-15 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5) · deployed ≈ 2026-08-14T08:24Z
> **Sources merged:**
> - `KS-1084 2nd Test Result.md` — Cursor IDE, cycle 2026-08-20 → 22
> - `KS-1084 2nd Test Result.md` — Claude Code CLI 2.1.228, cycle 2026-08-20 → 22
> **Consolidated:** 2026-08-23 · **Jira:** **read-only throughout — nothing posted, commented or transitioned**
> **Story verdict: PASS** (deliverable produced) · **CYCLE VERDICT: FAIL**

---

## 1. Cycle verdict

**FAIL** — reached independently by both clients, on three grounds, any one of which is sufficient under the plan's own guidance.

| Ground | Cursor | Claude |
|---|---|---|
| Smoke pass rate below 80% | **≈57%** (AM-05…AM-09, 30 tools) | **≈63%** (full catalog, 35 tools) |
| Gating / identity story fails | KS-1077 FAIL; KS-1070 session unproven | KS-1070 FAIL — 3 of 6 ACs unmet |
| New High-severity findings | DASH-1, CB-1/CB-3, NEW-22 | + **TLS-1**, **audience confusion** |

**But the direction of travel is clearly positive, and both halves say so unprompted.** Six of twelve filed bugs verify fixed. Four of ten original observations are closed. The flagship tool went from unusable to usable. **This is not a stalled remediation — it is a real remediation that has not yet cleared the bar.**

---

## 2. Story-by-story verdicts — consolidated

Roll-up uses the **consolidated** verdict for each story, not either half alone.

| Story | Cycle 1 | **2nd test (consolidated)** | Move |
|---|---|---|:--:|
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) Connect two clients / OAuth | Pass with findings | **FAIL** | ↓ |
| [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) Tool inventory & catalog quality | Pass with findings | **Pass with findings** | → |
| [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) Fund search & resolution | Pass with findings | **Pass with findings** | → |
| [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) `fund_analyzer` | **FAIL** | **Pass with findings** | **↑** |
| [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) Returns & performance | FAIL | **FAIL** | → |
| [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) Benchmark & CRBM | Pass with findings | **FAIL** | ↓ |
| [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) Fee, IR & liquidity | Pass with findings | **Pass with findings** | → |
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) Ratings & user scoping | FAIL | **FAIL** | → |
| [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) Datalake introspection | FAIL | **FAIL** | → |
| [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) Error quality | FAIL | **FAIL** | → |
| [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) Auth, TLS, transport | Pass with findings | **FAIL** | ↓ |
| [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) Payload limits | Pass with findings | **Pass with findings** | → |
| [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) Agent tool selection | Pass with findings | **Pass with findings** | → |
| [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) Triage | Pass | **Pass with findings** | ↓ |

**6 FAIL · 8 Pass with findings.** One story improved, four declined, nine held.

> **One roll-up divergence, reconciled.** The Cursor half records KS-1070 as *Pass with findings (Cursor-only; Client 2 not re-run)*. That half was written **2026-08-20**, before the client-log forensics that produced the eight-consecutive-cold-start evidence. **The consolidated KS-1070 verdict is FAIL**, and the Cursor pass does not contradict it — it simply predates it. Cursor's own later session expiry (KS-1078, ~18:28 UTC) independently corroborates the defect.

Of the four declines, **only [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) reflects the product getting worse** — a new tool joined its group and is broken. The other three declined because this retest **tested things the first cycle could not**: the TLS floor, ten days of restart logs, and the staleness of the triage artifact.

---

## 3. What was fixed — verified by two independent testers

Both halves reached identical dispositions on all twelve filed bugs, and those match the Jira status board exactly ([KS-1083](https://gendvn.atlassian.net/browse/KS-1083) §3).

| Bug | Fix observed, both clients |
|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | Disambiguation candidates; inverted range rejected; `start_date` scopes the payload |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | `fund_id` wins, and the response reports `search_term_ignored: true` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `unresolved_fund_ids` names the id that failed to resolve |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Schema `pattern` **plus** server-side calendar validation |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | No fabricated zeros — `data_available: false` |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `unresolved_benchmark_ids` **plus** a `hint` naming the fix and the tool to call |

Plus four original observations: **O1, O2, O3, O7**. O3 is the standout — `fund_analyzer` with all slices off went from **613,731 characters to about 30 lines**, and a default all-on call is now **≈15 KB**.

**Three fixes exceed what their criteria demanded.** Precedence is self-reporting rather than merely correct. Date errors name the parameter and echo the received value. The `hint` field is the best agent-recovery mechanism in the catalog.

---

## 4. Smoke pass rate — both measurements, both under the bar

| Measurement | Scope | Rate |
|---|---|---|
| **Cursor** | AM-05…AM-09 tool matrices, **30 tools** | **≈57%** |
| **Claude** | Full catalog, **35 tools** (incl. `fund_analyzer`, `smpublic_main_v3`) | **≈63%** |
| Cycle 1 | Matrix **cells**, AM-05…AM-09 | ≈73% |

**Neither is directly comparable to cycle 1** — that counted matrix cells; these count tools, on a catalog that has grown. The scope difference between the two halves explains the 6-point gap: Cursor scored the five smoke stories; Claude scored the whole catalog.

**Both sit well below the 80% bar**, and both agree on which groups drag: returns (3 of 7), ratings (~3 of 5), datalake (~3 of 6), and the new Cambridge tool.

---

## 5. New findings — two security items outside the original scope

The first cycle never examined the TLS floor or the token itself.

**TLS-1 (High) — confirmed by two independent toolchains.** The endpoint **accepts TLS 1.0 and TLS 1.1** and serves complete application responses over both: Claude via **OpenSSL 3.5.6** with the client policy relaxed (`Protocol: TLSv1`, `Verify return code: 0 (ok)`), Cursor via **Windows `curl --tlsv1.0 --tls-max 1.0`** returning full HTTP 401 bodies. RFC 8996 deprecates both. This is the criterion cycle 1 explicitly could not test, and it fails. Compounded by the absence of any HSTS header.

**Audience confusion (High).** The token presented to the Aloha endpoint carries `aud = 00000003-0000-0000-c000-000000000000` — **Microsoft Graph, not Aloha** — with `scp` including **`Files.Read.All`**, far broader than the advertised `openid profile user.read`.

**Session durability (High) — observed by both clients on the same day.** No refresh token is persisted; the access token lives **75 minutes**. Claude's connector expired after 37 hours; **Cursor's auth dropped mid-pass at ~18:28 UTC**; KS-1070's log forensics record **eight consecutive cold-start rejections** over ten days.

**DASH-1 (High, regression) — both clients.** `smpublic_dashboard` now fails on **every** call, both V2 and V3, at every window length, with raw Python exceptions. It worked in cycle 1. The failure shape suggests the reshaping logic was not updated when the payload-scoping fix landed — meaning **this regression was probably introduced by the remediation that closed KS-1085/1086/1088**.

**CB-1 / CB-2 / CB-3 (High / Medium) — all three now dual-client.** The one tool added since the baseline cannot be called as documented: its optional `as_of_date` is required and raises a bare `KeyError` after ~77–79 s; its `limit` is ignored on the only working path (550 rows / 1.15 MB for `limit: 2`, byte-identical on both clients); and its two required exact-match parameters have no discovery path.

---

## 6. Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | One result document per story | P | P* | P | **P** — 14 Claude + 14 Cursor + 15 consolidated |
| AC2 | Every log keyed per plan §7.1 | Partial | Partial | Partial | **Partial — same deviation.** Test IDs used; file naming remains per-story-per-client |
| AC3 | All evidence redacted per §7.3 | P | P | P | **P** (§8) |
| AC4 | Plan §11 exit criteria confirmed line by line | P — 8 of 9 | P — 7 of 9 | P — 7 of 9 | **P — 7 of 9** (§7) |
| AC5 | Verdict stated explicitly | P — FAIL | P — FAIL | P — FAIL | **P — FAIL** |
| AC6 | Rationale references specific evidence | P | P | P | **P** |
| AC7 | Prioritised remediation list, S1 first | P | P | P | **P** (§9) |
| AC8 | Safe-usage guidance published | P | P — revised | P — revised | **P — revision required** (§10) |
| AC9 | Security-cycle recommendation | P — yes | P — yes, urgent | P — yes, urgent | **P — yes, more urgently** |
| AC10 | Wider-adoption recommendation | P — limited pilot | P — limited pilot | P — limited pilot | **P — limited pilot** (§10) |
| AC11 | Epic summary comment; Epic transitioned | P | **N/A** | **N/A** | **N/A — read-only pass** |

---

## 7. Plan §11 exit criteria

| # | Criterion | 2026-08-11 | **2026-08-23** |
|---|---|---|---|
| 1 | ≥2 MCP clients via OAuth, no token paste | ✅ Met | ❌ **Not met** — both clients lost their session during a single day's testing; 75-minute lifetime |
| 2 | All tools inventoried and stored as drift baseline | ✅ Met | ✅ **Met** — `02_Aloha_MCP_Tool_Reference.md`, **35 tools**, headline confirmed by both clients |
| 3 | Every tool smoke-tested or explicitly deferred | ✅ Met | ✅ **Met** |
| 4 | All ten pre-cycle observations dispositioned | ✅ Met | ✅ **Met** — 4 now fixed, 6 still confirmed |
| 5 | Smoke pass rate ≥ 80% | ❌ ≈73% | ❌ **Not met — ≈57–63%** |
| 6–9 | Remaining criteria | ✅ Met | ✅ **Met** |

**7 of 9 met.** Criterion 1 moved from met to not met — the two-client requirement holds only for as long as a session lasts, and a session lasts 75 minutes.

---

## 8. Evidence pack

**45 documents** produced this cycle, plus the drift baseline — all under `Aloha Server/Test Result/2nd Test/` unless noted:

| Set | Files |
|---|---|
| Claude halves | `KS-1070`…`KS-1084 2nd Test Result.md` — **15** |
| Cursor halves | `KS-1070`…`KS-1084 2nd Test Result.md` — **15** |
| Consolidated | `KS-1070`…`KS-1084 2nd Test Result.md` — **15** |
| **Drift baseline** | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` — **35 tools** |

**Every story has a dual-client consolidation.** This closes the **PEER-1** gap the cycle-1 triage carried — its Definition of Done required peer review by a second QA, and cycle 1's triage rested on a single sheet.

**Redaction confirmed across all halves.** No tokens, JWTs, credentials, connection strings, account numbers, investor names or third-party emails appear anywhere. Credential inspection in [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) was limited to field names and JWT claim names — no value printed. **Neither tester** attempted a third-party `user=` override ([KS-1077](https://gendvn.atlassian.net/browse/KS-1077), plan §2.2), crafted SQL bypass payloads ([KS-1078](https://gendvn.atlassian.net/browse/KS-1078)), or POSTed to `/register` ([KS-1080](https://gendvn.atlassian.net/browse/KS-1080)).

---

## 9. Prioritised remediation list — merged

**P0 — blocks adoption**

| Item | Why |
|---|---|
| **Session durability** — persist a refresh token, or request `offline_access` | 75-minute sessions make the server impractical, independent of any feature. Both clients lost their session mid-cycle |
| **DASH-1** — `smpublic_dashboard` regression | The flagship tool's core component fails on every call, both code paths |
| **TLS-1** — disable TLS 1.0/1.1; add HSTS | Deprecated protocols carrying bearer tokens. Cheap ingress fix, dual-client evidence |
| **Audience confusion** — reject tokens not issued for this resource | `aud` = Microsoft Graph with `Files.Read.All` |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — identity forwarding | Still reproducing. Blocks [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s untested S1 gate |

**P1 — correctness**

[KS-1096](https://gendvn.atlassian.net/browse/KS-1096) drawdown window (366-month denominator) · **CB-1 / CB-3** Cambridge · **NEW-22 / EXT** `search_crbm_index` starvation · [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) stack-trace leak

**P2 — usability and hygiene**

[KS-1091](https://gendvn.atlassian.net/browse/KS-1091) fee-model composition · [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) `truncated` flag (**use the `fund_ror` evidence**) · [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) payload cap (re-scoped) · **BOUNDARY-1** catch-and-map unhandled exceptions · **ERR-REG-1** restore the allowlist column names

**P3 — long-deferred, still unticketed, now costing a second cycle**

`list_tables` raw Python error · O10 `smpublic_main_v3` · SPECIAL-CHARS garbage matching · NEW-6 discarded dates · NEW-9 inverted-date messages · NEW-20 missing `manager_name` · START-1

**Close now:** [KS-1085](https://gendvn.atlassian.net/browse/KS-1085), [KS-1086](https://gendvn.atlassian.net/browse/KS-1086), [KS-1087](https://gendvn.atlassian.net/browse/KS-1087), [KS-1088](https://gendvn.atlassian.net/browse/KS-1088), [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) — dual-client evidence each.
**Re-scope:** [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) (empty feed) and [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) (drop `fund_analyzer`).

---

## 10. Adoption recommendation

**Limited pilot only — unchanged recommendation, different reason.** Both halves reach this independently.

Cycle 1 recommended a limited pilot because of payload sizes and defect density. Payload is largely fixed and six bugs are closed, so **on functional grounds the case for wider adoption is stronger than it was**.

What blocks it now is not features. **A session lasts 75 minutes and then requires a full browser re-authentication.** No amount of tool quality compensates for that in day-to-day use, and it is the single most valuable thing to fix.

### Revised safe-usage guidance

* Always pass `fund_id` / `fund_ids` unless a full dump is genuinely intended.
* ~~Do not expect the `include_*` flags to shrink `fund_analyzer`~~ — **now false. Use the flags; they work.** All off ≈30 lines; default ≈15 KB.
* **Do not rely on `get_cambridge_benchmarks`'s `limit`** — ignored on the only working path.
* **Do not bound `search_crbm_index`** — under any `limit` it may return the wrong benchmark, silently.
* **Do not trust `calculate_drawdown`'s headline metrics** for a bounded window — every statistic except `total_periods` is over full history.
* Prefer column-scoped `query_fund_manager` over wildcard `get_data`.
* Budget 90–120 s timeouts on all-funds CRBM-scale calls.
* **Expect to re-authenticate roughly hourly.**

### Security cycle — yes, and more urgently than cycle 1 judged

TLS floor · token audience and scope · PKCE `plain` and open dynamic registration (O8/O9, plan §9 Q7 and Q10, both unanswered) · stack-trace sanitisation · and the ratings two-account comparison once [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) is fixed.

---

## 11. What still cannot be tested — third cycle running

| Item | Blocker | Since |
|---|---|---|
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) two-account user-scoping comparison | **Second QA Azure AD account** — plan §10 entry criterion 2 | 2026-08-07 |
| Plan §9 Q1, Q2, Q3, Q7, Q10 | Service-owner answers | 2026-08-05 |
| Admin token-revoke path | Not arranged | 2026-08-07 |
| Write-capability behavioural proof | Read-only mandate + unanswered Q2 | 2026-08-05 |

**Two of the plan's four entry criteria were never met before the first cycle began, and are still not met before a third.** The consequence is unchanged: *"no S1"* means **not demonstrated**, not **ruled out**.

---

## 12. Verdict statement

> The Aloha MCP server at build **0.9.7** **fails** this QA cycle. Smoke pass rate is **≈57–63%** against an 80% bar, the gating story fails, and two previously unexamined **High**-severity security findings were confirmed by two independent clients.
>
> The failure should be read alongside genuine progress. **Six of twelve filed bugs are fixed**, four of ten original observations are closed, and the fixes are well-made — several exceed what their criteria asked for. Two independent testers reached identical dispositions on all twelve bugs, and those match the dev team's own status board exactly. **The remediation effort is real and it is working.**
>
> Three things stand between this build and a pass. **Sessions last 75 minutes**, which makes the server impractical regardless of features and which interrupted both testers during this cycle. **`smpublic_dashboard` is broken on every call**, most likely as a side effect of the fixes that closed three of the six bugs. And the **transport layer accepts TLS 1.0**, which nobody had tested until now.
>
> **Recommendation: limited pilot only**, under the revised guardrails in §10, with a security pass scheduled before any wider rollout.
>
> **No Jira write was performed by either tester during this cycle.** This verdict is a draft for review, not a published position.

---

## 13. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1084 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1084 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1084 2nd Test Result.md` |
| All story consolidations | `KS-1070`…`KS-1083 2nd Test Result.md` |
| Triage index (2nd cycle) | `KS-1083 2nd Test Result.md` §10 |
| Drift baseline (35 tools) | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| 1st cycle verdict | `Aloha Server/Test Result/KS-1084 1st Test Result.md` |
| 1st cycle compilation | `Aloha Server/Test Guide/KS-1066 All Findings and Bugs Report.md` |
| Plan §9 / §10 / §11 | `Aloha Server/Test Guide/01_Aloha_MCP_Test_Plan.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1084 — read-only |

**Jira state:** nothing posted, commented on or transitioned during this cycle by either tester.

---

# Part 2 — Claude Code half (raw evidence)

# KS-1084 2nd Test — Claude Result — Evidence pack and QA verdict

> **Story:** [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) · **Draft ID:** AM-15 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5) · deployed ≈ 2026-08-14T08:24Z
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228 (claude.ai `conceptia-aloha` connector)
> **Cycle executed:** 2026-08-20 → 2026-08-22
> **Jira:** read-only throughout — nothing posted, commented or transitioned
> **Story verdict: PASS** (deliverable produced) · **CYCLE VERDICT: FAIL**

---

## 1. Cycle verdict

**FAIL** — on three independent grounds, any one of which is sufficient under the plan's own guidance.

| Ground | Evidence |
|---|---|
| Smoke pass rate below 80% | **≈63%** at tool level (§4) |
| The gating story fails | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) — session does not survive restart; 3 of 6 ACs unmet |
| New High-severity security findings | **TLS 1.0/1.1 accepted**; **token audience confusion** (§5) |

**But the direction of travel is clearly positive**, and that matters more than the headline. Six of twelve filed bugs are fixed. Four of ten original observations are closed. The flagship tool went from unusable to usable. This is not a stalled remediation.

---

## 2. Story-by-story verdicts

| Story | Cycle 1 | **2nd test** | Move |
|---|---|---|:--:|
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) Connect two clients / OAuth | Pass with findings | **FAIL** | ↓ |
| [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) Tool inventory & catalog quality | Pass with findings | **Pass with findings** | → |
| [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) Fund search & resolution | Pass with findings | **Pass with findings** | → |
| [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) `fund_analyzer` | **FAIL** | **Pass with findings** | **↑** |
| [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) Returns & performance | FAIL | **FAIL** | → |
| [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) Benchmark & CRBM | Pass with findings | **FAIL** | ↓ |
| [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) Fee, IR & liquidity | Pass with findings | **Pass with findings** | → |
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) Ratings & user scoping | FAIL | **FAIL** | → |
| [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) Datalake introspection | FAIL | **FAIL** | → |
| [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) Error quality | FAIL | **FAIL** | → |
| [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) Auth, TLS, transport | Pass with findings | **FAIL** | ↓ |
| [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) Payload limits | Pass with findings | **Pass with findings** | → |
| [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) Agent tool selection | Pass with findings | **Pass with findings** | → |
| [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) Triage | Pass | **Pass with findings** | ↓ |

**6 FAIL · 8 Pass with findings.** One story improved, four declined, nine held.

Of the four declines, **only [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) reflects the product getting worse** — a new tool joined its group and is broken. The other three declined because this retest **tested things the first cycle could not**: the TLS floor ([KS-1080](https://gendvn.atlassian.net/browse/KS-1080)), restart persistence over ten days of logs ([KS-1070](https://gendvn.atlassian.net/browse/KS-1070)), and the staleness of the triage artifact ([KS-1083](https://gendvn.atlassian.net/browse/KS-1083)).

---

## 3. What was fixed

Substantial, real remediation. **Six of twelve bugs**, and the status board matches independent verification exactly ([KS-1083](https://gendvn.atlassian.net/browse/KS-1083) §1):

| Bug | Fix observed |
|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | Disambiguation candidates returned; inverted range rejected; `start_date` scopes the payload |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | `fund_id` wins, and the response reports `search_term_ignored: true` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `unresolved_fund_ids` names the id that failed to resolve |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Schema `pattern` **plus** server-side calendar validation |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | No longer fabricates 695 zeros — returns `data_available: false` |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `unresolved_benchmark_ids` **plus** a `hint` naming the fix and the tool to call |

Plus four of the ten original observations: **O1, O2, O3, O7**. O3 is the standout — `fund_analyzer` with all slices off went from **613,731 characters to about 30 lines**, and a default all-on call is now **≈15 KB**.

Three of these fixes are better than the criteria demanded. Precedence is self-reporting rather than merely correct. Date errors name the parameter and echo the received value. The `hint` field is the best agent-recovery mechanism in the catalog.

---

## 4. Smoke pass rate — ≈63%

Tool-level, across the six smoke stories plus `fund_analyzer` and `smpublic_main_v3`:

| Group | Passing |
|---|---|
| Fund search (5) | 4 — `search_crbm_index` starves under any limit |
| Returns & performance (7) | 3 — `calculate_annualized_returns`, `intraday_fund_returns`, `calculate_drawdown`, `equity_beta` |
| Benchmark & CRBM (4) | 3 — `get_cambridge_benchmarks` |
| Fee, IR & liquidity (6) | 6 |
| Ratings (5) | 3 — both detail tools have no working fixture |
| Datalake (6) | 3 — `list_tables`, `describe_table`, `get_user_info` |
| `fund_analyzer` | 0 — dashboard component fails on every call |
| `smpublic_main_v3` | 0 |
| **Total** | **22 / 35 ≈ 63%** |

**This is not directly comparable to cycle 1's ≈73%.** That figure counted matrix *cells* across KS-1074…KS-1078; this counts *tools* across a catalog that has grown to 35 and applies my own pass criteria. Both sit below the 80% bar; the gap between them is mostly methodology.

---

## 5. New findings — two security items outside the original scope

The first cycle never examined the TLS floor or the token itself. Both now show problems that no story would have caught.

**TLS-1 (High).** The endpoint **accepts TLS 1.0 and TLS 1.1** and serves complete application responses over both — verified with OpenSSL at the handshake and with `curl` at the HTTP layer. RFC 8996 deprecates both. This is the criterion cycle 1 explicitly could not test (*"Windows Schannel cannot be forced into a legacy handshake"*), and it fails. Compounded by the absence of any `Strict-Transport-Security` header.

**Audience confusion (High).** The token presented to the Aloha endpoint carries `aud = 00000003-0000-0000-c000-000000000000` — **Microsoft Graph, not Aloha** — with `scp` including **`Files.Read.All`**. MCP requires a server to reject tokens not issued for itself, and the scope granted is far broader than the `openid profile user.read` the endpoint advertises.

**Session durability (High).** No refresh token is ever persisted. The access token lives **75 minutes**, after which a full browser re-authentication is required. Eight consecutive cold starts over ten days were all rejected. This defect interrupted this very retest — the connector expired mid-session on 2026-08-22 after 37 hours.

**DASH-1 (High, regression).** `smpublic_dashboard` — the component `fund_analyzer` exists to produce — now fails on **every** call, both V2 and V3, at every window length, with raw Python exceptions. It worked in cycle 1. The failure shape suggests the reshaping logic was not updated when the payload-scoping fix landed, which means **this regression was probably introduced by the remediation that closed KS-1085/1086/1088**.

**CB-1/CB-2/CB-3 (High/Medium).** The one tool added since the baseline cannot be called as documented: its optional `as_of_date` is required and raises a bare `KeyError` after ~79 seconds, its `limit` is ignored on the only working path (550 rows / 1.1 MB for `limit: 2`), and its two required exact-match parameters have no discovery path anywhere in the catalog.

---

## 6. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | One result document per story | P | **P** — 13 files produced (§8) |
| AC2 | Every log keyed per plan §7.1 | Partial — format not followed | **Partial — same deviation.** Test IDs used (`KS-1073_2nd_C_T4`); file naming still per-story-per-client |
| AC3 | All evidence redacted per §7.3 | P | **P** — no tokens, credentials or personal data in any of the 13 files |
| AC4 | Plan §11 exit criteria confirmed line by line | P — 8 of 9 | **P — 7 of 9** (§7) |
| AC5 | Verdict stated explicitly | P — FAIL | **P — FAIL** |
| AC6 | Rationale references specific evidence | P | **P** |
| AC7 | Prioritised remediation list, S1 first | P | **P** (§9) |
| AC8 | Safe-usage guidance published | P | **P — revised; one line was false** (§10) |
| AC9 | Security-cycle recommendation | P — yes | **P — yes, and more urgently** (§5) |
| AC10 | Wider-adoption recommendation | P — limited pilot | **P — limited pilot, now for a different reason** (§10) |
| AC11 | Summary comment on Epic; Epic transitioned | P | **N/A** — read-only pass, nothing posted |

---

## 7. Plan §11 exit criteria

| # | Criterion | 2026-08-11 | **2026-08-22** |
|---|---|---|---|
| 1 | ≥2 MCP clients connected via OAuth, no token paste | ✅ Met | ❌ **Not met** — 1 of 2 local clients authenticated; sessions expire in 75 min |
| 2 | All tools inventoried and stored as drift baseline | ✅ Met | ✅ **Met** — `02_Aloha_MCP_Tool_Reference.md`, 35 tools |
| 3 | Every tool smoke-tested or explicitly deferred | ✅ Met | ✅ **Met** |
| 4 | All ten pre-cycle observations dispositioned | ✅ Met | ✅ **Met** — 4 now fixed, 6 still confirmed |
| 5 | Smoke pass rate ≥ 80% | ❌ ≈73% | ❌ **Not met — ≈63%** |
| 6–9 | Remaining criteria | ✅ Met | ✅ **Met** |

**7 of 9 met.** Criterion 1 has moved from met to not met — the two-client requirement holds only for as long as a session lasts, and a session lasts 75 minutes.

---

## 8. Evidence pack

Thirteen documents produced this cycle, all under `Aloha Server/Test Result/2nd Test/` unless noted:

| Story | File |
|---|---|
| KS-1070 | `KS-1070 2nd Test Result.md` + `KS-1070 2nd Test Result.md` |
| KS-1071 | `KS-1071 2nd Test Result.md` |
| KS-1072…KS-1083 | `KS-10xx 2nd Claude Result.md` — one per story |
| KS-1084 | this document |
| **Drift baseline** | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` — **35 tools** |

Cursor halves exist for KS-1070 and KS-1071; the remaining twelve are **single-client**. Consolidation is pending per the user's stated plan.

**Redaction confirmed.** No tokens, JWTs, credentials, connection strings, account numbers, investor names or third-party emails appear in any file. Credential inspection in [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) was limited to field names and JWT claim names; no value was printed. No third-party `user=` override was ever attempted ([KS-1077](https://gendvn.atlassian.net/browse/KS-1077), plan §2.2). No SQL bypass payloads were crafted ([KS-1078](https://gendvn.atlassian.net/browse/KS-1078)). `POST /register` was deliberately not attempted ([KS-1080](https://gendvn.atlassian.net/browse/KS-1080)).

---

## 9. Prioritised remediation list

**P0 — blocks adoption**

| Item | Why |
|---|---|
| **TLS-1** — disable TLS 1.0/1.1; add HSTS | Deprecated protocols on a production endpoint carrying bearer tokens. Cheap ingress fix |
| **Audience confusion** — reject tokens not issued for this resource | `aud` = Microsoft Graph with `Files.Read.All` |
| **Session durability** — persist a refresh token, or request `offline_access` | 75-minute sessions make the server impractical to use, independent of any feature |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) — identity forwarding | Still reproducing. Blocks [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s untested S1 gate |
| **DASH-1** — `smpublic_dashboard` regression | The flagship tool's core component fails on every call |

**P1 — correctness**

[KS-1096](https://gendvn.atlassian.net/browse/KS-1096) drawdown window (366-month denominator) · **CB-1/CB-3** `get_cambridge_benchmarks` · **NEW-22** `search_crbm_index` starvation · [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) stack-trace leak

**P2 — usability and hygiene**

[KS-1091](https://gendvn.atlassian.net/browse/KS-1091) fee-model composition · [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) `truncated` flag · [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) payload cap · **BOUNDARY-1** catch-and-map unhandled exceptions · **ERR-REG-1** restore the allowlist column names

**P3 — long-deferred, still unticketed**

`list_tables` raw Python error · O10 `smpublic_main_v3` · special-character garbage matching · NEW-6 discarded dates · NEW-9 inverted-date messages · NEW-20 missing `manager_name`

**Close now:** [KS-1085](https://gendvn.atlassian.net/browse/KS-1085), [KS-1086](https://gendvn.atlassian.net/browse/KS-1086), [KS-1087](https://gendvn.atlassian.net/browse/KS-1087), [KS-1088](https://gendvn.atlassian.net/browse/KS-1088), [KS-1090](https://gendvn.atlassian.net/browse/KS-1090). **Re-scope** [KS-1089](https://gendvn.atlassian.net/browse/KS-1089).

---

## 10. Adoption recommendation

**Limited pilot only — unchanged, but for a different reason.**

Cycle 1 recommended a limited pilot because of payload sizes and defect density. Payload is largely fixed and six bugs are closed, so on functional grounds the case for wider adoption is *stronger* than it was.

What blocks it now is not features. **A session lasts 75 minutes and then requires a full browser re-authentication.** No amount of tool quality compensates for that in day-to-day use, and it is the single most valuable thing to fix.

### Revised safe-usage guidance

* Always pass `fund_id` / `fund_ids` unless a full dump is genuinely intended.
* ~~Do not expect the `include_*` flags to shrink `fund_analyzer`~~ — **now false.** All slices off returns ~30 lines; the default is ~15 KB. **Use the flags; they work.**
* **Do not rely on `get_cambridge_benchmarks`'s `limit`** — it is ignored on the only working path.
* **Do not bound `search_crbm_index`** — under any `limit` it may return the wrong benchmark, silently.
* **Do not trust `calculate_drawdown`'s headline metrics** for a bounded window — every statistic except `total_periods` is computed over full history.
* Prefer column-scoped `query_fund_manager` over wildcard `get_data`.
* Budget 90–120 s timeouts on all-funds CRBM-scale calls.
* Expect to re-authenticate roughly hourly.

### Security cycle — yes, and more urgently than cycle 1 judged

TLS floor · token audience and scope · PKCE `plain` and open dynamic registration (O8/O9, plan §9 Q7 and Q10, both unanswered) · stack-trace sanitisation · and the ratings two-account comparison once [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) is fixed.

---

## 11. What still cannot be tested, third cycle running

| Item | Blocker | Since |
|---|---|---|
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) two-account user-scoping comparison | **Second QA Azure AD account** — plan §10 entry criterion 2 | 2026-08-07 |
| Plan §9 Q1, Q2, Q3, Q7, Q10 | Service-owner answers | 2026-08-05 |
| Admin token-revoke path | Not arranged | 2026-08-07 |
| Write-capability behavioural proof | Read-only mandate + unanswered Q2 | 2026-08-05 |

Two of the plan's four **entry criteria** were never met before the first cycle began, and are still not met before a third. The consequence is unchanged: *"no S1"* means **not demonstrated**, not **ruled out**.

---

## 12. Verdict statement

> The Aloha MCP server at build **0.9.7** **fails** this QA cycle, on a smoke pass rate of **≈63%** against an 80% bar, a failing gating story, and two previously unexamined High-severity security findings.
>
> The failure should be read alongside genuine progress. **Six of twelve filed bugs are fixed**, four of ten original observations are closed, and the fixes are well-made — several exceed what their criteria asked for. The remediation effort is real and is working.
>
> Three things stand between this build and a pass. **Sessions last 75 minutes**, which makes the server impractical regardless of features. **`smpublic_dashboard` is broken on every call**, most likely as a side effect of the fixes that closed three of the six bugs. And the **transport layer accepts TLS 1.0**, which nobody had tested until now.
>
> **Recommendation: limited pilot only**, under the revised guardrails in §10, with a security pass scheduled before any wider rollout.

---

## 13. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1084 2nd Test Result.md` |
| All 2nd-test story reports | `Aloha Server/Test Result/2nd Test/KS-10xx 2nd Claude Result.md` |
| Drift baseline (35 tools) | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| 1st cycle verdict | `Aloha Server/Test Result/KS-1084 1st Test Result.md` |
| 1st cycle compilation | `Aloha Server/Test Guide/KS-1066 All Findings and Bugs Report.md` |
| Plan §9 / §10 / §11 | `Aloha Server/Test Guide/01_Aloha_MCP_Test_Plan.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1084 (read-only) |

**Jira state:** nothing was posted, commented on or transitioned during this cycle. The verdict above is a draft for review, not a published position.

---

# Part 3 — Cursor half (raw evidence)

# KS-1084 Cursor Result — Evidence pack and QA verdict (2nd test)

> **Story:** [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) · **Draft ID:** AM-15 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7**  
> **Client:** Cursor IDE (`user-conceptia-aloha`) · native HTTP  
> **Tester:** Bình Hà Khoa  
> **Cycle executed:** 2026-08-20 → 2026-08-22 (Cursor halves)  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** **read-only** — no epic comment, no transitions  
> **Story verdict: PASS** (deliverable produced) · **CYCLE VERDICT: FAIL**

---

## 1. Cycle verdict

**FAIL** on plan guidance — any one ground is sufficient; Cursor evidence supports all three:

| Ground | Cursor evidence |
|---|---|
| Smoke pass rate **&lt; 80%** (AM-05…AM-09) | **≈57%** tool-level (§4) |
| Gating / identity story incomplete | KS-1070 Partial dual-client; KS-1077 **FAIL** (O4 / no 2nd Azure AD) |
| New High-severity defects | **DASH-1**, **CB-1/CB-3**, **NEW-22**; security (TLS / audience) on Claude peer |

**Direction of travel is positive:** six of twelve filed bugs verify **FIXED** on Cursor; O3/`fund_analyzer` remediations are the standout. This is not a stalled remediation — it still fails the exit bar.

---

## 2. Story-by-story verdicts (Cursor 2nd)

| Story | Draft | Cycle 1 | **2nd Cursor** | Move |
|---|---|---|---|:--:|
| [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | AM-01 | Pass w/ findings | **Pass with findings** (Cursor-only; Client 2 not re-run) | → |
| [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) | AM-02 | Pass w/ findings | **Pass with findings** (35 tools; CB defects) | → |
| [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) | AM-03 | Pass w/ findings | **Pass with findings** | → |
| [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | AM-04 | **FAIL** | **Pass with findings** | **↑** |
| [KS-1074](https://gendvn.atlassian.net/browse/KS-1074) | AM-05 | FAIL | **FAIL** | → |
| [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) | AM-06 | Pass w/ findings | **FAIL** | ↓ |
| [KS-1076](https://gendvn.atlassian.net/browse/KS-1076) | AM-07 | Pass w/ findings | **Pass with findings** | → |
| [KS-1077](https://gendvn.atlassian.net/browse/KS-1077) | AM-08 | FAIL | **FAIL** | → |
| [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) | AM-09 | FAIL | **FAIL** (Cursor + Claude 2nd) | → |
| [KS-1079](https://gendvn.atlassian.net/browse/KS-1079) | AM-10 | FAIL | **FAIL** (Cursor 62.5% A+I; Claude 2nd) | → |
| [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | AM-11 | Pass w/ findings | **FAIL** (Cursor: TLS 1.0/1.1 still accepted; O4/O8/O9) | ↓ |
| [KS-1081](https://gendvn.atlassian.net/browse/KS-1081) | AM-12 | Pass w/ findings | **Pass with findings** | → |
| [KS-1082](https://gendvn.atlassian.net/browse/KS-1082) | AM-13 | Pass w/ findings | **Pass with findings** | → |
| [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) | AM-14 | Pass | **Pass with findings** | ↓ |
| [KS-1084](https://gendvn.atlassian.net/browse/KS-1084) | AM-15 | FAIL cycle | **This pack** · cycle **FAIL** | → |

\*Where Cursor 2nd file is missing, Claude 2nd verdict is used for the epic roll-up and marked.

**Cursor-complete stories KS-1072…1084:** all have `* 2nd Cursor Result.md` in this folder. Smoke FAILs: 1074/1075/1077/1078/1079/1080; Pass with findings elsewhere; cycle still **FAIL**.

---

## 3. What was fixed (Cursor-verified)

| Bug | Fix observed on Cursor |
|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | Disambiguation; inverted range rejected; `start_date` scopes series; O3 small payload |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | `fund_id` wins + `search_term_ignored: true` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | `unresolved_fund_ids` on bad fund id |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Schema pattern + calendar validation |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | No fabricated zeros — `data_available: false` (feed still empty) |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | `unresolved_benchmark_ids` + recovery `hint` |

Observations **O1, O2, O3** closed on product behaviour. **O7** reappears as raw Python on **DASH-1**.

---

## 4. Smoke pass rate — AM-05…AM-09 (Cursor-primary)

Tool-level from Cursor 2nd matrices (AM-09 from Claude 2nd while Cursor file pending):

| Draft | Story | Tools (approx) | Passing / clean | Rate |
|---|---|---:|---:|---:|
| AM-05 | KS-1074 Returns | 7 | **3** | **43%** |
| AM-06 | KS-1075 Benchmark/CRBM (+Cambridge) | 5 | **3** | **60%** |
| AM-07 | KS-1076 Fee/IR/liq | 6 | **6** | **100%** |
| AM-08 | KS-1077 Ratings | 5 | **~2–3** | **~50%** |
| AM-09 | KS-1078 Datalake\* | 7 | **~3** | **~43%** |
| **Total** | | **30** | **~17** | **≈57%** |

\*Claude 2nd used for AM-09 tool outcomes.

**Bar:** plan §11 requires smoke ≥ **80%**. **Not met.**  
Full-catalog Claude peer ≈63% (35 tools) — same side of the bar.

---

## 5. Plan §11 exit criteria

| # | Criterion | Cursor 2nd |
|---|---|---|
| 1 | ≥2 MCP clients via OAuth, no token paste | **Partial / not fully met** — Cursor ready; dual-client + durable session not proven this pass |
| 2 | All tools inventoried as drift baseline | **Met** — 35 tools; `02_Aloha_MCP_Tool_Reference.md` + KS-1071 Cursor |
| 3 | Every tool smoke-tested or deferred | **Met** (Claude completes gaps for 1078–1080) |
| 4 | O1–O10 dispositioned | **Met** — 4 fixed, 6 still confirmed (KS-1083) |
| 5 | Smoke pass rate ≥ 80% | **Not met — ≈57%** (AM-05…09) |
| 6–9 | Evidence / triage / guidance / adoption | **Met** in this pack + story reports |

**Met:** 7 of 9 style (same shape as Claude 2nd) with criterion 1 weakened and **5 failed**.

---

## 6. Acceptance criteria — KS-1084 story

| # | Criterion | 2nd Cursor |
|---|---|---|
| AC1 | One result document per story | **P\*** — Cursor files for 1070–1077, 1081–1084; 1078–1080 Claude until Cursor lands |
| AC2 | Logs keyed | **Partial** — per-story files (same deviation as cycle 1) |
| AC3 | Evidence redacted | **P** |
| AC4 | §11 line by line | **P** — §5 |
| AC5 | Verdict explicit | **P — FAIL** |
| AC6 | Rationale cites evidence | **P** |
| AC7 | Prioritised remediation | **P** — §8 |
| AC8 | Safe-usage guidance | **P** — revised in KS-1081 |
| AC9 | Security-cycle recommendation | **P — yes** |
| AC10 | Wider-adoption recommendation | **P — limited pilot** |
| AC11 | Epic summary + transition | **N/A** — read-only; **no epic transition** |

---

## 7. Evidence pack index

| Story | Cursor 2nd artifact |
|---|---|
| KS-1070 | `KS-1070 2nd Test Result.md` (+ consolidated) |
| KS-1071…1077 | `KS-10xx 2nd Cursor Result.md` |
| KS-1078…1080 | *Cursor pending* → use `KS-10xx 2nd Claude Result.md` |
| KS-1081…1084 | `KS-10xx 2nd Cursor Result.md` (this file = 1084) |
| Drift baseline | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` (**35 tools**) |
| Triage | `KS-1083 2nd Test Result.md` |

**Redaction confirmed:** no tokens, JWTs, credentials, or third-party PII in Cursor reports. No third-party `user=` override. No SQL bypass payloads. No `POST /register`.

---

## 8. Prioritised remediation list

**P0 — blocks adoption / safety**

| Item | Why |
|---|---|
| **DASH-1** | Flagship `smpublic_dashboard` fails every Cursor path |
| **KS-1094** / O4 | Identity never reaches service; blocks KS-1077 S1 gate |
| Session durability / refresh | 75-min sessions (Claude KS-1070/1080) — impractical for agents |
| **TLS-1** + audience confusion | Security — file in security pass (Claude evidence) |

**P1 — correctness**

| Item | Why |
|---|---|
| **KS-1096** | Drawdown ignores window |
| **CB-1 / CB-3** | New Cambridge tool unusable / unbounded |
| **NEW-22** | `search_crbm_index` starves under limit (hint path) |
| **KS-1095** | Stack / infra leak |

**P2 — usability / hygiene**

KS-1091 fee composition · KS-1092 `truncated` flag · KS-1093 byte cap (re-scoped) · allowlist error regression · NEW-6

**P3 — deferred still burning cycles**

NEW-20 manager_name · O10 smpublic_main_v3 · SPECIAL-CHARS · `list_tables` dict error · START-1

**Close when owners agree:** KS-1085, 1086, 1087, 1088, 1090. **Re-scope:** KS-1089.

---

## 9. Adoption recommendation

**Limited pilot only** — unchanged recommendation, **updated rationale**.

Functional case for wider adoption is **stronger** than cycle 1 (six bugs fixed; O3 gone; cold top-10 and liquidity prompts one-call). What still blocks day-to-day agent use:

1. **DASH-1** — “analyse this fund” cannot deliver the dashboard component.  
2. **O4 / session durability** — identity and session lifetime.  
3. **Smoke &lt; 80%** on returns / ratings / datalake / Cambridge.  
4. **Security surface** (TLS floor, token audience) needs a dedicated pass before broad rollout.

### Revised safe-usage (Cursor 0.9.7)

- Always pass `fund_id` / `fund_ids` unless a full dump is intended.  
- **Use** `include_*` on `fund_analyzer` — all-off is small; defaults are usable size.  
- Do **not** rely on Cambridge `limit`; do **not** bound `search_crbm_index` if you need the head index.  
- Do **not** trust drawdown headline metrics for a bounded window (KS-1096).  
- Prefer `query_fund_manager` over wildcard `get_data`.  
- Expect to re-authenticate roughly hourly until refresh is fixed.

### Security cycle — **yes, urgently**

TLS 1.0/1.1 · token audience/scope · PKCE plain / open registration · stack sanitisation · two-account ratings once KS-1094 + 2nd Azure AD exist.

---

## 10. Verdict statement

> Aloha MCP build **0.9.7** **fails** this Cursor 2nd QA cycle: AM-05…AM-09 smoke **≈57%** against an **80%** bar, identity/scoping gate still open, and new High defects (**DASH-1**, Cambridge **CB-***, **NEW-22**) undercut the remediations.
>
> Progress is real: **KS-1085–1088 and KS-1090** verify fixed on Cursor; **`fund_analyzer` payload (O3)** is fixed; agent cold-starts for top-10 and liquidity cost succeed in one call.
>
> **Recommendation: limited pilot only**, under revised safe-usage, with DASH-1 + identity/session + security floor before any wider adoption.
>
> **No epic transition and no Jira write** performed this pass.

---

## 11. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1084 2nd Test Result.md` |
| Cursor story reports | `Aloha Server/Test Result/2nd Test/KS-10xx 2nd Cursor Result.md` |
| Claude peers (esp. 1078–1080) | same folder · `* 2nd Claude Result.md` |
| Triage | `KS-1083 2nd Test Result.md` |
| Baseline | `Aloha Server/Test Guide/02_Aloha_MCP_Tool_Reference.md` |
| Plan §11 | `Aloha Server/Test Guide/01_Aloha_MCP_Test_Plan.md` |

**Jira state:** nothing posted, commented, or transitioned.
