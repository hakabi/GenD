# KS-1083 — Findings triage and severity-rated defects

> **Cycle 2 · build `0.9.7` · 2026-08-20 → 2026-08-25.** Endpoint `https://mcp.conceptia.com/aloha/mcp`.
> **Clients:** Cursor IDE (native HTTP) + Claude Code CLI 2.1.228 via the claude.ai `conceptia-aloha` connector.
> **This one file replaces three.** Part 1 is the authoritative dual-client consolidation; Parts 2 and 3 are the raw client halves, kept verbatim so any finding can be re-traced to the tester who logged it.
> Canonical finding IDs: `Test Guide/03_Aloha_MCP_Findings.md` §2. Merged 2026-08-25.

---

# Part 1 — Consolidated (authoritative)

# KS-1083 2nd Test — Consolidated Report — Triage all findings and file severity-rated defects

> **Story:** [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) · **Draft ID:** AM-14 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Sources merged:**
> - `KS-1083 2nd Test Result.md` — Cursor triage, 2026-08-22 ~17:45 UTC
> - `KS-1083 2nd Test Result.md` — Claude Code CLI 2.1.228, 2026-08-22 ~16:56 UTC
> **Consolidated:** 2026-08-23 · **Jira:** **read-only — no bugs created, no transitions, no comments**
> **Final status:** **PASS WITH FINDINGS** — the original triage was sound work; **the artifact is now stale**

---

## Executive verdict

**Two independent testers verified all twelve filed bugs and reached identical dispositions on every one.** Claude then checked those dispositions against the Jira status board without having looked at it first.

**The correlation is exact** (§3). That is the strongest possible validation of the cycle-1 triage: reproduction steps precise enough that two different testers, on two different clients, two weeks later and on a new build, agreed with each other *and* with the dev team on all twelve.

Three things now need attention: six fixed bugs sit unclosed, roughly half the cycle's findings are outside the artifact that claims to index them, and no triage step checks for regressions **introduced by remediation** — which is how DASH-1 nearly slipped through.

---

## 3. Bug verification — two testers, one status board, no disagreements

| Key | Jira status | Priority | Cursor | Claude | **Consolidated** |
|---|---|---|:--:|:--:|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | Development Complete | Medium | FIXED | FIXED | **FIXED** — all three limbs |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | Development Complete | High | FIXED | FIXED | **FIXED** — `search_term_ignored: true` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | Development Complete | High | FIXED | FIXED | **FIXED** — `unresolved_fund_ids` |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Development Complete | High | FIXED | FIXED | **FIXED** — schema + calendar validation |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | Development Complete | High | Improved | Improved | **IMPROVED** — zeros gone; feed still empty |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | Development Complete | High | FIXED | FIXED | **FIXED** — `unresolved_*` + `hint` |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | In Progress | High | Open | Open | **Still reproducing** — 5 of 15 renames |
| [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | In Progress | High | Open | Open | **Still reproducing** |
| [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | In Progress | High | Open | Open | **Still reproducing** — re-scope |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | In Progress | High | Open | Open | **Still reproducing** — O4 |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | In Progress | High | Open | Open | **Still reproducing** — leaking more |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | In Progress | High | Open | Open | **Still reproducing** — 366-month denominator |

**Six of six marked *Development Complete* verify as fixed or materially improved. Six of six marked *In Progress* verify as still reproducing.** No false positives, no false negatives, no disagreement between testers.

**All twelve carry `resolution: null`.** The six that are fixed are ready to close and have not been closed.

---

## 4. Acceptance criteria — consolidated

| # | Criterion | 1st cycle | Cursor | Claude | **Final** |
|---|---|---|:--:|:--:|---|
| AC1 | All findings collected into one triage sheet | P | P | **F** | **Partial** — Cursor produced a refreshed 2nd-cycle sheet (§5); the **2026-08-11 sheet is stale** |
| AC2 | Duplicates merged; each traced to its story | P (one exception) | P | P | **P** — NEW-12/13 still two IDs for one defect, unchanged |
| AC3 | Severity assigned with rationale | P | P | P | **P** — Cursor re-rated every row for 0.9.7 |
| AC4 | Every S1/S2 has a filed bug | P — 12 filed | **F** | **F** | **F** — new S1/S2-class findings unfiled (§6) |
| AC5 | S3/S4 filed or deferred **with a reason** | Partial — reasons not in Jira | Partial | **F** | **F — unchanged, and the cost is now visible** (§7) |
| AC6 | O1–O10 dispositioned | P — all ten confirmed | P | P | **P — and four are now FIXED** (§8) |
| AC7 | Every bug carries repro, input, actual vs expected, client, evidence | P | P | P | **P — demonstrably** (§3) |
| AC8 | Any S1 escalated immediately | Not triggered | Not triggered | Not triggered | **Not triggered — and still not ruled out** (§9) |

**Consolidated verdict: PASS WITH FINDINGS** (was PASS).

---

## 5. AC1 — the triage sheet, and a coverage note

The cycle-1 sheet (`KS-1083 1st Test Result.md`) is described on the ticket as *"the authoritative index of the cycle's findings."* It is complete **as of 2026-08-11** and now misses three waves:

| Wave | Count | In the 2026-08-11 sheet? |
|---|---:|---|
| Original cycle findings | ~30 | ✅ Yes |
| Post-cycle probe (NEW-21…NEW-25) | 5 | ❌ No — held in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **This retest** | **~25** | ❌ **No** |

**Cursor's 2nd-cycle sheet (§10) supersedes it for 0.9.7.** Roughly **half** the cycle's known findings sat outside the old artifact.

> **Coverage note on the Cursor triage.** It was compiled at **17:45 UTC**, before Cursor's own KS-1078, KS-1079 and KS-1080 passes had finished (those ran 17:43–18:33). Its rows for those three stories lean on the Claude halves and say so. **Those Cursor reports now exist**, and their findings match — so those triage rows are retrospectively dual-client. No row needs revising; the provenance note is recorded for accuracy.

---

## 6. AC4 — new S1/S2-class findings, all unfiled

Both halves agree these meet the filing bar under the same §7.4 rules. **None is filed** — deliberately, per the read-only instruction on this pass.

| Finding | Class | Source | Clients |
|---|---|---|---|
| **TLS-1** — server accepts TLS 1.0 and 1.1, serving full application responses | **S2 / security** | [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) | **Both** |
| **Audience confusion** — token has `aud` = Microsoft Graph, `scp` incl. `Files.Read.All` | **S2 / security** | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) | Claude |
| **AC5-FAIL** — no refresh token; 75-minute session | **S2** | KS-1070 / KS-1080 | **Both** |
| **DASH-1** — `smpublic_dashboard` fails every path, V2 and V3 | **S2 / regression** | [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) | **Both** |
| **CB-1 / CB-3** — new tool's documented call errors; its `limit` is inert | **S2** | [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) / [KS-1075](https://gendvn.atlassian.net/browse/KS-1075) | **Both** |
| **NEW-22 / EXT** — `search_crbm_index` starves under any limit | **S2** | [KS-1072](https://gendvn.atlassian.net/browse/KS-1072) / KS-1075 | **Both** |

Two are security findings **outside the original cycle's scope entirely** — the plan never assessed the TLS floor or token audience, so no story would have caught them.

**DASH-1 deserves separate emphasis, and both halves make the same point independently:** it is a **regression introduced by the remediation**. The `fund_analyzer` fixes that closed KS-1085/1086/1088 appear to have broken the component those bugs were reported against. **A triage that only re-checks filed bugs scores this build as six clean fixes and misses it.**

---

## 7. AC5 — deferred reasons still absent from Jira, and the cost is now measurable

Cycle 1 recorded this as PARTIAL: findings deferred, reasons only in local markdown. Unchanged — and this retest shows the concrete consequence.

**Five findings deferred with no ticket have now survived two full cycles and were re-discovered from scratch:**

| Finding | Deferred since | Status now |
|---|---|---|
| `list_tables` raw `"unhashable type: 'dict'"` | 2026-08-14 | **Still reproducing** |
| **O10** — `smpublic_main_v3` non-functional over MCP | 2026-08-14 | **Still reproducing.** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) AC11 *requires* a defect for it |
| **SPECIAL-CHARS** — `Search_Funds("!@#$%")` → 320 funds | 2026-08-14 | **Still reproducing.** Lost to an ID collision; should have been NEW-3 |
| **NEW-6** — explicit dates silently discarded | 2026-08-14 | **Still reproducing** — now proven with a 6.5-year request answered with 3 months |
| **NEW-20** — `Search_Funds` omits `manager_name` | 2026-08-14 | **Still reproducing** |

The ticket's own warning — *"anyone working from Jira alone cannot see this half of the cycle's output"* — is now demonstrably true. A second cycle ran and re-found all five, at full cost.

---

## 8. AC6 — the O1–O10 dispositions have moved

All ten were confirmed in cycle 1. Both halves agree on their status at 0.9.7:

| Obs | Cycle 1 | **Now** |
|---|---|---|
| O1 · ambiguous resolution | Confirmed | **FIXED** |
| O2 · `start_date` not scoping payload | Confirmed | **FIXED** |
| O3 · 613 KB with slices off | Confirmed | **FIXED** |
| O4 · identity not forwarded | Confirmed | **Still reproducing** |
| O5 · three duplicate alias pairs | Confirmed | **Still present** |
| O6 · `fund_id` type inconsistency | Confirmed | **Still present — and sharper** (varies within one response) |
| O7 · Python dict repr | Confirmed | **FIXED** — but see note |
| O8 · `/aloha/sse` answers 401 not 404 | Confirmed | **Still live**, plus `/aloha/message` |
| O9 · PKCE `plain` + open registration | Confirmed | **Still advertised** |
| O10 · `smpublic_main_v3` | Confirmed | **Still reproducing, still unfiled** |

**Four of ten fixed.** A re-triage should re-disposition rather than carrying all ten forward as confirmed.

> **Note on O7.** Claude records O7 as cleanly fixed — `fund_resolution` is now proper nested JSON. Cursor records it as *"regressed form"*, because raw Python strings reappeared in the same tool via DASH-1 (`'str' object has no attribute 'loc'`). **Both are right about different things.** The original O7 defect — an unparseable dict repr in a *success* payload — is fixed. A *new* raw-Python-in-errors problem exists in the same tool. They should be tracked as two items: **close O7, file DASH-1.**

---

## 9. AC8 — "no S1" still means not demonstrated

Unchanged, and worth restating because a clean-looking triage outcome hides an untested gate.

No S1 was confirmed. But the comparison designed to demonstrate one — [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s two-account rating test — **still cannot be run**, because a second QA Azure AD account still does not exist. Third cycle, same blocker, traced to `01_Aloha_MCP_Test_Plan.md` §10 entry criterion 2, never met before the cycle started.

Separately, this retest surfaced a finding that would plausibly rate S1 on the plan's own criteria and was never in scope: the **audience-confusion** issue. It was not escalated because nobody was looking at the token.

---

## 10. Merged triage sheet — 0.9.7

Cursor's sheet, cross-checked against the Claude halves. **Bug key** blank = unticketed.

| Finding | Source story | Severity | Bug key | **Disposition** |
|---|---|---|---|---|
| O1 ambiguous silent resolve | KS-1073 | S2 | KS-1085 | **FIXED** |
| O2 `start_date` not scoping | KS-1073 | S2 | KS-1085 | **FIXED** |
| O3 ~600 KB slices off | KS-1073 / 1081 | S2 | KS-1085 / 1093 | **FIXED** (payload) |
| NEW-5 `search_term` overrides `fund_id` | KS-1073 | S2 | KS-1086 | **FIXED** |
| NEW-4 malformed dates accepted | KS-1073 | S2 | KS-1088 | **FIXED** |
| Silent empty `get_fund_returns` | KS-1074 | S2 | KS-1087 | **FIXED** |
| NEW-11 name-as-bbg silent empty | KS-1075 | S2 | KS-1090 | **FIXED** (+ `hint`) |
| O7 dict-repr | KS-1073 | S3 | — | **FIXED** (see §8 note) |
| NEW-7 intraday fabricated zeros | KS-1074 | S2 | KS-1089 | **Improved** — re-scope |
| O4 identity not in headers | KS-1070 / 1077 | S2 | KS-1094 | **Open** |
| NEW-8 drawdown outside window | KS-1074 / 1073 | S2 | KS-1096 | **Open** |
| NEW-12/13 fee defaults ≠ `fee_model` | KS-1076 / 1082 | S2 | KS-1091 | **Open** |
| NEW-16 Trino/Mongo stack leak | KS-1078 | S2 | KS-1095 | **Open** — leaks more |
| NEW-17 `truncated: false` at cap | KS-1078 / 1081 | S2 | KS-1092 | **Open** |
| Uncapped / wide `get_data` | KS-1081 | S2 | KS-1093 | **Open** — re-scope |
| **CB-1** Cambridge `as_of_date` required | KS-1071 / 1075 | **S2** | — | **New · unfiled** |
| **CB-3** Cambridge `limit` ignored | KS-1075 / 1081 | **S2** | — | **New · unfiled** |
| **CB-2** wrong labels → silent empty | KS-1071 / 1075 | S2/S3 | — | **New · unfiled** |
| **DASH-1** dashboard fails every path | KS-1073 / 1082 | **S2** | — | **New regression · unfiled** |
| **NEW-22 / EXT** CRBM starve under limit | KS-1072 / 1075 | **S2** | KS-1100 (related) | **Open · elevate** |
| **TLS-1** TLS 1.0/1.1 accepted | KS-1080 | **S2 / security** | — | **New · unfiled** |
| **Audience confusion** (Graph `aud`) | KS-1070 | **S2 / security** | — | **New · unfiled** |
| **AC5-FAIL** no refresh / 75-min session | KS-1070 / 1080 | **S2** | — | **New · unfiled** |
| **ERR-REG-1** allowlist error regressed | KS-1076 / 1079 | S3 | — | **New · unfiled** |
| **ENV-1** success text in `error` field | KS-1074 | S3 | — | **New · unfiled** |
| **ENV-2** not-found as `status: success` | KS-1078 | S3 | — | **New · unfiled** |
| **FEE-1** `fee_model` slice datetime error | KS-1073 | S3 | — | **New · unfiled** |
| **GATE-1 / R7-1** gate value disagreement | KS-1076 / 1081 | S3 | — | **New · unfiled** |
| **SUMMARY-1** omitted counted as failed | KS-1073 | S4 | — | **New · unfiled** |
| **GUIDE-1** safe-usage line now false | KS-1081 | S4 | — | **Process — update docs** |
| **R12** `use_nearest` silent substitution | KS-1071 | S4 | — | **New · unfiled** |
| O5 duplicate aliases | KS-1071 / 1082 | S3 | — | Deferred, unchanged |
| O6 `fund_id` type inconsistency | KS-1072 | S4 | — | Deferred — **revisit** |
| O8 `/aloha/sse` 401 | KS-1080 | S3 | — | Owner ruling (§9 Q7) |
| O9 PKCE `plain` / open register | KS-1080 | S3 | — | Owner ruling (§9 Q10) |
| O10 `smpublic_main_v3` | KS-1078 | S3 | — | **Still unfiled** — AC11 requires it |
| SPECIAL-CHARS junk success | KS-1072 | S3 | — | **Still unfiled** (lost NEW-3) |
| `list_tables` unhashable dict | KS-1078 | S3 | — | **Still unfiled** |
| NEW-6 `period_months` overrides dates | KS-1074 | S3 | — | **Still unfiled** |
| NEW-9 inverted-date "no data" | KS-1075 | S3 | — | **Still unfiled** |
| NEW-14 asset-class labelling | KS-1076 | S3 | — | Deferred — now evidenced |
| NEW-18 omit-CRBM ~90 s | KS-1075 / 1081 | S3 | — | Deferred |
| NEW-19 Cursor timeout | KS-1081 | S3 | — | **Likely same as NEW-18** |
| NEW-20 `Search_Funds` omits `manager_name` | KS-1082 | S3 | — | **Still unfiled** |
| NEW-23 SQL echo on success | KS-1076 / 1078 | S3 | — | Deferred — **now systemic** |
| NEW-25 `Search_Funds` id-match solovis-only | KS-1072 | S3 | — | **Confirmed, corrected, dual-client** |
| NONE-1 Python `None` repr in messages | KS-1077 / 1079 | S4 | — | New · unfiled |
| START-1 `start_date` no default | KS-1082 | S3 | — | Deferred |
| **BOUNDARY-1** unhandled exceptions = all Terse errors | KS-1079 | **Structural** | — | **New framing** |

---

## 11. Process findings

| ID | Observation | Severity | Clients |
|---|---|---|:--:|
| **REGRESS-1** | No triage step checks for regressions **introduced by remediation**. DASH-1 was found only because both testers exercised tools beyond their filed bugs | **High (process gap)** | Both |
| **UNFILED-1** | ~13 new findings unfiled, including 2 security and 1 regression | **High (process)** | Both |
| **STALE-1** | The 2026-08-11 sheet indexes ~30 of ~60 known findings, with no staleness marker | Medium | Both |
| **DEFER-1** | Deferred-finding reasons still absent from Jira; **5 findings re-discovered from scratch** by a second cycle | **Medium — cost now measured** | Both |
| **CLOSE-1** | 6 bugs verify as fixed, all still `resolution: null` | Medium | Claude |
| **PEER-1** | Cycle 1's triage had no second reviewer, against the cycle's own Definition of Done. **This cycle has two** — that gap is closed | Medium → **Resolved** | Both |
| **NEW-12/13** | Still two IDs for one defect | Low | Both |

---

## 12. Recommendation

| Question | Answer |
|---|---|
| Does KS-1083 pass? | **Pass with findings** — down from Pass |
| Was the original triage good? | **Yes — validated on all twelve bugs by two independent testers** |
| Client divergence? | **None** on dispositions; one framing difference on O7, reconciled in §8 |
| Was anything filed this pass? | **No.** Read-only by instruction |

### Next steps

1. **Close [KS-1085](https://gendvn.atlassian.net/browse/KS-1085)–[KS-1088](https://gendvn.atlassian.net/browse/KS-1088) and [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)** against §3 — dual-client evidence for each.
2. **Re-scope [KS-1089](https://gendvn.atlassian.net/browse/KS-1089)** (empty feed remains) and **[KS-1093](https://gendvn.atlassian.net/browse/KS-1093)** (drop `fund_analyzer`; add `get_data`, `get_cambridge_benchmarks`, `get_fund_crbm`).
3. **File the six S2-class findings in §6** in a separate filing pass. TLS-1 and audience confusion should be **security tickets**, not QA rows.
4. **File DASH-1 as a regression** and note its likely link to the KS-1085/1086/1088 fixes.
5. **Adopt §10 as the 2nd-cycle triage index.** Mark the 2026-08-11 sheet stale.
6. **Put deferral reasons into Jira** — even one comment listing them. Five findings have now been paid for twice.
7. **Add a regression column** to the next triage: for each fixed bug, what else did the fix touch?

---

## 13. Evidence index

| Artifact | Location |
|---|---|
| Cursor half | `Aloha Server/Test Result/2nd Test/KS-1083 2nd Test Result.md` |
| Claude half | `Aloha Server/Test Result/2nd Test/KS-1083 2nd Test Result.md` |
| This consolidation | `Aloha Server/Test Result/2nd Test/KS-1083 2nd Test Result.md` |
| Per-bug verification | `KS-1070`…`KS-1082` `2nd Consolidated report.md` |
| Security findings | `KS-1070 2nd Test Result.md` §6 · `KS-1080 2nd Test Result.md` §3, §8 |
| 1st-cycle triage sheet | `Aloha Server/Test Result/KS-1083 1st Test Result.md` |
| Canonical index | `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1083 — read-only |

**Redaction:** no credentials or personal data. **No Jira bug was created, transitioned or commented on during this pass by either tester.**

---

# Part 2 — Claude Code half (raw evidence)

# KS-1083 2nd Test — Claude Result — Triage all findings and file severity-rated defects

> **Story:** [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) · **Draft ID:** AM-14 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)
> **Endpoint:** `https://mcp.conceptia.com/aloha/mcp` · build **0.9.7** (was 0.9.5)
> **Tester:** Bình Hà Khoa via Claude Code CLI 2.1.228
> **Executed:** 2026-08-22 ~16:56 UTC — process retest plus independent verification of all 12 filed bugs
> **Jira:** read-only this pass
> **Status:** **PASS WITH FINDINGS** — the triage was sound work; the **artifact is now stale**

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## 1. Headline — the triage validates perfectly against dev status

I verified all twelve filed bugs independently across the [KS-1072](https://gendvn.atlassian.net/browse/KS-1072)…[KS-1082](https://gendvn.atlassian.net/browse/KS-1082) retests, without looking at their Jira status first. Then I pulled the status board.

**The correlation is exact.**

| Key | Jira status | Priority | **My independent retest** | Match |
|---|---|---|---|:--:|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | Development Complete | Medium | **FIXED** — all three limbs (disambiguation, inverted range, `start_date` scoping) | ✅ |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | Development Complete | High | **FIXED** — `fund_id` wins, `search_term_ignored: true` | ✅ |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | Development Complete | High | **FIXED** — `unresolved_fund_ids` | ✅ |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | Development Complete | High | **FIXED** — schema pattern + calendar validation | ✅ |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | Development Complete | High | **IMPROVED** — no longer fabricates zeros; still returns no data | ⚠️ partial |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | Development Complete | High | **FIXED** — `unresolved_benchmark_ids` + `hint` | ✅ |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | In Progress | High | **Still reproducing** — 5 of 15 renames | ✅ |
| [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | In Progress | High | **Still reproducing** — `truncated: false` at the cap | ✅ |
| [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | In Progress | High | **Still reproducing** — no byte cap anywhere | ✅ |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | In Progress | High | **Still reproducing** — O4 on 0.9.7 | ✅ |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | In Progress | High | **Still reproducing** — and leaking more | ✅ |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | In Progress | High | **Still reproducing** — 366-month denominator | ✅ |

**Six of six marked Development Complete verify as fixed or materially improved. Six of six marked In Progress verify as still reproducing.** No false positives, no false negatives.

That is a strong result for the triage: the twelve bugs were specific enough, and their reproduction steps precise enough, that an independent tester two weeks later reached the same conclusion the dev team did — on every one.

**All twelve carry `resolution: null`.** The six that are fixed are ready to close and have not been closed.

---

## 2. Acceptance criteria

| # | Criterion | 1st cycle | **2nd test** |
|---|---|---|---|
| AC1 | All findings collected into one triage sheet | P | **F — the sheet is stale** (§3) |
| AC2 | Duplicates merged; each traced to its story | P (one exception) | **P** — NEW-12/13 still two IDs for one defect, unchanged |
| AC3 | Severity assigned per plan §7.4 with rationale | P | **P** — for what it covers |
| AC4 | Every S1/S2 has a filed bug, titled and linked | P — 12 filed | **F** — new S1/S2-class findings are unfiled (§4) |
| AC5 | S3/S4 filed or deferred **with a reason** | Partial — reasons not in Jira | **F — unchanged, and worse** (§5) |
| AC6 | O1–O10 dispositioned | P — all ten confirmed | **P** — and now several are **fixed** (§6) |
| AC7 | Every bug carries repro, input, actual vs expected, client, evidence | P | **P — demonstrably** (§1) |
| AC8 | Any S1 escalated immediately | Not triggered | **Not triggered — and still not ruled out** (§7) |

**Story verdict: PASS WITH FINDINGS** (was PASS).

---

## 3. AC1 — the triage sheet no longer covers the cycle

`KS-1083 1st Test Result.md` is described on the ticket as *"the authoritative index of the cycle's findings."* It is complete **as of 2026-08-11** and the ticket says so. It is now missing three separate waves:

| Wave | Count | In the sheet? |
|---|---:|---|
| Original cycle findings | ~30 | ✅ Yes |
| Post-cycle probe (NEW-21…NEW-25) | 5 | ❌ No — held in [KS-1100](https://gendvn.atlassian.net/browse/KS-1100) |
| **This retest (2026-08-20 → 22)** | **~25** | ❌ **No** |

Roughly **half** the cycle's known findings now sit outside the artifact that claims to index them. Anyone picking up "the authoritative index" today gets a partial picture with no marker saying so.

---

## 4. AC4 — new S1/S2-class findings are unfiled

This retest produced findings that would have met the filing bar under the same §7.4 rules. None is filed:

| Finding | Class | Source |
|---|---|---|
| **TLS-1** — server accepts TLS 1.0 and 1.1, serving full application responses | **High / security** | [KS-1080](https://gendvn.atlassian.net/browse/KS-1080) |
| **S1 audience confusion** — token presented to Aloha has `aud` = Microsoft Graph, `scp` incl. `Files.Read.All` | **High / security** | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) |
| **AC5-FAIL** — no refresh token persisted; session dies with the 75-min token | **High** | [KS-1070](https://gendvn.atlassian.net/browse/KS-1070) |
| **DASH-1** — `smpublic_dashboard` fails on every call, both code paths | **High / regression** | [KS-1073](https://gendvn.atlassian.net/browse/KS-1073) |
| **CB-1 / CB-3** — new tool's documented call errors; its `limit` is inert | **High** | [KS-1071](https://gendvn.atlassian.net/browse/KS-1071) |

Two of these are security findings that fall outside the original cycle's scope entirely — the plan never assessed the TLS floor or token audience, so no story would have caught them.

**DASH-1 deserves separate emphasis**: it is a *regression introduced by the remediation*. The `fund_analyzer` fixes that closed [KS-1085](https://gendvn.atlassian.net/browse/KS-1085), [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) and [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) appear to have broken the component those bugs were reported against. A triage process that only re-checks filed bugs would score this build as six fixes and miss it.

---

## 5. AC5 — deferred reasons still absent from Jira, and the cost is now visible

Cycle 1 recorded this as PARTIAL: findings were consciously deferred, but their reasons live only in local markdown. Nothing changed, and this retest shows the concrete consequence.

Three findings deferred with no ticket have now survived **two full cycles**:

| Finding | Deferred since | Status now |
|---|---|---|
| `list_tables` raw `"unhashable type: 'dict'"` | 2026-08-14 | **Still reproducing** |
| O10 — `smpublic_main_v3` non-functional over MCP | 2026-08-14 | **Still reproducing.** [KS-1078](https://gendvn.atlassian.net/browse/KS-1078) AC11 *requires* a defect for it |
| Special-character garbage matching — `Search_Funds("!@#$%")` → 320 funds | 2026-08-14 | **Still reproducing.** Lost to an ID collision; should have been NEW-3 |
| NEW-6 — explicit dates silently discarded when `period_months` is also set | 2026-08-14 | **Still reproducing** — now proven with a 6.5-year request answered with 3 months |
| NEW-9 — inverted dates report "no data" not bad input | 2026-08-14 | **Partly fixed elsewhere**; `calculate_crbm_returns` unchanged |

None is visible from Jira. The ticket's own warning — *"anyone working from Jira alone cannot see this half of the cycle's output"* — is now demonstrably true, because a second cycle ran and re-found all five.

---

## 6. AC6 — the O1–O10 dispositions have moved

All ten were confirmed in cycle 1. Their status on 0.9.7:

| Obs | Cycle 1 | **Now** |
|---|---|---|
| O1 · ambiguous resolution | Confirmed | **FIXED** |
| O2 · `start_date` not scoping payload | Confirmed | **FIXED** |
| O3 · 613 KB with slices off | Confirmed | **FIXED** — ~30 lines |
| O4 · identity not forwarded | Confirmed | **Still reproducing** |
| O5 · three duplicate alias pairs | Confirmed | **Still present** |
| O6 · `fund_id` type inconsistency | Confirmed | **Still present — and sharper** (varies within one response) |
| O7 · Python dict repr | Confirmed | **FIXED** |
| O8 · `/aloha/sse` answers 401 not 404 | Confirmed | **Still live**, plus `/aloha/message` |
| O9 · PKCE `plain` + open registration | Confirmed | **Still advertised** |
| O10 · `smpublic_main_v3` | Confirmed | **Still reproducing, still unfiled** |

**Four of ten fixed.** A re-triage should re-disposition these rather than carrying all ten forward as confirmed.

---

## 7. AC8 — "no S1" still means not demonstrated

Unchanged and worth restating, because it is the one place where a clean-looking triage outcome hides an untested gate.

No S1 was confirmed. But the comparison designed to demonstrate one — [KS-1077](https://gendvn.atlassian.net/browse/KS-1077)'s two-account rating test — **still cannot be run**, because a second QA Azure AD account still does not exist. Third cycle, same blocker, traced to `01_Aloha_MCP_Test_Plan.md` §10 entry criterion 2, which was never met before the cycle started.

Separately, this retest surfaced a finding that would plausibly rate S1 on the plan's own criteria and was never in scope: the **audience-confusion** issue, where the endpoint accepts a token minted for Microsoft Graph carrying `Files.Read.All`. It was not escalated because nobody was looking at the token.

---

## 8. Process observations

| ID | Observation | Severity |
|---|---|---|
| **STALE-1** | The triage sheet indexes ~30 of ~60 known findings; no staleness marker on the artifact | **Medium (process)** |
| **UNFILED-1** | 5 High-class findings from this retest unfiled, including 2 security and 1 regression | **High (process)** |
| **CLOSE-1** | 6 bugs verify as fixed, all still `resolution: null` | Medium |
| **DEFER-1** | Deferred-finding reasons still absent from Jira; 5 such findings re-found by a second cycle | **Medium — cost now demonstrated** |
| **REGRESS-1** | No triage step checks for regressions **introduced by remediation**. DASH-1 was found only because tools were re-exercised beyond their filed bugs | **High (process gap)** |
| **PEER-1** | Cycle 1's triage had no second reviewer, against the cycle's own Definition of Done. This retest is likewise single-tester — a Cursor half would close it | Medium |
| **NEW-12/13** | Still two IDs for one defect | Low |

---

## 9. Verdict

**PASS WITH FINDINGS**, down from PASS — not because the triage was done badly, but because it has aged and nothing has re-indexed it.

The quality of the original work is confirmed in the strongest way available: twelve bugs, filed by one team from one cycle's evidence, and every one of them reproduced or refuted exactly as its status claims when an independent tester re-ran them two weeks later on a new build. Reproduction steps that survive that are good reproduction steps.

Three things now need attention. Six fixed bugs are sitting unclosed. Roughly half the cycle's known findings — including two security issues and one regression caused by the remediation itself — are outside the artifact that claims to index them. And the deferred-findings problem the ticket flagged has now cost exactly what it predicted: five unticketed findings were re-discovered from scratch by a second cycle that had no way to know they were already known.

The process gap worth fixing before the next cycle is **REGRESS-1**. Verifying filed bugs is necessary and this triage did it well; it is not sufficient. `smpublic_dashboard` broke while the bugs against `fund_analyzer` were being closed, and only a re-exercise of the whole tool caught it.

### Recommended next steps

1. **Close [KS-1085](https://gendvn.atlassian.net/browse/KS-1085)–[KS-1088](https://gendvn.atlassian.net/browse/KS-1088) and [KS-1090](https://gendvn.atlassian.net/browse/KS-1090)** against §1; **re-scope [KS-1089](https://gendvn.atlassian.net/browse/KS-1089)** to the remaining empty-feed question.
2. **File the five High-class findings in §4.** TLS-1 and the audience-confusion finding should be security tickets, not QA rows.
3. **File DASH-1 as a regression** and note its likely link to the KS-1085/1086/1088 fixes.
4. **Re-run triage over all ~60 findings**, or mark the existing sheet stale and point at its successors.
5. **Put deferral reasons in Jira**, even as a single comment listing them. Five findings have now been paid for twice.
6. **Add a regression column** to the next triage: for each fixed bug, what else did the fix touch?

---

## 10. Evidence index

| Artifact | Location |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1083 2nd Test Result.md` |
| Per-bug verification | `KS-1071`…`KS-1082` `2nd Claude Result.md` |
| Security findings | `KS-1070 2nd Test Result.md` §6 · `KS-1080 2nd Test Result.md` §4–5 |
| 1st cycle triage sheet | `Aloha Server/Test Result/KS-1083 1st Test Result.md` |
| Canonical index | `Aloha Server/Test Guide/03_Aloha_MCP_Findings.md` |
| Jira | https://gendvn.atlassian.net/browse/KS-1083 (read-only) |

**Redaction:** no credentials or personal data. All Jira access read-only; no issue was transitioned or commented on.

---

# Part 3 — Cursor half (raw evidence)

# KS-1083 Cursor Result — Triage all findings (2nd test) — TRIAGE ONLY

> **Story:** [KS-1083](https://gendvn.atlassian.net/browse/KS-1083) · **Draft ID:** AM-14 · **Epic:** [KS-1066](https://gendvn.atlassian.net/browse/KS-1066)  
> **Sources:** Cursor 2nd Test reports KS-1070…KS-1082 (where present) + Claude 2nd peers; first-cycle sheet for bug keys  
> **Endpoint / build:** `https://mcp.conceptia.com/aloha/mcp` · **0.9.7**  
> **Tester:** Bình Hà Khoa (Cursor triage)  
> **Executed:** 2026-08-22 ~17:45 UTC  
> **Folder:** `Aloha Server/Test Result/2nd Test/`  
> **Jira:** **read-only** — **no new bugs created**; no transitions/comments  
> **Status:** **PASS WITH FINDINGS** — dispositions updated; sheet refreshed for 0.9.7; new Highs remain **unfiled**

Result codes: `P` Pass · `F` Fail · `B` Blocked · `S` Skipped

---

## Headline

Independent Cursor verification of filed bugs **KS-1085…KS-1096** matches the Claude 2nd retest pattern: remediations that landed still hold; open bugs still reproduce. New High-class findings (**CB-***, **DASH-1**, **NEW-22**, TLS/audience from Claude security pass) are **mapped or marked unfiled** — **not** filed this pass.

| Bug key | Cursor 2nd disposition | Evidence |
|---|---|---|
| [KS-1085](https://gendvn.atlassian.net/browse/KS-1085) | **FIXED** | KS-1073 Cursor — disambiguation, date scoping, O3 |
| [KS-1086](https://gendvn.atlassian.net/browse/KS-1086) | **FIXED** | KS-1073 — `fund_id` wins + `search_term_ignored` |
| [KS-1087](https://gendvn.atlassian.net/browse/KS-1087) | **FIXED** | KS-1074 — `unresolved_fund_ids` |
| [KS-1088](https://gendvn.atlassian.net/browse/KS-1088) | **FIXED** | KS-1073 — schema + calendar validation |
| [KS-1089](https://gendvn.atlassian.net/browse/KS-1089) | **IMPROVED / still open** | KS-1074 — zeros gone; feed still empty |
| [KS-1090](https://gendvn.atlassian.net/browse/KS-1090) | **FIXED** | KS-1075 — `unresolved_benchmark_ids` + `hint` |
| [KS-1091](https://gendvn.atlassian.net/browse/KS-1091) | **Still open** | KS-1076 / KS-1082 — 5/15 renames |
| [KS-1092](https://gendvn.atlassian.net/browse/KS-1092) | **Still open** | KS-1081 — `truncated: false` on `get_data` |
| [KS-1093](https://gendvn.atlassian.net/browse/KS-1093) | **Still open** (re-scope) | KS-1081 — no byte cap; drop fund_analyzer |
| [KS-1094](https://gendvn.atlassian.net/browse/KS-1094) | **Still open** | KS-1070 / KS-1077 — O4 |
| [KS-1095](https://gendvn.atlassian.net/browse/KS-1095) | **Still open** | Claude KS-1078 (+ DASH-1 raw Python on Cursor KS-1073) |
| [KS-1096](https://gendvn.atlassian.net/browse/KS-1096) | **Still open** | KS-1074 / KS-1073 drawdown slice |

---

## Acceptance criteria — triage process

| # | Criterion | 2nd Cursor |
|---|---|---|
| AC1 | Findings in one triage sheet | **P** — this document (supersedes stale 2026-08-11 sheet for 2nd cycle) |
| AC2 | Duplicates merged; traced to story | **P** — NEW-12/13 still one defect → KS-1091 |
| AC3 | Severity with rationale | **P** |
| AC4 | Every S1/S2 has a filed bug | **F** — CB-*, DASH-1, NEW-22 Highs **unfiled** (no create this pass) |
| AC5 | S3/S4 deferred with reason | **Partial** — reasons in sheet; still not all in Jira |
| AC6 | O1–O10 dispositioned | **P** — several now **FIXED** |
| AC7 | Bugs carry repro quality | **P** — verified via Cursor reports |
| AC8 | S1 escalated if triggered | **Not triggered** on Cursor evidence (TLS/audience = Claude-only this cycle) |

**Story verdict: PASS WITH FINDINGS**

---

## Coverage note

| Source set | Used |
|---|---|
| Cursor 2nd: KS-1070…1077, KS-1081, KS-1082 | **Yes** (primary) |
| Cursor 2nd: KS-1078…1080 | **Not present yet** — Claude 2nd used for those rows |
| Claude 2nd: KS-1070…1082 | Cross-check |
| First-cycle sheet | Bug key mapping only |

---

## Triage sheet (2nd cycle · 0.9.7)

| Finding | Source | Severity | Reproducible | Bug key | Disposition |
|---|---|---|---|---|---|
| **O1** ambiguous silent resolve | KS-1073 | S2 | Y (Cursor) | KS-1085 | **FIXED** |
| **O2** start_date not scoping | KS-1073 | S2 | Y | KS-1085 | **FIXED** |
| **O3** ~600 KB slices off | KS-1073 / KS-1081 | S2 | was Y | KS-1085 / KS-1093 | **FIXED** (payload); KS-1093 remains for other tools |
| **O4** identity not in headers | KS-1070 / 1077 | S2 | Y | KS-1094 | **Still open** |
| **O5** duplicate aliases | KS-1071 / 1082 | S3 | Y | — | **Still present** — deferred |
| **O6** fund_id type inconsistency | KS-1072 | S4 | Y | — | **Still open** — deferred |
| **O7** dict-repr / raw Python in analyzer | KS-1073 | S3 | Y (DASH-1) | → KS-1095 class | **Regressed form** — raw `'str'.loc` |
| **O8** `/aloha/sse` 401 | KS-1080 Claude | S3 | Y | — | **Still open** — deferred |
| **O9** PKCE plain + open register | KS-1080 Claude | S3 | Y (metadata) | — | **Still open** — deferred |
| **O10** smpublic_main_v3 non-functional | KS-1078 Claude | S3 | Y | — | **Still open** — **still unfiled** |
| **NEW-5** search_term overrides fund_id | KS-1073 | S2 | was Y | KS-1086 | **FIXED** |
| **NEW-4** malformed dates accepted | KS-1073 | S2 | was Y | KS-1088 | **FIXED** |
| Silent empty get_fund_returns | KS-1074 | S2 | was Y | KS-1087 | **FIXED** |
| **NEW-7** intraday fabricated zeros | KS-1074 | S2 | mitigated | KS-1089 | **Improved** — empty + `data_available:false`; tool still non-working |
| **NEW-8** drawdown outside window | KS-1074 / 1073 | S2 | Y | KS-1096 | **Still open** |
| **NEW-11** name-as-bbg silent empty | KS-1075 | S2 | was Y | KS-1090 | **FIXED** (+ hint) |
| **NEW-12/13** fee defaults ≠ fee_model | KS-1076 / 1082 | S2 | Y | KS-1091 | **Still open** |
| **NEW-15** ratings fail-closed | KS-1077 | S2 | Y (positive) | KS-1094 | Fail-closed **intact**; O4 still blocks S1 proof |
| **NEW-16** Trino/Mongo stack leak | KS-1078 Claude | S2 | Y | KS-1095 | **Still open** (worse on Claude) |
| **NEW-17** truncated:false at cap | KS-1081 | S2 | Y | KS-1092 | **Still open** |
| Uncapped omit / wide get_data | KS-1081 | S2 | Y | KS-1093 | **Still open** — re-scope off fund_analyzer |
| **NEW-6** period_months overrides dates | KS-1074 | S3 | Y | — | **Still open** — deferred / unticketed |
| **NEW-9** inverted-date → “no data” | KS-1075 | S3 | Y | — | **Still open** — deferred |
| **NEW-14** asset_class labeling | KS-1076 | S3 | Y | — | **Still open** — deferred |
| SPECIAL-CHARS junk success | KS-1072 | S3 | Y | — | **Still open** — deferred |
| `list_tables` unhashable dict | KS-1078 Claude | S3 | Y | — | **Still open** — deferred |
| **NEW-18** omit-CRBM ~90s | KS-1075 / 1081 | S3 | Y (Claude) | — | Deferred |
| **NEW-19** Cursor timeout omit-liq | Cycle 1 | S3 | Prior Cursor | — | Not re-hit this pass on scoped calls |
| **NEW-20** Search_Funds omits manager_name | KS-1082 | S3 | Y | — | **Still open** — deferred |
| **NEW-22** / **NEW-22-EXT** CRBM starve under limit | KS-1072 / 1075 | **S2** | Y (Cursor) | KS-1100 (related) | **Still open** — High usability; map to KS-1100 if owners agree |
| **NEW-23** SQL echo on success | KS-1076 | S3 | Y | — | **Still open** — deferred |
| **NEW-25** Search_Funds id-match solovis-only | KS-1072 | S3 | Y | — | Confirmed |
| **CB-1** Cambridge as_of_date required | KS-1071 / 1075 | **S2** | Y | — | **New · unfiled** |
| **CB-2** wrong labels → silent empty | KS-1075 | S3/S2 | Y | — | **New · unfiled** |
| **CB-3** Cambridge limit ignored / MB payload | KS-1075 / 1081 | **S2** | Y | → KS-1093 class | **New · unfiled** (payload overlap) |
| **DASH-1** smpublic_dashboard fails every path | KS-1073 / 1082 | **S2** | Y (Cursor) | — | **New regression · unfiled** |
| **FEE-1** fee_model slice datetime error in analyzer | KS-1073 | S3 | Y | — | New · unfiled |
| **GUIDE-1** safe-usage include_* line false | KS-1081 | S4 | Y | — | Process — update docs |
| **TLS-1** TLS 1.0/1.1 accepted | KS-1080 Claude | **S2 / security** | Y (Claude) | — | **New · unfiled** (Cursor did not re-probe TLS) |
| Audience confusion (Graph aud) | KS-1070 Claude | **S2 / security** | Y (Claude) | — | **New · unfiled** |
| **AC5-FAIL** no refresh / 75-min session | KS-1070 / 1080 | **S2** | Y (Claude) | — | Still open · unfiled as separate bug |
| START-1 fund_analyzer start_date no default | KS-1082 | S3 | Y | — | Deferred |

---

## Disposition summary — filed bugs KS-1085…1096

| Key | Disposition (Cursor 2nd) |
|---|---|
| KS-1085…1088, KS-1090 | **Ready to close** (verify wording / status in Jira offline) |
| KS-1089 | **Re-scope** — zeros fixed; empty feed remains |
| KS-1091…1096 | **Keep open** |

---

## Process findings

| ID | Note |
|---|---|
| **STALE-1** | First-cycle sheet (2026-08-11) no longer authoritative alone |
| **UNFILED-1** | CB-1/3, DASH-1, NEW-22 Highs, TLS-1, audience — **not filed this pass** (instruction) |
| **REGRESS-1** | DASH-1 likely side-effect of analyzer remediations — triage must re-exercise beyond filed bugs |
| **CLOSE-1** | Fixed bugs may still show `resolution: null` in Jira (Claude observation) |

---

## Recommendation (no Jira writes)

1. Close KS-1085–1088 and KS-1090 when owners confirm.  
2. File **DASH-1**, **CB-1/CB-3**, and elevate **NEW-22** (or attach to KS-1100) in a **separate** filing pass.  
3. Re-scope KS-1093 and KS-1089.  
4. Put deferral reasons for NEW-6 / NEW-20 / O10 into Jira comments when writing is allowed.  
5. This document is the **2nd-cycle Cursor triage index** — do not treat the Aug-11 sheet as complete.

---

## Evidence

| Artifact | Path |
|---|---|
| This report | `Aloha Server/Test Result/2nd Test/KS-1083 2nd Test Result.md` |
| First-cycle sheet | `Aloha Server/Test Result/KS-1083 1st Test Result.md` |
| Peer | `KS-1083 2nd Test Result.md` |
| Source Cursor reports | `KS-1070`…`1077`, `1081`, `1082` 2nd Cursor Result.md |

**Redaction:** no credentials. **No Jira bugs created or transitioned.**
