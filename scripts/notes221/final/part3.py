r"""Part 3 of ELEC 221 Final · The Complete Guide (Tuesday — Mixed Drills, Past Midterm & Timed Mock Final).

Structure:
  3.1 · Finding R_Th seen by the L or C (8 drills, rth_drill.py)
  3.2 · Three interleaved mixed drill rounds (DC edge case · First order · RLC · AC analysis · AC power)
        — includes ALL 3 questions from ELEC 221 Midterm 1 (Fall 2026) and unused textbook/tutorial problems
  3.3 · 2-hour Timed Mock Final (6 exam-shaped questions, RLC & AC weighted most, sheet-only habit)
  3.4 · ★ Checklist of every course problem across Parts 1, 2, and 3
"""
import cmath
import math
from fractions import Fraction as F

from part2 import check_ode, deg, get_sch, par, pol


def build_part3(H2, H3, P, CO, T, WORKED, PRAC, sch, near, star_list):
    # ==========================================================================
    # PYTHON VERIFICATION FOR ALL OF PART 3
    # ==========================================================================

    # --- MT1 Fall 2026 Q1 ---
    # Nodes: left V_L = 20 V; middle V_m; right V_r.
    # KCL at m: (Vm - 20)/5 + Vm/5 + (Vm - Vr)/5 = 0 -> 3Vm - Vr = 20
    # KCL at r: (Vr - 20)/5 + (Vr - Vm)/5 + 2 = 0 -> -Vm + 2Vr = 10
    # Solve: Vr = 3Vm - 20 -> -Vm + 6Vm - 40 = 10 -> 5Vm = 50 -> Vm = 10 V, Vr = 10 V!
    # i_x = (20 - Vr)/5 = (20 - 10)/5 = 2 A! p = 2^2 * 5 = 20 W!
    Vm_mt1, Vr_mt1 = 10.0, 10.0
    near((Vm_mt1 - 20) / 5 + Vm_mt1 / 5 + (Vm_mt1 - Vr_mt1) / 5, 0.0)
    near((Vr_mt1 - 20) / 5 + (Vr_mt1 - Vm_mt1) / 5 + 2.0, 0.0)
    ix_mt1 = (20 - Vr_mt1) / 5; near(ix_mt1, 2.0); near(ix_mt1 ** 2 * 5, 20.0)

    # --- MT1 Fall 2026 Q2 ---
    # Left top node = 10 V (fixed by 10 V source; the 2 Ω directly across 10 V has zero effect on the rest!).
    # Central top node V_c: connected via 2 Ω to 10 V, via 2 Ω to gnd, via (1 Ω in series with 2 A UP -> injects 2 A into V_c; 1 Ω drops out!),
    # and via 2 Ω to terminal a (open when R removed).
    # KCL at V_c (a open): (Vc - 10)/2 + Vc/2 - 2 = 0 -> Vc = 7 V -> V_Th = V_oc = 7 V!
    # R_Th (Case 1, 10 V -> wire, 2 A -> open so 1 Ω branch is open!):
    # From terminal a: 2 Ω in series with (2 Ω || 2 Ω) = 2 + 1 = 3 Ω!
    # Max power: R = R_Th = 3 Ω; P_max = 7^2 / (4 * 3) = 49 / 12 = 4.083 W!
    Vc_mt2 = 7.0; near((Vc_mt2 - 10) / 2 + Vc_mt2 / 2 - 2, 0.0)
    Rth_mt2 = 2 + par(2, 2); near(Rth_mt2, 3.0)
    Pmax_mt2 = Vc_mt2 ** 2 / (4 * Rth_mt2); near(Pmax_mt2, 49 / 12)

    # --- MT1 Fall 2026 Q3 ---
    # Diamond bridge: top(t), left(L), right(R), bottom(b).
    # Top Δ: R_tL = 10, R_tR = 20, R_LR = 30 -> sum = 60.
    # Δ -> Y: R1(t-n) = 10*20/60 = 10/3, R2(L-n) = 10*30/60 = 5, R3(R-n) = 20*30/60 = 10.
    # Bottom legs: L-b = 40 (total 5+40=45), R-b = 50 (total 10+50=60).
    # Parallel: 45 || 60 = 2700/105 = 180/7 = 25.7143 Ω.
    # Total R_eq = 10/3 + 180/7 = (70 + 540)/21 = 610/21 = 29.0476 Ω.
    # Source = 200 mA -> v1 = 0.2 * (610/21) = 122/21 = 5.810 V!
    # Power delivered = v1 * 0.2 = 1.162 W!
    r1_m3, r2_m3, r3_m3 = F(10 * 20, 60), F(10 * 30, 60), F(20 * 30, 60)
    rp_m3 = (r2_m3 + 40) * (r3_m3 + 50) / (r2_m3 + 40 + r3_m3 + 50)
    req_m3 = r1_m3 + rp_m3; near(req_m3, 610 / 21)
    v1_m3 = F(1, 5) * req_m3; near(v1_m3, 5.8095, rel=1e-3)
    p_m3 = v1_m3 * F(1, 5); near(p_m3, 1.1619, rel=1e-3)

    # --- Round 1-3 other problems ---
    near(1 / (1 / 2000 + 1 / 8000), 1600)
    # P7.35
    near((-32 - 48) / 20, -4.0); near(5e-3 / 20, 0.25e-3)
    # P8.34
    check_ode(1000, 1250, -1.0, lambda t: -1 + math.exp(-1000 * t) * (1.5 * math.cos(750 * t) + (25 / 12) * math.sin(750 * t)))
    # P9.20
    I_920 = pol(500, 60) / (400 + 700j - 400j); near(abs(I_920), 1.0); near(deg(I_920), 23.13, rel=2e-3)
    # P10.17
    Y_1017 = 1 / 1350 + 1 / (1j * 2500 * 0.405); S_1017 = (63.64 ** 2) * Y_1017.conjugate()
    near(S_1017.real, 3.0, rel=1e-3); near(S_1017.imag, 4.0, rel=1e-3)
    # P9.44
    Zth_944 = par(24, 18j); near(Zth_944.real, 8.64); near(Zth_944.imag, 11.52)
    # P10.13
    near(math.sqrt((1 / 50) * (900 * 40 / 3 + 900 * 10 / 3)), 17.32, rel=1e-3)
    # Bakhshai W11 p15-16 & p17
    I_b15 = 88000 / (0.7071 * 480); near(88 + (I_b15 ** 2 * 0.08) / 1e3, 93.38, rel=1e-3)
    I_b17a = 100000 / (0.7071 * 480); I_b17b = 100000 / (0.94 * 480)
    near((I_b17a ** 2 - I_b17b ** 2) * 0.1 / 1e3, 3.77, rel=1e-2)

    # --- MT2 Fall 2026 (all three questions) ---
    # Q1: before, 90 V -> 13 + 12 -> node A, 30 || 6 (L is a wire). i_s = 90/(25+5) = 3 A, V_A = 15 V, i_L = 2.5 A.
    is_q1 = 90 / (13 + 12 + par(30, 6)); near(is_q1, 3.0)
    va_q1 = is_q1 * par(30, 6); near(va_q1, 15.0); iL_q1 = va_q1 / 6; near(iL_q1, 2.5)
    req_q1 = par(12 + 8, 30) + 6; near(req_q1, 18.0)
    tau_q1 = 36e-3 / req_q1; near(tau_q1, 2e-3); near(6 * iL_q1, 15.0)
    # Q2: source is + at the bottom, so the top of the source is -20 V.
    tau1_q2 = 500 * 8e-6; near(tau1_q2, 4e-3)
    v25_q2 = -20 + 20 * math.exp(-2.5e-3 / tau1_q2); near(v25_q2, -9.294, rel=1e-3)
    vf_q2 = -6.0; near((vf_q2 + 20) / 500 + vf_q2 / 2000 - 25e-3, 0.0)
    tau2_q2 = par(500, 2000) * 8e-6; near(tau2_q2, 3.2e-3); near(1 / tau2_q2, 312.5)
    near(v25_q2 - vf_q2, -3.294, rel=1e-3)
    # Q3: parallel RLC step, i_L = 0.1 + e^{-100t} sin 300t A.
    vc0_q3 = 100 * 3 / 4; near(vc0_q3, 75.0)
    a_q3 = 1 / (2 * 125 * 40e-6); w0_q3 = 1 / math.sqrt(0.25 * 40e-6)
    near(a_q3, 100.0); near(w0_q3 ** 2, 1e5); wd_q3 = math.sqrt(w0_q3 ** 2 - a_q3 ** 2); near(wd_q3, 300.0)
    slope_q3 = vc0_q3 / 0.25; near(slope_q3, 300.0)
    B2_q3 = (slope_q3 + a_q3 * 0.0) / wd_q3; near(B2_q3, 1.0)
    check_ode(a_q3, w0_q3, 0.1, lambda t: 0.1 + math.exp(-100 * t) * math.sin(300 * t))

    # --- Mock Final (6 questions) verification ---
    # Mock Q1 (DC Thévenin Case 2 + max power): 18 V -> 6 Ω (i_x right) -> a; 12 Ω to gnd; dep I source 1*i_x UP into a.
    # Open: (Va-18)/6 + Va/12 - (18-Va)/6 = 0 -> 2(Va-18) + Va - 2(18-Va) = 0 -> 5Va = 72 -> Voc = 14.4 V.
    # Short: Va=0 -> i_x = 3 A -> I_sc = i_x + 1*i_x = 6 A -> R_Th = 14.4 / 6 = 2.4 Ω. P_max = 14.4^2 / (4*2.4) = 21.6 W.
    near(72 / 5, 14.4); near(14.4 / 6, 2.4); near(14.4 ** 2 / (4 * 2.4), 21.6)
    # Mock Q2 (First-order sequential RL): L = 40 mH, i_L(0-)=5 A. 0..5 ms through 4 Ω -> τ1=10 ms, i(5ms)=5*e^-0.5=3.033 A.
    # t>=5 ms adds 4 Ω in parallel -> R=2 Ω, τ2=20 ms -> i(15ms) = 3.033*e^-0.5 = 1.839 A.
    i5_m2 = 5 * math.exp(-0.5); i15_m2 = i5_m2 * math.exp(-0.5)
    near(i5_m2, 3.033, rel=1e-3); near(i15_m2, 1.839, rel=1e-3)
    # Mock Q3 (Series RLC step, underdamped): 36 V step -> R=120 Ω, L=100 mH, C=10 μF (zero init).
    # α=600, ω0=1000, ωd=800. B1'=-36, B2'=-27. v_C = 36 - e^{-600t}(36 cos 800t + 27 sin 800t) V; i = 450 e^{-600t} sin 800t mA.
    check_ode(600, 1000, 36.0, lambda t: 36 - math.exp(-600 * t) * (36 * math.cos(800 * t) + 27 * math.sin(800 * t)))
    # Mock Q4 (Parallel RLC natural, overdamped): R=250 Ω, L=0.5 H, C=2 μF, V0=20 V, I0=0.
    # α = 1/(2*250*2u) = 1000? Wait: 1/sqrt(0.5*2u) = 1000 -> CRITICAL! Let's make it critical or underdamped!
    # With R=250 -> α=1000=ω0 (critical!): i_C(0+) = -20/250 = -80 mA -> v'(0+) = -80m/2u = -40,000 V/s.
    # D2 = 20, D1 = -40000 + 1000(20) = -20000 -> v(t) = (20 - 20000t) e^{-1000t} V!
    check_ode(1000, 1000, 0.0, lambda t: (20 - 20000 * t) * math.exp(-1000 * t))
    # Mock Q5 (AC analysis + phasor diagram): v_s = 100 cos(1000t) V, R=30 Ω, L=40 mH (j40 Ω) in series.
    # Z = 30+j40 = 50∠53.13°, I = 2∠-53.13° A, V_R = 60∠-53.13°, V_L = 80∠36.87°, check 60^2+80^2 = 100^2!
    I_m5 = 100 / (30 + 40j); near(abs(I_m5), 2.0); near(deg(I_m5), -53.13, rel=2e-3)
    # Mock Q6 (AC power + pf correction + max power): 200 V rms (60 Hz), Load 1 = 12 kW @ 0.8 lag (12+j9 kVA), Load 2 = 8 kW @ 1.0 (8+j0 kVA).
    # Total S = 20 + j9 kVA, |I| = sqrt(481)/0.2 = 109.66 A. C for pf=1: 9000 / (2π*60*200^2) = 596.8 uF.
    # Max power from V_Th = 120∠0° V rms, Z_Th = 6 + j8 Ω -> Z_L = 6 - j8 Ω, P_max = 120^2 / (4*6) = 600 W.
    near(abs(20000 + 9000j) / 200, 109.66, rel=1e-3)
    near(9000 / (2 * math.pi * 60 * 200 ** 2) * 1e6, 596.8, rel=1e-3)
    near(120 ** 2 / (4 * 6), 600.0)

    # ==========================================================================
    # PART 3 · TUESDAY (MIXED DRILLS, PAST MIDTERM & TIMED MOCK FINAL)
    # ==========================================================================

    H2('Part 3 · Mixed Practice, Midterms 1 and 2, and a Mock Final')

    P(r'''
This part is all practice, mixed across every topic so you have to pick the method yourself. None of these problems appeared in Parts 1–2.

Before you write any equation, write one line saying which method you'll use. Keep the formula sheet open, like in the exam. On exam day, stop studying by 5:00 pm.
''')

    # ---- 3.1 R_Th DRILL (rth_drill.py) ----------------------------------------
    from rth_drill import build_rth
    build_rth(H3, P, CO, PRAC, sch, near, par)

    # ---- 3.2 MIXED ROUNDS ----------------------------------------------------
    H3('3.2 · Mixed rounds')

    P(r'**Round 1 · Warm-up** *(one each of: DC nodal or mesh, RL step, parallel RLC, series AC, AC power)*')

    PRAC(
        'Bridge with 20 V source and 2 A current source',
        'ELEC 221 Midterm 1, Fall 2026, Q1',
        r'''**(i)** Using either the node-voltage method or mesh-current method, find the current $i_x$ in the top $5\,\Omega$ resistor. **(ii)** Calculate the power absorbed by the top $5\,\Omega$ resistor.

''' + sch(r'''
V1 0,3 -> 0,0 "$20\,\mathrm{V}$"
wire 0,3 -> 0,5
R1 0,5 -> 6,5 "$5\,\Omega$" i="$i_x$"
wire 6,5 -> 6,3
R2 0,3 -> 3,3 "$5\,\Omega$"
R3 3,3 -> 6,3 "$5\,\Omega$"
R4 3,3 -> 3,0 "$5\,\Omega$"
I1 6,3 -> 6,0 "$2\,\mathrm{A}$"
wire 6,0 -> 0,0
label 3,3 "$m$" above
label 6,3 "$r$" right
ground 0,0
'''),
        r'''
**Method:** nodal. The left node is fixed at $20\,\mathrm{V}$, so only $V_m$ and $V_r$ are unknown.

**Working.**
1. **KCL at $m$ (leaving $= 0$):** $\frac{V_m - 20}{5} + \frac{V_m}{5} + \frac{V_m - V_r}{5} = 0 \implies 3V_m - V_r = 20$.
2. **KCL at $r$ (leaving $= 0$):** $\frac{V_r - 20}{5} + \frac{V_r - V_m}{5} + 2 = 0 \implies -V_m + 2V_r = 10$.
3. **Solve:** substitute $V_r = 3V_m - 20$ into the second equation: $-V_m + 6V_m - 40 = 10 \implies V_m = 10\,\mathrm{V}$, $V_r = 10\,\mathrm{V}$.
4. **Current & power:** $i_x = \frac{20 - V_r}{5} = \frac{20 - 10}{5} = 2\,\mathrm{A}$, and $p = i_x^2(5) = 2^2(5) = 20\,\mathrm{W}$.

**Takeaway:** A voltage source to ground fixes one node, so nodal needs fewer equations here. Check that before setting up 3 meshes.
''',
        r'(i) $i_x = 2\,\mathrm{A}$; (ii) $p = 20\,\mathrm{W}$',
        part='Part 3',
    )

    PRAC(
        'RL step response when a switch opens',
        'Textbook P7.35, p. 261',
        r'''The switch has been closed for a long time and opens at $t=0$. Find **(a)** $i_L(0^-)$, **(b)** $i_L(\infty)$ and $\tau$, **(c)** $i_L(t)$ for $t \ge 0$, and **(d)** $v_o(t)$ for $t \ge 0$.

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
'''),
        r'''
**Method:** first-order RL step response.

**Working.**
1. **Before:** switch grounds the left end of $L$, and $L$ is a wire, so $v_o = 0$ and all $6\,\mathrm{A}$ flows left through $L$ against $i_L$: $i_L(0^-) = -6\,\mathrm{A}$.
2. **Final:** $L$ is a wire, $32\,\mathrm{V}$ has $+$ at bottom (top at $-32\,\mathrm{V}$). KCL at right node: $i_L + 6 = \frac{v_o}{8}$ with $v_o = -32 - 12i_L \implies i_L(\infty) = -4\,\mathrm{A}$.
3. **Shape:** sources off → $L$ sees $12 + 8 = 20\,\Omega \implies \tau = \frac{5\,\mathrm{mH}}{20\,\Omega} = 0.25\,\mathrm{ms}$ ($1/\tau = 4000\,\mathrm{s}^{-1}$).
4. **Answer:** $i_L(t) = -4 - 2e^{-4000t}\,\mathrm{A}$, and $v_o(t) = 8(i_L + 6) = 16 - 16e^{-4000t}\,\mathrm{V}$.

**Takeaway:** Check the $32\,\mathrm{V}$ polarity. Its $+$ is at the bottom, so the left node is at $-32\,\mathrm{V}$.
''',
        r'(a) $-6\,\mathrm{A}$; (b) $-4\,\mathrm{A}$, $0.25\,\mathrm{ms}$; (c) $-4-2e^{-4000t}\,\mathrm{A}$; (d) $16-16e^{-4000t}\,\mathrm{V}$',
        part='Part 3',
    )

    PRAC(
        'Parallel RLC step with stored energy (underdamped)',
        'Textbook P8.34, p. 312',
        r'''A $1\,\mathrm{A}$ current source (pointing down) is applied at $t=0$ to $L = 640\,\mathrm{mH}$, $C = 1\,\mu\mathrm{F}$, and $R = 500\,\Omega$ in parallel. At $t=0$, $i_L(0) = 0.5\,\mathrm{A}$ (down) and $v_C(0) = 40\,\mathrm{V}$ ($+$ on top). Find $i_L(t)$ for $t \ge 0$.

''' + sch(r'''
I1 0,3 -> 0,0 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3 -> 6,3 -> 9,3
L1 3,3 -> 3,0 "$640\,\mathrm{mH}$" i="$i_L$"
C1 6,3 -> 6,0 "$1\,\mu\mathrm{F}$" v="$v$"
R1 9,3 -> 9,0 "$500\,\Omega$"
wire 9,0 -> 0,0
'''),
        r'''
```circuitsteps
title "Parallel RLC with source (P8.34) · Formula Sheet §7"
== 1. Before ($0^-$) & 2. Shape (damping)
I1 0,3 -> 0,0 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3 -> 6,3 -> 9,3
L1 3,3 -> 3,0 "$640\,\mathrm{mH}$" i="$i_L$"
C1 6,3 -> 6,0 "$1\,\mu\mathrm{F}$" v="$v$"
R1 9,3 -> 9,0 "$500\,\Omega$"
wire 9,0 -> 0,0
#= text 4.5,3.7 "Parallel RLC + source" color=purple
#+ $i_L(0^-) = 0.5\,\mathrm{A},\; v_C(0^-) = 40\,\mathrm{V}$
#+ $\omega_0 = 1250\,\mathrm{rad/s}$
#+ $\alpha = 1000\,\mathrm{s}^{-1}$ (Under)
--
- **1. Before:** Given $i_L(0^-) = 0.5\,\mathrm{A}$ (down), $v_C(0^-) = 40\,\mathrm{V}$ ($+$ on top).
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{0.64\cdot 1\mu}} = 1250\,\mathrm{rad/s}$, $\;\alpha = \frac{1}{2(500)(1\mu)} = 1000 < \omega_0$ → **Underdamped**.

== 3. Choose $x(t)$ & final $x_f = x(\infty)$
I1 0,3 -> 0,0 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3 -> 6,3 -> 9,3
wire 3,3 -> 3,0
gap 6,3 -> 6,0
R1 9,3 -> 9,0 "$500\,\Omega$"
wire 9,0 -> 0,0
#= path 3,0 -> 3,3 -> 0,3 -> 0,0 "$1\,\mathrm{A}$ pulls UP" color=pink
#+ $x = i_L,\; x_f = -1\,\mathrm{A}$
--
Parallel with source $\Rightarrow x = i_L$. At steady state $L$ is a wire and the downward $1\,\mathrm{A}$ source pulls current **up** through $L$ (opposite to $i_L$), so $x_f = -1\,\mathrm{A}$.

== 4. Start, 5. Solution & 6. Constants
I1 0,3 -> 0,0 "$1\,\mathrm{A}$"
wire 0,3 -> 3,3 -> 6,3 -> 9,3
L1 3,3 -> 3,0 "$640\,\mathrm{mH}$" i="$i_L(t)$"
V1 6,3 -> 6,0 "$40\,\mathrm{V}$"
R1 9,3 -> 9,0 "$500\,\Omega$"
wire 9,0 -> 0,0
#= text 4.5,1.5 "$v_L(0^+)=40\,\mathrm{V}$" color=green
#+ $i_L(0^+) = 0.5\,\mathrm{A},\; i_L'(0^+) = 62.5\,\mathrm{A/s}$
#+ $\omega_d = 750\,\mathrm{rad/s}$
#+ $B_1 = 1.5,\; B_2 = 2.083$
--
- **4. Start:** $i_L(0^+) = 0.5\,\mathrm{A}$; slope $i_L'(0^+) = \frac{v_C(0^+)}{L} = \frac{40}{0.64} = 62.5\,\mathrm{A/s}$.
- **5. Solution:** $\omega_d = \sqrt{1250^2 - 1000^2} = 750\,\mathrm{rad/s}$.
- **6. Constants:** $B_1 = 0.5 - (-1) = 1.5$, $\;B_2 = \frac{62.5 + 1000(1.5)}{750} = 2.083$.
$$i_L(t) = -1 + e^{-1000t}(1.5\cos 750t + 2.083\sin 750t)\,\mathrm{A}$$
```
''',
        r'$i_L(t) = -1 + e^{-1000t}(1.5\cos 750t + 2.083\sin 750t)\,\mathrm{A}$',
        part='Part 3',
    )

    PRAC(
        'Series RLC in AC & parallel R||L power triangle',
        'Textbook P9.20 (p. 364) & P10.17 (p. 403)',
        r'''**(P9.20)** $v_s = 500\cos(8000t + 60^\circ)\,\mathrm{V}$ drives $400\,\Omega$, $87.5\,\mathrm{mH}$, and $0.3125\,\mu\mathrm{F}$ in series. Find $i(t)$.
**(P10.17)** A $1350\,\Omega$ resistor in parallel with $405\,\mathrm{mH}$ is driven by $v = 90\cos(2500t)\,\mathrm{V}$ (peak). Find $P, Q, |S|$, and pf.''',
        r'''
**Method:** AC analysis, then power from $Z$. The source is peak, so $V_{\text{rms}} = 90/\sqrt{2} = 63.64\,\mathrm{V}$.

**Working.**
- **P9.20:** $Z = 400 + j700 - j400 = 400 + j300 = 500\angle 36.87^\circ\,\Omega \implies \mathbf{I} = \frac{500\angle 60^\circ}{500\angle 36.87^\circ} = 1\angle 23.13^\circ\,\mathrm{A} \implies i = \cos(8000t + 23.13^\circ)\,\mathrm{A}$.
- **P10.17:** $X_L = 2500(0.405) = 1012.5\,\Omega$; $V_{\text{rms}}^2 = \frac{90^2}{2} = 4050$.
  $P = \frac{V_{\text{rms}}^2}{R} = \frac{4050}{1350} = 3\,\mathrm{W}$; $Q = \frac{V_{\text{rms}}^2}{X_L} = \frac{4050}{1012.5} = 4\,\mathrm{VAR}$; $|S| = \sqrt{3^2+4^2} = 5\,\mathrm{VA}$; $\text{pf} = \frac{3}{5} = 0.6$ lagging.

**Takeaway:** Here $R$ and $L$ are in parallel across a known voltage, so $P = V_{\text{rms}}^2/R$ and $Q = V_{\text{rms}}^2/X_L$ work. Each branch is pure $R$ or pure $L$.
''',
        r'P9.20: $\cos(8000t+23.13^\circ)\,\mathrm{A}$; P10.17: $P=3\,\mathrm{W}$, $Q=4\,\mathrm{VAR}$, $|S|=5\,\mathrm{VA}$, pf $0.6$ lag',
        part='Part 3',
    )

    P(r'**Round 2 · Exam level** *(max power from Midterm 1, RL, series RLC, AC source transform, AC power and rms)*')

    PRAC(
        'Max power transfer with a decoy resistor in series with a current source',
        'ELEC 221 Midterm 1, Fall 2026, Q2',
        r'''**(i)** Find the value of $R$ that enables the circuit shown to deliver maximum power to the terminals $a, b$. **(ii)** Find the maximum power delivered to $R$.

''' + sch(r'''
V1 0,3 -> 0,0 "$10\,\mathrm{V}$"
wire 0,3 -> 2,3
R1 2,3 -> 2,0 "$2\,\Omega$"
R2 2,3 -> 5,3 "$2\,\Omega$"
R3 5,3 -> 5,1.5 "$1\,\Omega$"
I1 5,0 -> 5,1.5 "$2\,\mathrm{A}$"
wire 5,3 -> 7.5,3
R4 7.5,3 -> 7.5,0 "$2\,\Omega$"
R5 7.5,3 -> 10,3 "$2\,\Omega$"
RL 10,3 -> 10,0 "$R$"
wire 10,0 -> 0,0
label 5,3 "$c$" above
label 10,3 "$a$" right
label 10,0 "$b$" right
ground 0,0
'''),
        r'''
**Method:** Thévenin with only independent sources, then max power. Watch the resistor in series with the current source: it drops out.

**Working.**
1. **Remove $R$ and find $V_{Th} = V_{oc}$:** no current in the right $2\,\Omega$, so $V_{oc} = V_c$.
   The left $2\,\Omega$ sits directly across the $10\,\mathrm{V}$ source (does not change the $10\,\mathrm{V}$ node), and the $1\,\Omega$ in series with the $2\,\mathrm{A}$ source drops out of KCL.
   KCL at $c$: $\frac{V_c - 10}{2} + \frac{V_c}{2} - 2 = 0 \implies V_c = 7\,\mathrm{V} \implies V_{Th} = 7\,\mathrm{V}$.
2. **Find $R_{Th}$ (sources off):** $10\,\mathrm{V} \to$ wire (shorts out the left $2\,\Omega$), $2\,\mathrm{A} \to$ open (which disconnects the $1\,\Omega$).
   Looking in from $a$–$b$: $R_{Th} = 2 + (2\parallel 2) = 3\,\Omega$.
3. **Max power:** $R = R_{Th} = 3\,\Omega$, and $P_{\max} = \frac{7^2}{4(3)} = 4.083\,\mathrm{W}$.

**Takeaway:** A resistor in series with a current source drops out of KCL. It also drops out of $R_{Th}$, because the current source turns into an open.
''',
        r'(i) $R = 3\,\Omega$; (ii) $P_{\max} = 4.083\,\mathrm{W}$',
        part='Part 3',
    )

    PRAC(
        'Reverse RL time constant + AC source transforms + non-sinusoidal RMS',
        'Week 8 Tutorial Q1, Textbook P9.44 & P10.13',
        r'''**(Week 8 Tut Q1)** An inductor $L$ with $i_L(0) = 3\,\mathrm{mA}$ discharges through $10\,\Omega$ and reaches half its current at $t = 1\,\mathrm{ms}$. Find $L$, initial energy, and % energy dissipated by $2\,\mathrm{ms}$.
**(P9.44)** Use AC source transformations to find $\mathbf{V}_{Th}$ and $Z_{Th}$ (series impedance $j40 - j22 = j18\,\Omega$ feeding $24\,\Omega$ shunt, $80\angle -36.87^\circ\,\mathrm{V}$ equivalent).
**(P10.13)** A periodic current rises linearly $0 \to 30\,\mathrm{A}$ over $40\,\mathrm{ms}$ and falls linearly $30 \to 0\,\mathrm{A}$ over $10\,\mathrm{ms}$ ($T = 50\,\mathrm{ms}$). Find $I_{\text{rms}}$.''',
        r'''
**Method:** the first-order time formula, an AC source transform, and rms of a non-sinusoid.

**Working.**
- **Week 8 Tut Q1:** $1\,\mathrm{ms} = \tau\ln 2 \implies \tau = 1.443\,\mathrm{ms} \implies L = R\tau = 14.43\,\mathrm{mH}$.
  $w(0) = \frac{1}{2}(14.43\mathrm{m})(3\mathrm{m})^2 = 64.94\,\mathrm{nJ}$; the stored energy falls as $e^{-2t/\tau}$, so at $1\,\mathrm{ms}$ it's $e^{-2\ln 2} = \frac{1}{4}$ of $w(0)$ ($75\%$ used up), and at $2\,\mathrm{ms}$ it's $\frac{1}{16}$ ($93.75\%$ used up).
- **P9.44:** $Z_{Th} = 24\parallel j18 = 8.64 + j11.52\,\Omega$, $\mathbf{V}_{Th} = 48 - j36 = 60\angle -36.87^\circ\,\mathrm{V}$.
- **P10.13:** each ramp has mean-square $\frac{I_p^2}{3} = \frac{900}{3} = 300$, so $I_{\text{rms}}^2 = \frac{1}{50}(300\cdot 40 + 300\cdot 10) = 300 \implies I_{\text{rms}} = \sqrt{300} = 17.32\,\mathrm{A}$

**Takeaway:** Any triangle or sawtooth going from $0$ up to $I_p$ and back (even a lopsided one) has $I_{\text{rms}} = I_p/\sqrt{3}$.
''',
        r'Tut 8 Q1: $L=14.43\,\mathrm{mH}$, $64.94\,\mathrm{nJ}$; P9.44: $60\angle -36.87^\circ\,\mathrm{V}$, $8.64+j11.52\,\Omega$; P10.13: $17.32\,\mathrm{A}$',
        part='Part 3',
    )

    P(r'**Round 3 · Full exam mix** *(Δ–Y bridge from Midterm 1, RL with a dependent source, AC source transform, power factor correction)*')

    PRAC(
        'Diamond bridge Δ→Y and source power',
        'ELEC 221 Midterm 1, Fall 2026, Q3',
        r'''Use a delta-to-wye transformation and find the voltage $v_1$. What is the power delivered by the $200\,\mathrm{mA}$ current source?

''' + sch(r'''
I1 0,0 -> 0,4 "$200\,\mathrm{mA}$" v_rev="$v_1$"
wire 0,4 -> 4,4
R1 4,4 -> 2,2 "$10\,\Omega$"
R2 4,4 -> 6,2 "$20\,\Omega$"
R3 2,2 -> 6,2 "$30\,\Omega$"
R4 2,2 -> 4,0 "$40\,\Omega$"
R5 6,2 -> 4,0 "$50\,\Omega$"
wire 4,0 -> 0,0
'''),
        r'''
**Method:** Δ→Y.

**Working.**
1. **Top Δ ($10, 20, 30\,\Omega$, sum $= 60\,\Omega$) → Y:**
   $$R_1 = \frac{10(20)}{60} = \frac{10}{3}\,\Omega,\qquad R_2 = \frac{10(30)}{60} = 5\,\Omega,\qquad R_3 = \frac{20(30)}{60} = 10\,\Omega$$
2. **Collapse legs:** left leg $5 + 40 = 45\,\Omega$; right leg $10 + 50 = 60\,\Omega$; parallel $45\parallel 60 = \frac{180}{7} = 25.71\,\Omega$.
3. **Total $R$, $v_1$, and power:** $R_{\text{eq}} = \frac{10}{3} + \frac{180}{7} = \frac{610}{21} = 29.05\,\Omega$.
   $$v_1 = (0.2\,\mathrm{A})(29.05\,\Omega) = 5.810\,\mathrm{V},\qquad p = (5.810)(0.2) = 1.162\,\mathrm{W}\text{ delivered}$$

**Takeaway:** Convert the top triangle ($10, 20, 30$), not the bottom one. Its sum is $60$, so the numbers come out clean ($5\,\Omega$, $10\,\Omega$).
''',
        r'$v_1 = 5.810\,\mathrm{V}$, $p = 1.162\,\mathrm{W}$ delivered',
        part='Part 3',
    )

    PRAC(
        'AC source transforms & power-factor savings',
        'Eren W11 p9 (Ex 9.11) & Bakhshai W11 p15–17',
        r'''**(Ex 9.11)** Use repeated AC source transformations to find $\mathbf{V}_0$ across the load.
**(Bakhshai W11 p15–17)** A $480\,\mathrm{V}$ rms bus feeds **(a)** $88\,\mathrm{kW}$ at pf $0.707$ lagging over a $0.08\,\Omega$ line (find $P_{\text{source}}$, and compare with pf $0.9$), and **(b)** $100\,\mathrm{kW}$ at pf $0.707$ lagging over a $0.1\,\Omega$ line raised to pf $0.94$ (find the kW saved).''',
        r'''
**Method:** AC source transform, then line loss: $I_{\text{rms}} = \frac{P}{V_{\text{rms}}\,\text{pf}}$, $P_{\text{loss}} = I_{\text{rms}}^2 R_{\text{line}}$.

**Working.**
- **Ex 9.11:** $\mathbf{V}_0 = 36.12 - j18.84 = 40.74\angle -27.55^\circ\,\mathrm{V}$.
- **Bakhshai (a):** at pf $0.7071$, $I = \frac{88\,000}{(0.7071)(480)} = 259.3\,\mathrm{A} \implies P_{\text{loss}} = 5.38\,\mathrm{kW} \implies P_{\text{source}} = 93.38\,\mathrm{kW}$. At pf $0.9$, $I = 203.7\,\mathrm{A} \implies P_{\text{source}} = 91.32\,\mathrm{kW}$.
- **Bakhshai (b):** at pf $0.7071$, $I = 294.6\,\mathrm{A}$ ($8.68\,\mathrm{kW}$ loss); at pf $0.94$, $I = 221.6\,\mathrm{A}$ ($4.91\,\mathrm{kW}$ loss) → saves $8.68 - 4.91 = 3.77\,\mathrm{kW}$.

**Takeaway:** A higher power factor means less line current, and the loss $I^2R_{\text{line}}$ drops with the square of it.
''',
        r'Ex 9.11: $40.74\angle -27.55^\circ\,\mathrm{V}$; Bakhshai: (a) $93.38\,\mathrm{kW}$ vs $91.32\,\mathrm{kW}$; (b) saves $3.77\,\mathrm{kW}$',
        part='Part 3',
    )

    # ---- MIDTERM 2 (FALL 2026) -----------------------------------------------
    P(r"""**Round 4 · Midterm 2, Fall 2026 (the real one)** *(RL with a switch, RC with two switches, parallel RLC step)*

These are the three questions from Midterm 2, worded as on the exam. That exam's formula sheet only gave the RL/RC equation and the parallel RLC equations, so try them with just those.""")

    PRAC(
        'RL natural response after a two-position switch',
        'ELEC 221 Midterm 2, Fall 2026, Q1',
        r"""The switch in the circuit in Fig. 1 has been in position 1 for a long time. At $t = 0$, the switch moves instantaneously to position 2. Find $v_o(t)$ for $t \ge 0^+$.

""" + sch(r"""
V1 0,3 -> 0,0 "$90\,\mathrm{V}$"
R1 0,3 -> 3,3 "$13\,\Omega$"
S1 3,3 -> 5,3 "$1$" state=closed action=open
S2 5,3 -> 5,1.5 "$2$" action=close
R2 5,1.5 -> 5,0 "$8\,\Omega$"
R3 5,3 -> 8,3 "$12\,\Omega$"
R4 8,3 -> 8,0 "$30\,\Omega$"
L1 8,3 -> 11,3 "$36\,\mathrm{mH}$" i="$i_L$"
R5 11,3 -> 11,0 "$6\,\Omega$" v="$v_o$"
wire 11,0 -> 0,0
label 8,3 "$a$" above
ground 0,0
"""),
        r"""
**Method:** RL natural response. Find $i_L$ first (it can't jump), then $v_o = 6\,i_L$.

**Approach.** After the switch moves, the $90\,\mathrm{V}$ source is cut off. The inductor just drains its stored current through the resistors, so $i_L$ decays to $0$.

**Working.**
1. **Before ($t = 0^-$):** the inductor is a wire, so the $6\,\Omega$ sits in parallel with the $30\,\Omega$: $30\parallel 6 = 5\,\Omega$. The source sees $13 + 12 + 5 = 30\,\Omega$.
   $$i_s = \frac{90}{30} = 3\,\mathrm{A},\qquad V_a = (3)(5) = 15\,\mathrm{V},\qquad i_L(0^-) = \frac{15}{6} = 2.5\,\mathrm{A}$$
2. **Start:** $i_L(0^+) = i_L(0^-) = 2.5\,\mathrm{A}$.
3. **Final:** no source is left, so $i_L(\infty) = 0$.
4. **Time constant:** the inductor sees the $6\,\Omega$ in series with $30\,\Omega \parallel (12 + 8)\,\Omega$:
   $$R_{Th} = 6 + (30\parallel 20) = 6 + 12 = 18\,\Omega,\qquad \tau = \frac{36\,\mathrm{mH}}{18\,\Omega} = 2\,\mathrm{ms}$$
5. **Plug in:** $i_L(t) = 0 + (2.5 - 0)e^{-t/0.002} = 2.5e^{-500t}\,\mathrm{A}$.
6. **Find $v_o$:** $i_L$ flows down through the $6\,\Omega$, into its $+$ side, so
   $$v_o(t) = 6\,i_L(t) = 15e^{-500t}\,\mathrm{V}$$

**Takeaway:** In position 2 the $12\,\Omega$ and $8\,\Omega$ end up in series with each other, and that pair is in parallel with the $30\,\Omega$. Redraw the circuit after the switch before you combine anything.
""",
        r'$v_o(t) = 15e^{-500t}\,\mathrm{V}$ for $t \ge 0^+$',
        part='Part 3',
    )

    PRAC(
        'RC with two switches (sequential switching)',
        'ELEC 221 Midterm 2, Fall 2026, Q2',
        r"""There is no energy stored in the capacitor in the circuit in Fig. 2 when switch 1 closes at $t = 0$. Switch 2 closes $2.5$ milliseconds later. Find $v_o(t)$ for $t \ge 0$.

""" + sch(r"""
V1 0,0 -> 0,3 "$20\,\mathrm{V}$"
R1 0,3 -> 3,3 "$500\,\Omega$"
S1 3,3 -> 5,3 "$t=0$" action=close
C1 5,3 -> 5,0 "$8\,\mu\mathrm{F}$" v="$v_o$"
S2 5,3 -> 8,3 "$t=2.5\,\mathrm{ms}$" action=close
R2 8,3 -> 8,0 "$2\,\mathrm{k\Omega}$"
wire 8,3 -> 10.5,3
I1 10.5,0 -> 10.5,3 "$25\,\mathrm{mA}$"
wire 10.5,0 -> 0,0
ground 0,0
"""),
        r"""
**Method:** sequential switching. Solve $0 \le t \le 2.5\,\mathrm{ms}$ first, hand off $v_o(2.5\,\mathrm{ms})$, then solve again with the new circuit.

**Approach.** $v_o$ is the capacitor voltage, so it can't jump. Watch the source: its $+$ is at the **bottom**, so it pulls the top node toward $-20\,\mathrm{V}$.

**Working.**
1. **Interval 1 ($0 \le t \le 2.5\,\mathrm{ms}$):** only switch 1 is closed. The capacitor charges from the source through $500\,\Omega$.
   - Start: $v_o(0) = 0$ (no stored energy).
   - Final: the capacitor would charge all the way to $-20\,\mathrm{V}$.
   - Time constant: $\tau_1 = (500)(8\,\mu\mathrm{F}) = 4\,\mathrm{ms}$.
   $$v_o(t) = -20 + (0 - (-20))e^{-t/0.004} = -20 + 20e^{-250t}\,\mathrm{V}$$
2. **Hand-off at $2.5\,\mathrm{ms}$:**
   $$v_o(2.5\,\mathrm{ms}) = -20 + 20e^{-0.625} = -9.294\,\mathrm{V}$$
3. **Interval 2 ($t \ge 2.5\,\mathrm{ms}$):** switch 2 adds the $2\,\mathrm{k\Omega}$ and the $25\,\mathrm{mA}$ source.
   - Final: capacitor open, KCL at the top node (leaving $= 0$): $\frac{v + 20}{500} + \frac{v}{2000} - 0.025 = 0$, so $4(v + 20) + v = 50$ and $v_f = -6\,\mathrm{V}$.
   - Time constant: sources off ($20\,\mathrm{V}$ → wire, $25\,\mathrm{mA}$ → open), so the capacitor sees $500\parallel 2000 = 400\,\Omega$. Then $\tau_2 = (400)(8\,\mu\mathrm{F}) = 3.2\,\mathrm{ms}$, and $1/\tau_2 = 312.5\,\mathrm{s}^{-1}$.
4. **Plug in** (with $t - 2.5\,\mathrm{ms}$ in the exponent):
   $$v_o(t) = -6 + (-9.294 - (-6))e^{-312.5(t - 0.0025)} = -6 - 3.294e^{-312.5(t - 0.0025)}\,\mathrm{V}$$

**Takeaway:** Two switches means two first-order problems. The end value of the first is the start value of the second, and $\tau$ changes.
""",
        r'$v_o = -20 + 20e^{-250t}\,\mathrm{V}$ for $0 \le t \le 2.5\,\mathrm{ms}$; $v_o = -6 - 3.294e^{-312.5(t-0.0025)}\,\mathrm{V}$ for $t \ge 2.5\,\mathrm{ms}$',
        part='Part 3',
    )

    PRAC(
        'Parallel RLC step with a charged capacitor',
        'ELEC 221 Midterm 2, Fall 2026, Q3',
        r"""The switch in the circuit shown in Fig. 3 has been in the left position for a long time before moving to the right position at $t = 0$. Find $i_L(t)$ for $t \ge 0$.

""" + sch(r"""
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
R1 0,3 -> 3,3 "$1\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$3\,\mathrm{k\Omega}$"
S1 3,3 -> 5,3 "left" state=closed action=open
C1 5,3 -> 5,0 "$40\,\mu\mathrm{F}$" v="$v_C$"
S2 8,3 -> 5,3 "right" action=close
L1 8,3 -> 8,0 "$250\,\mathrm{mH}$" i="$i_L$"
wire 8,3 -> 11,3
R3 11,3 -> 11,0 "$125\,\Omega$"
wire 11,3 -> 14,3
I1 14,0 -> 14,3 "$100\,\mathrm{mA}$"
wire 14,0 -> 0,0
ground 0,0
"""),
        r"""
```circuitsteps
title "Midterm 2 Q3 · Parallel RLC with source · Formula Sheet §7"
== 1. Before ($0^-$): switch at left
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
R1 0,3 -> 3,3 "$1\,\mathrm{k\Omega}$"
R2 3,3 -> 3,0 "$3\,\mathrm{k\Omega}$"
wire 3,3 -> 5,3
gap 5,3 -> 5,0 v="$75\,\mathrm{V}$"
wire 8,3 -> 8,0
wire 8,3 -> 11,3
R3 11,3 -> 11,0 "$125\,\Omega$"
wire 11,3 -> 14,3
I1 14,0 -> 14,3 "$100\,\mathrm{mA}$"
wire 14,0 -> 0,0
ground 0,0
#= path 14,3 -> 8,3 -> 8,0 "$0.1\,\mathrm{A}$" color=pink
#+ $v_C(0^-) = 75\,\mathrm{V}$
#+ $i_L(0^-) = 0.1\,\mathrm{A}$
--
Two separate steady-state circuits before $t=0$:
- Left ($C$ open): voltage divider $v_C(0^-) = 100\cdot\frac{3}{1+3} = 75\,\mathrm{V}$.
- Right ($L$ wire shorts $125\,\Omega$): $L$ takes all $100\,\mathrm{mA} \implies i_L(0^-) = 0.1\,\mathrm{A}$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$ (switch at right)
C1 5,3 -> 5,0 "$40\,\mu\mathrm{F}$" v="$v_C$"
wire 5,3 -> 8,3 -> 11,3 -> 14,3
L1 8,3 -> 8,0 "$250\,\mathrm{mH}$" i="$i_L$"
R3 11,3 -> 11,0 "$125\,\Omega$"
I1 14,0 -> 14,3 "$100\,\mathrm{mA}$"
wire 14,0 -> 5,0
ground 5,0
#= text 9.5,3.7 "Parallel RLC + source" color=purple
#+ $\omega_0^2 = 10^5,\; \alpha = 100$ (Under)
#+ $x = i_L,\; x_f = 0.1\,\mathrm{A}$
--
- **2. Shape:** $\omega_0^2 = \frac{1}{(0.25)(40\mu)} = 10^5$, $\;\alpha = \frac{1}{2(125)(40\mu)} = 100$. Since $\alpha^2 = 10^4 < \omega_0^2$ → **Underdamped**.
- **3. Choose $x, x_f$:** Parallel with source $\Rightarrow x = i_L$, $x_f = I_s = 0.1\,\mathrm{A}$.

== 4. Start, 5. Solution & 6. Constants
V1 5,3 -> 5,0 "$75\,\mathrm{V}$"
wire 5,3 -> 8,3 -> 11,3 -> 14,3
L1 8,3 -> 8,0 "$250\,\mathrm{mH}$" i="$i_L(t)$"
R3 11,3 -> 11,0 "$125\,\Omega$"
I1 14,0 -> 14,3 "$100\,\mathrm{mA}$"
wire 14,0 -> 5,0
ground 5,0
#= text 6.5,1.5 "$v_L(0^+)=75\,\mathrm{V}$" color=green
#+ $i_L(0^+) = 0.1\,\mathrm{A},\; i_L'(0^+) = 300\,\mathrm{A/s}$
#+ $\omega_d = 300\,\mathrm{rad/s}$
#+ $B_1 = 0,\; B_2 = 1$
--
- **4. Start:** $i_L(0^+) = 0.1\,\mathrm{A}$; parallel with $C \implies i_L'(0^+) = \frac{v_C(0^+)}{L} = \frac{75}{0.25} = 300\,\mathrm{A/s}$.
- **5. Solution:** $\omega_d = \sqrt{10^5 - 10^4} = 300\,\mathrm{rad/s}$.
- **6. Constants:** $B_1 = 0.1 - 0.1 = 0$, $\;B_2 = \frac{300 + 100(0)}{300} = 1$.
$$i_L(t) = 0.1 + e^{-100t}\sin(300t)\,\mathrm{A}$$
```
""",
        r'$i_L(t) = 0.1 + e^{-100t}\sin(300t)\,\mathrm{A}$ for $t \ge 0$',
        part='Part 3',
    )

    # ---- 3.2 TIMED MOCK FINAL ------------------------------------------------
    H3('3.3 · Timed mock final (2 hours, formula sheet only)')

    CO('reminder', r'''
**Mock rules**
- Set a 2-hour timer.
- Close everything except your formula sheet.
- Start every solution with one line naming the method.

Rough timing: Q1 and Q2 about 15 min each, Q3 and Q4 about 25 min each, Q5 and Q6 about 20 min each.
''')

    PRAC(
        'Mock Q1 · Mixed-source Thévenin & max power (15 min)',
        'Mock Final — DC',
        r'''A $18\,\mathrm{V}$ source feeds a $6\,\Omega$ resistor ($i_x$ pointing right) into node $a$. Between $a$ and ground $b$ are a $12\,\Omega$ resistor and a dependent current source $1\,i_x$ pointing **up** into $a$. Find **(a)** $V_{Th}$ and $R_{Th}$ at $a$–$b$, and **(b)** $R_L$ and $p_{\max}$.''',
        r'''
**Method:** Thévenin with independent + dependent sources, then max power.

**Working.**
1. **$V_{oc}$ ($a$–$b$ open):** $i_x = \frac{18-V_a}{6}$. KCL at $a$: $\frac{V_a-18}{6} + \frac{V_a}{12} - \frac{18-V_a}{6} = 0 \implies 5V_a = 72 \implies V_{oc} = 14.4\,\mathrm{V}$.
2. **$I_{sc}$ (short $a$–$b$):** $V_a = 0 \implies i_x = 3\,\mathrm{A}$, $12\,\Omega$ carries $0$. $I_{sc} = i_x + 1\,i_x = 6\,\mathrm{A}$.
3. **$R_{Th}$ & max power:** $R_{Th} = \frac{14.4}{6} = 2.4\,\Omega \implies R_L = 2.4\,\Omega$, $p_{\max} = \frac{14.4^2}{4(2.4)} = 21.6\,\mathrm{W}$.

**Takeaway:** Mixed sources: $V_{oc}$, then $I_{sc}$, then divide.
''',
        r'(a) $V_{Th}=14.4\,\mathrm{V}$, $R_{Th}=2.4\,\Omega$; (b) $R_L=2.4\,\Omega$, $p_{\max}=21.6\,\mathrm{W}$',
        part='Part 3',
        star=False,
    )

    PRAC(
        'Mock Q2 · Sequential RL switching (15 min)',
        'Mock Final — First Order',
        r'''A $40\,\mathrm{mH}$ inductor carries $i_L(0^-) = 5\,\mathrm{A}$. At $t=0$ it discharges through $4\,\Omega$. At $t=5\,\mathrm{ms}$, a second $4\,\Omega$ resistor is switched in parallel with the first. Find $i_L(5\,\mathrm{ms})$ and $i_L(15\,\mathrm{ms})$.''',
        r'''
**Method:** sequential switching.

**Working.**
1. **Interval 1 ($0 \le t \le 5\,\mathrm{ms}$):** $\tau_1 = \frac{40\mathrm{m}}{4} = 10\,\mathrm{ms} \implies i_L(5\,\mathrm{ms}) = 5e^{-0.5} = 3.033\,\mathrm{A}$.
2. **Interval 2 ($t \ge 5\,\mathrm{ms}$):** $R_2 = 4\parallel 4 = 2\,\Omega \implies \tau_2 = \frac{40\mathrm{m}}{2} = 20\,\mathrm{ms} \implies i_L(15\,\mathrm{ms}) = 3.033e^{-10/20} = 1.839\,\mathrm{A}$.

**Takeaway:** The parallel resistor halves $R$, which doubles $\tau = L/R$.
''',
        r'$i_L(5\,\mathrm{ms}) = 3.033\,\mathrm{A}$, $i_L(15\,\mathrm{ms}) = 1.839\,\mathrm{A}$',
        part='Part 3',
        star=False,
    )

    PRAC(
        'Mock Q3 · Series RLC step + derived current (25 min)',
        'Mock Final — Series RLC',
        r'''A $36\,\mathrm{V}$ step is applied at $t=0$ to $R=120\,\Omega$, $L=100\,\mathrm{mH}$, $C=10\,\mu\mathrm{F}$ in series (zero initial energy). Find $v_C(t)$ and $i(t)$ for $t \ge 0$.

''' + sch(r'''
V1 0,3 -> 0,0 "$36\,\mathrm{V}$"
S1 0,3 -> 2.5,3 "$t=0$" action=close
R1 2.5,3 -> 5.5,3 "$120\,\Omega$" i="$i$"
L1 5.5,3 -> 8.5,3 "$100\,\mathrm{mH}$"
C1 8.5,3 -> 8.5,0 "$10\,\mu\mathrm{F}$" v="$v_C$" flip
wire 8.5,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Mock Q3 · Series RLC with source · Formula Sheet §7"
== 1. Before ($0^-$): zero initial energy
V1 0,3 -> 0,0 "$36\,\mathrm{V}$"
S1 0,3 -> 2.5,3 "$t=0$"
R1 2.5,3 -> 5.5,3 "$120\,\Omega$"
L1 5.5,3 -> 8.5,3 "$100\,\mathrm{mH}$"
C1 8.5,3 -> 8.5,0 "$10\,\mu\mathrm{F}$" v="$0\,\mathrm{V}$" flip
wire 8.5,0 -> 0,0
ground 0,0
#+ $v_C(0^-) = 0,\; i(0^-) = 0$
--
Zero initial energy before $t=0$: $v_C(0^-) = 0$, $i(0^-) = 0$.

== 2. Shape & 3. Choose $x(t)$, final $x_f$
V1 0,3 -> 0,0 "$36\,\mathrm{V}$"
wire 0,3 -> 2.5,3
R1 2.5,3 -> 5.5,3 "$120\,\Omega$"
wire 5.5,3 -> 8.5,3
gap 8.5,3 -> 8.5,0 v="$36\,\mathrm{V}$" flip
wire 8.5,0 -> 0,0
ground 0,0
#= text 4.2,1.5 "Steady state: $v_C(\infty)=36\,\mathrm{V}$" color=purple
#+ $\omega_0 = 1000,\; \alpha = 600$ (Under)
#+ $x = v_C,\; x_f = 36\,\mathrm{V}$
--
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{0.1\cdot 10\mu}} = 1000$, $\;\alpha = \frac{120}{2(0.1)} = 600 < \omega_0$ → **Underdamped**.
- **3. Choose $x, x_f$:** Series with source $\Rightarrow x = v_C$, $x_f = V_s = 36\,\mathrm{V}$.

== 4. Start, 5. Solution & 6. Constants
V1 0,3 -> 0,0 "$36\,\mathrm{V}$"
wire 0,3 -> 2.5,3
R1 2.5,3 -> 5.5,3 "$120\,\Omega$"
L1 5.5,3 -> 8.5,3 "$100\,\mathrm{mH}$"
C1 8.5,3 -> 8.5,0 "$10\,\mu\mathrm{F}$" v="$v_C(t)$" flip
wire 8.5,0 -> 0,0
ground 0,0
#= text 4.2,1.5 "$\omega_d = 800\,\mathrm{rad/s}$" color=blue
#+ $v_C(0^+) = 0,\; v_C'(0^+) = 0$
#+ $\omega_d = 800\,\mathrm{rad/s}$
#+ $B_1 = -36,\; B_2 = -27$
--
- **4. Start:** $v_C(0^+) = 0$; slope $v_C'(0^+) = \frac{i(0^+)}{C} = 0$.
- **5–6. Sol & Const:** $\omega_d = 800$. $B_1 = 0 - 36 = -36$, $\;B_2 = \frac{0 + 600(-36)}{800} = -27$.
$$v_C(t) = 36 - e^{-600t}(36\cos 800t + 27\sin 800t)\,\mathrm{V}$$

== 7. Other variable ($i$)
V1 0,3 -> 0,0 "$36\,\mathrm{V}$"
wire 0,3 -> 2.5,3
R1 2.5,3 -> 5.5,3 "$120\,\Omega$" i="$i(t)$"
L1 5.5,3 -> 8.5,3 "$100\,\mathrm{mH}$"
C1 8.5,3 -> 8.5,0 "$10\,\mu\mathrm{F}$" flip
wire 8.5,0 -> 0,0
ground 0,0
#= path 0,3 -> 8.5,3 -> 8.5,0 "$i = C\,dv_C/dt$" color=green
#+ $i(t) = 450e^{-600t}\sin 800t\,\mathrm{mA}$
--
Differentiate $v_C(t)$: $i(t) = C\frac{dv_C}{dt} = 450e^{-600t}\sin(800t)\,\mathrm{mA}$.
```
''',
        r'$v_C = 36 - e^{-600t}(36\cos 800t + 27\sin 800t)\,\mathrm{V}$, $i = 450e^{-600t}\sin 800t\,\mathrm{mA}$',
        part='Part 3',
        star=False,
    )

    PRAC(
        'Mock Q4 · Parallel RLC natural, critically damped (25 min)',
        'Mock Final — Parallel RLC',
        r'''A parallel RLC with $R=250\,\Omega$, $L=0.5\,\mathrm{H}$, $C=2\,\mu\mathrm{F}$ has no source, $v(0^-) = 20\,\mathrm{V}$, and $i_L(0^-) = 0$. Find $v(t)$ for $t \ge 0$.

''' + sch(r'''
R1 0,3 -> 0,0 "$250\,\Omega$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$0.5\,\mathrm{H}$" i="$i_L$"
C1 6,3 -> 6,0 "$2\,\mu\mathrm{F}$" v="$v$" flip
wire 6,0 -> 0,0
ground 0,0
'''),
        r'''
```circuitsteps
title "Mock Q4 · Parallel RLC, critically damped · Formula Sheet §7"
== 1. Before ($0^-$), 2. Shape & 3. Choose $x(t)$, final $x_f$
R1 0,3 -> 0,0 "$250\,\Omega$"
wire 0,3 -> 3,3 -> 6,3
L1 3,3 -> 3,0 "$0.5\,\mathrm{H}$" i="$0\,\mathrm{A}$"
C1 6,3 -> 6,0 "$2\,\mu\mathrm{F}$" v="$20\,\mathrm{V}$" flip
wire 6,0 -> 0,0
ground 0,0
#= text 3,3.7 "$\alpha = \omega_0 = 1000$ (Crit)" color=purple
#+ $v(0^-) = 20\,\mathrm{V},\; i_L(0^-) = 0$
#+ $\omega_0 = 1000,\; \alpha = 1000$ (Crit)
#+ $x = v,\; x_f = 0$
--
- **1. Before:** Given $v(0^-) = 20\,\mathrm{V}$, $i_L(0^-) = 0$.
- **2. Shape:** $\omega_0 = \frac{1}{\sqrt{0.5\cdot 2\mu}} = 1000$, $\;\alpha = \frac{1}{2(250)(2\mu)} = 1000 = \omega_0$ → **Critically damped**.
- **3. Choose $x, x_f$:** Parallel, no source $\Rightarrow x = v$, $x_f = 0$.

== 4. Start, 5. Solution & 6. Constants
R1 0,3 -> 0,0 "$250\,\Omega$"
wire 0,3 -> 3,3 -> 6,3
gap 3,3 -> 3,0
V1 6,3 -> 6,0 "$20\,\mathrm{V}$" flip
wire 6,0 -> 0,0
ground 0,0
#= path 6,3 -> 0,3 -> 0,0 "$80\,\mathrm{mA}$" color=green
#= text 3,3.7 "KCL: $-i_C - v/R - i_L = 0$" color=pink
#+ $i_C(0^+) = -80\,\mathrm{mA},\; v'(0^+) = -40\,000\,\mathrm{V/s}$
#+ $D_2 = 20,\; D_1 = -20\,000$
#+ $v(t) = (20 - 20\,000t)e^{-1000t}\,\mathrm{V}$
--
- **4. Start:** $v(0^+) = 20\,\mathrm{V}$. KCL at top node ($= 0$): $-i_C - \frac{20}{250} - 0 = 0 \implies i_C(0^+) = -80\,\mathrm{mA} \implies v'(0^+) = \frac{-80\mathrm{m}}{2\mu} = -40\,000\,\mathrm{V/s}$.
- **5–6. Sol & Const:** $v(t) = (D_1 t + D_2)e^{-1000t}$ with $D_2 = 20$ and $D_1 = -40\,000 + 1000(20) = -20\,000$.
$$v(t) = (20 - 20\,000t)e^{-1000t}\,\mathrm{V}$$
```
''',
        r'$v(t) = (20 - 20\,000t)e^{-1000t}\,\mathrm{V}$',
        part='Part 3',
        star=False,
    )

    PRAC(
        'Mock Q5 · AC series circuit & phasor diagram (20 min)',
        'Mock Final — AC & 9.12',
        r'''$v_s = 100\cos(1000t)\,\mathrm{V}$ drives $R = 30\,\Omega$ and $L = 40\,\mathrm{mH}$ in series. Find $i(t)$, $\mathbf{V}_R$, $\mathbf{V}_L$, and describe the tip-to-tail phasor diagram verifying $\mathbf{V}_R + \mathbf{V}_L = \mathbf{V}_s$.''',
        r'''
**Method:** AC analysis, then a phasor diagram.

**Working.**
1. **Impedance:** $Z = 30 + j40 = 50\angle 53.13^\circ\,\Omega$.
2. **Current:** $\mathbf{I} = \frac{100\angle 0^\circ}{50\angle 53.13^\circ} = 2\angle -53.13^\circ\,\mathrm{A} \implies i(t) = 2\cos(1000t - 53.13^\circ)\,\mathrm{A}$.
3. **Phasor diagram:** $\mathbf{V}_R = 60\angle -53.13^\circ\,\mathrm{V}$ (in phase with $\mathbf{I}$) and $\mathbf{V}_L = 80\angle +36.87^\circ\,\mathrm{V}$ ($+90^\circ$ ahead of $\mathbf{I}$). Placed tip-to-tail they form a $60$–$80$–$100$ right triangle closing at $\mathbf{V}_s = 100\angle 0^\circ\,\mathrm{V}$.

**Takeaway:** In any series RL circuit, $\mathbf{V}_R$ and $\mathbf{V}_L$ are perpendicular and form a right triangle with hypotenuse $\mathbf{V}_s$.
''',
        r'$i = 2\cos(1000t-53.13^\circ)\,\mathrm{A}$, $\mathbf{V}_R = 60\angle -53.13^\circ\,\mathrm{V}$, $\mathbf{V}_L = 80\angle 36.87^\circ\,\mathrm{V}$',
        part='Part 3',
        star=False,
    )

    PRAC(
        'Mock Q6 · AC power, pf correction & max power (20 min)',
        'Mock Final — AC Power',
        r'''**(a)** A $200\,\mathrm{V}$ rms ($60\,\mathrm{Hz}$) bus supplies Load 1 ($12\,\mathrm{kW}$ at pf $0.8$ lagging) and Load 2 ($8\,\mathrm{kW}$ at pf $1.0$). Find total $S$, total $|I|$, and the parallel capacitor $C$ for unity pf.
**(b)** A network has $\mathbf{V}_{Th} = 120\angle 0^\circ\,\mathrm{V}$ rms and $Z_{Th} = 6 + j8\,\Omega$. Find $Z_L$ for maximum average power and $P_{\max}$.''',
        r'''
**Method:** add up the loads' $S$, pf correction, then AC max power (watch for rms).

**Working.**
- **(a)** $S_1 = 12 + j9\,\mathrm{kVA}$, $S_2 = 8 + j0\,\mathrm{kVA} \implies S = 20 + j9\,\mathrm{kVA}$, $|S| = 21.93\,\mathrm{kVA}$, $|I| = \frac{21\,932}{200} = 109.7\,\mathrm{A}$.
  $C = \frac{9000}{2\pi(60)(200)^2} = 596.8\,\mu\mathrm{F}$.
- **(b)** $Z_L = Z_{Th}^* = 6 - j8\,\Omega$; $P_{\max} = \frac{120^2}{4(6)} = 600\,\mathrm{W}$.

**Takeaway:** Check whether $\mathbf{V}_{Th}$ is rms ($4R_{Th}$) or peak ($8R_{Th}$).
''',
        r'(a) $20+j9\,\mathrm{kVA}$, $109.7\,\mathrm{A}$, $596.8\,\mu\mathrm{F}$; (b) $Z_L=6-j8\,\Omega$, $P_{\max}=600\,\mathrm{W}$',
        part='Part 3',
        star=False,
    )

    # ---- 3.3 ★ CHECKLIST -----------------------------------------------------
    H3('3.4 · Course-problem checklist')
    P('Every lecture, tutorial, midterm and textbook problem in this guide:')
    T(['Problem', 'Source', 'Study Part'], [[a, b, c] for a, b, c in star_list])
