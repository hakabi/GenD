# 3rd Cycle — Server stability assessment

**Question:** another tester reports the MCP server "easily disconnects." Is that true?

**Verdict: TRUE — the server disconnects frequently, but from two distinct causes, only one of which is the server itself.** The server *process* is stable under normal use; the *session* is not, and there is a separate slow-query outage path.

| | |
|---|---|
| Endpoint / build | `https://mcp.conceptia.com/aloha/mcp` · `0.9.11` · test environment |
| Assessment window | 2026-09-24 → 2026-09-29, across multiple sessions |
| Method | Light, spaced probes; `uptime_seconds` read to detect process restarts. No load/stress testing (a deliberate DoS is out of bounds) |

---

## Three distinct disconnect mechanisms observed

### 1. Session / token expiry — the dominant one · **KS-1134**, S2, still open

The access token has an **81.8-minute** lifetime and **no refresh token** is issued, so every session dies about every 80 minutes and requires a manual re-sign-in. Confirmed repeatedly:

- 2026-09-24: token `iat` 10:37:56Z → `exp` 11:59:40Z (81.8 min). At 12:46Z the session was dead — `health_check` returned *"needs to sign in again"*, direct call `401 invalid_token`.
- 2026-09-28: connector went dead between 08:09Z and ~10:00Z; needed a manual reconnect.
- 2026-09-28 → 09-29: session lapsed again overnight; `needs_auth` on resume.

**This is what a tester experiences as "easily disconnected."** It is not a crash — it is the auth layer expiring the session with no silent renewal. Root cause per KS-1134: no refresh token reaches the client even though `offline_access` is now requested.

### 2. Misleading connector state — compounds the above

Throughout, the session registry reported `conceptia-aloha — connected, 34 tools` **while every call failed** with *"connection was invalidated."* A tester watching the connector's own status sees "connected" and cannot tell the session is dead until a call fails. This makes the disconnection feel random and untraceable. (Related to register NEW-42 — transport state cannot be trusted.)

### 3. Slow-query server outage — rarer, more severe · proposed **NEW-46 / AVAIL-1**, S1-availability, causation unconfirmed

On 2026-09-28, immediately after two `get_cambridge_benchmarks` calls on populated combinations timed out (10:31Z), the **entire server** became unresponsive — every tool, and the unauthenticated static `/.well-known` endpoint, timed out at 30 s (10:37Z). The process was subsequently restarted:

- Process start before incident: **2026-09-28 08:05Z** (uptime 8,406 s at 10:25Z)
- Process start after incident: **2026-09-28 14:15Z** (uptime 47,625 s at 2026-09-29 03:28Z)

So a ~3.5-hour gap ending in a process restart brackets the outage. The tight correlation with the Cambridge timeouts suggests a slow/unbounded query exhausting the server (connection pool or worker starvation), but **causation is not proven** and must be confirmed from server-side logs for 10:31–10:37Z. **Not reproduced deliberately** — re-running the trigger would be a DoS test and was not performed.

---

## What is NOT unstable

The server **process is stable under normal sequential use.** On 2026-09-29 03:28–03:30Z, a sequence of light real calls (`health_check` ×3, `search_albourne_funds`, `search_all_funds`, `get_fund_crbm`, `get_rating_summary`) all succeeded, and `uptime_seconds` increased monotonically in lockstep with wall-clock (47,625 → 47,688 over ~63 s). No mid-sequence drop. Static-endpoint latency 0.73 s.

So: the server does not crash under ordinary load. It disconnects because (1) sessions expire every ~80 min with no renewal, and (2) a specific slow-query path can take it down.

---

## Answer to the tester

**Confirmed true, with the cause identified.** "Easily disconnected" is real and reproducible, and it is mostly **KS-1134** (80-minute session death, no refresh token) — not process instability. Fixing KS-1134 removes the frequent disconnects. The `get_cambridge_benchmarks` outage (NEW-46) is a separate, more serious availability risk that needs a server-log confirmation and, until then, blocks a production go-live independently of the session issue.

**Both are blockers for production**, for different reasons:
- KS-1134 makes the server unusable for sustained work (re-auth every 80 min).
- NEW-46, if confirmed, means one user's benchmark query can take the server down for everyone.
