r"""ELEC 221 Midterm 2 - Ch 8 (condensed exam version, 2026-11-20): parallel RLC only (8.1-8.3).

Exam-day rewrite: formula sheet -> 5-step recipe -> start values + constants tables -> one natural example, one step
example -> cheat card. The long version is ch8_full.py. Numbers checked with near() and against the ODE.
"""
import math

from lib221 import Doc, S, cite, near, sch

E, SQ = math.exp, math.sqrt
D = Doc('ch8', 'Midterm 2 · 3. Parallel RLC Circuits', ['rlc_circuits', 'second_order_response'])


def solve(alpha, w0, x0, dx0, xf=0.0):
    d = alpha ** 2 - w0 ** 2
    if abs(d) < 1e-9 * w0 ** 2:
        D2 = x0 - xf; D1 = dx0 + alpha * D2
        return 'crit', (D1, D2), lambda t: xf + (D1 * t + D2) * E(-alpha * t)
    if d > 0:
        s1, s2 = -alpha + SQ(d), -alpha - SQ(d)
        A2 = (dx0 - s1 * (x0 - xf)) / (s2 - s1); A1 = x0 - xf - A2
        return 'over', (s1, s2, A1, A2), lambda t: xf + A1 * E(s1 * t) + A2 * E(s2 * t)
    wd = SQ(-d); B1 = x0 - xf; B2 = (dx0 + alpha * B1) / wd
    return 'under', (wd, B1, B2), lambda t: xf + E(-alpha * t) * (B1 * math.cos(wd * t) + B2 * math.sin(wd * t))


def ode_ok(f, alpha, w0, xf, ts=(1e-5, 3e-4, 1e-3)):
    for t in ts:
        h = 1e-4 / max(alpha, w0)
        d1 = (f(t + h) - f(t - h)) / (2 * h); d2 = (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2
        res = d2 + 2 * alpha * d1 + w0 ** 2 * (f(t) - xf)
        assert abs(res) <= 1e-3 * (abs(d2) + abs(2 * alpha * d1) + abs(w0 ** 2 * (f(t) - xf))) + 1e-6, res


# ------------------------------------------------------------------------------------------ numbers
# Shapes: Eren W8 p13 (Nilsson 8.1): L = 50 mH, C = 0.2 uF
C1 = 0.2e-6; w01 = 1 / SQ(0.05 * C1); near(w01, 1e4)
near(1 / (2 * 200 * C1), 12500); near(1 / (2 * 312.5 * C1), 8000); near(SQ(1e8 - 8000 ** 2), 6000)
near(1 / (2 * 250 * C1), 1e4); near(0.5 * SQ(0.05 / C1), 250)
# Natural, overdamped: Eren W8 p16 (Nilsson 8.2): R = 200, V0 = 12, I0 = 30 mA
dv = -(30e-3 + 12 / 200) / C1; near(dv, -450000)
case, (s1, s2, A1, A2), f = solve(12500, w01, 12, dv); assert case == 'over'
near(s1, -5000); near(s2, -20000); near(A1, -14); near(A2, 26); ode_ok(f, 12500, w01, 0)
# Step, underdamped with stored energy: AP 8.6: I = 2 A, I0 = 1 A, V0 = 50 V, R = 12.5, L = 25 mH, C = 62.5 uF
C86 = 62.5e-6; near(1 / (2 * 12.5 * C86), 640); near(1 / SQ(0.025 * C86), 800)
case, (wd86, B186, B286), f86 = solve(640, 800, 1, 50 / 0.025, xf=2)
assert case == 'under'; near(wd86, 480); near(B186, -1); near(B286, 2.8333); ode_ok(f86, 640, 800, 2, ts=(1e-4, 1e-3, 3e-3))
near(50 / 12.5, 4); near(2 - 4 - 1, -3)

SHEET = r'''**Formula sheet: parallel RLC circuits**

$$
\begin{aligned}x(t)&=X_f+A_1^{\prime}e^{s_1t}+A_2^{\prime}e^{s_2t}&&\text{(overdamped)}\\x(t)&=X_f+B_1^{\prime}e^{-\alpha t}\cos\omega_dt+B_2^{\prime}e^{-\alpha t}\sin\omega_dt&&\text{(underdamped)}\\x(t)&=X_f+D_1^{\prime}te^{-\alpha t}+D_2^{\prime}e^{-\alpha t}&&\text{(critically damped)}\end{aligned}
$$

$$
s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}\qquad\omega_d=\sqrt{\omega_0^2-\alpha^2}\qquad\alpha=\frac{1}{2RC},\ \ \omega_0=\frac{1}{\sqrt{LC}}
$$'''

# ==================================================================================================== intro
D.P(r'**Note 3 of 3 · short exam version.** Textbook 8.1–8.3: **parallel** RLC only (series RLC is not on the midterm).')
D.P(r'$R$, $L$ and $C$ all sit between the same two nodes, so they share one voltage $v$. The exam asks for:')
D.L([r'**Natural response:** no source, find $v(t)$. Here $X_f=0$.',
     r'**Step response:** a DC current source $I$ is switched in, find $i_L(t)$. Here $X_f=I$.'])
D.P(r'Both use the formula sheet below. The only work is finding **which shape** and the **two constants**.')
D.CO('reminder', SHEET)

# ==================================================================================================== A
D.H('A · The recipe (every question)', cites=cite('E8', 13))
D.L([r'**Shape:** compute $\alpha=\dfrac{1}{2RC}$ and $\omega_0=\dfrac{1}{\sqrt{LC}}$ (sheet). Compare them.',
     r'**Final value $X_f$:** natural → $0$. Step → the inductor is a wire at DC and takes the whole source: $X_f=I$.',
     r'**Two start values:** $x(0^+)$ and its slope $\dfrac{dx}{dt}(0^+)$ (table B below).',
     r'**Constants:** two equations from table C below.',
     r'**Plug in** the sheet line for your shape.'], ordered=True)
D.T(['Compare', 'Shape', 'Roots'],
    [[r'$\alpha>\omega_0$', 'overdamped', r'two real: $s_1,s_2=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$'],
     [r'$\alpha<\omega_0$', 'underdamped (swings)', r'$-\alpha\pm j\omega_d$'],
     [r'$\alpha=\omega_0$', 'critically damped', r'$-\alpha$ twice']])
D.P(r'**Example** ($L=50\,\mathrm{mH}$, $C=0.2\,\mu\mathrm{F}$, so $\omega_0=10\,000$):')
D.L([r'$R=200\,\Omega$: $\alpha=12\,500>\omega_0$ → overdamped, $s=-12\,500\pm7500=-5000,\ -20\,000$.',
     r'$R=312.5\,\Omega$: $\alpha=8000<\omega_0$ → underdamped, $\omega_d=\sqrt{10\,000^2-8000^2}=6000$.',
     r'$R=250\,\Omega$: $\alpha=10\,000=\omega_0$ → critically damped.'])
D.CO('warning', r'**Trap:** in a **parallel** RLC a **bigger** $R$ gives a **smaller** $\alpha$ (less damping). Critical damping: $R=\frac12\sqrt{L/C}$.')

# ==================================================================================================== B
D.H('B · The two start values (memorize, not on the sheet)')
D.P(r'$V_0=v(0^+)$ and $I_0=i_L(0^+)$ come from the circuit before the switch ($L$ = wire, $C$ = gap). The slope comes from the element whose rule has a derivative:')
D.T(['', 'Natural: solve for $v$', 'Step: solve for $i_L$'],
    [['Start value', r'$v(0^+)=V_0$', r'$i_L(0^+)=I_0$'],
     ['Start slope', r'$\dfrac{dv}{dt}(0^+)=\dfrac{i_C(0^+)}{C}$', r'$\dfrac{di_L}{dt}(0^+)=\dfrac{V_0}{L}$'],
     ['How', r'KCL at the top: $i_C=-\dfrac{V_0}{R}-I_0$', r'$L$ is across $C$, so $v_L=V_0$']])
D.P(r'With a source $I$ (into the top node) the KCL becomes $i_C=I-\dfrac{V_0}{R}-I_0$.')

# ==================================================================================================== C
D.H('C · The constants')
D.P(r'Set $t=0$ in the sheet line (gives the start value) and in its derivative (gives the slope). Write $x_0$ = start value, $x_0^{\prime}$ = start slope:')
D.T(['Shape', 'From the start value', 'From the slope'],
    [['overdamped', r"$A_1^{\prime}+A_2^{\prime}=x_0-X_f$", r"$s_1A_1^{\prime}+s_2A_2^{\prime}=x_0^{\prime}$"],
     ['underdamped', r"$B_1^{\prime}=x_0-X_f$", r"$-\alpha B_1^{\prime}+\omega_dB_2^{\prime}=x_0^{\prime}$"],
     ['critical', r"$D_2^{\prime}=x_0-X_f$", r"$D_1^{\prime}-\alpha D_2^{\prime}=x_0^{\prime}$"]])

# ==================================================================================================== examples
D.H('D · Two worked examples')
D.EX('★ Lecture example: natural response (overdamped)',
     r'''$v(0^+)=12\,\mathrm{V}$ and $i_L(0^+)=30\,\mathrm{mA}$ (down). No source. Find $v(t)$.

''' + sch(r'''
C1 0,3 -> 0,0 "$0.2\,\mu\mathrm{F}$" i="$i_C$" v="$v$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$50\,\mathrm{mH}$" i="$i_L$"
R1 6,3 -> 6,0 "$200\,\Omega$" i="$i_R$"
wire 6,0 -> 0,0
'''),
     [S(r'**Shape** (from A): $\alpha=12\,500>\omega_0=10\,000$, overdamped.', r's_1=-5000,\qquad s_2=-20\,000'),
      S(r'**Final:** no source.', r'X_f=0'),
      S(r'**Start values** (table B).', (r'v(0^+)=12\,\mathrm{V}', r'i_C(0^+)=-\frac{12}{200}-0.03=-0.09\,\mathrm{A}', r'\frac{dv}{dt}(0^+)=\frac{-0.09}{0.2\times10^{-6}}=-450\,000\ \mathrm{V/s}')),
      S(r'**Constants** (table C, overdamped row).', (r"A_1^{\prime}+A_2^{\prime}=12", r"-5000A_1^{\prime}-20\,000A_2^{\prime}=-450\,000", r"A_1^{\prime}=-14,\qquad A_2^{\prime}=26")),
      S(r'**Plug in.**', r'v(t)=-14e^{-5000t}+26e^{-20\,000t}\ \mathrm{V}')],
     r'$v(t)=-14e^{-5000t}+26e^{-20\,000t}\ \mathrm{V}$', cites=cite('E8', 16))
D.EX('★ AP 8.6: step response with stored energy (underdamped)',
     r'''A parallel RLC has $R=12.5\,\Omega$, $L=25\,\mathrm{mH}$, $C=62.5\,\mu\mathrm{F}$. A $2\,\mathrm{A}$ DC source is switched in at $t=0$. At that instant $V_0=50\,\mathrm{V}$ and $I_0=1\,\mathrm{A}$ (inductor current, down). Find $i_C(0^+)$ and $i_L(t)$.''',
     [S(r'**Shape.** $\alpha<\omega_0$: underdamped.',
        (r'\alpha=\frac{1}{2(12.5)(62.5\times10^{-6})}=640', r'\omega_0=\frac{1}{\sqrt{0.025(62.5\times10^{-6})}}=800', r'\omega_d=\sqrt{800^2-640^2}=480\ \mathrm{rad/s}')),
      S(r'**Final:** the inductor takes the whole source at DC.', r'X_f=I=2\,\mathrm{A}'),
      S(r'**Start values** (table B, step column).', (r'i_L(0^+)=1\,\mathrm{A}', r'\frac{di_L}{dt}(0^+)=\frac{V_0}{L}=\frac{50}{0.025}=2000\ \mathrm{A/s}')),
      S(r'**$i_C$ (KCL):** source in, minus $i_R$ and $i_L$ out.', r'i_C(0^+)=2-\frac{50}{12.5}-1=-3\,\mathrm{A}'),
      S(r'**Constants** (table C, underdamped row).', (r"B_1^{\prime}=1-2=-1", r"-640(-1)+480B_2^{\prime}=2000", r"B_2^{\prime}=2.833")),
      S(r'**Plug in.**', r'i_L(t)=2-e^{-640t}\cos480t+2.833e^{-640t}\sin480t\ \mathrm{A}')],
     r'$i_C(0^+)=-3\,\mathrm{A}$, $i_L=2-e^{-640t}\cos480t+2.833e^{-640t}\sin480t\ \mathrm{A}$', cites=cite('AP8', 3, 4))
D.CO('warning', r'''**Traps**

- Step response: subtract $X_f$ in the start-value equation ($B_1^{\prime}=I_0-I$), **not** in the slope equation.
- Branch currents from $v$: $i_R=\dfrac vR$, $i_C=C\dfrac{dv}{dt}$, $i_L=-i_R-i_C$ (all pointing down).''')

# ==================================================================================================== cheat card
D.H('Cheat card')
D.T(['Step', 'Natural ($v$)', 'Step ($i_L$, source $I$)'],
    [['Shape', r'$\alpha=\frac{1}{2RC}$ vs $\omega_0=\frac{1}{\sqrt{LC}}$', 'same'],
     [r'$X_f$', r'$0$', r'$I$'],
     ['Start value', r'$V_0$', r'$I_0$'],
     ['Start slope', r'$\frac{1}{C}\left(-\frac{V_0}{R}-I_0\right)$', r'$\frac{V_0}{L}$'],
     ['Over', r"$A_1^{\prime}+A_2^{\prime}=x_0-X_f$, $s_1A_1^{\prime}+s_2A_2^{\prime}=x_0^{\prime}$", 'same'],
     ['Under', r"$B_1^{\prime}=x_0-X_f$, $-\alpha B_1^{\prime}+\omega_dB_2^{\prime}=x_0^{\prime}$", 'same'],
     ['Critical', r"$D_2^{\prime}=x_0-X_f$, $D_1^{\prime}-\alpha D_2^{\prime}=x_0^{\prime}$", 'same']])

D.save()
