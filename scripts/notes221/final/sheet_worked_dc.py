r"""Page 3 of the ELEC 221 final formula sheet: fully worked TEXTBOOK examples for the DC basics.

Each example follows the recipes on page 1 (§2 Δ–Y, §3 Nodal & Mesh Traps, §4 Thévenin & Norton) and cites them.
Every number printed below is checked by the asserts at the top. Circuits are copied from complete.py
(already verified there).

Run standalone (from repo root):
    .venv/Scripts/python.exe scripts/notes221/final/sheet_worked_dc.py
"""
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'notes221'))

from lib221 import near  # noqa: E402
from sheet_content import ex, sec  # noqa: E402


def par(*rs):
    return 1 / sum(1 / F(r) for r in rs)


def solve(A, b):
    """Exact Gaussian elimination with Fractions."""
    n = len(A)
    M = [[F(x) for x in row] + [F(b[i])] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                k = M[r][c] / M[c][c]
                M[r] = [x - k * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


# ==============================================================================
# CHECKS (every number printed on the page)
# ==============================================================================

# A1: P3.58 Δ→Y
ra, rb, rc = F(28 * 20, 58), F(20 * 10, 58), F(28 * 10, 58)
near(ra, 9.655); near(rb, 3.448); near(rc, 4.828)
near(rb + 5, 8.448); near(rc + 105, 109.83)
near(par(rb + 5, rc + 105), 7.845)
rin = ra + par(rb + 5, rc + 105); assert rin == F(35, 2)
near(2 * rin, 35.0)

# A2: P4.62 source transformations (kΩ, mA)
near(2.5 * 8, 20.0); near(8 + 24, 32.0)
near(12 * 5, 60.0); near(15 + 5, 20.0); near(40 + 60, 100.0)
near(F(20, 32), 0.625); near(F(100, 20), 5.0)
near(5 - F(5, 8), 4.375)
assert par(32, 80, 20) == F(32, 3)
vb62 = F(35, 8) * F(32, 3); near(vb62, 46.67)
i62 = (vb62 + 20) / 32; near(i62, 2.083)
assert -24 * i62 == -50

# A3: P4.27 supernode
Va, Vb, Vc = 15, 8, 10
near(4 * Va - 3 * Vb, 36)
near(F(4.8) - F(Va, F(7.5)) - F(Va - Vb, F(2.5)), 0)
near(Vc - Vb, F(Va, F(7.5)))
near(F(Vb - Va, F(2.5)) + F(Vb, 10) + F(Vc, F(2.5)) + (Vc - 12), 0)
near(-4 * Va + 5 * Vb + 14 * Vc, 120)
near(F(1.1) * Vb + F(1.2), Vc); near(9 + F(0.75) * Vb, Va)
near(F(17.4) * 8, F(139.2))

# A4: AP 4.12 supermesh
Ia, Ib, Ic = solve([[1, -1, 0], [2, 4, -4], [-2, -2, 5]], [2, 10, 6])
assert (Ia, Ib, Ic) == (7, 5, 6)
near(6 * Ib - 4 * Ic, 6); near(-4 * Ib + 5 * Ic, 10)
near(Ic ** 2 * 1, 36)

# A5: P4.47 dependent source on the shared branch (kΩ, mA)
I1 = F(8)
I2 = solve([[F(1.8) + F(0.2) + F(4.7) + F(3.3)]], [(F(0.2) + F(3.3)) * I1])[0]
near(I2, 2.8); near(F(3.5) * 8, 28)
idl = I2 - I1; near(idl, -5.2)
vs = F(0.98) * 8 + F(3.3) * F(5.2); near(F(0.98) * 8, 7.84); near(F(3.3) * F(5.2), 17.16); near(vs, 25)
near(vs * 8, 200)

# A6: AP 4.20 Case B (nodal, open then short)
near(4 * 60, 240); near(60 + 20, 80)
voc20 = F(240, 8); near(voc20, 30)          # 240 - 5v = v + 2v -> 8v = 240
near((240 - 5 * voc20) / 80 - voc20 / 80 - voc20 / 40, 0)
near(160 * voc20 / 40, 4 * voc20)
near(F(240, 80), 3); near(30 / F(3), 10)

# A7: AP 4.19 Norton (kΩ, mA meshes, I3 = 0.2 I1)
I1s, I2s = solve([[4, -2], [-F(2.4), 4]], [280, 0])
near(I1s, 100); near(I2s, 60)
I1o, I2o = solve([[4, -2], [-F(2.4), F(9.6)]], [280, 0])
near(I1o, 80); near(I2o, 20)
near(4 - F(0.5), F(3.5)); near(I2o * F(5.6), 112)
near(F(112) / F(60), 1.867, rel=1e-3)

# A8: P4.80 Case C (1 A test source)
# V_x = 10 iΔ, V_m = V_a - 12 iΔ; KCL m: 5 V_a = 80 iΔ ; KCL a: 1 = V_a/8
Va80 = F(8); idl80 = Va80 / 16; near(idl80, 0.5)
Vx80 = 10 * idl80; Vm80 = Va80 - 12 * idl80; near(Vx80, 5); near(Vm80, 2)
near(-idl80 + (Vm80 - Vx80) / 10 + Vm80 / F(2.5), 0)
near((Va80 - Vx80) / 6 + idl80, 1)

# A9: P4.91 max power (three CW meshes; iβ = I1 - I3)
o1, o2, o3 = solve([[50, -40, -6], [-60, 50, 12], [-6, -8, 18]], [-480, 0, 0])
near(o1, -99.6); near(o2, -100.8); near(o3, -78)
near(o1 - o2, 1.2); voc91 = 40 * (o1 - o2); near(voc91, 48)
s1, s2, s3 = solve([[10, 0, -6], [-20, 10, 12], [-6, -8, 18]], [-480, 0, 0])
near(s1, -92); near(s2, -96); isc91 = s1 - s2; near(isc91, 4)
rth91 = voc91 / isc91; near(rth91, 12); near(voc91 ** 2 / (4 * rth91), 48)


# ==============================================================================
# CONTENT
# ==============================================================================

SIDE3_SECTIONS = [
    sec('w1', 'W1 · Simplify first: Δ–Y and source transformations',
        ex('A1', 'P3.58 · Δ → Y on a bridge', r'''
Find $v$ across the $2\,\mathrm{A}$ source.
```schematic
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
```
1. **Spot it (§2):** no two resistors are in series or parallel. The top $28, 20, 10\,\Omega$ make a triangle (Δ). Sum $=58\,\Omega$.
2. **Δ → Y (§2):** each arm = the 2 sides touching that corner over 58. Left $\frac{28\cdot20}{58}=9.655$, middle $\frac{20\cdot10}{58}=3.448$, right $\frac{28\cdot10}{58}=4.828\,\Omega$.
3. **Combine:** the middle and right arms now sit in series with the $5$ and the $105$: $3.448+5=8.448$ and $4.828+105=109.83$. Those two are in parallel: $7.845\,\Omega$.
4. **Total:** $R_{\text{in}}=9.655+7.845=17.5\,\Omega$, so $v=2(17.5)$.

$\boxed{v=35\,\mathrm{V}}$
'''),
        ex('A2', 'P4.62 · Source transformations', r'''
Use source transformations to find $v_o$. Work in $\mathrm{k\Omega}$ and $\mathrm{mA}$ so the powers of 10 cancel.
```schematic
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
```
1. **Left, I → V (§4 Norton row):** $2.5(8)=20\,\mathrm{V}$ in series with $8\,\mathrm{k}$. The arrow points down, so the $+$ is at the bottom. Add the $24\,\mathrm{k}$ in series: $32\,\mathrm{k}$.
2. **Right, I → V:** $12(5)=60\,\mathrm{V}$ ($+$ on top) in series with $5\,\mathrm{k}$. Stack the chain: $15+5=20\,\mathrm{k}$ and $40+60=100\,\mathrm{V}$, $+$ toward $b$.
3. **Both back to I sources:** left $\frac{20}{32}=0.625\,\mathrm{mA}$ down $\parallel 32\,\mathrm{k}$. Right $\frac{100}{20}=5\,\mathrm{mA}$ up $\parallel 20\,\mathrm{k}$.
4. **Everything is now in parallel at $b$:** net $5-0.625=4.375\,\mathrm{mA}$ up, $R=32\parallel80\parallel20=\frac{32}{3}\,\mathrm{k}$. So $V_b=4.375\cdot\frac{32}{3}=46.67\,\mathrm{V}$.
5. **Undo to get $v_o$:** $v_o$ was inside the $32\,\mathrm{k}$ branch, so go back to it. Current from $b$ down to the $-20\,\mathrm{V}$: $\frac{46.67+20}{32}=2.083\,\mathrm{mA}$, flowing $b\to a$. That's against the $v_o$ marks: $v_o=-24(2.083)$.

$\boxed{v_o=-50\,\mathrm{V}}$
'''),
    ),
    sec('w2', 'W2 · Nodal with a supernode',
        ex('A3', 'P4.27 · Dependent V source between two nodes', r'''
Find $v$. The source between $b$ and $c$ is $i_x$ volts (so $1\,\Omega\cdot i_x$).
```schematic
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
```
1. **Known node (§3):** the $12\,\mathrm{V}$ goes to ground, so the node right of the $1\,\Omega$ is $12\,\mathrm{V}$. No KCL there.
2. **Control (§3 dependent):** $i_x=\frac{V_a}{7.5}$.
3. **Supernode constraint (§3):** the $+$ is at $c$, so $V_c-V_b=i_x=\frac{V_a}{7.5}$. Being dependent doesn't change anything: still a supernode.
4. **KCL at $a$:** $4.8=\frac{V_a}{7.5}+\frac{V_a-V_b}{2.5}$, so $4V_a-3V_b=36$, or $V_a=9+0.75V_b$.
5. **One KCL around $\{b,c\}$:** $\frac{V_b-V_a}{2.5}+\frac{V_b}{10}+\frac{V_c}{2.5}+\frac{V_c-12}{1}=0$. Times 10: $-4V_a+5V_b+14V_c=120$.
6. **Solve:** step 3 gives $V_c=1.1V_b+1.2$. Plug both in: $17.4V_b=139.2$. Check: $V_a=15$, $V_c=10$, $i_x=2$, and $10-8=2$ ✓.

$\boxed{v=V_b=8\,\mathrm{V}}$
'''),
    ),
    sec('w3', 'W3 · Mesh: supermesh and dependent sources',
        ex('A4', 'AP 4.12 · Supermesh', r'''
Find the power in the $1\,\Omega$. Meshes all clockwise: $I_a$ bottom-left, $I_b$ top, $I_c$ bottom-right.
```schematic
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
```
1. **Supermesh constraint (§3):** the $2\,\mathrm{A}$ sits on the wall between $I_a$ and $I_b$. Its arrow points right: $I_a$ goes with it, $I_b$ against. So $I_a-I_b=2$.
2. **One KVL around the outside of $a$+$b$ (§3):** skip the $2\,\mathrm{A}$ wall. $-10+2I_b+2(I_b-I_c)+2(I_a-I_c)=0$.
3. **Mesh $c$:** $2(I_c-I_b)-6+1\cdot I_c+2(I_c-I_a)=0$.
4. **Solve:** put $I_a=I_b+2$ in both: $6I_b-4I_c=6$ and $-4I_b+5I_c=10$. So $I_b=5$, $I_c=6$, $I_a=7\,\mathrm{A}$.
5. **Power:** only $I_c$ goes through the $1\,\Omega$: $p=6^2(1)$.

$\boxed{p_{1\Omega}=36\,\mathrm{W}}$
'''),
        ex('A5', 'P4.47 · Dependent source watching a shared branch', r'''
Find $i_\Delta$ and the power the $8\,\mathrm{mA}$ source delivers. Use $\mathrm{k\Omega}$ and $\mathrm{mA}$ ($200\,\Omega=0.2\,\mathrm{k}$).
```schematic
I1 0,0 -> 0,3 "$8\,\mathrm{mA}$"
R1 0,3 -> 3.5,3 "$980\,\Omega$"
R2 3.5,3 -> 3.5,0 "$3.3\,\mathrm{k\Omega}$" i_rev="$i_\Delta$"
R3 3.5,3 -> 7.5,3 "$1.8\,\mathrm{k\Omega}$"
E1 7.5,3 -> 7.5,0 "$200i_\Delta$"
R4 7.5,0 -> 3.5,0 "$4.7\,\mathrm{k\Omega}$"
wire 3.5,0 -> 0,0
label 0,3 "$s$" above
ground 0,0
```
1. **Known mesh (§3):** the $8\,\mathrm{mA}$ is on the outside edge, so $I_1=8\,\mathrm{mA}$ (clockwise). Only $I_2$ is unknown.
2. **Control (§3 dependent):** $i_\Delta$ points **up** in the shared $3.3\,\mathrm{k}$. $I_2$ goes up there, $I_1$ goes down: $i_\Delta=I_2-I_1$ (not $I_1-I_2$!).
3. **KVL mesh 2:** $1.8I_2+0.2(I_2-I_1)+4.7I_2+3.3(I_2-I_1)=0$, so $10I_2=3.5(8)=28$ and $I_2=2.8\,\mathrm{mA}$.
4. **Answer (a):** $i_\Delta=2.8-8=-5.2\,\mathrm{mA}$.
5. **Source voltage:** walk from $s$ down to ground: $0.98(8)+3.3(5.2)=7.84+17.16=25\,\mathrm{V}$.
6. **Power:** the $8\,\mathrm{mA}$ leaves its $+$ end, so it delivers $25(8)$.

$\boxed{i_\Delta=-5.2\,\mathrm{mA},\ \ p_{8\mathrm{mA}}=200\,\mathrm{mW}\text{ delivered}}$
'''),
    ),
    sec('w4', 'W4 · Thévenin, Norton & max power',
        ex('A6', 'AP 4.20 · Case B: open, then short', r'''
Find the Thévenin equivalent at $a$–$b$. $i_\Delta$ is the current down the $40\,\Omega$.
```schematic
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
```
1. **Which case (§4):** one independent + one dependent source → **Case B**.
2. **Clean up (§4 Norton row):** $4\,\mathrm{A}\parallel60\,\Omega$ → $240\,\mathrm{V}$ in series with $60$. Plus the $20$: $240\,\mathrm{V}$ behind $80\,\Omega$.
3. **Open:** the $80\,\Omega$ and $40\,\Omega$ both sit across $a$–$b$, so their top is $V_a$. Control: $i_\Delta=\frac{V_a}{40}$, so the source is $160i_\Delta=4V_a$.
4. **KCL at $a$:** $\frac{240-4V_a-V_a}{80}=\frac{V_a}{80}+\frac{V_a}{40}$, so $240-5V_a=3V_a$ and $V_{oc}=30\,\mathrm{V}$.
5. **Short:** $V_a=0$, so $i_\Delta=0$ and the $160i_\Delta$ becomes a wire. The $80$ and $40$ are shorted out. All current goes into the short: $I_{sc}=\frac{240}{80}=3\,\mathrm{A}$.
6. **$R_{Th}=V_{oc}/I_{sc}$:** $\frac{30}{3}$. Don't turn the dependent source off to get $R_{Th}$.

$\boxed{V_{Th}=30\,\mathrm{V},\ R_{Th}=10\,\Omega}$
'''),
        ex('A7', 'AP 4.19 · Norton with a dependent source', r'''
Find the Norton equivalent at $a$–$b$. Use $\mathrm{k\Omega}$ and $\mathrm{mA}$; meshes clockwise: $I_1$ left, $I_2$ right, $I_3$ top.
```schematic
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
```
1. **Which case (§4):** independent + dependent → **Case B** ($I_{sc}$ and $V_{oc}$).
2. **Known mesh (§3):** the top source is on the outside edge: $I_3=0.2i_\Delta$, and $i_\Delta=I_1$. So $I_3=0.2I_1$.
3. **Mesh 1 (same both times):** $-280+2I_1+2(I_1-I_2)=0$.
4. **Short:** the $5.6\,\mathrm{k}$ is shorted out. Mesh 2: $2(I_2-I_1)+2(I_2-0.2I_1)=0$, so $I_2=0.6I_1$. Then $4I_1-1.2I_1=280$: $I_1=100$, $I_{sc}=I_2=60\,\mathrm{mA}$.
5. **Open:** mesh 2 gets the $+5.6I_2$ term: $9.6I_2=2.4I_1$, so $I_2=0.25I_1$. Then $3.5I_1=280$: $I_1=80$, $I_2=20\,\mathrm{mA}$, $V_{oc}=20(5.6)=112\,\mathrm{V}$.
6. **$R_N=V_{oc}/I_{sc}$:** $\frac{112}{60\,\mathrm{mA}}=1.867\,\mathrm{k\Omega}$.

$\boxed{I_N=60\,\mathrm{mA}\text{ (arrow up into }a),\ R_N=1.867\,\mathrm{k\Omega}}$
'''),
        ex('A8', 'P4.80 · Case C: 1 A test source', r'''
Find the Thévenin equivalent at $a$–$b$. $i_\Delta$ is the current in the $12\,\Omega$.
```schematic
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
```
1. **Which case (§4):** only a dependent source → **Case C**. Nothing drives it, so $V_{Th}=0$.
2. **Test source:** push $1\,\mathrm{A}$ into $a$. Unknowns: $V_a$ and $i_\Delta$.
3. **Write nodes with them:** $V_x=10i_\Delta$. The $12\,\Omega$ goes $a\to m$: $V_m=V_a-12i_\Delta$.
4. **KCL at $m$:** $-i_\Delta+\frac{V_m-V_x}{10}+\frac{V_m}{2.5}=0$. Times 10 and plug in: $5V_a=80i_\Delta$, so $i_\Delta=\frac{V_a}{16}$.
5. **KCL at $a$ (the $1\,\mathrm{A}$ comes in):** $1=\frac{V_a-V_x}{6}+i_\Delta=\frac{V_a}{16}+\frac{V_a}{16}=\frac{V_a}{8}$, so $V_a=8\,\mathrm{V}$.
6. **$R_{Th}=V_a/1\,\mathrm{A}$.** Check: $i_\Delta=0.5$, $V_m=2$, $V_x=5$, KCL at $m$: $-0.5-0.3+0.8=0$ ✓.

$\boxed{V_{Th}=0,\ R_{Th}=8\,\Omega}$
'''),
        ex('A9', 'P4.91 · Max power with a dependent source', r'''
Find $R_L$ for max power and $p_{\max}$. The $480\,\mathrm{V}$ and the $20i_\beta$ both have $+$ at the **bottom**. Meshes clockwise: $I_1$ left, $I_2$ right, $I_3$ top.
```schematic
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
```
1. **Pull out $R_L$ (§4):** independent + dependent → **Case B**. Control: $i_\beta=I_1-I_3$ (the $6\,\Omega$ is shared by meshes 1 and 3).
2. **Open, 3 KVLs:** $50I_1-40I_2-6I_3=-480$, $\;-60I_1+50I_2+12I_3=0$, $\;-6I_1-8I_2+18I_3=0$. The $+480$ is because clockwise goes up through the source from $+$ to $-$.
3. **Solve:** $I_1=-99.6$, $I_2=-100.8\,\mathrm{A}$. Down the $40\,\Omega$: $I_1-I_2=1.2\,\mathrm{A}$, so $V_{oc}=40(1.2)=48\,\mathrm{V}$.
4. **Short $p$ to ground:** the $40\,\Omega$ is shorted (§4 walk rule: $R$ across a wire), so drop its terms: $10I_1-6I_3=-480$, $\;-20I_1+10I_2+12I_3=0$, mesh 3 same.
5. **Solve:** $I_1=-92$, $I_2=-96\,\mathrm{A}$. The short carries $I_{sc}=I_1-I_2=4\,\mathrm{A}$.
6. **§4 Max power:** $R_{Th}=\frac{48}{4}=12\,\Omega=R_L$, and $p_{\max}=\frac{V_{Th}^2}{4R_{Th}}=\frac{48^2}{4(12)}$.

$\boxed{R_L=12\,\Omega,\ p_{\max}=48\,\mathrm{W}}$
'''),
    ),
]


# ==============================================================================
# STANDALONE CHECK: schematics, $ pairing, control chars, unique ids/tags
# ==============================================================================

if __name__ == '__main__':
    from open_lecture.schematic import topology

    ids, tags = set(), set()
    n = 0
    for s in SIDE3_SECTIONS:
        assert s['id'] not in ids, s['id']; ids.add(s['id'])
        for it in s['items']:
            assert it['kind'] == 'ex', it
            assert it['tag'] not in tags, it['tag']; tags.add(it['tag'])
            for label, text in (('title', it['title']), ('md', it['md'])):
                assert text.replace('\\$', '').count('$') % 2 == 0, f"odd $ in {it['tag']} {label}"
                assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f"control char in {it['tag']} {label}"
            blocks = re.findall(r'```schematic\n(.*?)\n```', it['md'], re.S)
            assert len(blocks) == 1, it['tag']
            topo = topology(blocks[0])
            assert not topo['errors'], f"{it['tag']}: {topo['errors']}"
            assert r'\boxed' in it['md'], it['tag']
            n += 1
    print(f'OK: {len(SIDE3_SECTIONS)} sections, {n} examples, all numbers and schematics verified.')
