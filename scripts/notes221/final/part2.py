r"""Part 2 of ELEC 221 Final · The Complete Guide (Monday — Long & Hard: RLC + All of AC).

Topics:
  2.1 · Second-order RLC (series & parallel interleaved, every one worked in full, verified vs its ODE)
  2.2 · Sinusoids, phasors & impedance (built from zero for a student who has never studied AC)
  2.3 · AC circuit analysis & 9.12 phasor diagrams (including NEW P9.83, P9.84, P9.85)
  2.4 · AC power & unrestricted max power (peak vs rms trap, ΣS = 0 balance, pf correction; NO restricted loads)
"""
import cmath
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DUMP_PATH = os.path.join(HERE, '..', 'out', 'f123_dump.json')
_DUMP = json.load(open(DUMP_PATH, encoding='utf-8'))


def get_sch(note_key, idx, which=0):
    """Extract the verified schematic source from Final 1/2/3 dump."""
    blk = _DUMP[note_key][idx]
    txt = (blk.get('prompt') or '') + '\n' + (blk.get('text') or '')
    schs = re.findall(r'```schematic\n(.*?)```', txt, re.S)
    if schs:
        return schs[which].strip()
    # Otherwise extract first step of circuitsteps (strip annotations #=, #+)
    cs = re.findall(r'```circuitsteps\n(.*?)--', txt, re.S)
    assert cs, f'No schematic in {note_key}[{idx}]'
    lines = []
    for line in cs[0].splitlines():
        st = line.strip()
        if not st or st.startswith('title ') or st.startswith('==') or st.startswith('#=') or st.startswith('#+'):
            continue
        lines.append(st)
    return '\n'.join(lines)


def pol(mag, deg):
    return cmath.rect(mag, math.radians(deg))


def deg(z):
    return math.degrees(cmath.phase(z))


def par(*zs):
    return 1 / sum(1 / z for z in zs)


def check_ode(a, w0, xf, fn, ts=(0.0, 1e-5, 1e-4, 5e-4, 1e-3)):
    for t in ts:
        h = max(1e-8, 1e-5 / max(w0, a, 1.0))
        x = fn(t)
        xp = (fn(t + h) - fn(t - h)) / (2 * h)
        xpp = (fn(t + h) - 2 * x + fn(t - h)) / (h * h)
        res = xpp + 2 * a * xp + (w0 ** 2) * (x - xf)
        scale = max(abs(xpp), abs(2 * a * xp), abs((w0 ** 2) * (x - xf)), 1.0)
        assert abs(res) < 1e-3 * scale, f'ODE error at t={t}: {res} vs {scale}'


def build_part2(H2, H3, P, CO, T, WORKED, PRAC, sch, near):
    # ==========================================================================
    # PYTHON VERIFICATION FOR ALL OF PART 2
    # ==========================================================================

    # --- 2.1 RLC ODE & numeric checks ---
    # Eren W9 p14-15 (Ex 8.11)
    a11, w0_11 = 560 / (2 * 0.1), 1 / math.sqrt(0.1 * 0.1e-6)
    wd_11 = math.sqrt(w0_11 ** 2 - a11 ** 2)
    near(a11, 2800); near(w0_11, 10000); near(wd_11, 9600)
    B2_11 = (100 / 0.1) / wd_11; near(B2_11 * 1e3, 104.17, rel=1e-3)
    check_ode(a11, w0_11, 0.0, lambda t: B2_11 * math.exp(-a11 * t) * math.sin(wd_11 * t))

    # Week 10 Tut Q1 (R = 4800 and R = 480)
    a_t10 = 4800 / (2 * 0.064); w0_t10 = 1 / math.sqrt(0.064 * 4e-9); wd_t10 = math.sqrt(w0_t10 ** 2 - a_t10 ** 2)
    near(a_t10, 37500); near(wd_t10, 50000)
    t_pk10 = math.atan(wd_t10 / a_t10) / wd_t10; near(t_pk10 * 1e6, 18.546, rel=1e-3)
    v_pk10 = 75 * math.exp(-a_t10 * t_pk10) * math.sin(wd_t10 * t_pk10); near(v_pk10, 29.93, rel=1e-3)
    check_ode(a_t10, w0_t10, 0.0, lambda t: 75 * math.exp(-a_t10 * t) * math.sin(wd_t10 * t))

    # Eren W9 p19-20 (Ex 8.12)
    a12, w0_12 = 280 / (2 * 0.1), 1 / math.sqrt(0.1 * 0.4e-6); wd_12 = math.sqrt(w0_12 ** 2 - a12 ** 2)
    near(a12, 1400); near(w0_12, 5000); near(wd_12, 4800)
    check_ode(a12, w0_12, 48.0, lambda t: 48 - math.exp(-a12 * t) * (48 * math.cos(wd_12 * t) + 14 * math.sin(wd_12 * t)))

    # Week 10 Tut Q2 (parallel RLC step)
    req_t102 = par(7500, 3750); near(req_t102, 2500)
    # 1/(2*2500*C) = 800 -> C = 0.25 uF; 1/sqrt(L*C)=1000 -> L = 4 H
    check_ode(800, 1000, 20.0, lambda t: 20 + math.exp(-800 * t) * (80 * math.cos(600 * t) + 127.5 * math.sin(600 * t)))

    # P8.44, P8.53, P8.45, P8.42, P8.49+50, P8.41
    check_ode(1000, math.sqrt(1000 ** 2 + 7000 ** 2), 0.0, lambda t: 100 * math.exp(-1000 * t) * math.sin(7000 * t))
    check_ode(50, 50, 100.0, lambda t: 100 + (5000 * t + 100) * math.exp(-50 * t))
    check_ode(2500, 2000, 0.0, lambda t: 20 * math.exp(-1000 * t) - 5 * math.exp(-4000 * t))
    check_ode(5000, 5000, 0.0, lambda t: (90 + 300000 * t) * math.exp(-5000 * t))
    check_ode(8000, 10000, 100.0, lambda t: 100 - math.exp(-8000 * t) * (50 * math.cos(6000 * t) + (200 / 3) * math.sin(6000 * t)))
    check_ode(10000, 8000, 0.0, lambda t: 4 * (math.exp(-4000 * t) - math.exp(-16000 * t)))
    t_pk41 = math.log(4) / 12000; near(t_pk41 * 1e6, 115.52, rel=1e-3)
    near(4 * (math.exp(-4000 * t_pk41) - math.exp(-16000 * t_pk41)), 1.8899, rel=1e-3)

    # --- 2.2 Phasors & impedance ---
    z_p17c = pol(5, 36.87) + pol(10, -53.13); near(abs(z_p17c), 11.18, rel=1e-3); near(deg(z_p17c), -26.57, rel=2e-3)
    z_p17d = pol(300, 45) - pol(100, -60); near(abs(z_p17d), 339.9, rel=1e-3); near(deg(z_p17d), 61.51, rel=2e-3)
    z_p18b = pol(20, 45) - pol(50, -30); near(abs(z_p18b), 48.81, rel=1e-3); near(deg(z_p18b), 126.68, rel=2e-3)
    z_p18c = 20 + 80j - pol(30, 15); near(abs(z_p18c), 72.79, rel=1e-3); near(deg(z_p18c), 97.08, rel=2e-3)
    z_911a = pol(100, 45) + pol(500, -60); near(abs(z_911a), 483.9, rel=1e-3); near(deg(z_911a), -48.48, rel=2e-3)
    z_911b = pol(250, 30) - pol(150, 50); near(abs(z_911b), 120.5, rel=1e-3); near(deg(z_911b), 4.80, rel=5e-3)
    z_914 = pol(150, 20) / pol(30, -52); near(abs(z_914), 5.0); near(deg(z_914), 72.0)

    # --- 2.3 AC analysis + 9.12 Phasor diagrams ---
    # Eren W11 p5, p6, p11, p17 + Level 3 simple AC nodal + Level 5 simple AC Thevenin
    near(abs(750 / (90 + 160j - 40j)), 5.0)
    Y_p6 = 0.1 + 1 / (6 + 8j) + 1 / (-5j); near(abs(1 / Y_p6), 5.0); near(deg(1 / Y_p6), -36.87, rel=2e-3)
    VA_n1 = (-20j) / (2 - 1j); near(abs(VA_n1), 8.944, rel=1e-3); near(deg(VA_n1), -63.43, rel=2e-3)
    Vth_a = 100 * (18j) / (24 + 18j); near(abs(Vth_a), 60.0); near(deg(Vth_a), 53.13, rel=2e-3)
    Zth_a = par(24, 18j); near(Zth_a.real, 8.64); near(Zth_a.imag, 11.52)
    V_th11 = 784 - 288j; I_sc11 = (784 - 288j) / (91.2 - 38.4j); near(abs(V_th11), 835.2, rel=1e-3); near(abs(I_sc11), 8.44, rel=2e-3)
    # P9.26, P9.29, P9.49, P9.54, P9.64, P9.67
    I1_926 = 0.2 * (80 + 240j) / (320 + 160j); near(abs(I1_926 * 240), 33.94, rel=1e-3); near(deg(I1_926), 45.0, rel=1e-3)
    Z_929 = 10 - 40j + par(5 - 10j, 10 + 30j) + par(20, 20j); near(Z_929.real, 30.0); near(Z_929.imag, -40.0)
    # P9.84 (9.12 Phasor diagram): R1=1, jwL1=j2, R2=25, jwL2=j50, VL = 200∠0° V
    VL_84 = 200 + 0j
    Ia_84 = VL_84 / 25; Ib_84 = VL_84 / 50j; I_84a = Ia_84 + Ib_84
    Vs_84a = VL_84 + (1 + 2j) * I_84a
    near(abs(I_84a), math.sqrt(64 + 16)); near(abs(Vs_84a), 216.33, rel=1e-3); near(deg(Vs_84a), 3.18, rel=5e-3)
    # P9.84(b): cancel Ib = -j4 A with Ic = +j4 A -> Xc = -200/4 = -50 Ω; I = 8∠0° A -> Vs = 200 + (1+j2)*8 = 208 + j16 = 208.6∠4.40° V
    Vs_84b = VL_84 + (1 + 2j) * 8; near(abs(Vs_84b), 208.61, rel=1e-3); near(deg(Vs_84b), 4.40, rel=5e-3)
    # P9.84(c): |Vs| = |VL| = 200 V with min |I|. Let Ic = +j*b (b > 0), I = 8 + j(b-4).
    # Vs = 200 + (1+j2)(8 + j(b-4)) = (208 - 2(b-4)) + j(16 + (b-4)) = (216 - 2b) + j(12 + b).
    # |Vs|^2 = 200^2 -> (216-2b)^2 + (12+b)^2 = 40000 -> 5b^2 - 840b + 6800 = 0 -> b^2 - 168b + 1360 = 0
    # b = (168 - sqrt(168^2 - 4*1360))/2 = 8.530 A -> Xc = -200 / 8.530 = -23.45 Ω!
    b_84c = (168 - math.sqrt(168 ** 2 - 4 * 1360)) / 2
    Xc_84c = -200 / b_84c; near(Xc_84c, -23.45, rel=1e-3)
    Vs_84c = VL_84 + (1 + 2j) * (8 + 1j * (b_84c - 4)); near(abs(Vs_84c), 200.0, rel=1e-3)

    # P9.85 (9.12 Phasor diagram): VL = 440∠0° V, line = 0.2 + j1.6 Ω, load = 22 Ω || j22 Ω
    VL_85 = 440 + 0j
    I_85a = VL_85 / 22 + VL_85 / 22j  # 20 - j20 A
    Vl_85a = (0.2 + 1.6j) * I_85a      # 36 + j28 V
    Vs_85a = VL_85 + Vl_85a            # 476 + j28 V
    near(abs(Vl_85a), 45.61, rel=1e-3); near(deg(Vl_85a), 37.87, rel=2e-3)
    near(abs(Vs_85a), 476.82, rel=1e-3); near(deg(Vs_85a), 3.37, rel=5e-3)
    # P9.85(c): add Xc = -j22 Ω across load -> cancels j22 Ω completely! I = 20∠0° A
    Vl_85c = (0.2 + 1.6j) * 20         # 4 + j32 V
    Vs_85c = VL_85 + Vl_85c            # 444 + j32 V
    near(abs(Vl_85c), 32.25, rel=1e-3); near(deg(Vl_85c), 82.87, rel=2e-3)
    near(abs(Vs_85c), 445.15, rel=1e-3); near(deg(Vs_85c), 4.12, rel=5e-3)

    # --- 2.4 AC Power & power balance checks ---
    S_11 = 0.5 * pol(100, 15) * pol(4, -105).conjugate(); near(S_11.real, -100.0); near(S_11.imag, 173.2, rel=1e-3)
    S_22 = (8000 - 6000j) + (12000 + 16000j); near(S_22.real, 20000); near(S_22.imag, 10000)
    I_22 = (S_22 / 250).conjugate(); near(abs(I_22), 89.44, rel=1e-3)
    near(abs(I_22) ** 2 * 0.05, 400.0); near(10000 / (2 * math.pi * 60 * 250 ** 2) * 1e6, 424.4, rel=1e-3)
    # P10.20 power balance
    Zp_20 = par(-100j, 80 + 60j); I_20 = 340 / (50 + Zp_20)
    S_src20 = 340 * I_20.conjugate()
    S_50 = abs(I_20) ** 2 * 50
    V_p20 = I_20 * Zp_20
    S_cap20 = abs(V_p20) ** 2 / (-100j).conjugate()
    S_rl20 = abs(V_p20) ** 2 / (80 + 60j).conjugate()
    near(S_src20.real, (S_50 + S_cap20 + S_rl20).real); near(S_src20.imag, (S_50 + S_cap20 + S_rl20).imag)
    # P10.21, P10.23, P10.32, P10.44, P10.45
    S2_21 = (52.8 - 39.6j) - (38.4 + 11.2j); near(S2_21.real / abs(S2_21), 0.2727, rel=1e-3)
    I_23 = ((13800 + 8400j) / 200).conjugate(); Vs_23 = 200 + 1j * I_23
    near(abs(Vs_23), 251.6, rel=1e-3); near(deg(Vs_23), 15.91, rel=2e-3)
    I_32 = (24000 - 7000j) / 125
    near(abs(125 + (0.006 + 0.048j) * I_32), 129.1, rel=1e-3)
    near(abs(125 + (0.006 + 0.048j) * 192), 126.5, rel=1e-3)
    near(7000 / (2 * math.pi * 60 * 125 ** 2) * 1e6, 1188.4, rel=1e-3)
    Zth_44 = par(60e3j, 60e3) - 40e3j; near(Zth_44.real, 30e3); near(Zth_44.imag, -10e3)
    Vth_44 = 90 * 60e3 / (60e3 + 60e3j); near(abs(Vth_44) ** 2 / (8 * 30e3) * 1e3, 16.875, rel=1e-3)
    near(50 ** 2 / (4 * 2), 312.5)

    # ==========================================================================
    # PART 2 · MONDAY (LONG & HARD: RLC + ALL OF AC)
    # ==========================================================================

    H2('Part 2 · RLC, Phasors, AC Analysis and AC Power')

    from rth_drill import build_rth
    build_rth(H3, P, CO, PRAC, sch, near, par)

    # ---- 2.1 RLC -------------------------------------------------------------
    H3('2.1 · Second-order RLC circuits (2 h)')

    P(r'''
**After switch:** Thévenin first if not series/parallel (§4). Then follow the exact 7-step recipe from **Formula Sheet §7**:

1. **Before ($0^-$):** Pre-switch steady state — find $i_L(0^-)$ through $L$ and $v_C(0^-)$ across $C$.
2. **Shape (damping):** $\omega_0 = \frac{1}{\sqrt{LC}}$; **Parallel:** $\alpha = \frac{1}{2RC}$ · **Series:** $\alpha = \frac{R}{2L}$.
   Compare: **Over** ($\alpha > \omega_0$) · **Under** ($\alpha < \omega_0$) · **Crit** ($\alpha = \omega_0$).
3. **Choose $x(t)$ & final $x_f = x(\infty)$:**
''')

    T(['', 'Parallel ($v$ across all)', 'Series ($i$ through all)'], [
        ['**No source**', '$x = v,\\; x_f = 0$', '$x = i,\\; x_f = 0$'],
        ['**With source**', '$x = i_L,\\; x_f = I_s$', '$x = v_C,\\; x_f = V_s$'],
    ])

    P(r'''
4. **Start: $x(0^+)$ & slope $x'(0^+)$:** $x(0^+)$ comes straight from Step 1. For the slope at $0^+$ (check $\pm$ arrows):
   - **Parallel:** $x = i_L \Rightarrow \frac{di_L}{dt} = \frac{v_C(0^+)}{L}$; $\;x = v \Rightarrow \frac{dv}{dt} = \frac{i_C(0^+)}{C}$ *(KCL: $-i_C - \frac{v}{R} - i_L = 0$)*.
   - **Series:** $x = v_C \Rightarrow \frac{dv_C}{dt} = \frac{i(0^+)}{C}$; $\;x = i \Rightarrow \frac{di}{dt} = \frac{v_L(0^+)}{L}$ *(KVL: $-V_s + v_C + Ri + v_L = 0$)*.
5. **General solution:** $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$, $\;\omega_d = \sqrt{\omega_0^2 - \alpha^2}$.
   - **Over:** $x(t) = x_f + A_1 e^{s_1 t} + A_2 e^{s_2 t}$
   - **Under:** $x(t) = x_f + e^{-\alpha t}\big(B_1\cos\omega_d t + B_2\sin\omega_d t\big)$
   - **Crit:** $x(t) = x_f + (D_1 t + D_2)e^{-\alpha t}$
6. **Constants** (plug $x(0^+),\,x'(0^+)$):
   - **Over:** $A_1 + A_2 = x(0^+) - x_f$, $\;s_1 A_1 + s_2 A_2 = x'(0^+)$
   - **Under:** $B_1 = x(0^+) - x_f$, $\;B_2 = \dfrac{x'(0^+) + \alpha B_1}{\omega_d}$
   - **Crit:** $D_2 = x(0^+) - x_f$, $\;D_1 = x'(0^+) + \alpha D_2$
7. **Other variable?** Derive from $x(t)$: $v_L = L\frac{di_L}{dt}$, $\;i_C = C\frac{dv_C}{dt}$, $\;v_R = Ri$.
   *(Extras: given roots $\alpha = -\frac{s_1+s_2}{2}$, $\omega_0^2 = s_1 s_2$; peak $x'(t)=0 \to \tan(\omega_d t)=\dots$ in **RAD**; critical $R$: par $\frac{1}{2}\sqrt{L/C}$, ser $2\sqrt{L/C}$.)*
''')

    CO('warning', r'''
**Sign rule:** $i = C\frac{dv}{dt}$ and $v = L\frac{di}{dt}$ only hold when the current arrow goes **into** the $+$ side. If the arrow comes **out** of the $+$ side, add a minus sign: $i = -C\frac{dv}{dt}$. This is the most common RLC mistake.
''')

    WORKED(
        'Series RLC natural response & the sign rule',
        'Eren W9 p14–15, Example 8.11',
        r'''A $0.1\,\mu\mathrm{F}$ capacitor charged to $100\,\mathrm{V}$ ($+$ on top) discharges through $100\,\mathrm{mH}$ and $560\,\Omega$ in series when the switch closes at $t=0$. Find $i(t)$ and $v_C(t)$ for $t \ge 0$.

''' + sch(r'''
C1 0,3 -> 0,0 "$0.1\,\mu\mathrm{F}$" v="$v_C$"
S1 0,3 -> 3,3 "$t=0$" action=close
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$" i="$i$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC, no source · Formula Sheet §7"
== 1. Before ($0^-$): pre-switch steady state
C1 0,3 -> 0,0 "$0.1\,\mu\mathrm{F}$" v="$100\,\mathrm{V}$"
S1 0,3 -> 3,3 "$t=0$"
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "$i(0^-)=0$" color=blue
#+ $v_C(0^-) = 100\,\mathrm{V}$
#+ $i(0^-) = 0\,\mathrm{A}$
--
Switch is open before $t=0$, so no current flows and the capacitor holds its initial charge: $v_C(0^-) = 100\,\mathrm{V}$, $i(0^-) = 0$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
C1 0,3 -> 0,0 "$0.1\,\mu\mathrm{F}$" v="$v_C$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$" i="$i$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "Series, no source" color=purple
#+ $\omega_0 = 10\,000\,\mathrm{rad/s}$
#+ $\alpha = 2800\,\mathrm{s}^{-1}$ (Under)
#+ $x = i,\; x_f = 0$
--
Switch closes $\Rightarrow$ **Series RLC, no source**.
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{(0.1)(0.1\mu)}} = 10\,000\,\mathrm{rad/s}$, $\;\alpha = \frac{R}{2L} = \frac{560}{2(0.1)} = 2800\,\mathrm{s}^{-1} < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Series, no source $\Rightarrow x = i$, $x_f = 0$.

== 4. Start: $x(0^+)$ & slope $x'(0^+)$
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$" v="$v_L(0^+)$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
#= mesh 3,1.5 "KVL" cw r=0.8 color=pink
#= text 4.5,4.1 "$v_L(0^+)=100\,\mathrm{V}$" color=pink
#+ $i(0^+) = 0\,\mathrm{A}$
#+ $i'(0^+) = 1000\,\mathrm{A/s}$
--
At $0^+$, $C$ acts as $100\,\mathrm{V}$ and $i(0^+) = 0$. Walk KVL clockwise around the loop ($= 0$):
$$-v_C(0^+) + v_L(0^+) + R i(0^+) = 0 \implies -100 + v_L(0^+) + 0 = 0 \implies v_L(0^+) = 100\,\mathrm{V}$$
Slope: $i'(0^+) = \frac{v_L(0^+)}{L} = \frac{100}{0.1} = 1000\,\mathrm{A/s}$.

== 5. General solution & 6. Constants
C1 0,3 -> 0,0 "$0.1\,\mu\mathrm{F}$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$" i="$i(t)$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
#= path 0,3 -> 6,3 -> 6,0 "$i(t)$" color=green
#+ $\omega_d = 9600\,\mathrm{rad/s}$
#+ $B_1 = 0,\; B_2 = 104.2\,\mathrm{mA}$
#+ $i(t) = 104.2e^{-2800t}\sin 9600t\,\mathrm{mA}$
--
- **5. Solution:** $\omega_d = \sqrt{10\,000^2 - 2800^2} = 9600\,\mathrm{rad/s}$; $\;i(t) = e^{-2800t}(B_1\cos 9600t + B_2\sin 9600t)$.
- **6. Constants:** $B_1 = 0 - 0 = 0$, $\;B_2 = \frac{i'(0^+) + \alpha B_1}{\omega_d} = \frac{1000 + 0}{9600} = 0.1042\,\mathrm{A}$.

== 7. Other variable ($v_C$)
C1 0,3 -> 0,0 "$0.1\,\mu\mathrm{F}$" v="$v_C(t)$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$" i="$i(t)$"
R1 6,3 -> 6,0 "$560\,\Omega$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "KVL: $-v_C+L\frac{di}{dt}+Ri=0$" color=blue
#+ $v_C(t) = e^{-2800t}(100\cos 9600t + 29.17\sin 9600t)\,\mathrm{V}$
--
By KVL ($-v_C + L\frac{di}{dt} + Ri = 0 \implies v_C = Ri + L\frac{di}{dt}$):
$$v_C(t) = e^{-2800t}(100\cos 9600t + 29.17\sin 9600t)\,\mathrm{V}$$
*(Check polarity: $i$ leaves $+$ of $C$, so $v_C'(0^+) = -i/C = 0$ matches!)*
```
''',
        r'$i(t) = 104.2e^{-2800t}\sin 9600t\,\mathrm{mA}$, $v_C(t) = e^{-2800t}(100\cos 9600t + 29.17\sin 9600t)\,\mathrm{V}$',
        part='Part 2',
    )

    WORKED(
        'Inductor voltage v_o and its peak (plus smaller R)',
        'Week 10 Tutorial Q1',
        r'''In the series circuit with $V_g = -72\,\mathrm{V}$, $R = 4800\,\Omega$, $L = 64\,\mathrm{mH}$, $C = 4\,\mathrm{nF}$, the switch across $C$ opens at $t = 0$. Find **(a)** $i_L(t)$, **(b)** $v_o(t)$ across $L$, and **(c)** the maximum value of $v_o$ and when it occurs. *(Part d repeats with $R = 480\,\Omega$.)*

''' + sch(r'''
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
C1 0,3 -> 3,3 "$4\,\mathrm{nF}$" v="$v_C$"
wire 0,3 -> 0,4.8
S1 0,4.8 -> 3,4.8 "$t=0$" state=closed action=open
wire 3,4.8 -> 3,3
R1 3,3 -> 6,3 "$4800\,\Omega$" i="$i_L$"
L1 6,3 -> 6,0 "$64\,\mathrm{mH}$" v="$v_o$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC, v_o & peak · Formula Sheet §7"
== 1. Before ($0^-$): switch shorts $C$, $L$ = wire
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
wire 0,3 -> 3,3
R1 3,3 -> 6,3 "$4800\,\Omega$" i="$i_L$"
wire 6,3 -> 6,0
wire 6,0 -> 0,0
ground 0,0
#= path 0,3 -> 6,3 -> 6,0 "$i_L(0^-)=-15\,\mathrm{mA}$" color=pink
#+ $v_C(0^-) = 0\,\mathrm{V}$
#+ $i_L(0^-) = -15\,\mathrm{mA}$
--
Closed switch shorts $C$ ($v_C(0^-) = 0$) and $L$ is a wire at steady state. Loop KVL:
$$-(-72) + 4800\,i_L(0^-) = 0 \implies i_L(0^-) = \frac{-72}{4800} = -15\,\mathrm{mA}$$

== 2. Shape & 3. Choose $x(t)$, final $x_f$
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
C1 0,3 -> 3,3 "$4\,\mathrm{nF}$"
R1 3,3 -> 6,3 "$4800\,\Omega$" i="$i_L$"
L1 6,3 -> 6,0 "$64\,\mathrm{mH}$" v="$v_o$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "Series RLC" color=purple
#+ $\omega_0 = 62\,500\,\mathrm{rad/s}$
#+ $\alpha = 37\,500\,\mathrm{s}^{-1}$ (Under)
#+ $x = i_L,\; x_f = 0$
--
Switch opens $\Rightarrow$ **Series RLC**.
- **2. Shape:** $\omega_0^2 = \frac{1}{(0.064)(4\mathrm{n})} = 3.906\times 10^9$ ($\omega_0 = 62\,500$), $\;\alpha = \frac{4800}{2(0.064)} = 37\,500 < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Part (a) asks for $x = i_L$; at post-switch steady state $C$ blocks current so $x_f = 0$.

== 4. Start: $x(0^+)$ & slope $x'(0^+)$
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
wire 0,3 -> 3,3
R1 3,3 -> 6,3 "$4800\,\Omega$" i="$-15\,\mathrm{mA}$"
L1 6,3 -> 6,0 "$64\,\mathrm{mH}$" v="$v_L(0^+)$" flip
wire 6,0 -> 0,0
ground 0,0
#= mesh 3,1.5 "KVL" cw r=0.8 color=blue
#+ $i_L(0^+) = -15\,\mathrm{mA}$
#+ $i_L'(0^+) = 0\,\mathrm{A/s}$
--
At $0^+$, $v_C(0^+)=0$ (wire) and $i_L(0^+)=-15\,\mathrm{mA}$. KVL clockwise ($= 0$):
$$-(-72) + 0 + 4800(-0.015) + v_L(0^+) = 0 \implies v_L(0^+) = 0 \implies i_L'(0^+) = \frac{0}{L} = 0$$

== 5. General solution & 6. Constants
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
C1 0,3 -> 3,3 "$4\,\mathrm{nF}$"
R1 3,3 -> 6,3 "$4800\,\Omega$" i="$i_L(t)$"
L1 6,3 -> 6,0 "$64\,\mathrm{mH}$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "$\omega_d = 50\,000\,\mathrm{rad/s}$" color=purple
#+ $\omega_d = 50\,000\,\mathrm{rad/s}$
#+ $B_1 = -15\,\mathrm{mA},\; B_2 = -11.25\,\mathrm{mA}$
#+ $i_L(t) = -e^{-37500t}(15\cos 50000t + 11.25\sin 50000t)\,\mathrm{mA}$
--
- **5. Solution:** $\omega_d = \sqrt{3.906\times 10^9 - 37\,500^2} = 50\,000\,\mathrm{rad/s}$.
- **6. Constants:** $B_1 = -15 - 0 = -15\,\mathrm{mA}$, $\;B_2 = \frac{0 + 37\,500(-15\,\mathrm{mA})}{50\,000} = -11.25\,\mathrm{mA}$.

== 7. Other variable ($v_o$) & Peak (Extras)
V1 0,3 -> 0,0 "$-72\,\mathrm{V}$"
C1 0,3 -> 3,3 "$4\,\mathrm{nF}$"
R1 3,3 -> 6,3 "$4800\,\Omega$"
L1 6,3 -> 6,0 "$64\,\mathrm{mH}$" v="$v_o(t)$" flip
wire 6,0 -> 0,0
ground 0,0
#= region 5.1,0.3 7.1,2.7 "peak 29.93 V" color=green
#+ $v_o(t) = 75e^{-37500t}\sin 50000t\,\mathrm{V}$
#+ $t_{\text{pk}} = 18.55\,\mu\mathrm{s},\; v_{o,\max} = 29.93\,\mathrm{V}$
--
- **7. Derive $v_o$:** $v_o(t) = L\frac{di_L}{dt} = 75e^{-37\,500t}\sin(50\,000t)\,\mathrm{V}$.
- **Peak (RAD):** $v_o'(t) = 0 \implies \tan(50\,000t) = \frac{50\,000}{37\,500} = \frac{4}{3} \implies t = 18.55\,\mu\mathrm{s}$, $v_{o,\max} = 29.93\,\mathrm{V}$.
  *(Part d, $R=480\,\Omega$: $\alpha=3750$, $\omega_d=62\,387$, $v_o = 601.1e^{-3750t}\sin 62\,387t\,\mathrm{V}$, peak $547.9\,\mathrm{V}$ at $24.22\,\mu\mathrm{s}$.)*
```
''',
        r'$v_o = 75e^{-37\,500t}\sin 50\,000t\,\mathrm{V}$; $v_{o,\max} = 29.93\,\mathrm{V}$ at $18.55\,\mu\mathrm{s}$',
        part='Part 2',
    )

    # Interleaved RLC Practice (Series -> Parallel -> Series -> Parallel...)
    PRAC(
        'Series RLC step response (underdamped)',
        'Eren W9 p19–20, Example 8.12',
        r'''A $48\,\mathrm{V}$ step is applied at $t=0$ to $R=280\,\Omega$, $L=100\,\mathrm{mH}$, and $C=0.4\,\mu\mathrm{F}$ in series with no initial energy. Find $v_C(t)$ and $i(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
S1 0,3 -> 3,3 "$t=0$" action=close
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 9,3 "$280\,\Omega$" i="$i$"
C1 9,3 -> 9,0 "$0.4\,\mu\mathrm{F}$" v="$v_C$" flip
wire 9,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC with source · Formula Sheet §7"
== 1. Before ($0^-$): zero initial energy
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
S1 0,3 -> 3,3 "$t=0$"
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 9,3 "$280\,\Omega$"
C1 9,3 -> 9,0 "$0.4\,\mu\mathrm{F}$" v="$0\,\mathrm{V}$" flip
wire 9,0 -> 0,0
ground 0,0
#+ $v_C(0^-) = 0\,\mathrm{V}$
#+ $i(0^-) = 0\,\mathrm{A}$
--
Switch is open with no initial energy $\Rightarrow v_C(0^-)=0$, $i(0^-)=0$.

== 2. Shape (damping): switch closes
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 9,3 "$280\,\Omega$" i="$i$"
C1 9,3 -> 9,0 "$0.4\,\mu\mathrm{F}$" v="$v_C$" flip
wire 9,0 -> 0,0
ground 0,0
#= text 4.5,1.5 "Series RLC + source" color=purple
#+ $\omega_0 = 5000\,\mathrm{rad/s}$
#+ $\alpha = 1400\,\mathrm{s}^{-1}$ (Under)
--
$\omega_0 = \frac{1}{\sqrt{0.1\cdot 0.4\mu}} = 5000\,\mathrm{rad/s}$, $\;\alpha = \frac{280}{2(0.1)} = 1400\,\mathrm{s}^{-1} < \omega_0$ → **Underdamped**.

== 3. Choose $x(t)$ & final $x_f = x(\infty)$
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
wire 0,3 -> 6,3
R1 6,3 -> 9,3 "$280\,\Omega$"
gap 9,3 -> 9,0 v="$48\,\mathrm{V}$" flip
wire 9,0 -> 0,0
ground 0,0
#= text 4.5,1.5 "Steady state: $i=0$, $v_C=48\,\mathrm{V}$" color=blue
#+ $x = v_C,\; x_f = 48\,\mathrm{V}$
--
Series with source $\Rightarrow x = v_C$. At post-switch steady state, $L$ is a wire and $C$ is open ($i=0$), so $C$ holds the full source voltage: $x_f = 48\,\mathrm{V}$.

== 4. Start, 5. Solution & 6. Constants
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 9,3 "$280\,\Omega$"
C1 9,3 -> 9,0 "$0.4\,\mu\mathrm{F}$" v="$v_C(t)$" flip
wire 9,0 -> 0,0
ground 0,0
#= text 4.5,1.5 "$v_C(0^+)=0,\; v_C'(0^+)=0$" color=pink
#+ $v_C(0^+) = 0,\; v_C'(0^+) = 0$
#+ $\omega_d = 4800\,\mathrm{rad/s}$
#+ $B_1 = -48,\; B_2 = -14$
--
- **4. Start:** $v_C(0^+) = 0$; slope $v_C'(0^+) = \frac{i(0^+)}{C} = 0$.
- **5. Solution:** $\omega_d = \sqrt{5000^2 - 1400^2} = 4800\,\mathrm{rad/s}$; $\;v_C(t) = 48 + e^{-1400t}(B_1\cos 4800t + B_2\sin 4800t)$.
- **6. Constants:** $B_1 = 0 - 48 = -48$, $\;B_2 = \frac{0 + 1400(-48)}{4800} = -14$.
$$v_C(t) = 48 - e^{-1400t}(48\cos 4800t + 14\sin 4800t)\,\mathrm{V}$$

== 7. Other variable ($i$)
V1 0,3 -> 0,0 "$48\,\mathrm{V}$"
wire 0,3 -> 3,3
L1 3,3 -> 6,3 "$100\,\mathrm{mH}$"
R1 6,3 -> 9,3 "$280\,\Omega$" i="$i(t)$"
C1 9,3 -> 9,0 "$0.4\,\mu\mathrm{F}$" flip
wire 9,0 -> 0,0
ground 0,0
#= path 0,3 -> 9,3 -> 9,0 "$i = C\,dv_C/dt$" color=green
#+ $i(t) = 100e^{-1400t}\sin 4800t\,\mathrm{mA}$
--
Differentiate $v_C(t)$ ($i$ enters the $+$ side of $C$, so $+C\frac{dv_C}{dt}$):
$$i(t) = C\frac{dv_C}{dt} = 100e^{-1400t}\sin(4800t)\,\mathrm{mA}$$
```
''',
        r'$v_C = 48 - e^{-1400t}(48\cos 4800t + 14\sin 4800t)\,\mathrm{V}$, $i = 100e^{-1400t}\sin 4800t\,\mathrm{mA}$',
        part='Part 2',
    )

    PRAC(
        'Parallel RLC with two switches',
        'Week 10 Tutorial Q2',
        r'''At $t = 0$, SW1 closes and SW2 opens. Find $i_L(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$150\,\mathrm{V}$"
R1 0,3 -> 3,3 "$7.5\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$3750\,\Omega$"
wire 3,3 -> 6,3
C1 6,3 -> 6,0 "$250\,\mathrm{nF}$" v="$v_C$"
S1 6,3 -> 9,3 "$\mathrm{SW1}$" action=close
L1 9,3 -> 9,0 "$4\,\mathrm{H}$" i="$i_L$"
S2 9,3 -> 12,3 "$\mathrm{SW2}$" state=closed action=open
R3 12,3 -> 12,0 "$500\,\Omega$"
wire 12,3 -> 15,3
I1 15,0 -> 15,3 "$100\,\mathrm{mA}$" flip
wire 15,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Norton first, then Parallel RLC · Formula Sheet §7"
== 1. Before ($0^-$): SW1 open, SW2 closed
V1 0,3 -> 0,0 "$150\,\mathrm{V}$"
R1 0,3 -> 3,3 "$7.5\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$3750\,\Omega$"
wire 3,3 -> 6,3
gap 6,3 -> 6,0 v="$v_C(0^-)$"
wire 9,3 -> 9,0
wire 9,3 -> 12,3
R3 12,3 -> 12,0 "$500\,\Omega$"
wire 12,3 -> 15,3
I1 15,0 -> 15,3 "$100\,\mathrm{mA}$" flip
wire 15,0 -> 0,0
ground 0,0
#= path 15,3 -> 9,3 -> 9,0 "$100\,\mathrm{mA}$" color=pink
#+ $v_C(0^-) = 50\,\mathrm{V}$
#+ $i_L(0^-) = 100\,\mathrm{mA}$
--
Two separate circuits before $t=0$:
- Left ($C$ open): voltage divider $v_C(0^-) = 150\cdot\frac{3750}{7500+3750} = 50\,\mathrm{V}$.
- Right ($L$ wire shorts $500\,\Omega$): all $100\,\mathrm{mA}$ flows down $L \implies i_L(0^-) = 100\,\mathrm{mA}$.

== After switch: Norton the left side first
V1 0,3 -> 0,0 "$150\,\mathrm{V}$"
R1 0,3 -> 3,3 "$7.5\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$3750\,\Omega$"
wire 3,3 -> 9,3
C1 6,3 -> 6,0 "$250\,\mathrm{nF}$" v="$v_C$"
L1 9,3 -> 9,0 "$4\,\mathrm{H}$" i="$i_L$"
wire 9,0 -> 0,0
ground 0,0
#= region -0.8,-0.4 3.8,3.6 "Norton → 20 mA || 2500 Ω" color=accent
#+ $I_N = 20\,\mathrm{mA},\; R_{\text{eq}} = 2500\,\Omega$
--
SW2 opens (cuts off the right side) and SW1 closes. Convert $150\,\mathrm{V} + 7.5\,\mathrm{k\Omega} \to 20\,\mathrm{mA} \parallel 7.5\,\mathrm{k\Omega}$, then combine $R_{\text{eq}} = 7.5\mathrm{k}\parallel 3750 = 2500\,\Omega$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
I1 0,0 -> 0,3 "$20\,\mathrm{mA}$"
wire 0,3 -> 9,3
R2 3,3 -> 3,0 "$2500\,\Omega$"
C1 6,3 -> 6,0 "$250\,\mathrm{nF}$" v="$v_C$"
L1 9,3 -> 9,0 "$4\,\mathrm{H}$" i="$i_L$"
wire 9,0 -> 0,0
ground 0,0
#= text 4.5,3.8 "Parallel RLC + source" color=purple
#+ $\omega_0 = 1000\,\mathrm{rad/s}$
#+ $\alpha = 800\,\mathrm{s}^{-1}$ (Under)
#+ $x = i_L,\; x_f = 20\,\mathrm{mA}$
--
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{4\cdot 0.25\mu}} = 1000\,\mathrm{rad/s}$, $\;\alpha = \frac{1}{2(2500)(0.25\mu)} = 800\,\mathrm{s}^{-1} < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Parallel with source $\Rightarrow x = i_L$, $x_f = I_N = 20\,\mathrm{mA}$ ($L$ takes all source current at steady state).

== 4. Start, 5. Solution & 6. Constants
I1 0,0 -> 0,3 "$20\,\mathrm{mA}$"
wire 0,3 -> 9,3
R2 3,3 -> 3,0 "$2500\,\Omega$"
V1 6,3 -> 6,0 "$50\,\mathrm{V}$"
L1 9,3 -> 9,0 "$4\,\mathrm{H}$" i="$i_L$"
wire 9,0 -> 0,0
ground 0,0
#= text 7.5,1.5 "$v_L(0^+)=50\,\mathrm{V}$" color=green
#+ $i_L(0^+) = 0.1\,\mathrm{A},\; i_L'(0^+) = 12.5\,\mathrm{A/s}$
#+ $\omega_d = 600\,\mathrm{rad/s}$
#+ $B_1 = 80\,\mathrm{mA},\; B_2 = 127.5\,\mathrm{mA}$
--
- **4. Start:** $i_L(0^+) = 0.1\,\mathrm{A}$; parallel with $C \implies i_L'(0^+) = \frac{v_C(0^+)}{L} = \frac{50}{4} = 12.5\,\mathrm{A/s}$.
- **5. Solution:** $\omega_d = \sqrt{1000^2 - 800^2} = 600\,\mathrm{rad/s}$.
- **6. Constants** *(use A & A/s!)*: $B_1 = 0.1 - 0.02 = 0.08\,\mathrm{A}$, $\;B_2 = \frac{12.5 + 800(0.08)}{600} = 0.1275\,\mathrm{A}$.
$$i_L(t) = 20 + e^{-800t}(80\cos 600t + 127.5\sin 600t)\,\mathrm{mA}$$
```
''',
        r'$i_L(t) = 20 + e^{-800t}(80\cos 600t + 127.5\sin 600t)\,\mathrm{mA}$',
        part='Part 2',
    )

    PRAC(
        'Series RLC natural response',
        'Textbook P8.44, p. 313',
        r'''The switch has been in position $a$ for a long time and moves to position $b$ at $t=0$. Find $i(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$70\,\mathrm{V}$"
R1 0,3 -> 2,3 "$50\,\Omega$"
S1 2,3 -> 4,3 "$a$" state=closed action=open
C1 4,3 -> 4,0 "$200\,\mathrm{nF}$" v="$v_C$"
S2 4,3 -> 6,3 "$b$" action=close
R2 6,3 -> 8,3 "$200\,\Omega$" i="$i$"
L1 8,3 -> 8,0 "$100\,\mathrm{mH}$" flip
wire 8,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC, no source (P8.44) · Formula Sheet §7"
== 1. Before ($0^-$): switch at $a$
V1 0,3 -> 0,0 "$70\,\mathrm{V}$"
R1 0,3 -> 2,3 "$50\,\Omega$"
wire 2,3 -> 4,3
gap 4,3 -> 4,0 v="$70\,\mathrm{V}$"
wire 4,0 -> 0,0
ground 0,0
#+ $v_C(0^-) = 70\,\mathrm{V}$
#+ $i(0^-) = 0\,\mathrm{A}$
--
At position $a$, $C$ is open at steady state ($i=0$), so $v_C(0^-) = 70\,\mathrm{V}$ and $i(0^-) = 0$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
C1 4,3 -> 4,0 "$200\,\mathrm{nF}$" v="$v_C$"
wire 4,3 -> 6,3
R2 6,3 -> 8,3 "$200\,\Omega$" i="$i$"
L1 8,3 -> 8,0 "$100\,\mathrm{mH}$" flip
wire 8,0 -> 4,0
ground 4,0
#= text 6,1.5 "Series, no source" color=purple
#+ $\omega_0 = 7071\,\mathrm{rad/s}$
#+ $\alpha = 1000\,\mathrm{s}^{-1}$ (Under)
#+ $x = i,\; x_f = 0$
--
Switch moves to $b$ $\Rightarrow$ **Series RLC, no source**.
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{0.1\cdot 200\mathrm{n}}} = 7071\,\mathrm{rad/s}$, $\;\alpha = \frac{200}{2(0.1)} = 1000 < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Series, no source $\Rightarrow x = i$, $x_f = 0$.

== 4. Start, 5. Solution & 6. Constants
V1 4,3 -> 4,0 "$70\,\mathrm{V}$"
wire 4,3 -> 6,3
R2 6,3 -> 8,3 "$200\,\Omega$" i="$i$"
L1 8,3 -> 8,0 "$100\,\mathrm{mH}$" v="$v_L(0^+)$" flip
wire 8,0 -> 4,0
ground 4,0
#= mesh 6,1.5 "KVL" cw r=0.7 color=green
#+ $i(0^+) = 0,\; i'(0^+) = 700\,\mathrm{A/s}$
#+ $\omega_d = 7000\,\mathrm{rad/s}$
#+ $B_1 = 0,\; B_2 = 100\,\mathrm{mA}$
--
- **4. Start:** $i(0^+) = 0$. KVL clockwise ($= 0$): $-70 + 200(0) + v_L(0^+) = 0 \implies v_L(0^+) = 70\,\mathrm{V}$, so $i'(0^+) = \frac{70}{0.1} = 700\,\mathrm{A/s}$.
- **5. Solution:** $\omega_d = \sqrt{5\times 10^7 - 10^6} = 7000\,\mathrm{rad/s}$.
- **6. Constants:** $B_1 = 0$, $\;B_2 = \frac{700 + 0}{7000} = 0.1\,\mathrm{A} = 100\,\mathrm{mA}$.
$$i(t) = 100e^{-1000t}\sin(7000t)\,\mathrm{mA}$$
```
''',
        r'$i(t) = 100e^{-1000t}\sin 7000t\,\mathrm{mA}$',
        part='Part 2',
    )

    PRAC(
        'Parallel RLC natural response: all three shapes',
        'Textbook P8.5–8.7, p. 310',
        r'''A parallel RLC has $L = 250\,\mathrm{mH}$, $C = 10\,\mathrm{nF}$, $V_0 = 90\,\mathrm{V}$, $I_0 = -30\,\mathrm{mA}$ (pointing down), and no sources. Find $v(t)$ for **(a)** $R = 2\,\mathrm{k\Omega}$, **(b)** $R = 2.5\,\mathrm{k\Omega}$, and **(c)** $R = 4.167\,\mathrm{k\Omega}$.

''' + sch(r'''
C1 0,3 -> 0,0 "$10\,\mathrm{nF}$" v="$v$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" i="$i_L$"
R1 6,3 -> 6,0 "$R$"
wire 6,0 -> 0,0
'''),
        r'''
```circuitsteps
title "Parallel RLC, no source · all 3 damping shapes (§7)"
== 1. Before ($0^-$) & 3. Choose $x(t)$, final $x_f$
C1 0,3 -> 0,0 "$10\,\mathrm{nF}$" v="$90\,\mathrm{V}$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" i="$-30\,\mathrm{mA}$"
R1 6,3 -> 6,0 "$R$"
wire 6,0 -> 0,0
#= text 3,3.7 "$\omega_0 = 20\,000\,\mathrm{rad/s}$ (all 3 cases)" color=purple
#+ $v(0^-) = 90\,\mathrm{V},\; i_L(0^-) = -30\,\mathrm{mA}$
#+ $\omega_0 = 20\,000\,\mathrm{rad/s}$
#+ $x = v,\; x_f = 0$
--
Same for all three values of $R$:
- **1. Before:** $v(0^-) = 90\,\mathrm{V}$, $i_L(0^-) = -30\,\mathrm{mA}$.
- **2. Global $\omega_0$:** $\omega_0 = \frac{1}{\sqrt{0.25\cdot 10\mathrm{n}}} = 20\,000\,\mathrm{rad/s}$.
- **3. Choose $x, x_f$:** Parallel, no source $\Rightarrow x = v$, $x_f = 0$.

== (a) $R = 2\,\mathrm{k\Omega}$: Steps 2, 4, 5, 6 (Overdamped)
V1 0,3 -> 0,0 "$90\,\mathrm{V}$"
wire 0,3 -> 3,3 -> 6,3
I1 3,3 -> 3,0 "$-30\,\mathrm{mA}$"
R1 6,3 -> 6,0 "$2\,\mathrm{k\Omega}$"
wire 6,0 -> 0,0
#= text 3,3.7 "KCL: $-i_C - i_L - v/R = 0$" color=pink
#+ (a) $\alpha = 25\,000 > \omega_0$ (Over)
#+ (a) $s_{1,2} = -10\,000,\; -40\,000$
#+ (a) $v(t) = 70e^{-10000t} + 20e^{-40000t}\,\mathrm{V}$
--
- **2. Shape:** $\alpha = \frac{1}{2(2\mathrm{k})(10\mathrm{n})} = 25\,000 > \omega_0$ → **Overdamped**.
- **4. Start:** KCL at top node ($-i_C - i_L - \frac{v}{R} = 0$): $-i_C - (-30\mathrm{m}) - \frac{90}{2\mathrm{k}} = 0 \implies i_C(0^+) = -15\,\mathrm{mA} \implies v'(0^+) = \frac{-15\mathrm{m}}{10\mathrm{n}} = -1.5\times 10^6\,\mathrm{V/s}$.
- **5–6. Sol & Const:** $s_{1,2} = -10\,000, -40\,000$. Solve $A_1+A_2=90$ and $-10^4 A_1 - 4\times 10^4 A_2 = -1.5\times 10^6 \implies A_1=70,\; A_2=20$.

== (b) $R = 2.5\,\mathrm{k\Omega}$: Steps 2, 4, 5, 6 (Critical)
V1 0,3 -> 0,0 "$90\,\mathrm{V}$"
wire 0,3 -> 3,3 -> 6,3
I1 3,3 -> 3,0 "$-30\,\mathrm{mA}$"
R1 6,3 -> 6,0 "$2.5\,\mathrm{k\Omega}$"
wire 6,0 -> 0,0
#= text 3,3.7 "$\alpha = \omega_0 = 20\,000$" color=blue
#+ (b) $\alpha = 20\,000 = \omega_0$ (Crit)
#+ (b) $v(t) = (1.2\times 10^6 t + 90)e^{-20000t}\,\mathrm{V}$
--
- **2. Shape:** $\alpha = \frac{1}{2(2.5\mathrm{k})(10\mathrm{n})} = 20\,000 = \omega_0$ → **Critically damped**.
- **4. Start:** KCL: $-i_C - (-30\mathrm{m}) - \frac{90}{2.5\mathrm{k}} = 0 \implies i_C(0^+) = -6\,\mathrm{mA} \implies v'(0^+) = -6\times 10^5\,\mathrm{V/s}$.
- **5–6. Sol & Const:** $D_2 = 90$, $\;D_1 = -6\times 10^5 + 20\,000(90) = 1.2\times 10^6$.

== (c) $R = 4.167\,\mathrm{k\Omega}$: Steps 2, 4, 5, 6 (Underdamped)
V1 0,3 -> 0,0 "$90\,\mathrm{V}$"
wire 0,3 -> 3,3 -> 6,3
I1 3,3 -> 3,0 "$-30\,\mathrm{mA}$"
R1 6,3 -> 6,0 "$4.167\,\mathrm{k\Omega}$"
wire 6,0 -> 0,0
#= text 3,3.7 "$\alpha = 12\,000 < \omega_0$ (Under)" color=green
#+ (c) $\alpha = 12\,000,\; \omega_d = 16\,000$
#+ (c) $v(t) = e^{-12000t}(90\cos 16000t + 120\sin 16000t)\,\mathrm{V}$
--
- **2. Shape:** $\alpha = 12\,000 < \omega_0$ → **Underdamped**, $\omega_d = 16\,000\,\mathrm{rad/s}$.
- **4. Start:** KCL: $-i_C - (-30\mathrm{m}) - \frac{90}{4.167\mathrm{k}} = 0 \implies i_C(0^+) = +8.4\,\mathrm{mA} \implies v'(0^+) = 8.4\times 10^5\,\mathrm{V/s}$.
- **5–6. Sol & Const:** $B_1 = 90$, $\;B_2 = \frac{8.4\times 10^5 + 12\,000(90)}{16\,000} = 120$. *(Bigger $R$ in parallel = less damped!)*
```
''',
        r'(a) $70e^{-10\,000t}+20e^{-40\,000t}\,\mathrm{V}$; (b) $(1.2\times 10^6 t + 90)e^{-20\,000t}\,\mathrm{V}$; (c) $e^{-12\,000t}(90\cos 16\,000t + 120\sin 16\,000t)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'Series RLC step (critically damped, source changes value)',
        'Textbook P8.53, p. 314',
        r'''In the series RLC ($4\,\Omega$, $40\,\mathrm{mH}$, $10\,\mathrm{mF}$), the voltage source drops from $200\,\mathrm{V}$ to $100\,\mathrm{V}$ at $t=0$. Find $v_o(t)$ across the capacitor for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$v_s$"
R1 0,3 -> 3,3 "$4\,\Omega$" i="$i$"
L1 3,3 -> 6,3 "$40\,\mathrm{mH}$"
C1 6,3 -> 6,0 "$10\,\mathrm{mF}$" v="$v_o$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC, critically damped (P8.53) · Formula Sheet §7"
== 1. Before ($0^-$): steady state with $v_s = 200\,\mathrm{V}$
V1 0,3 -> 0,0 "$200\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$"
wire 3,3 -> 6,3
gap 6,3 -> 6,0 v="$200\,\mathrm{V}$" flip
wire 6,0 -> 0,0
ground 0,0
#+ $v_o(0^-) = 200\,\mathrm{V}$
#+ $i(0^-) = 0\,\mathrm{A}$
--
Before $t=0$, $L$ is a wire and $C$ is open ($i = 0$), so $v_o(0^-) = 200\,\mathrm{V}$ and $i(0^-) = 0$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$ ($v_s = 100\,\mathrm{V}$)
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$"
wire 3,3 -> 6,3
gap 6,3 -> 6,0 v="$100\,\mathrm{V}$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "$\alpha = \omega_0 = 50$ (Crit)" color=purple
#+ $\omega_0 = 50\,\mathrm{rad/s},\; \alpha = 50\,\mathrm{s}^{-1}$ (Crit)
#+ $x = v_o,\; x_f = 100\,\mathrm{V}$
--
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{0.04\cdot 0.01}} = 50\,\mathrm{rad/s}$, $\;\alpha = \frac{4}{2(0.04)} = 50 = \omega_0$ → **Critically damped**.
- **3. Choose $x, x_f$:** Series with source $\Rightarrow x = v_o$; post-switch steady state holds full $100\,\mathrm{V}$, so $x_f = 100\,\mathrm{V}$.

== 4. Start, 5. Solution & 6. Constants
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$" i="$i(0^+)=0$"
L1 3,3 -> 6,3 "$40\,\mathrm{mH}$"
C1 6,3 -> 6,0 "$10\,\mathrm{mF}$" v="$v_o(t)$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,1.5 "$v_o(0^+)=200,\; v_o'(0^+)=0$" color=green
#+ $v_o(0^+) = 200\,\mathrm{V},\; v_o'(0^+) = 0$
#+ $D_2 = 100,\; D_1 = 5000$
#+ $v_o(t) = 100 + (5000t + 100)e^{-50t}\,\mathrm{V}$
--
- **4. Start:** $v_o(0^+) = 200\,\mathrm{V}$; slope $v_o'(0^+) = \frac{i(0^+)}{C} = 0$.
- **5. Solution:** $v_o(t) = 100 + (D_1 t + D_2)e^{-50t}$.
- **6. Constants:** $D_2 = 200 - 100 = 100$, $\;D_1 = 0 + 50(100) = 5000$.
$$v_o(t) = 100 + (5000t + 100)e^{-50t}\,\mathrm{V}$$
```
''',
        r'$v_o(t) = 100 + (5000t + 100)e^{-50t}\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'Parallel RLC step (overdamped, charged capacitor)',
        'Textbook P8.27, p. 312',
        r'''The switch has been open for a long time and closes at $t=0$. Find $i_o(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$30\,\mathrm{V}$"
R1 0,3 -> 3,3 "$800\,\Omega$"
C1 3,3 -> 3,0 "$6.25\,\mu\mathrm{F}$" v="$v_C$"
S1 3,3 -> 6,3 "$t=0$" action=close
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Norton first, then Parallel RLC (P8.27) · Formula Sheet §7"
== 1. Before ($0^-$): switch open
V1 0,3 -> 0,0 "$30\,\mathrm{V}$"
R1 0,3 -> 3,3 "$800\,\Omega$"
gap 3,3 -> 3,0 v="$30\,\mathrm{V}$"
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$0\,\mathrm{A}$"
wire 6,0 -> 0,0
ground 0,0
#+ $v_C(0^-) = 30\,\mathrm{V}$
#+ $i_o(0^-) = 0\,\mathrm{A}$
--
Switch open before $t=0$: $C$ charges to the full $30\,\mathrm{V}$ ($v_C(0^-) = 30\,\mathrm{V}$), and $L$ is isolated ($i_o(0^-) = 0$).

== After switch: Norton the source + resistor first
V1 0,3 -> 0,0 "$30\,\mathrm{V}$"
R1 0,3 -> 3,3 "$800\,\Omega$"
wire 3,3 -> 6,3
C1 3,3 -> 3,0 "$6.25\,\mu\mathrm{F}$" v="$v_C$"
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$"
wire 6,0 -> 0,0
ground 0,0
#= region -0.8,-0.4 3.4,3.6 "Norton → 37.5 mA || 800 Ω" color=accent
#+ $I_N = 37.5\,\mathrm{mA},\; R = 800\,\Omega$
--
Switch closes. $30\,\mathrm{V}$ in series with $800\,\Omega$ becomes $I_N = \frac{30}{800} = 37.5\,\mathrm{mA}$ in parallel with $800\,\Omega$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
I1 0,0 -> 0,3 "$37.5\,\mathrm{mA}$"
wire 0,3 -> 6,3
R1 2,3 -> 2,0 "$800\,\Omega$"
C1 4,3 -> 4,0 "$6.25\,\mu\mathrm{F}$" v="$v_C$"
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$"
wire 6,0 -> 0,0
ground 0,0
#= text 3,3.7 "Parallel RLC + source" color=purple
#+ $\omega_0 = 80\,\mathrm{rad/s},\; \alpha = 100\,\mathrm{s}^{-1}$ (Over)
#+ $x = i_o,\; x_f = 37.5\,\mathrm{mA}$
--
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{25\cdot 6.25\mu}} = 80\,\mathrm{rad/s}$, $\;\alpha = \frac{1}{2(800)(6.25\mu)} = 100 > \omega_0$ → **Overdamped**.
- **3. Choose $x, x_f$:** Parallel with source $\Rightarrow x = i_o$, $x_f = I_N = 37.5\,\mathrm{mA}$.

== 4. Start, 5. Solution & 6. Constants
I1 0,0 -> 0,3 "$37.5\,\mathrm{mA}$"
wire 0,3 -> 6,3
R1 2,3 -> 2,0 "$800\,\Omega$"
V1 4,3 -> 4,0 "$30\,\mathrm{V}$"
L1 6,3 -> 6,0 "$25\,\mathrm{H}$" i="$i_o$"
wire 6,0 -> 0,0
ground 0,0
#= text 5,1.5 "$v_L(0^+)=30\,\mathrm{V}$" color=green
#+ $i_o(0^+) = 0,\; i_o'(0^+) = 1.2\,\mathrm{A/s}$
#+ $s_{1,2} = -40,\; -160$
#+ $A_1 = -40\,\mathrm{mA},\; A_2 = 2.5\,\mathrm{mA}$
--
- **4. Start:** $i_o(0^+) = 0$; parallel with $C \implies i_o'(0^+) = \frac{v_C(0^+)}{L} = \frac{30}{25} = 1.2\,\mathrm{A/s}$.
- **5. Solution:** $s_{1,2} = -100 \pm \sqrt{100^2 - 80^2} = -40, -160$.
- **6. Constants:** Solve $A_1 + A_2 = 0 - 0.0375$ and $-40A_1 - 160A_2 = 1.2 \implies A_1 = -40\,\mathrm{mA},\; A_2 = 2.5\,\mathrm{mA}$.
$$i_o(t) = 37.5 - 40e^{-40t} + 2.5e^{-160t}\,\mathrm{mA}$$
```
''',
        r'$i_o(t) = 37.5 - 40e^{-40t} + 2.5e^{-160t}\,\mathrm{mA}$',
        part='Part 2',
    )

    PRAC(
        'Series RLC natural (overdamped, two quantities)',
        'Textbook P8.45, p. 314',
        r'''The switch opens at $t=0$ leaving the $5\,\mathrm{k\Omega} + 1\,\mathrm{H} + 250\,\mathrm{nF}$ loop. Find $i_o(t)$ and $v_o(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,4 -> 0,0 "$120\,\mathrm{V}$"
R1 0,4 -> 3,4 "$3\,\mathrm{k\Omega}$"
S1 3,4 -> 6,4 "$t=0$" state=closed action=open
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$i_o$"
L1 6,2 -> 6,0 "$1\,\mathrm{H}$"
wire 6,4 -> 9,4
C1 9,4 -> 9,0 "$250\,\mathrm{nF}$" v="$v_o$" flip
wire 9,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC, overdamped + derived v_o (P8.45) · Formula Sheet §7"
== 1. Before ($0^-$): switch closed
V1 0,4 -> 0,0 "$120\,\mathrm{V}$"
R1 0,4 -> 3,4 "$3\,\mathrm{k\Omega}$"
wire 3,4 -> 6,4
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$i_o$"
wire 6,2 -> 6,0
wire 6,4 -> 9,4
gap 9,4 -> 9,0 v="$75\,\mathrm{V}$" flip
wire 9,0 -> 0,0
ground 0,0
#= path 0,4 -> 6,4 -> 6,0 "$15\,\mathrm{mA}$" color=pink
#+ $i_o(0^-) = 15\,\mathrm{mA}$
#+ $v_o(0^-) = 75\,\mathrm{V}$
--
$L$ is a wire and $C$ is open: $i_o(0^-) = \frac{120}{3\mathrm{k}+5\mathrm{k}} = 15\,\mathrm{mA}$, and divider $v_o(0^-) = 120\cdot\frac{5}{8} = 75\,\mathrm{V}$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$i_o$"
L1 6,2 -> 6,0 "$1\,\mathrm{H}$"
wire 6,4 -> 9,4
C1 9,4 -> 9,0 "$250\,\mathrm{nF}$" v="$v_o$" flip
wire 9,0 -> 6,0
ground 6,0
#= text 7.5,2 "Series, no source" color=purple
#+ $\omega_0 = 2000\,\mathrm{rad/s}$
#+ $\alpha = 2500\,\mathrm{s}^{-1}$ (Over)
#+ $x = i_o,\; x_f = 0$
--
Switch opens, cutting off the $120\,\mathrm{V}$ source $\Rightarrow$ **Series RLC, no source**.
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{1\cdot 250\mathrm{n}}} = 2000\,\mathrm{rad/s}$, $\;\alpha = \frac{5000}{2(1)} = 2500 > \omega_0$ → **Overdamped**.
- **3. Choose $x, x_f$:** Series, no source $\Rightarrow x = i_o$, $x_f = 0$.

== 4. Start, 5. Solution & 6. Constants
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$15\,\mathrm{mA}$"
L1 6,2 -> 6,0 "$1\,\mathrm{H}$" v="$v_L(0^+)$"
wire 6,4 -> 9,4
V1 9,4 -> 9,0 "$75\,\mathrm{V}$" flip
wire 9,0 -> 6,0
ground 6,0
#= mesh 7.5,2 "KVL" ccw r=0.7 color=blue
#+ $i_o(0^+) = 15\,\mathrm{mA},\; i_o'(0^+) = 0$
#+ $s_{1,2} = -1000,\; -4000$
#+ $i_o(t) = 20e^{-1000t} - 5e^{-4000t}\,\mathrm{mA}$
--
- **4. Start:** $i_o(0^+) = 15\,\mathrm{mA}$. KVL around right loop ($= 0$): $-v_o(0^+) + 5000\,i_o(0^+) + v_L(0^+) = 0 \implies -75 + 75 + v_L(0^+) = 0 \implies v_L(0^+) = 0 \implies i_o'(0^+) = 0$.
- **5. Solution:** $s_{1,2} = -2500 \pm \sqrt{2500^2 - 2000^2} = -1000, -4000$.
- **6. Constants:** Solve $A_1 + A_2 = 15\,\mathrm{mA}$ and $-1000A_1 - 4000A_2 = 0 \implies A_1 = 20\,\mathrm{mA},\; A_2 = -5\,\mathrm{mA}$.

== 7. Other variable ($v_o$)
R2 6,4 -> 6,2 "$5\,\mathrm{k\Omega}$" i="$i_o(t)$"
L1 6,2 -> 6,0 "$1\,\mathrm{H}$"
wire 6,4 -> 9,4
C1 9,4 -> 9,0 "$250\,\mathrm{nF}$" v="$v_o(t)$" flip
wire 9,0 -> 6,0
ground 6,0
#= text 7.5,2 "$-v_o+5\mathrm{k}\,i_o+L\,di_o/dt=0$" color=green
#+ $v_o(t) = 80e^{-1000t} - 5e^{-4000t}\,\mathrm{V}$
--
By KVL ($-v_o + 5000\,i_o + L\frac{di_o}{dt} = 0$):
$$v_o(t) = 5000\,i_o + L\frac{di_o}{dt} = 80e^{-1000t} - 5e^{-4000t}\,\mathrm{V}$$
*(Check at $t=0$: $80 - 5 = 75\,\mathrm{V} = v_o(0^-)$ ✓)*
```
''',
        r'$i_o = 20e^{-1000t}-5e^{-4000t}\,\mathrm{mA}$, $v_o = 80e^{-1000t}-5e^{-4000t}\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'Series RLC: critical R + sign rule, and reverse from roots',
        'Textbook P8.42 & P8.41, p. 313',
        r'''**(P8.42)** A series RLC has $L = 250\,\mathrm{mH}$, $C = 160\,\mathrm{nF}$, $v_C(0) = 90\,\mathrm{V}$, $i(0) = 24\,\mathrm{mA}$ (leaving the $+$ plate of $C$). Find $R$ for critical damping, then find $v_C(t)$.

''' + sch(r'''
C1 0,3 -> 0,0 "$160\,\mathrm{nF}$" v="$v_C$"
R1 0,3 -> 3,3 "$R$" i="$i$"
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" flip
wire 3,0 -> 0,0
''') + r'''

**(P8.41)** A series RLC natural response has roots $s_1 = -4000, s_2 = -16\,000\,\mathrm{s}^{-1}$, $C = 0.3125\,\mu\mathrm{F}$, $i(0) = 0$, and initial capacitor energy $W_0 = 90\,\mu\mathrm{J}$. Find $L, R, i(t)$, its maximum value, and $v_L(t)$.''',
        r'''
```circuitsteps
title "Extras (Crit R & Given roots) + Steps 4–7 · P8.42 & P8.41"
== P8.42 · Step 2 (Crit R) & Step 4 (Sign rule on $v_C'$)
C1 0,3 -> 0,0 "$160\,\mathrm{nF}$" v="$90\,\mathrm{V}$"
R1 0,3 -> 3,3 "$2500\,\Omega$" i="$24\,\mathrm{mA}$"
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" flip
wire 3,0 -> 0,0
#= path 0,3 -> 3,3 "$i$ leaves $+$" color=pink
#+ P8.42: $R_c = 2500\,\Omega,\; \alpha=\omega_0=5000$
#+ P8.42: $v_C'(0^+) = -150\,000\,\mathrm{V/s}$
#+ P8.42: $v_C(t) = (90 + 300\,000t)e^{-5000t}\,\mathrm{V}$
--
- **Crit $R$ (Extras):** $R_c = 2\sqrt{L/C} = 2\sqrt{0.25/160\mathrm{n}} = 2500\,\Omega \implies \alpha = \omega_0 = 5000$.
- **4. Start (sign rule!):** $i$ **leaves** the $+$ plate of $C \implies v_C'(0^+) = -\frac{i(0^+)}{C} = -\frac{0.024}{160\mathrm{n}} = -150\,000\,\mathrm{V/s}$.
- **5–6. Sol & Const:** $D_2 = 90$, $\;D_1 = -150\,000 + 5000(90) = 300\,000 \implies v_C(t) = (90 + 300\,000t)e^{-5000t}\,\mathrm{V}$.

== P8.41 · Extras (Given roots) → $L, R$ & Step 4 Start
V1 0,3 -> 0,0 "$24\,\mathrm{V}$"
R1 0,3 -> 3,3 "$10\,\mathrm{k\Omega}$" i="$i(0^+)=0$"
L1 3,3 -> 3,0 "$0.5\,\mathrm{H}$" v="$v_L(0^+)$" flip
wire 3,0 -> 0,0
#= mesh 1.5,1.5 "KVL" cw r=0.7 color=blue
#+ P8.41: $\alpha = 10\,000,\; \omega_0^2 = 6.4\times 10^7$
#+ P8.41: $L = 0.5\,\mathrm{H},\; R = 10\,\mathrm{k\Omega}$
#+ P8.41: $V_0 = 24\,\mathrm{V},\; i'(0^+) = 48\,\mathrm{A/s}$
--
- **Given roots (Extras):** $\alpha = -\frac{-4000-16\,000}{2} = 10\,000$, $\;\omega_0^2 = (-4000)(-16\,000) = 6.4\times 10^7$.
  So $L = \frac{1}{\omega_0^2 C} = 0.5\,\mathrm{H}$ and $R = 2\alpha L = 10\,\mathrm{k\Omega}$.
- **4. Start:** $W_0 = \frac{1}{2}CV_0^2 \implies V_0 = \sqrt{\frac{2(90\mu)}{0.3125\mu}} = 24\,\mathrm{V}$. KVL: $-24 + 0 + v_L(0^+) = 0 \implies i'(0^+) = \frac{24}{0.5} = 48\,\mathrm{A/s}$.

== P8.41 · Steps 5–7 ($i(t)$, peak & $v_L$)
C1 0,3 -> 0,0 "$0.3125\,\mu\mathrm{F}$"
R1 0,3 -> 3,3 "$10\,\mathrm{k\Omega}$" i="$i(t)$"
L1 3,3 -> 3,0 "$0.5\,\mathrm{H}$" v="$v_L(t)$" flip
wire 3,0 -> 0,0
#= text 1.5,1.5 "$i_{\max}=1.890\,\mathrm{mA}$" color=green
#+ P8.41: $i(t) = 4(e^{-4000t} - e^{-16000t})\,\mathrm{mA}$
#+ P8.41: $t_{\text{pk}} = 115.5\,\mu\mathrm{s},\; i_{\max} = 1.890\,\mathrm{mA}$
#+ P8.41: $v_L(t) = -8e^{-4000t} + 32e^{-16000t}\,\mathrm{V}$
--
- **5–6. Sol & Const:** $A_1+A_2=0$ and $-4000A_1-16\,000A_2=48 \implies A_1=4\,\mathrm{mA},\; A_2=-4\,\mathrm{mA}$.
- **7. Peak & $v_L$:** $i'(t)=0 \implies e^{12\,000t}=4 \implies t=115.5\,\mu\mathrm{s}$, $i_{\max}=1.890\,\mathrm{mA}$. $v_L = L\frac{di}{dt} = -8e^{-4000t}+32e^{-16\,000t}\,\mathrm{V}$.
```
''',
        r'P8.42: $R=2500\,\Omega$, $v_C=(90+300\,000t)e^{-5000t}\,\mathrm{V}$; P8.41: $L=0.5\,\mathrm{H}$, $R=10\,\mathrm{k\Omega}$, $i=4(e^{-4000t}-e^{-16\,000t})\,\mathrm{mA}$, $i_{\max}=1.890\,\mathrm{mA}$ at $115.5\,\mu\mathrm{s}$',
        part='Part 2',
    )

    PRAC(
        'Series RLC step + derived current',
        'Textbook P8.49 & P8.50, p. 314',
        r'''The switch moves from $a$ to $b$ at $t=0$. Find $v_C(t)$ and $i(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$80\,\mathrm{V}$"
R1 0,3 -> 3,3 "$9\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$15\,\mathrm{k\Omega}$"
S1 3,3 -> 6,3 "$a$" state=closed action=open
C1 6,3 -> 6,0 "$2\,\mu\mathrm{F}$" v="$v_C$"
S2 6,3 -> 9,3 "$b$" action=close
R3 9,3 -> 12,3 "$80\,\Omega$" i_rev="$i$"
L1 12,3 -> 15,3 "$5\,\mathrm{mH}$"
V2 15,3 -> 15,0 "$100\,\mathrm{V}$" flip
wire 15,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Series RLC with source (P8.49 & P8.50) · Formula Sheet §7"
== 1. Before ($0^-$): switch at $a$
V1 0,3 -> 0,0 "$80\,\mathrm{V}$"
R1 0,3 -> 3,3 "$9\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$15\,\mathrm{k\Omega}$"
wire 3,3 -> 6,3
gap 6,3 -> 6,0 v="$50\,\mathrm{V}$"
wire 6,0 -> 0,0
ground 0,0
#+ $v_C(0^-) = 50\,\mathrm{V}$
#+ $i(0^-) = 0\,\mathrm{A}$
--
At $a$, $C$ is open across the $15\,\mathrm{k\Omega}$: divider $v_C(0^-) = 80\cdot\frac{15}{9+15} = 50\,\mathrm{V}$, $i(0^-) = 0$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$ (switch at $b$)
C1 6,3 -> 6,0 "$2\,\mu\mathrm{F}$" v="$v_C$"
wire 6,3 -> 9,3
R3 9,3 -> 12,3 "$80\,\Omega$" i_rev="$i$"
L1 12,3 -> 15,3 "$5\,\mathrm{mH}$"
V2 15,3 -> 15,0 "$100\,\mathrm{V}$" flip
wire 15,0 -> 6,0
ground 6,0
#= text 10.5,1.5 "Series RLC + source" color=purple
#+ $\omega_0 = 10\,000\,\mathrm{rad/s}$
#+ $\alpha = 8000\,\mathrm{s}^{-1}$ (Under)
#+ $x = v_C,\; x_f = 100\,\mathrm{V}$
--
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{5\mathrm{m}\cdot 2\mu}} = 10\,000\,\mathrm{rad/s}$, $\;\alpha = \frac{80}{2(5\mathrm{m})} = 8000 < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Series with source $\Rightarrow x = v_C$, $x_f = V_s = 100\,\mathrm{V}$.

== 4. Start, 5. Solution & 6. Constants
V1 6,3 -> 6,0 "$50\,\mathrm{V}$"
wire 6,3 -> 9,3
R3 9,3 -> 12,3 "$80\,\Omega$" i_rev="$0\,\mathrm{A}$"
L1 12,3 -> 15,3 "$5\,\mathrm{mH}$"
V2 15,3 -> 15,0 "$100\,\mathrm{V}$" flip
wire 15,0 -> 6,0
ground 6,0
#+ $v_C(0^+) = 50\,\mathrm{V},\; v_C'(0^+) = 0$
#+ $\omega_d = 6000\,\mathrm{rad/s}$
#+ $B_1 = -50,\; B_2 = -66.67$
--
- **4. Start:** $v_C(0^+) = 50\,\mathrm{V}$; slope $v_C'(0^+) = \frac{i(0^+)}{C} = 0$.
- **5. Solution:** $\omega_d = \sqrt{10\,000^2 - 8000^2} = 6000\,\mathrm{rad/s}$.
- **6. Constants:** $B_1 = 50 - 100 = -50$, $\;B_2 = \frac{0 + 8000(-50)}{6000} = -66.67$.
$$v_C(t) = 100 - e^{-8000t}(50\cos 6000t + 66.67\sin 6000t)\,\mathrm{V}$$

== 7. Other variable ($i$)
C1 6,3 -> 6,0 "$2\,\mu\mathrm{F}$" v="$v_C(t)$"
wire 6,3 -> 9,3
R3 9,3 -> 12,3 "$80\,\Omega$" i_rev="$i(t)$"
L1 12,3 -> 15,3 "$5\,\mathrm{mH}$"
V2 15,3 -> 15,0 "$100\,\mathrm{V}$" flip
wire 15,0 -> 6,0
ground 6,0
#= path 15,3 -> 6,3 -> 6,0 "$i = C\,dv_C/dt$" color=green
#+ $i(t) = 1.667e^{-8000t}\sin 6000t\,\mathrm{A}$
--
Current $i$ enters the $+$ side of $C$, so $i(t) = C\frac{dv_C}{dt} = 1.667e^{-8000t}\sin(6000t)\,\mathrm{A}$.
```
''',
        r'$v_C = 100 - e^{-8000t}(50\cos 6000t + 66.67\sin 6000t)\,\mathrm{V}$, $i = 1.667e^{-8000t}\sin 6000t\,\mathrm{A}$',
        part='Part 2',
    )

    # ---- 2.2 SINUSOIDS, PHASORS, IMPEDANCE -----------------------------------
    H3('2.2 · Sinusoids, phasors and impedance (1 h)')

    P(r'''
**Main idea:** AC steady state is DC with complex numbers. Every voltage and current runs at the same $\omega$ as the source, so you drop the $\omega t$ while solving and put it back at the end.

**The four rules**
1. **Cosine first:** $\sin(x) = \cos(x - 90^\circ)$ and $-\cos(x) = \cos(x + 180^\circ)$.
2. **Phasor:** $V_m\cos(\omega t + \phi)$ becomes $\mathbf{V} = V_m\angle\phi$.
3. **Complex math:** add and subtract in rectangular ($a + jb$). Multiply and divide in polar ($c\angle\theta$).
4. **Impedance:**

$$
Z_R = R,\qquad Z_L = j\omega L,\qquad Z_C = \frac{-j}{\omega C}
$$

In an inductor, voltage leads current by $90^\circ$. In a capacitor, current leads voltage by $90^\circ$ ("ELI the ICE man").
''')

    CO('warning', r'''
**Angle trap:** your calculator's $\tan^{-1}(b/a)$ only gives angles between $-90^\circ$ and $+90^\circ$. If the real part $a$ is negative, add $180^\circ$. For example, $-1 + j1$ is $1.414\angle 135^\circ$, not $\angle -45^\circ$.
''')

    WORKED(
        'Phasor transforms & adding sinusoids',
        'Eren W10 p17',
        r'''Find the phasor of: **(a)** $v = 170\cos(377t - 40^\circ)\,\mathrm{V}$; **(b)** $i = 10\sin(1000t + 20^\circ)\,\mathrm{A}$; **(c)** $i = 5\cos(\omega t + 36.87^\circ) + 10\cos(\omega t - 53.13^\circ)\,\mathrm{A}$; **(d)** $v = 300\cos(\omega t + 45^\circ) - 100\cos(\omega t - 60^\circ)\,\mathrm{mV}$.''',
        r'''
**Method:** sinusoids and phasors (Formula Sheet §8).

**Working.**
- **(a)** Already $+\cos$ → $\mathbf{V} = 170\angle -40^\circ\,\mathrm{V}$.
- **(b)** Convert $\sin$ to $+\cos$ ($\sin x = \cos(x - 90^\circ)$): $10\cos(1000t - 70^\circ) \implies \mathbf{I} = 10\angle -70^\circ\,\mathrm{A}$.
- **(c)** Polar $\to$ Rect, add, then Rect $\to$ Polar:
  $$5\angle 36.87^\circ + 10\angle -53.13^\circ = (4 + j3) + (6 - j8) = 10 - j5 = 11.18\angle -26.57^\circ\,\mathrm{A}$$
- **(d)** Polar $\to$ Rect, subtract, then Rect $\to$ Polar:
  $$300\angle 45^\circ - 100\angle -60^\circ = (212.1 + j212.1) - (50 - j86.6) = 162.1 + j298.7 = 339.9\angle 61.51^\circ\,\mathrm{mV}$$

**Takeaway:** Never add magnitudes or angles directly. Go to rectangular to add/subtract, then back to polar.
''',
        r'(a) $170\angle -40^\circ\,\mathrm{V}$; (b) $10\angle -70^\circ\,\mathrm{A}$; (c) $11.18\angle -26.57^\circ\,\mathrm{A}$; (d) $339.9\angle 61.51^\circ\,\mathrm{mV}$',
        part='Part 2',
    )

    PRAC(
        'Reading sinusoids, evaluating & triangle RMS',
        'Eren W10 p7, p8 & p9',
        r'''**(a)** A sinusoidal current has $I_m = 20\,\mathrm{A}$, $T = 1\,\mathrm{ms}$, and $i(0) = 10\,\mathrm{A}$. Write $i(t)$ and find $I_{\text{rms}}$.
**(b)** For $v = 300\cos(120\pi t + 30^\circ)\,\mathrm{V}$, find $f, T, V_{\text{rms}}$, and $v(2.778\,\mathrm{ms})$.
**(c)** Find the rms value of a symmetric triangular wave with peak $I_p$.''',
        r'''
**Method:** sinusoids and RMS (Formula Sheet §8).

**Working.**
- **(a)** $f = 1/T = 1000\,\mathrm{Hz}$, $\omega = 2\pi f = 6283\,\mathrm{rad/s}$. At $t=0$, $20\cos\phi = 10 \implies \cos\phi = 0.5 \implies \phi = +60^\circ$ *(lecture/textbook choice; $-60^\circ$ also fits)*. $I_{\text{rms}} = 20/\sqrt{2} = 14.14\,\mathrm{A}$.
- **(b)** $\omega = 120\pi \implies f = 60\,\mathrm{Hz}$, $T = 16.67\,\mathrm{ms}$, $V_{\text{rms}} = 300/\sqrt{2} = 212.1\,\mathrm{V}$. At $t = 2.778\,\mathrm{ms}$, $120\pi t = \frac{\pi}{3} = 60^\circ$, so $v = 300\cos(60^\circ + 30^\circ) = 0\,\mathrm{V}$.
- **(c)** By symmetry, integrate over one quarter-period where $i(t) = \frac{4I_p}{T}t$:
  $$I_{\text{rms}} = \sqrt{\frac{4}{T}\int_0^{T/4}\left(\frac{4I_p}{T}t\right)^2 dt} = \frac{I_p}{\sqrt{3}}$$

**Takeaway:** When you evaluate $\cos(\omega t + \phi)$, $\omega t$ is in radians. Convert it to degrees before adding $\phi$.
''',
        r'(a) $20\cos(6283t+60^\circ)\,\mathrm{A}$, $14.14\,\mathrm{A}$; (b) $60\,\mathrm{Hz}$, $16.67\,\mathrm{ms}$, $212.1\,\mathrm{V}$, $0\,\mathrm{V}$; (c) $I_p/\sqrt{3}$',
        part='Part 2',
    )

    PRAC(
        'Inverse phasors & the quadrant trap',
        'Eren W10 p18',
        r'''Find the time-domain sinusoid for: **(a)** $\mathbf{V} = 18.6\angle -54^\circ\,\mathrm{V}$; **(b)** $\mathbf{I} = 20\angle 45^\circ - 50\angle -30^\circ\,\mathrm{mA}$; **(c)** $\mathbf{V} = 20 + j80 - 30\angle 15^\circ\,\mathrm{V}$.''',
        r'''
**Method:** complex numbers (Formula Sheet §8). If $a < 0$, add $180^\circ$ to $\tan^{-1}(b/a)$.

**Working.**
- **(a)** $18.6\cos(\omega t - 54^\circ)\,\mathrm{V}$.
- **(b)** $(14.14 + j14.14) - (43.30 - j25) = -29.16 + j39.14\,\mathrm{mA}$.
  Since $a = -29.16 < 0$, $\theta = \tan^{-1}\!\left(\frac{39.14}{-29.16}\right) + 180^\circ = -53.32^\circ + 180^\circ = +126.68^\circ$, magnitude $= 48.81\,\mathrm{mA}$.
- **(c)** $(20 + j80) - (28.98 + j7.76) = -8.98 + j72.24\,\mathrm{V}$ ($a < 0$ again) $\implies 72.79\angle 97.08^\circ\,\mathrm{V} \implies 72.79\cos(\omega t + 97.08^\circ)\,\mathrm{V}$.

**Takeaway:** $\tan^{-1}(b/a)$ only gives $-90^\circ$ to $+90^\circ$. If $a < 0$, add $180^\circ$.
''',
        r'(a) $18.6\cos(\omega t-54^\circ)\,\mathrm{V}$; (b) $48.81\cos(\omega t+126.68^\circ)\,\mathrm{mA}$; (c) $72.79\cos(\omega t+97.08^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'Single inductor, single capacitor & finding C from V, I',
        'Eren W10 p24, p25 & Week 11 Tutorial Q1',
        r'''**(a)** A $20\,\mathrm{mH}$ inductor carries $i = 10\cos(10\,000t + 30^\circ)\,\mathrm{mA}$. Find $v(t)$.
**(b)** A $5\,\mu\mathrm{F}$ capacitor has $v = 30\cos(4000t + 25^\circ)\,\mathrm{V}$. Find $i(t)$.
**(c) ★ Week 11 Tut Q1:** A capacitor at $f = 50\,\mathrm{kHz}$ has $v = 50\cos(\omega t)\,\mathrm{V}$ and $I_m = 3.1416\,\mathrm{A}$. Find $\omega$, current phase, $X_C$, $C$, and $Z$.''',
        r'''
**Method:** Formula Sheet **§9 · Impedance** (1. Impedance → 3. Ohm's Law).

**Working.**
- **(a) Inductor:**
  1. **Impedance (§9.1):** $Z_L = j\omega L = j(10\,000)(20\mathrm{m}) = j200 = 200\angle 90^\circ\,\Omega$.
  2. **Ohm's Law (§9.3):** $\mathbf{V} = \mathbf{I}Z_L = (0.01\angle 30^\circ)(200\angle 90^\circ) = 2\angle 120^\circ\,\mathrm{V} \implies v(t) = 2\cos(10\,000t + 120^\circ)\,\mathrm{V}$.
- **(b) Capacitor:**
  1. **Impedance (§9.1):** $Z_C = \frac{-j}{\omega C} = \frac{-j}{(4000)(5\mu)} = -j50 = 50\angle -90^\circ\,\Omega$.
  2. **Ohm's Law (§9.3):** $\mathbf{I} = \frac{\mathbf{V}}{Z_C} = \frac{30\angle 25^\circ}{50\angle -90^\circ} = 0.6\angle 115^\circ\,\mathrm{A} \implies i(t) = 0.6\cos(4000t + 115^\circ)\,\mathrm{A}$.
- **(c) Find $C$ from $\mathbf{V}, \mathbf{I}$:**
  1. **Frequency:** $\omega = 2\pi(50\,\mathrm{kHz}) = 314\,159\,\mathrm{rad/s}$.
  2. **Ohm's Law (§9.3):** $|Z_C| = \frac{V_m}{I_m} = \frac{50}{3.1416} = 15.92\,\Omega$. Since a capacitor is $-j$ (§9.1), $Z_C = -j15.92\,\Omega$ ($X_C = -15.92\,\Omega$), so $\mathbf{I} = \frac{50\angle 0^\circ}{15.92\angle -90^\circ} = 3.14\angle +90^\circ\,\mathrm{A}$ (phase $+90^\circ$).
  3. **Solve for $C$ (§9.1):** $C = \frac{1}{\omega |X_C|} = 0.2\,\mu\mathrm{F}$.

**Takeaway:** Inductor $= +j$ ($\angle +90^\circ$), capacitor $= -j$ ($\angle -90^\circ$). Then just use $\mathbf{V}=\mathbf{I}Z$.
''',
        r'(a) $2\cos(10\,000t+120^\circ)\,\mathrm{V}$; (b) $0.6\cos(4000t+115^\circ)\,\mathrm{A}$; (c) $\omega=314.2\,\mathrm{krad/s}$, $+90^\circ$, $X_C=-15.92\,\Omega$, $C=0.2\,\mu\mathrm{F}$',
        part='Part 2',
    )

    PRAC(
        'Sum of sinusoids & impedance lag time',
        'Textbook P9.11(a)(b) & P9.14, p. 362–363',
        r'''**(P9.11)** Combine into a single cosine: **(a)** $100\cos(300t + 45^\circ) + 500\cos(300t - 60^\circ)$; **(b)** $250\cos(377t + 30^\circ) - 150\sin(377t + 140^\circ)$.
**(P9.14)** Terminals have $v = 150\cos(8000\pi t + 20^\circ)\,\mathrm{V}$ and $i = 30\sin(8000\pi t + 38^\circ)\,\mathrm{A}$. Find $Z$ and how many microseconds $i$ lags $v$.''',
        r'''
**Method:** Formula Sheet **§8 (Phasors)** & **§9.3 ($Z = \mathbf{V}/\mathbf{I}$)**.

**Working.**
- **P9.11(a):** $100\angle 45^\circ + 500\angle -60^\circ = (70.71+j70.71) + (250-j433.0) = 320.7 - j362.3 = 483.9\angle -48.48^\circ$.
- **P9.11(b):** $\sin(377t+140^\circ) = \cos(377t+50^\circ)$, so $250\angle 30^\circ - 150\angle 50^\circ = 120.1 + j10.09 = 120.5\angle 4.80^\circ$.
- **P9.14:**
  1. **Phasors (§8):** $\mathbf{V} = 150\angle 20^\circ$, $\;\mathbf{I} = 30\angle(38^\circ - 90^\circ) = 30\angle -52^\circ\,\mathrm{A}$.
  2. **Ohm's Law (§9.3):** $Z = \frac{\mathbf{V}}{\mathbf{I}} = \frac{150\angle 20^\circ}{30\angle -52^\circ} = 5\angle 72^\circ = 1.545 + j4.755\,\Omega$.
  3. **Lag time:** $i$ lags $v$ by $72^\circ$. With $f = 4000\,\mathrm{Hz}$ ($T = 250\,\mu\mathrm{s}$), lag time $= \frac{72^\circ}{360^\circ}(250\,\mu\mathrm{s}) = 50\,\mu\mathrm{s}$.
''',
        r'P9.11: (a) $483.9\cos(300t-48.48^\circ)$, (b) $120.5\cos(377t+4.80^\circ)$; P9.14: $Z=5\angle 72^\circ\,\Omega$, $50\,\mu\mathrm{s}$',
        part='Part 2',
    )

    # ---- 2.3 AC CIRCUIT ANALYSIS + 9.12 PHASOR DIAGRAMS ----------------------
    H3('2.3 · AC circuit analysis (1.5 h)')

    P(r'''
**Follow Formula Sheet §10 (4 steps):**
1. **Find $\omega$ & convert sources to phasors** (make $+\cos$ first, §8).
2. **Swap $R, L, C$ for impedances** ($Z_R=R$, $Z_L=j\omega L$, $Z_C=\frac{-j}{\omega C}$, §9).
3. **Solve like DC** (dividers, nodal KCL $=0$, mesh KVL $=0$, Thévenin), using complex math (**add/sub in Rect, mul/div in Polar**).
4. **Convert answer back to time:** $M\angle\theta \to M\cos(\omega t+\theta)$.

One clean circuit per question below, ordered from easiest to exam-level.
''')

    WORKED(
        'Simple series RLC in AC',
        'Eren W11 p5',
        r'''A $90\,\Omega$ resistor, $32\,\mathrm{mH}$ inductor, and $5\,\mu\mathrm{F}$ capacitor are in series with $v_s = 750\cos(5000t + 30^\circ)\,\mathrm{V}$. Find $i(t)$.

''' + sch(r'''
V1 0,2 -> 0,0 "$750\cos(5000t+30^\circ)$"
R1 0,2 -> 3,2 "$90\,\Omega$" i="$i(t)$"
L1 3,2 -> 6,2 "$32\,\mathrm{mH}$"
C1 6,2 -> 6,0 "$5\,\mu\mathrm{F}$"
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Simple Series RLC · Formula Sheet §8, §9, §10"
== 1. Find ω & Source Phasor (§8)
V1 0,2 -> 0,0 "$750\angle 30^\circ$"
R1 0,2 -> 3,2 "$90\,\Omega$"
L1 3,2 -> 6,2 "$32\,\mathrm{mH}$"
C1 6,2 -> 6,0 "$5\,\mu\mathrm{F}$"
wire 6,0 -> 0,0
ground 0,0
#= text 3,1 "Already +cos → read M∠φ" color=blue
#+ $\omega = 5000\,\mathrm{rad/s}$
#+ $\mathbf{V}_s = 750\angle 30^\circ\,\mathrm{V}$
--
- **§10 Step 1 (§8 Sinusoid $\to$ Phasor):** compare $750\cos(5000t + 30^\circ)$ with $V_m\cos(\omega t + \phi)$:
  - Peak $V_m = 750\,\mathrm{V}$, phase $\phi = +30^\circ$, angular freq $\omega = 5000\,\mathrm{rad/s}$.
  - Already $+\cos$, so $\mathbf{V}_s = 750\angle 30^\circ\,\mathrm{V}$.

== 2. Swap R, L, C for Impedances (§9)
V1 0,2 -> 0,0 "$750\angle 30^\circ$"
R1 0,2 -> 3,2 "$90\,\Omega$"
L1 3,2 -> 6,2 "$j160\,\Omega$"
C1 6,2 -> 6,0 "$-j40\,\Omega$"
wire 6,0 -> 0,0
ground 0,0
#+ $Z_R = 90\,\Omega$ (real)
#+ $Z_L = j160\,\Omega$ ($+j$), $Z_C = -j40\,\Omega$ ($-j$)
--
- **§10 Step 2 (§9 The 3 Impedances):**
  - Resistor: $Z_R = 90\,\Omega$ (real).
  - Inductor: $Z_L = j\omega L = j(5000)(32\times 10^{-3}) = +j160\,\Omega$ ($+j$).
  - Capacitor: $Z_C = \frac{-j}{\omega C} = \frac{-j}{(5000)(5\times 10^{-6})} = \frac{-j}{0.025} = -j40\,\Omega$ ($-j$).

== 3. Solve like DC: Add in Rect → Convert to Polar → Divide
V1 0,2 -> 0,0 "$750\angle 30^\circ$"
R1 0,2 -> 3.5,2 "$150\angle 53.13^\circ$" i="$\mathbf{I}$"
wire 3.5,2 -> 3.5,0 -> 0,0
ground 0,0
#= text 1.75,1 "Add in Rect, Div in Polar" color=purple
#+ $Z_T = 90 + j120 = 150\angle 53.13^\circ\,\Omega$
#+ $\mathbf{I} = 5\angle -23.13^\circ\,\mathrm{A}$
--
- **Add in Rectangular (§8 & §9.2):** $Z_T = 90 + j160 - j40 = 90 + j120\,\Omega$.
- **Convert $Z_T$ to Polar (§8)** *(needed to divide)*:
  $$M = \sqrt{90^2 + 120^2} = 150\,\Omega,\qquad \theta = \tan^{-1}\!\left(\frac{120}{90}\right) = +53.13^\circ \quad (a=90>0\text{, no }+180^\circ)$$
- **Divide in Polar (§8 & §9.3 Ohm's Law):** divide magnitudes, **subtract** angles:
  $$\mathbf{I} = \frac{\mathbf{V}_s}{Z_T} = \frac{750\angle 30^\circ}{150\angle 53.13^\circ} = \frac{750}{150}\angle(30^\circ - 53.13^\circ) = 5\angle -23.13^\circ\,\mathrm{A}$$

== 4. Convert Answer Back to Time (§8)
V1 0,2 -> 0,0 "$750\cos(5000t+30^\circ)$"
R1 0,2 -> 3.5,2 "$Z_T$" i="$i(t)$"
wire 3.5,2 -> 3.5,0 -> 0,0
ground 0,0
#= text 1.75,1 "M∠θ → M cos(ωt + θ)" color=green
#+ $i(t) = 5\cos(5000t - 23.13^\circ)\,\mathrm{A}$
--
- **§10 Step 4:** put $\omega = 5000$ back in: $\mathbf{I} = 5\angle -23.13^\circ\,\mathrm{A} \implies \boxed{i(t) = 5\cos(5000t - 23.13^\circ)\,\mathrm{A}}$.
```
''',
        r'$i(t) = 5\cos(5000t - 23.13^\circ)\,\mathrm{A}$',
        part='Part 2',
    )

    PRAC(
        'Parallel AC branches (combining 3 impedances)',
        'Eren W11 p6',
        r'''A current source $i_s = 8\cos(200\,000t)\,\mathrm{A}$ drives three parallel branches: $10\,\Omega$, $6 + j8\,\Omega$, and $-j5\,\Omega$. Find $v(t)$ and the three branch currents.

''' + sch(r'''
I1 0,0 -> 0,2 "$8\angle 0^\circ$"
wire 0,2 -> 3,2
R1 3,2 -> 3,0 "$10\,\Omega$" v="$\mathbf{V}$"
wire 3,2 -> 6.5,2
R2 6.5,2 -> 6.5,0 "$6+j8\,\Omega$"
wire 6.5,2 -> 10,2
C1 10,2 -> 10,0 "$-j5\,\Omega$"
wire 10,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Parallel AC Branches · Formula Sheet §8, §9, §10"
== 1–3a. Invert Each Z to Add in Parallel
I1 0,0 -> 0,2 "$8\angle 0^\circ$"
wire 0,2 -> 3,2
R1 3,2 -> 3,0 "$10\,\Omega$" v="$\mathbf{V}$"
wire 3,2 -> 6.5,2
R2 6.5,2 -> 6.5,0 "$6+j8\,\Omega$"
wire 6.5,2 -> 10,2
C1 10,2 -> 10,0 "$-j5\,\Omega$"
wire 10,0 -> 0,0
ground 0,0
#+ $\frac{1}{6+j8} = \frac{6-j8}{6^2+8^2} = 0.06 - j0.08$
#+ $\frac{1}{-j5} = +j0.2$ (since $\frac{1}{j}=-j$)
#+ $\frac{1}{Z_T} = 0.16 + j0.12 = 0.2\angle 36.87^\circ\,\mathrm{S}$
--
- **1–2. Phasor & $Z$:** $\omega = 200\,000$, $\mathbf{I}_s = 8\angle 0^\circ\,\mathrm{A}$, impedances already given.
- **3. Parallel (many, §9.2):** $\frac{1}{Z_T} = \frac{1}{10} + \frac{1}{6+j8} + \frac{1}{-j5}$. Invert each term to Rect so we can add:
  - $\frac{1}{10} = 0.1$
  - $\frac{1}{6+j8} = \frac{6-j8}{(6+j8)(6-j8)} = \frac{6-j8}{36+64} = 0.06 - j0.08$ *(multiply top & bottom by conjugate!)*
  - $\frac{1}{-j5} = \frac{1}{-j}\cdot\frac{1}{5} = +j0.2$ *(since $\frac{1}{j} = -j \implies \frac{1}{-j} = +j$)*
- **Add in Rect, convert to Polar (§8):** $\frac{1}{Z_T} = 0.16 + j0.12 = \sqrt{0.16^2+0.12^2}\angle\tan^{-1}(0.12/0.16) = 0.2\angle 36.87^\circ\,\mathrm{S}$.

== 3b–4. Invert to Z_T, Ohm's Law & Back to Time
I1 0,0 -> 0,2 "$8\angle 0^\circ$"
wire 0,2 -> 3.5,2
R1 3.5,2 -> 3.5,0 "$5\angle -36.87^\circ$" v="$\mathbf{V}$"
wire 3.5,0 -> 0,0
ground 0,0
#+ $Z_T = \frac{1}{0.2\angle 36.87^\circ} = 5\angle -36.87^\circ\,\Omega$
#+ $v(t) = 40\cos(200\,000t - 36.87^\circ)\,\mathrm{V}$
--
- **Invert in Polar (§8):** $Z_T = \frac{1\angle 0^\circ}{0.2\angle 36.87^\circ} = 5\angle -36.87^\circ\,\Omega$.
- **Ohm's Law (Mul in Polar):** $\mathbf{V} = \mathbf{I}_s Z_T = (8\angle 0^\circ)(5\angle -36.87^\circ) = 40\angle -36.87^\circ\,\mathrm{V}$.
- **Branch currents ($\mathbf{I}_k = \mathbf{V}/Z_k$ in Polar):**
  - $\mathbf{I}_1 = \frac{40\angle -36.87^\circ}{10\angle 0^\circ} = 4\angle -36.87^\circ\,\mathrm{A}$
  - $\mathbf{I}_2 = \frac{40\angle -36.87^\circ}{10\angle 53.13^\circ} = 4\angle -90^\circ\,\mathrm{A}$ *(since $6+j8 = 10\angle 53.13^\circ$)*
  - $\mathbf{I}_3 = \frac{40\angle -36.87^\circ}{5\angle -90^\circ} = 8\angle +53.13^\circ\,\mathrm{A}$ *(since $-j5 = 5\angle -90^\circ$)*
- **4. Back to time:** $v(t) = 40\cos(200\,000t - 36.87^\circ)\,\mathrm{V}$.
```
''',
        r'$v = 40\cos(200\,000t-36.87^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'AC current divider (opposite Z on top)',
        'Textbook P9.26, p. 364',
        r'''A current source $i_s = 0.2\cos(5000t)\,\mathrm{A}$ splits between two parallel branches: $Z_1 = 240 - j80\,\Omega$ and $Z_2 = 80 + j240\,\Omega$. Find $v_o(t)$ across the $240\,\Omega$ resistor in branch 1.

''' + sch(r'''
I1 0,0 -> 0,2 "$0.2\angle 0^\circ$"
wire 0,2 -> 3.5,2
R1 3.5,2 -> 3.5,0 "$240-j80$" i="$\mathbf{I}_1$"
wire 3.5,2 -> 7,2
R2 7,2 -> 7,0 "$80+j240$"
wire 7,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "AC Current Divider (P9.26) · Formula Sheet §8, §9, §10"
== 1–3a. Set Up Current Divider (Opposite Z on Top!)
I1 0,0 -> 0,2 "$0.2\angle 0^\circ$"
wire 0,2 -> 3.5,2
R1 3.5,2 -> 3.5,0 "$240-j80$" i="$\mathbf{I}_1$"
wire 3.5,2 -> 7,2
R2 7,2 -> 7,0 "$80+j240$"
wire 7,0 -> 0,0
ground 0,0
#= text 5.25,1 "Opp. Z_2 on top!" color=blue
#+ $\mathbf{I}_1 = 0.2\angle 0^\circ \cdot \frac{80 + j240}{320 + j160}$
--
- **1–2. Phasor & $Z$:** $\omega = 5000\,\mathrm{rad/s}$, $\mathbf{I}_s = 0.2\angle 0^\circ\,\mathrm{A}$, impedances already given.
- **3. Current Divider (§9.3 — opposite $Z_2$ on top):** add $Z_1 + Z_2$ in Rect first:
  $$Z_1 + Z_2 = (240 - j80) + (80 + j240) = 320 + j160\,\Omega$$
  $$\mathbf{I}_1 = \mathbf{I}_s\frac{Z_2}{Z_1 + Z_2} = 0.2\angle 0^\circ \cdot \frac{80 + j240}{320 + j160}$$

== 3b–4. Convert to Polar → Divide → Back to Time
I1 0,0 -> 0,2 "$0.2\angle 0^\circ$"
wire 0,2 -> 3.5,2
R1 3.5,2 -> 3.5,0 "$240\,\Omega$" i="$0.1414\angle 45^\circ$"
wire 3.5,0 -> 0,0
ground 0,0
#+ $\mathbf{I}_1 = 0.1414\angle 45^\circ\,\mathrm{A}$
#+ $v_o(t) = 33.94\cos(5000t + 45^\circ)\,\mathrm{V}$
--
- **Convert top & bottom to Polar (§8) so we can divide:**
  - $80 + j240 = \sqrt{80^2+240^2}\angle\tan^{-1}(240/80) = 252.98\angle 71.57^\circ$
  - $320 + j160 = \sqrt{320^2+160^2}\angle\tan^{-1}(160/320) = 357.77\angle 26.57^\circ$
  - $\mathbf{I}_1 = 0.2\cdot\frac{252.98}{357.77}\angle(71.57^\circ - 26.57^\circ) = 0.1414\angle 45^\circ\,\mathrm{A}$.
- **Ohm's Law & Step 4 (Back to time):** $\mathbf{V}_o = 240\,\mathbf{I}_1 = 33.94\angle 45^\circ\,\mathrm{V} \implies \boxed{v_o(t) = 33.94\cos(5000t + 45^\circ)\,\mathrm{V}}$.
```
''',
        r'$v_o = 33.94\cos(5000t+45^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'Simple 1-node AC nodal analysis (with sin → cos)',
        'Practice Drill',
        r'''A sinusoidal source $v_s = 20\sin(1000t)\,\mathrm{V}$ connects through $R_1 = 4\,\Omega$ to node $A$, which has $L = 4\,\mathrm{mH}$ and $R_2 = 4\,\Omega$ in parallel to ground. Find $v_A(t)$.

''' + sch(r'''
V1 0,2 -> 0,0 "$20\sin(1000t)$"
R1 0,2 -> 3,2 "$4\,\Omega$"
L1 3,2 -> 3,0 "$4\,\mathrm{mH}$"
wire 3,2 -> 6,2
R2 6,2 -> 6,0 "$4\,\Omega$"
wire 6,0 -> 0,0
label 3,2 "$A$" above
ground 0,0
'''),
        r'''
```circuitsteps
title "1-Node AC Nodal KCL (=0) · Formula Sheet §8, §9, §10"
== 1–2. sin → +cos Phasor & Impedances
V1 0,2 -> 0,0 "$20\angle -90^\circ$"
R1 0,2 -> 3,2 "$4\,\Omega$"
L1 3,2 -> 3,0 "$j4\,\Omega$"
wire 3,2 -> 6,2
R2 6,2 -> 6,0 "$4\,\Omega$"
wire 6,0 -> 0,0
label 3,2 "$\mathbf{V}_A$" above
ground 0,0
#= text 4.5,1 "sin x = cos(x − 90°)" color=blue
#+ $\mathbf{V}_s = 20\angle -90^\circ = -j20\,\mathrm{V}$
#+ $Z_L = j(1000)(4\mathrm{m}) = j4\,\Omega$
--
- **1. Find $\omega$ & Phasor (§8):** $\omega = 1000\,\mathrm{rad/s}$. Source is $\sin$, so make $+\cos$ first:
  $20\sin(1000t) = 20\cos(1000t - 90^\circ) \implies \mathbf{V}_s = 20\angle -90^\circ = -j20\,\mathrm{V}$ *(since $-j = 1\angle -90^\circ$)*.
- **2. Swap for $Z$ (§9):** $Z_L = j\omega L = j(1000)(4\times 10^{-3}) = j4\,\Omega$.

== 3–4. Nodal KCL (+in − out = 0) → Polar → Time
V1 0,2 -> 0,0 "$-j20\,\mathrm{V}$"
R1 0,2 -> 3,2 "$4\,\Omega$"
L1 3,2 -> 3,0 "$j4\,\Omega$"
wire 3,2 -> 6,2
R2 6,2 -> 6,0 "$4\,\Omega$"
wire 6,0 -> 0,0
label 3,2 "$\mathbf{V}_A$" above
ground 0,0
#= text 4.5,1 "1/j = −j" color=purple
#+ $(2 - j)\mathbf{V}_A = -j20$
#+ $v_A(t) = 8.944\cos(1000t - 63.43^\circ)\,\mathrm{V}$
--
- **3. KCL at node $A$ ($+\text{in} - \text{out} = 0$):**
  $$+\frac{-j20 - \mathbf{V}_A}{4} - \frac{\mathbf{V}_A}{j4} - \frac{\mathbf{V}_A}{4} = 0$$
  Multiply by $4$: $-j20 - \mathbf{V}_A - \frac{\mathbf{V}_A}{j} - \mathbf{V}_A = 0$. Use $\frac{1}{j} = -j$ (§8):
  $$-j20 - 2\mathbf{V}_A + j\mathbf{V}_A = 0 \implies (2 - j)\mathbf{V}_A = -j20$$
- **Convert to Polar & Divide (§8):** $-j20 = 20\angle -90^\circ$, $\;2 - j = \sqrt{2^2+(-1)^2}\angle\tan^{-1}(-1/2) = 2.236\angle -26.57^\circ$:
  $$\mathbf{V}_A = \frac{20\angle -90^\circ}{2.236\angle -26.57^\circ} = 8.944\angle(-90^\circ - (-26.57^\circ)) = 8.944\angle -63.43^\circ\,\mathrm{V}$$
- **4. Back to time:** $\boxed{v_A(t) = 8.944\cos(1000t - 63.43^\circ)\,\mathrm{V}}$.
```
''',
        r'$v_A(t) = 8.944\cos(1000t - 63.43^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        '"Purely resistive" frequency ω (Im Z = 0)',
        'Week 11 Tutorial Q4',
        r'''Find the frequency $\omega$ at which the input impedance $Z_{ab}$ of the circuit ($R = 80\,\Omega$, $L = 0.2\,\mathrm{mH}$, $C = 0.05\,\mu\mathrm{F}$) is **purely resistive**, and find $Z_{ab}$ at that $\omega$.

''' + sch(r'''
L1 0,2 -> 3,2 "$L$"
R1 3,2 -> 3,0 "$R$"
wire 3,2 -> 6,2
C1 6,2 -> 6,0 "$C$"
wire 6,0 -> 0,0
terminal 0,2 "$a$" left
terminal 0,0 "$b$" left
'''),
        r'''
```circuitsteps
title "Purely Resistive ω (Im Z = 0) · Formula Sheet §9"
== 1. Write Z_ab & Rationalize to a + jb
L1 0,2 -> 3,2 "$j\omega L$"
R1 3,2 -> 3,0 "$R$"
wire 3,2 -> 6,2
C1 6,2 -> 6,0 "$\frac{-j}{\omega C}$"
wire 6,0 -> 0,0
terminal 0,2 "$a$" left
terminal 0,0 "$b$" left
#= text 4.5,1 "Split Z = a + jb" color=blue
#+ $R \parallel \frac{1}{j\omega C} = \frac{R}{1 + j\omega RC}$
--
- **Combine parallel $R \parallel \frac{1}{j\omega C}$ (§9.2):** $\frac{R\cdot\frac{1}{j\omega C}}{R + \frac{1}{j\omega C}} = \frac{R}{1 + j\omega RC}$.
- **Rationalize (multiply top & bottom by conjugate $1 - j\omega RC$):**
  $$Z_{ab} = j\omega L + \frac{R(1 - j\omega RC)}{1 + \omega^2 R^2 C^2} = \underbrace{\frac{R}{1 + \omega^2 R^2 C^2}}_{\text{Real } a} + j\underbrace{\left(\omega L - \frac{\omega R^2 C}{1 + \omega^2 R^2 C^2}\right)}_{\text{Imag } b}$$

== 2. Set Im(Z_ab) = 0 & Solve for ω
L1 0,2 -> 3,2 "$j\omega L$"
R1 3,2 -> 3,0 "$R$"
wire 3,2 -> 6,2
C1 6,2 -> 6,0 "$\frac{-j}{\omega C}$"
wire 6,0 -> 0,0
terminal 0,2 "$a$" left
terminal 0,0 "$b$" left
#= text 4.5,1 "Im(Z) = 0" color=green
#+ $\omega = 3\times 10^5\,\mathrm{rad/s}$
#+ $Z_{ab} = 64\,\Omega$
--
- **Set $\operatorname{Im} Z_{ab} = 0$ (§9.3):** $\omega L = \frac{\omega R^2 C}{1 + \omega^2 R^2 C^2} \implies 1 + \omega^2 R^2 C^2 = \frac{R^2 C}{L} \implies \omega^2 = \frac{R^2 C - L}{L R^2 C^2}$.
- **Plug in $R=80, L=0.2\mathrm{m}, C=0.05\mu$:** $\omega = 3\times 10^5\,\mathrm{rad/s}$.
- **Plug back into real part $a$:** $Z_{ab} = \frac{80}{1 + (3\times 10^5)^2(80)^2(0.05\mu)^2} = \boxed{64\,\Omega}$.
```
''',
        r'$\omega = 3\times 10^5\,\mathrm{rad/s}$, $Z_{ab} = 64\,\Omega$',
        part='Part 2',
    )

    PRAC(
        'Two-frequency AC superposition (different ω’s)',
        'Eren W11 p17(a)',
        r'''Two sources at **different frequencies** drive the series RLC circuit: $v_{S1} = 2\cos(t)\,\mathrm{V}$ ($\omega=1$) and $v_{S2} = \sqrt{53}\cos(2t + 45^\circ)\,\mathrm{V}$ ($\omega=2$). Find $v_C(t)$.

''' + sch(r'''
V2 0,2 -> 0,0 "$v_{S2}$"
V1 0,4 -> 0,2 "$v_{S1}$"
R1 0,4 -> 3,4 "$2\,\Omega$"
L1 3,4 -> 6,4 "$4\,\mathrm{H}$"
C1 6,4 -> 6,0 "$0.5\,\mathrm{F}$" v="$v_C$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Different ω's Superposition · Formula Sheet §10"
== 1. Source 1 Alone (ω = 1 rad/s)
V1 0,3 -> 0,0 "$2\angle 0^\circ$"
R1 0,3 -> 3,3 "$2\,\Omega$"
L1 3,3 -> 6,3 "$j4\,\Omega$"
C1 6,3 -> 6,0 "$-j2\,\Omega$" v="$\mathbf{V}_C'$" flip
wire 6,0 -> 0,0
ground 0,0
#+ $\omega = 1$: $Z_L = j4$, $Z_C = -j2$
#+ $v_C'(t) = 1.414\cos(t - 135^\circ)\,\mathrm{V}$
--
- **Turn $v_{S2}$ off (wire), compute $Z$ at $\omega = 1$:** $Z_L = j(1)(4) = j4\,\Omega$, $\;Z_C = \frac{-j}{(1)(0.5)} = -j2\,\Omega$.
- **Voltage divider (§9.3):** $\mathbf{V}_C' = 2\angle 0^\circ \cdot \frac{-j2}{2 + j4 - j2} = \frac{-j4}{2 + j2}$.
- **Polar division (§8):** $-j4 = 4\angle -90^\circ$, $\;2+j2 = 2.828\angle 45^\circ \implies \mathbf{V}_C' = 1.414\angle(-90^\circ - 45^\circ) = 1.414\angle -135^\circ\,\mathrm{V}$.
- **Back to time:** $v_C'(t) = 1.414\cos(t - 135^\circ)\,\mathrm{V}$.

== 2. Source 2 Alone (ω = 2) & Add in TIME
V2 0,3 -> 0,0 "$\sqrt{53}\angle 45^\circ$"
R1 0,3 -> 3,3 "$2\,\Omega$"
L1 3,3 -> 6,3 "$j8\,\Omega$"
C1 6,3 -> 6,0 "$-j1\,\Omega$" v="$\mathbf{V}_C''$" flip
wire 6,0 -> 0,0
ground 0,0
#+ $\omega = 2$: $Z_L = j8$, $Z_C = -j1$
#+ $v_C''(t) = \cos(2t - 119.05^\circ)\,\mathrm{V}$
--
- **Turn $v_{S1}$ off (wire), RECOMPUTE $Z$ at $\omega = 2$:** $Z_L = j(2)(4) = j8\,\Omega$, $\;Z_C = \frac{-j}{(2)(0.5)} = -j1\,\Omega$.
- **Voltage divider (Polar):** $2 + j8 - j1 = 2 + j7 = \sqrt{53}\angle 74.05^\circ$, $-j1 = 1\angle -90^\circ$:
  $$\mathbf{V}_C'' = (\sqrt{53}\angle 45^\circ)\frac{1\angle -90^\circ}{\sqrt{53}\angle 74.05^\circ} = 1\angle(45^\circ - 90^\circ - 74.05^\circ) = 1\angle -119.05^\circ\,\mathrm{V}$$
- **Add in TIME (never add phasors of different $\omega$!):**
  $$\boxed{v_C(t) = 1.414\cos(t - 135^\circ) + \cos(2t - 119.05^\circ)\,\mathrm{V}}$$
```
''',
        r'$v_C(t) = 1.414\cos(t-135^\circ)+\cos(2t-119.05^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'AC + DC superposition',
        'Eren W11 p17(b)',
        r'''The same series RLC circuit is driven by $v_{S1} = 2\cos(t)\,\mathrm{V}$ ($\omega = 1$) in series with a **$10\,\mathrm{V}$ DC** source ($\omega = 0$). Find $v_C(t)$.

''' + sch(r'''
V2 0,2 -> 0,0 "$10\,\mathrm{V}$"
V1 0,4 -> 0,2 "$2\cos(t)$"
R1 0,4 -> 3,4 "$2\,\Omega$"
L1 3,4 -> 6,4 "$4\,\mathrm{H}$"
C1 6,4 -> 6,0 "$0.5\,\mathrm{F}$" v="$v_C$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "AC + DC Superposition · Formula Sheet §10"
== 1. AC Source Alone (ω = 1 rad/s)
V1 0,3 -> 0,0 "$2\angle 0^\circ$"
R1 0,3 -> 3,3 "$2\,\Omega$"
L1 3,3 -> 6,3 "$j4\,\Omega$"
C1 6,3 -> 6,0 "$-j2\,\Omega$" v="$\mathbf{V}_C'$" flip
wire 6,0 -> 0,0
ground 0,0
#+ $v_C'(\text{AC}) = 1.414\cos(t - 135^\circ)\,\mathrm{V}$
--
- **Turn $10\,\mathrm{V}$ DC off (wire):** same as Step 1 of the two-frequency question just before $\implies v_C'(\text{AC}) = 1.414\cos(t - 135^\circ)\,\mathrm{V}$.

== 2. DC Source Alone (ω = 0) & Add in TIME
V2 0,3 -> 0,0 "$10\,\mathrm{V}$"
R1 0,3 -> 3,3 "$2\,\Omega$"
wire 3,3 -> 6,3
gap 6,3 -> 6,0 v="$10\,\mathrm{V}$"
wire 6,0 -> 0,0
ground 0,0
#= text 3.5,1.5 "DC: L wire, C open" color=green
#+ $v_C(\text{DC}) = 10\,\mathrm{V}$
#+ $v_C(t) = 10 + 1.414\cos(t - 135^\circ)\,\mathrm{V}$
--
- **DC ($\omega = 0$):** $L$ = wire, $C$ = open $\implies$ zero current, so $v_C(\text{DC}) = 10\,\mathrm{V}$.
- **Add in TIME:** $\boxed{v_C(t) = 10 + 1.414\cos(t - 135^\circ)\,\mathrm{V}}$.
```
''',
        r'$v_C(t) = 10 + 1.414\cos(t - 135^\circ)\,\mathrm{V}$',
        part='Part 2',
    )

    PRAC(
        'AC Thévenin — Case A (independent source only)',
        'Textbook P9.44',
        r'''A voltage source $v_s = 100\cos(1000t)\,\mathrm{V}$ drives $R = 24\,\Omega$ in series with $L = 18\,\mathrm{mH}$. Find the Thévenin equivalent ($\mathbf{V}_{Th}$ and $Z_{Th}$) across the inductor at terminals $a$–$b$.

''' + sch(r'''
V1 0,2 -> 0,0 "$100\cos(1000t)$"
R1 0,2 -> 3,2 "$24\,\Omega$"
L1 3,2 -> 3,0 "$18\,\mathrm{mH}$"
wire 3,2 -> 5.5,2
wire 5.5,0 -> 0,0
terminal 5.5,2 "$a$" right
terminal 5.5,0 "$b$" right
ground 0,0
'''),
        r'''
```circuitsteps
title "AC Thévenin Case A · Formula Sheet §10 & §4"
== 1–3a. Phasor, Z & V_Th = V_oc (Voltage Divider)
V1 0,2 -> 0,0 "$100\angle 0^\circ$"
R1 0,2 -> 3,2 "$24\,\Omega$"
L1 3,2 -> 3,0 "$j18\,\Omega$"
wire 3,2 -> 5.5,2
gap 5.5,2 -> 5.5,0 v="$\mathbf{V}_{Th}$"
wire 5.5,0 -> 0,0
ground 0,0
#+ $24 + j18 = 30\angle 36.87^\circ\,\Omega$
#+ $\mathbf{V}_{Th} = 60\angle 53.13^\circ\,\mathrm{V}$
--
- **1–2. Phasor & $Z$:** $\mathbf{V}_s = 100\angle 0^\circ\,\mathrm{V}$, $\;Z_L = j(1000)(18\mathrm{m}) = j18\,\Omega$.
- **3a. Open $a$–$b$ → Voltage divider (§9.3):**
  - Convert to Polar (§8): $j18 = 18\angle 90^\circ$, $\;24 + j18 = \sqrt{24^2+18^2}\angle\tan^{-1}(18/24) = 30\angle 36.87^\circ$.
  - Divide in Polar: $\mathbf{V}_{Th} = 100\angle 0^\circ \cdot \frac{18\angle 90^\circ}{30\angle 36.87^\circ} = 60\angle(90^\circ - 36.87^\circ) = 60\angle 53.13^\circ\,\mathrm{V}$.

== 3b. Source Off → Z_Th = 24 || j18
wire 0,2 -> 0,0
R1 0,2 -> 3,2 "$24\,\Omega$"
L1 3,2 -> 3,0 "$j18\,\Omega$"
wire 3,2 -> 5.5,2
wire 5.5,0 -> 0,0
terminal 5.5,2 "$a$" right
terminal 5.5,0 "$b$" right
#= text 1.5,1 "V source → wire" color=purple
#+ $Z_{Th} = 14.4\angle 53.13^\circ = 8.64 + j11.52\,\Omega$
--
- **Turn $100\,\mathrm{V}$ source off (wire, §4 Case A):** looking into $a$–$b$, $24\,\Omega \parallel j18\,\Omega$.
- **Parallel (2, §9.2) using Polar mul/div:**
  $$Z_{Th} = \frac{24(j18)}{24 + j18} = \frac{(24\angle 0^\circ)(18\angle 90^\circ)}{30\angle 36.87^\circ} = 14.4\angle 53.13^\circ\,\Omega$$
- **Polar $\to$ Rect (§8):** $14.4\cos 53.13^\circ + j14.4\sin 53.13^\circ = 8.64 + j11.52\,\Omega$.
```
''',
        r'$\mathbf{V}_{Th}=60\angle 53.13^\circ\,\mathrm{V}$, $Z_{Th}=8.64+j11.52\,\Omega$',
        part='Part 2',
    )

    PRAC(
        'AC Thévenin — Case B (dependent source: V_oc, then I_sc)',
        'Eren W11 p11, Example 9.12',
        r'''Find the Thévenin equivalent ($\mathbf{V}_{Th}$ and $Z_{Th}$) at terminals $a$–$b$ in the frequency domain.

''' + sch(get_sch('F2', 20)),
        r'''
```circuitsteps
title "AC Thévenin Case B (Dep. Source) · Formula Sheet §10 & §4"
== 1. Find V_Th = V_oc (a–b Open)
V1 0,2 -> 0,0 "$\mathbf{V}_s$"
R1 0,2 -> 3,2 "$Z_1$"
R2 3,2 -> 3,0 "$Z_2$"
R3 3,2 -> 6,2 "$Z_3$"
gap 6,2 -> 6,0 v="$\mathbf{V}_{oc}$"
wire 6,0 -> 0,0
#= text 4.5,1 "Dep. source → Case B" color=blue
#+ $\mathbf{V}_{Th} = 784 - j288 = 835.2\angle -20.17^\circ\,\mathrm{V}$
--
- **Why Case B (§4)?** The circuit has both an independent source and a dependent source ($10\mathbf{V}_x$), so you **cannot** turn off sources to find $Z_{Th}$.
- Write nodal KCL ($=0$) with $a$–$b$ open: $\mathbf{V}_{Th} = \mathbf{V}_{oc} = 784 - j288 = 835.2\angle -20.17^\circ\,\mathrm{V}$.

== 2. Short a–b → I_sc & Z_Th = V_oc / I_sc
V1 0,2 -> 0,0 "$\mathbf{V}_s$"
R1 0,2 -> 3,2 "$Z_1$"
R2 3,2 -> 3,0 "$Z_2$"
R3 3,2 -> 6,2 "$Z_3$"
wire 6,2 -> 6,0
wire 6,0 -> 0,0
#= text 4.5,1 "Short a–b (I_sc ↓)" color=green
#+ $\mathbf{I}_{sc} = 8.431 + j0.392 = 8.440\angle 2.66^\circ\,\mathrm{A}$
#+ $Z_{Th} = 98.96\angle -22.83^\circ = 91.2 - j38.4\,\Omega$
--
- **Short $a$–$b$ ($a \to b$):** re-solve for $\mathbf{I}_{sc} = 8.431 + j0.392 = 8.440\angle 2.66^\circ\,\mathrm{A}$.
- **Divide in Polar (§8):**
  $$Z_{Th} = \frac{\mathbf{V}_{oc}}{\mathbf{I}_{sc}} = \frac{835.2\angle -20.17^\circ}{8.440\angle 2.66^\circ} = 98.96\angle -22.83^\circ = 91.2 - j38.4\,\Omega$$
```
''',
        r'$\mathbf{V}_{Th}=835.2\angle -20.17^\circ\,\mathrm{V}$, $Z_{Th}=91.2-j38.4\,\Omega$',
        part='Part 2',
    )

    PRAC(
        'Phasor diagram: phase-shifting bridge as R_x varies (9.12)',
        'Textbook P9.83, p. 372',
        r'''Show by using a phasor diagram what happens to the magnitude and phase angle of $\mathbf{V}_o$ in the bridge circuit ($R_1, R_1$ on top; $R_x, C$ on bottom, driven by constant $\mathbf{V}_s = V_m\angle 0^\circ$) as $R_x$ is varied from $0$ to $\infty$.

''' + sch(r'''
V1 0,3 -> 0,0 "$\mathbf{V}_s$"
wire 0,3 -> 3,3
R1 3,3 -> 6,3 "$R_1$"
R2 6,3 -> 9,3 "$R_1$"
wire 9,3 -> 9,0 -> 0,0
Rx 3,3 -> 6,1 "$R_x$"
C1 6,1 -> 9,3 "$C$"
gap 6,3 -> 6,1 v="$\mathbf{V}_o$"
'''),
        r'''
```circuitsteps
title "Phase-Shifting Bridge (P9.83) · Formula Sheet §11"
== 1–2. Set 0° Ref & 90° Right Triangle
V1 0,3 -> 0,0 "$\mathbf{V}_s\angle 0^\circ$"
wire 0,3 -> 3,3
R1 3,3 -> 6,3 "$R_1$"
R2 6,3 -> 9,3 "$R_1$"
wire 9,3 -> 9,0 -> 0,0
Rx 3,3 -> 6,1 "$R_x$"
C1 6,1 -> 9,3 "$C$"
gap 6,3 -> 6,1 v="$\mathbf{V}_o$"
#= text 6,2.2 "V_Rx ⊥ V_C (90°)" color=blue
#+ $\mathbf{V}_{R_x} + \mathbf{V}_C = \mathbf{V}_s$
#+ $\mathbf{V}_C$ lags $\mathbf{V}_{R_x}$ by $90^\circ$
--
- **§11 Steps 1–2:** Put $\mathbf{V}_s$ at $0^\circ$. Top midpoint sits at $\frac{1}{2}\mathbf{V}_s$.
- On the bottom branch, $R_x$ and $C$ share the same current $\mathbf{I}$, so $\mathbf{V}_{R_x} \parallel \mathbf{I}$ and $\mathbf{V}_C$ lags by $90^\circ$.
- **§11 Step 3 (Tip-to-tail KVL):** $\mathbf{V}_{R_x} + \mathbf{V}_C = \mathbf{V}_s$ forms a right triangle with hypotenuse $\mathbf{V}_s$.

== 3. Semicircle Locus as R_x: 0 → ∞
V1 0,3 -> 0,0 "$\mathbf{V}_s\angle 0^\circ$"
wire 0,3 -> 3,3
R1 3,3 -> 6,3 "$R_1$"
R2 6,3 -> 9,3 "$R_1$"
wire 9,3 -> 9,0 -> 0,0
Rx 3,3 -> 6,1 "$R_x: 0\to\infty$"
C1 6,1 -> 9,3 "$C$"
gap 6,3 -> 6,1 v="$|\mathbf{V}_o|=\frac{1}{2}|\mathbf{V}_s|$"
#= text 6,0.2 "Semicircle → angle sweeps 180°" color=purple
#+ $|\mathbf{V}_o| = \frac{1}{2}|\mathbf{V}_s|$ (constant radius!)
#+ Phase sweeps $0^\circ \to -90^\circ \to -180^\circ$
--
- **Thales' theorem (§11 Bridge):** the $90^\circ$ vertex between $R_x$ and $C$ always lies on the semicircle of diameter $\mathbf{V}_s$ centered at $\frac{1}{2}\mathbf{V}_s$.
- **Magnitude:** $\mathbf{V}_o$ is a **radius** of that semicircle $\implies |\mathbf{V}_o| = \frac{1}{2}|\mathbf{V}_s|$ stays **constant**.
- **Phase as $R_x: 0 \to \infty$:** $0^\circ$ at $R_x = 0$, $\;-90^\circ$ at $R_x = \frac{1}{\omega C}$, $\;-180^\circ$ as $R_x \to \infty$.
```
''',
        r'$|\mathbf{V}_o| = \frac{1}{2}|\mathbf{V}_s|$ (constant); phase sweeps $0^\circ \to -180^\circ$',
        part='Part 2',
    )

    PRAC(
        'Phasor diagram: line + inductive load + parallel capacitor (9.12)',
        'Textbook P9.85, p. 372',
        r'''A line ($0.2 + j1.6\,\Omega$) feeds a parallel load ($22\,\Omega \parallel j22\,\Omega$) held at $\mathbf{V}_L = 440\angle 0^\circ\,\mathrm{V}$. Find the line drop $\mathbf{V}_l$ and source voltage $\mathbf{V}_s$ **(a)** without a capacitor, and **(b)** when $X_C = -j22\,\Omega$ is connected across the load.

''' + sch(r'''
V1 0,3 -> 0,0 "$\mathbf{V}_s$"
R1 0,3 -> 3,3 "$0.2\,\Omega$"
L1 3,3 -> 6,3 "$j1.6\,\Omega$"
R2 6,3 -> 6,0 "$22\,\Omega$" v="$\mathbf{V}_L$"
wire 6,3 -> 9.5,3
L2 9.5,3 -> 9.5,0 "$j22\,\Omega$"
wire 9.5,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Line + Load + Parallel C (P9.85) · Formula Sheet §11"
== 1. Without C: Ref V_L = 440∠0°, FOIL V_l & Add V_s
V1 0,3 -> 0,0 "$\mathbf{V}_s$"
R1 0,3 -> 3,3 "$0.2\,\Omega$"
L1 3,3 -> 6,3 "$j1.6\,\Omega$"
R2 6,3 -> 6,0 "$22\,\Omega$" v="$440\angle 0^\circ$"
wire 6,3 -> 9.5,3
L2 9.5,3 -> 9.5,0 "$j22\,\Omega$"
wire 9.5,0 -> 0,0
ground 0,0
#+ $\mathbf{I} = 20 - j20\,\mathrm{A}$
#+ $\mathbf{V}_l = 45.61\angle 37.87^\circ\,\mathrm{V}$, $\mathbf{V}_s = 476.8\angle 3.37^\circ\,\mathrm{V}$
--
- **§11 Step 1 (Parallel ref):** $\mathbf{V}_L = 440\angle 0^\circ\,\mathrm{V}$.
- **Load currents ($\frac{1}{j} = -j$):** $\mathbf{I}_R = \frac{440}{22} = 20\,\mathrm{A}$, $\;\mathbf{I}_L = \frac{440}{j22} = -j20\,\mathrm{A} \implies \mathbf{I} = 20 - j20\,\mathrm{A}$.
- **Line drop (FOIL with $j^2 = -1$):**
  $$\mathbf{V}_l = (0.2 + j1.6)(20 - j20) = (4 + 32) + j(-4 + 32) = 36 + j28 = 45.61\angle 37.87^\circ\,\mathrm{V}$$
- **§11 Step 3 (Tip-to-tail KVL):** $\mathbf{V}_s = 440 + (36 + j28) = 476 + j28 = 476.8\angle 3.37^\circ\,\mathrm{V}$.

== 2. With X_C = -j22 Ω Across Load (I_C Cancels I_L!)
V1 0,3 -> 0,0 "$\mathbf{V}_s$"
R1 0,3 -> 2.5,3 "$0.2\,\Omega$"
L1 2.5,3 -> 5,3 "$j1.6\,\Omega$"
R2 5,3 -> 5,0 "$22\,\Omega$" v="$440\angle 0^\circ$"
wire 5,3 -> 8,3
L2 8,3 -> 8,0 "$j22\,\Omega$"
wire 8,3 -> 11,3
C1 11,3 -> 11,0 "$-j22\,\Omega$"
wire 11,0 -> 0,0
ground 0,0
#= text 9.5,1.5 "I_C cancels I_L" color=green
#+ $\mathbf{I} = 20\angle 0^\circ\,\mathrm{A}$
#+ $\mathbf{V}_l = 32.25\angle 82.87^\circ\,\mathrm{V}$, $\mathbf{V}_s = 445.2\angle 4.12^\circ\,\mathrm{V}$
--
- **Capacitor current ($\frac{1}{-j} = +j$):** $\mathbf{I}_C = \frac{440}{-j22} = +j20\,\mathrm{A}$, which cancels $\mathbf{I}_L = -j20\,\mathrm{A}$ completely!
- **New line current:** $\mathbf{I} = 20\angle 0^\circ\,\mathrm{A}$.
- **New line drop & source:** $\mathbf{V}_l = (0.2 + j1.6)(20) = 4 + j32 = 32.25\angle 82.87^\circ\,\mathrm{V}$, $\;\mathbf{V}_s = 444 + j32 = 445.2\angle 4.12^\circ\,\mathrm{V}$.
- **Phasor takeaway (§11):** adding $C$ shrinks $|\mathbf{I}|$ and swings $\mathbf{V}_l$ upward ($37.87^\circ \to 82.87^\circ$), dropping $|\mathbf{V}_s|$ from $476.8\,\mathrm{V}$ down to $445.2\,\mathrm{V}$.
```
''',
        r'(a) $\mathbf{V}_l=45.61\angle 37.87^\circ\,\mathrm{V}$, $\mathbf{V}_s=476.8\angle 3.37^\circ\,\mathrm{V}$; (b) $\mathbf{V}_l=32.25\angle 82.87^\circ\,\mathrm{V}$, $\mathbf{V}_s=445.2\angle 4.12^\circ\,\mathrm{V}$',
        part='Part 2',
    )

    # ---- 2.4 AC POWER (one question per task, easiest first: power24.py) -----
    from power24 import build_24
    build_24(H3, P, CO, PRAC, sch, near, get_sch, par, pol, deg)
