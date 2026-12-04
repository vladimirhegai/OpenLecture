r"""ELEC 221 Midterm 2 Practice Questions 2 (2026-11-20): 8 textbook problems (Nilsson, end of Ch 6-8).

Picked from the exam sections only (6.1-6.3, 7.1-7.5, 8.1-8.3), easy-medium, small circuits. Weighted to what is
most likely: step response and the three parallel-RLC shapes. Every solution starts from the formula sheet line it
uses, then plugs in. Every number is computed here and checked with near().
"""
import math
import os
import re
import sqlite3

from lib221 import Doc, S, near, sch

E, SQ = math.exp, math.sqrt
D = Doc('practice2', 'Midterm 2 Practice Questions 2 (textbook)',
        ['inductance', 'capacitance', 'rl_circuits', 'rc_circuits', 'rlc_circuits'])
D.separate_copy = True  # same topics as the first practice note

# textbook citations: first chunk on a PDF page of TextBook-221.pdf
_TB = '36da61a3-f7f4-45f0-bf0d-37ed16959f48'
_DB = sqlite3.connect(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '.openlecture',
                                   'workspace.sqlite3'))


def tb(page):
    row = _DB.execute('select id, version from chunks where source_id=? and page=? order by rowid limit 1',
                      (_TB, page)).fetchone()
    assert row, page
    return [{'source_id': _TB, 'version': row[1], 'chunk_id': row[0]}]


def parts(*items, lead=''):
    lines = [f'**({chr(97 + k)})** {t}' for k, t in enumerate(items)]
    return '\n\n'.join(([lead] if lead else []) + lines)


_Q = D.Q


def Q(title, prompt, steps_, answer, **kw):
    answer = re.sub(r'^\(([a-e])\) ', r'**(\1)** ', answer)
    answer = re.sub(r' \(([a-e])\) ', r'\n\n**(\1)** ', answer)
    return _Q(title, prompt, steps_, answer, **kw)


def rlc(R, L, C, x0, dx0, xf=0.0):
    """Formula-sheet constants. Returns (case, alpha, w0, extra...)."""
    a, w0 = 1 / (2 * R * C), 1 / SQ(L * C)
    d = a * a - w0 * w0
    if abs(d) < 1e-9 * w0 * w0:
        D2 = x0 - xf
        return 'crit', a, w0, dx0 + a * D2, D2
    if d > 0:
        s1, s2 = -a + SQ(d), -a - SQ(d)
        A2 = (dx0 - s1 * (x0 - xf)) / (s2 - s1)
        return 'over', a, w0, s1, s2, x0 - xf - A2, A2
    wd = SQ(-d); B1 = x0 - xf
    return 'under', a, w0, wd, B1, (dx0 + a * B1) / wd


SHEET_RC = r'''**Formula sheet: RL/RC circuits**

$$
x(t)=x_f+\big[x(t_0)-x_f\big]e^{-(t-t_0)/\tau}
$$

RL circuit: $\tau=L/R$. RC circuit: $\tau=RC$.'''
SHEET_RLC = r'''**Formula sheet: parallel RLC circuits**

$$
\begin{aligned}x(t)&=X_f+A_1^{\prime}e^{s_1t}+A_2^{\prime}e^{s_2t}&&\text{(overdamped)}\\x(t)&=X_f+B_1^{\prime}e^{-\alpha t}\cos\omega_dt+B_2^{\prime}e^{-\alpha t}\sin\omega_dt&&\text{(underdamped)}\\x(t)&=X_f+D_1^{\prime}te^{-\alpha t}+D_2^{\prime}e^{-\alpha t}&&\text{(critically damped)}\end{aligned}
$$

$$
s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}\qquad\omega_d=\sqrt{\omega_0^2-\alpha^2}\qquad\alpha=\frac{1}{2RC},\ \ \omega_0=\frac{1}{\sqrt{LC}}
$$'''
RC_STEP = r'x(t)=x_f+\big[x(t_0)-x_f\big]e^{-(t-t_0)/\tau}'

# ------------------------------------------------------------------------------------------ numbers
# Q1 = P6.2: L = 4 mH, i = 8e^{-300t} - 8e^{-1200t}
t1 = math.log(4) / 900; near(t1 * 1e3, 1.540)
i1 = 8 * E(-300 * t1) - 8 * E(-1200 * t1); w1 = 0.5 * 4e-3 * i1 ** 2
near(4e-3 * (-2400 + 9600), 28.8); near(i1, 3.780); near(w1 * 1e3, 28.57)
# Q2 = P7.1
near(120 / (3 + 30 * 6 / 36), 15); near(15 * 30 / 36, 12.5); near(0.5 * 8e-3 * 12.5 ** 2, 0.625)
near(8e-3 / 2 * 1e3, 4); near(1 - E(-2.5), 0.918, rel=1e-3)
# Q3 = P7.35: i_L(0-) = -6, final -4, R = 20
iLf = (-32 - 48) / 20; near(iLf, -4); near(5e-3 / 20 * 1e3, 0.25); near(8 * (iLf + 6), 16)
# Q4 = P7.52
near(-200 * 150 / 200, -150); near(12.5 + 50 * 150 / 200, 50); near(50e3 * 40e-9 * 1e3, 2)
near(40e-9 * 270 * 500 * 1e3, 5.4); near(10e3 * 40e-9 * 1e3, 0.4)
# Q5 = P7.77
v3 = 6 * (1 - E(-0.3)); near(v3, 1.555, rel=1e-3)
Vth5 = (3e-3 - 12 / 8e3) / (1 / 2e3 + 1 / 8e3); near(Vth5, 2.4); near(1 / (1 / 2e3 + 1 / 8e3), 1600)
near(1600 * 5e-9 * 1e6, 8)
# Q6 = P8.5, 8.6, 8.7: L = 250 mH, C = 10 nF, V0 = 90 V, I0 = -30 mA (down)
q6 = {}
for R in (2000, 2500, 12500 / 3):
    ic0 = -90 / R + 0.03
    q6[R] = (ic0, rlc(R, 0.25, 10e-9, 90, ic0 / 10e-9))
_, (c, a, w0, s1, s2, A1, A2) = q6[2000]; assert c == 'over'; near(a, 25000); near(w0, 20000)
near(s1, -10000); near(s2, -40000); near(A1, 70); near(A2, 20); near(q6[2000][0] * 1e3, -15)
_, (c, a, w0, D1, D2) = q6[2500]; assert c == 'crit'; near(D1, 1.2e6); near(D2, 90); near(q6[2500][0] * 1e3, -6)
_, (c, a, w0, wd, B1, B2) = q6[12500 / 3]; assert c == 'under'; near(a, 12000); near(wd, 16000); near(B2, 120)
near(q6[12500 / 3][0] * 1e3, 8.4)
# Q7 = P8.27: Norton 37.5 mA || 800, C = 6.25 uF (V0 = 30 V), L = 25 H (I0 = 0)
c, a, w0, s1, s2, A1, A2 = rlc(800, 25, 6.25e-6, 0, 30 / 25, xf=0.0375)
assert c == 'over'; near(a, 100); near(w0, 80); near(s1, -40); near(s2, -160); near(A1, -0.04); near(A2, 0.0025)
# Q8 = P8.34: 1 A source (down), L = 640 mH, C = 1 uF, R = 500, I0 = 0.5 A, V0 = 40 V
c, a, w0, wd, B1, B2 = rlc(500, 0.64, 1e-6, 0.5, 40 / 0.64, xf=-1)
assert c == 'under'; near(a, 1000); near(w0, 1250); near(wd, 750); near(B1, 1.5); near(B2, 2.0833)

# ==================================================================================================== intro
D.P(r'**Midterm 2 · 8 textbook problems** (Nilsson, end of Ch 6–8, exam sections only). Easy to medium, small circuits. Most of them are step responses and the three RLC shapes, because those are the most likely on the exam.')
D.P(r'Every solution starts from the **formula sheet** line it uses, then plugs in. The sheet is shown above the questions that use it.')

# ==================================================================================================== 1
D.H('Inductors and capacitors')
Q('P6.2: inductor $v$, power and max energy',
  parts(r'Find $v(0)$, the voltage in the direction of the current.', r'Find the time $t>0$ when $v=0$.',
        r'Find the power $p(t)$ delivered to the inductor.', 'Find the maximum stored energy and when it happens.',
        lead=r'The current in a $4\,\mathrm{mH}$ inductor is $i=8e^{-300t}-8e^{-1200t}\ \mathrm{A}$ for $t\ge0$ (it starts at zero).'),
  [S(r'**Rule:** $v=L\dfrac{di}{dt}$. Differentiate each exponential.',
     (r'\frac{di}{dt}=-2400e^{-300t}+9600e^{-1200t}', r'v=4\times10^{-3}\frac{di}{dt}=-9.6e^{-300t}+38.4e^{-1200t}\ \mathrm{V}')),
   S(r'**(a)** Set $t=0$.', r'v(0)=-9.6+38.4=28.8\,\mathrm{V}'),
   S(r'**(b)** Set $v=0$ and solve.', (r'38.4e^{-1200t}=9.6e^{-300t}\ \Rightarrow\ e^{900t}=4', r't=\frac{\ln4}{900}=1.54\,\mathrm{ms}')),
   S(r'**(c) Rule:** $p=vi$. Multiply out.', r'p=-76.8e^{-600t}+384e^{-1500t}-307.2e^{-2400t}\ \mathrm{W}'),
   S(r'**(d) Rule:** $w=\frac12Li^2$ is largest when $i$ is largest, i.e. when $\dfrac{di}{dt}=0$, which is when $v=0$: $t=1.54\,\mathrm{ms}$.',
     (r'i=8e^{-0.462}-8e^{-1.848}=' + f'{i1:.2f}' + r'\,\mathrm{A}', r'w_{\max}=\tfrac12(4\times10^{-3})(' + f'{i1:.2f}' + r')^2=' + f'{w1 * 1e3:.1f}' + r'\,\mathrm{mJ}')),
   S(r'**Review:** note 1, A1 and A3.')],
  r'(a) $28.8\,\mathrm{V}$ (b) $1.54\,\mathrm{ms}$ (c) $p=-76.8e^{-600t}+384e^{-1500t}-307.2e^{-2400t}\,\mathrm{W}$ (d) $' + f'{w1 * 1e3:.1f}' + r'\,\mathrm{mJ}$ at $1.54\,\mathrm{ms}$',
  diff='introductory', cites=tb(238))

# ==================================================================================================== 2
D.H('RL and RC circuits')
D.CO('reminder', SHEET_RC)
Q('P7.1: RL natural response and energy',
  r'''The switch has been closed for a long time and opens at $t=0$.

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
''') + '\n\n' + parts(r'Find $i(0)$.', 'Find the initial energy in the inductor.', r'Find $\tau$ for $t>0$.',
                      r'Find $i(t)$ for $t\ge0$.', r'What percentage of the starting energy has gone into the $2\,\Omega$ after $5\,\mathrm{ms}$?'),
  [S(r'**Before (a):** $L$ is a wire, so it shorts the $2\,\Omega$. The source sees $3+30\parallel6=8\,\Omega$, then the current divides. $i$ points **up**, against this current, so it is negative.',
     (r'i_s=\frac{120}{8}=15\,\mathrm{A}', r'i(0)=-15\cdot\frac{30}{30+6}=-12.5\,\mathrm{A}')),
   S(r'**(b)** $w=\frac12Li^2$.', r'w(0)=\tfrac12(8\times10^{-3})(12.5)^2=0.625\,\mathrm{J}'),
   S(r'**(c) Formula sheet:** $\tau=L/R$. After the switch opens, $L$ sees only the $2\,\Omega$.', r'\tau=\frac{8\times10^{-3}}{2}=4\,\mathrm{ms}'),
   S(r'**(d) Formula sheet** with $x_f=0$ (no source left) and $t_0=0$.', (RC_STEP, r'i(t)=0+(-12.5-0)e^{-t/0.004}=-12.5e^{-250t}\ \mathrm{A}')),
   S(r'**(e)** Energy goes as $i^2$, so what is left is $e^{-2t/\tau}$. The $2\,\Omega$ is the only resistor, so it got the rest.',
     r'1-e^{-2(5)/4}=1-e^{-2.5}=91.8\%'),
   S(r'**Review:** note 2, A1 and B.')],
  r'(a) $-12.5\,\mathrm{A}$ (b) $0.625\,\mathrm{J}$ (c) $4\,\mathrm{ms}$ (d) $-12.5e^{-250t}\,\mathrm{A}$ (e) $91.8\%$',
  diff='introductory', cites=tb(282))
Q('P7.35: RL step, switch opens',
  r'''The switch has been closed for a long time and opens at $t=0$.

''' + sch(r'''
V1 0,0 -> 0,3 "$32\,\mathrm{V}$"
R1 0,3 -> 3,3 "$12\,\Omega$"
S1 3,3 -> 3,0 "$t=0$" state=closed action=open
L1 3,3 -> 6,3 "$5\,\mathrm{mH}$" i="$i_L$"
R2 6,3 -> 6,0 "$8\,\Omega$" v="$v_o$"
wire 6,3 -> 9,3
I1 9,0 -> 9,3 "$6\,\mathrm{A}$"
wire 9,0 -> 0,0
ground 0,0
''') + '\n\n' + parts(r'Find $i_L(0^-)$.', r'Find $i_L(\infty)$ and $\tau$.', r'Find $i_L(t)$ for $t\ge0$.', r'Find $v_o(t)$ for $t\ge0$.'),
  [S(r'**Before (a):** the switch grounds the left end of $L$, and $L$ is a wire, so $v_o=0$ and the $8\,\Omega$ carries nothing. All $6\,\mathrm{A}$ flows back left through $L$, against $i_L$.',
     r'i_L(0^-)=-6\,\mathrm{A}=i_L(0^+)'),
   S(r'**After (b):** $L$ is a wire again, so $v_o$ is the same at both ends. The top of the source is $-32\,\mathrm{V}$. KCL at the right node, with $i_L=\dfrac{-32-v_o}{12}$:',
     (r'i_L+6=\frac{v_o}{8}\ \Rightarrow\ i_L+6=\frac{-32-12i_L}{8}', r'i_L(\infty)=x_f=-4\,\mathrm{A}')),
   S(r'**Formula sheet:** $\tau=L/R$. Kill the sources: $L$ sees $12+8=20\,\Omega$ in series.', r'\tau=\frac{5\times10^{-3}}{20}=0.25\,\mathrm{ms}'),
   S(r'**(c) Formula sheet**, $t_0=0$.', (RC_STEP, r'i_L(t)=-4+(-6+4)e^{-t/0.25\,\mathrm{ms}}=-4-2e^{-4000t}\ \mathrm{A}')),
   S(r'**(d)** KCL at the right node: $v_o=8(i_L+6)$.', r'v_o(t)=8(2-2e^{-4000t})=16-16e^{-4000t}\ \mathrm{V}'),
   S(r'**Review:** note 2, C1.')],
  r'(a) $-6\,\mathrm{A}$ (b) $-4\,\mathrm{A}$, $0.25\,\mathrm{ms}$ (c) $-4-2e^{-4000t}\,\mathrm{A}$ (d) $16-16e^{-4000t}\,\mathrm{V}$',
  cites=tb(287))
Q('P7.52: RC step, both ways',
  r'''The switch moves between $a$ and $b$ at $t=0$ (drawn for part (a): from $a$ to $b$).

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
''') + '\n\n' + parts(r'The switch has been at $a$ for a long time and moves to $b$. Find $v_C(0)$, $v_C(\infty)$, $\tau$ and $v_C(t)$.',
                      r'Find $i(t)$ for part (a).',
                      r'Now the switch has been at $b$ for a long time and moves to $a$. Find $v_C(t)$.'),
  [S(r'**Before (a):** $C$ is a gap, no current flows, so it charges to the full source.', r'v_C(0)=120\,\mathrm{V}'),
   S(r'**After: Thévenin** at the capacitor. The $200\,\mathrm{V}$ has its $+$ at the bottom, so the divider gives a negative voltage.',
     (r'V_{Th}=-200\cdot\frac{150}{150+50}=-150\,\mathrm{V}=x_f', r'R_{Th}=12.5\,\mathrm{k}+50\,\mathrm{k}\parallel150\,\mathrm{k}=12.5+37.5=50\,\mathrm{k\Omega}')),
   S(r'**Formula sheet:** $\tau=RC$, then plug in.', (r'\tau=(50\,\mathrm{k})(40\,\mathrm{n})=2\,\mathrm{ms}', r'v_C(t)=-150+(120+150)e^{-t/2\,\mathrm{ms}}=-150+270e^{-500t}\ \mathrm{V}')),
   S(r'**(b)** $i=C\dfrac{dv_C}{dt}$.', r'i=40\times10^{-9}(270)(-500)e^{-500t}=-5.4e^{-500t}\ \mathrm{mA}'),
   S(r'**(c)** Now $v_C(0)=-150\,\mathrm{V}$ (the old final value). At $a$ the final value is $120\,\mathrm{V}$ and $C$ sees only $10\,\mathrm{k\Omega}$.',
     (r'\tau=(10\,\mathrm{k})(40\,\mathrm{n})=0.4\,\mathrm{ms}', r'v_C(t)=120+(-150-120)e^{-t/0.4\,\mathrm{ms}}=120-270e^{-2500t}\ \mathrm{V}')),
   S(r'**Review:** note 2, C (step response, Thévenin).')],
  r'(a) $120\,\mathrm{V}$, $-150\,\mathrm{V}$, $2\,\mathrm{ms}$, $v_C=-150+270e^{-500t}\,\mathrm{V}$ (b) $-5.4e^{-500t}\,\mathrm{mA}$ (c) $120-270e^{-2500t}\,\mathrm{V}$',
  cites=tb(289))
Q('P7.77: sequential switching (RC)',
  r'''There is no energy in the capacitor when switch 1 closes at $t=0$. Switch 2 closes $3\,\mu\mathrm{s}$ later.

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
''') + '\n\n' + parts(r'Find $v_o(t)$ for $0\le t\le3\,\mu\mathrm{s}$.', r'Find $v_o(3\,\mu\mathrm{s})$.', r'Find $v_o(t)$ for $t\ge3\,\mu\mathrm{s}$.'),
  [S(r'**Window 1:** $C$ sees $3\,\mathrm{mA}$ in parallel with $2\,\mathrm{k}$, i.e. a Thévenin of $6\,\mathrm{V}$ behind $2\,\mathrm{k}$.',
     (r'x_f=(3\,\mathrm{mA})(2\,\mathrm{k})=6\,\mathrm{V},\qquad \tau_1=(2\,\mathrm{k})(5\,\mathrm{n})=10\,\mu\mathrm{s}', r'v_o(t)=6+(0-6)e^{-t/10\,\mu\mathrm{s}}=6-6e^{-100\,000t}\ \mathrm{V}')),
   S(r'**(b) Hand-off** at $3\,\mu\mathrm{s}$.', r'v_o(3\,\mu\mathrm{s})=6-6e^{-0.3}=' + f'{v3:.3f}' + r'\,\mathrm{V}'),
   S(r'**Window 2: Thévenin** with the $8\,\mathrm{k}$ added. The $12\,\mathrm{V}$ has its $+$ at the bottom, so it pulls the node toward $-12\,\mathrm{V}$. KCL at the top node:',
     (r'3\,\mathrm{mA}=\frac{v}{2\,\mathrm{k}}+\frac{v+12}{8\,\mathrm{k}}\ \Rightarrow\ x_f=2.4\,\mathrm{V}', r'R_{Th}=2\,\mathrm{k}\parallel8\,\mathrm{k}=1.6\,\mathrm{k\Omega},\qquad\tau_2=(1.6\,\mathrm{k})(5\,\mathrm{n})=8\,\mu\mathrm{s}')),
   S(r'**(c) Formula sheet** with $t_0=3\,\mu\mathrm{s}$.',
     (RC_STEP, r'v_o(t)=2.4+(' + f'{v3:.3f}' + r'-2.4)e^{-(t-3\,\mu\mathrm{s})/8\,\mu\mathrm{s}}',
      r'v_o(t)=2.4-' + f'{2.4 - v3:.3f}' + r'\,e^{-125\,000(t-3\,\mu\mathrm{s})}\ \mathrm{V}')),
   S(r'**Review:** note 2, D (sequential switching).')],
  r'(a) $6-6e^{-100\,000t}\,\mathrm{V}$ (b) $' + f'{v3:.3f}' + r'\,\mathrm{V}$ (c) $2.4-' + f'{2.4 - v3:.3f}' + r'\,e^{-125\,000(t-3\,\mu\mathrm{s})}\,\mathrm{V}$',
  cites=tb(292))

# ==================================================================================================== 3
D.H('Parallel RLC circuits')
D.CO('reminder', SHEET_RLC)
Q('P8.5, 8.6, 8.7: one circuit, all three shapes',
  r'''A parallel RLC has $L=250\,\mathrm{mH}$ and $C=10\,\mathrm{nF}$. At $t=0$ the capacitor has $V_0=90\,\mathrm{V}$ and the inductor current is $I_0=-30\,\mathrm{mA}$ (pointing down). No sources.

''' + sch(r'''
C1 0,3 -> 0,0 "$10\,\mathrm{nF}$" v="$v$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" i="$i_L$"
R1 6,3 -> 6,0 "$R$"
wire 6,0 -> 0,0
''') + '\n\n' + parts(r'Find $v(t)$ for $R=2\,\mathrm{k\Omega}$.', r'Find $v(t)$ for $R=2.5\,\mathrm{k\Omega}$.',
                      r'Find $v(t)$ for $R=12.5/3\,\mathrm{k\Omega}\approx4.167\,\mathrm{k\Omega}$.',
                      lead=r'For each resistor: find $\alpha$, name the shape, then find $v(t)$ for $t\ge0$.'),
  [S(r'**Same for all three:** $\omega_0$ does not depend on $R$. The slope comes from KCL at the top: $i_C=-\dfrac{V_0}{R}-I_0$, then $\dfrac{dv}{dt}(0^+)=\dfrac{i_C}{C}$. No source, so $X_f=0$.',
     r'\omega_0=\frac{1}{\sqrt{LC}}=\frac{1}{\sqrt{0.25(10\times10^{-9})}}=20\,000\ \mathrm{rad/s}'),
   S(r'**(a)** $R=2\,\mathrm{k}$: $\alpha>\omega_0$, **overdamped**.',
     (r'\alpha=\frac{1}{2RC}=\frac{1}{2(2000)(10\times10^{-9})}=25\,000', r's_{1,2}=-25\,000\pm\sqrt{25\,000^2-20\,000^2}', r'=-25\,000\pm15\,000=-10\,000,\ -40\,000',
      r'i_C(0^+)=-45+30=-15\,\mathrm{mA}', r'\frac{dv}{dt}(0^+)=\frac{-0.015}{10^{-8}}=-1.5\times10^6\ \mathrm{V/s}')),
   S(r'**Formula sheet (overdamped):** $v(0)=A_1^{\prime}+A_2^{\prime}$ and $\dfrac{dv}{dt}(0)=s_1A_1^{\prime}+s_2A_2^{\prime}$.',
     (r'A_1^{\prime}+A_2^{\prime}=90', r'-10\,000A_1^{\prime}-40\,000A_2^{\prime}=-1.5\times10^6', r'A_1^{\prime}=70,\ \ A_2^{\prime}=20', r'v=70e^{-10\,000t}+20e^{-40\,000t}\ \mathrm{V}')),
   S(r'**(b)** $R=2.5\,\mathrm{k}$: $\alpha=\omega_0$, **critically damped**.',
     (r'\alpha=\frac{1}{2(2500)(10\times10^{-9})}=20\,000', r'i_C(0^+)=-36+30=-6\,\mathrm{mA}', r'\frac{dv}{dt}(0^+)=-6\times10^5\ \mathrm{V/s}')),
   S(r'**Formula sheet (critical):** $v(0)=D_2^{\prime}$ and $\dfrac{dv}{dt}(0)=D_1^{\prime}-\alpha D_2^{\prime}$.',
     (r"D_2^{\prime}=90", r"D_1^{\prime}=-6\times10^5+20\,000(90)=1.2\times10^6", r'v=1.2\times10^6\,te^{-20\,000t}+90e^{-20\,000t}\ \mathrm{V}')),
   S(r'**(c)** $R=4.167\,\mathrm{k}$: $\alpha<\omega_0$, **underdamped**.',
     (r'\alpha=\frac{1}{2(4167)(10\times10^{-9})}=12\,000', r'\omega_d=\sqrt{20\,000^2-12\,000^2}=16\,000',
      r'i_C(0^+)=-21.6+30=8.4\,\mathrm{mA}', r'\frac{dv}{dt}(0^+)=8.4\times10^5\ \mathrm{V/s}')),
   S(r'**Formula sheet (underdamped):** $v(0)=B_1^{\prime}$ and $\dfrac{dv}{dt}(0)=-\alpha B_1^{\prime}+\omega_dB_2^{\prime}$.',
     (r'B_1^{\prime}=90', r'8.4\times10^5=-12\,000(90)+16\,000B_2^{\prime}', r'B_2^{\prime}=120',r'v=90e^{-12\,000t}\cos16\,000t+120e^{-12\,000t}\sin16\,000t\ \mathrm{V}')),
   S(r'**Review:** note 3, A (which shape) and B (natural response).')],
  r'(a) $70e^{-10\,000t}+20e^{-40\,000t}\,\mathrm{V}$ (b) $1.2\times10^6te^{-20\,000t}+90e^{-20\,000t}\,\mathrm{V}$ (c) $90e^{-12\,000t}\cos16\,000t+120e^{-12\,000t}\sin16\,000t\,\mathrm{V}$',
  cites=tb(336))
Q('P8.27: step response, capacitor starts charged',
  r'''The switch has been open for a long time and closes at $t=0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$30\,\mathrm{V}$"
R1 0,3 -> 3,3 "$800\,\Omega$"
C1 3,3 -> 3,0 "$6.25\,\mu\mathrm{F}$"
S1 3,3 -> 6,3 "$t=0$" action=close
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
''') + '\n\n' + parts(r'Find $i_o(0^+)$, $\dfrac{di_o}{dt}(0^+)$ and $i_o(\infty)$.', 'Find the shape and the roots.', r'Find $i_o(t)$ for $t\ge0$.'),
  [S(r'**Before:** $C$ is a gap and nothing flows, so $C$ charges to $30\,\mathrm{V}$. The inductor is disconnected.',
     r'V_0=30\,\mathrm{V},\qquad i_o(0^+)=I_0=0'),
   S(r'**Start slope (a):** right after closing, $L$ is across $C$, so $v_L=30\,\mathrm{V}$.', r'\frac{di_o}{dt}(0^+)=\frac{V_0}{L}=\frac{30}{25}=1.2\ \mathrm{A/s}'),
   S(r'**Final:** $L$ is a wire and shorts $C$, so all of $\dfrac{30}{800}$ goes through it.', r'X_f=i_o(\infty)=37.5\,\mathrm{mA}'),
   S(r'**Shape (b):** source + $800\,\Omega$ as a Norton, so $R=800\,\Omega$ is in parallel with $L$ and $C$. $\alpha>\omega_0$: overdamped.',
     (r'\alpha=\frac{1}{2(800)(6.25\times10^{-6})}=100', r'\omega_0=\frac{1}{\sqrt{25(6.25\times10^{-6})}}=80',r's_{1,2}=-100\pm\sqrt{100^2-80^2}=-40,\ -160\ \mathrm{rad/s}')),
   S(r'**Formula sheet (overdamped):** $i_o(0)=X_f+A_1^{\prime}+A_2^{\prime}$ and $\dfrac{di_o}{dt}(0)=s_1A_1^{\prime}+s_2A_2^{\prime}$ (in amps).',
     (r"A_1^{\prime}+A_2^{\prime}=0-0.0375", r"-40A_1^{\prime}-160A_2^{\prime}=1.2",r"A_1^{\prime}=-0.04,\ \ A_2^{\prime}=0.0025")),
   S(r'**Plug in (c).**', r'i_o(t)=37.5-40e^{-40t}+2.5e^{-160t}\ \mathrm{mA}'),
   S(r'**Review:** note 3, C (step response).')],
  r'(a) $0$, $1.2\,\mathrm{A/s}$, $37.5\,\mathrm{mA}$ (b) overdamped, $-40$ and $-160\,\mathrm{rad/s}$ (c) $37.5-40e^{-40t}+2.5e^{-160t}\,\mathrm{mA}$',
  cites=tb(338))
Q('P8.34: step response with stored energy (underdamped)',
  r'''A $1\,\mathrm{A}$ source is applied at $t=0$. At that instant the inductor current is $0.5\,\mathrm{A}$ (down) and the capacitor voltage is $40\,\mathrm{V}$ ($+$ at the top). $L=640\,\mathrm{mH}$.

''' + sch(r'''
I1 0,3 -> 0,0 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3 -> 6,3 -> 9,3
L1 3,3 -> 3,0 "$L$" i="$i_L$"
C1 6,3 -> 6,0 "$1\,\mu\mathrm{F}$" v="$v$"
R1 9,3 -> 9,0 "$500\,\Omega$"
wire 9,0 -> 0,0
''') + '\n\n' + parts(r'Find $i_L(\infty)$ and $\dfrac{di_L}{dt}(0^+)$.', r'Find $\alpha$, $\omega_0$, the shape and $\omega_d$.', r'Find $i_L(t)$ for $t\ge0$.'),
  [S(r'**Final (a):** $L$ is a wire and takes all the source current. The source arrow points **down**, so it pulls $1\,\mathrm{A}$ up through $L$, against $i_L$.',
     r'X_f=i_L(\infty)=-1\,\mathrm{A}'),
   S(r'**Start slope:** $L$ is across $C$, so $v_L=V_0$.', r'\frac{di_L}{dt}(0^+)=\frac{V_0}{L}=\frac{40}{0.64}=62.5\ \mathrm{A/s}'),
   S(r'**Shape (b):** $\alpha<\omega_0$, underdamped.',
     (r'\alpha=\frac{1}{2(500)(10^{-6})}=1000', r'\omega_0=\frac{1}{\sqrt{0.64(10^{-6})}}=1250',r'\omega_d=\sqrt{1250^2-1000^2}=750\ \mathrm{rad/s}')),
   S(r'**Formula sheet (underdamped):** $i_L(0)=X_f+B_1^{\prime}$ and $\dfrac{di_L}{dt}(0)=-\alpha B_1^{\prime}+\omega_dB_2^{\prime}$.',
     (r"B_1^{\prime}=0.5-(-1)=1.5", r"62.5=-1000(1.5)+750B_2^{\prime}", r"B_2^{\prime}=2.083")),
   S(r'**Plug in (c).**', r'i_L(t)=-1+1.5e^{-1000t}\cos750t+2.083e^{-1000t}\sin750t\ \mathrm{A}'),
   S(r'**Review:** note 3, C (step response).')],
  r'(a) $-1\,\mathrm{A}$, $62.5\,\mathrm{A/s}$ (b) $1000$, $1250$, underdamped, $750\,\mathrm{rad/s}$ (c) $-1+1.5e^{-1000t}\cos750t+2.083e^{-1000t}\sin750t\,\mathrm{A}$',
  cites=tb(338))

D.save()
