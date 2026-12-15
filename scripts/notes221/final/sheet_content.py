r"""Content of the ELEC 221 final formula sheet.

Page 1 = DC through second-order RLC (§2–§7). Page 2 = AC (§8–§12).
Each section is a recipe, then its own worked example(s) right under it (no separate example page).
Rules-only sections (Δ–Y, node/mesh traps, L & C basics, sinusoids, impedance) get no example.

Written student-to-student: short lines, plain words, numbered steps with bold lead words, cases as bullets.
Imported by build_sheet.py, which verifies every number and writes circuitsSheetData.ts.
"""


def row(k, f, n='', core=True):
    return {'kind': 'row', 'k': k, 'f': list(f), 'n': n, 'refs': [], 'core': core}


def md_block(md, core=True):
    return {'kind': 'md', 'md': md.strip(), 'core': core}


def ex(tag, title, body, core=True):
    return {'kind': 'ex', 'tag': tag, 'title': title, 'md': body.strip(), 'core': core}


def sec(sid, title, *items):
    return {'id': sid, 'title': title, 'core': True, 'items': list(items)}


# ==============================================================================
# PAGE 1: DC -> SECOND-ORDER RLC
# ==============================================================================

SIDE1_SECTIONS = [
    sec('s2', '2 · Δ ↔ Y',
        row('Δ → Y', [r'R_1=\frac{R_bR_c}{R_a+R_b+R_c}'], 'Top = the 2 Δ sides touching that corner.'),
        row('Y → Δ', [r'R_a=\frac{R_1R_2+R_2R_3+R_3R_1}{R_1}'], 'Bottom = the Y arm across from $R_a$.'),
        md_block(r'''
```schematic
R1 0,2 -> 2,2 "$R_1$"
R2 2,2 -> 4,3 "$R_2$"
R3 2,2 -> 4,1 "$R_3$"
label 0,2 "$a$" left
label 4,3 "$b$" right
label 4,1 "$c$" right
Ra 7,3 -> 7,1 "$R_a$"
Rb 5,2 -> 7,1 "$R_b$"
Rc 5,2 -> 7,3 "$R_c$"
label 5,2 "$a$" left
label 7,3 "$b$" right
label 7,1 "$c$" right
```
'''),
    ),
    sec('s3', '3 · Nodal & Mesh Traps',
        md_block(r'''
**Nodal**
- **V source to ground:** that node's voltage is known. No KCL there.
- **V source between two nodes (supernode):** write $V_+-V_-=V_s$, plus **one** KCL around both nodes together.
- **R in series with an I source:** it drops out of KCL. The current is $I_s$ no matter what $R$ is.

**Mesh**
- **I source on the outside edge:** that mesh current is known.
- **I source shared by two meshes (supermesh):** write $I_{\text{with}}-I_{\text{against}}=I_s$, plus **one** KVL around the outside of both.

**Dependent source:** write its control ($i_x$ or $v_x$) using your unknowns, then solve like normal.

**Superposition:** one source at a time. V off = wire, I off = open, dependent sources **stay on**. Add the answers.
'''),
    ),
    sec('s4', '4 · Thévenin & Norton',
        md_block(r'''
Pull out the load (or the $L$/$C$). Mark its ends $a$ and $b$. Then check which sources are left:

**A. Only independent sources**
1. **$V_{Th}$:** voltage across the open $a$–$b$.
2. **Sources off:** V → wire, I → open.
3. **$R_{Th}$:** walk from $a$ to $b$ and combine (see below).

**B. Independent + dependent**
1. **$V_{oc}$:** solve with $a$–$b$ open. $V_{Th}=V_{oc}$.
2. **$I_{sc}$:** put a wire across $a$–$b$. Find the current in it, from $a$ to $b$.
3. **$R_{Th}=V_{oc}/I_{sc}$.** Never turn the dependent source off.

**C. Only dependent**
1. Nothing drives the circuit, so $V_{Th}=0$.
2. Push $1\,\mathrm{A}$ into $a$. Solve for the voltage $V_a$.
3. $R_{Th}=V_a/1\,\mathrm{A}$.

**Walking from $a$ to $b$ (sources off)**
- Throw away an $R$ in series with a dead I source (gap), across a wire, or with one end hanging.
- A dead V source joins its two nodes. That's often the top rail and ground.
- If neither $a$ nor $b$ is ground: $R$ from $a$ down to ground, plus $R$ from ground up to $b$.
'''),
        row('Norton', [r'I_N=\frac{V_{Th}}{R_{Th}}'], 'Same $R$. $V$ in series with $R$ ⇄ $V/R$ in parallel with $R$ (arrow points to $+$).'),
        row('Max power', [r'R_L=R_{Th}', r'p_{\max}=\frac{V_{Th}^2}{4R_{Th}}'], 'Efficiency: divide by the power of the **original** source, not the Thévenin one.'),
        ex('4a', 'Case B: open, then short', r'''
```schematic
V1 0,2 -> 0,0 "$12\,\mathrm{V}$"
R1 0,2 -> 3,2 "$6\,\Omega$" i="$i_x$"
R2 3,2 -> 3,0 "$6\,\Omega$"
wire 3,2 -> 5,2
G1 5,0 -> 5,2 "$2i_x$"
wire 5,2 -> 7,2
wire 0,0 -> 7,0
terminal 7,2 "$a$" right
terminal 7,0 "$b$" right
```
1. **Open:** $i_x=\frac{12-V_a}{6}$. KCL at $a$: $i_x+2i_x-\frac{V_a}{6}=0\Rightarrow V_{oc}=9\,\mathrm{V}$.
2. **Short:** $V_a=0$, so $i_x=2\,\mathrm{A}$. The right $6\,\Omega$ has $0\,\mathrm{V}$, so $I_{sc}=i_x+2i_x=6\,\mathrm{A}$.
3. $\boxed{V_{Th}=9\,\mathrm{V},\ R_{Th}=9/6=1.5\,\Omega}$. Norton: $I_N=6\,\mathrm{A}$.
'''),
        ex('4b', 'Case C: 1 A test source', r'''
```schematic
R1 0,2 -> 0,0 "$6\,\Omega$" i="$i_x$"
wire 0,2 -> 2.5,2
G1 2.5,0 -> 2.5,2 "$0.5i_x$"
R2 2.5,2 -> 5.5,2 "$2\,\Omega$"
wire 0,0 -> 5.5,0
terminal 5.5,2 "$a$" right
terminal 5.5,0 "$b$" right
```
1. $V_{Th}=0$. Push $1\,\mathrm{A}$ into $a$. It flows through the $2\,\Omega$ into the middle node.
2. KCL there: $1+0.5i_x=i_x\Rightarrow i_x=2\,\mathrm{A}$, so the middle node is $6(2)=12\,\mathrm{V}$.
3. $V_a=12+2(1)=14\,\mathrm{V}$. $\;\boxed{R_{Th}=14\,\Omega}$ (not $6+2$!).
'''),
    ),
    sec('s5', '5 · Inductors & Capacitors',
        md_block(r'''
| | Inductor $L$ | Capacitor $C$ |
|---|---|---|
| Law | $v=L\frac{di}{dt}$ | $i=C\frac{dv}{dt}$ |
| Can't jump | $i_L(0^+)=i_L(0^-)$ | $v_C(0^+)=v_C(0^-)$ |
| DC steady state | wire | open |
| Energy | $\frac{1}{2}Li^2$ | $\frac{1}{2}Cv^2$ |
| Series | add | like $R$ in parallel |
| Parallel | like $R$ in parallel | add |

**Sign rule:** the laws above need the current arrow going **into** the $+$ side. If it comes out of the $+$ side, add a minus: $i=-C\frac{dv}{dt}$.
'''),
    ),
    sec('s6', '6 · First-Order RL / RC',
        md_block(r'''
Track $x=i_L$ (RL) or $x=v_C$ (RC). Those can't jump.

1. **Before ($0^-$):** steady state before the switch. $L$ = wire, $C$ = open. Find $x(0^-)$. Then $x(0^+)=x(0^-)$.
2. **Final ($x_f$):** steady state after the switch. No source left: $x_f=0$.
3. **Time constant:** $R_{Th}$ seen by the $L$ or $C$ (§4, sources off).

$$
\tau=\frac{L}{R_{Th}}\ \text{(RL)}\qquad \tau=R_{Th}C\ \text{(RC)}
$$

4. **Write it:**

$$
x(t)=x_f+\big[x(t_0)-x_f\big]e^{-(t-t_0)/\tau}
$$

5. **Other variable** (it **can** jump at $0^+$): $v_R=Ri_L$, $v_L=L\frac{di_L}{dt}$, $i_C=C\frac{dv_C}{dt}$, or KVL/KCL.

**Two switch times:** solve the 1st interval, plug in $t_1$ to get $x(t_1)$. That's the new start. Redo $x_f$ and $\tau$ for the new circuit and use $t_0=t_1$.

**Extras:** time to reach $x$: $t=t_0+\tau\ln\frac{x(t_0)-x_f}{x-x_f}$. After $5\tau$ it's done. Energy gone (no source): $1-e^{-2t/\tau}$.
'''),
        ex('6a', 'RC, two switch times (MT2 Q2)', r'''
```schematic
V1 0,0 -> 0,2 "$20\,\mathrm{V}$"
R1 0,2 -> 2.2,2 "$500\,\Omega$"
S1 2.2,2 -> 4.8,2 "$t=0$" action=close
C1 4.8,2 -> 4.8,0 "$8\,\mu\mathrm{F}$" v="$v_o$"
S2 4.8,2 -> 7.8,2 "$2.5\,\mathrm{ms}$" action=close
R2 7.8,2 -> 7.8,0 "$2\,\mathrm{k\Omega}$"
wire 7.8,2 -> 9.8,2
I1 9.8,0 -> 9.8,2 "$25\,\mathrm{mA}$"
wire 9.8,0 -> 0,0
```
- **Watch out:** the $20\,\mathrm{V}$ has $+$ at the **bottom**, so it pulls $v_o$ toward $-20\,\mathrm{V}$.
- **$0$ to $2.5\,\mathrm{ms}$:** $v(0)=0$, $v_f=-20$, $\tau=500(8\mu)=4\,\mathrm{ms}$. So $v_o=-20+20e^{-250t}$. At $2.5\,\mathrm{ms}$: $-9.294\,\mathrm{V}$.
- **After $2.5\,\mathrm{ms}$:** $R_{Th}=500\parallel 2\mathrm{k}=400\,\Omega$, $\tau=3.2\,\mathrm{ms}$. KCL at the top: $0.025-\frac{v+20}{500}-\frac{v}{2000}=0\Rightarrow v_f=-6\,\mathrm{V}$.
- $\boxed{v_o=-6-3.294\,e^{-312.5(t-0.0025)}\,\mathrm{V}}$
'''),
    ),
    sec('s7', '7 · Second-Order RLC',
        md_block(r'''
**After switch:** Thévenin first if not series/parallel (§4, example 7c).

#### 1. BEFORE (0⁻)
Pre-switch steady state: find $i_L(0^-)$ through $L$ and $v_C(0^-)$ across $C$ (e.g. $v_C=V_s\frac{R_2}{R_1+R_2}$, $i_L=\frac{V_s}{R_{\text{eq}}}$ or $I_s$).

#### 2. SHAPE (DAMPING)
$\omega_0=\frac{1}{\sqrt{LC}}$ · **Parallel:** $\alpha=\frac{1}{2RC}$ · **Series:** $\alpha=\frac{R}{2L}$

**Over** $\alpha>\omega_0$ · **Under** $\alpha<\omega_0$ · **Crit** $\alpha=\omega_0$

#### 3. CHOOSE $x(t)$ & FINAL $x_f=x(\infty)$
| | Parallel ($v$ across all) | Series ($i$ through all) |
|---|---|---|
| **No source** | $x=v,\;x_f=0$ | $x=i,\;x_f=0$ |
| **With source** | $x=i_L,\;x_f=I_s$ | $x=v_C,\;x_f=V_s$ |

$x_f$ = post-switch steady state (parallel: $L$ takes $I_s=\frac{V_s}{R}$; series: $C$ holds $V_s=I_sR$; Thévenin'd: $V_{Th}$ or $I_N=\frac{V_{Th}}{R_{Th}}$).

#### 4. START: INITIAL VALUE & SLOPE
**A. Value:** $x(0^+)=x(0^-)$ (from Step 1). **B. Slope $x'(0^+)$:**

| Circuit | If $x=$ | Slope $x'(0^+)$ |
|---|---|---|
| Parallel | $i_L$ | $\frac{v_C(0^+)}{L}$ |
| Parallel | $v$ | $\frac{i_C(0^+)}{C}$ |
| Series | $v_C$ | $\frac{i(0^+)}{C}$ |
| Series | $i$ | $\frac{v_L(0^+)}{L}$ |

Missing $v_C, i_C,$ or $v_L$? Find with KVL/KCL (check $\pm$ arrows, §5). **Goal: get both $x(0^+)$ & $x'(0^+)$.**

#### 5. GENERAL SOLUTION
$s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$, $\quad\omega_d=\sqrt{\omega_0^2-\alpha^2}$
- **Over:** $x=x_f+A_1e^{s_1t}+A_2e^{s_2t}$
- **Under:** $x=x_f+e^{-\alpha t}(B_1\cos\omega_dt+B_2\sin\omega_dt)$
- **Crit:** $x=x_f+(D_1t+D_2)e^{-\alpha t}$

#### 6. CONSTANTS (plug x(0⁺), x'(0⁺))
- **Over:** $A_1+A_2=x(0^+)-x_f$, $\;s_1A_1+s_2A_2=x'(0^+)$
- **Under:** $B_1=x(0^+)-x_f$, $\;B_2=\frac{x'(0^+)+\alpha B_1}{\omega_d}$
- **Crit:** $D_2=x(0^+)-x_f$, $\;D_1=x'(0^+)+\alpha D_2$

#### 7. OTHER VARIABLE?
Derive from $x(t)$: $\;v_L=L\frac{di_L}{dt}$, $\;i_C=C\frac{dv_C}{dt}$, $\;v_R=Ri$.

#### EXTRAS
- **Given roots:** $\alpha=-\frac{s_1+s_2}{2}$, $\;\omega_0^2=s_1s_2$.
- **Peak (under):** $x'(t)=0\to\tan(\omega_dt)=\dots$ (**RAD**).
- **Crit $R$:** par $\tfrac{1}{2}\sqrt{L/C}$, ser $2\sqrt{L/C}$ ($\uparrow R$: par↓, ser↑).
'''),
        ex('7a', 'Parallel + source, under (MT2 Q3)', r'''
```schematic
V1 0,2 -> 0,0 "$100\,\mathrm{V}$"
R1 0,2 -> 2.5,2 "$1\,\mathrm{k\Omega}$"
R2 2.5,2 -> 2.5,0 "$3\,\mathrm{k\Omega}$"
S1 2.5,2 -> 5,2 "L" state=closed action=open
C1 5,2 -> 5,0 "$40\,\mu\mathrm{F}$" v="$v_C$"
S2 5,2 -> 7.5,2 "R" action=close
L1 7.5,2 -> 7.5,0 "$250\,\mathrm{mH}$" i="$i_L$"
wire 7.5,2 -> 10.5,2
R3 10.5,2 -> 10.5,0 "$125\,\Omega$"
wire 10.5,2 -> 13,2
I1 13,0 -> 13,2 "$100\,\mathrm{mA}$"
wire 13,0 -> 0,0
```
1. **Before:** $v_C(0^-)=100\cdot\frac{3}{4}=75\,\mathrm{V}$, $\;i_L(0^-)=0.1\,\mathrm{A}$.
2. **Shape:** $\omega_0^2=\frac{1}{(0.25)(40\mu)}=10^5$, $\;\alpha=\frac{1}{2(125)(40\mu)}=100$ → **Under**.
3. **$x$:** parallel + source, so $x=i_L$, $x_f=0.1\,\mathrm{A}$.
4. **Start:** $i_L(0^+)=0.1$, slope $\frac{v_C(0^+)}{L}=\frac{75}{0.25}=300\,\mathrm{A/s}$.
5. **Constants:** $\omega_d=300$. $B_1=0.1-0.1=0$, $B_2=\frac{300+0}{300}=1$.
- $\boxed{i_L=0.1+e^{-100t}\sin 300t\,\mathrm{A}}$
'''),
        ex('7b', 'Parallel, no source, over', r'''
```schematic
R1 0,2 -> 0,0 "$400\,\Omega$"
wire 0,2 -> 3,2 -> 6.5,2
L1 3,2 -> 3,0 "$1\,\mathrm{H}$" i="$i_L$"
C1 6.5,2 -> 6.5,0 "$1\,\mu\mathrm{F}$" v="$v$"
wire 6.5,0 -> 0,0
ground 0,0
```
1. **Before:** $v(0^-)=12\,\mathrm{V}$, $i_L(0^-)=0$.
2. **Shape:** $\omega_0=1000$, $\alpha=\frac{1}{2(400)(1\mu)}=1250$ → **Over**.
3. **$x$:** $x=v$, $x_f=0$.
4. **Start:** $v(0^+)=12$. KCL: $i_C=-\frac{12}{400}-0=-30\,\mathrm{mA}$, so $v'(0^+)=\frac{-0.03}{1\mu}=-30\,000$.
5. **Constants:** $s=-500,-2000$. $A_1+A_2=12$, $-500A_1-2000A_2=-30\,000$.
- $\boxed{v=-4e^{-500t}+16e^{-2000t}\,\mathrm{V}}$
'''),
        ex('7c', 'Thévenin first, then series (under)', r'''
```schematic
V1 0,2 -> 0,0 "$40\,\mathrm{V}$"
R1 0,2 -> 2.5,2 "$120\,\Omega$"
R2 2.5,2 -> 2.5,0 "$120\,\Omega$"
L1 2.5,2 -> 5.5,2 "$50\,\mathrm{mH}$"
C1 5.5,2 -> 5.5,0 "$20\,\mu\mathrm{F}$" v="$v_C$"
wire 5.5,0 -> 0,0
ground 0,0
```
- **Thévenin** of the left side (seen by the $L$–$C$ string): $V_{Th}=20\,\mathrm{V}$, $R_{Th}=120\parallel 120=60\,\Omega$. Now it's a plain series RLC.
1. **Before:** the $C$ starts at $v_C(0^-)=10\,\mathrm{V}$ (given), $i(0^-)=0$.
2. **Shape:** $\omega_0=1000$, $\alpha=\frac{60}{2(0.05)}=600$ → **Under**.
3. **$x$:** $x=v_C$, $x_f=20$.
4. **Start:** $v_C(0^+)=10$, slope $\frac{i(0^+)}{C}=0$.
5. **Constants:** $\omega_d=800$. $B_1=10-20=-10$, $B_2=\frac{0+600(-10)}{800}=-7.5$.
- $\boxed{v_C=20-e^{-600t}(10\cos 800t+7.5\sin 800t)\,\mathrm{V}}$
'''),
        ex('7d', 'Series, with source, critical', r'''
1. $24\,\mathrm{V}$ step into $200\,\Omega$, $100\,\mathrm{mH}$, $10\,\mu\mathrm{F}$ in series, all starting at $0$.
2. **Shape:** $\omega_0=1000$, $\alpha=\frac{200}{0.2}=1000$ → **Crit**.
3. **$x$:** $x=v_C$, $x_f=24$. **Start:** $v_C(0^+)=0$, slope $=\frac{i(0^+)}{C}=0$.
4. **Constants:** $D_2=0-24=-24$, $D_1=0+1000(-24)=-24\,000$.
- $\boxed{v_C=24-(24+24\,000t)e^{-1000t}\,\mathrm{V}}$
'''),
    ),
]


# ==============================================================================
# PAGE 2: AC
# ==============================================================================

SIDE2_SECTIONS = [
    sec('s8', '8 · Sinusoids & Complex Numbers',
        md_block(r'''
#### SINUSOID ⇄ PHASOR
$$
v(t)=V_m\cos(\omega t+\phi)\ \rightleftarrows\ \mathbf{V}=V_m\angle\phi
$$
- $V_m$ = peak, $\phi$ = phase, $\omega=2\pi f$, $f=1/T$.
- **Make it $+\cos$ first:**
  - $\sin x=\cos(x-90^\circ)$
  - $-\cos x=\cos(x\pm 180^\circ)$
  - $-\sin x=\cos(x+90^\circ)$

#### POLAR ⇄ RECTANGULAR
- **Polar → rect:** $M\angle\theta=a+jb$ with $a=M\cos\theta$, $b=M\sin\theta$.
- **Rect → polar:** $M=\sqrt{a^2+b^2}$, $\theta=\tan^{-1}(b/a)$. **If $a<0$, add $180^\circ$.**
- **Add/subtract** in rect. **Multiply/divide** in polar (multiply sizes, add angles).
- $j=1\angle 90^\circ$, $\;\frac{1}{j}=-j=1\angle{-90^\circ}$, $\;(a+jb)^*=a-jb=M\angle{-\theta}$.

#### RMS
- Sine: $V_{\text{rms}}=V_m/\sqrt{2}$. Triangle or sawtooth: $V_p/\sqrt{3}$.
- Any shape: $V_{\text{rms}}=\sqrt{\frac{1}{T}\int_0^T v^2\,dt}$.
- Calculator: **DEG** for phasors, **RAD** for RLC and $\omega t$.
'''),
    ),
    sec('s9', '9 · Impedance',
        md_block(r'''
Swap every $R$, $L$, $C$ for its $Z$. Then everything from DC works, just with complex numbers.

| Resistor | Inductor | Capacitor |
|---|---|---|
| $Z_R=R$ | $Z_L=j\omega L$ | $Z_C=\frac{1}{j\omega C}=\frac{-j}{\omega C}$ |

- **Series:** $Z=Z_1+Z_2+\cdots$
- **Parallel:** $Z=\frac{Z_1Z_2}{Z_1+Z_2}$. For 3 or more, add admittances: $Y=\frac{1}{Z}$, $Y_T=Y_1+Y_2+\cdots$
- **Ohm:** $\mathbf{V}=\mathbf{I}Z$.
- **V divider:** $\mathbf{V}_x=\mathbf{V}_s\frac{Z_x}{Z_T}$. **I divider:** $\mathbf{I}_1=\mathbf{I}_s\frac{Z_2}{Z_1+Z_2}$ (the **other** $Z$ on top).
- **"Purely resistive":** write $Z=a+jb$, set $b=0$, solve for $\omega$.
- **What is it?** $+j$ part = inductive, $-j$ part = capacitive.
'''),
    ),
    sec('s10', '10 · AC Circuit Steps',
        md_block(r'''
1. **Phasors:** read $\omega$. Make every source $+\cos$, then write $\mathbf{V}_s=V_m\angle\phi$.
2. **Impedances:** $Z_L=j\omega L$, $Z_C=\frac{-j}{\omega C}$ for that $\omega$.
3. **Solve like DC:** dividers, nodal ($+\text{in}-\text{out}=0$), mesh, supernode, Thévenin (same 3 cases as §4, with $Z_{Th}$).
4. **Back to time:** write the answer as $M\angle\theta$ (fix the angle if $a<0$), then $x(t)=M\cos(\omega t+\theta)$.

**Two sources with different $\omega$ (or DC + AC):**
1. Solve each source **alone** (superposition), with its own $Z_L$, $Z_C$. For DC: $L$ = wire, $C$ = open.
2. Turn each answer into **time**, then add. Never add phasors with different $\omega$.
'''),
        ex('10a', 'Series RLC in AC', r'''
- $v_s=100\cos(1000t+30^\circ)\,\mathrm{V}$ drives $30\,\Omega$, $80\,\mathrm{mH}$, $25\,\mu\mathrm{F}$ in series. Find $i(t)$.
1. **Phasor:** $\mathbf{V}_s=100\angle 30^\circ$.
2. **Impedances:** $Z_L=j(1000)(0.08)=j80$, $Z_C=\frac{-j}{1000(25\mu)}=-j40$.
3. **Solve:** $Z=30+j80-j40=30+j40=50\angle 53.13^\circ$. $\;\mathbf{I}=\frac{100\angle 30^\circ}{50\angle 53.13^\circ}=2\angle -23.13^\circ$.
4. $\boxed{i=2\cos(1000t-23.13^\circ)\,\mathrm{A}}$
'''),
        ex('10b', 'AC Thévenin, case B', r'''
```schematic
V1 0,2 -> 0,0 "$12\angle 0^\circ$"
R1 0,2 -> 3,2 "$6\,\Omega$" i="$I_x$"
L1 3,2 -> 3,0 "$j6\,\Omega$"
wire 3,2 -> 5,2
G1 5,0 -> 5,2 "$2I_x$"
wire 5,2 -> 7,2
wire 0,0 -> 7,0
terminal 7,2 "$a$" right
terminal 7,0 "$b$" right
```
1. **Open:** $\mathbf{I}_x=\frac{12-\mathbf{V}_a}{6}$. KCL: $3\mathbf{I}_x-\frac{\mathbf{V}_a}{j6}=0\Rightarrow(1+j3)\mathbf{V}_a=j36\Rightarrow\mathbf{V}_{oc}=10.8+j3.6\,\mathrm{V}$.
2. **Short:** $\mathbf{V}_a=0$, $\mathbf{I}_x=2$, $\mathbf{I}_{sc}=3\mathbf{I}_x=6\,\mathrm{A}$.
3. $\boxed{Z_{Th}=\frac{10.8+j3.6}{6}=1.8+j0.6\,\Omega}$
'''),
        ex('10c', 'Three parallel branches: add Y', r'''
- $10\angle 0^\circ\,\mathrm{A}$ feeds $10\,\Omega\parallel(6+j8)\parallel(-j5)$. Find $\mathbf{V}$.
1. **Admittances:** $\frac{1}{10}=0.1$, $\;\frac{1}{6+j8}=0.06-j0.08$, $\;\frac{1}{-j5}=+j0.2$.
2. **Add:** $Y=0.16+j0.12=0.2\angle 36.87^\circ\,\mathrm{S}$.
3. $\boxed{\mathbf{V}=\frac{\mathbf{I}}{Y}=50\angle -36.87^\circ\,\mathrm{V}}$
'''),
        ex('10d', 'DC + AC together', r'''
- $v_s=8+10\cos 2t\,\mathrm{V}$ drives $4\,\Omega$ in series with $2\,\mathrm{H}$. Find $i(t)$.
1. **DC alone:** $L$ = wire, $i_1=8/4=2\,\mathrm{A}$.
2. **AC alone:** $Z_L=j(2)(2)=j4$, $\mathbf{I}=\frac{10}{4+j4}=1.768\angle -45^\circ$.
3. **Add in time:** $\boxed{i=2+1.768\cos(2t-45^\circ)\,\mathrm{A}}$
'''),
    ),
    sec('s11', '11 · Phasor Pictures',
        md_block(r'''
Each phasor $M\angle\theta$ is an arrow: length $M$, angle $\theta$. Draw each voltage against the current $\mathbf{I}$ through that element:
- $\mathbf{V}_R$ points the **same way** as $\mathbf{I}$.
- $\mathbf{V}_L$ is $90^\circ$ **ahead** of $\mathbf{I}$ (turn counter-clockwise).
- $\mathbf{V}_C$ is $90^\circ$ **behind** $\mathbf{I}$ (turn clockwise).

Adding phasors = putting arrows **tip to tail**. That's just KVL drawn out.
'''),
    ),
    sec('s12', '12 · AC Power',
        md_block(r'''
#### 1. PEAK OR RMS? (decide this first)
- $v=V_m\cos(\dots)$, or a phasor with no "rms" → **peak**.
- "$240\,\mathrm{V}$ rms", wall power, loads rated in kW or kVA → **rms**.

| | Peak | rms |
|---|---|---|
| Complex power | $S=\tfrac12\mathbf{V}\mathbf{I}^*$ | $S=\mathbf{V}\mathbf{I}^*$ |
| Max power | $\frac{\lvert V_{Th}\rvert^2}{8R_{Th}}$ | $\frac{\lvert V_{Th}\rvert^2}{4R_{Th}}$ |

Why the ½: $\text{rms}=\text{peak}/\sqrt2$, and two of those $\sqrt2$'s make a 2.

#### 2. GET EACH LOAD'S $S=P+jQ$
- $P$ (W) = real power, the part that actually heats things.
- $Q$ (VAR) = reactive power, energy bouncing in and out of $L$ and $C$.
- $\lvert S\rvert$ (VA) = apparent power. A "$20\,\mathrm{kVA}$" rating means $\lvert S\rvert$, not $P$.

The question hands you the load in one of these forms:

| You're given | Get $S$ |
|---|---|
| $\mathbf{V}$ and $\mathbf{I}$ | make both $+\cos$, then $S=\mathbf{V}\mathbf{I}^*$ |
| $P$ and pf | $\theta=\cos^{-1}\text{pf}$, $\;Q=P\tan\theta$ |
| $\lvert S\rvert$ and pf | $P=\lvert S\rvert\,\text{pf}$, $\;Q=\lvert S\rvert\sin\theta$ |
| $Z$ and its $V$ | $S=\frac{\lvert V\rvert^2}{Z^*}$ |
| $Z$ and its $I$ | $S=\lvert I\rvert^2Z$ |
| just $R$, $L$ or $C$ | $R$: only $P$. $\;L$: $+Q$. $\;C$: $-Q$. |

(Peak values? Put the ½ in front of every row.)

#### 3. SIGN OF $Q$
- **Lagging** = inductive = $Q>0$. The current is **behind** the voltage.
- **Leading** = capacitive = $Q<0$. The current is **ahead**.
- The pf angle is $\theta=\theta_v-\theta_i$ (not $\theta_i$ alone). $\;\text{pf}=\cos\theta=\frac{P}{\lvert S\rvert}$.

#### 4. ADD THE LOADS
$S_T=S_1+S_2+\cdots$: add the $P$'s, add the $Q$'s (keep the signs).

**Never add $\lvert S\rvert$'s or pf's.** They're lengths and ratios, so they don't add. Get $\text{pf}_T=P_T/\lvert S_T\rvert$ at the end. The sign of $Q_T$ tells you lead or lag.

#### 5. WHAT THEY ASK FOR
| They want | Use |
|---|---|
| Line current | $\mathbf{I}=(S/\mathbf{V})^*$ |
| Load impedance | $Z=\frac{\lvert V\rvert^2}{S^*}$ |
| Line loss | $\lvert I\rvert^2R_{\text{line}}$ |
| Source voltage | $\mathbf{V}_s=\mathbf{V}_L+Z_{\text{line}}\mathbf{I}$ |
| Source power | $S_s=S_T+\lvert I\rvert^2Z_{\text{line}}$ |
'''),
        row('PF correction', [r'Q_C=P(\tan\theta_{\text{old}}-\tan\theta_{\text{new}})', r'C=\frac{Q_C}{\omega V_{\text{rms}}^2}'], r"Put a $C$ in **parallel** with the load. It supplies $-Q$, cancelling part of the load's $+Q$. $P$ doesn't change, but $\lvert I\rvert$ and the line loss drop. For pf $=1$: $Q_C$ = all of $Q$."),
        row('Max power', [r'Z_L=Z_{Th}^*', r'P_{\max}=\frac{|V_{Th}|^2}{4R_{Th}}\ (\text{rms})'], r'Same real part, flip the sign of the $j$ part, so the $j$ parts cancel. Find $Z_{Th}$ and $\mathbf{V}_{Th}$ first, like §10. Peak $V_{Th}$: use $8R_{Th}$.'),
        md_block(r'''
**Traps**
- Forgot the conjugate: it's $\mathbf{V}\mathbf{I}^*$, not $\mathbf{V}\mathbf{I}$.
- Peak values but no ½.
- Using $\theta_i$ as the pf angle instead of $\theta_v-\theta_i$.
- Check your answer: total $S$ delivered = total $S$ absorbed.
'''),
        ex('12a', 'Peak v and i, one is a sine (steps 1–3)', r'''
- $v=100\cos(\omega t+20^\circ)$, $i=4\sin(\omega t+50^\circ)$. Find $S$.
1. **Peak** (no rms anywhere), so keep the ½.
2. **Make $+\cos$:** $i=4\cos(\omega t-40^\circ)$, so $\mathbf{I}^*=4\angle 40^\circ$.
3. $S=\frac{1}{2}(100\angle 20^\circ)(4\angle 40^\circ)=200\angle 60^\circ$.
- $\boxed{S=100+j173.2\,\mathrm{VA}}$. $Q>0$, so it's lagging (inductive).
'''),
        ex('12b', 'One load: S, then I and Z (rms)', r'''
- $8\,\mathrm{kW}$ at pf $0.8$ lagging on $240\angle 0^\circ\,\mathrm{V}$ rms.
1. **$S$ from $P$ and pf:** $\theta=\cos^{-1}0.8=36.87^\circ$. Lagging, so $Q=+8\tan 36.87^\circ=6$. $\;S=8+j6\,\mathrm{kVA}$.
2. **Current:** $\mathbf{I}=(S/240)^*=33.33-j25\,\mathrm{A}$.
3. **Impedance:** $Z=\frac{240^2}{8000-j6000}=\boxed{4.608+j3.456\,\Omega}$
'''),
        ex('12c', 'Two loads, line loss, pf fix', r'''
- $250\,\mathrm{V}$ rms, $60\,\mathrm{Hz}$, $R_{\text{line}}=0.05\,\Omega$. Load 1: $8\,\mathrm{kW}$ at $0.8$ **lead**. Load 2: $20\,\mathrm{kVA}$ at $0.6$ **lag**.
1. **Each $S$:** load 1 is leading, so $S_1=8-j6$. Load 2 gives $\lvert S\rvert$, so $P=20(0.6)=12$, $Q=+20(0.8)=16$.
2. **Add:** $S=20+j10\,\mathrm{kVA}$, pf $=20/22.36=0.894$ lag.
3. **Current:** $\mathbf{I}=(S/250)^*=80-j40$, $\lvert I\rvert=89.44\,\mathrm{A}$. **Loss:** $89.44^2(0.05)=400\,\mathrm{W}$, so the source gives $S_s=20.4+j10\,\mathrm{kVA}$.
4. **pf $=1$:** cancel all $10\,\mathrm{kVAR}$: $C=\frac{10\,000}{2\pi(60)(250^2)}=\boxed{424.4\,\mu\mathrm{F}}$.
5. **After:** $\lvert I\rvert=80\,\mathrm{A}$, loss $=320\,\mathrm{W}$.
'''),
        ex('12d', 'pf to 0.95 (not 1)', r'''
- $8\,\mathrm{kW}$ at pf $0.8$ lag, $240\,\mathrm{V}$ rms, $60\,\mathrm{Hz}$. Raise the pf to $0.95$ lag.
1. **Old:** $\tan(\cos^{-1}0.8)=0.75$. **New:** $\tan(\cos^{-1}0.95)=0.3287$.
2. **Cancel only part of $Q$:** $Q_C=8000(0.75-0.3287)=3371\,\mathrm{VAR}$.
3. $C=\frac{3371}{2\pi(60)(240^2)}=\boxed{155.2\,\mu\mathrm{F}}$
'''),
        ex('12e', 'Max power: rms or peak?', r'''
- $Z_{Th}=6+j8\,\Omega$, $\lvert\mathbf{V}_{Th}\rvert=120\,\mathrm{V}$. Load: $\boxed{Z_L=6-j8\,\Omega}$.
- If $120$ is **rms**: $\frac{120^2}{4(6)}=600\,\mathrm{W}$. If it's **peak**: $\frac{120^2}{8(6)}=300\,\mathrm{W}$.
'''),
        ex('12f', 'Max power: Thévenin first (P10.44)', r'''
```schematic
V1 0,2 -> 0,0 "$90\,\mathrm{cos}\,\omega t$"
L1 0,2 -> 3,2 "$j60\,\mathrm{k\Omega}$"
R1 3,2 -> 3,0 "$60\,\mathrm{k\Omega}$"
C1 3,2 -> 6,2 "$-j40\,\mathrm{k\Omega}$"
wire 6,0 -> 0,0
terminal 6,2 "$a$" right
terminal 6,0 "$b$" right
```
1. **$Z_{Th}$** (source = wire): $(j60\mathrm{k}\parallel 60\mathrm{k})-j40\mathrm{k}=30-j10\,\mathrm{k\Omega}$.
2. **$\mathbf{V}_{Th}$** (divider): $90\cdot\frac{60\mathrm{k}}{60\mathrm{k}+j60\mathrm{k}}=63.64\angle -45^\circ$ **peak**.
3. **Load:** $Z_L=30+j10\,\mathrm{k\Omega}$. **Peak** so $8R$: $P_{\max}=\frac{63.64^2}{8(30\mathrm{k})}=\boxed{16.88\,\mathrm{mW}}$.
'''),
    ),
]


# Fixed column layout (card ids: section id = its recipe card, tag = an example). Each card stays whole in one column.
# Order on the page doesn't follow the section numbers; it's packed so nothing splits between columns.
SIDE1_COLUMNS = [
    ['s2', 's3', 's5', 's6', '6a'],
    ['s4', '4a', '4b', '7a', '7d'],
    ['s7', '7b', '7c'],
]
SIDE2_COLUMNS = [
    ['s8', 's9', 's10', '10a', '10c'],
    ['10b', '10d', 's11', '12a', '12b', '12c', '12d', '12f'],
    ['s12', '12e'],
]

# Pages 3-4 (worked textbook examples, in sheet_worked_dc.py / sheet_worked_ac.py).
SIDE3_COLUMNS = [
    ['w1', 'A1', 'A2', 'w2', 'A3'],
    ['w3', 'A4', 'A5', 'w4', 'A6'],
    ['A7', 'A8', 'A9'],
]
SIDE4_COLUMNS = [
    ['v1', 'B1', 'B2', 'B3'],
    ['v2', 'B4', 'B6', 'v3', 'B7'],
    ['v4', 'B9', 'B10', 'B12'],
]
