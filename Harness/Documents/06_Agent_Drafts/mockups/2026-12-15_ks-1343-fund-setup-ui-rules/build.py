# Generates the KS-1343 mockup sheets. Run: python -I build.py
import os
D = os.path.dirname(os.path.abspath(__file__))
BUILDS = 'Observed 15 Dec 2026, no Save: v2 lab <code>aloha-v2.lab.gend.vn</code> <code>main-NAHL6T2V.js</code> · v1 sandbox <code>workbench-app.lab.gend.vn</code> <code>main.510a0b84dfbed95a.js</code>'

def f(label, value='', st='', req=False, sel=True, pin=None, wide=False, area=False):
    cls = ' '.join(x for x in ['ff', st, 'wide' if wide else ''] if x)
    star = '<i>*</i>' if req else ''
    p = f'<span class="pin">{pin}</span>' if pin else ''
    if 'hid' in st.split():
        value = 'hidden'
    kind = 'ctl' + (' sel' if sel and 'hid' not in st.split() else '') + (' area' if area else '')
    return f'<div class="{cls}"><label>{p}{label}{star}</label><div class="{kind}"><span>{value}</span></div></div>'

def sh(t):
    return f'<div class="sh">{t}</div>'

def panel(cap, capcls, body, formcls='form'):
    return f'<section class="panel"><div class="cap {capcls}">{cap}</div><div class="{formcls}">{body}</div></section>'

def page(fname, key, ref, title, intro, body, notes, footer, meta=BUILDS):
    lis = ''.join(f'<li>{n}</li>' for n in notes)
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{key} {ref} — {title}</title><link rel="stylesheet" href="mockup.css"></head><body><div class="sheet">
<div class="banner"><span><b>MOCKUP</b> &nbsp; {key} · {ref} · epic KS-1343</span><span>15 Dec 2026 · Light theme · Public Fund → Fund Setup tab</span></div>
<main class="main"><h1>{title}</h1><p class="intro">{intro}</p><div class="meta">{meta}</div>
{body}
<div class="notes"><h3>Acceptance callouts</h3><ul>{lis}</ul></div>
<p class="footer">{footer} Red outline = differs from v1. Green outline = expected. Grey = disabled. Dashed = hidden. Field order and styling are illustrative, not a layout spec.</p></main></div></body></html>'''
    open(os.path.join(D, fname), 'w', encoding='utf-8').write(html)

# ---------- U1 KS-1351 ----------
cur = sh('Fee terms · hurdle') + f('Hurdle Status', 'No') + f('Hurdle Fixed or Relative', 'Select', 'bad', True, pin=1) \
    + f('Hurdle Rate (%)', '', 'bad', True, False, pin=2) + f('Hurdle Type', 'Select', 'bad', True) \
    + f('Ramp Type', 'Select', 'bad', True) + f('Fixed percentage on top of index return (%)', '', 'bad', sel=False, pin=3)
exp_no = sh('Fee terms · hurdle') + f('Hurdle Status', 'No') + f('Hurdle Fixed or Relative', 'Select', 'dis good') \
    + f('Hurdle Rate (%)', st='hid good') + f('Hurdle Type', 'Select', 'dis good') + f('Ramp Type', 'Select', 'dis good') \
    + f('Fixed percentage on top of index return (%)', st='hid good')
exp_yes = sh('Fee terms · hurdle') + f('Hurdle Status', 'Yes') + f('Hurdle Fixed or Relative', 'Select', 'good', True) \
    + f('Hurdle Type', 'Select', 'good', True) + f('Ramp Type', 'Select', 'good', True) \
    + '<div class="ff wide small">Hurdle Rate and the Fixed % field appear only after Fixed or Relative is chosen. See KS-1352.</div>'
page('KS-1351_FT-U1_hurdle-status-no.html', 'KS-1351', 'FT-U1', 'Hurdle Status = No still requires the hurdle fields',
     'Fund 386570240, General liquidity. Reproduces at every stage, including Pre-One Pager.',
     '<div class="grid">' + panel('Current v2 lab · Hurdle Status No', 'bad', cur) + panel('Expected (v1 rule) · Hurdle Status No', 'good', exp_no) + '</div>'
     + '<div class="spaced">' + panel('Expected (v1 rule) · Hurdle Status Yes', 'good', exp_yes, 'form three') + '</div>',
     ['<span class="pin">1</span> Hurdle Status No or blank: Fixed or Relative, Type and Ramp disabled, with no required mark.',
      '<span class="pin">2</span> Hurdle Rate (%) hidden until Fixed is chosen.',
      '<span class="pin">3</span> Fixed percentage hidden until Relative is chosen.',
      'Hurdle Status Yes: Fixed or Relative, Type and Ramp become required.',
      'v2 uses a No/Yes select where v1 uses a checkbox. That control difference is accepted, not part of this bug.'],
     'v1 code reference: <code>hurdleStatus_onDataChanged</code>.')

# ---------- U2 KS-1352 ----------
cur = sh('Fee terms · hurdle') + f('Hurdle Status', 'Yes') + f('Hurdle Fixed or Relative', 'Relative', req=True) \
    + f('Hurdle Rate (%)', '', 'bad', True, False, pin=1) + f('Fixed percentage on top of index return (%)', '', sel=False) \
    + '<div class="missing"><span class="pin">2</span> No Hurdle Benchmarks table</div>'
bm = '<div class="bm"><div class="bmh"><span>Hurdle Benchmarks</span><span class="add">+ Add</span></div><table><thead><tr><th>Name</th><th>Benchmark ID</th><th>Gross exposure</th></tr></thead><tbody><tr><td class="small">Select benchmark</td><td class="small">—</td><td class="small">—</td></tr></tbody></table></div>'
exp_rel = sh('Fee terms · hurdle') + f('Hurdle Status', 'Yes') + f('Hurdle Fixed or Relative', 'Relative', req=True) \
    + f('Hurdle Rate (%)', st='hid good', pin=1) + f('Fixed percentage on top of index return (%)', '0', 'good', sel=False) + bm
exp_fix = sh('Fee terms · hurdle') + f('Hurdle Fixed or Relative', 'Fixed', req=True) + f('Hurdle Rate (%)', '', 'good', True, False) \
    + f('Fixed percentage on top of index return (%)', st='hid good') + '<div class="ff small" style="align-self:end">No benchmarks table for Fixed.</div>'
page('KS-1352_FT-U2_hurdle-benchmarks.html', 'KS-1352', 'FT-U2', 'Relative hurdle has no Hurdle Benchmarks table',
     'Fund 386570240. In v1, choosing Relative replaces Hurdle Rate with a benchmarks table. The table rows below are empty placeholders, not data.',
     '<div class="grid">' + panel('Current v2 lab · Relative', 'bad', cur) + panel('Expected (v1 rule) · Relative', 'good', exp_rel) + '</div>'
     + '<div class="spaced">' + panel('Expected (v1 rule) · Fixed', 'good', exp_fix, 'form three') + '</div>',
     ['<span class="pin">1</span> Relative: Hurdle Rate (%) hidden. Fixed: shown and required.',
      '<span class="pin">2</span> Relative: Hurdle Benchmarks table with Name, Benchmark ID and Gross Exposure columns, and + to add a row.',
      'Rows can be added and removed as in v1 (KS-834).',
      'Fixed percentage on top of index return (%) appears for Relative only, default 0.'],
     'v1 code reference: <code>hurdleFixed_onDataChanged</code>. v1 observation from a QA fund that has since been deleted, plus fund 386570240.')

# ---------- U3 KS-1353 ----------
cur = sh('Fee terms') + f('Fund Pipeline Status', '2 - One Pager', req=True) + f('Catch Up', 'No', req=True) \
    + f('Catch Up %-age (if Soft)', '', 'bad', True, False, pin=1) + f('Crystallization every X years', '', req=True, sel=False)
exp = sh('Fee terms') + f('Fund Pipeline Status', '2 - One Pager', req=True) + f('Catch Up', 'No', req=True) \
    + f('Catch Up %-age (if Soft)', '', 'dis good', sel=False, pin=1) + f('Crystallization every X years', '', req=True, sel=False)
exp_yes = sh('Fee terms') + f('Catch Up', 'Yes', req=True) + f('Catch Up %-age (if Soft)', '', 'good', True, False, pin=2) \
    + '<div class="ff small" style="align-self:end">Blank behaves like No.</div>'
page('KS-1353_FT-U3_catch-up.html', 'KS-1353', 'FT-U3', 'Catch Up %-age stays required when Catch Up is No',
     'Fund 386570240, stage changed to One Pager in the form. General and Tranche-Based behave the same.',
     '<div class="grid">' + panel('Current v2 lab · Catch Up No', 'bad', cur) + panel('Expected (v1 rule) · Catch Up No', 'good', exp) + '</div>'
     + '<div class="spaced">' + panel('Expected (v1 rule) · Catch Up Yes', 'good', exp_yes, 'form three') + '</div>',
     ['<span class="pin">1</span> Catch Up blank or No: Catch Up %-age disabled, with no required mark.',
      '<span class="pin">2</span> Catch Up Yes: Catch Up %-age enabled. From One Pager it is part of the required set.',
      'Same rule at One Pager, Memo and RFA.'],
     'v1 code reference: <code>catchUp_onDataChanged</code>.')

# ---------- U4 KS-1354 ----------
def lock(v, length, length_st, fee_st, length_req, fee_req):
    return sh('Liquidity') + f('Lockup', v, req=True) + f('Lockup length (months)', length, length_st, length_req, False) \
        + f('Soft lockup redemption fee %', '', fee_st, fee_req, False)
cur = lock('None', '', 'bad', 'bad', True, True)
page('KS-1354_FT-U4_lockup.html', 'KS-1354', 'FT-U4', 'Lockup type does not control Lockup length and Soft fee',
     'Fund 386570240, stage changed to Memo in the form. The current v2 behaviour is the same for None, Hard and Soft.',
     '<div class="grid">' + panel('Current v2 lab · Lockup None (same for Hard, Soft)', 'bad', cur, 'form one')
     + panel('Expected (v1 rule) · Lockup None', 'good', lock('None', '0', 'dis good', 'dis good', False, False), 'form one') + '</div>'
     + '<div class="grid spaced">' + panel('Expected (v1 rule) · Lockup Hard', 'good', lock('Hard', '', 'good', 'dis good', True, False), 'form one')
     + panel('Expected (v1 rule) · Lockup Soft', 'good', lock('Soft', '', 'good', 'good', True, True), 'form one') + '</div>',
     ['None: Lockup length set to 0 and disabled; Soft fee disabled.',
      'Hard: Lockup length required; Soft fee disabled.',
      'Soft: both required.',
      'Switching back from None to Hard or Soft re-enables the fields.'],
     'v1 sandbox, same fund and stage.')

# ---------- U5 KS-1355 ----------
def dd(step, rate_st, floor_st, floor_req, carry, carry_st, carry_req):
    return sh('Fee terms · Drawdown') + f('Mgt fee during investment period', '', req=True, sel=False) + f('Charged on (during)', 'Committed Capital', req=True) \
        + f('Step up/down during period', step, req=True) + f('Step up/down rate (during)', '', rate_st, sel=False) \
        + f('Mgt fee floor (during)', '', floor_st, floor_req, False, pin=1) + '<div></div>' \
        + sh('Carry') + f('Stepup carry', carry, req=True) + f('Stepup carry %', '', carry_st, carry_req, False, pin=2)
page('KS-1355_FT-U5_drawdown-step-up.html', 'KS-1355', 'FT-U5', 'Drawdown: Step Up/Down and Stepup Carry do not control their fields',
     'Fund 846153728, Drawdown, saved at Memo. The After Investment Period block behaves the same as the During block shown. Field labels are shortened.',
     '<div class="grid">' + panel('Current v2 lab · both answered No', 'bad', dd('No', 'bad', 'bad', True, 'No', 'bad', True))
     + panel('Expected (v1 rule) · both answered No', 'good', dd('No', 'dis good', 'dis good', False, 'No', 'dis good', False)) + '</div>'
     + '<div class="spaced">' + panel('Expected (v1 rule) · both answered Yes', 'good', dd('Yes', 'good', 'good', True, 'Yes', 'good', True)) + '</div>',
     ['<span class="pin">1</span> Step up/down No or blank: rate and floor disabled, not required. Yes: rate enabled, floor required.',
      'The same rule for the After Investment Period fields.',
      '<span class="pin">2</span> Stepup carry No or blank: Stepup carry % disabled. Yes: required.'],
     'v1 sandbox, same fund.')

# ---------- U6 KS-1356 ----------
def rfa(ll_st, ll_req):
    return sh('Classification') + f('Fund Pipeline Status', '4 - RFA', 'dis') + f('Fund Name', 'Carronade Capital Offshore, LP', 'dis', sel=False) \
        + f('Fund Liquidity Type', 'General', 'dis') + f('Lowest level sub-asset class', 'Select', ll_st, ll_req, pin=1) \
        + f('Asset class', '(derived)', 'dis') + f('Sub asset class L1 / L2', '(derived)', 'dis') \
        + f('Sector', 'Select', req=True) + f('Geography', 'Select', req=True)
page('KS-1356_FT-U6_lowest-level-lock.html', 'KS-1356', 'FT-U6', 'Lowest Level Sub-Asset Class stays editable at Memo and RFA',
     'Fund 176328192, saved at RFA. Same result on fund 846153728, saved at Memo. Only the classification block is shown; the other locks match v1.',
     '<div class="grid">' + panel('Current v2 lab · saved at RFA', 'bad', rfa('bad', True)) + panel('Expected (v1 rule) · saved at RFA', 'good', rfa('dis good', False)) + '</div>',
     ['<span class="pin">1</span> Saved at Memo or RFA: Lowest level sub-asset class locked, like Fund Name and Liquidity Type.',
      'Asset class, L1 and L2 are derived from it, so they must not change either.',
      'Sector and Geography stay editable, as in v1.'],
     'Fund Manager, contacts, responsible people, dates, currency and sizes are locked in both apps and are left out of this sheet.')

# ---------- FT-4 KS-1348 ----------
v1 = ('<div class="modalwrap"><div class="ghost" style="width:60%"></div><div class="ghost" style="width:80%"></div><div class="ghost" style="width:45%"></div>'
      '<div class="ghost" style="width:70%"></div><div class="ghost" style="width:55%"></div><div class="ghost" style="width:75%"></div><div class="ghost" style="width:50%"></div><div class="ghost" style="width:65%"></div>'
      '<div class="modal"><h3>Turned Down</h3>' + f('Killed By', 'Select', req=True) + '<div style="height:10px"></div>'
      + f('Reason for Decline', '', req=True, sel=False, area=True) + '<div class="btns"><span class="btn">Cancel</span><span class="btn p">Apply</span></div></div></div>')
v2 = sh('Classification') + f('Fund Pipeline Status', 'T - Turned Down', req=True) + f('Fund Name', 'Elequin Capital, LP', sel=False, req=True) \
    + f('Killed By', 'Select', 'bad', True, pin=1) + f('Reason for Decline', '', 'bad', True, False, area=True, pin=2)
opts = ('<div class="inside"><div class="label">Saved at One Pager · stage options, both apps</div><div class="opts">'
        '<span class="opt">0 - Back Burner</span><span class="opt">1 - Pre-One Pager</span><span class="opt cur">2 - One Pager</span>'
        '<span class="opt">3 - Memo</span><span class="opt g">4 - RFA</span><span class="opt">T - Turned Down</span></div>'
        '<div class="label">Saved at RFA</div><div class="opts"><span class="opt ro">&#128274; 4 - RFA · stage control read-only</span></div>'
        '<p class="small"><span class="ok">Match.</span> v1 and v2 grey out the same options.</p></div>')
page('KS-1348_FT-4_decline-popup-vs-inline.html', 'KS-1348', 'FT-4', 'Back Burner and Turned Down: popup in v1, inline fields in v2',
     'Fund 386570240, saved at One Pager. Stage changed to T in the form; the v1 popup was closed with Cancel. Back Burner behaves the same.',
     '<div class="grid"><section class="panel"><div class="cap">v1 sandbox · popup on stage change</div>' + v1 + '</section>'
     + panel('v2 lab · inline in Classification · PO decision', 'pending', v2, 'form one') + '</div>'
     + '<section class="panel spaced"><div class="cap good">Stage options</div>' + opts + '</section>',
     ['<span class="pin">1</span> Killed By offers the same 3 options in both apps, in a different order: One-Pager Team Vote; Deal Team Following One-Pager, Following Team-Wide Manager Call; Deal Team Following One-Pager, Prior to Team-Wide Manager Call.',
      '<span class="pin">2</span> Reason for Decline is required in both apps.',
      '<b>PO decision pending:</b> keep the v1 popup, or accept inline fields. Not filed as a bug until the PO answers.',
      'Not checked: v2 behaviour from a fund saved at Pre-One Pager. In v1 that move shows no popup.'],
     'v1 popup Apply was never clicked.')

# ---------- FT-5 KS-1349 ----------
L = '<span class="lock">&#128274; locked</span>'; E = 'editable'
rows = [('Fund Manager, Business Address, Primary Contact, Email', L, L, L, L), ('Fund Name, Fund Liquidity Type', L, L, L, L),
        ('<b>Lowest Level Sub-Asset Class</b>', L, '<span class="no">editable, required</span>', L, '<span class="no">editable, required</span>'),
        ('Asset Class, L1, L2 (derived)', L, L, L, L), ('Primary and Secondary Responsible', L, L, L, L),
        ('Target Close Date, Docs Due Date', L, L, L, L), ('Reporting Currency, Funding Amount, Closed Size, Vintage', L, L, L, L),
        ('Stage control', E, E, L, L), ('Business Phone, Description, Sector, Geography, LPAC Seat, Tracking Error', E, E, E, E),
        ('Fee terms and Liquidity fields', E + ' (rules apply)', E, E + ' (rules apply)', E)]
tb = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in rows)
page('KS-1349_FT-5_locks-memo-rfa.html', 'KS-1349', 'FT-5', 'Field locks at Memo and RFA, v1 vs v2',
     'Memo: fund 846153728 (Drawdown). RFA: fund 176328192 (General). One row differs: see KS-1356.',
     '<section class="panel"><div class="cap">Lock map</div><table><thead><tr><th style="width:40%">Field</th><th>Memo · v1</th><th>Memo · v2</th><th>RFA · v1</th><th>RFA · v2</th></tr></thead><tbody>' + tb + '</tbody></table></section>',
     ['Saved at Memo and RFA, every locked field in v1 is locked in v2, except Lowest Level Sub-Asset Class (KS-1356).',
      'Locked fields cannot be changed by any route, including Copy from model parameters. Not yet checked.',
      '"Rules apply": conditional fields such as Catch Up % stay disabled until their controlling answer allows them (KS-1347).'],
     'Read from the form only; nothing was saved.')

# ---------- FT-2 KS-1346 ----------
def chips(xs, cls='chip'):
    return '<div class="chips">' + ''.join(f'<span class="{cls}">{x}</span>' for x in xs) + '</div>'
base = ['Fund Manager', 'Primary Contact', 'Fund Name', 'Fund Liquidity Type', 'Lowest Level Sub-Asset Class', 'Primary Responsible']
g1 = ['Primary Contact Email', 'Sector', 'Geography', 'Tracking Error', 'Management Fee', 'Management Fee Paid', 'Performance Fee', 'Catch Up', 'Crystallization']
gm = ['Business Address', 'Description', 'Secondary Responsible', 'Target Close Date', 'Docs Due Date', 'Reporting Currency', 'Funding Amount', 'Closed Size', 'Vintage', 'Lockup', 'Lockup length', 'Liquidity Frequency', 'Notice Days', 'Investor Gate', 'Soft Lockup Fee %', 'Receipt Days', 'Holdback']
d1 = ['Primary Contact Email', 'Sector', 'Geography', 'Tracking Error']
dm = ['Business Address', 'Description', 'Secondary Responsible', 'Target Close Date', 'Docs Due Date', 'Reporting Currency', 'Funding Amount', 'Closed Size', 'Vintage', 'Mgt Fee During + On', 'Step Up/Down During', 'Mgt Fee After + On', 'Step Up/Down After', 'GP Carry', 'Carry Gross or Net', 'Preferred Return', 'Catch Up', 'Stepup Carry']
def col(title, xs, extra, n):
    return f'<section class="panel"><div class="cap">{title} · {n}</div><div class="inside">{chips(xs, "chip base" if title.startswith("Pre") else "chip")}' \
        + (f'<div class="label">v2 also marks</div><div class="chips">' + ''.join(f'<span class="{"chip" if x == "Fund Pipeline Status" else "chip x"}">{x}</span>' for x in extra) + '</div>' if extra else '<p class="small"><span class="ok">No extras in v2.</span></p>') + '</div></section>'
body = '<h2>General and Tranche-Based (identical)</h2><div class="grid3">' + col('Pre-One Pager', base, ['Fund Pipeline Status', 'Hurdle Fixed/Relative · KS-1351', 'Hurdle Rate · KS-1351', 'Hurdle Type · KS-1351', 'Ramp Type · KS-1351'], '6') \
    + col('One Pager adds', g1, ['Catch Up %-age · KS-1353'], '+9') + col('Memo adds', gm, ['Lockup length, Soft fee whatever Lockup says · KS-1354'], '+17') + '</div>' \
    + '<h2 class="spaced">Drawdown</h2><div class="grid3">' + col('Pre-One Pager', base, ['Fund Pipeline Status'], '6') + col('One Pager adds', d1, [], '+4') \
    + col('Memo adds', dm, ['Mgt Fee Floor During/After · KS-1355', 'Stepup Carry % · KS-1355'], '+18') + '</div>'
page('KS-1346_FT-2_required-by-stage.html', 'KS-1346', 'FT-2', 'Required fields by stage, v1 baseline and v2 extras',
     'Grey and white chips are the v1 required set; each stage adds to the one before. Red chips are extra fields v2 marks required, with the bug that covers them. Fund Pipeline Status is the v2 stage control, so it is expected.',
     body,
     ['Pre-One Pager, One Pager and Memo match v1 apart from the red chips.',
      'Fund Pipeline Status being required in v2 is expected: it is the v2 stage control.',
      'Still to record: required sets at Back Burner, Turned Down and RFA. In v1 they need the popup Apply, which was avoided.'],
     'Funds: 386570240 (General / Tranche set in the form), 846153728 (Drawdown). Drawdown Memo list counts each paired field once.')

# ---------- FT-3 KS-1347 ----------
R = [('Hurdle Status', 'No / blank', 'F/R, Type, Ramp disabled; Rate hidden', 'all four required; Fixed % shown', 'KS-1351'),
     ('Hurdle Status', 'Yes', 'F/R, Type, Ramp required', 'same', '—'),
     ('Hurdle F/R', 'Fixed', 'Hurdle Rate shown, required', 'same', '—'),
     ('Hurdle F/R', 'Relative', 'Benchmarks table + Fixed % (0); Rate hidden', 'Rate still required; no table', 'KS-1352'),
     ('Catch Up', 'No / blank', 'Catch Up % disabled', 'Catch Up % required', 'KS-1353'),
     ('Lockup', 'None', 'length = 0, disabled; Soft fee disabled', 'both required', 'KS-1354'),
     ('Lockup', 'Hard', 'length required; Soft fee disabled', 'both required', 'KS-1354'),
     ('Lockup', 'Soft', 'both required', 'same', '—'),
     ('Step Up/Down (During, After)', 'No / blank', 'rate and floor disabled', 'rate enabled, floor required', 'KS-1355'),
     ('Stepup Carry', 'No / blank', 'Stepup Carry % disabled', 'Stepup Carry % required', 'KS-1355'),
     ('Sidepocket Probability', '100% / 50%', 'no dependent change', 'same', '—'),
     ('Stage', '0 or T (from One Pager)', 'popup: Killed By, Reason for Decline', 'inline fields', 'KS-1348 (PO)')]
tb = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td class="{"ok" if d=="same" else "no"}">{d}</td><td>{e}</td></tr>' for a, b, c, d, e in R)
page('KS-1347_FT-3_conditional-rules.html', 'KS-1347', 'FT-3', 'Conditional fields: v1 rule vs v2 lab',
     'Every option of each controlling field was tried in the form, on funds 386570240 and 846153728.',
     '<section class="panel"><div class="cap">Decision table</div><table><thead><tr><th style="width:17%">Control</th><th style="width:14%">Option</th><th>v1 dependent fields</th><th>v2 lab</th><th style="width:12%">Ticket</th></tr></thead><tbody>' + tb + '</tbody></table></section>',
     ['Every row reads "same" before FT-3 closes.',
      'Not yet checked: Lowest Level Sub-Asset Class → sections shown and Tracking Error default (KS-743).',
      'Each red row has its own mockup on the linked bug.'],
     'v1 code references: <code>hurdleStatus_onDataChanged</code>, <code>hurdleFixed_onDataChanged</code>, <code>catchUp_onDataChanged</code>.')

# ---------- Epic KS-1343 ----------
E = [('Field inventory, General/Tranche (46) and Drawdown (42)', 'ok', 'Match', 'KS-1345'),
     ('Required fields by stage', 'ok', 'Match, apart from conditional extras', 'KS-1346'),
     ('Hurdle Status controls hurdle fields', 'no', 'Not built', 'KS-1351'),
     ('Relative hurdle → Hurdle Benchmarks table', 'no', 'Field missing', 'KS-1352'),
     ('Catch Up controls Catch Up %', 'no', 'Not built', 'KS-1353'),
     ('Lockup controls length and Soft fee', 'no', 'Not built', 'KS-1354'),
     ('Drawdown Step Up/Down and Stepup Carry', 'no', 'Not built', 'KS-1355'),
     ('Stage options from each saved stage', 'ok', 'Match', 'KS-1348'),
     ('Back Burner / Turned Down: popup vs inline', 'pend', 'PO decision', 'KS-1348'),
     ('Locks at Memo and RFA', 'no', 'Match except Lowest Level', 'KS-1349 · KS-1356'),
     ('Private Fund tab', 'pend', 'Not started', 'KS-1350')]
tb = ''.join(f'<tr><td>{a}</td><td class="{c}">{t}</td><td>{k}</td></tr>' for a, c, t, k in E)
page('KS-1343_overview_ui-rule-status.html', 'KS-1343', 'Overview', 'Fund Setup tab UI rules: where v2 stands',
     'Public Fund, Fund Setup tab, compared at Pre-One Pager, One Pager, Memo and RFA. Fields and required marks match v1; the conditional rules are not built.',
     '<section class="panel"><div class="cap">Status by area</div><table><thead><tr><th style="width:50%">Area</th><th>Result</th><th>Ticket and mockup</th></tr></thead><tbody>' + tb + '</tbody></table></section>',
     ['Each bug and story carries its own mockup sheet.',
      'Save is out of scope while the Finpilot push freeze holds.',
      'No mockups for FT-0 (test data), FT-1 (inventory, covered by the result doc) and FT-6 (not started).'],
     'Result doc: <code>Fund_Setup_UI_Rules_v1_vs_v2lab_2026-12-15.md</code>.')
print('ok', len([x for x in os.listdir(D) if x.endswith('.html')]))
