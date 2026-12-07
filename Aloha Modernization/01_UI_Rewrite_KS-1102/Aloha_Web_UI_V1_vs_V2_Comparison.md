**Status:** Released · **Updated:** 2026-09-11 · **Owner:** Bình Hà Khoa (BA)

Review notes on the differences between the V1 mockup and the V2 build, taken screen by screen against current Aloha. Each point is either a gap to close or an open question for the team.

---

## I. Cash Forecast Model — Historical Flows

- V2 is missing **Start Date** and **End Date**.
- V2 currently shows only **one** table, with a single `Period` column. Both charts are missing — should we carry all the old charts across?
- V2 is missing the **two total tables** underneath, for **Private Equity** and **Real Assets** — should those be carried across as well?
- V1 shows all three parts above in full.

---

## II. Cash Forecast Model — Details

- V2 is missing **NET BETA IMPACT** at the bottom of the page.
- Missing the **Transaction Category** dropdown and **Settlement To** (From … To).
- The two tables differ: **Line Item Detail** (V2) has only 3 columns — `ITEM`, `CATEGORY`, `AMOUNT` — against **Upcoming Transaction** in current Aloha, which has 10.

---

## III. New Endowment Historical Returns

- V1 and V2 use a different chart type, and an asset filter that is completely different from the table in current Aloha.

---

## IV. Projected Cash Flow Details

- At the moment the figures are not broken down by **week** or by **date** — only by **month**. Should this stay the same as current Aloha?

---

## V. Equity Beta Model

### A — Scenario Test

- **"As of Date" table:** V1 has 11 categories (it adds **Scenario Cash**). V2 has only 9 categories — missing **Non-US Developed Equity** and **Scenario Cash**. Current Aloha has 10 categories, with **Scenario Cash sitting inside Total Cash**.
- **"Prior Day Comparison" table:** Aloha and V1 both have the full 10 categories (no Scenario Cash). V2 alone has only 8 — missing **Non-US Developed Equity** and **Real Assets**.

### B — Model Detail

- V1 and V2 both have a **completely new Model Detail** section. Aloha does not have it.

---

## VI. Risk Model

### A — Output tab

- V1 shows all of Aloha's sections, but the **Top Risk Contributors** chart uses **horizontal** bars instead of the **vertical** bars Aloha uses.
- V2 has only **Total Risk as of Date**. Everything else is missing entirely — the **Risk Allocation by Asset Class** chart, the **Top Risk Contributors** chart, **Top Ten Contributors to Equity Beta Risk (by Index)**, **Top Ten Contributors to Equity Beta Risk (by Region)** and **Top Ten Manager Contributors to Risk**.

### B — Parameters tab

- V2's **PE NAV Settings** section does not expand to show the choice dropdown the way V1 does.

### C — History tab

- V1's **Run History** table has these columns: `Run Date`, `Version`, `Total Risk`, `Exp. Real Ret.`, `Endowment Beta`, `Status`. V1 has **no date picker and no Run mode** for running a report, which Aloha does have. Aloha's equivalent table is called **History Risk Report** and carries a different set of columns: `As of Date`, `User`, `Run Mode`, `Run Time`, `Link`.
- V2's **Run History** table currently has only 3 columns: `Run Date`, `Total Risk`, `Exp. Real Ret.`

> **Note:** if a new version is run using the V1 UI, does that add five new columns — `Version`, `Total Risk`, `Exp. Real Ret.`, `Endowment Beta` and `Status`? There is currently no data for `Version`.

---

## VII. Public Funds and Private Funds tables

- The **Mode Group** control is currently missing from both Public Fund (`Group by Asset Class`, `Show Funds Only`) and Private Fund (`Group by Asset Class`, `Group by Manager`, `Manager-Sub`).
- The positions of the **Returns** / **Ratings** buttons, the **My Ratings** checkbox, **Expand All** and **Collapse All** differ from V1.

---

**Related:** every point above is checked against the live Aloha, V1 and V2 — and against KS's 24 August confirmations — in [Aloha Web UI — Current vs. V1 Mockup vs. V2 Mockup](https://gendvn.atlassian.net/wiki/spaces/FINDS/pages/553943043/Aloha+Web+UI+Current+vs.+V1+Mockup+vs.+V2+Mockup).
