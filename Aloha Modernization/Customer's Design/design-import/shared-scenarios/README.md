# Shared Scenarios — design import

Pulled 2026-10-13 from claude.ai/design project `5c7bc934-ca8b-4672-a65a-144ba6b94809`
("Hypothetical/Scenario Screens"). Host-injected preview scripts were stripped; file sizes match the project.

| File | What it is |
|---|---|
| `Shared Scenarios - Dev Spec.dc.html` | **Dev spec v2 (8/13/2026)**: the source of truth. It needs `doc-page.js` and `support.js` to render. |
| `Aloha Shared Scenarios.dc.html` | **Interactive mockup**, 10 tabs (screens 1–10 referenced by the spec). It needs `support.js` to render. |
| `uploads/shared-scenarios-spec.md` | Spec v1 (8/12/2026); v2 replaces it |
| `uploads/aloha-shared-scenarios-mockup.html` | Earlier standalone mockup |
| `uploads/pasted-*.png` | Reference screenshots of the current Aloha screens |
| `_ds/broadsheet-*/` | Design-system tokens/styles used by the doc page |

Not pulled: `uploads/ksbe-endowment-dark_13_clean.html` (a copy already lives in `design-import/`), `.thumbnail`.

## Where "the three models" live in this repo
They are the sidebar **Models** menu items (`src/app/layout/sidebar/sidebar.ts`), each its own route, not a dropdown:
- Risk Model → `/models/risk-model` (Scenario Testing tab)
- Cash Forecast Model → `/models/cash-forecast-model` (Hypothetical Flows)
- Equity Beta Model → `/models/equity-beta-model` (Test Scenario Input)

The mockup's sidebar also adds a 4th **Scenarios** item under Models for the new Scenarios page (screen 9).

## Known mismatches between the mockup and spec v2 (spec wins)
- The intro on Cash screen 2 says dates "arrive pre-filled"; spec §4.1 and the table on that screen say the dates are empty and marked **! Needed**.
- The intro on Cash screen 2 mentions "Include in Model becomes three per-model toggles"; spec v2 doesn't describe this.
- Spec §2 sets Transaction type to default to *Trade Order*; mockup rows show Subscription/Redemption.
- Asset class for Cash: in v1 it was ○ (optional), in v2 it is "—" (not used).
