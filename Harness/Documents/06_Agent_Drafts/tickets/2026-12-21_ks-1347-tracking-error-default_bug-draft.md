# Aloha v2 — Fund Setup tab: Tracking Error default (KS-743) · bug draft

**Status:** **filed 2026-12-21 as [KS-1408](https://gendvn.atlassian.net/browse/KS-1408)**. Parent KS-1343, assigned to quan, labels set, linked Relates to KS-743 and KS-1347, read back. Decisions: v2 must fill in and lock the value (as v1), Public Fund only. · **Date:** 2026-12-21 · **Pack:** `aloha-ui-rewrite`
**Found by:** KS-1347 (FT-3) recheck · **Result doc:** `Aloha Modernization/01_UI_Rewrite_KS-1102/Fund_Setup_UI_Rules_Recheck_2026-12-21.md`

## Decide before filing

1. **Fill only, or fill and lock?** The Expected section follows v1, which fills Tracking Error and also locks it. KS-743 only asks for the value to be filled in. If the PO wants the value editable, delete "and locks it" from checkbox 1.
2. **Public Fund only.** v1 locks Tracking Error at every stage on the Private tab (PV-3, still waiting on the PO). If the PO confirms PV-3, file both bugs together.
3. **Assignee:** quan, the same as KS-1351 to KS-1356?

## Draft

| ID | Type | Summary | Severity | Parent · links |
|---|---|---|---|---|
| U7 → [KS-1408](https://gendvn.atlassian.net/browse/KS-1408) | Bug | FT-U7 — Fund Setup tab: Tracking Error not filled in from Sub Asset Class (KS-743) | Medium | parent KS-1343 · relates KS-743, KS-1347 |

Labels: `aloha`, `aloha-v2`, `v2-parity`, `fund-setup`. The KS create screen has no Priority field, so the severity goes on the first line of the description.

---

## U7 — Bug · Medium

**Summary:** `FT-U7 — Fund Setup tab: Tracking Error not filled in from Sub Asset Class (KS-743)`

```markdown
**Severity: Medium.** Users have to type in a Tracking Error that v1 fills in for them, and they can enter a value that doesn't match the KS-743 table.

## Problem

On the Public Fund Setup tab, choosing a Lowest Level Sub-Asset Class updates Asset Class, L1 and L2. Tracking Error, though, stays blank, editable and required. v1 fills it in from Sub Asset Class L2, as KS-743 specifies, and locks it.

### Steps

1. v2 lab: open Elequin Capital, LP (id 386570240, saved at One Pager) → Fund Setup.
2. In the form, set Lowest Level Sub-Asset Class to US Growth Equity. L2 changes to Growth Equity, but Tracking Error stays blank and marked `*`.
3. Repeat with Natural Resources, FAD Real Estate, Hawaii Targeted Investment and the US venture capital and US buyout classes. The result is the same.
4. v1, same fund: US Growth Equity sets Tracking Error to 16 and locks it. Natural Resources sets it to 14 and locks it.

### Expected

| Sub Asset Class L2 | Tracking Error |
|---|---|
| US Venture Capital | 20% |
| Non-US Venture Capital | 20% |
| Emerging Markets Venture Capital | 20% |
| Natural Resources | 14% |
| Buyout | 14% |
| Growth Equity | 16% |
| FAD Real Estate | 12% |
| Hawaii Targeted Investment | 16% |
| Any other | Blank; the user fills it in |

- [ ] An L2 in the table fills Tracking Error with its value and locks it, without `*`, as v1 does
- [ ] Any other L2 leaves Tracking Error editable for the user to fill in
- [ ] Changing Lowest Level in the form updates Tracking Error without a Save

### Environment

v2 aloha-v2.lab.gend.vn `main-ADNQMMBG.js` · v1 workbench-app sandbox `main.510a0b84dfbed95a.js` · fund 386570240 · 2026-12-21 · form only, no Save

### Relates to

KS-743 · KS-1347

### Parent

KS-1343
```

---

## Evidence

I made every change in the form on Elequin (386570240, saved at One Pager), never saved, and reloaded the page afterwards. I read each field's state with a page script: its value, whether it is disabled, and whether it has a `*`.

- **v2, 8 Lowest Level classes:** US venture capital, US buyout, US Growth Equity, Natural Resources, FAD Real Estate, Hawaii Targeted Investment, Event Driven and Relative Value.
  - Tracking Error stayed blank, editable and `*` for every one of them.
  - Asset Class, L1 and L2 did update. For example, US Growth Equity gave PE / Buyout and Growth Equity / Growth Equity.
  - Event Driven and Relative Value are not in the KS-743 table, so blank is the expected result for those two.
- **v1, US Growth Equity:** Tracking Error `16`, disabled, no `*`.
- **v1, then Natural Resources:** `{"ac":"Real Assets","l2":"Natural Resources","ll":"Natural Resources","te":["14 DIS"],"teReq":false}`. Changing the class in the form updated the value from 16 to 14.
- **v1 after reload (Relative Value):** Tracking Error blank, editable, `*`. This is the expected "Any other" result.
- **Both apps** list all 25 Lowest Level classes on a Public Fund. v1 shows them as a tree; v2 as a flat select.
- **The rule's source:** KS-743 (Improvement, Done), "Tracking Error - Populate Automatically + Fill In Depending on Sub Asset Class". The table above copies its values.
- ⚠️ Not observed on v1: the values for the other six classes in the table, which come from KS-743. Also not observed: what happens when switching from a listed class to an unlisted one.
- ⚠️ Not covered: the Private tab, where v1 locks Tracking Error at every stage (PV-3, `2026-12-16_ks-1350-private-fund-setup-ui-rules_drafts.md`).
