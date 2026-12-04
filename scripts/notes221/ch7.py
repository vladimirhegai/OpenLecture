r"""ELEC 221 Midterm 2 - Ch 7 (condensed exam version, 2026-11-20): first-order RL and RC circuits.

Exam-day rewrite: one formula-sheet recipe (Before, After, tau, Plug in, Other) -> natural, step + Thevenin,
dependent source, sequential -> cheat card. The long version is ch7_full.py. Numbers checked with near().
"""
import math

from lib221 import Doc, S, cite, near, sch

E = math.exp
D = Doc('ch7', 'Midterm 2 · 2. RL and RC Circuits', ['rl_circuits', 'rc_circuits', 'transient_response'])


def par(*r):
    return 1 / sum(1 / x for x in r)


# ------------------------------------------------------------------------------------------ numbers
# RL natural: Eren W7 p9 (Nilsson 7.1)
near(2 + par(10, 40), 10); near(2 / 10, 0.2); near(0.5 * 2 * 20 ** 2, 400); near(160 ** 2 / 10 / 10, 256)
# RC step: Eren W7 p25 (Nilsson 7.6)
near(40 * 60 / 80, 30); near(-75 * 160 / 200, -60); near(8e3 + par(160e3, 40e3), 40e3); near(40e3 * 0.25e-6, 0.01)
near(0.25e-6 * 90 * 100 * 1e3, 2.25)
# Dependent source (own): 12 V, 4 ohm, a: 4 ohm (i_x) and CCCS 0.5 i_x, L = 1 H
voc = 12 / 2.5; near(voc, 4.8); near(voc / 3, 1.6); near(1 / 1.6, 0.625)
# Sequential: Eren W8 p6 (Nilsson 7.11)
Ra = par(12, par(6, 3)); near(60 * Ra / (4 + Ra), 18); near(par(18, 9), 6); near(0.15 / 6, 0.025)
i35 = 6 * E(-40 * 0.035); near(i35, 1.4796); near(0.15 / 9, 1 / 60)

SHEET = r'''**Formula sheet: RL/RC circuits**

$$
x(t)=x_f+\big[x(t_0)-x_f\big]e^{-(t-t_0)/\tau}
$$

RL circuit: $\tau=L/R$. RC circuit: $\tau=RC$.'''

# ==================================================================================================== intro
D.P(r'**Note 2 of 3 · short exam version.** Textbook 7.1–7.5. This is the biggest part of the midterm.')
D.P(r'Every question looks the same: a switch flips in a circuit with **one** $L$ or **one** $C$, and you find $i_L(t)$ or $v_C(t)$. The formula sheet gives you the answer\'s shape:')
D.CO('reminder', SHEET)
D.P(r'So you only need **three numbers**: where it starts $x(t_0)$, where it ends $x_f$, and how fast $\tau$.')
D.L([r'**Natural response:** no source after the switch, so $x_f=0$. → **B**',
     r'**Step response:** a source is still there, so $x_f\ne0$. Messy circuit? Thévenin first. → **C**',
     r'**Dependent source:** only $R_{Th}$ changes. → **D**',
     r'**Two switch times:** do it twice. → **E**'])

# ==================================================================================================== A
D.H('A · The recipe (every question)', cites=cite('B7', 9))
D.P(r'Always work with $x=i_L$ (RL) or $x=v_C$ (RC): those are the two that can\'t jump. Get everything else from $x$ at the end.')
D.L([r'**Before** ($t<0$, DC): $L$ = wire, $C$ = gap. Solve for $x(0^-)$. It carries over: $x(t_0)=x(0^+)=x(0^-)$.',
     r'**After** ($t\to\infty$, DC again, new circuit): $L$ = wire, $C$ = gap. Solve for $x_f$.',
     r'**$\tau$** (formula sheet): turn sources off (voltage source → wire, current source → gap), find the $R$ seen from the $L$ or $C$. Then $\tau=L/R$ or $\tau=RC$.',
     r'**Plug in** the formula sheet line.',
     r'**Other:** any other $i$ or $v$ comes from $x$: $v_L=L\dfrac{di_L}{dt}$, $i_C=C\dfrac{dv_C}{dt}$, Ohm\'s law, KCL.'], ordered=True)
D.CO('warning', r'''**Traps**

- Only $i_L$ and $v_C$ are continuous. A resistor current **can** jump at $t=0$, so never find it by "before = after". Get it from $x(0^+)$.
- $\tau$ uses the circuit **after** the switch.
- Check the arrow directions: a current that flows against the drawn arrow is negative.''')

# ==================================================================================================== B
D.H('B · Natural response ($x_f=0$)', cites=cite('E7', 9))
D.P(r'No source after the switch, so the stored energy burns off in the resistors and $x$ decays to $0$:')
D.EQ(r'x(t)=x(0)\,e^{-t/\tau}')
D.EX('★ Lecture example: RL natural response and energy',
     r'''The switch has been closed for a long time and opens at $t=0$.

''' + sch(r'''
I1 0,0 -> 0,3 "$20\,\mathrm{A}$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$0.1\,\Omega$"
S1 3,3 -> 6,3 "$t=0$" state=closed action=open
L1 6,3 -> 6,0 "$2\,\mathrm{H}$" i="$i_L$"
R2 6,3 -> 9,3 "$2\,\Omega$"
R3 9,3 -> 9,0 "$10\,\Omega$"
wire 9,3 -> 12,3
R4 12,3 -> 12,0 "$40\,\Omega$" i="$i_o$" v="$v_o$"
wire 12,0 -> 0,0
ground 0,0
''') + r'''

Find (a) $i_L(t)$, (b) $v_o(t)$, (c) the percentage of the inductor's starting energy that ends up in the $10\,\Omega$.''',
     [S(r'**Before:** $L$ is a wire, so it shorts every resistor. All $20\,\mathrm{A}$ goes through it.', r'i_L(0)=20\,\mathrm{A}'),
      S(r'**After:** no source on the inductor\'s side.', r'x_f=0'),
      S(r'**$\tau$ (formula sheet $L/R$):** the inductor sees $2+10\parallel40$.', (r'R=2+8=10\,\Omega', r'\tau=\frac{2}{10}=0.2\,\mathrm{s}')),
      S(r'**Plug in (a).**', r'i_L(t)=0+(20-0)e^{-t/0.2}=20e^{-5t}\ \mathrm{A}'),
      S(r'**Other (b):** $i_L$ comes back up through $10\parallel40$. The $40\,\Omega$ takes $\frac{10}{50}$ of it, against the $i_o$ arrow.',
        (r'i_o=-\frac{10}{50}i_L=-4e^{-5t}\ \mathrm{A}', r'v_o=40i_o=-160e^{-5t}\ \mathrm{V}')),
      S(r'**Energy (c):** $v_o$ is also across the $10\,\Omega$. Integrate its power with the shortcut $\int_0^\infty Ae^{-at}dt=\frac Aa$.',
        (r'w(0)=\tfrac12(2)(20)^2=400\,\mathrm{J}', r'w_{10\Omega}=\int_0^\infty\frac{(160e^{-5t})^2}{10}dt=\frac{2560}{10}=256\,\mathrm{J}', r'\frac{256}{400}=64\%'))],
     r'(a) $20e^{-5t}\,\mathrm{A}$ (b) $-160e^{-5t}\,\mathrm{V}$ (c) $64\%$', cites=cite('E7', 9))
D.CO('tip', r'''**Energy shortcuts**

- Power goes as $e^{-2t/\tau}$ (it has $i^2$ or $v^2$). Don't forget the 2.
- Only **one** resistor? By time $t$ it has taken $w(0)\left(1-e^{-2t/\tau}\right)$.''')

# ==================================================================================================== C
D.H('C · Step response + Thévenin', cites=cite('E7', 25))
D.P(r'A source is still connected after the switch, so $x$ settles at a new value $x_f$. Same recipe; the **After** step now has a real circuit to solve.')
D.P(r'If the circuit around the $L$ or $C$ is messy, replace it by its **Thévenin** equivalent first. Then:')
D.EQ(r'x_f=V_{Th}\ (\text{RC}),\qquad x_f=\frac{V_{Th}}{R_{Th}}\ (\text{RL}),\qquad \tau=R_{Th}C\ \text{ or }\ \frac{L}{R_{Th}}')
D.EX('★ Lecture example: RC step response',
     r'''The switch has been in position 1 for a long time. At $t=0$ it moves to position 2.

''' + sch(r'''
V1 0,3 -> 0,0 "$40\,\mathrm{V}$"
R1 0,3 -> 3,3 "$20\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$60\,\mathrm{k\Omega}$"
S1 3,3 -> 5,3 "$1$" state=closed action=open
C1 5,3 -> 5,0 "$0.25\,\mu\mathrm{F}$" v="$v_o$"
S2 5,3 -> 7,3 "$2$" action=close
R3 10,3 -> 7,3 "$8\,\mathrm{k\Omega}$" i="$i_o$"
R4 10,3 -> 10,0 "$160\,\mathrm{k\Omega}$"
R5 10,3 -> 13,3 "$40\,\mathrm{k\Omega}$"
V2 13,0 -> 13,3 "$75\,\mathrm{V}$"
wire 13,0 -> 0,0
label 10,3 "$B$" above
ground 0,0
''') + r'''

Find (a) $v_o(t)$ and (b) $i_o(t)$.''',
     [S(r'**Before:** $C$ is a gap; divider.', r'v_o(0)=40\cdot\frac{60}{20+60}=30\,\mathrm{V}'),
      S(r'**After:** $C$ is a gap, so no current in the $8\,\mathrm{k}$ and $v_o=v_B$. The $75\,\mathrm{V}$ has its $+$ at the bottom, so it is negative.',
        r'x_f=V_{Th}=-75\cdot\frac{160}{160+40}=-60\,\mathrm{V}'),
      S(r'**$\tau$ (formula sheet $RC$):** source off; $8\,\mathrm{k}$ plus $160\,\mathrm{k}\parallel40\,\mathrm{k}$.',
        (r'R_{Th}=8+32=40\,\mathrm{k\Omega}', r'\tau=(40\times10^3)(0.25\times10^{-6})=10\,\mathrm{ms}')),
      S(r'**Plug in (a).**', (r'v_o(t)=-60+\big[30-(-60)\big]e^{-t/0.01}', r'v_o(t)=-60+90e^{-100t}\ \mathrm{V}')),
      S(r'**Other (b):** $i_o$ flows into the $+$ end of $C$, so $i_o=C\dfrac{dv_o}{dt}$.', r'i_o=0.25\times10^{-6}(-9000e^{-100t})=-2.25e^{-100t}\ \mathrm{mA}')],
     r'(a) $-60+90e^{-100t}\,\mathrm{V}$ (b) $-2.25e^{-100t}\,\mathrm{mA}$', cites=cite('E7', 25))

# ==================================================================================================== D
D.H('D · Dependent source: only $R_{Th}$ changes')
D.P(r'Keep the dependent source **on** (it never gets turned off). Find $R_{Th}$ seen by the $L$ or $C$:')
D.L([r'**Independent source too:** $R_{Th}=\dfrac{V_{oc}}{I_{sc}}$ (open-circuit voltage over short-circuit current).',
     r'**Only dependent sources:** connect a test source, $R_{Th}=\dfrac{V_{test}}{I_{test}}$.'])
D.EX('Own example: RL step with a dependent source',
     r'''The inductor has no current before the switch closes at $t=0$. The diamond is a current source $0.5\,i_x$ pointing down; $i_x$ is the current down the middle $4\,\Omega$.

''' + sch(r'''
V1 0,3 -> 0,0 "$12\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$"
R2 3,3 -> 3,0 "$4\,\Omega$" i="$i_x$"
wire 3,3 -> 6,3
G1 6,3 -> 6,0 "$0.5\,i_x$"
wire 6,3 -> 8,3
S1 8,3 -> 10,3 "$t=0$" action=close
L1 10,3 -> 10,0 "$1\,\mathrm{H}$" i="$i_L$"
wire 10,0 -> 0,0
label 3,3 "$a$" above
ground 0,0
''') + r'''

Find $i_L(t)$.''',
     [S(r'**$V_{oc}$** (inductor removed). Node $a$ at $v$, so $i_x=\frac v4$. KCL at $a$:',
        (r'\frac{12-v}{4}=\frac v4+0.5\cdot\frac v4', r'V_{oc}=4.8\,\mathrm{V}')),
      S(r'**$I_{sc}$** (wire from $a$ to ground): $v=0$, so $i_x=0$ and the diamond is off.', r'I_{sc}=\frac{12}{4}=3\,\mathrm{A}'),
      S(r'**$R_{Th}$, then $\tau$ (formula sheet $L/R$).**', (r'R_{Th}=\frac{4.8}{3}=1.6\,\Omega', r'\tau=\frac{1}{1.6}=0.625\,\mathrm{s}')),
      S(r'**After:** at DC the inductor **is** the short, so $x_f=I_{sc}$.', r'x_f=3\,\mathrm{A}'),
      S(r'**Plug in** (starts at $0$).', r'i_L(t)=3+(0-3)e^{-1.6t}=3-3e^{-1.6t}\ \mathrm{A}')],
     r'$i_L=3-3e^{-1.6t}\,\mathrm{A}$')

# ==================================================================================================== E
D.H('E · Sequential switching', cites=cite('E8', 4))
D.P(r'Two switches flip at different times. Solve one time window at a time:')
D.L([r'**Window 1** ($0\le t\le t_1$): the normal recipe.',
     r'**Hand-off:** plug $t_1$ into window 1. That is the start of window 2 ($i_L$, $v_C$ can\'t jump).',
     r'**Window 2** ($t\ge t_1$): new circuit, new $x_f$ and $\tau$. Use $t_0=t_1$ in the formula sheet line.'], ordered=True)
D.EQ(r'x(t)=x_f+\big[x(t_1)-x_f\big]e^{-(t-t_1)/\tau_2},\qquad t\ge t_1')
D.EX('★ Lecture example: two switches, one inductor',
     r'''Both switches have been closed for a long time. Switch 1 opens at $t=0$. Switch 2 opens at $t=35\,\mathrm{ms}$.

''' + sch(r'''
V1 0,3 -> 0,0 "$60\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$"
R2 3,3 -> 3,0 "$12\,\Omega$"
S1 3,3 -> 6,3 "$t=0$" state=closed action=open
R3 6,3 -> 6,0 "$6\,\Omega$"
R4 6,3 -> 9,3 "$3\,\Omega$"
L1 9,3 -> 9,0 "$150\,\mathrm{mH}$" i="$i_L$" v="$v_L$"
S2 9,3 -> 12,3 "$t=35\,\mathrm{ms}$" state=closed action=open
R5 12,3 -> 12,0 "$18\,\Omega$"
wire 12,0 -> 0,0
label 3,3 "$a$" above
ground 0,0
''') + r'''

Find $i_L(t)$ for (a) $0\le t\le35\,\mathrm{ms}$ and (b) $t\ge35\,\mathrm{ms}$.''',
     [S(r'**Before:** $L$ is a wire, so the $18\,\Omega$ is shorted and the $3\,\Omega$ goes to ground. Right of switch 1: $6\parallel3=2\,\Omega$. Node $a$ sees $12\parallel2=\frac{12}{7}\,\Omega$.',
        (r'v_a=60\cdot\frac{12/7}{4+12/7}=18\,\mathrm{V}', r'i_L(0)=\frac{18}{3}=6\,\mathrm{A}')),
      S(r'**Window 1:** no source, so $x_f=0$. $L$ sees $18\parallel(3+6)$.', (r'R=18\parallel9=6\,\Omega,\qquad\tau_1=\frac{0.15}{6}=25\,\mathrm{ms}', r'i_L=6e^{-40t}\ \mathrm{A}')),
      S(r'**Hand-off** at $35\,\mathrm{ms}$.', r'i_L(0.035)=6e^{-1.4}=' + f'{i35:.3f}' + r'\,\mathrm{A}'),
      S(r'**Window 2:** switch 2 open too, only $3+6\,\Omega$ left. Restart the clock at $t_0=35\,\mathrm{ms}$.',
        (r'\tau_2=\frac{0.15}{9}=16.7\,\mathrm{ms}', r'i_L=' + f'{i35:.2f}' + r'\,e^{-60(t-0.035)}\ \mathrm{A}'))],
     r'(a) $6e^{-40t}\,\mathrm{A}$ (b) $' + f'{i35:.2f}' + r'\,e^{-60(t-0.035)}\,\mathrm{A}$', cites=cite('E8', 6))
D.CO('warning', r'**Trap:** in window 2 write $e^{-(t-t_1)/\tau_2}$, not $e^{-t/\tau_2}$.')

# ==================================================================================================== cheat card
D.H('Cheat card')
D.T(['Step', 'What to do'],
    [['Before', r'$L$ = wire, $C$ = gap → $x(t_0)$ ($i_L$ or $v_C$)'],
     ['After', r'new circuit, $L$ = wire, $C$ = gap → $x_f$ ($0$ if no source)'],
     [r'$\tau$', r'sources off, $R$ seen by $L$/$C$ → $L/R$ or $RC$'],
     ['Plug in', r'$x_f+[x(t_0)-x_f]e^{-(t-t_0)/\tau}$'],
     ['Other', r'$v_L=L\frac{di_L}{dt}$, $i_C=C\frac{dv_C}{dt}$, Ohm, KCL'],
     ['Dependent source', r'keep it on; $R_{Th}=V_{oc}/I_{sc}$ or test source'],
     ['Second switch', r'hand-off value, new $\tau$, $t_0=t_1$'],
     ['Energy', r'$\int_0^\infty Ae^{-at}dt=\frac Aa$; one resistor: $w(0)(1-e^{-2t/\tau})$']])

D.save()
