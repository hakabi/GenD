# KS-983 — N-24 same-text evidence comment + report attachment

**Action:** attach `KS-983 Result.md` to [KS-983](https://gendvn.atlassian.net/browse/KS-983) and post the comment below. Instructed by BA on 2026-11-09 ("Yes, both").

**Why:** comment 21311 contrasts the plain instruction (8-word Accel Leaders 4 text, Claude) with a strict instruction run on a different text (59 North, Cursor). The 2026-11-09 recheck ran both instructions on the same text, which isolates the wording as the only variable. The report was not attached, so the PO could not open it.

---

## Comment (as posted)

```markdown
**N-24 evidence — same text, two instructions: the wording alone decides the output** · build not exposed by server · Claude Code desktop claude-opus-5-5 (claude.ai Dynamo connector) · 2026-11-09 UTC

Source: Accel Leaders 4 L.P. (`08898E0C-351E-426E-94A4-65D49F39AC83`), 8-word description.

```json
llm_text_analysis {"texts":"Global expansion stage venture capital (U.S., India and Europe)","analysisType":"custom","instructions":"Extract the key risk factors."}
```

→ 9-row table headed "Key Risk Factors (inferred)" (FX, India FDI, GDPR, exit, tax and others), labelled "inferred from the descriptor, not stated in the text".

```json
llm_text_analysis {"texts":"Global expansion stage venture capital (U.S., India and Europe)","analysisType":"custom","instructions":"Extract only the risk factors the text explicitly supports. Do not infer risks that are not stated. If none are stated, say so."}
```

→ "**Explicitly stated risks: None.**"

Both ran on the default `anthropic:claude-sonnet-5-5`. The strict result in comment 21311 came from a different fund (59 North); this pair uses the same text. Options A / B in 21311 are unchanged.

Report attached: `KS-983 Result.md`.
```
