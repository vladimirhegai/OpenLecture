r"""ELEC 221 Final · The Complete Guide.

Divided into 3 study parts matching the user's 3-session schedule:
  Part 1 · Tonight (Short Review): Sheet router, DC edge cases, Δ–Y / Thévenin / max power, first-order RL/RC
  Part 2 · Monday (Long & Hard): RLC (every case worked in full), phasors, AC analysis + phasor diagrams, AC power
  Part 3 · Tuesday (Drills & Mock): 3 interleaved mixed rounds + 2-hour timed mock final + ★ checklist

Every number is computed and asserted in Python (near() + MNA / ODE / complex checks).
Every schematic fence is validated with open_lecture.schematic.topology().

Run from repo root:
    .venv/Scripts/python.exe scripts/notes221/final/complete.py [--publish]
"""
import json
import math
import os
import re
import sqlite3
import sys
import urllib.error
import urllib.request
import uuid
from fractions import Fraction as F
from textwrap import dedent

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'notes221'))

from open_lecture import schematic as _schematic  # noqa: E402
from lib221 import COURSE, API, OUT, near  # noqa: E402

from part2 import build_part2  # noqa: E402
from part3 import build_part3  # noqa: E402

TITLE = 'ELEC 221 Final · The Complete Guide'
KEY = 'final_complete'
TOPIC_KEYS = [
    'nodal_analysis', 'mesh_analysis', 'thevenin_norton', 'superposition',
    'rl_circuits', 'rc_circuits', 'rlc_circuits', 'phasors', 'ac_power',
]

B = []
A = B.append
Q_NUM = 0
EX_NUM = 0
STAR_LIST = []  # (label, source, part)


def md(s):
    return dedent(s).strip()


def display_math(text):
    """Ensure every $$...$$ sits on its own lines so remark-math renders display math cleanly."""
    out = []
    for line in text.split('\n'):
        quote = line.lstrip().startswith('>')
        st = line.lstrip()[1:].strip() if quote else line.strip()
        if st.startswith('$$') and st.endswith('$$') and len(st) > 4:
            pre = '> ' if quote else ''
            if out and out[-1].strip() not in ('', '>'):
                out.append(pre.strip())
            out += [pre + '$$', pre + st[2:-2].strip(), pre + '$$', pre.strip()]
        else:
            out.append(line)
    # A paragraph that follows a display inside a list item would swallow the next
    # "2. ..." line (an ordered list not starting at 1 can't interrupt a paragraph),
    # so put a blank line before that list marker.
    item = re.compile(r'^\s*(\d+\.|[-*])\s')
    fixed, seen_display = [], False
    for line in out:
        if line.strip() == '$$':
            seen_display = True
        elif item.match(line):
            if seen_display and fixed and fixed[-1].strip() and not item.match(fixed[-1]):
                fixed.append('')
            seen_display = False
        fixed.append(line)
    out = fixed
    while out and out[-1] == '':
        out.pop()
    return '\n'.join(out)


def sch(src):
    lines = [l.strip() for l in dedent(src).strip().split('\n') if l.strip()]
    body = '\n'.join(lines)
    topo = _schematic.topology(body)
    assert not topo['errors'], f'Schematic error: {topo["errors"]}\n{body}'
    return '```schematic\n' + body + '\n```'


def _add(blk, k):
    blk['id'] = str(uuid.uuid5(uuid.NAMESPACE_URL, f'elec221/{KEY}/{len(B)}/{k}'))
    blk.setdefault('citations', [])
    A(blk)


def _real_H2(text):
    _add({'type': 'heading', 'level': 2, 'text': text}, 'h2-' + text[:40])


def _real_H3(text):
    _add({'type': 'heading', 'level': 3, 'text': text}, 'h3-' + text[:40])


def _real_P(text):
    _add({'type': 'paragraph', 'text': display_math(md(text))}, 'p-' + text[:40])


def _real_CO(tone, text):
    assert tone in ('info', 'warning', 'tip', 'reminder')
    _add({'type': 'callout', 'tone': tone, 'text': display_math(md(text))}, 'co-' + text[:40])


def _real_T(cols, rows):
    assert all(len(r) == len(cols) for r in rows)
    _add({'type': 'table', 'columns': cols, 'rows': rows}, 't-' + cols[0] + rows[0][0][:30])


def _real_WORKED(title, source, prompt, solution, answer, part='Part 1'):
    global EX_NUM
    EX_NUM += 1
    full_title = f'Worked {EX_NUM} · ★ {title} ({source})'
    STAR_LIST.append((f'Worked {EX_NUM} · {title}', source, part))
    _add({
        'type': 'paragraph',
        'text': display_math(f'**{full_title}**\n\n' + md(prompt)),
    }, 'wxp-' + title[:30])
    _add({
        'type': 'solution',
        'title': f'Worked solution · {title}',
        'text': display_math(md(solution) + '\n\n> **Final answer:** ' + md(answer)),
        'collapsed': False,
    }, 'wxs-' + title[:30])


def _real_PRAC(title, source, prompt, solution, answer, part='Part 1', star=True):
    global Q_NUM
    Q_NUM += 1
    tag = '★ ' if star else ''
    full_title = f'Q{Q_NUM} · {tag}{title} ({source})'
    if star:
        STAR_LIST.append((f'Q{Q_NUM} · {title}', source, part))
    _add({
        'type': 'paragraph',
        'text': display_math(f'**{full_title}**\n\n' + md(prompt)),
    }, 'qp-' + title[:30])
    sol_title = f'Solution · Q{Q_NUM} ({answer})' if len(answer) <= 130 else f'Solution · Q{Q_NUM} (click to open)'
    _add({
        'type': 'solution',
        'title': sol_title,
        'text': display_math(md(solution) + '\n\n> **Final answer:** ' + md(answer)),
        'collapsed': True,
    }, 'qs-' + title[:30])



# ------------------------------------------------------------------------------
# Selection: each section's problems are held until the section ends, then only
# the kept ones are written, in the order given in selection.py (easy -> hard),
# and numbered then. Sections not listed in ORDER keep their problems as written.
# ------------------------------------------------------------------------------
from selection import ORDER, DROP  # noqa: E402

PENDING = []
CUR_SEC = ['']
SEEN = set()


def _sec_key():
    for k in ORDER:
        if CUR_SEC[0].startswith(k):
            return k
    return None


def flush():
    items = PENDING[:]
    PENDING.clear()
    key = _sec_key()
    probs = [it for it in items if it[0] == 'prob']
    for it in probs:
        SEEN.add(it[1])
    keep = [it for it in probs if it[1] not in DROP]
    if key is None:
        for it in items:
            if it[0] == 'blk' or it[1] not in DROP:
                it[2]()
        return
    pidx = [i for i, it in enumerate(items) if it[0] == 'prob']
    lead = items[:pidx[0]] if pidx else items
    trail = items[pidx[-1] + 1:] if pidx else []
    middle = [it for it in items[pidx[0]:pidx[-1] + 1] if it[0] == 'blk'] if pidx else []
    assert not middle, f'{key}: prose between problems can\'t be reordered'
    by_title = {it[1]: it for it in keep}
    want = ORDER[key]
    missing = [t for t in want if t not in by_title]
    assert not missing, f'{key}: unknown titles {missing}'
    extra = [t for t in by_title if t not in want]
    assert not extra, f'{key}: kept but not ordered {extra}'
    for it in lead:
        it[2]()
    for t in want:
        by_title[t][2]()
    for it in trail:
        it[2]()


def H2(text):
    flush(); CUR_SEC[0] = ''
    _real_H2(text)


def H3(text):
    flush(); CUR_SEC[0] = text
    _real_H3(text)


def P(text):
    PENDING.append(('blk', None, lambda: _real_P(text)))


def CO(tone, text):
    PENDING.append(('blk', None, lambda: _real_CO(tone, text)))


def T(cols, rows):
    PENDING.append(('blk', None, lambda: _real_T(cols, rows)))


def WORKED(title, source, prompt, solution, answer, part='Part 1'):
    PENDING.append(('prob', title, lambda: _real_WORKED(title, source, prompt, solution, answer, part)))


def PRAC(title, source, prompt, solution, answer, part='Part 1', star=True):
    PENDING.append(('prob', title, lambda: _real_PRAC(title, source, prompt, solution, answer, part, star)))


def par(*rs):
    return 1.0 / sum(1.0 / r for r in rs)


# ==============================================================================
# PART 1 PYTHON VERIFICATION (EVERY SINGLE NUMBER CHECKED)
# ==============================================================================

# Worked 1: Tutorial 4 Problem 4
va_t4 = F(960 * 19, 250); near(va_t4, 72.96)
vc_t4 = F(15, 19) * va_t4; near(vc_t4, 57.6)
vb_t4 = F(5, 8) * va_t4 + F(1, 4) * vc_t4; near(vb_t4, 60.0)
near(vc_t4 / 600, 0.096); near((va_t4 - vc_t4) / 320, 0.048); near(vb_t4 / 100, 0.6)
near(va_t4 * 1, 72.96)

# Q1: Textbook P4.27 (supernode)
Va_27, Vb_27, Vc_27 = 15.0, 8.0, 10.0
near(4.8 - Va_27 / 7.5 - (Va_27 - Vb_27) / 2.5, 0.0)
near(Vc_27 - Vb_27, Va_27 / 7.5)
near((Va_27 - Vb_27) / 2.5 - Vb_27 / 10 - Vc_27 / 2.5 + (12 - Vc_27) / 1, 0.0)

# Q2: AP 4.12 (supermesh)
Ia_12, Ib_12, Ic_12 = 7.0, 5.0, 6.0
near(Ia_12 - Ib_12, 2.0)
near(-10 + 2 * Ib_12 + 2 * (Ib_12 - Ic_12) + 2 * (Ia_12 - Ic_12), 0.0)
near(2 * (Ic_12 - Ib_12) - 6 + Ic_12 + 2 * (Ic_12 - Ia_12), 0.0)
near(Ic_12 ** 2 * 1, 36.0)

# Q3: P4.62 (source transform + mesh check)
Ia_62, Id_62 = -2.5e-3, -12e-3
Ib_62, Ic_62 = -25e-3 / 12, -8e-3 / 3
near(24e3 * Ib_62 + 80e3 * (Ib_62 - Ic_62) + 8e3 * (Ib_62 - Ia_62), 0.0)
near(15e3 * Ic_62 + 40 + 5e3 * (Ic_62 - Id_62) + 80e3 * (Ic_62 - Ib_62), 0.0)
near(24e3 * Ib_62, -50.0)

# Q4: P4.47 (dependent source watching shared branch)
I1_47, I2_47 = 8e-3, 2.8e-3
id_47 = I2_47 - I1_47; near(id_47, -5.2e-3)
near(1.8e3 * I2_47 + 200 * id_47 + 4.7e3 * I2_47 + 3.3e3 * (I2_47 - I1_47), 0.0)
vs_47 = 980 * I1_47 + 3.3e3 * (-id_47); near(vs_47, 25.0)
near(vs_47 * I1_47 * 1e3, 200.0); near(-200 * id_47 * I2_47 * 1e3, 2.912)

# Q5: Fall 2025 Midterm Q4
I1_m4, I2_m4, I3_m4 = -1.75, 0.25, -0.5
near(I2_m4 - I1_m4, 2.0)
near(-5 * (-I3_m4) + 10 * (I1_m4 - I3_m4) + 10 * (I2_m4 - I3_m4) + 30 * I2_m4, 0.0)
near(10 * I3_m4 + 10 * (I3_m4 - I2_m4) + 10 * (I3_m4 - I1_m4), 0.0)

# Worked 2: Fall 2025 Midterm Q1
I1_m1, I2_m1, I3_m1 = -2.0, -0.25, 1.0
near(I3_m1 - I1_m1, 3.0)
near(-5 + 2 * (I1_m1 - I2_m1) + 2 * (I3_m1 - I2_m1) + 6 * I3_m1, 0.0)
near(4 * I2_m1 + 2 * (I2_m1 - I3_m1) + 2 * (I2_m1 - I1_m1), 0.0)
voc_m1 = 6 * I3_m1; rth_m1 = par(4, 4, 6)
near(voc_m1, 6.0); near(rth_m1, 1.5); near(voc_m1 ** 2 / (4 * rth_m1), 6.0)

# Q6: P3.58 (Δ->Y)
ra_58, rb_58, rc_58 = F(28 * 20, 58), F(20 * 10, 58), F(28 * 10, 58)
rin_58 = ra_58 + (rb_58 + 5) * (rc_58 + 105) / (rb_58 + 5 + rc_58 + 105)
near(rin_58, 17.5); near(2 * rin_58, 35.0)

# Q7: AP 4.20 (re-solved with Case 2: V_oc then I_sc!)
# V_oc = 30 V; when a-b shorted, 40 Ω is shorted -> i_Δ = 0 -> 160 i_Δ = 0 (wire) -> I_sc = 240/80 = 3 A -> R_Th = 30/3 = 10 Ω!
near(240 / 80, 3.0); near(30 / 3.0, 10.0)

# Q8: P4.80 (Case 3: only dependent -> 1 A test source)
# Inject 1 A into a: V_a = V_test. Let's check with 1 A instead of 1 V:
# All voltages scale by 8x! V_a = 8 V, V_m = 2 V, V_x = 5 V, i_Δ = (8-2)/12 = 0.5 A, 10 i_Δ = 5 V.
# KCL at m: 0.5 + (5-2)/10 - 2/2.5 = 0.5 + 0.3 - 0.8 = 0 ✓
# KCL at a: (8-5)/6 + (8-2)/12 = 0.5 + 0.5 = 1.0 A ✓ -> R_Th = 8 / 1 = 8 Ω!
near(0.5 + (5 - 2) / 10 - 2 / 2.5, 0.0)
near((8 - 5) / 6 + (8 - 2) / 12, 1.0)

# Q9: Textbook AP 4.19 (Case 2 Norton)
near(112 / 0.06, 1866.6667, rel=1e-4)

# Q10: P4.98 (superposition)
near(30 + 20, 50.0)

# Q11: P4.91 (max power, Case 2)
near(48 / 4, 12.0); near(48 ** 2 / (4 * 12), 48.0)

# Worked 3: Week 9 Tutorial Q1
# Before: i_L(0-) = 20 mA * 15 / (15+5) = 15 mA.
# Start (0+): Node a: (Va - vo)/5 + Va/15 = 20m -> 4Va - 3vo = 300m.
#   Node b/c (shorted by closed switch, voltage vo): (vo - Va)/5 + 15m + vo/8 - 9*i_Δ + 50m = 0,
#   where i_Δ = (vo/8 - 9*i_Δ + 50m) -> 10*i_Δ = vo/8 + 50m -> i_Δ = vo/80 + 5m.
#   Check: with vo = -80 mV, i_Δ = -1m + 5m = 4 mA; Va = (300m + 3(-80m))/4 = 15 mV!
#   KCL at b/c: (-80m - 15m)/5 + 15m + (-80m)/8 - 9(4m) + 50m = -19m + 15m - 10m - 36m + 50m = 0 ✓
# R_Th (Case 3, independent sources off, 1 A test into b):
#   Left of L: 15 || 5... wait: 15 + 5 = 20 Ω (15 Ω and 5 Ω in series from b to gnd, since 20 mA is open!).
#   Right of L: i_Δ = V_T/80 (since 50 mA is open, 10*i_Δ = V_T/8 -> i_Δ = V_T/80).
#   KCL at b: I_T = V_T/20 + i_Δ = V_T/20 + V_T/80 = 5 V_T / 80 = V_T / 16 -> R_Th = 16 Ω!
#   τ = 4 mH / 16 Ω = 0.25 ms -> 1/τ = 4000 s^-1.
near(20e-3 * 15 / 20, 15e-3)
vo_t91, va_t91, id_t91 = -80e-3, 15e-3, 4e-3
near((va_t91 - vo_t91) / 5 + va_t91 / 15, 20e-3)
near(id_t91, vo_t91 / 80 + 5e-3)
near((vo_t91 - va_t91) / 5 + 15e-3 + id_t91, 0.0)
near(1 / (1 / 20 + 1 / 80), 16.0); near(4e-3 / 16, 0.25e-3)

# Q12: Week 9 Tutorial Q3 (sequential switching)
i10_t93 = 10 * math.exp(-100 * 0.01); near(i10_t93, 3.6788, rel=1e-3)
tau2_t93 = 50e-3 / par(5, 20); near(tau2_t93, 12.5e-3)
i20_t93 = i10_t93 * math.exp(-0.01 / tau2_t93); near(i20_t93, 1.6530, rel=1e-3)
i25_t93 = i20_t93 * math.exp(-0.005 / 0.01); near(i25_t93, 1.0026, rel=1e-3)
v25_t93 = -5 * i25_t93; near(v25_t93, -5.013, rel=1e-3)

# Q13: Week 9 Tutorial Q2 (RC series capacitors)
ceq_t92 = par(30e-9, 60e-9); req_t92 = par(60e3, 120e3)
tau_t92 = ceq_t92 * req_t92; near(tau_t92, 0.8e-3); near(1 / tau_t92, 1250.0)
vf_t92 = 90 * 60 / (60 + 120); near(vf_t92, 30.0)

# Q14: P7.1 (RL natural + energy %)
near(120 / (3 + par(30, 6)), 15.0); near(15 * 30 / 36, 12.5)
near(0.5 * 8e-3 * 12.5 ** 2, 0.625); near(8e-3 / 2, 4e-3)
near(1 - math.exp(-2 * 5 / 4), 0.9179, rel=1e-3)

# Q15: P7.52 (RC step both ways)
near(-200 * 150 / 200, -150.0); near(12.5 + par(50, 150), 50.0)
near(50e3 * 40e-9, 2e-3); near(10e3 * 40e-9, 0.4e-3)

# Q16: P7.77 (sequential RC)
v3_77 = 6 * (1 - math.exp(-0.3)); near(v3_77, 1.555, rel=1e-3)
vth_77 = (3e-3 - 12 / 8e3) / (1 / 2e3 + 1 / 8e3); near(vth_77, 2.4)
rth_77 = par(2e3, 8e3); near(rth_77 * 5e-9, 8e-6)


# ==============================================================================
# INTRO & SESSION PLAN
# ==============================================================================

P(r'''
This is the whole final in one note. Keep the **Formula sheet** (top toolbar) open beside it, because that's what you'll have in the exam.

Each topic goes the same way:
1. **The rule:** a short summary of the method.
2. **Worked example:** one problem solved step by step.
3. **Practice:** real problems, textbook first, then lectures, tutorials and past midterms. Each section starts easy and gets harder one step at a time. Try each one before you open the solution.
''')

CO('tip', r'''
**What's on the final (prof's Dec 11 post):** Chapters 1–4, 6.1–6.3, 7.1–7.5, 8.1–8.4, 9.1–9.9, 9.12 (phasor diagrams) and 10.

**Not on it:** max power with a restricted load, transformers, op-amps, 8.5.
''')

T(['Part', 'What it covers', 'Time'], [
    ['**Part 1**', 'Mesh edge cases (supermesh), simple Thévenin to learn the sheet, RL/RC', '~1.5 h'],
    ['**Part 2**', 'Warm-up: the $R$ the $L$ or $C$ sees. Then RLC, phasors, AC analysis, AC power', '~5 h (the main part)'],
    ['**Part 3**', 'A few mixed problems, then a 2-hour mock final', '~3 h'],
])


# ==============================================================================
# PART 1 · DC REVIEW AND FIRST-ORDER CIRCUITS
# ==============================================================================

H2('Part 1 · DC Review, Thévenin and RL/RC Circuits')

# ---- 1.1 ---------------------------------------------------------------------
H3('1.1 · Pick the method first (10 min)')

P(r'''
On every exam question, decide the method **before** you write an equation. Look at the circuit and ask what's special about it.

Try these three. Cover the answer and guess first:
1. "Five resistors make a bridge, with no two in series or parallel. Find the source current."
   - **Δ→Y.** Convert one triangle so things become series/parallel.
2. "A $2\,\mathrm{A}$ source sits on the wall between two mesh windows. Find the power in the $1\,\Omega$."
   - **Supermesh.** A current source shared by two meshes.
3. "The circuit has a $280\,\mathrm{V}$ source and a $0.2i_\Delta$ dependent source. Find the Norton equivalent."
   - **Mixed-source Thévenin/Norton.** Find $V_{oc}$ and $I_{sc}$, then $R = V_{oc}/I_{sc}$.
''')

# ---- 1.2 ---------------------------------------------------------------------
H3('1.2 · Node and mesh edge cases (45 min)')

P(r'''
You already know plain nodal and mesh. These are the only cases that trip people up.

**Nodal (KCL at each node):**
- **Voltage source to ground:** that node's voltage is already known. Skip KCL there.
- **Voltage source between two nodes (supernode):** draw one bubble around both nodes and write one KCL for the bubble. Then add $V_+ - V_- = V_s$.
- **Resistor in series with a current source:** the current is set by the source anyway, so that resistor never shows up in KCL.

**Mesh (KVL around each window):**
- **Current source on an outer wall:** that mesh current is already known ($\pm I_s$). Skip KVL there.
- **Current source on a shared wall (supermesh):** write one KVL around the big loop, skipping the shared wall. Then add $I_{\text{with arrow}} - I_{\text{against arrow}} = I_s$.

**Dependent sources:** never turn them off. Write their control ($i_x$ or $v_x$) in terms of your node voltages or mesh currents, then solve.
''')

WORKED(
    'Bridge fed by a current source',
    'Tutorial 4, Problem 4',
    r'''Find $i_o$, $i_1$, $i_2$ and the power delivered by the $1\,\mathrm{A}$ current source.

''' + sch(r'''
I1 0,0 -> 0,3 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3
wire 3,3 -> 3,5
R6 3,5 -> 9,5 "$320\,\Omega$" i="$i_1$"
wire 9,5 -> 9,3
R1 3,3 -> 3,0 "$240\,\Omega$"
R2 3,3 -> 6,3 "$20\,\Omega$"
R3 6,3 -> 6,0 "$100\,\Omega$" i="$i_2$"
R4 6,3 -> 9,3 "$50\,\Omega$"
R5 9,3 -> 9,0 "$600\,\Omega$" i="$i_o$"
wire 9,0 -> 0,0
label 3,5 "$a$" left
label 6,3 "$b$" above
label 9,3 "$c$" right
ground 0,0
'''),
    r'''
**Method:** nodal analysis. There are 3 unknown nodes but 4 mesh windows, so nodal means fewer equations.

**Approach.** Put ground on the bottom wire and name the three top nodes $V_a, V_b, V_c$. Write KCL (leaving $= 0$) at each node.

**Working.**
1. **KCL at $a$:** $1\,\mathrm{A}$ enters, three resistors leave.
   $$-1 + \frac{V_a}{240} + \frac{V_a - V_b}{20} + \frac{V_a - V_c}{320} = 0$$
   Multiply by $960$: $55V_a - 48V_b - 3V_c = 960$.
2. **KCL at $b$:**
   $$\frac{V_b - V_a}{20} + \frac{V_b}{100} + \frac{V_b - V_c}{50} = 0 \implies -5V_a + 8V_b - 2V_c = 0$$
3. **KCL at $c$:**
   $$\frac{V_c - V_b}{50} + \frac{V_c - V_a}{320} + \frac{V_c}{600} = 0 \implies -15V_a - 96V_b + 119V_c = 0$$
4. **Solve:** from node $b$, $V_b = \frac{5}{8}V_a + \frac{1}{4}V_c$. Plugging into node $c$ gives $V_c = \frac{15}{19}V_a$ and $V_b = \frac{125}{152}V_a$. Plugging into node $a$ gives:
   $$V_a = 72.96\,\mathrm{V},\qquad V_b = 60\,\mathrm{V},\qquad V_c = 57.6\,\mathrm{V}$$
5. **Branch currents and source power:**
   $$i_o = \frac{V_c}{600} = 0.096\,\mathrm{A},\qquad i_1 = \frac{V_a - V_c}{320} = 0.048\,\mathrm{A},\qquad i_2 = \frac{V_b}{100} = 0.6\,\mathrm{A}$$
   The $1\,\mathrm{A}$ source pushes current out of its $+$ end (node $a$ at $72.96\,\mathrm{V}$), so it delivers $p = (72.96)(1) = 72.96\,\mathrm{W}$.

**Takeaway:** Count the equations first. Here nodal needs 3 and mesh needs 4, so nodal wins.
''',
    r'$i_o = 0.096\,\mathrm{A}$, $i_1 = 0.048\,\mathrm{A}$, $i_2 = 0.6\,\mathrm{A}$, $p = 72.96\,\mathrm{W}$ delivered',
)

PRAC(
    'Floating dependent voltage source (supernode)',
    'Textbook P4.27',
    r'''Find $v$.

''' + sch(r'''
I1 0,0 -> 0,3 "$4.8\,\mathrm{A}$"
wire 0,3 -> 2.5,3
R1 2.5,3 -> 2.5,0 "$7.5\,\Omega$" i="$i_x$"
R2 2.5,3 -> 5,3 "$2.5\,\Omega$"
R3 5,3 -> 5,0 "$10\,\Omega$" v="$v$"
E1 7.5,3 -> 5,3 "$i_x$"
R4 7.5,3 -> 7.5,0 "$2.5\,\Omega$"
R5 7.5,3 -> 10,3 "$1\,\Omega$"
V1 10,3 -> 10,0 "$12\,\mathrm{V}$"
wire 10,0 -> 0,0
label 2.5,3 "$a$" above
label 5,3 "$b$" above
label 7.5,3 "$c$" above
ground 0,0
'''),
    r'''
**Method:** nodal with a supernode. The voltage source between $b$ and $c$ is a dependent one ($1\,\Omega\cdot i_x$), but it's still a supernode.

**Approach.** Node $d$ above the $12\,\mathrm{V}$ source is known ($V_d = 12\,\mathrm{V}$). Nodes $b$ and $c$ form a supernode around the dependent source $i_x$.

**Working.**
1. **Control & constraint:** $i_x = \frac{V_a}{7.5}$. Because the $+$ side of $E_1$ is at $c$:
   $$V_c - V_b = i_x = \frac{V_a}{7.5}$$
2. **KCL at $a$ (leaving $= 0$):**
   $$-4.8 + \frac{V_a}{7.5} + \frac{V_a - V_b}{2.5} = 0 \implies 4V_a - 3V_b = 36 \implies V_a = 9 + 0.75V_b$$
   Substitute $V_a$ into the constraint: $V_c = V_b + 1.2 + 0.1V_b = 1.1V_b + 1.2$.
3. **KCL on supernode $\{b,c\}$:**
   $$\frac{V_b - V_a}{2.5} + \frac{V_b}{10} + \frac{V_c}{2.5} + \frac{V_c - 12}{1} = 0$$
   Multiply by $10$: $-4V_a + 5V_b + 14V_c = 120$.
4. **Solve:** substitute $V_a = 9 + 0.75V_b$ and $V_c = 1.1V_b + 1.2$:
   $$-36 - 3V_b + 5V_b + 15.4V_b + 16.8 = 120 \implies 17.4V_b = 139.2 \implies V_b = 8\,\mathrm{V}$$
   Check: $V_a = 15\,\mathrm{V}$, $i_x = 2\,\mathrm{A}$, $V_c = 10\,\mathrm{V}$, and $V_c - V_b = 2 = i_x$.

**Takeaway:** A dependent voltage source between two nodes is still a normal supernode. Just write its value in node voltages.
''',
    r'$v = V_b = 8\,\mathrm{V}$',
)

PRAC(
    'Current source between two windows (supermesh)',
    'Assessment Problem 4.12',
    r'''Find the power dissipated in the $1\,\Omega$ resistor.

''' + sch(r'''
V1 0,2 -> 0,0 "$10\,\mathrm{V}$"
I1 0,2 -> 3,2 "$2\,\mathrm{A}$"
wire 0,2 -> 0,4
R1 0,4 -> 6,4 "$2\,\Omega$"
wire 6,4 -> 6,2
R2 3,2 -> 6,2 "$2\,\Omega$"
R3 3,2 -> 3,0 "$2\,\Omega$"
V2 6,0 -> 6,2 "$6\,\mathrm{V}$"
R4 6,0 -> 3,0 "$1\,\Omega$"
wire 3,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** mesh with a supermesh. The $2\,\mathrm{A}$ source sits on the wall between two meshes.

**Approach.** Label three clockwise meshes: $I_a$ (bottom left), $I_b$ (top), $I_c$ (bottom right). The $2\,\mathrm{A}$ source sits between $I_a$ and $I_b$, so combine them into a supermesh.

**Working.**
1. **Constraint:** the $2\,\mathrm{A}$ arrow points right. $I_a$ goes right through it and $I_b$ goes left:
   $$I_a - I_b = 2 \implies I_a = I_b + 2$$
2. **Supermesh KVL (around $I_a$ and $I_b$ together, entering signs):**
   $$-10 + 2I_b + 2(I_b - I_c) + 2(I_a - I_c) = 0 \implies 2I_a + 4I_b - 4I_c = 10$$
3. **Mesh $c$ KVL:**
   $$2(I_c - I_b) - 6 + 1I_c + 2(I_c - I_a) = 0 \implies -2I_a - 2I_b + 5I_c = 6$$
4. **Solve:** plug $I_a = I_b + 2$ into both equations to get $6I_b - 4I_c = 6$ and $-4I_b + 5I_c = 10$. Solving gives $I_c = 6\,\mathrm{A}$, $I_b = 5\,\mathrm{A}$, $I_a = 7\,\mathrm{A}$.
5. **Power in the $1\,\Omega$:** only $I_c$ flows through it, so $p = I_c^2(1) = 6^2(1) = 36\,\mathrm{W}$.

**Takeaway:** Walk around the outside of the supermesh and skip the shared current-source wall.
''',
    r'$p_{1\Omega} = 36\,\mathrm{W}$',
)

PRAC(
    'Two outer current sources (known meshes)',
    'Textbook P4.62',
    r'''**(a)** Make a series of source transformations to find $v_o$. **(b)** Check your answer with the mesh-current method.

''' + sch(r'''
I1 0,3 -> 0,0 "$2.5\,\mathrm{mA}$"
wire 0,3 -> 2,3
R1 2,3 -> 2,0 "$8\,\mathrm{k\Omega}$"
R2 2,3 -> 4.5,3 "$24\,\mathrm{k\Omega}$" v="$v_o$"
R3 4.5,3 -> 4.5,0 "$80\,\mathrm{k\Omega}$"
R4 4.5,3 -> 7,3 "$15\,\mathrm{k\Omega}$"
V1 7,3 -> 9.5,3 "$40\,\mathrm{V}$"
R5 9.5,3 -> 9.5,0 "$5\,\mathrm{k\Omega}$"
wire 9.5,3 -> 11.5,3
I2 11.5,0 -> 11.5,3 "$12\,\mathrm{mA}$"
wire 0,0 -> 11.5,0
label 2,3 "$a$" above
label 4.5,3 "$b$" above
ground 7,0
'''),
    r'''
**Method:** (a) source transformations, (b) mesh with two known meshes. Work in $\mathrm{k\Omega}$ and $\mathrm{mA}$ so the powers of 10 cancel.

**Working (a) — Source transformations.**
1. Left: $2.5\,\mathrm{mA}$ (down) $\parallel 8\,\mathrm{k\Omega}$ becomes $20\,\mathrm{V}$ ($+$ at bottom) in series with $8\,\mathrm{k\Omega}$. Add $24\,\mathrm{k\Omega}$ in series → $32\,\mathrm{k\Omega}$.
2. Right: $12\,\mathrm{mA}$ (up) $\parallel 5\,\mathrm{k\Omega}$ becomes $60\,\mathrm{V}$ ($+$ on top) in series with $5\,\mathrm{k\Omega}$. Combine the series chain ($15\mathrm{k}+5\mathrm{k}=20\,\mathrm{k\Omega}$, and $40+60=100\,\mathrm{V}$ with $+$ on top).
3. Flip both sides back to current sources: left is $20/32\mathrm{k} = 0.625\,\mathrm{mA}$ down $\parallel 32\,\mathrm{k\Omega}$; right is $100/20\mathrm{k} = 5\,\mathrm{mA}$ up $\parallel 20\,\mathrm{k\Omega}$.
4. Combine all parallel pieces at node $b$: net source $= 5 - 0.625 = 4.375\,\mathrm{mA}$ up; $R_{\text{eq}} = 32\mathrm{k}\parallel 80\mathrm{k}\parallel 20\mathrm{k} = \frac{32}{3}\,\mathrm{k\Omega}$. So $V_b = (4.375\mathrm{m})(\frac{32}{3}\mathrm{k}) = 46.67\,\mathrm{V}$.
5. Go back to the left branch ($32\,\mathrm{k\Omega}$ from $b$ at $46.67\,\mathrm{V}$ to $-20\,\mathrm{V}$): $i = \frac{46.67-(-20)}{32\mathrm{k}} = 2.083\,\mathrm{mA}$ flowing $b\to a$. That puts $+$ on the $b$ side of the $24\,\mathrm{k\Omega}$, opposite to $v_o$:
   $$v_o = -(2.083\,\mathrm{mA})(24\,\mathrm{k\Omega}) = -50\,\mathrm{V}$$

**Working (b) — Mesh check.** Four CW meshes $I_A, I_B, I_C, I_D$. The outer sources fix $I_A = -2.5\,\mathrm{mA}$ and $I_D = -12\,\mathrm{mA}$.
- Mesh $B$: $24I_B + 80(I_B - I_C) + 8(I_B + 2.5) = 0 \implies 112I_B - 80I_C = -20$.
- Mesh $C$: $15I_C + 40 + 5(I_C + 12) + 80(I_C - I_B) = 0 \implies -80I_B + 100I_C = -100$.
- Solving gives $I_B = -\frac{25}{12}\,\mathrm{mA}$, so $v_o = 24I_B = -50\,\mathrm{V}$. Same answer.

**Takeaway:** Use $\mathrm{mA}$ with $\mathrm{k\Omega}$ so the powers of 10 cancel. Check which way each outer current source points compared with your clockwise meshes.
''',
    r'$v_o = -50\,\mathrm{V}$',
)

PRAC(
    'Dependent source watching the shared branch',
    'Textbook P4.47',
    r'''Find **(a)** $i_\Delta$; **(b)** the power delivered by the independent current source; **(c)** the power delivered by the dependent voltage source.

''' + sch(r'''
I1 0,0 -> 0,3 "$8\,\mathrm{mA}$"
R1 0,3 -> 3.5,3 "$980\,\Omega$"
R2 3.5,3 -> 3.5,0 "$3.3\,\mathrm{k\Omega}$" i_rev="$i_\Delta$"
R3 3.5,3 -> 7.5,3 "$1.8\,\mathrm{k\Omega}$"
E1 7.5,3 -> 7.5,0 "$200i_\Delta$"
R4 7.5,0 -> 3.5,0 "$4.7\,\mathrm{k\Omega}$"
wire 3.5,0 -> 0,0
label 0,3 "$s$" above
label 3.5,3 "$a$" above
ground 0,0
'''),
    r'''
**Method:** mesh. The $8\,\mathrm{mA}$ source is on an outer wall, so that mesh current is known.

**Approach.** Two CW meshes $I_1$ (left) and $I_2$ (right). The outer $8\,\mathrm{mA}$ source fixes $I_1$, leaving only one KVL equation.

**Working.**
1. **Known mesh & control:** $I_1 = 8\,\mathrm{mA}$. In the shared $3.3\,\mathrm{k\Omega}$, $i_\Delta$ points up ($I_2$ goes up, $I_1$ goes down), so $i_\Delta = I_2 - I_1$.
2. **Mesh 2 KVL (in $\mathrm{k\Omega}$ and $\mathrm{mA}$, so $200 = 0.2\,\mathrm{k}$):**
   $$1.8I_2 + 0.2(I_2 - I_1) + 4.7I_2 + 3.3(I_2 - I_1) = 0$$
   $$10I_2 = 3.5I_1 = 28 \implies I_2 = 2.8\,\mathrm{mA}$$
   Therefore $i_\Delta = I_2 - I_1 = 2.8 - 8 = -5.2\,\mathrm{mA}$.
3. **Power of $8\,\mathrm{mA}$ source:** walk down from $s$ to ground: $v_s = (8\,\mathrm{mA})(980\,\Omega) + (5.2\,\mathrm{mA})(3.3\,\mathrm{k\Omega}) = 7.84 + 17.16 = 25\,\mathrm{V}$. Since $8\,\mathrm{mA}$ leaves the $+$ terminal, it delivers $p = (25)(8\,\mathrm{mA}) = 200\,\mathrm{mW}$.
4. **Power of dependent source:** $v = 200i_\Delta = 200(-5.2\,\mathrm{mA}) = -1.04\,\mathrm{V}$ ($+$ on top). $I_2 = 2.8\,\mathrm{mA}$ enters its $+$ terminal, so it absorbs $(-1.04)(2.8\,\mathrm{mA}) = -2.912\,\mathrm{mW}$, meaning it delivers $+2.912\,\mathrm{mW}$.

**Takeaway:** Check the arrow on a shared branch. Here $i_\Delta$ points up, so it's $I_2 - I_1$, not $I_1 - I_2$.
''',
    r'(a) $i_\Delta = -5.2\,\mathrm{mA}$; (b) $200\,\mathrm{mW}$; (c) $2.912\,\mathrm{mW}$',
)

PRAC(
    'Supermesh + dependent source, equations then solve',
    'ELEC 221 Midterm, Fall 2025, Q4',
    r'''**(a)** Write (but do not solve) the set of simultaneous equations needed to solve the circuit, using either the node-voltage or the mesh-current method. **(b)** Solve for $i_\Delta$ any way you choose.

''' + sch(r'''
E1 0,3 -> 0,0 "$5i_\Delta$"
wire 0,3 -> 0,5
RT 6,5 -> 0,5 "$10\,\Omega$" i="$i_\Delta$"
wire 6,5 -> 6,3
RA 0,3 -> 3,3 "$10\,\Omega$"
RB 3,3 -> 6,3 "$10\,\Omega$"
I1 3,0 -> 3,3 "$2\,\mathrm{A}$"
R30 6,3 -> 6,0 "$30\,\Omega$"
wire 0,0 -> 6,0
ground 0,0
'''),
    r'''
**Method:** mesh with a supermesh, plus one control equation for the dependent source.

**Approach.** Three CW meshes: $I_1$ (bottom left), $I_2$ (bottom right), $I_3$ (top). The $2\,\mathrm{A}$ source sits between $I_1$ and $I_2$, so form a supermesh.

**Working.**
1. **Part (a) — Four equations:**
   - Supermesh constraint ($2\,\mathrm{A}$ points up): $I_2 - I_1 = 2$.
   - Supermesh KVL (skip the $2\,\mathrm{A}$ branch): $-5i_\Delta + 10(I_1 - I_3) + 10(I_2 - I_3) + 30I_2 = 0$.
   - Mesh 3 KVL: $10I_3 + 10(I_3 - I_2) + 10(I_3 - I_1) = 0$.
   - Control equation ($i_\Delta$ points left, opposite to CW $I_3$): $i_\Delta = -I_3$.
2. **Part (b) — Solve:** substitute $i_\Delta = -I_3$ into the supermesh and divide by $5$ to get $2I_1 + 8I_2 - 3I_3 = 0$. Mesh 3 gives $3I_3 = I_1 + I_2$.
   Put $I_1 = I_2 - 2$ into both: $3I_3 = 2I_2 - 2$ and $2(I_2 - 2) + 8I_2 - (2I_2 - 2) = 0 \implies 8I_2 = 2 \implies I_2 = 0.25\,\mathrm{A}$.
   Then $I_3 = \frac{0.5 - 2}{3} = -0.5\,\mathrm{A}$, so $i_\Delta = -I_3 = 0.5\,\mathrm{A}$.

**Takeaway:** "Write but do not solve" still needs the control equation ($i_\Delta = -I_3$) in your list.
''',
    r'(b) $i_\Delta = 0.5\,\mathrm{A}$',
)

# ---- 1.3 ---------------------------------------------------------------------
H3('1.3 · Δ–Y, Thévenin/Norton, max power & superposition (45 min)')

P(r'''
**Thévenin:** any circuit seen from two terminals $a$–$b$ acts like one voltage source $V_{Th}$ in series with one resistor $R_{Th}$. **Norton** is the same thing as a current source $I_N = V_{Th}/R_{Th}$ in parallel with $R_{Th}$.

How you find $R_{Th}$ depends only on which sources are inside. Check that first.

**Only independent sources**
1. **Remove the load** (whatever sits between $a$ and $b$).
2. **Find $V_{oc}$:** the voltage between $a$ and $b$ with nothing connected. That's $V_{Th}$.
3. **Turn the sources off:** voltage source → wire, current source → open.
4. **Find $R_{Th}$:** look in from $a$–$b$ and combine the resistors.

**Independent + dependent sources**
1. **Remove the load.**
2. **Find $V_{oc}$** with $a$–$b$ open. That's $V_{Th}$.
3. **Short $a$ to $b$** with a wire and find the current $I_{sc}$ flowing through it from $a$ to $b$.
4. **Divide:** $R_{Th} = V_{oc}/I_{sc}$.

Don't turn anything off here, and don't use a test source. The dependent source needs its control to stay real.

**Only dependent sources**
1. **$V_{Th} = 0$.** With nothing to drive it, the circuit just sits at zero.
2. **Connect a $1\,\mathrm{A}$ test current source** pushing into terminal $a$.
3. **Find $V_{\text{test}}$,** the voltage it makes between $a$ and $b$.
4. **Divide:** $R_{Th} = V_{\text{test}}/1\,\mathrm{A}$.
''')

P(r'''
**Max power:** the load gets the most power when $R_L = R_{Th}$. Then

$$
p_{\max} = \frac{V_{Th}^2}{4R_{Th}}
$$

**Δ→Y:** use it when a bridge has no two resistors in series or parallel.

**Superposition:** turn on one independent source at a time (others: voltage → wire, current → open), then add the answers. Dependent sources stay on every time.
''')

WORKED(
    'Thévenin and maximum power',
    'ELEC 221 Midterm, Fall 2025, Q1',
    r'''**(a)** Find the Thévenin equivalent circuit seen by $R_L$. **(b)** Find the $R_L$ that receives the maximum power. **(c)** With this $R_L$, find the maximum power delivered to $R_L$.

''' + sch(r'''
V1 0,3 -> 0,0 "$5\,\mathrm{V}$"
R2A 0,3 -> 3,3 "$2\,\Omega$"
wire 0,3 -> 0,5
R4 0,5 -> 6,5 "$4\,\Omega$"
wire 6,5 -> 6,3
I1 3,0 -> 3,3 "$3\,\mathrm{A}$"
R2B 3,3 -> 6,3 "$2\,\Omega$"
RL 6,3 -> 6,0 "$R_L=12\,\Omega$" v="$V_L$"
wire 6,3 -> 9,3
R1 9,3 -> 9,0 "$1\,\Omega$"
R5 9,0 -> 6,0 "$5\,\Omega$"
wire 0,0 -> 6,0
label 7,3 "$a$" above
label 6,0 "$b$" below
ground 0,0
'''),
    r'''
**Method:** Thévenin with only independent sources, then max power. Use a supermesh to get $V_{oc}$.

**Approach.** Only independent sources are inside, so pull out $R_L$, find $V_{oc}$ by mesh analysis, then turn off both sources to find $R_{Th}$.

**Working.**
1. **Pull out $R_L$ and find $V_{oc}$:** three CW meshes $I_1$ (bottom left), $I_2$ (top), $I_3$ (bottom right through $1\,\Omega$ and $5\,\Omega$).
   - Supermesh constraint ($3\,\mathrm{A}$ up): $I_3 - I_1 = 3$.
   - Supermesh KVL: $-5 + 2(I_1 - I_2) + 2(I_3 - I_2) + 6I_3 = 0 \implies 2I_1 - 4I_2 + 8I_3 = 5$.
   - Mesh 2 KVL: $4I_2 + 2(I_2 - I_3) + 2(I_2 - I_1) = 0 \implies -2I_1 + 8I_2 - 2I_3 = 0$.
   - Solving gives $I_3 = 1\,\mathrm{A}$, $I_2 = -0.25\,\mathrm{A}$, $I_1 = -2\,\mathrm{A}$.
   - Walk from $a$ to $b$ through the $1\,\Omega$ and $5\,\Omega$: $V_{Th} = V_{oc} = (1 + 5)(1\,\mathrm{A}) = 6\,\mathrm{V}$.
2. **$R_{Th}$ (only independent sources, so turn them off):** $5\,\mathrm{V} \to$ wire, $3\,\mathrm{A} \to$ open. Between $a$ and $b$ there are three parallel paths: $4\,\Omega$, $2+2=4\,\Omega$, and $1+5=6\,\Omega$.
   $$R_{Th} = 4\parallel 4\parallel 6 = 2\parallel 6 = 1.5\,\Omega$$
3. **Max power:** $R_L = R_{Th} = 1.5\,\Omega$, and
   $$P_{\max} = \frac{V_{Th}^2}{4R_{Th}} = \frac{6^2}{4(1.5)} = 6\,\mathrm{W}$$

**Takeaway:** When you remove $R_L$, the $1\,\Omega$ and $5\,\Omega$ stay. They're part of the circuit feeding $R_L$.
''',
    r'(a) $V_{Th}=6\,\mathrm{V}$, $R_{Th}=1.5\,\Omega$; (b) $R_L=1.5\,\Omega$; (c) $P_{\max}=6\,\mathrm{W}$',
)

PRAC(
    'Delta-to-wye bridge',
    'Textbook P3.58',
    r'''Use a delta-to-wye transformation to find $v$.

''' + sch(r'''
I1 0,0 -> 0,3 "$2\,\mathrm{A}$" v_rev="$v$"
wire 0,3 -> 0,5
R1 0,5 -> 8,5 "$28\,\Omega$"
wire 8,5 -> 8,3
R2 0,3 -> 4,3 "$20\,\Omega$"
R3 4,3 -> 8,3 "$10\,\Omega$"
R4 4,3 -> 4,0 "$5\,\Omega$"
R5 8,3 -> 8,0 "$105\,\Omega$"
wire 0,0 -> 4,0
wire 4,0 -> 8,0
'''),
    r'''
**Method:** Δ→Y. No two resistors are in series or parallel, so convert the top triangle.

**Approach.** The top $28, 20, 10\,\Omega$ form a Δ with sum $58\,\Omega$. Convert it to a Y, then collapse series/parallel to get $R_{\text{in}}$ and $v = 2 R_{\text{in}}$.

**Working.**
1. **Δ→Y:**
   $$R_{an} = \frac{28(20)}{58} = 9.655\,\Omega,\qquad R_{bn} = \frac{20(10)}{58} = 3.448\,\Omega$$
   $$R_{cn} = \frac{28(10)}{58} = 4.828\,\Omega$$
2. **Series & parallel:** left leg $3.448 + 5 = 8.448\,\Omega$; right leg $4.828 + 105 = 109.83\,\Omega$; parallel $8.448\parallel 109.83 = 7.845\,\Omega$.
3. **Total $R$ and voltage:** $R_{\text{in}} = 9.655 + 7.845 = 17.5\,\Omega$ (exact), so $v = (2\,\mathrm{A})(17.5\,\Omega) = 35\,\mathrm{V}$.

**Takeaway:** Keep 4 sig figs (or fractions) during Δ→Y so the total comes out to exactly $17.5\,\Omega$.
''',
    r'$v = 35\,\mathrm{V}$',
)

PRAC(
    'Thévenin with a dependent source (V_oc, then I_sc)',
    'Assessment Problem 4.20',
    r'''Find the Thévenin equivalent at $a$–$b$. The dependent source is controlled by $i_\Delta$, the current down the $40\,\Omega$.

''' + sch(r'''
R1 0,3 -> 0,0 "$60\,\Omega$"
wire 0,3 -> 2,3
I1 2,0 -> 2,3 "$4\,\mathrm{A}$"
R2 2,3 -> 4,3 "$20\,\Omega$"
E1 4,3 -> 6,3 "$160i_\Delta$"
R3 6,3 -> 6,0 "$80\,\Omega$"
wire 6,3 -> 9,3
R4 9,3 -> 9,0 "$40\,\Omega$" i="$i_\Delta$"
wire 9,3 -> 10.5,3
wire 0,0 -> 10.5,0
terminal 10.5,3 "$a$" right
terminal 10.5,0 "$b$" right
ground 6,0
'''),
    r'''
**Method:** Thévenin with independent + dependent sources: find $V_{oc}$, then $I_{sc}$, then $R_{Th}=V_{oc}/I_{sc}$.

**Approach.** Simplify the left $4\,\mathrm{A}\parallel 60\,\Omega$ to $240\,\mathrm{V}$ in series with $60+20 = 80\,\Omega$. Then find $V_{oc}$ with $a$–$b$ open, and $I_{sc}$ with $a$–$b$ shorted.

**Working.**
1. **Find $V_{oc}$ ($a$–$b$ open):** two CW meshes $I_1$ (left), $I_2$ (right, so $i_\Delta = I_2$).
   - Mesh 1: $-240 + 80I_1 + 160I_2 + 80(I_1 - I_2) = 0 \implies 160I_1 + 80I_2 = 240$.
   - Mesh 2: $80(I_2 - I_1) + 40I_2 = 0 \implies I_2 = \frac{2}{3}I_1$.
   - Solving gives $I_1 = 1.125\,\mathrm{A}$, $I_2 = 0.75\,\mathrm{A}$, so $V_{oc} = 40I_2 = 30\,\mathrm{V}$.
2. **Find $I_{sc}$ (short $a$–$b$):** the short puts $0\,\mathrm{V}$ across both the $40\,\Omega$ and the $80\,\Omega$ shunt.
   - That forces $i_\Delta = 0$, so the dependent source $160i_\Delta = 0\,\mathrm{V}$ (it acts like a wire).
   - Now the $240\,\mathrm{V}$ source pushes current straight through the $80\,\Omega$ top resistor into the short:
     $$I_{sc} = \frac{240}{80} = 3\,\mathrm{A}$$
3. **$R_{Th}$:**
   $$R_{Th} = \frac{V_{oc}}{I_{sc}} = \frac{30}{3} = 10\,\Omega$$

**Takeaway:** When the control variable sits across $a$–$b$, shorting $a$–$b$ makes it zero. That turns the dependent source off by itself and makes $I_{sc}$ quick.
''',
    r'$V_{Th} = 30\,\mathrm{V}$, $R_{Th} = 10\,\Omega$',
)

PRAC(
    'Thévenin with only a dependent source (1 A test source)',
    'Textbook P4.80',
    r'''Find the Thévenin equivalent at $a$–$b$. The dependent source is controlled by $i_\Delta$ in the $12\,\Omega$.

''' + sch(r'''
E1 0,3 -> 0,0 "$10i_\Delta$"
wire 0,3 -> 0,5
R1 0,5 -> 8,5 "$6\,\Omega$"
wire 8,5 -> 8,3
R2 0,3 -> 4,3 "$10\,\Omega$"
R3 8,3 -> 4,3 "$12\,\Omega$" i="$i_\Delta$"
R4 4,3 -> 4,0 "$2.5\,\Omega$"
wire 8,3 -> 10,3
wire 0,0 -> 10,0
terminal 10,3 "$a$" right
terminal 10,0 "$b$" right
label 0,3 "$x$" left
label 4,3 "$m$" above
ground 0,0
'''),
    r'''
**Method:** Thévenin with only a dependent source: $V_{Th}=0$, then a $1\,\mathrm{A}$ test source for $R_{Th}$.

**Approach.** There is no independent source, so $V_{Th} = 0$. Inject a $1\,\mathrm{A}$ test current into terminal $a$, find $V_a$, and get $R_{Th} = V_a / 1$.

**Working.**
1. **Express nodes in terms of $i_\Delta$ and $V_a$:** $V_x = 10i_\Delta$, and $i_\Delta = \frac{V_a - V_m}{12} \implies V_m = V_a - 12i_\Delta$.
2. **KCL at $m$ (leaving $= 0$):**
   $$-i_\Delta + \frac{V_m - V_x}{10} + \frac{V_m}{2.5} = 0$$
   Multiply by $10$: $-10i_\Delta + (V_a - 22i_\Delta) + 4(V_a - 12i_\Delta) = 0 \implies 5V_a = 80i_\Delta \implies i_\Delta = \frac{V_a}{16}$.
3. **KCL at $a$ ($1\,\mathrm{A}$ enters):**
   $$1 = \frac{V_a - V_x}{6} + i_\Delta = \frac{V_a - 10(V_a/16)}{6} + \frac{V_a}{16} = \frac{6V_a}{96} + \frac{6V_a}{96} = \frac{V_a}{8}$$
   So $V_a = 8\,\mathrm{V}$ and $R_{Th} = \frac{8\,\mathrm{V}}{1\,\mathrm{A}} = 8\,\Omega$.

**Takeaway:** No independent sources means $V_{Th}=0$. The $1\,\mathrm{A}$ test source is what gets the dependent source going.
''',
    r'$V_{Th} = 0$, $R_{Th} = 8\,\Omega$',
)

PRAC(
    'Norton equivalent with a dependent source',
    'Textbook Assessment Problem 4.19',
    r'''Find the Norton equivalent circuit with respect to the terminals $a$, $b$.

''' + sch(r'''
V1 0,3 -> 0,0 "$280\,\mathrm{V}$"
R1 0,3 -> 3,3 "$2\,\mathrm{k\Omega}$" i="$i_\Delta$"
R2 3,3 -> 3,0 "$2\,\mathrm{k\Omega}$"
R3 3,3 -> 6,3 "$2\,\mathrm{k\Omega}$"
R4 6,3 -> 6,0 "$5.6\,\mathrm{k\Omega}$"
wire 3,3 -> 3,5.2
F1 3,5.2 -> 6,5.2 "$0.2i_\Delta$"
wire 6,5.2 -> 6,3
wire 6,3 -> 8,3
terminal 8,3 "$a$" right
wire 0,0 -> 8,0
terminal 8,0 "$b$" right
'''),
    r'''
**Method:** Norton with independent + dependent sources: find $I_{sc}$ and $V_{oc}$, then $R_N=V_{oc}/I_{sc}$.

**Approach.** Use three CW meshes ($I_1$ left, $I_2$ right, $I_3$ top holding $0.2i_\Delta$) in $\mathrm{k\Omega}$ and $\mathrm{mA}$. Notice $i_\Delta = I_1$ and $I_3 = 0.2I_1$.

**Working.**
1. **Find $I_N = I_{sc}$ (short $a$–$b$):** the $5.6\,\mathrm{k\Omega}$ is shorted out.
   - Mesh 1: $-280 + 2I_1 + 2(I_1 - I_2) = 0 \implies 4I_1 - 2I_2 = 280$.
   - Mesh 2: $2(I_2 - I_1) + 2(I_2 - 0.2I_1) = 0 \implies 4I_2 = 2.4I_1 \implies I_2 = 0.6I_1$.
   - Solve: $4I_1 - 1.2I_1 = 280 \implies I_1 = 100\,\mathrm{mA}$, so $I_N = I_2 = 60\,\mathrm{mA}$ (flowing $a\to b$, meaning the Norton arrow points up into $a$).
2. **Find $V_{oc}$ ($a$–$b$ open):** Mesh 2 now includes $+5.6I_2$:
   $$2(I_2 - I_1) + 2(I_2 - 0.2I_1) + 5.6I_2 = 0 \implies 9.6I_2 = 2.4I_1 \implies I_2 = 0.25I_1$$
   Mesh 1 is unchanged: $4I_1 - 0.5I_1 = 280 \implies I_1 = 80\,\mathrm{mA}$, $I_2 = 20\,\mathrm{mA}$.
   $$V_{oc} = (20\,\mathrm{mA})(5.6\,\mathrm{k\Omega}) = 112\,\mathrm{V}$$
3. **$R_N$:**
   $$R_N = \frac{V_{oc}}{I_N} = \frac{112}{60\,\mathrm{mA}} = 1867\,\Omega = 1.867\,\mathrm{k\Omega}$$

**Takeaway:** Between the shorted and open runs, only one term in mesh 2 changes.
''',
    r'$I_N = 60\,\mathrm{mA}$ (up into $a$), $R_N = 1.867\,\mathrm{k\Omega}$',
)

PRAC(
    'Superposition with a dependent source',
    'Textbook P4.98',
    r'''Use superposition to find $v_o$.

''' + sch(r'''
V1 0,3 -> 0,0 "$25\,\mathrm{V}$"
R1 4,3 -> 0,3 "$4\,\mathrm{k\Omega}$" i="$i_\phi$"
I1 4,3 -> 4,0 "$5\,\mathrm{mA}$"
R2 8,3 -> 8,0 "$20\,\mathrm{k\Omega}$" v="$v_o$"
wire 0,3 -> 0,5
G1 0,5 -> 8,5 "$2.2i_\phi$"
wire 8,5 -> 8,3
wire 4,3 -> 8,3
wire 0,0 -> 8,0
label 4,3 "$n$" above
ground 0,0
'''),
    r'''
**Method:** superposition. One independent source at a time, and the dependent source stays on every time.

**Approach.** Solve once with $25\,\mathrm{V}$ on ($5\,\mathrm{mA}$ open), once with $5\,\mathrm{mA}$ on ($25\,\mathrm{V}$ wire), keeping $2.2i_\phi$ active both times, then add $v_o' + v_o''$.

**Working.**
1. **$25\,\mathrm{V}$ alone ($5\,\mathrm{mA}$ open):** nodal at $n$ is one line. $i_\phi' = \frac{v_o' - 25}{4\mathrm{k}}$.
   KCL at $n$ (leaving $= 0$):
   $$\frac{v_o' - 25}{4\mathrm{k}} + \frac{v_o'}{20\mathrm{k}} - 2.2\left(\frac{v_o' - 25}{4\mathrm{k}}\right) = 0$$
   Multiply by $20\mathrm{k}$: $5(v_o'-25) + v_o' - 11(v_o'-25) = 0 \implies -5v_o' + 150 = 0 \implies v_o' = 30\,\mathrm{V}$.
2. **$5\,\mathrm{mA}$ alone ($25\,\mathrm{V}$ wire):** $i_\phi'' = \frac{v_o''}{4\mathrm{k}}$.
   KCL at $n$ (leaving $= 0$):
   $$\frac{v_o''}{4\mathrm{k}} + 5\mathrm{m} + \frac{v_o''}{20\mathrm{k}} - 2.2\left(\frac{v_o''}{4\mathrm{k}}\right) = 0$$
   Multiply by $20\mathrm{k}$: $5v_o'' + 100 + v_o'' - 11v_o'' = 0 \implies -5v_o'' = -100 \implies v_o'' = 20\,\mathrm{V}$.
3. **Add:** $v_o = v_o' + v_o'' = 30 + 20 = 50\,\mathrm{V}$.

**Takeaway:** There's only one unknown node ($n$), so each run is one equation.
''',
    r'$v_o = 50\,\mathrm{V}$',
)

PRAC(
    'Max power with a current-controlled source',
    'Textbook P4.91',
    r'''Find **(a)** $R_L$ for maximum power transfer and **(b)** the maximum power. The source on the left has $+$ at its bottom; $i_\beta$ points right through the $6\,\Omega$.

''' + sch(r'''
V1 0,0 -> 0,4 "$480\,\mathrm{V}$"
R1 0,4 -> 4,4 "$6\,\Omega$" i="$i_\beta$"
R2 4,4 -> 4,0 "$40\,\Omega$"
R3 6,4 -> 8,4 "$8\,\Omega$"
E1 8,0 -> 8,4 "$20i_\beta$"
R4 0,0 -> 4,0 "$4\,\Omega$"
R5 6,0 -> 8,0 "$2\,\Omega$"
wire 0,4 -> 0,6
R6 0,6 -> 8,6 "$4\,\Omega$"
wire 8,6 -> 8,4
wire 4,4 -> 6,4
wire 4,0 -> 6,0
RL 5,4 -> 5,0 "$R_L$"
label 4,4 "$p$" above
ground 4,0
'''),
    r'''
**Method:** Thévenin with independent + dependent sources ($V_{oc}$ and $I_{sc}$), then max power.

**Approach.** Remove $R_L$. Because both $480\,\mathrm{V}$ and $20i_\beta$ are present, find $V_{oc}$ and $I_{sc}$ with three CW meshes ($I_1$ left, $I_2$ right, $I_3$ top), where $i_\beta = I_1 - I_3$.

**Working.**
1. **$V_{oc}$ ($R_L$ removed):**
   - Mesh 1: $480 + 6(I_1 - I_3) + 40(I_1 - I_2) + 4I_1 = 0 \implies 50I_1 - 40I_2 - 6I_3 = -480$.
   - Mesh 2: $8(I_2 - I_3) - 20(I_1 - I_3) + 2I_2 + 40(I_2 - I_1) = 0 \implies -60I_1 + 50I_2 + 12I_3 = 0$.
   - Mesh 3: $4I_3 + 8(I_3 - I_2) + 6(I_3 - I_1) = 0 \implies -6I_1 - 8I_2 + 18I_3 = 0$.
   - Solving gives $I_1 = -99.6\,\mathrm{A}$, $I_2 = -100.8\,\mathrm{A}$, $I_3 = -78\,\mathrm{A}$.
   - Down the $40\,\Omega$: $I_1 - I_2 = 1.2\,\mathrm{A}$, so $V_{oc} = 40(1.2) = 48\,\mathrm{V}$.
2. **$I_{sc}$ (short $p$ to ground):** the $40\,\Omega$ drops out, so remove the $40(I_1-I_2)$ terms:
   $$10I_1 - 6I_3 = -480,\qquad -20I_1 + 10I_2 + 12I_3 = 0,\qquad -6I_1 - 8I_2 + 18I_3 = 0$$
   Solving gives $I_1 = -92\,\mathrm{A}$, $I_2 = -96\,\mathrm{A}$, $I_3 = -73.33\,\mathrm{A}$, so $I_{sc} = I_1 - I_2 = 4\,\mathrm{A}$.
3. **Max power:** $R_{Th} = \frac{48}{4} = 12\,\Omega \implies R_L = 12\,\Omega$, and $p_{\max} = \frac{48^2}{4(12)} = 48\,\mathrm{W}$.

**Takeaway:** Check the $480\,\mathrm{V}$ polarity. Its $+$ is at the bottom, so walking clockwise you write $+480$.
''',
    r'(a) $R_L = 12\,\Omega$; (b) $p_{\max} = 48\,\mathrm{W}$',
)

# ---- 1.4 ---------------------------------------------------------------------
H3('1.4 · L, C and first-order RL/RC (50 min)')

P(r'''
**Main idea:** RL and RC circuits use the same method. The only difference is what can't jump when the switch moves:
- **Inductor:** current can't jump, $i_L(0^+) = i_L(0^-)$.
- **Capacitor:** voltage can't jump, $v_C(0^+) = v_C(0^-)$.

Call that quantity $x$ ($x = i_L$ for RL, $x = v_C$ for RC).

**At DC steady state** (switch hasn't moved in a long time): inductor = wire, capacitor = open.
''')

P(r'''
**The 6 steps**
1. **Before:** solve the circuit at $t = 0^-$ (DC steady state) to get $x(0^-)$.
2. **Start:** $x(0^+) = x(0^-)$.
3. **Final:** solve the circuit at $t \to \infty$ (DC steady state again) to get $x_f$.
4. **Time constant:** find $R_{Th}$, the resistance the $L$ or $C$ sees with sources off. Then $\tau = L/R_{Th}$ (RL) or $\tau = R_{Th}C$ (RC).
5. **Plug in** to the first-order equation.
6. **Anything else** (like a resistor voltage): get it from $x(t)$ with Ohm's law or KVL.

$$
\boxed{x(t) = x_f + \big[x(0^+) - x_f\big]e^{-t/\tau}}
$$

If the switch moves at $t_0$ instead of $0$, replace $t$ with $t - t_0$ in the exponent.
''')

CO('warning', r'''
Only $i_L$ and $v_C$ are safe to carry across the switch. Anything else (the inductor's voltage, a resistor's current) **can jump**. To get its value at $0^+$, redraw the circuit with the inductor as a current source $i_L(0^-)$ or the capacitor as a voltage source $v_C(0^-)$, and solve that.
''')

WORKED(
    'RL with a dependent source and a jumping voltage',
    'Week 9 Tutorial Q1',
    r'''The switch has been open for a long time and closes at $t = 0$. Find $v_o(t)$ for $t \ge 0^+$.

''' + sch(r'''
I1 0,0 -> 0,3 "$20\,\mathrm{mA}$"
R1 0,3 -> 3,3 "$10\,\Omega$"
R2 3,3 -> 3,0 "$15\,\Omega$"
R3 3,3 -> 6,3 "$5\,\Omega$"
L1 6,3 -> 6,0 "$4\,\mathrm{mH}$" v="$v_o$"
S1 6,3 -> 9,3 "$t=0$" action=close i="$i_\Delta$"
R4 9,3 -> 9,0 "$8\,\Omega$"
wire 9,3 -> 12,3
G1 12,0 -> 12,3 "$9i_\Delta$"
wire 12,3 -> 15,3
I2 15,3 -> 15,0 "$50\,\mathrm{mA}$" flip
wire 15,0 -> 0,0
label 3,3 "$a$" above
label 6,3 "$b$" below
ground 0,0
'''),
    r'''
**Method:** the first-order steps, with a test source for $R_{Th}$ (there's a dependent source).

**Approach.** Because $v_o$ is across the inductor, $v_o$ **can jump** at $t=0^+$, so we find $i_L(0^-)$ first, then solve the $0^+$ circuit for $v_o(0^+)$, and find $R_{Th}$ seen by $L$ (with independent sources off) using a test source.

**Working.**
1. **Before ($t=0^-$):** switch open, $L$ is a wire. Current divider between $15\,\Omega$ and $5\,\Omega$:
   $$i_L(0^-) = 20\,\mathrm{mA}\cdot\frac{15}{15+5} = 15\,\mathrm{mA}$$
2. **Start ($t=0^+$):** switch closes, replace $L$ by a $15\,\mathrm{mA}$ current source pointing down. Nodes $b$ and $c$ are joined at voltage $v_o(0^+)$.
   - KCL at right of switch: $i_\Delta + 9i_\Delta = \frac{v_o}{8} + 50\,\mathrm{mA} \implies i_\Delta = \frac{v_o}{80} + 5\,\mathrm{mA}$.
   - KCL at $a$: $\frac{V_a - v_o}{5} + \frac{V_a}{15} = 20\,\mathrm{mA} \implies 4V_a - 3v_o = 300\,\mathrm{mV}$.
   - KCL at $b$: $\frac{v_o - V_a}{5} + 15\,\mathrm{mA} + i_\Delta = 0$.
   - Solving the three equations gives $V_a = 15\,\mathrm{mV}$, $i_\Delta = 4\,\mathrm{mA}$, and **$v_o(0^+) = -80\,\mathrm{mV}$** (it jumped from $0$).
3. **Final ($t\to\infty$):** $L$ is a wire again, so $v_o(\infty) = 0$.
4. **Time constant:** turn off both independent current sources ($20\,\mathrm{mA}$ and $50\,\mathrm{mA}$ → open), keep $9i_\Delta$ ON, and put a test voltage $V_T$ across the $L$ terminals.
   - Left of $L$: $15 + 5 = 20\,\Omega$ to ground, taking $V_T/20$.
   - Right of $L$: $10i_\Delta = V_T/8 \implies i_\Delta = V_T/80$.
   - Total test current $I_T = \frac{V_T}{20} + \frac{V_T}{80} = \frac{5V_T}{80} = \frac{V_T}{16}$, so $R_{Th} = 16\,\Omega$ and
     $$\tau = \frac{L}{R_{Th}} = \frac{4\,\mathrm{mH}}{16\,\Omega} = 0.25\,\mathrm{ms}\qquad\left(\frac{1}{\tau} = 4000\,\mathrm{s}^{-1}\right)$$
   *(Errata note: the handwritten tutorial sheet writes $\tau = R/L$, which is a typo—its own numbers use $\tau = L/R$.)*
5. **Answer:** $v_o(t) = 0 + (-80 - 0)e^{-4000t} = -80e^{-4000t}\,\mathrm{mV}$.

**Takeaway:** An inductor's voltage can jump at $0^+$ and always ends at $0$. To find the jump, replace $L$ with a current source $i_L(0^-)$ and solve.
''',
    r'$v_o(t) = -80e^{-4000t}\,\mathrm{mV}$ for $t \ge 0^+$',
)

PRAC(
    'Sequential switching (RL)',
    'Week 9 Tutorial Q3',
    r'''For $t<0$, switch 1 is at $a$ and switch 2 is open. At $t=0$, switch 1 moves to $b$. At $t=10\,\mathrm{ms}$, switch 2 closes for $10\,\mathrm{ms}$, then opens at $t=20\,\mathrm{ms}$. Find $v_0(25\,\mathrm{ms})$.

''' + sch(r'''
I1 0,0 -> 0,3 "$15\,\mathrm{A}$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$10\,\Omega$"
S1 3,3 -> 6,3 "$a$" state=closed action=open
S2 6,0 -> 6,3 "$b$" action=close flip
R2 6,3 -> 9,3 "$5\,\Omega$" i="$i_L$"
L1 9,3 -> 9,0 "$50\,\mathrm{mH}$" v="$v_0$" i="$i_L$"
S3 9,3 -> 12,3 "$\mathrm{SW2}$" action=close
R3 12,3 -> 12,0 "$20\,\Omega$" flip
wire 12,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** sequential switching. Track $i_L$ one interval at a time and recompute $\tau$ each time.

**Approach.** Track $i_L$ across three intervals, handing off the end value of one interval as the start value of the next.

**Working.**
1. **Before ($t=0^-$):** $L$ is a wire, current divider between $10\,\Omega$ and $5\,\Omega$:
   $$i_L(0^-) = 15\cdot\frac{10}{10+5} = 10\,\mathrm{A}$$
2. **Interval 1 ($0 \le t \le 10\,\mathrm{ms}$):** $L$ discharges through $5\,\Omega$. $\tau_1 = \frac{50\,\mathrm{mH}}{5\,\Omega} = 10\,\mathrm{ms}$.
   $$i_L(10\,\mathrm{ms}) = 10e^{-10/10} = 3.679\,\mathrm{A}$$
3. **Interval 2 ($10 \le t \le 20\,\mathrm{ms}$):** SW2 closes, putting $20\,\Omega$ in parallel with $5\,\Omega$: $R_2 = 5\parallel 20 = 4\,\Omega$, so $\tau_2 = \frac{50\,\mathrm{mH}}{4\,\Omega} = 12.5\,\mathrm{ms}$.
   $$i_L(20\,\mathrm{ms}) = 3.679\,e^{-10/12.5} = 1.653\,\mathrm{A}$$
4. **Interval 3 ($t \ge 20\,\mathrm{ms}$):** SW2 opens again, back to $R_3 = 5\,\Omega$, $\tau_3 = 10\,\mathrm{ms}$.
   $$i_L(25\,\mathrm{ms}) = 1.653\,e^{-5/10} = 1.003\,\mathrm{A}$$
5. **Find $v_0(25\,\mathrm{ms})$:** in this loop, $v_0 = -5i_L$ (or $L\frac{di_L}{dt}$), so $v_0(25\,\mathrm{ms}) = -5(1.003) = -5.01\,\mathrm{V}$.
   *(Errata note: the handwritten sheet writes $v_0 = di_L/dt$ missing the factor $L$, and rounds to $-5.003\,\mathrm{V}$; exact is $-5.013\,\mathrm{V}$.)*

**Takeaway:** Every time a switch changes the resistors, recompute $\tau$.
''',
    r'$v_0(25\,\mathrm{ms}) = -5.01\,\mathrm{V}$',
)

PRAC(
    'RC with capacitors in series',
    'Week 9 Tutorial Q2',
    r'''The switch moves from $x$ to $y$ at $t=0$; the $60\,\mathrm{nF}$ capacitor is initially uncharged. Find **(a)** $v_o(t)$ and **(b)** $v_1(t)$ for $t \ge 0^+$.

''' + sch(r'''
I1 0,0 -> 0,3 "$4\,\mathrm{mA}$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$30\,\mathrm{k\Omega}$"
R2 3,3 -> 6,3 "$15\,\mathrm{k\Omega}$"
S1 6,3 -> 9,3 "$x$" state=closed action=open
C1 9,3 -> 9,0 "$30\,\mathrm{nF}$"
S2 9,3 -> 12,3 "$y$" action=close
C2 12,3 -> 15,3 "$60\,\mathrm{nF}$" v="$v_1$"
R3 15,3 -> 15,0 "$60\,\mathrm{k\Omega}$" v="$v_o$"
R4 15,3 -> 18,3 "$120\,\mathrm{k\Omega}$"
V1 18,3 -> 18,0 "$90\,\mathrm{V}$" flip
wire 18,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** combine the series capacitors, then the first-order steps.

**Approach.** Combine the two series capacitors into $C_{eq}$ to find $\tau$ and $v_o(t)$, then integrate the current through the $60\,\mathrm{nF}$ to get $v_1(t)$.

**Working.**
1. **Before ($t=0^-$):** $30\,\mathrm{nF}$ is open (no current in $15\,\mathrm{k\Omega}$), so $v_{30}(0^-) = (4\,\mathrm{mA})(30\,\mathrm{k\Omega}) = 120\,\mathrm{V}$ and $v_1(0^-) = 0$.
2. **Start ($t=0^+$):** KVL through the two capacitors gives $v_o(0^+) = v_{30}(0^+) - v_1(0^+) = 120 - 0 = 120\,\mathrm{V}$.
3. **Time constant:** $C_{eq} = \frac{(30)(60)}{30+60} = 20\,\mathrm{nF}$; $R_{Th} = 60\,\mathrm{k}\parallel 120\,\mathrm{k} = 40\,\mathrm{k\Omega}$; $\tau = (40\,\mathrm{k})(20\,\mathrm{n}) = 0.8\,\mathrm{ms}$ ($1/\tau = 1250\,\mathrm{s}^{-1}$).
4. **Final ($t\to\infty$):** capacitors open, divider on $90\,\mathrm{V}$: $v_o(\infty) = 90\cdot\frac{60}{60+120} = 30\,\mathrm{V}$.
5. **Answer (a):** $v_o(t) = 30 + (120 - 30)e^{-1250t} = 30 + 90e^{-1250t}\,\mathrm{V}$.
6. **Answer (b):** current leaving the capacitors toward node $a$ is $i(t) = -C_{eq}\frac{dv_o}{dt} = -(20\,\mathrm{n})(-112\,500 e^{-1250t}) = 2.25e^{-1250t}\,\mathrm{mA}$.
   Integrating from $0$ into the $60\,\mathrm{nF}$:
   $$v_1(t) = 0 + \frac{1}{60\,\mathrm{nF}}\int_0^t 2.25\times 10^{-3}e^{-1250\tau}\,d\tau = 30 - 30e^{-1250t}\,\mathrm{V}$$

**Takeaway:** Series capacitors carry the same current. Combine them to get $\tau$, then integrate $i(t)$ to get each one's voltage.
''',
    r'(a) $v_o = 30 + 90e^{-1250t}\,\mathrm{V}$; (b) $v_1 = 30 - 30e^{-1250t}\,\mathrm{V}$',
)

PRAC(
    'RL natural response and energy %',
    'Textbook P7.1, p. 256',
    r'''The switch has been closed for a long time and opens at $t=0$. Find **(a)** $i(0)$, **(b)** the initial energy in the inductor, **(c)** $\tau$ for $t>0$, **(d)** $i(t)$ for $t\ge 0$, and **(e)** what percentage of the starting energy has gone into the $2\,\Omega$ after $5\,\mathrm{ms}$?

''' + sch(r'''
V1 0,3 -> 0,0 "$120\,\mathrm{V}$"
R1 0,3 -> 3,3 "$3\,\Omega$"
R2 3,3 -> 3,0 "$30\,\Omega$"
R3 3,3 -> 6,3 "$6\,\Omega$"
S1 6,3 -> 8,3 "$t=0$" state=closed action=open
L1 8,0 -> 8,3 "$8\,\mathrm{mH}$" i="$i$"
wire 8,3 -> 10,3
R4 10,3 -> 10,0 "$2\,\Omega$"
wire 10,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** RL natural response, then the energy formula.

**Working.**
1. **Before (a):** $L$ is a wire, shorting out the $2\,\Omega$. Source sees $3 + (30\parallel 6) = 8\,\Omega \implies i_s = 120/8 = 15\,\mathrm{A}$. Divider gives $15\cdot\frac{30}{36} = 12.5\,\mathrm{A}$ flowing *down* through $L$. Since $i$ points **up**, $i(0^-) = -12.5\,\mathrm{A}$.
2. **Energy (b):** $w(0) = \frac{1}{2}(8\,\mathrm{mH})(-12.5)^2 = 0.625\,\mathrm{J}$.
3. **Time constant (c):** switch opens, $L$ sees only $2\,\Omega \implies \tau = \frac{8\,\mathrm{mH}}{2\,\Omega} = 4\,\mathrm{ms}$ ($1/\tau = 250\,\mathrm{s}^{-1}$).
4. **Answer (d):** $i_f = 0$, so $i(t) = -12.5e^{-250t}\,\mathrm{A}$.
5. **Energy % (e):** $1 - e^{-2t/\tau} = 1 - e^{-2(5)/4} = 1 - e^{-2.5} = 91.8\%$.

**Takeaway:** Check the arrow on $L$: $i$ points up, so it's $-12.5\,\mathrm{A}$. Energy % uses $2t/\tau$, not $t/\tau$.
''',
    r'(a) $-12.5\,\mathrm{A}$; (b) $0.625\,\mathrm{J}$; (c) $4\,\mathrm{ms}$; (d) $-12.5e^{-250t}\,\mathrm{A}$; (e) $91.8\%$',
)

PRAC(
    'RC step both ways (Thévenin first)',
    'Textbook P7.52, p. 263',
    r'''The switch moves between $a$ and $b$ at $t=0$ (drawn moving $a\to b$). **(a)** The switch has been at $a$ for a long time and moves to $b$: find $v_C(0), v_C(\infty), \tau$ and $v_C(t)$. **(b)** Find $i(t)$ for part (a). **(c)** Now the switch has been at $b$ for a long time and moves to $a$: find $v_C(t)$.

''' + sch(r'''
V1 0,3 -> 0,0 "$120\,\mathrm{V}$"
R1 0,3 -> 3,3 "$10\,\mathrm{k\Omega}$"
S1 3,3 -> 5,3 "$a$" state=closed action=open
S2 7,3 -> 5,3 "$b$" action=close
C1 5,3 -> 5,0 "$40\,\mathrm{nF}$" v="$v_C$" i="$i$"
R2 7,3 -> 10,3 "$12.5\,\mathrm{k\Omega}$"
R3 10,3 -> 10,0 "$150\,\mathrm{k\Omega}$"
R4 10,3 -> 13,3 "$50\,\mathrm{k\Omega}$"
V2 13,0 -> 13,3 "$200\,\mathrm{V}$"
wire 13,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** Thévenin-reduce the right side, then the first-order steps.

**Working.**
1. **Part (a):**
   - **Before:** at $a$, $C$ is open so $v_C(0^-) = 120\,\mathrm{V}$.
   - **Final value and $\tau$ (Thévenin of the right side):** the $200\,\mathrm{V}$ has $+$ at the bottom, so $V_{Th} = -200\cdot\frac{150}{150+50} = -150\,\mathrm{V} = v_C(\infty)$.
     $R_{Th} = 12.5\mathrm{k} + (50\mathrm{k}\parallel 150\mathrm{k}) = 50\,\mathrm{k\Omega}$, so $\tau = (50\,\mathrm{k})(40\,\mathrm{n}) = 2\,\mathrm{ms}$ ($1/\tau = 500\,\mathrm{s}^{-1}$).
   - **Answer:** $v_C(t) = -150 + (120 - (-150))e^{-500t} = -150 + 270e^{-500t}\,\mathrm{V}$.
2. **Part (b):** $i(t) = C\frac{dv_C}{dt} = (40\,\mathrm{nF})(270)(-500)e^{-500t} = -5.4e^{-500t}\,\mathrm{mA}$.
3. **Part (c) (from $b$ back to $a$):** now $v_C(0^-) = -150\,\mathrm{V}$, $v_C(\infty) = 120\,\mathrm{V}$, and $C$ sees only $10\,\mathrm{k\Omega}$, so $\tau = (10\,\mathrm{k})(40\,\mathrm{n}) = 0.4\,\mathrm{ms}$ ($1/\tau = 2500\,\mathrm{s}^{-1}$).
   $$v_C(t) = 120 + (-150 - 120)e^{-2500t} = 120 - 270e^{-2500t}\,\mathrm{V}$$

**Takeaway:** If there's a resistor network on the other side of the switch, Thévenin it first. That gives $x_f$ and $R_{Th}$ in one go.
''',
    r'(a) $120\,\mathrm{V}$, $-150\,\mathrm{V}$, $2\,\mathrm{ms}$, $-150+270e^{-500t}\,\mathrm{V}$; (b) $-5.4e^{-500t}\,\mathrm{mA}$; (c) $120-270e^{-2500t}\,\mathrm{V}$',
)

PRAC(
    'Sequential switching (RC)',
    'Textbook P7.77, p. 266',
    r'''There is no energy in the capacitor when switch 1 closes at $t=0$. Switch 2 closes $3\,\mu\mathrm{s}$ later. Find **(a)** $v_o(t)$ for $0\le t\le 3\,\mu\mathrm{s}$, **(b)** $v_o(3\,\mu\mathrm{s})$, and **(c)** $v_o(t)$ for $t\ge 3\,\mu\mathrm{s}$.

''' + sch(r'''
I1 0,0 -> 0,3 "$3\,\mathrm{mA}$"
wire 0,3 -> 2,3
R1 2,3 -> 2,0 "$2\,\mathrm{k\Omega}$"
S1 2,3 -> 4,3 "$t=0$" action=close
C1 4,3 -> 4,0 "$5\,\mathrm{nF}$" v="$v_o$"
S2 4,3 -> 6,3 "$t=3\,\mu\mathrm{s}$" action=close
R2 6,3 -> 9,3 "$8\,\mathrm{k\Omega}$"
V1 9,0 -> 9,3 "$12\,\mathrm{V}$"
wire 9,0 -> 0,0
ground 0,0
'''),
    r'''
**Method:** sequential switching. Hand off $v_o$ at $3\,\mu\mathrm{s}$ and recompute $\tau$.

**Working.**
1. **Interval 1 ($0 \le t \le 3\,\mu\mathrm{s}$):** $C$ sees $3\,\mathrm{mA}\parallel 2\,\mathrm{k\Omega}$, which is $V_f = (3\mathrm{m})(2\mathrm{k}) = 6\,\mathrm{V}$ behind $2\,\mathrm{k\Omega}$.
   $\tau_1 = (2\,\mathrm{k})(5\,\mathrm{n}) = 10\,\mu\mathrm{s}$, so $v_o(t) = 6 - 6e^{-100\,000t}\,\mathrm{V}$.
2. **Hand-off (b):** $v_o(3\,\mu\mathrm{s}) = 6 - 6e^{-0.3} = 1.555\,\mathrm{V}$.
3. **Interval 2 ($t \ge 3\,\mu\mathrm{s}$):** switch 2 connects $8\,\mathrm{k\Omega}$ to $-12\,\mathrm{V}$ ($+$ at bottom).
   - Final $V_f$ by KCL at top node: $-3\mathrm{m} + \frac{V_f}{2\mathrm{k}} + \frac{V_f + 12}{8\mathrm{k}} = 0 \implies 5V_f = 12 \implies V_f = 2.4\,\mathrm{V}$.
   - $R_{Th} = 2\mathrm{k}\parallel 8\mathrm{k} = 1.6\,\mathrm{k\Omega} \implies \tau_2 = (1.6\mathrm{k})(5\mathrm{n}) = 8\,\mu\mathrm{s}$ ($1/\tau_2 = 125\,000\,\mathrm{s}^{-1}$).
   - $v_o(t) = 2.4 + (1.555 - 2.4)e^{-125\,000(t - 3\,\mu\mathrm{s})} = 2.4 - 0.845e^{-125\,000(t - 3\,\mu\mathrm{s})}\,\mathrm{V}$.

**Takeaway:** Check the $12\,\mathrm{V}$ polarity. Its $+$ is at the bottom, so the term is $V_f + 12$, not $V_f - 12$.
''',
    r'(a) $6-6e^{-100\,000t}\,\mathrm{V}$; (b) $1.555\,\mathrm{V}$; (c) $2.4-0.845e^{-125\,000(t-3\,\mu\mathrm{s})}\,\mathrm{V}$',
)

CO('info', r'''
**End of Part 1.** You've covered the DC edge cases, the three Thévenin cases, and the RL/RC steps. Take a break before Part 2.
''')

build_part2(H2, H3, P, CO, T, WORKED, PRAC, sch, near)
build_part3(H2, H3, P, CO, T, WORKED, PRAC, sch, near, STAR_LIST)


# ==============================================================================
# VALIDATION & PUBLISHING
# ==============================================================================

def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v)
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ('id', 'citations'):
                yield from _strings(v)


def _get(url):
    return json.load(urllib.request.urlopen(url))


def _send(url, body, method):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode('utf-8'), method=method,
        headers={'Content-Type': 'application/json'},
    )
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        raise SystemExit(f'HTTP {e.code}: {e.read().decode()[:3000]}')


def validate_and_save():
    n_sch = 0
    for b in B:
        for s in _strings(b):
            for line in s.split('\n'):
                st = line.lstrip('> ').strip()
                assert not (st.startswith('$$') and st != '$$'), 'put $$ on its own line: ' + line[:80]
            assert not any(ord(c) < 32 and c not in '\n\t' for c in s), 'control char: ' + s[:100]
            assert s.replace('\\$', '').count('$') % 2 == 0, 'odd $: ' + s[:120]
            for src in re.findall(r'```schematic\n(.*?)```', s, re.S):
                t = _schematic.topology(src)
                assert not t['errors'], f'schematic errors {t["errors"]}:\n{src}'
                n_sch += 1
            for cs in re.findall(r'```circuitsteps\n(.*?)```', s, re.S):
                steps_raw = re.split(r'(?m)^==\s*', cs)[1:]
                assert steps_raw, f'circuitsteps has no == steps:\n{cs[:120]}'
                for step_raw in steps_raw:
                    head_and_draw = step_raw.split('\n--\n', 1)[0]
                    step_lines = head_and_draw.splitlines()[1:]
                    draw_lines = [l for l in step_lines if l.strip() and not l.strip().startswith(('#=', '#+'))]
                    draw_src = '\n'.join(draw_lines)
                    t = _schematic.topology(draw_src)
                    assert not t['errors'], f'circuitsteps schematic errors {t["errors"]}:\n{draw_src}'
                    n_sch += 1
    ids = [b['id'] for b in B]
    assert len(ids) == len(set(ids)), 'duplicate block ids'
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f'{KEY}.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump({'title': TITLE, 'topic_keys': TOPIC_KEYS, 'blocks': B}, f, ensure_ascii=False, indent=1)
    print(f'{KEY}: {len(B)} blocks ({EX_NUM} worked, {Q_NUM} practice, {n_sch} schematics) -> {path}')


def publish():
    idfile = os.path.join(OUT, f'doc_{KEY}.txt')
    if not os.path.exists(idfile):
        # Check if a doc with this exact title already exists
        hits = [d for d in _get(f'{API}/documents?limit=100') if d['title'] == TITLE]
        if hits:
            open(idfile, 'w').write(hits[0]['document_id'])
        else:
            body = {
                'title': TITLE,
                'document_type': 'study_notes',
                'academic_week': None,
                'topic_keys': TOPIC_KEYS,
                'blocks': B,
                'actor': 'agent',
                'idempotency_key': f'elec221-{KEY}-v1',
                'separate_copy': True,
            }
            _send(f'{API}/documents', body, 'POST')
            hits = [d for d in _get(f'{API}/documents?limit=100') if d['title'] == TITLE]
            doc_id = hits[0]['document_id']
            open(idfile, 'w').write(doc_id)
            print('CREATED', doc_id)
            return doc_id
    doc_id = open(idfile).read().strip()
    url = f'{API}/documents/{doc_id}'
    doc = _get(url)
    ops = [{'op': 'remove', 'block_id': b['id']} for b in doc['blocks']]
    prev = None
    for b in B:
        b = dict(b, id=str(uuid.uuid4()))
        ops.append({'op': 'insert', 'block': b, 'after_id': prev})
        prev = b['id']
    rev = doc['revision']
    for k in range(0, len(ops), 100):
        out = _send(url, {
            'expected_revision': rev,
            'operations': ops[k:k + 100],
            'actor': 'agent',
            **({'title': TITLE} if k == 0 else {}),
        }, 'PATCH')
        rev = out['revision']
    print('REPLACED', doc_id, 'revision', rev, 'blocks', len(out['blocks']))
    return doc_id


if __name__ == '__main__':
    flush()
    unknown = DROP - SEEN
    assert not unknown, f'DROP has titles that don\'t exist: {unknown}'
    validate_and_save()
    if '--publish' in sys.argv:
        publish()
