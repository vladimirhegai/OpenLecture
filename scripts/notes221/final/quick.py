r"""ELEC 221 Final · 90-Minute Sheet Drill.

10 short problems (about 80 min) that walk every part of the formula sheet from RL/RC to AC power:
pf angle, two loads and a line, pf correction, max power (and the restricted case from the lectures).
Every number is asserted below; every schematic is checked with topology().

Run from repo root:
    .venv/Scripts/python.exe scripts/notes221/final/quick.py [--publish]
"""
import cmath
import math
import os
import sys
import uuid
from textwrap import dedent

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'notes221'))
sys.path.insert(0, HERE)

from open_lecture import schematic as _schematic  # noqa: E402
from lib221 import API, OUT, _get, _send  # noqa: E402
from complete import display_math  # noqa: E402  (pure helper)

TITLE = 'ELEC 221 Final · 90-Minute Sheet Drill'
KEY = 'final_quick_drill'
B = []
Q = [0]


def md(s):
    return dedent(s).strip()


def sch(src):
    body = '\n'.join(l.strip() for l in dedent(src).strip().split('\n') if l.strip())
    topo = _schematic.topology(body)
    assert not topo['errors'], f'Schematic error: {topo["errors"]}\n{body}'
    return '```schematic\n' + body + '\n```'


def add(blk, k):
    blk['id'] = str(uuid.uuid5(uuid.NAMESPACE_URL, f'elec221/{KEY}/{len(B)}/{k}'))
    blk.setdefault('citations', [])
    B.append(blk)


def H2(t):
    add({'type': 'heading', 'level': 2, 'text': t}, 'h2' + t[:30])


def P(t):
    add({'type': 'paragraph', 'text': display_math(md(t))}, 'p' + t[:30])


def PRAC(title, mins, prompt, solution, answer):
    Q[0] += 1
    add({'type': 'paragraph', 'text': display_math(f'**Q{Q[0]} · {title} ({mins} min)**\n\n' + md(prompt))}, f'q{Q[0]}')
    add({'type': 'solution', 'title': f'Solution · Q{Q[0]} ({answer})',
         'text': display_math(md(solution) + '\n\n> **Final answer:** ' + answer), 'collapsed': True}, f's{Q[0]}')


def near(a, b, rel=2e-3, abs_=1e-9):
    """True when a and b (real or complex) agree; raises with both values otherwise."""
    assert abs(a - b) <= max(abs_, rel * max(abs(a), abs(b))), f'{a} != {b}'
    return True


def ang(z):
    return math.degrees(cmath.phase(z))


# ---------------------------------------------------------------- numbers (all asserted)
# Q1 RL natural
iL0 = 24 / 4; tau1 = 2 / 12
assert iL0 == 6 and near(1 / tau1, 6)
# Q2 RC with Thevenin
Vth2 = 30 * 20 / 30; Rth2 = 10e3 * 20e3 / 30e3; tau2 = Rth2 * 5e-6
assert near(Vth2, 20) and near(1 / tau2, 30) and near((20 - 5) / Rth2, 2.25e-3)
# Q3 series RLC natural, under
L3, C3, R3 = 10e-3, 1e-6, 100
w0 = 1 / math.sqrt(L3 * C3); a3 = R3 / (2 * L3); wd = math.sqrt(w0**2 - a3**2)
assert near(w0, 1e4) and near(a3, 5000) and near(wd, 8660.25)
B2_3 = (10 / L3) / wd
assert near(B2_3, 0.11547) and near(2 * math.sqrt(L3 / C3), 200)
# Q4 parallel step, critical, after Norton
Rn = 50 * 50 / 100; In = 50 / 50; C4, L4 = 0.8e-3, 2
a4 = 1 / (2 * Rn * C4); w04 = 1 / math.sqrt(L4 * C4)
assert near(a4, 25) and near(w04, 25) and In == 1
f4 = lambda t: 1 - (25 * t + 1) * math.exp(-25 * t)
assert near(f4(0), 0, abs_=1e-12) and near((f4(1e-7) - f4(0)) / 1e-7, 0, abs_=1e-4)
# Q5 series RLC phasor
Z5 = 30 + 1j * 1000 * 40e-3 - 1j / (1000 * 50e-6)
I5 = 100 / Z5
assert near(Z5, 30 + 20j) and near(abs(I5), 2.7735) and near(ang(I5), -33.69)
Vc5 = I5 * (-20j)
assert near(abs(Vc5), 55.47) and near(ang(Vc5), -123.69)
# Q6 AC Thevenin
Zp = 4 * (-4j) / (4 - 4j)
Zth = Zp + 1j
Vth = 20 * (-4j) / (4 - 4j)
assert near(Zp, 2 - 2j) and near(Zth, 2 - 1j) and near(Vth, 10 - 10j) and near(abs(Vth), 14.142)
# Q7 one load, peak
th7 = 30 - (-23.13)
P7 = 0.5 * 200 * 10 * math.cos(math.radians(th7)); Q7 = 0.5 * 200 * 10 * math.sin(math.radians(th7))
assert near(P7, 600, rel=1e-3) and near(Q7, 800, rel=1e-3)
# Q8 two loads + line + pf correction
S1 = 12000 + 9000j
P2 = 6000 * 0.6; S2 = P2 - 1j * 6000 * 0.8
S8 = S1 + S2
assert near(S8, 15600 + 4200j)
pf8 = S8.real / abs(S8)
assert near(pf8, 0.96561)
I8 = (S8 / 240).conjugate()
assert near(I8, 65 - 17.5j) and near(abs(I8), 67.315)
Zline = 0.05 + 0.1j
Vs8 = 240 + Zline * I8
assert near(Vs8, 245 + 5.625j) and near(abs(Vs8), 245.065)
loss8 = abs(I8) ** 2 * 0.05
assert near(loss8, 226.56)
C8 = 4200 / (2 * math.pi * 60 * 240**2)
assert near(C8, 193.4e-6, rel=2e-3)
loss8b = 65**2 * 0.05
Vs8b = 240 + Zline * 65
assert near(loss8b, 211.25) and near(abs(Vs8b), 243.29, rel=1e-3)
# Q9 max power on Q6 (peak)
Pmax9 = abs(Vth) ** 2 / (8 * Zth.real)
assert near(Pmax9, 12.5)
RL9 = abs(Zth)
I9 = Vth / (Zth + RL9)
P9 = 0.5 * abs(I9) ** 2 * RL9
assert near(RL9, 2.2361) and near(abs(I9), 3.2493) and near(P9, 11.80, rel=2e-3)
# Q10 pf correction to 0.95
Q1_10 = 50e3 * math.tan(math.acos(0.7)); Q2_10 = 50e3 * math.tan(math.acos(0.95))
Qc10 = Q1_10 - Q2_10; C10 = Qc10 / (2 * math.pi * 60 * 480**2)
assert near(Q1_10, 51010, rel=1e-3) and near(Q2_10, 16434, rel=1e-3) and near(C10, 398.1e-6, rel=2e-3)

# Q11 phasor picture for Q5
VR11 = I5 * 30; VL11 = I5 * 40j
assert near(abs(VR11), 83.205) and near(ang(VR11), -33.69) and near(abs(VL11), 110.94) and near(ang(VL11), 56.31)
assert near(VR11 + VL11 + Vc5, 100)

def phasor_graphs():
    """Two to-scale phasor pictures for Q11 (coordinates come from the checked phasors)."""
    f = lambda z: (round(z.real, 2), round(z.imag, 2))
    i_dir = I5 / abs(I5) * 30          # I has its own unit (A): draw it 30 long, only its angle matters
    ix, iy = f(i_dir); rx, ry = f(VR11); lx, ly = f(VL11); cx, cy = f(Vc5)
    t1x, t1y = f(VR11 + VL11)          # tip of V_R + V_L
    r = lambda v: round(v, 1)
    # V_C runs back along V_L's own line, so draw it 5 units to the side (along I) to keep both visible
    sh = I5 / abs(I5) * 5
    ox, oy = f(VR11 + VL11 + sh); ex_, ey = f(100 + sh)
    assert near(VR11 + VL11 + Vc5, 100) and near(abs(VL11 + Vc5), 55.47)
    g1 = f"""```graph
title "Steps 1–2: every phasor drawn from the origin"
x -45 125 label="Re"
y -65 105 label="Im"
equal
arrow "{ix}" "{iy}" label="$\\mathbf{{I}}$ (only its direction matters)" color=0 dash
arrow "{rx}" "{ry}" label="$\\mathbf{{V}}_R=83.2\\angle -33.7^\\circ$ (along $\\mathbf{{I}}$)" color=1
arrow "{lx}" "{ly}" label="$\\mathbf{{V}}_L=110.9\\angle 56.3^\\circ$ ($90^\\circ$ ahead of $\\mathbf{{I}}$)" color=2
arrow "{cx}" "{cy}" label="$\\mathbf{{V}}_C=55.5\\angle -123.7^\\circ$ ($90^\\circ$ behind $\\mathbf{{I}}$)" color=3
text "{r(rx + 6)}" "{r(ry - 4)}" "$\\mathbf{{V}}_R$"
text "{r(lx + 8)}" "{r(ly + 4)}" "$\\mathbf{{V}}_L$"
text "{r(cx - 9)}" "{r(cy - 4)}" "$\\mathbf{{V}}_C$"
text "{r(ix + 4)}" "{r(iy + 7)}" "$\\mathbf{{I}}$"
caption "$\\mathbf{{V}}_L$ and $\\mathbf{{V}}_C$ sit on one straight line through the origin, pointing opposite ways. Both are at right angles to $\\mathbf{{I}}$."
```"""
    g2 = f"""```graph
title "Step 3: tip-to-tail, they land on $\\mathbf{{V}}_s$"
x -10 140 label="Re"
y -60 60 label="Im"
equal
arrow "{rx}" "{ry}" label="1. $\\mathbf{{V}}_R$ from the origin" color=1
arrow "{t1x}" "{t1y}" x0="{rx}" y0="{ry}" label="2. $\\mathbf{{V}}_L$ starts at $\\mathbf{{V}}_R$'s tip" color=2
arrow "{ex_}" "{ey}" x0="{ox}" y0="{oy}" label="3. $\\mathbf{{V}}_C$ starts at $\\mathbf{{V}}_L$'s tip and runs back down the same line" color=3
arrow "100" "0" label="$\\mathbf{{V}}_s=100\\angle 0^\\circ$ (origin to the last tip)" color=4
text "{r(rx / 2 - 8)}" "{r(ry / 2 - 6)}" "$\\mathbf{{V}}_R$"
text "{r(rx + (t1x - rx) * 0.3 - 9)}" "{r(ry + (t1y - ry) * 0.3 + 3)}" "$\\mathbf{{V}}_L$"
text "{r((t1x + 100) / 2 + 13)}" "{r(t1y / 2 - 4)}" "$\\mathbf{{V}}_C$"
text "50" "6" "$\\mathbf{{V}}_s$"
caption "$\\mathbf{{V}}_C$ really lies right on top of $\\mathbf{{V}}_L$'s line. It's nudged sideways here so you can see both. It cancels the top half of $\\mathbf{{V}}_L$ and ends at $100\\angle 0^\\circ$. The arrows make a closed loop with $\\mathbf{{V}}_s$: that's KVL drawn as arrows."
```"""
    return g1, g2


G11A, G11B = phasor_graphs()

# ---------------------------------------------------------------- the note
P('''
**How to use this:** set a timer for each problem. Keep the formula sheet open beside you and **say which sheet step you're on** as you write it, like on the exam. Then open the solution and check your steps, not just the answer.

| Block | Problems | Time |
|---|---|---|
| A · RL / RC (§6) | Q1–Q2 | 13 min |
| B · RLC (§7) | Q3–Q4 | 18 min |
| C · AC analysis (§10) | Q5–Q6 | 13 min |
| D · AC power (§12) | Q7–Q10 | 36 min |
| E · Phasor pictures (§11) | Q11 | 6 min |

That's about 86 minutes. If you're short on time, do Q2, Q4, Q6, Q8 and Q9 first. They cover the most.
''')

H2('A · RL / RC (§6)')
PRAC('RL natural response', 6, r'''
The switch was closed a long time and opens at $t=0$. Find $i_L(t)$ (arrow down through $L$) and $v_a(t)$ for $t>0$.
''' + sch(r'''
V1 0,2 -> 0,0 "$24\,\mathrm{V}$"
R1 0,2 -> 3,2 "$4\,\Omega$"
S1 3,2 -> 5,2 "$t=0$" state=closed action=open
R2 5,2 -> 5,0 "$12\,\Omega$"
wire 5,2 -> 8,2
L1 8,2 -> 8,0 "$2\,\mathrm{H}$" i="$i_L$"
wire 8,0 -> 0,0
ground 0,0
terminal 5,2 "a"
'''), r'''
1. **§6 Before ($0^-$):** $L$ = wire. That wire shorts out the $12\,\Omega$, so all the current goes through $L$: $i_L(0)=\frac{24}{4}=6\,\mathrm{A}$.
2. **§6 Final:** the switch cuts the source off. Nothing left to drive it, so $i_f=0$.
3. **§6 Time constant:** source gone, $L$ only sees the $12\,\Omega$: $\tau=\frac{L}{R}=\frac{2}{12}=\frac16\,\mathrm{s}$.
4. **§6 Write it:** $i_L=0+(6-0)e^{-6t}=6e^{-6t}\,\mathrm{A}$.
5. **§6 Other variable:** $i_L$ goes down through $L$, so it comes back **up** through the $12\,\Omega$. Current going up through a resistor means the top is lower: $v_a=-12\,i_L=-72e^{-6t}\,\mathrm{V}$.

Takeaway: $v_a$ jumps from $0$ to $-72\,\mathrm{V}$ at $t=0^+$. Only $i_L$ can't jump.
''', r'$i_L=6e^{-6t}\,\mathrm{A}$, $v_a=-72e^{-6t}\,\mathrm{V}$')

PRAC('RC step, Thévenin first', 7, r'''
$C$ starts at $v_C(0)=5\,\mathrm{V}$. The switch closes at $t=0$. Find $v_C(t)$ and the current into $C$ at $t=0^+$.
''' + sch(r'''
V1 0,2 -> 0,0 "$30\,\mathrm{V}$"
R1 0,2 -> 3,2 "$10\,\mathrm{k\Omega}$"
R2 3,2 -> 3,0 "$20\,\mathrm{k\Omega}$"
S1 3,2 -> 6,2 "$t=0$" action=close
C1 6,2 -> 6,0 "$5\,\mu\mathrm{F}$" v="$v_C$"
wire 6,0 -> 0,0
ground 0,0
'''), r'''
1. **§6 Before:** given, $v_C(0^-)=5\,\mathrm{V}$, and $C$ can't jump, so $v_C(0^+)=5\,\mathrm{V}$.
2. **§4 Thévenin from $C$'s view:** pull $C$ out, look left from its terminals.
   - $V_{Th}$ = divider: $30\cdot\frac{20}{10+20}=20\,\mathrm{V}$.
   - $R_{Th}$: source off (wire), so $10\,\mathrm{k}\parallel 20\,\mathrm{k}=6.67\,\mathrm{k\Omega}$.
3. **§6 Final:** $C$ = open at the end, so $v_f=V_{Th}=20\,\mathrm{V}$.
4. **§6 Time constant:** $\tau=R_{Th}C=(6.67\mathrm{k})(5\mu)=33.3\,\mathrm{ms}$, so $1/\tau=30$.
5. **§6 Write it:** $v_C=20+(5-20)e^{-30t}=20-15e^{-30t}\,\mathrm{V}$.
6. **Current at $0^+$:** $i_C=C\frac{dv_C}{dt}=(5\mu)(15)(30)=2.25\,\mathrm{mA}$. Check with the Thévenin circuit: $\frac{20-5}{6.67\mathrm{k}}=2.25\,\mathrm{mA}$ ✓.
''', r'$v_C=20-15e^{-30t}\,\mathrm{V}$, $i_C(0^+)=2.25\,\mathrm{mA}$')

H2('B · RLC (§7)')
PRAC('Series RLC, no source', 8, r'''
$C$ is charged to $10\,\mathrm{V}$ and the switch closes at $t=0$. $R=100\,\Omega$, $L=10\,\mathrm{mH}$, $C=1\,\mu\mathrm{F}$, all in one loop. Find $i(t)$. Then: what $R$ would make it critically damped?
''' + sch(r'''
C1 0,0 -> 0,2 "$1\,\mu\mathrm{F}$" v="$10\,\mathrm{V}$"
S1 0,2 -> 2,2 "$t=0$" action=close
R1 2,2 -> 5,2 "$100\,\Omega$" i="$i$"
L1 5,2 -> 5,0 "$10\,\mathrm{mH}$"
wire 5,0 -> 0,0
ground 0,0
'''), r'''
1. **§7 Before:** $i(0)=0$ (switch open, and $L$ can't jump). $v_C(0)=10\,\mathrm{V}$.
2. **§7 Shape:** one loop, so **series**. $\omega_0=\frac{1}{\sqrt{LC}}=\frac{1}{\sqrt{10^{-8}}}=10\,000$, $\alpha=\frac{R}{2L}=\frac{100}{0.02}=5000$. $\alpha<\omega_0$ → **Under**. $\omega_d=\sqrt{10\,000^2-5000^2}=8660$.
3. **§7 Choose:** series, no source → $x=i$, $x_f=0$.
4. **§7 Start:** $i(0^+)=0$. Slope: at $0^+$ no current, so $R$ drops nothing and all $10\,\mathrm{V}$ sits on $L$: $\frac{di}{dt}=\frac{v_L}{L}=\frac{10}{0.01}=1000\,\mathrm{A/s}$.
5. **§7 General (under):** $i=e^{-5000t}(B_1\cos 8660t+B_2\sin 8660t)$.
6. **§7 Constants:** $B_1=i(0)=0$. Slope $=\omega_dB_2-\alpha B_1=8660B_2=1000$, so $B_2=0.1155$.
7. **Critical $R$** (sheet, "Crit R" line): series → $R=2\sqrt{L/C}=2\sqrt{10^4}=200\,\Omega$.
''', r'$i=0.1155e^{-5000t}\sin 8660t\,\mathrm{A}$; critical at $R=200\,\Omega$')

PRAC('Parallel step: Norton from the L–C view first', 10, r'''
Everything is at zero, then the switch closes at $t=0$. Find $i_L(t)$ (arrow down through $L$).

This is the "look from the $L$ and $C$" skill: they're in parallel, so find what the rest of the circuit looks like to them.
''' + sch(r'''
V1 0,2 -> 0,0 "$50\,\mathrm{V}$"
S1 0,2 -> 2,2 "$t=0$" action=close
R1 2,2 -> 5,2 "$50\,\Omega$"
R2 5,2 -> 5,0 "$50\,\Omega$"
wire 5,2 -> 8,2
C1 8,2 -> 8,0 "$0.8\,\mathrm{mF}$"
wire 8,2 -> 11,2
L1 11,2 -> 11,0 "$2\,\mathrm{H}$" i="$i_L$"
wire 11,0 -> 0,0
ground 0,0
'''), r'''
1. **§7 Before:** everything at zero: $i_L(0)=0$, $v_C(0)=0$.
2. **Norton seen by the $L$–$C$ pair (§4):** cover up $L$ and $C$ and look left.
   - $R_N$: source off (wire), so $50\parallel 50=25\,\Omega$.
   - $I_N$: short the terminals. The short kills the right $50\,\Omega$, so $I_N=\frac{50}{50}=1\,\mathrm{A}$.
   - Now it's a plain **parallel** RLC: $1\,\mathrm{A}$ source, $25\,\Omega$, $C$, $L$, all side by side.
3. **§7 Shape:** parallel: $\alpha=\frac{1}{2RC}=\frac{1}{2(25)(0.8\mathrm{m})}=25$, $\omega_0=\frac{1}{\sqrt{2(0.8\mathrm{m})}}=25$. Equal → **Crit**, $s=-25$ (twice).
4. **§7 Choose:** parallel **with** a source → $x=i_L$, and at the end $L$ = wire takes all of it: $x_f=I_N=1\,\mathrm{A}$.
5. **§7 Start:** $i_L(0^+)=0$. Slope $=\frac{v(0^+)}{L}=\frac{v_C(0)}{L}=0$ ($L$ and $C$ share a voltage).
6. **§7 General (crit):** $i_L=1+(D_1t+D_2)e^{-25t}$.
7. **§7 Constants:** $D_2=0-1=-1$. Slope: $D_1-25D_2=0$, so $D_1=-25$.
''', r'$i_L=1-(25t+1)e^{-25t}\,\mathrm{A}$')

H2('C · AC analysis (§10)')
PRAC('Series RLC with phasors', 5, r'''
$v_s=100\cos 1000t\,\mathrm{V}$ drives $30\,\Omega$, $40\,\mathrm{mH}$ and $50\,\mu\mathrm{F}$ in series. Find $i(t)$ and $v_C(t)$.
''', r'''
1. **§10 Phasors:** $\mathbf{V}_s=100\angle 0^\circ$, $\omega=1000$.
2. **§10 Impedances:** $Z_L=j(1000)(0.04)=j40$, $Z_C=\frac{-j}{(1000)(50\mu)}=-j20$. Total $Z=30+j40-j20=30+j20=36.06\angle 33.69^\circ\,\Omega$.
3. **§10 Solve:** $\mathbf{I}=\frac{100\angle 0^\circ}{36.06\angle 33.69^\circ}=2.774\angle -33.69^\circ\,\mathrm{A}$. Divide magnitudes, subtract angles.
4. $\mathbf{V}_C=\mathbf{I}\,Z_C=(2.774\angle -33.69^\circ)(20\angle -90^\circ)=55.47\angle -123.69^\circ\,\mathrm{V}$.
5. **§10 Back to time:** $i=2.774\cos(1000t-33.69^\circ)\,\mathrm{A}$, $v_C=55.47\cos(1000t-123.69^\circ)\,\mathrm{V}$.

Check: $Z$ has $+j$, so it's inductive and $i$ lags $v$ ✓. $v_C$ lags $i$ by $90^\circ$ ✓ (sheet §11).
''', r'$i=2.774\cos(1000t-33.69^\circ)\,\mathrm{A}$, $v_C=55.47\cos(1000t-123.69^\circ)\,\mathrm{V}$')

PRAC('AC Thévenin (you use this again in Q9)', 8, r'''
$v_s=20\cos\omega t\,\mathrm{V}$. The impedances below are already at that $\omega$. Find the Thévenin equivalent at $a$–$b$.
''' + sch(r'''
V1 0,2 -> 0,0 "$20\angle 0^\circ$"
R1 0,2 -> 3,2 "$4\,\Omega$"
C1 3,2 -> 3,0 "$-j4\,\Omega$"
L1 3,2 -> 6,2 "$j1\,\Omega$"
wire 6,0 -> 0,0
ground 0,0
terminal 6,2 "a"
terminal 6,0 "b"
'''), r'''
1. **§4 Case A (independent sources only):** $V_{Th}$ = open-circuit voltage, $Z_{Th}$ = source off.
2. **$\mathbf{V}_{Th}$:** with $a$–$b$ open, no current flows in the $j1$, so $\mathbf{V}_{ab}$ = voltage on the $-j4$. Divider: $20\cdot\frac{-j4}{4-j4}$. Multiply top and bottom by $(4+j4)$: $\frac{20(-j4)(4+j4)}{32}=\frac{20(16-j16)}{32}=10-j10=14.14\angle -45^\circ\,\mathrm{V}$ (peak).
3. **$Z_{Th}$:** source → wire. Then $4\parallel -j4=\frac{4(-j4)}{4-j4}=2-j2$, plus the $j1$ in series: $Z_{Th}=2-j1\,\Omega$.
''', r'$\mathbf{V}_{Th}=14.14\angle -45^\circ\,\mathrm{V}$ (peak), $Z_{Th}=2-j1\,\Omega$')

H2('D · AC power (§12)')
P('''
Four problems, each on a different part of §12:
- **Q7:** steps 1–3 and the pf angle.
- **Q8:** adding loads, a line, then pf correction. This one needs you to understand the circuit, not just plug in.
- **Q9:** max power, plus the restricted case from the lectures.
- **Q10:** pf correction to a value that isn't 1.
''')
PRAC('One load: P, Q, pf angle', 5, r'''
A load has $v=200\cos(\omega t+30^\circ)\,\mathrm{V}$ and $i=10\cos(\omega t-23.13^\circ)\,\mathrm{A}$. Find $P$, $Q$, $|S|$ and the pf. Is it leading or lagging?
''', r'''
1. **§12 Step 1 (peak or rms):** written as $\cos$ with no "rms", so **peak**. Use the ½.
2. **pf angle:** $\theta=\theta_v-\theta_i=30-(-23.13)=53.13^\circ$. **Not** $-23.13^\circ$. Using $\theta_i$ alone is a trap on the sheet.
3. **§12 Step 2:** $P=\frac12 V_mI_m\cos\theta=\frac12(200)(10)(0.6)=600\,\mathrm{W}$. $Q=\frac12(200)(10)\sin\theta=800\,\mathrm{VAR}$. $|S|=\sqrt{600^2+800^2}=1000\,\mathrm{VA}$.
4. **§12 Step 3 (sign of $Q$):** $Q>0$ → current lags → inductive → **lagging**.
5. **pf** $=\cos 53.13^\circ=0.6$ lagging.
''', r'$P=600\,\mathrm{W}$, $Q=800\,\mathrm{VAR}$, $|S|=1000\,\mathrm{VA}$, pf $=0.6$ lagging')

PRAC('Two loads, a line, then pf correction', 15, r'''
Two loads sit in parallel at the end of a line. The load voltage is $240\angle 0^\circ\,\mathrm{V\ rms}$, $60\,\mathrm{Hz}$.
- Load 1: $12\,\mathrm{kW}$ at pf $0.8$ lagging.
- Load 2: $6\,\mathrm{kVA}$ at pf $0.6$ leading.
- Line: $0.05+j0.1\,\Omega$.

Find (a) the total $S$ and pf of the loads, (b) the line current, (c) the source voltage $\mathbf{V}_s$ and the line loss, (d) the $C$ across the loads that makes pf $=1$, and the new line loss.
''' + sch(r'''
V1 0,2 -> 0,0 "$\mathbf{V}_s$"
R1 0,2 -> 3,2 "$0.05\,\Omega$"
L1 3,2 -> 6,2 "$j0.1\,\Omega$" i="$\mathbf{I}$"
X1 6,2 -> 6,0 "Load 1" v="$240\angle 0^\circ$"
wire 6,2 -> 9,2
X2 9,2 -> 9,0 "Load 2"
wire 9,0 -> 0,0
ground 0,0
'''), r'''
**Understand the circuit first:** both loads have the **same** $240\,\mathrm{V}$ across them (parallel). The line current is the total of both loads' currents. The line sits between the source and the loads, so $\mathbf{V}_s$ is bigger than $240$ by the line's drop.

1. **§12 Step 1:** says rms → no ½.
2. **§12 Step 2 (each load's $S$, from "what's given"):**
   - Load 1, given $P$ and pf: $\theta=\cos^{-1}0.8=36.87^\circ$, $Q=P\tan\theta=12\cdot 0.75=9\,\mathrm{kVAR}$. $S_1=12+j9\,\mathrm{kVA}$.
   - Load 2, given $|S|$ and pf: $P=|S|\,\text{pf}=6(0.6)=3.6\,\mathrm{kW}$, $|Q|=6(0.8)=4.8\,\mathrm{kVAR}$.
3. **§12 Step 3 (sign of $Q$):** load 1 lagging → $+9$. Load 2 leading → $-4.8$. So $S_2=3.6-j4.8\,\mathrm{kVA}$.
4. **§12 Step 4 (add):** $S=S_1+S_2=15.6+j4.2\,\mathrm{kVA}$. Add $P$'s and $Q$'s. **Never** add the $|S|$'s or the pf's.
   - pf $=\frac{P}{|S|}=\frac{15.6}{16.16}=0.966$ lagging ($Q>0$).
5. **§12 Step 5, line current:** $\mathbf{I}=\left(\frac{S}{\mathbf{V}}\right)^*=\left(\frac{15\,600+j4200}{240}\right)^*=65-j17.5\,\mathrm{A}$, $|\mathbf{I}|=67.3\,\mathrm{A}$.
6. **§12 Step 5, source voltage:** $\mathbf{V}_s=\mathbf{V}_L+Z_{\text{line}}\mathbf{I}=240+(0.05+j0.1)(65-j17.5)=240+(5+j5.63)=245+j5.63$, so $|\mathbf{V}_s|=245.1\,\mathrm{V}$.
   - **Line loss** $=|\mathbf{I}|^2R_{\text{line}}=67.3^2(0.05)=226.6\,\mathrm{W}$.
7. **PF correction row:** pf $=1$ means cancel **all** of $Q$: $Q_C=4200\,\mathrm{VAR}$. $C=\frac{Q_C}{\omega V_{\text{rms}}^2}=\frac{4200}{377(240^2)}=193.4\,\mu\mathrm{F}$, in parallel with the loads.
8. **After:** $S=15\,600+j0$, so $\mathbf{I}=65\,\mathrm{A}$. Loss $=65^2(0.05)=211.3\,\mathrm{W}$. The loads still get the same $P$, but the line wastes less.
''', r'(a) $15.6+j4.2\,\mathrm{kVA}$, pf $0.966$ lag; (b) $65-j17.5\,\mathrm{A}$; (c) $|\mathbf{V}_s|=245.1\,\mathrm{V}$, $226.6\,\mathrm{W}$; (d) $193.4\,\mu\mathrm{F}$, $211.3\,\mathrm{W}$')

PRAC('Max power, then a resistor-only load', 10, r'''
Use the Thévenin from Q6: $\mathbf{V}_{Th}=14.14\angle -45^\circ\,\mathrm{V}$ (peak), $Z_{Th}=2-j1\,\Omega$.

(a) What $Z_L$ gets the most average power, and how much?
(b) Now the load **must be a plain resistor** $R_L$. What $R_L$, and how much power now?
''', r'''
**(a) §12 Max power row:**
1. $Z_L=Z_{Th}^*=2+j1\,\Omega$. Same real part, flip the sign of $j$. The $j$ parts cancel.
2. **Peak or rms:** $\mathbf{V}_{Th}$ came from a peak source, so use $8R_{Th}$: $P_{\max}=\frac{|\mathbf{V}_{Th}|^2}{8R_{Th}}=\frac{200}{8(2)}=12.5\,\mathrm{W}$.

**(b) Restricted load (lecture W11 p.33, W12 p.24, not on your sheet, so write it in):**
- If $Z_L$ is restricted: pick $X_L$ as close to $-X_{Th}$ as you can. Then pick $R_L=\sqrt{R_{Th}^2+(X_{Th}+X_L)^2}$.
- Resistor only means $X_L=0$, so $R_L=\sqrt{2^2+(-1)^2}=|Z_{Th}|=2.236\,\Omega$.
- **Careful:** $\frac{|V|^2}{8R}$ no longer works. Find the current: $\mathbf{I}=\frac{\mathbf{V}_{Th}}{Z_{Th}+R_L}=\frac{14.14}{|4.236-j1|}=\frac{14.14}{4.352}=3.249\,\mathrm{A}$ (peak).
- $P=\frac12|\mathbf{I}|^2R_L=\frac12(3.249^2)(2.236)=11.80\,\mathrm{W}$. A bit less than $12.5$, as it should be.
''', r'(a) $Z_L=2+j1\,\Omega$, $12.5\,\mathrm{W}$; (b) $R_L=2.236\,\Omega$, $11.80\,\mathrm{W}$')

PRAC('PF correction to 0.95 (not to 1)', 6, r'''
A motor takes $50\,\mathrm{kW}$ at pf $0.7$ lagging from $480\,\mathrm{V\ rms}$, $60\,\mathrm{Hz}$. What $C$ in parallel raises the pf to $0.95$ lagging?
''', r'''
1. **§12 Step 1:** rms.
2. **Old $Q$:** $\theta_1=\cos^{-1}0.7=45.57^\circ$. $Q_1=P\tan\theta_1=50(1.0202)=51.01\,\mathrm{kVAR}$.
3. **New $Q$:** $C$ adds no $P$, so $P$ stays $50\,\mathrm{kW}$. $\theta_2=\cos^{-1}0.95=18.19^\circ$. $Q_2=50(0.3287)=16.43\,\mathrm{kVAR}$.
4. **PF correction row:** $Q_C=Q_1-Q_2=34.58\,\mathrm{kVAR}$. $C=\frac{Q_C}{\omega V^2}=\frac{34\,580}{377(480^2)}=398\,\mu\mathrm{F}$.

Trap: don't cancel all of $Q$ here. That gives pf $=1$, which isn't what they asked.
''', r'$C=398\,\mu\mathrm{F}$')


H2('E · Phasor pictures (§11)')
PRAC('Draw the phasor picture for Q5', 6, r'''
Same circuit as Q5: $\mathbf{V}_s=100\angle 0^\circ$, $30\,\Omega$, $j40\,\Omega$, $-j20\,\Omega$ in series, $\mathbf{I}=2.774\angle -33.69^\circ\,\mathrm{A}$.

Sketch $\mathbf{I}$, $\mathbf{V}_R$, $\mathbf{V}_L$, $\mathbf{V}_C$, and show they add up to $\mathbf{V}_s$.
''', r'''
1. **Start with what's shared.** In series, every element has the same $\mathbf{I}$. Draw $\mathbf{I}$ first, at $-33.69^\circ$ (a bit below the right-pointing axis).
2. **§11 element rules:** each voltage points a fixed way compared with $\mathbf{I}$.
   - $R$: **in phase** with $\mathbf{I}$. $\mathbf{V}_R=30\mathbf{I}=83.2\angle -33.69^\circ$. Same direction as $\mathbf{I}$.
   - $L$: $\mathbf{V}_L$ **leads** $\mathbf{I}$ by $90^\circ$ (turn counter-clockwise). $\mathbf{V}_L=110.9\angle 56.31^\circ$.
   - $C$: $\mathbf{V}_C$ **lags** $\mathbf{I}$ by $90^\circ$ (turn clockwise). $\mathbf{V}_C=55.5\angle -123.69^\circ$.

''' + G11A + r'''

3. **§11 tip-to-tail (KVL):** draw $\mathbf{V}_R$ from the origin. Put $\mathbf{V}_L$'s tail at $\mathbf{V}_R$'s tip, then $\mathbf{V}_C$'s tail at $\mathbf{V}_L$'s tip. The last tip lands on $100\angle 0^\circ$: that's $\mathbf{V}_s$.

''' + G11B + r'''

4. **Check:** $\mathbf{V}_L$ and $\mathbf{V}_C$ point exactly opposite ($180^\circ$ apart), so together they're just $110.9-55.5=55.5$ along $\mathbf{V}_L$'s direction. That's why the circuit acts inductive overall.

What the exam can ask: "draw the phasor diagram" means exactly this. Mark each arrow with its length and angle, and make the right angles look right.
''', r'$\mathbf{I}$ at $-33.7^\circ$; $\mathbf{V}_R$ along $\mathbf{I}$, $\mathbf{V}_L$ $90^\circ$ ahead, $\mathbf{V}_C$ $90^\circ$ behind; tip-to-tail they reach $100\angle 0^\circ$')


def publish():
    idfile = os.path.join(OUT, f'doc_{KEY}.txt')
    if os.path.exists(idfile):
        doc_id = open(idfile).read().strip()
        url = f'{API}/documents/{doc_id}'
        doc = _get(url)
        ops = [{'op': 'remove', 'block_id': b['id']} for b in doc['blocks']]
        prev = None
        for b in B:
            b = dict(b, id=str(uuid.uuid4()))
            ops.append({'op': 'insert', 'block': b, 'after_id': prev})
            prev = b['id']
        out = _send(url, {'expected_revision': doc['revision'], 'operations': ops, 'actor': 'agent'}, 'PATCH')
        print('REPLACED', doc_id, len(out['blocks']))
        return
    _send(f'{API}/documents', {
        'title': TITLE, 'document_type': 'study_notes', 'academic_week': None,
        'topic_keys': ['rl_circuits', 'rc_circuits', 'rlc_circuits', 'phasors', 'ac_power'],
        'blocks': B, 'actor': 'agent', 'idempotency_key': f'elec221-{KEY}-v1', 'separate_copy': True,
    }, 'POST')
    hits = [d for d in _get(f'{API}/documents?limit=100') if d['title'] == TITLE]
    open(idfile, 'w').write(hits[0]['document_id'])
    print('CREATED', hits[0]['document_id'])


if __name__ == '__main__':
    print(f'OK: {Q[0]} problems, {len(B)} blocks')
    if '--publish' in sys.argv:
        publish()
