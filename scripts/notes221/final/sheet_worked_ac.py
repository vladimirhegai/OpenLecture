r"""Page 4 of the ELEC 221 final formula sheet: fully worked TEXTBOOK examples.

RL/RC (§6), RLC (§7), AC analysis (§10) and AC power (§12). Every solution follows the sheet's recipe step by
step and names the step it is on. Circuits and numbers come from the verified practice notes
(complete.py, part2.py, part3.py, power24.py). Every number printed below is checked first.

Run from repo root:
    .venv/Scripts/python.exe scripts/notes221/final/sheet_worked_ac.py
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'notes221'))
sys.path.insert(0, HERE)

from lib221 import near  # noqa: E402
from sheet_content import ex, sec  # noqa: E402


def par(*zs):
    return 1 / sum(1 / z for z in zs)


def deg(z):
    return math.degrees(cmath.phase(z))


def check_ode_2nd(a, w0, xf, fn, t_vals=(0.0, 1e-4, 5e-4, 1e-3, 2e-3)):
    for t in t_vals:
        h = max(1e-7, 1e-5 / max(w0, a, 1.0))
        x = fn(t)
        xp = (fn(t + h) - fn(t - h)) / (2 * h)
        xpp = (fn(t + h) - 2 * x + fn(t - h)) / (h * h)
        res = xpp + 2 * a * xp + (w0 ** 2) * (x - xf)
        scale = max(abs(xpp), abs(2 * a * xp), abs((w0 ** 2) * (x - xf)), 1.0)
        assert abs(res) < 1e-4 * scale, f'ODE mismatch at t={t}: res={res}, scale={scale}'


def slope0(fn, h=1e-9):
    return (fn(h) - fn(-h)) / (2 * h)


# ==============================================================================
# CHECKS (every number shown on the page)
# ==============================================================================

# B1 · P7.1: RL natural + energy %
near(3 + par(30, 6), 8.0); near(120 / 8, 15.0); near(15 * 30 / 36, 12.5)
near(0.5 * 8e-3 * 12.5 ** 2, 0.625); near(8e-3 / 2, 4e-3)
near(1 - math.exp(-2 * 5 / 4), 0.918, rel=1e-3)

# B2 · P7.52: RC, Thévenin first
near(-200 * 150 / (150 + 50), -150.0); near(12.5e3 + par(50e3, 150e3), 50e3)
near(50e3 * 40e-9, 2e-3); near(120 - (-150), 270.0)
near(40e-9 * 270 * (-500) * 1e3, -5.4)
near(10e3 * 40e-9, 0.4e-3)

# B3 · P7.77: RC, two switch times
near(3e-3 * 2e3, 6.0); near(2e3 * 5e-9, 10e-6)
v3_77 = 6 * (1 - math.exp(-0.3)); near(v3_77, 1.555, rel=1e-3)
vf_77 = 12 / 5; near(-3e-3 + vf_77 / 2e3 + (vf_77 + 12) / 8e3, 0.0, abs_=1e-12); near(vf_77, 2.4)
near(par(2e3, 8e3), 1.6e3); near(1.6e3 * 5e-9, 8e-6); near(v3_77 - 2.4, -0.845, rel=1e-3)

# B4 · P8.45: series, no source, over
near(120 / 8e3, 15e-3); near(120 * 5 / 8, 75.0)
near(1 / math.sqrt(1 * 250e-9), 2000.0); near(5000 / 2, 2500.0)
near(-2500 + math.sqrt(2500 ** 2 - 2000 ** 2), -1000.0); near(-2500 - math.sqrt(2500 ** 2 - 2000 ** 2), -4000.0)
near(75 - 5000 * 15e-3, 0.0)
io_45 = lambda t: 0.020 * math.exp(-1000 * t) - 0.005 * math.exp(-4000 * t)  # noqa: E731
vo_45 = lambda t: 80 * math.exp(-1000 * t) - 5 * math.exp(-4000 * t)  # noqa: E731
check_ode_2nd(2500, 2000, 0.0, io_45)
near(io_45(0), 15e-3); near(slope0(io_45), 0.0, abs_=1e-6)
for _t in (0.0, 2e-4, 1e-3):
    near(vo_45(_t), 5000 * io_45(_t) + 1.0 * slope0(lambda s: io_45(s + _t)), rel=1e-4)
    near(io_45(_t), -250e-9 * slope0(lambda s: vo_45(s + _t)), rel=1e-4)

# B5 · P8.53: series, step, critical
near(1 / math.sqrt(0.04 * 0.01), 50.0); near(4 / (2 * 0.04), 50.0)
vo_53 = lambda t: 100 + (5000 * t + 100) * math.exp(-50 * t)  # noqa: E731
check_ode_2nd(50, 50, 100.0, vo_53, t_vals=(0.0, 0.01, 0.05, 0.1))
near(vo_53(0), 200.0); near(slope0(vo_53, 1e-6), 0.0, abs_=1e-3)
near(200 - 100, 100.0); near(0 + 50 * 100, 5000.0)

# B6 · P8.27: parallel, step, charged C (Norton first)
near(30 / 800, 37.5e-3)
near(1 / math.sqrt(25 * 6.25e-6), 80.0); near(1 / (2 * 800 * 6.25e-6), 100.0)
near(30 / 25, 1.2)
near(-100 + math.sqrt(100 ** 2 - 80 ** 2), -40.0); near(-100 - math.sqrt(100 ** 2 - 80 ** 2), -160.0)
io_27 = lambda t: 0.0375 - 0.040 * math.exp(-40 * t) + 0.0025 * math.exp(-160 * t)  # noqa: E731
check_ode_2nd(100, 80, 0.0375, io_27, t_vals=(0.0, 0.005, 0.02, 0.05))
near(io_27(0), 0.0, abs_=1e-12); near(slope0(io_27, 1e-6), 1.2, rel=1e-4)

# B7 · P9.26: AC current divider
I1_26 = 0.2 * (80 + 240j) / ((240 - 80j) + (80 + 240j))
near(((80 + 240j) / (320 + 160j)).real, 0.5); near(((80 + 240j) / (320 + 160j)).imag, 0.5)
near(I1_26.real, 0.1); near(I1_26.imag, 0.1); near(abs(I1_26), 0.1414, rel=1e-3); near(deg(I1_26), 45.0)
Vo_26 = 240 * I1_26; near(abs(Vo_26), 33.94, rel=1e-3); near(deg(Vo_26), 45.0)

# B8 · P9.85: line + load, then add a C
I_85 = 440 / 22 + 440 / 22j; near(I_85.real, 20.0); near(I_85.imag, -20.0)
Vl_85 = (0.2 + 1.6j) * I_85; near(Vl_85.real, 36.0); near(Vl_85.imag, 28.0)
Vs_85 = 440 + Vl_85; near(abs(Vs_85), 476.8, rel=1e-3); near(deg(Vs_85), 3.37, rel=5e-3)
near((440 / -22j).imag, 20.0)
Vs_85b = 440 + (0.2 + 1.6j) * 20; near(Vs_85b.real, 444.0); near(Vs_85b.imag, 32.0)
near(abs(Vs_85b), 445.2, rel=1e-3); near(deg(Vs_85b), 4.12, rel=5e-3)

# B9 · P10.17: R || L, peak
near(2500 * 0.405, 1012.5)
near(0.5 * 90 ** 2 / 1350, 3.0); near(0.5 * 90 ** 2 / 1012.5, 4.0)
S_17 = 0.5 * 90 ** 2 / par(1350, 1012.5j).conjugate(); near(S_17.real, 3.0); near(S_17.imag, 4.0)
near(abs(S_17), 5.0); near(3 / 5, 0.6)

# B10 · P10.32(a): source voltage behind a feeder
I_32 = ((24000 + 7000j) / 125).conjugate(); near(I_32.real, 192.0); near(I_32.imag, -56.0)
drop_32 = (0.006 + 0.048j) * I_32; near(drop_32.real, 3.84); near(drop_32.imag, 8.88)
Vs_32 = 125 + drop_32; near(Vs_32.real, 128.84); near(abs(Vs_32), 129.1, rel=1e-3)

# B11 · P10.32(b): pf to 1 with a parallel C
C_32 = 7000 / (2 * math.pi * 60 * 125 ** 2); near(C_32 * 1e6, 1188.4, rel=1e-3)
near(24000 / 125, 192.0)
Vs_32b = 125 + (0.006 + 0.048j) * 192; near(Vs_32b.real, 126.152); near(Vs_32b.imag, 9.216)
near(abs(Vs_32b), 126.5, rel=1e-3)

# B12 · P10.45: max power with a dependent source (rms). Vσ has + at the bottom of j5, so Vσ = -V2.
near(((5 - 10j) * (0.2 - 0.2j)).real, -1.0); near(((5 - 10j) * (0.2 - 0.2j)).imag, -3.0)
V2_45 = 250 / (-5j); near(V2_45.imag, 50.0); near(V2_45.real, 0.0, abs_=1e-9)
V1_45 = (1 - 2j) * V2_45
assert abs((250 - V1_45) / (5 - 10j) + (-V2_45) / 5 - (V1_45 - V2_45) / 10) < 1e-9   # KCL node 1
assert abs((V1_45 - V2_45) / 10 - V2_45 / 5j) < 1e-9                                  # KCL node 2
Isc_45 = 250 / (5 - 10j + 10); near(Isc_45.real, 11.54, rel=1e-3); near(Isc_45.imag, 7.69, rel=1e-3)
Zth_45 = V2_45 / Isc_45; near(Zth_45.real, 2.0); near(Zth_45.imag, 3.0)
near(50 ** 2 / (4 * 2), 312.5)


# ==============================================================================
# PAGE 4: WORKED TEXTBOOK EXAMPLES
# ==============================================================================

SIDE4_SECTIONS = [
    sec('v1', 'Worked · RL / RC (§6)',
        ex('B1', 'P7.1 · RL natural response + energy %', r'''
Closed a long time, opens at $t=0$. Find $i(t)$ and the % of the starting energy gone after $5\,\mathrm{ms}$.
```schematic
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
```
1. **§6 Before:** $L$ = wire, so it shorts out the $2\,\Omega$. The source sees $3+(30\parallel 6)=8\,\Omega$, so $15\,\mathrm{A}$ leaves it. Divider: $15\cdot\frac{30}{36}=12.5\,\mathrm{A}$ goes **down** through $L$. The arrow $i$ points **up**, so $i(0)=-12.5\,\mathrm{A}$.
2. **§6 Final:** the switch cuts the source off. No source left, so $i_f=0$.
3. **§6 Time constant:** $L$ only sees the $2\,\Omega$. $\tau=\frac{8\,\mathrm{m}}{2}=4\,\mathrm{ms}$.
4. **§6 Write it:** $i=0+(-12.5-0)e^{-t/0.004}=-12.5e^{-250t}\,\mathrm{A}$.
5. **§6 Extras (energy gone):** start $=\frac12(8\mathrm{m})(12.5^2)=0.625\,\mathrm{J}$. Gone by $5\,\mathrm{ms}$: $1-e^{-2(5)/4}=0.918$. Use $2t/\tau$ because energy goes with $i^2$.
- $\boxed{i=-12.5e^{-250t}\,\mathrm{A},\ \ 91.8\%\text{ gone}}$
'''),
        ex('B2', 'P7.52 · RC, Thévenin the far side first', r'''
At $a$ a long time, moves to $b$ at $t=0$. Find $v_C(t)$ and $i(t)$.
```schematic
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
```
1. **§6 Before:** at $a$, $C$ = open, no current in $10\,\mathrm{k}$. So $v_C(0)=120\,\mathrm{V}$.
2. **§6 Final:** Thévenin of everything right of $b$ (§4). The $200\,\mathrm{V}$ has $+$ at the **bottom**, so it's $-200$ at the top. Divider: $V_{Th}=-200\cdot\frac{150}{150+50}=-150\,\mathrm{V}=v_f$.
3. **§6 Time constant:** source off: $R_{Th}=12.5\mathrm{k}+(50\mathrm{k}\parallel 150\mathrm{k})=50\,\mathrm{k\Omega}$. $\tau=(50\mathrm{k})(40\mathrm{n})=2\,\mathrm{ms}$.
4. **§6 Write it:** $v_C=-150+[120-(-150)]e^{-500t}=-150+270e^{-500t}\,\mathrm{V}$.
5. **§6 Other variable:** $i$ goes into the $+$ side, so $i=C\frac{dv_C}{dt}=(40\mathrm{n})(270)(-500)e^{-500t}$.
- $\boxed{v_C=-150+270e^{-500t}\,\mathrm{V},\ \ i=-5.4e^{-500t}\,\mathrm{mA}}$
- Switch back $b\to a$ instead? Now $C$ only sees $10\,\mathrm{k}$: $\tau=0.4\,\mathrm{ms}$, $v_C=120-270e^{-2500t}\,\mathrm{V}$.
'''),
        ex('B3', 'P7.77 · RC, two switch times', r'''
$C$ starts empty. Switch 1 closes at $t=0$, switch 2 at $3\,\mu\mathrm{s}$. Find $v_o(t)$.
```schematic
I1 0,0 -> 0,3 "$3\,\mathrm{mA}$"
wire 0,3 -> 2,3
R1 2,3 -> 2,0 "$2\,\mathrm{k\Omega}$"
S1 2,3 -> 4,3 "$t=0$" action=close
C1 4,3 -> 4,0 "$5\,\mathrm{nF}$" v="$v_o$"
S2 4,3 -> 6,3 "$3\,\mu\mathrm{s}$" action=close
R2 6,3 -> 9,3 "$8\,\mathrm{k\Omega}$"
V1 9,0 -> 9,3 "$12\,\mathrm{V}$"
wire 9,0 -> 0,0
ground 0,0
```
1. **§6 Before:** empty, so $v_o(0)=0$.
2. **Interval 1, final & $\tau$:** $C$ sees $3\,\mathrm{mA}$ into $2\,\mathrm{k\Omega}$: $v_f=(3\mathrm{m})(2\mathrm{k})=6\,\mathrm{V}$. $\tau_1=(2\mathrm{k})(5\mathrm{n})=10\,\mu\mathrm{s}$.
3. **§6 Write it:** $v_o=6-6e^{-100\,000t}\,\mathrm{V}$. At $3\,\mu\mathrm{s}$: $6-6e^{-0.3}=1.555\,\mathrm{V}$. That's the new start.
4. **§6 Two switch times, new final:** $C$ = open again. The $12\,\mathrm{V}$ has $+$ at the **bottom**. KCL at the top: $-3\mathrm{m}+\frac{v}{2\mathrm{k}}+\frac{v+12}{8\mathrm{k}}=0\Rightarrow v_f=2.4\,\mathrm{V}$.
5. **New $\tau$:** sources off, $R_{Th}=2\mathrm{k}\parallel 8\mathrm{k}=1.6\,\mathrm{k\Omega}$, $\tau_2=8\,\mu\mathrm{s}$.
6. **§6 Write it with $t_0=3\,\mu\mathrm{s}$:** $v_o=2.4+(1.555-2.4)e^{-(t-3\mu)/8\mu}$.
- $\boxed{v_o=2.4-0.845\,e^{-125\,000(t-3\,\mu\mathrm{s})}\,\mathrm{V},\ t\ge 3\,\mu\mathrm{s}}$
'''),
    ),
    sec('v2', 'Worked · Second-Order RLC (§7)',
        ex('B4', 'P8.45 · Series, no source, over', r'''
Closed a long time, opens at $t=0$. Find $i_o(t)$, then $v_o(t)$.
```schematic
V1 0,4 -> 0,0 "$120\,\mathrm{V}$"
R1 0,4 -> 3,4 "$3\,\mathrm{k\Omega}$"
S1 3,4 -> 6,4 "$t=0$" state=closed action=open
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$i_o$"
L1 6,2 -> 6,0 "$1\,\mathrm{H}$"
wire 6,4 -> 9,4
C1 9,4 -> 9,0 "$250\,\mathrm{nF}$" v="$v_o$" flip
wire 9,0 -> 0,0
ground 0,0
```
1. **§7 BEFORE:** $L$ = wire, $C$ = open. $i_o(0)=\frac{120}{3\mathrm{k}+5\mathrm{k}}=15\,\mathrm{mA}$. $v_o(0)=120\cdot\frac{5}{8}=75\,\mathrm{V}$.
2. **§7 SHAPE:** after the switch, $5\,\mathrm{k}$, $L$, $C$ make one loop: **series**. $\omega_0=\frac{1}{\sqrt{1(250\mathrm{n})}}=2000$, $\alpha=\frac{5000}{2(1)}=2500$ → **Over**.
3. **§7 CHOOSE:** series, no source → $x=i_o$, $x_f=0$. (The current is the one thing all three share.)
4. **§7 START:** $i_o(0^+)=15\,\mathrm{mA}$. Slope $=\frac{v_L(0^+)}{L}$. KVL round the loop: $v_L=v_o-5000\,i_o=75-75=0$, so slope $=0$.
5. **§7 GENERAL:** $s=-2500\pm\sqrt{2500^2-2000^2}=-1000,\,-4000$.
6. **§7 CONSTANTS:** $A_1+A_2=15\,\mathrm{m}$, $\;-1000A_1-4000A_2=0\Rightarrow A_1=20\,\mathrm{m},\ A_2=-5\,\mathrm{m}$.
7. **§7 OTHER VARIABLE:** same KVL: $v_o=5000\,i_o+L\frac{di_o}{dt}$. Check: $v_o(0)=80-5=75$ ✓.
- $\boxed{i_o=20e^{-1000t}-5e^{-4000t}\,\mathrm{mA}}$
- $\boxed{v_o=80e^{-1000t}-5e^{-4000t}\,\mathrm{V}}$
'''),
        ex('B5', 'P8.53 · Series step, critical', r'''
$v_s$ drops from $200\,\mathrm{V}$ to $100\,\mathrm{V}$ at $t=0$. Find $v_o(t)$.
```schematic
V1 0,3 -> 0,0 "$v_s$"
R1 0,3 -> 3,3 "$4\,\Omega$" i="$i$"
L1 3,3 -> 6,3 "$40\,\mathrm{mH}$"
C1 6,3 -> 6,0 "$10\,\mathrm{mF}$" v="$v_o$" flip
wire 6,0 -> 0,0
ground 0,0
```
1. **§7 BEFORE:** with $200\,\mathrm{V}$ on: $C$ = open, so $i(0)=0$ and no drop on $R$: $v_o(0)=200\,\mathrm{V}$.
2. **§7 SHAPE:** series. $\omega_0=\frac{1}{\sqrt{0.04(0.01)}}=50$, $\alpha=\frac{4}{2(0.04)}=50$ → **Crit**.
3. **§7 CHOOSE:** series **with** source → $x=v_o$ (the $C$ voltage). $x_f$: $C$ ends up holding the new source, $100\,\mathrm{V}$.
4. **§7 START:** $v_o(0^+)=200$. Slope $=\frac{i(0^+)}{C}=\frac{0}{C}=0$.
5. **§7 GENERAL:** $v_o=100+(D_1t+D_2)e^{-50t}$.
6. **§7 CONSTANTS:** $D_2=200-100=100$, $\;D_1=0+50(100)=5000$.
- $\boxed{v_o=100+(5000t+100)e^{-50t}\,\mathrm{V}}$
- Trap: $x_f$ is the **new** source value ($100$), not $0$. A source changing value is still a step.
'''),
        ex('B6', 'P8.27 · Parallel step, charged C (Norton first)', r'''
Open a long time, closes at $t=0$. Find $i_o(t)$.
```schematic
V1 0,3 -> 0,0 "$30\,\mathrm{V}$"
R1 0,3 -> 3,3 "$800\,\Omega$"
C1 3,3 -> 3,0 "$6.25\,\mu\mathrm{F}$" v="$v_C$"
S1 3,3 -> 6,3 "$t=0$" action=close
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
```
1. **§7 BEFORE:** switch open. $C$ = open, no current, so $v_C(0)=30\,\mathrm{V}$. $L$ is cut off: $i_o(0)=0$.
2. **Norton (§4):** after the switch, $R$, $C$, $L$ all sit between the top wire and ground, but the $800\,\Omega$ is in **series** with the $30\,\mathrm{V}$. Swap it: $\frac{30}{800}=37.5\,\mathrm{mA}$ in parallel with $800\,\Omega$. Now it's a plain parallel RLC.
3. **§7 SHAPE:** $\omega_0=\frac{1}{\sqrt{25(6.25\mu)}}=80$, $\alpha=\frac{1}{2(800)(6.25\mu)}=100$ → **Over**.
4. **§7 CHOOSE:** parallel **with** source → $x=i_o$ (the $L$ current), $x_f=37.5\,\mathrm{mA}$ ($L$ = wire at the end, it takes all of $I_N$).
5. **§7 START:** $i_o(0^+)=0$. Slope $=\frac{v_C(0^+)}{L}=\frac{30}{25}=1.2\,\mathrm{A/s}$ ($L$ and $C$ share the same voltage).
6. **§7 GENERAL:** $s=-100\pm\sqrt{100^2-80^2}=-40,\,-160$.
7. **§7 CONSTANTS:** $A_1+A_2=0-0.0375$, $\;-40A_1-160A_2=1.2\Rightarrow A_1=-40\,\mathrm{m},\ A_2=2.5\,\mathrm{m}$.
- $\boxed{i_o=37.5-40e^{-40t}+2.5e^{-160t}\,\mathrm{mA}}$
'''),
    ),
    sec('v3', 'Worked · AC Circuits (§10)',
        ex('B7', 'P9.26 · AC current divider', r'''
$i_s=0.2\cos 5000t\,\mathrm{A}$. Find $v_o(t)$ across the $240\,\Omega$.
```schematic
I1 0,0 -> 0,3 "$0.2\angle 0^\circ$"
wire 0,3 -> 3.5,3
R1 3.5,3 -> 3.5,1.5 "$240\,\Omega$" v="$v_o$" i="$\mathbf{I}_1$"
C1 3.5,1.5 -> 3.5,0 "$-j80\,\Omega$"
wire 3.5,3 -> 7,3
R2 7,3 -> 7,1.5 "$80\,\Omega$"
L1 7,1.5 -> 7,0 "$j240\,\Omega$"
wire 7,0 -> 0,0
ground 0,0
```
1. **§10 Phasors:** already $+\cos$: $\mathbf{I}_s=0.2\angle 0^\circ$.
2. **§10 Impedances:** given. Branch 1: $Z_1=240-j80$. Branch 2: $Z_2=80+j240$.
3. **§10 Solve like DC:** current divider, the **other** branch on top (§9):
$$\mathbf{I}_1=0.2\cdot\frac{80+j240}{(240-j80)+(80+j240)}=0.2\cdot\frac{80+j240}{320+j160}$$
   Divide: $\frac{80+j240}{320+j160}=0.5+j0.5$. So $\mathbf{I}_1=0.1+j0.1=0.1414\angle 45^\circ\,\mathrm{A}$.
   Ohm: $\mathbf{V}_o=240\,\mathbf{I}_1=24+j24=33.94\angle 45^\circ\,\mathrm{V}$.
4. **§10 Back to time:** $\boxed{v_o=33.94\cos(5000t+45^\circ)\,\mathrm{V}}$
'''),
        ex('B8', 'P9.85 · Source voltage behind a line', r'''
The load ($22\,\Omega\parallel j22\,\Omega$) must see $\mathbf{V}_L=440\angle 0^\circ\,\mathrm{V}$. Find $\mathbf{V}_s$. Then add $-j22\,\Omega$ across the load and redo it.
```schematic
V1 0,3 -> 0,0 "$\mathbf{V}_s$"
R1 0,3 -> 3,3 "$0.2\,\Omega$"
L1 3,3 -> 6,3 "$j1.6\,\Omega$"
R2 6,3 -> 6,0 "$22\,\Omega$" v="$\mathbf{V}_L$"
wire 6,3 -> 9.5,3
L2 9.5,3 -> 9.5,0 "$j22\,\Omega$"
wire 9.5,0 -> 0,0
ground 0,0
```
1. **§10 Phasors:** $\mathbf{V}_L=440\angle 0^\circ$ is the one we know, so start at the load and work back.
2. **§10 Impedances:** given ($Z$'s already in ohms).
3. **§10 Solve like DC:** load currents by Ohm: $\frac{440}{22}=20$, $\;\frac{440}{j22}=-j20$. KCL: $\mathbf{I}=20-j20\,\mathrm{A}$.
   Line drop: $(0.2+j1.6)(20-j20)=4-j4+j32+32=36+j28\,\mathrm{V}$.
   KVL: $\mathbf{V}_s=440+36+j28=476+j28$.
4. **§10 Back to polar:** $\mathbf{V}_s=476.8\angle 3.37^\circ\,\mathrm{V}$.
5. **With the $C$:** $\frac{440}{-j22}=+j20$ cancels the $-j20$, so $\mathbf{I}=20\,\mathrm{A}$. $\mathbf{V}_s=440+(0.2+j1.6)(20)=444+j32$.
- $\boxed{\mathbf{V}_s=476.8\angle 3.37^\circ\to 445.2\angle 4.12^\circ\,\mathrm{V}}$. Less current, smaller drop. That's why pf correction helps.
'''),
    ),
    sec('v4', 'Worked · AC Power (§12)',
        ex('B9', 'P10.17 · One load: P, Q, |S|, pf', r'''
$v=90\cos 2500t\,\mathrm{V}$ across $1350\,\Omega$ in parallel with $405\,\mathrm{mH}$. Find $P$, $Q$, $\lvert S\rvert$, pf.
```schematic
V1 0,2 -> 0,0 "$90\cos 2500t$"
wire 0,2 -> 3,2
R1 3,2 -> 3,0 "$1350\,\Omega$"
wire 3,2 -> 5.5,2
L1 5.5,2 -> 5.5,0 "$405\,\mathrm{mH}$"
wire 5.5,0 -> 0,0
ground 0,0
```
1. **§12 Step 1:** written $V_m\cos$, no "rms" → **peak**. Keep the ½.
2. **§12 Step 2 ($Z$ and its $V$ row):** both parts see the full $90\,\mathrm{V}$, so do each one alone.
   - $R$: only $P$. $\;P=\frac12\cdot\frac{90^2}{1350}=3\,\mathrm{W}$.
   - $L$: $X_L=2500(0.405)=1012.5\,\Omega$. $\;Q=\frac12\cdot\frac{90^2}{1012.5}=4\,\mathrm{VAR}$.
3. **§12 Step 3:** it's an $L$, so $Q$ is $+$ → **lagging**.
4. **§12 Step 4:** add: $S=3+j4\,\mathrm{VA}$. $\lvert S\rvert=\sqrt{3^2+4^2}=5\,\mathrm{VA}$.
5. **§12 Step 5:** $\text{pf}=\frac{P}{\lvert S\rvert}=\frac35$.
- $\boxed{P=3\,\mathrm{W},\ Q=4\,\mathrm{VAR},\ \lvert S\rvert=5\,\mathrm{VA},\ \text{pf}=0.6\text{ lag}}$
'''),
        ex('B10', 'P10.32(a) · Source voltage behind a feeder', r'''
A load takes $24+j7\,\mathrm{kVA}$ at $125\angle 0^\circ\,\mathrm{V}$ rms through a line of $6+j48\,\mathrm{m\Omega}$. Find $\lvert\mathbf{V}_s\rvert$.
```schematic
V1 0,2 -> 0,0 "$\mathbf{V}_s$"
R1 0,2 -> 3.5,2 "$6+j48\,\mathrm{m\Omega}$" i="$\mathbf{I}$"
X1 3.5,2 -> 3.5,0 "$24+j7\,\mathrm{kVA}$" v="$125\angle 0^\circ$"
wire 3.5,0 -> 0,0
ground 0,0
```
1. **§12 Step 1:** says rms → no ½.
2. **§12 Steps 2–4:** $S$ is handed to you: $S=24\,000+j7000$ ($Q>0$, lagging). Only one load, nothing to add.
3. **§12 Step 5 (line current):** $\mathbf{I}=\left(\frac{S}{\mathbf{V}}\right)^*=\left(\frac{24\,000+j7000}{125}\right)^*=192-j56\,\mathrm{A}$. Conjugate flips the $j$.
4. **§12 Step 5 (source voltage):** drop on the line: $(0.006+j0.048)(192-j56)=3.84+j8.88\,\mathrm{V}$.
   $\mathbf{V}_s=\mathbf{V}_L+Z_{\text{line}}\mathbf{I}=125+3.84+j8.88=128.84+j8.88$.
- $\boxed{\lvert\mathbf{V}_s\rvert=129.1\,\mathrm{V}\text{ rms}}$
- Trap: don't add sizes ($125+\lvert\text{drop}\rvert$). Add the phasors, then take the size.
'''),
        ex('B11', 'P10.32 variation · pf to 1, then source voltage again', r'''
Same feeder, $60\,\mathrm{Hz}$. Put a $C$ across the load to make pf $=1$. Find $C$ and the new $\lvert\mathbf{V}_s\rvert$.
1. **§12 Step 1:** rms, so use the PF correction row as written.
2. **PF correction row:** pf $=1$ means cancel **all** of $Q$: $Q_C=7000\,\mathrm{VAR}$.
$$C=\frac{Q_C}{\omega V_{\text{rms}}^2}=\frac{7000}{2\pi(60)(125^2)}=1188\,\mu\mathrm{F}$$
3. **§12 Step 4:** load + $C$: $S=24\,000+j7000-j7000=24\,000+j0$.
4. **§12 Step 5 (line current):** $\mathbf{I}=\left(\frac{24\,000}{125}\right)^*=192\,\mathrm{A}$ (was $\lvert\mathbf{I}\rvert=200$).
5. **§12 Step 5 (source voltage):** $\mathbf{V}_s=125+(0.006+j0.048)(192)=126.15+j9.22$.
- $\boxed{C=1188\,\mu\mathrm{F},\ \ \lvert\mathbf{V}_s\rvert=126.5\,\mathrm{V}\text{ rms}}$ (down from $129.1$). $P$ didn't change.
'''),
        ex('B12', 'P10.45 · Max power, dependent source (rms)', r'''
Find the $Z_L$ that takes the most average power, and that power.
```schematic
V1 0,3 -> 0,0 "$250\angle 0^\circ\,\mathrm{V\ rms}$"
R1 0,3 -> 2,3 "$5\,\Omega$"
C1 2,3 -> 4,3 "$-j10\,\Omega$"
G1 4,0 -> 4,3 "$\mathbf{V}_\sigma / 5$"
R2 4,3 -> 7,3 "$10\,\Omega$"
L1 7,0 -> 7,3 "$j5\,\Omega$" v="$\mathbf{V}_\sigma$"
wire 7,3 -> 10,3
X1 10,3 -> 10,0 "$Z_L$" flip
wire 10,0 -> 0,0
label 4,3 "$1$" above
label 7,3 "$2$" above
ground 0,0
```
1. **§12 Step 1:** says rms → Max power row with $4R_{Th}$.
2. **Thévenin case B (§4, §10):** a dependent source is in there, so open, then short. Never turn it off.
3. **Open ($Z_L$ out):** $\mathbf{V}_\sigma$ has $+$ at the bottom, so $\mathbf{V}_\sigma=-\mathbf{V}_2$.
   Node 2: $\frac{\mathbf{V}_1-\mathbf{V}_2}{10}=\frac{\mathbf{V}_2}{j5}\Rightarrow\mathbf{V}_1=(1-j2)\mathbf{V}_2$.
   Node 1: $\frac{250-\mathbf{V}_1}{5-j10}-\frac{\mathbf{V}_2}{5}=\frac{\mathbf{V}_2}{j5}\Rightarrow 250-\mathbf{V}_1=(-1-j3)\mathbf{V}_2\Rightarrow 250=-j5\mathbf{V}_2$.
   So $\mathbf{V}_{Th}=\mathbf{V}_2=j50\,\mathrm{V}$.
4. **Short:** $\mathbf{V}_2=0$, so $\mathbf{V}_\sigma=0$ and the dependent source is $0$. $\mathbf{I}_{sc}=\frac{250}{5-j10+10}=11.54+j7.69\,\mathrm{A}$.
5. **$Z_{Th}$:** $\frac{j50}{11.54+j7.69}=2+j3\,\Omega$. **Load:** $Z_L=Z_{Th}^*=2-j3\,\Omega$ (the $j$ parts cancel).
6. **Power:** rms, so $4R$, not $8R$: $P_{\max}=\frac{\lvert j50\rvert^2}{4(2)}$.
- $\boxed{Z_L=2-j3\,\Omega,\ \ P_{\max}=312.5\,\mathrm{W}}$
'''),
    ),
]



# Left off the printed page to make it fit (kept above, still verified):
# B5 is the same type as sheet example 7d, B8 is a 9.12 phasor-diagram problem, B11 isn't the book's wording.
OFF_PAGE = {'B5', 'B8', 'B11'}
SIDE4_SECTIONS = [dict(x, items=[it for it in x['items'] if it.get('tag') not in OFF_PAGE]) for x in SIDE4_SECTIONS]

if __name__ == '__main__':
    import re

    from open_lecture import schematic as _schematic

    tags, n_sch = set(), 0
    for s in SIDE4_SECTIONS:
        for it in s['items']:
            assert it['kind'] == 'ex', it
            assert it['tag'] not in tags, it['tag']
            tags.add(it['tag'])
            md = it['md']
            assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', md), f'control char in {it["tag"]}'
            assert md.count('$') % 2 == 0, f'unpaired $ in {it["tag"]}'
            assert r'\boxed' in md, f'no boxed answer in {it["tag"]}'
            for src in re.findall(r'```schematic\n(.*?)```', md, re.S):
                topo = _schematic.topology(src)
                assert not topo['errors'], f'schematic errors in {it["tag"]}: {topo["errors"]}\n{src}'
                n_sch += 1
    print(f'OK: {len(SIDE4_SECTIONS)} sections, {len(tags)} examples, {n_sch} schematics, all checks pass')
