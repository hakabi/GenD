# KS-994 — Cursor QA Result (Fourth Time Test)

## Dynamo MCP QA — standardized logs and MCP evidence (guide v1.5 §8)

| Field | Value |
|---|---|
| **Ticket** | [KS-994](https://gendvn.atlassian.net/browse/KS-994) |
| **Epic** | Dynamo MCP — Evidence, Reporting & Continuous Validation ([KS-1001](https://gendvn.atlassian.net/browse/KS-1001)) |
| **Guide ref** | `dynamo-mcp-testing-guide_v1.5.md` §8 |
| **Test run** | Fourth Time Test — Cursor half |
| **Test date (UTC)** | 2026-11-11 |
| **Agent** | Cursor **3.29.15** (commit `86776fcb52ca505783155631089b65d646f9b030`) · model **Grok 4.7** |
| **MCP server** | `conceptia-dynamo` · `https://mcp.conceptia.com/dynamo/sse` — **Connected** · build not exposed |
| **Jira status at test time** | In Progress (not changed) |
| **Overall result** | **This sample pack is complete and redacted. The earlier Cursor reports in this cycle are still excerpts, not saved tool-output files.** |

Epic KS-1001 is **To Do**. Its children are KS-994 (this story, In Progress), KS-995 (In Progress), and KS-996 (To Do). This run is KS-994 only.

Person names and activity subjects are not written in this report.

---

## Verdict

| Check | This Cursor run |
|---|---|
| One `get_funds` sample, `limit: 3`, `offset: 0` | **PASS** — 3 of 979. Funds: **2026 Fund**, **36 South**, **59 North Partners, LP**. `totalPages` 327. Response size 0.00 MB. No token |
| §8 pack on the guide path | **Written** — `%USERPROFILE%\dynamo-mcp-tests\logs\2026-11-11\KS-994_8_get-funds_2026-11-11T031226Z_evidence-redacted.json` |
| Redacted repo copy | **Written** — `Fourth Time Test/logs/2026-11-11/KS-994_8_get-funds_2026-11-11T031226Z_cursor_evidence-redacted.json` |
| Cursor version and model | **Recorded** — 3.29.15 and Grok 4.7. This closes the gap for this sample (N-49) |
| UTC time | **2026-11-11T03:12:26Z** on the pack. The tool response has no start/end clock |
| Server build | **Not exposed** |
| Raw Fourth Test transcripts | **Present as client logs, not as a §8 pack** |

The three fund names and the total of 979 match the Claude sample from 2026-11-11T03:06:23Z.

---

## Where the Fourth Test raw output lives

Cursor did not save a redacted JSON pack for KS-977 through KS-993, KS-984 through KS-988, or KS-1005. Those Cursor reports are markdown excerpts.

The client did keep MCP connection logs for the cycle. They sit under `%APPDATA%\Cursor\logs\`, in `mcp-server-project-0-GenD-conceptia-dynamo.log`, for these session folders:

| Session folder | `tools/call` lines in the main Dynamo log |
|---|---:|
| `20261103T102250` | 3 |
| `20261104T105839` | 38 |
| `20261109T144948` | 38 |
| `20261110T104835` | 53 |
| `20261111T093814` | 1, before this sample |

Those logs are connection and JSON-RPC traces. They are not redacted, and they are not the evidence pack this ticket asks to share. This run did not copy them into the repo.

The guide folder `%USERPROFILE%\dynamo-mcp-tests\logs` did not exist on this machine before this sample. It now contains today’s redacted pack only.

This chat also left unredacted tool payloads in the Cursor project folder `agent-tools`, including the KS-1005 `SELECT *` response. That folder is not a §8 pack. It was not copied into the log directory or the repo evidence file.

---

## Scenario verdicts

**Scenario 1 — a reviewer can check this sample without re-running it.** **PASS for this call.** The pack has the test ID, UTC time, tester, Cursor version, model, exact arguments, expected and actual result, redacted tool JSON, and a pass. The earlier Cursor reports in the cycle still lack a saved tool file and a time of day.

**Scenario 2 — an incomplete bundle is not called a pass.** **PASS.** This report does not mark the older excerpt-only files as a complete §8 pack.

**Scenario 3 — the shared copy is redacted.** **PASS for this sample.** Person names and activity subjects in the new JSON are replaced. No unredacted copy of this call was written to the repo or the log folder. The KS-980 files named in the Claude half were not edited.

---

## Verdict line

**Cursor can produce a §8 pack: version 3.29.15, model Grok 4.7, one redacted `get_funds` file, same 3 of 979 as Claude.** The Fourth Test before today left raw calls in the Cursor log directory and summaries in the markdown reports. Jira was not updated.

*2026-11-11 · Cursor 3.29.15 · Guide: dynamo-mcp-testing-guide_v1.5.md §8*
