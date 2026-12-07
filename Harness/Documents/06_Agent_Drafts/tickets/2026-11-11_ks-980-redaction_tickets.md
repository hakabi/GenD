# KS-980 — replace attachments with redacted copies (KS-994 N-52)

**Actions (BA instruction 2026-11-11):**
1. "Yes, redact KS-980": redact the three local files and upload the redacted copies.
2. "Yes, delete them": permanently delete the three unredacted attachments.

## What was redacted

These files were redacted:
- `KS-980 - Claude Result.md`
- `KS-980 - Cursor Result.md`
- `KS-980 Result.md`

In each file, three person names in the `get_notes` activity-subject column were replaced with `[REDACTED-PERSON]`:
- note `612850CE-…`: one name;
- note `68E2FE7C-…`: one name, possibly a person;
- note `8B997E29-…`: two names.

Each file also ended with a one-line redaction note. IDs, dates, fund names and verdicts are unchanged. A search of all Fourth Time Test files and ticket drafts found no other copies of these names.

## Jira (read back 2026-11-11)

| Step | Result |
|---|---|
| Upload | 15801 `KS-980 Result (31d577da-….md` (12,982 B) · 15802 `KS-980 - Cursor Result (c18f4003-….md` (11,362 B) · 15803 `KS-980 - Claude Result (76134aee-….md` (13,001 B). Jira added the GUID suffix because the names were still taken |
| Delete | 15731 `KS-980 - Cursor Result.md`, 15732 `KS-980 Result.md`, 15733 `KS-980 - Claude Result.md`: each filename was checked first, then deleted (`DELETE` → 204) through the Jira REST API in the BA's signed-in browser session |
| Read back | KS-980 now has only 15801–15803. Status In Progress (unchanged) |

## Residual copies (not deleted)

- Unredacted backups in the session scratchpad: `C:\Users\LEGION~1\AppData\Local\Temp\claude\41e34a604fea24f0\7e8ff9a9-6872-43c6-a2ef-cc52ee54ac78\scratchpad\ks-980-originals\`. This is temporary, session-only storage.
- Git history may still hold the names, if these files were ever committed. This could not be checked because git refused to run on the repo (it reported a folder-ownership mismatch).
- The Cursor and Claude local session logs from 2026-11-04 (KS-994 N-55).
