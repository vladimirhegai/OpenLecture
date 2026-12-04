r"""ELEC 221 Midterm 2 - Ch 6 (condensed exam version, 2026-11-20): inductors and capacitors.

Exam-day rewrite: what the exam asks -> one section per question type (rule, recipe, one worked example, traps)
-> cheat card. The long version (Try-its, extra examples) is ch6_full.py. Every number is checked with near().
"""
import math

from lib221 import Doc, S, cite, near, sch

E = math.exp
D = Doc('ch6', 'Midterm 2 · 1. Inductors and Capacitors', ['inductance', 'capacitance'])

# ------------------------------------------------------------------------------------------ numbers
# Lecture example (W6 p15-17, Nilsson Ex 6.1): L = 100 mH, i = 10 t e^{-5t}
i_pk = 10 * 0.2 * E(-1); w_pk = 0.5 * 0.1 * i_pk ** 2
near(i_pk, 0.7358); near(w_pk * 1e3, 27.07)
# DC: 12 V, 2 ohm, then L || 4 ohm (or C || 4 ohm)
near(12 / 2, 6); near(12 * 4 / 6, 8); near(0.5 * 10e-6 * 64 * 1e6, 320)
# AP 6.4: 48 mH (i1(0) = -0.6) || 24 mH (i2(0) = 0.2), v = 0.1 e^{-25t}
near(48 * 24 / 72, 16); k = 0.1 / 25
i1f, i2f = k / 0.048 - 0.6, k / 0.024 + 0.2; near(i1f, -0.51667); near(i2f, 0.36667)
w0 = 0.5 * 0.048 * 0.6 ** 2 + 0.5 * 0.024 * 0.2 ** 2
wt = 0.5 * 0.048 * i1f ** 2 + 0.5 * 0.024 * i2f ** 2
wdel = -(0.1 * (-0.15) / 25 + 0.1 * (-0.25) / 50)          # energy into the rest of the circuit
near(w0 * 1e3, 9.12); near(wt * 1e3, 8.02); near(wdel * 1e3, 1.10); near(w0 - wt, wdel)

# ==================================================================================================== intro
D.P(r'**Note 1 of 3 · short exam version.** Textbook 6.1–6.3.')
D.P(r'The exam asks three kinds of questions here:')
D.L([r'**Given $i(t)$ or $v(t)$ of one $L$ or $C$:** find the other one, the power, the energy. → **A**',
     r'**DC and "what can\'t jump":** used to start every question in notes 2 and 3. → **B**',
     r'**Several $L$s or $C$s:** combine them with their starting values, and track the energy. → **C**'])
D.CO('info', r'None of this note is on the formula sheet. **Memorize the cheat card at the bottom.**')

# ==================================================================================================== A
D.H('A · One element: $v$, $i$, power, energy', cites=cite('W6', 11, 25))
D.P(r'An inductor\'s voltage depends on how **fast** its current changes. A capacitor is the same with $v$ and $i$ swapped.')
D.T(['', 'Inductor $L$', 'Capacitor $C$'],
    [['Derivative', r'$v=L\dfrac{di}{dt}$', r'$i=C\dfrac{dv}{dt}$'],
     ['Integral', r'$i=\dfrac1L\displaystyle\int_{t_0}^{t}v\,d\tau+i(t_0)$', r'$v=\dfrac1C\displaystyle\int_{t_0}^{t}i\,d\tau+v(t_0)$'],
     ['Power', r'$p=vi$', r'$p=vi$'],
     ['Energy', r'$w=\tfrac12Li^2$', r'$w=\tfrac12Cv^2$']])
D.P(r'**Recipe:**')
D.L([r'**Given $i$, want $v$** (inductor): differentiate, multiply by $L$.',
     r'**Given $v$, want $i$** (inductor): integrate, divide by $L$, **add the starting current**.',
     r'**Power:** $p=vi$. Positive = absorbing (storing). Negative = delivering.',
     r'**Max energy:** $w=\frac12Li^2$ is biggest when $|i|$ is biggest, so set $\dfrac{di}{dt}=0$ (that is where $v=0$).'], ordered=True)
D.EX('★ Lecture example: inductor, all parts',
     r'''The current in a $100\,\mathrm{mH}$ inductor is $i=10te^{-5t}\ \mathrm{A}$ for $t\ge0$ (passive sign convention). Find $v(t)$, $p(t)$, and the maximum stored energy.''',
     [S(r'**$v$:** differentiate with the product rule, then multiply by $L=0.1$.',
        (r'\frac{di}{dt}=10e^{-5t}(1-5t)', r'v=0.1\cdot10e^{-5t}(1-5t)=e^{-5t}(1-5t)\ \mathrm{V}')),
      S(r'**$p=vi$.**', r'p=e^{-5t}(1-5t)\cdot10te^{-5t}=10t(1-5t)e^{-10t}\ \mathrm{W}'),
      S(r'**Max energy:** $\dfrac{di}{dt}=0$ when $1-5t=0$.',
        (r't=0.2\,\mathrm{s},\qquad i=10(0.2)e^{-1}=0.736\,\mathrm{A}', r'w_{\max}=\tfrac12(0.1)(0.736)^2=27.1\,\mathrm{mJ}'))],
     r'$v=e^{-5t}(1-5t)\,\mathrm{V}$, $p=10t(1-5t)e^{-10t}\,\mathrm{W}$, $w_{\max}=27.1\,\mathrm{mJ}$ at $t=0.2\,\mathrm{s}$',
     cites=cite('W6', 15, 17))
D.CO('reminder', r'''**Product rule** (in almost every Ch 6 question):

$$
\frac{d}{dt}\left(te^{-at}\right)=e^{-at}(1-at)
$$''')
D.CO('warning', r'''**Traps**

- **Sign:** $v=+L\dfrac{di}{dt}$ only if $i$ enters the $+$ end of $v$. Otherwise put a minus.
- **Integral:** don't forget $+\,i(t_0)$. After a voltage pulse ends, the current **stays** where it got to; it does not drop back to $0$.''')

# ---- A+ pulse charts ------------------------------------------------------------------------------
D.H('Pulse charts (piecewise $v$ or $i$)', level=2, cites=cite('T6', 1))
D.P(r'The question gives a graph of $v(t)$ or $i(t)$ made of flat pieces. Do the integral **one piece at a time**:')
D.L([r'**Split** time at every corner of the chart.',
     r'**Integrate** each piece: constant $v$ on an inductor (or constant $i$ on a capacitor) gives a straight-line ramp.',
     r'**Hand off:** the end value of one piece is the start value of the next.',
     r'**After the pulse** (input $=0$) the value **stays** where it got to. It does not go back to $0$.'], ordered=True)
D.EX('★ Tutorial 6 Q1: voltage pulse on an inductor',
     r'A $200\,\mu\mathrm{H}$ inductor gets $v=5\,\mathrm{mV}$ for $0\le t\le2\,\mathrm{ms}$, then $v=0$. The current starts at $0$. Find $i(t)$.',
     [S(r'**Piece 1** ($0\le t\le2\,\mathrm{ms}$): constant $v$, so $i$ ramps up.', r'i=\frac{1}{200\times10^{-6}}\int_0^t5\times10^{-3}\,d\tau+0=25t\ \mathrm{A}'),
      S(r'**Hand off** at $2\,\mathrm{ms}$.', r'i(2\,\mathrm{ms})=25(0.002)=50\,\mathrm{mA}'),
      S(r'**Piece 2** ($t\ge2\,\mathrm{ms}$): $v=0$, nothing is added.', r'i=50\,\mathrm{mA}')],
     r'$i=25t\,\mathrm{A}$ up to $2\,\mathrm{ms}$, then flat at $50\,\mathrm{mA}$', cites=cite('T6', 1))
D.GRAPH(['title "Current pulse into a $0.5\\,\\mu\\mathrm{F}$ capacitor"', 'x 0 4 label="$t$ (ms)"', 'y -1.5 2.5 label="$i$ (mA)"',
         'curve "if(x<1, 2, if(x<3, -1, 0))" color=1 label="$i$"', 'hline "0"'],
         intro=r'**Capacitor version.** A $0.5\,\mu\mathrm{F}$ capacitor starts at $0\,\mathrm{V}$ and gets this current. What is $v$ at $1\,\mathrm{ms}$ and $3\,\mathrm{ms}$, and when is it delivering power?')
D.EQ(r'\begin{gathered}v(1\,\mathrm{ms})=\frac{(2\times10^{-3})(10^{-3})}{0.5\times10^{-6}}+0=4\,\mathrm{V} \\ v(3\,\mathrm{ms})=4+\frac{(-10^{-3})(2\times10^{-3})}{0.5\times10^{-6}}=0\,\mathrm{V}\end{gathered}')
D.P(r'Constant current, so each piece is just (current × time) / $C$ added to the start. **Delivering** means $p=vi<0$: for $1<t<3\,\mathrm{ms}$, $v>0$ but $i<0$.')

# ==================================================================================================== B
D.H('B · DC and what can\'t jump', cites=cite('W6', 14))
D.P(r'You use these two rules to **start** every RL, RC and RLC question.')
D.T(['Rule', 'Inductor', 'Capacitor'],
    [['After a long time (DC)', r'a **wire** ($v=0$)', r'a **gap** ($i=0$)'],
     [r'Can\'t jump at the switch', r'$i_L(0^+)=i_L(0^-)$', r'$v_C(0^+)=v_C(0^-)$']])
D.P(r'**Example.** $12\,\mathrm{V}$ source, $2\,\Omega$ in series, then $L$ in parallel with $4\,\Omega$. At DC the inductor is a wire, so it shorts the $4\,\Omega$:')
D.EQ(r'i_L=\frac{12}{2}=6\,\mathrm{A}')
D.P(r'Swap $L$ for a $10\,\mu\mathrm{F}$ capacitor: it is a gap, so it gets the $4\,\Omega$ divider voltage.')
D.EQ(r'v_C=12\cdot\frac{4}{2+4}=8\,\mathrm{V},\qquad w_C=\tfrac12(10\times10^{-6})(8)^2=320\,\mu\mathrm{J}')
D.CO('tip', r'A wire (an inductor at DC) in parallel with resistors takes **all** the current. Those resistors get $0\,\mathrm{A}$.')

# ==================================================================================================== C
D.H('C · Several $L$s or $C$s', cites=cite('W6', 30, 38))
D.P(r'Inductors combine like resistors. Capacitors combine the opposite way.')
D.T(['', 'Inductors', 'Capacitors'],
    [['Series', r'$L_1+L_2$', r'$\dfrac{C_1C_2}{C_1+C_2}$'],
     ['Parallel', r'$\dfrac{L_1L_2}{L_1+L_2}$', r'$C_1+C_2$'],
     ['Starting value', r'parallel: **add** the $i(0)$s', r'series: **add** the $v(0)$s']])
D.P(r'**Recipe for "find each branch":**')
D.L([r'**Combine** into $L_{eq}$ (or $C_{eq}$) and add the starting values.',
     r'**Integrate** the given $v$ (or $i$) once. You reuse this number for every branch.',
     r'**Each branch:** same integral, its own $L$ (or $C$), its own start.',
     r'**Energy:** trapped $=\sum\frac12L_ki_k(\infty)^2$, delivered $=$ initial $-$ trapped.'], ordered=True)
D.EX('★ AP 6.4: two inductors in parallel, plus energy',
     r'''At $t=0$, $i_1(0)=-0.6\,\mathrm{A}$ and $i_2(0)=0.2\,\mathrm{A}$. For $t\ge0$ the voltage is $v=0.1e^{-25t}\ \mathrm{V}$.

''' + sch(r'''
X1 0,3 -> 0,0 "rest of circuit" i="$i$" i_rev
wire 0,3 -> 6,3
L1 3,3 -> 3,0 "$48\,\mathrm{mH}$" i="$i_1$" v="$v$"
L2 6,3 -> 6,0 "$24\,\mathrm{mH}$" i="$i_2$"
wire 6,0 -> 0,0
''') + r'''

Find $L_{eq}$, $i(t)$, $i_1(t)$, $i_2(t)$, and the energy trapped in the inductors.''',
     [S(r'**Combine.**', (r'L_{eq}=\frac{48\cdot24}{72}=16\,\mathrm{mH}', r'i(0)=-0.6+0.2=-0.4\,\mathrm{A}')),
      S(r'**Integrate** $v$ once.', r'\int_0^t0.1e^{-25\tau}\,d\tau=0.004\left(1-e^{-25t}\right)'),
      S(r'**Total**, then **each branch** (own $L$, own start).',
        (r'i=\frac{0.004}{0.016}\left(1-e^{-25t}\right)-0.4=-0.15-0.25e^{-25t}\ \mathrm{A}',
         r'i_1=\frac{0.004}{0.048}\left(1-e^{-25t}\right)-0.6=-0.517-0.083e^{-25t}\ \mathrm{A}',
         r'i_2=\frac{0.004}{0.024}\left(1-e^{-25t}\right)+0.2=0.367-0.167e^{-25t}\ \mathrm{A}')),
      S(r'**Energy.** Initial, then trapped (the $t\to\infty$ currents $-0.517$ and $0.367\,\mathrm{A}$).',
        (r'w(0)=\tfrac12(0.048)(0.6)^2+\tfrac12(0.024)(0.2)^2=9.12\,\mathrm{mJ}',
         r'w_{\text{trapped}}=\tfrac12(0.048)(0.517)^2+\tfrac12(0.024)(0.367)^2=8.02\,\mathrm{mJ}',
         r'w_{\text{delivered}}=9.12-8.02=1.10\,\mathrm{mJ}'))],
     r'$L_{eq}=16\,\mathrm{mH}$, $i=-0.15-0.25e^{-25t}\,\mathrm{A}$, $i_1=-0.517-0.083e^{-25t}\,\mathrm{A}$, $i_2=0.367-0.167e^{-25t}\,\mathrm{A}$, trapped $8.02\,\mathrm{mJ}$',
     cites=cite('AP6', 2))
D.CO('warning', r'**Trap:** check $i_1+i_2=i$ at the end. If it doesn\'t add up, a starting value is missing.')

# ==================================================================================================== cheat card
D.H('Cheat card')
D.T(['', 'Inductor $L$', 'Capacitor $C$'],
    [['Rule', r'$v=L\dfrac{di}{dt}$', r'$i=C\dfrac{dv}{dt}$'],
     ['Integral', r'$i=\dfrac1L\displaystyle\int v\,d\tau+i(t_0)$', r'$v=\dfrac1C\displaystyle\int i\,d\tau+v(t_0)$'],
     ['Energy', r'$\tfrac12Li^2$', r'$\tfrac12Cv^2$'],
     ['Max energy', r'where $\dfrac{di}{dt}=0$', r'where $\dfrac{dv}{dt}=0$'],
     ['Pulse chart', r'piece by piece; constant $v$ → $i$ ramps', r'constant $i$ → $v$ ramps; holds after'],
     ['DC', 'wire', 'gap'],
     ['Can\'t jump', r'$i_L$', r'$v_C$'],
     ['Series', r'$L_1+L_2$', r'$\dfrac{C_1C_2}{C_1+C_2}$, add $v(0)$s'],
     ['Parallel', r'$\dfrac{L_1L_2}{L_1+L_2}$, add $i(0)$s', r'$C_1+C_2$']])

D.save()
