# Fund Setup tab — v1 stage rules (expected results for FT-2 to FT-5)

Source: `https://workbench-app.lab.gend.vn/main.510a0b84dfbed95a.js`, read 2026-12-15, offsets ≈1 145 800–1 154 200 (stage tables) and ≈1 967 000 (change handlers). These rules are **v1 code, not PO statements**. Before citing a row in a bug, confirm it against the ticket named in the row.

## A1. Required fields by stage — General and Tranche-Based (`bs(stage, ALL)`)

**Base set, required at every stage (`e3`):** Fund Manager · Fund Name · Fund Liquidity Type · Primary Responsible · Lowest Level Sub-Asset Class · Asset Class · Sub Asset Class L1 · L2 (the last three are derived).
**Hurdle group (`Jy`), required only while Hurdle Status = Yes:** Hurdle Fixed or Relative · Hurdle Type · Ramp Type · Hurdle Rate (Rate shown only for Fixed; Relative shows the Hurdle Benchmark fields).

| Stage | Required on top of the base set | Shown, optional |
|---|---|---|
| 0 Back Burner · T Turned Down | — (hurdle group if Yes) | Fee Terms, Liquidity, Custom Risk, Tracking Error, Closed Size, Vintage, Reporting Currency, LPAC |
| 1 Pre-One Pager | — (hurdle group if Yes) | same as above |
| 2 One Pager | Primary Contact · Primary Contact Email · Sector · Geography · Tracking Error · Management Fee · Management Fee Paid · Performance Fee · Catch Up · Catch Up % (disabled when Catch Up = No) · Crystallization · hurdle group if Yes | High Water Mark, all Liquidity fields, Closed Size, Vintage |
| 3 Memo | One Pager set + Business Address · Description · Docs Due Date · Manager checklist (Edge, Organization, Track Record, Other Issues) · Closed Size · Vintage · Reporting Currency · Secondary Responsible · Target Close Date · Funding Amount · Lockup · Lockup Length · Liquidity Frequency · Notice Days · Investor Gate · Receipt Days · Holdback · Soft Lockup Redemption Fee | LPAC Seat, High Water Mark, Liquidity Note |
| 4 RFA | Memo set + **LPAC Seat** | High Water Mark, Liquidity Note |

Confirm with: KS-660, KS-704 (liquidity at Memo), KS-797 (Memo), KS-907 (2025 update), KS-785/KS-782 (new fields).

**Drawdown** replaces Fee Terms with the Drawdown block. Required from Memo: Carry Gross or Net · Drawdown Catch Up · GP Carry · Preferred Return · Hold Period · Harvest Period · Mgt Fee During / After Investment Period (+ "On" basis and floors) · Step Down During / After · Step-up Carry (+ %) · Fund Size · Vintage. Pre-One Pager and One Pager use the base set and the One Pager set without Fee Terms.

## A2. Allowed stage moves (`ive`)

| From | Can move to |
|---|---|
| 0 Back Burner | 1 Pre-One Pager · 2 One Pager · T Turned Down |
| T Turned Down | 1 Pre-One Pager · 2 One Pager · 0 Back Burner |
| 1 Pre-One Pager | 0 Back Burner · T Turned Down · 2 One Pager |
| 2 One Pager | 0 Back Burner · T Turned Down · 1 Pre-One Pager · 3 Memo |
| 3 Memo | 0 · T · 1 · 2 · 4 RFA |
| 4 RFA | none (locked; Dynamo takes over, KS-776) |
| P Portfolio · R Redeeming · Z Zero Balance · X Exited · I Internal | read-only (`v6`) |

v2 observed 2026-12-15: rows 1 and 2 match. Confirm with KS-893, KS-674.

## A3. Lock sets after Memo / RFA (`t3`, `n3`)

At lock, `AllFiledSendToDynamo`, Business Address, Primary Contact, Primary Contact Email, Closed Size and Vintage cannot be updated. Business Phone, Sector, Geography, Description and LPAC Seat stay editable. Fee Terms (or the Drawdown block) and Liquidity stay shown. Confirm with KS-783, KS-776.

## A4. Other v1 behaviours worth a test case

- Address check: Save with an incomplete address asks *"The address is incomplete. Do you want to continue saving the data?"* (KS-753, KS-1245).
- Required rule: a value of 0 counts as filled. An empty string or null fails (`nV.required`).
- Email format is validated (`nV.email`).
