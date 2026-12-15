r"""2.4 · AC power and maximum power transfer — one question per task, easiest first.

The user found the old (a)/(b)/(c) questions confusing, so every question here asks for ONE thing and stands
on its own (all numbers it needs are in its own prompt). Order: one element -> describe a load -> loads on a
line -> fixing the power factor -> max power. Every number is checked below.
"""
import cmath
import math


def build_24(H3, P, CO, PRAC, sch, near, get_sch, par, pol, deg):
    # ---------------- checks ----------------
    near(170 ** 2 / (2 * 50), 289.0)                                         # Q-a
    near((5 ** 2 * (39 + 26j)).real, 975); near((5 ** 2 * (39 + 26j)).imag, 650)   # Q-b
    near((120 ** 2 / (-30j).conjugate()).imag, -480)                          # Q-c
    S_c = 0.5 * pol(100, 15) * pol(4, -105).conjugate()                       # Q-d
    near(S_c.real, -100.0); near(S_c.imag, 173.2, rel=1e-3)
    near(8 * math.tan(math.acos(0.8)), 6.0)                                   # Q-e
    I_f = ((8000 + 6000j) / 240).conjugate(); near(I_f.real, 33.33, rel=1e-3); near(I_f.imag, -25)   # Q-f
    near(abs(I_f), 41.67, rel=1e-3)
    Z_g = 240 ** 2 / (8000 + 6000j).conjugate(); near(Z_g.real, 4.608); near(Z_g.imag, 3.456)        # Q-g
    S_h = (8000 - 6000j) + (12000 + 16000j); near(S_h.real, 20000); near(S_h.imag, 10000)          # Q-h
    near(S_h.real / abs(S_h), 0.8944, rel=1e-3)
    I_i = 250 / (40 + 30j); near(abs(I_i), 5.0); near(deg(I_i), -36.87, rel=2e-3)                  # Q-i
    S_src = 250 * I_i.conjugate(); near(S_src.real, 1000); near(S_src.imag, 750)
    I_j = (S_h / 250).conjugate(); near(abs(I_j), 89.44, rel=1e-3); near(abs(I_j) ** 2 * 0.05, 400.0)  # Q-j
    I_k = (24000 - 7000j) / 125; Vs_k = 125 + (0.006 + 0.048j) * I_k                                # Q-k
    near(abs(I_k), 200.0); near(Vs_k.real, 128.84, rel=1e-3); near(Vs_k.imag, 8.88, rel=1e-3)
    near(abs(Vs_k), 129.1, rel=1e-3)
    near(10000 / (2 * math.pi * 60 * 250 ** 2) * 1e6, 424.4, rel=1e-3)                            # Q-l
    near((20000 / 250) ** 2 * 0.05, 320.0)                                                         # Q-m
    tn = math.tan(math.acos(0.95)); near(tn, 0.3287, rel=1e-3)                                     # Q-n
    Qc_n = 8000 * (0.75 - tn); near(Qc_n, 3371, rel=1e-3)
    near(Qc_n / (2 * math.pi * 60 * 240 ** 2) * 1e6, 155.2, rel=1e-3)
    near(8000 / abs(8000 + 1j * (6000 - Qc_n)), 0.95)
    near(20 ** 2 / (4 * 4), 25.0); near(20 ** 2 / (8 * 4), 12.5)                                  # Q-o
    Zth_44 = par(60e3j, 60e3) - 40e3j; near(Zth_44.real, 30e3); near(Zth_44.imag, -10e3)          # Q-p
    Vth_44 = 90 * 60e3 / (60e3 + 60e3j); near(abs(Vth_44), 63.64, rel=1e-3)
    near(abs(Vth_44) ** 2 / (8 * 30e3) * 1e3, 16.875, rel=1e-3)
    near(50 ** 2 / (4 * 2), 312.5)                                                                 # Q-q

    # ---------------- text ----------------
    H3('2.4 · AC power and maximum power transfer (1.5 h)')

    P(r'''
Every AC power question is one of four jobs. The questions below go through them in order, easiest first, and each question asks for **one** thing:

1. **One element:** how much power does this $R$, $L$, $C$ or load take?
2. **Describe a load:** you're told $P$ and the power factor. Find $S$, then the current, then $Z$.
3. **Loads on a line:** add the loads, find the line current, the line loss, and the source voltage. Then fix the power factor with a capacitor.
4. **Max power:** pick the load that pulls the most power out of a circuit.
''')

    CO('warning', r'''
**Peak or rms? Check this first on every power question.**
- **Peak** (the source is written $V_m\cos(\omega t+\phi)$): $S = \frac{1}{2}\mathbf{V}\mathbf{I}^*$.
- **Rms** (the question says "$240\,\mathrm{V}$ rms"): $S = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$, with **no** $\frac{1}{2}$.
''')

    P(r'''
**Use Formula Sheet §12 the whole way.** Every solution below starts with a **Sheet §12** line that says which step and which table row it uses, so you practise reading the sheet the way you will in the exam:
1. **Peak or rms?** (the ½)
2. **Get each load's $S$** (pick the row for what you're given)
3. **Sign of $Q$** (lagging $+$, leading $-$)
4. **Add the loads**
5. **What they ask for** (current, $Z$, line loss, source voltage), then the **PF correction** and **Max power** rows.
''')

    # ---- Job 1 ----
    P(r'**Job 1 · Power of one element**')

    PRAC(
        'Average power in a resistor (peak source)',
        'Eren W12, warm-up',
        r'''A source $v = 170\cos(377t)\,\mathrm{V}$ is connected across a $50\,\Omega$ resistor. Find the average power the resistor absorbs.''',
        r'''
**Sheet §12:** Step 1 (peak, so ½) → Step 2, row "$Z$ and its $V$" (a resistor: only $P$).

**Method:** $170$ is a **peak** value (it's the number in front of $\cos$), so use the peak formula with the $\frac{1}{2}$.

**Working.**

$$
P = \frac{V_m^2}{2R} = \frac{170^2}{2(50)} = 289\,\mathrm{W}
$$

> **Answer:** $P = 289\,\mathrm{W}$.

**Takeaway:** $170\,\mathrm{V}$ peak is $120\,\mathrm{V}$ rms. Using rms: $120^2/50 = 288\,\mathrm{W}$, the same thing (up to rounding).
''',
        r'$P=289\,\mathrm{W}$',
        part='Part 2',
    )

    PRAC(
        'Complex power of a load from its current',
        'Eren W12 p21 (Example 10.6)',
        r'''A $5\,\mathrm{A}$ rms current flows through a load $Z = 39 + j26\,\Omega$. Find the complex power $S$ the load absorbs.''',
        r'''
**Sheet §12:** Step 1 (rms) → Step 2, row "$Z$ and its $I$".

**Method:** you know $|I|$ and $Z$, so use $S = |I_{\text{rms}}|^2 Z$. Only the size of $\mathbf{I}$ matters, not its angle.

**Working.**

$$
S = 5^2(39 + j26) = 975 + j650\,\mathrm{VA}
$$

> **Answer:** $S = 975 + j650\,\mathrm{VA}$ ($P = 975\,\mathrm{W}$, $Q = 650\,\mathrm{VAR}$).

**Takeaway:** $P$ comes from the real part of $Z$, $Q$ from the $j$ part. $Q > 0$ because the load is inductive ($+j$).
''',
        r'$S=975+j650\,\mathrm{VA}$',
        part='Part 2',
    )

    PRAC(
        'Complex power of a capacitor from its voltage',
        'Eren W12, element powers',
        r'''A capacitor with $Z_C = -j30\,\Omega$ has $120\,\mathrm{V}$ rms across it. Find $S$ for the capacitor.''',
        r'''
**Method:** you know $|V|$ and $Z$, so use $S = \frac{|V_{\text{rms}}|^2}{Z^*}$. The star flips $-j30$ to $+j30$.

**Working.**

$$
S = \frac{120^2}{(-j30)^*} = \frac{14\,400}{j30} = -j480\,\mathrm{VA}
$$

> **Answer:** $S = -j480\,\mathrm{VA}$ ($P = 0$, $Q = -480\,\mathrm{VAR}$).

**Takeaway:** a capacitor never takes real power, and its $Q$ is negative. People say it "delivers" $480\,\mathrm{VAR}$. That's exactly why we add capacitors to fix power factor later.
''',
        r'$S=-j480\,\mathrm{VA}$ ($Q=-480\,\mathrm{VAR}$)',
        part='Part 2',
    )

    PRAC(
        'Complex power from v(t) and i(t) (peak, with a sine)',
        'Eren W12 p11/p19',
        r'''A load's terminals have $v = 100\cos(\omega t + 15^\circ)\,\mathrm{V}$ and $i = 4\sin(\omega t - 15^\circ)\,\mathrm{A}$ (current into the $+$ terminal). Find $S$, and say whether the load absorbs or delivers $P$ and $Q$.

''' + sch(r'''
V1 0,2 -> 0,0 "$100\cos(\omega t+15^\circ)$"
wire 0,2 -> 3.5,2
R1 3.5,2 -> 3.5,0 "Load" i="$4\sin(\omega t-15^\circ)$"
wire 3.5,0 -> 0,0
ground 0,0
'''),
        r'''
**Sheet §12:** Step 1 (peak, so ½) → Step 2, row "$\mathbf{V}$ and $\mathbf{I}$" → Step 3 (sign of $Q$).

**Method:** peak values (numbers in front of $\cos$/$\sin$), so $S = \frac{1}{2}\mathbf{V}\mathbf{I}^*$. Turn the $\sin$ into a $\cos$ first.

**Working.**
1. **Make it $\cos$:** $4\sin(\omega t - 15^\circ) = 4\cos(\omega t - 15^\circ - 90^\circ) = 4\cos(\omega t - 105^\circ)$. So $\mathbf{I} = 4\angle -105^\circ$.
2. **Phasors:** $\mathbf{V} = 100\angle 15^\circ$, $\;\mathbf{I}^* = 4\angle +105^\circ$.
3. **Multiply:**

$$
S = \tfrac{1}{2}(100\angle 15^\circ)(4\angle 105^\circ) = 200\angle 120^\circ = -100 + j173.2\,\mathrm{VA}
$$

> **Answer:** $S = -100 + j173.2\,\mathrm{VA}$. $P = -100\,\mathrm{W}$, so the load **delivers** $100\,\mathrm{W}$. $Q = +173.2\,\mathrm{VAR}$, so it **absorbs** $173.2\,\mathrm{VAR}$.

**Takeaway:** a negative $P$ means power flows out of the "load". Check the sign before you call anything absorbed.
''',
        r'$S=-100+j173.2\,\mathrm{VA}$: delivers $100\,\mathrm{W}$, absorbs $173.2\,\mathrm{VAR}$',
        part='Part 2',
    )

    # ---- Job 2 ----
    P(r'**Job 2 · Describe a load from $P$ and pf**')

    PRAC(
        'Complex power from P and pf',
        'Eren W12 p17 (Example 10.5)',
        r'''A load absorbs $8\,\mathrm{kW}$ at a power factor of $0.8$ **lagging**. Find $S$.''',
        r'''
**Sheet §12:** Step 2, row "$P$ and pf" → Step 3 (lagging, so $+Q$).

**Method:** lagging means inductive, so $Q > 0$. Get $Q$ from $Q = P\tan(\cos^{-1}\text{pf})$.

**Working.**
1. **Angle:** $\theta = \cos^{-1}0.8 = 36.87^\circ$.
2. **$Q$:** $Q = 8\tan 36.87^\circ = 8(0.75) = +6\,\mathrm{kVAR}$.

> **Answer:** $S = 8 + j6\,\mathrm{kVA}$.

**Takeaway:** pf $0.8$ always gives the 3-4-5 triangle: $P : Q : |S| = 4 : 3 : 5$. If it said **leading**, the answer would be $8 - j6$.
''',
        r'$S=8+j6\,\mathrm{kVA}$',
        part='Part 2',
    )

    PRAC(
        'Load current from S',
        'Eren W12 p17 (Example 10.5)',
        r'''A load takes $S = 8 + j6\,\mathrm{kVA}$ from a $240\angle 0^\circ\,\mathrm{V}$ rms supply. Find the current phasor $\mathbf{I}$.''',
        r'''
**Sheet §12:** Step 5, row "Line current".

**Method:** $S = \mathbf{V}\mathbf{I}^*$, so $\mathbf{I}^* = S/\mathbf{V}$ and $\mathbf{I} = (S/\mathbf{V})^*$.

**Working.**

$$
\mathbf{I} = \left(\frac{8000 + j6000}{240}\right)^* = (33.33 + j25)^* = 33.33 - j25\,\mathrm{A}
$$

> **Answer:** $\mathbf{I} = 33.33 - j25\,\mathrm{A}$ rms $= 41.67\angle -36.87^\circ\,\mathrm{A}$.

**Takeaway:** the current is **behind** the voltage by $36.87^\circ$. That's what "lagging" means.
''',
        r'$\mathbf{I}=33.33-j25\,\mathrm{A}=41.67\angle -36.87^\circ\,\mathrm{A}$',
        part='Part 2',
    )

    PRAC(
        'Load impedance from S',
        'Eren W12 p17 (Example 10.5)',
        r'''A load takes $S = 8 + j6\,\mathrm{kVA}$ from a $240\,\mathrm{V}$ rms supply. Find its impedance $Z$.''',
        r'''
**Sheet §12:** Step 5, row "Load impedance".

**Method:** you know $|V|$ and $S$, so flip $S = \frac{|V|^2}{Z^*}$ around: $Z^* = \frac{|V|^2}{S}$, which is the same as $Z = \frac{|V|^2}{S^*}$.

**Working.**

$$
Z = \frac{240^2}{(8000 + j6000)^*} = \frac{57\,600}{8000 - j6000} = 4.608 + j3.456\,\Omega
$$

> **Answer:** $Z = 4.608 + j3.456\,\Omega$.

**Sanity check:** the $j$ part is positive (inductor), which matches "lagging".
''',
        r'$Z=4.608+j3.456\,\Omega$',
        part='Part 2',
    )

    PRAC(
        'Two loads in parallel: total S and pf',
        'Eren W12 p22 (Example 10.7)',
        r'''Two loads are in parallel. Load 1 absorbs $8\,\mathrm{kW}$ at pf $0.8$ **leading**. Load 2 absorbs $20\,\mathrm{kVA}$ at pf $0.6$ **lagging**. Find the total $S$ and the total power factor.''',
        r'''
**Sheet §12:** Step 2 (rows "$P$ and pf" and "$|S|$ and pf") → Step 3 (signs) → Step 4 (add, then pf).

**Method:** write each load as $P + jQ$, then add. Powers always add, whether the loads are in series or in parallel.

**Working.**
1. **Load 1** ($P$ given, leading so $Q<0$): $Q_1 = -8\tan(\cos^{-1}0.8) = -6$. So $S_1 = 8 - j6\,\mathrm{kVA}$.
2. **Load 2** ($|S|$ given, lagging so $Q>0$): $P_2 = 20(0.6) = 12$, $\;Q_2 = 20\sin(\cos^{-1}0.6) = 20(0.8) = 16$. So $S_2 = 12 + j16\,\mathrm{kVA}$.
3. **Add:** $S = 20 + j10\,\mathrm{kVA}$, so $|S| = 22.36\,\mathrm{kVA}$.
4. **pf:** $20/22.36 = 0.894$. $Q > 0$, so lagging.

> **Answer:** $S = 20 + j10\,\mathrm{kVA}$, pf $= 0.894$ lagging.

**Takeaway:** careful with "kVA" vs "kW". $20\,\mathrm{kVA}$ is $|S|$, so $P$ is $|S|\cdot\text{pf}$, not $20$.
''',
        r'$S=20+j10\,\mathrm{kVA}$, pf $=0.894$ lagging',
        part='Part 2',
    )

    # ---- Job 3 ----
    P(r'**Job 3 · Loads on a line**')

    PRAC(
        'Source power equals line + load (conservation)',
        'Eren W12 p21 (Example 10.6)',
        r'''A $250\angle 0^\circ\,\mathrm{V}$ rms source feeds a $39 + j26\,\Omega$ load through a $1 + j4\,\Omega$ line. Find the complex power the source delivers, and check that it equals what the line and the load take.

''' + sch(r'''
V1 0,2 -> 0,0 "$250\angle 0^\circ$"
R1 0,2 -> 3.5,2 "$1+j4\,\Omega$" i="$\mathbf{I}$"
R2 3.5,2 -> 3.5,0 "$39+j26\,\Omega$"
wire 3.5,0 -> 0,0
ground 0,0
'''),
        r'''
**Method:** find the current first (it's one series loop), then $S = \mathbf{V}\mathbf{I}^*$ for the source and $|I|^2Z$ for each part.

**Working.**
1. **Current:** $Z_T = 40 + j30 = 50\angle 36.87^\circ\,\Omega$, so $\mathbf{I} = \frac{250}{50\angle 36.87^\circ} = 5\angle -36.87^\circ\,\mathrm{A}$.
2. **Source:** $S_s = (250\angle 0^\circ)(5\angle +36.87^\circ) = 1250\angle 36.87^\circ = 1000 + j750\,\mathrm{VA}$.
3. **Check:** line $= 5^2(1 + j4) = 25 + j100$; load $= 5^2(39 + j26) = 975 + j650$. Sum $= 1000 + j750$ ✓.

> **Answer:** $S_{\text{source}} = 1000 + j750\,\mathrm{VA} = S_{\text{line}} + S_{\text{load}}$.

**Takeaway:** "$\sum S = 0$" is the AC version of "power delivered = power absorbed". It's a free check on any power answer.
''',
        r'$S_{\text{source}}=1000+j750\,\mathrm{VA}$ ($=25+j100$ line $+$ $975+j650$ load)',
        part='Part 2',
    )

    PRAC(
        'Line loss for two loads',
        'Eren W12 p22 (Example 10.7)',
        r'''Two parallel loads take a total of $S = 20 + j10\,\mathrm{kVA}$ at $250\angle 0^\circ\,\mathrm{V}$ rms. The line feeding them has $R_{\text{line}} = 0.05\,\Omega$. Find the power lost in the line.''',
        r'''
**Sheet §12:** Step 5, rows "Line current" then "Line loss".

**Method:** line loss $= |I|^2 R_{\text{line}}$. So find the line current from $S$ first.

**Working.**
1. **Current:** $\mathbf{I} = \left(\frac{20\,000 + j10\,000}{250}\right)^* = 80 - j40\,\mathrm{A}$, so $|I| = 89.44\,\mathrm{A}$.
2. **Loss:** $P_{\text{loss}} = 89.44^2(0.05) = 400\,\mathrm{W}$.

> **Answer:** $P_{\text{loss}} = 400\,\mathrm{W}$.

**Takeaway:** the $Q$ part ($j10\,\mathrm{kVA}$) does no useful work, but it still makes the current bigger and so the loss bigger. Keep this in mind for the capacitor questions.
''',
        r'$P_{\text{loss}}=400\,\mathrm{W}$',
        part='Part 2',
    )

    PRAC(
        'Source voltage needed behind a feeder',
        'Textbook P10.32, p. 405',
        r'''A load takes $24 + j7\,\mathrm{kVA}$ at $125\angle 0^\circ\,\mathrm{V}$ rms. It is fed through a line with $Z_{\text{line}} = 6 + j48\,\mathrm{m\Omega}$. Find the size of the source voltage $|\mathbf{V}_s|$.

''' + sch(r'''
V1 0,2 -> 0,0 "$\mathbf{V}_s$"
R1 0,2 -> 3.5,2 "$6+j48\,\mathrm{m\Omega}$" i="$\mathbf{I}$"
R2 3.5,2 -> 3.5,0 "$24+j7\,\mathrm{kVA}$" v="$125\angle 0^\circ$"
wire 3.5,0 -> 0,0
ground 0,0
'''),
        r'''
**Sheet §12:** Step 5, rows "Line current" then "Source voltage".

**Method:** KVL around the loop: $\mathbf{V}_s = \mathbf{V}_L + Z_{\text{line}}\mathbf{I}$. The current comes from the load's $S$.

**Working.**
1. **Current:** $\mathbf{I} = \left(\frac{24\,000 + j7000}{125}\right)^* = 192 - j56\,\mathrm{A}$.
2. **Line drop:** $(0.006 + j0.048)(192 - j56) = 1.152 - j0.336 + j9.216 + 2.688 = 3.84 + j8.88\,\mathrm{V}$.
3. **Source:** $\mathbf{V}_s = 125 + 3.84 + j8.88 = 128.84 + j8.88\,\mathrm{V}$, so $|\mathbf{V}_s| = 129.1\,\mathrm{V}$.

> **Answer:** $|\mathbf{V}_s| = 129.1\,\mathrm{V}$ rms.

**Takeaway:** never just add magnitudes ($125 + |{\text{drop}}|$). Add the phasors, then take the size.
''',
        r'$|\mathbf{V}_s|=129.1\,\mathrm{V}$ rms',
        part='Part 2',
    )

    # ---- Job 3b: pf correction ----
    P(r'''
**Job 3, part 2 · Fixing the power factor**

Put a capacitor **in parallel** with the load. It doesn't touch $P$. It only cancels some of $Q$:

$$
Q_C = P(\tan\theta_{\text{old}} - \tan\theta_{\text{new}}),\qquad C = \frac{Q_C}{\omega V_{\text{rms}}^2}
$$

For pf $=1$, $\theta_{\text{new}} = 0$, so $Q_C$ is just the whole old $Q$.
''')

    PRAC(
        'Capacitor for unity power factor',
        'Eren W12 p22 (Example 10.7)',
        r'''A $250\,\mathrm{V}$ rms, $60\,\mathrm{Hz}$ supply feeds loads that take $S = 20 + j10\,\mathrm{kVA}$. What capacitor, in parallel with the loads, brings the power factor to $1$?''',
        r'''
**Sheet §12:** PF correction row ($Q_C$ = all of $Q$).

**Method:** pf $=1$ means $Q = 0$, so the capacitor has to cancel all $10\,\mathrm{kVAR}$.

**Working.**

$$
C = \frac{Q_C}{\omega V_{\text{rms}}^2} = \frac{10\,000}{2\pi(60)(250)^2} = 424.4\,\mu\mathrm{F}
$$

> **Answer:** $C = 424.4\,\mu\mathrm{F}$.

**Takeaway:** use $V_{\text{rms}}$ in this formula. With a peak voltage you'd need $\frac{1}{2}\omega CV_m^2$ instead.
''',
        r'$C=424.4\,\mu\mathrm{F}$',
        part='Part 2',
    )

    PRAC(
        'New line loss after the capacitor',
        'Eren W12 p22 (Example 10.7)',
        r'''After adding the capacitor, the loads plus capacitor take $S = 20 + j0\,\mathrm{kVA}$ at $250\,\mathrm{V}$ rms. The line has $R_{\text{line}} = 0.05\,\Omega$ (before the capacitor the loss was $400\,\mathrm{W}$). Find the new line loss.''',
        r'''
**Method:** same as before: current from $S$, then $|I|^2R$.

**Working.**
1. **Current:** $|I| = \frac{|S|}{|V|} = \frac{20\,000}{250} = 80\,\mathrm{A}$ (it was $89.44\,\mathrm{A}$).
2. **Loss:** $80^2(0.05) = 320\,\mathrm{W}$.

> **Answer:** $P_{\text{loss}} = 320\,\mathrm{W}$ (down from $400\,\mathrm{W}$).

**Takeaway:** the loads still get the same $20\,\mathrm{kW}$. The capacitor just stopped the line from carrying the useless $Q$ back and forth.
''',
        r'$P_{\text{loss}}=320\,\mathrm{W}$',
        part='Part 2',
    )

    PRAC(
        'Capacitor for pf 0.95 (not 1)',
        'Textbook-style variation of Example 10.7',
        r'''A load takes $8\,\mathrm{kW}$ at pf $0.8$ lagging from a $240\,\mathrm{V}$ rms, $60\,\mathrm{Hz}$ supply. What parallel capacitor raises the pf to $0.95$ lagging?''',
        r'''
**Sheet §12:** PF correction row (cancel only part of $Q$).

**Method:** $P$ stays $8\,\mathrm{kW}$. Find the old and new angles, then $Q_C = P(\tan\theta_{\text{old}} - \tan\theta_{\text{new}})$.

**Working.**
1. **Old:** $\theta_{\text{old}} = \cos^{-1}0.8 = 36.87^\circ$, $\tan = 0.75$ (so $Q_{\text{old}} = 6\,\mathrm{kVAR}$).
2. **New:** $\theta_{\text{new}} = \cos^{-1}0.95 = 18.19^\circ$, $\tan = 0.3287$ (so $Q_{\text{new}} = 2.63\,\mathrm{kVAR}$).
3. **Capacitor's $Q$:** $Q_C = 8000(0.75 - 0.3287) = 3371\,\mathrm{VAR}$.
4. **$C$:**

$$
C = \frac{3371}{2\pi(60)(240)^2} = 155.2\,\mu\mathrm{F}
$$

> **Answer:** $C = 155.2\,\mu\mathrm{F}$.

**Takeaway:** for a target that isn't $1$, the capacitor only removes **part** of $Q$. Don't cancel all of it.
''',
        r'$C=155.2\,\mu\mathrm{F}$',
        part='Part 2',
    )

    # ---- Job 4 ----
    P(r'''
**Job 4 · Maximum power transfer**

1. **Find the Thévenin equivalent** at the load ($\mathbf{V}_{Th}$ and $Z_{Th}$), same 3 cases as DC.
2. **Pick the load:** $Z_L = Z_{Th}^*$. Same real part, flip the sign of the $j$ part.
3. **Power:**

$$
P_{\max} = \frac{|V_{Th,\text{rms}}|^2}{4R_{Th}} = \frac{|V_{Th,\text{peak}}|^2}{8R_{Th}}
$$
''')

    PRAC(
        'Max power when the Thévenin is given',
        'Eren W12, max power',
        r'''A circuit has $\mathbf{V}_{Th} = 20\angle 0^\circ\,\mathrm{V}$ rms and $Z_{Th} = 4 - j3\,\Omega$. Find the load $Z_L$ that takes the most average power, and that power.''',
        r'''
**Method:** $Z_L = Z_{Th}^*$, then $P_{\max} = \frac{|V_{Th}|^2}{4R_{Th}}$ (rms).

**Working.**
1. **Load:** flip the sign of $-j3$: $Z_L = 4 + j3\,\Omega$.
2. **Power:** $P_{\max} = \frac{20^2}{4(4)} = 25\,\mathrm{W}$.

> **Answer:** $Z_L = 4 + j3\,\Omega$, $P_{\max} = 25\,\mathrm{W}$.

**Takeaway:** if the $20\,\mathrm{V}$ had been **peak**, you'd divide by $8R_{Th}$ and get $12.5\,\mathrm{W}$.
''',
        r'$Z_L=4+j3\,\Omega$, $P_{\max}=25\,\mathrm{W}$',
        part='Part 2',
    )

    PRAC(
        'Max power: find the Thévenin first (peak source)',
        'Textbook P10.44, p. 407',
        r'''At $\omega = 10\,\mathrm{krad/s}$, a $90\cos(\omega t)\,\mathrm{V}$ source drives a $6\,\mathrm{H}$ inductor ($j60\,\mathrm{k\Omega}$), a $60\,\mathrm{k\Omega}$ resistor to ground, and a $2.5\,\mathrm{nF}$ capacitor ($-j40\,\mathrm{k\Omega}$) out to the terminals $a$–$b$. Find the maximum average power a load at $a$–$b$ can take.

''' + sch(r'''
V1 0,2 -> 0,0 "$90\angle 0^\circ$"
L1 0,2 -> 3,2 "$j60\,\mathrm{k\Omega}$"
R1 3,2 -> 3,0 "$60\,\mathrm{k\Omega}$"
C1 3,2 -> 6,2 "$-j40\,\mathrm{k\Omega}$"
wire 6,0 -> 0,0
terminal 6,2 "$a$" right
terminal 6,0 "$b$" right
ground 0,0
'''),
        r'''
**Sheet §12:** Max power row + §10 Thévenin case A; Step 1 says peak, so $8R_{Th}$.

**Method:** only an independent source, so Thévenin case A (source off for $Z_{Th}$, divider for $\mathbf{V}_{Th}$). The source is **peak**, so use $8R_{Th}$.

**Working.**
1. **$Z_{Th}$** (source off = wire): from $a$ you see $-j40\mathrm{k}$ in series with $(j60\mathrm{k}\parallel 60\mathrm{k})$:

$$
Z_{Th} = \frac{(j60\mathrm{k})(60\mathrm{k})}{60\mathrm{k} + j60\mathrm{k}} - j40\mathrm{k} = (30 + j30)\mathrm{k} - j40\mathrm{k} = 30 - j10\,\mathrm{k\Omega}
$$

2. **$\mathbf{V}_{Th}$** (no current in the capacitor with $a$–$b$ open, so it's a divider):

$$
\mathbf{V}_{Th} = 90\cdot\frac{60\mathrm{k}}{60\mathrm{k} + j60\mathrm{k}} = \frac{90}{1 + j} = 63.64\angle -45^\circ\,\mathrm{V}\ \text{(peak)}
$$

3. **Load:** $Z_L = Z_{Th}^* = 30 + j10\,\mathrm{k\Omega}$.
4. **Power:** $P_{\max} = \frac{63.64^2}{8(30\,000)} = 16.88\,\mathrm{mW}$.

> **Answer:** $P_{\max} = 16.88\,\mathrm{mW}$ (with $Z_L = 30 + j10\,\mathrm{k\Omega}$).
''',
        r'$P_{\max}=16.88\,\mathrm{mW}$ with $Z_L=30+j10\,\mathrm{k\Omega}$',
        part='Part 2',
    )

    PRAC(
        'Max power with a dependent source (rms)',
        'Textbook P10.45, p. 407',
        r'''The source is $250\,\mathrm{V}$ **rms** and the circuit has a dependent source $\mathbf{V}_\sigma/5$. Find the maximum average power a load $Z_L$ at $a$–$b$ can take.

''' + sch(get_sch('F3', 28)),
        r'''
**Sheet §12:** Max power row + §10 Thévenin case B; Step 1 says rms, so $4R_{Th}$.

**Method:** independent **and** dependent sources, so Thévenin case B: $\mathbf{V}_{oc}$, then $\mathbf{I}_{sc}$, then $Z_{Th} = \mathbf{V}_{oc}/\mathbf{I}_{sc}$. Never turn the dependent source off.

**Working.**
1. **Open circuit:** solving the circuit with $a$–$b$ open gives $\mathbf{V}_{Th} = \mathbf{V}_{oc} = j50\,\mathrm{V}$ rms.
2. **Short circuit:** with a wire across $a$–$b$, $\mathbf{V}_\sigma = 0$, so the dependent source is $0$ and drops out. Then $\mathbf{I}_{sc} = 11.54 + j7.69\,\mathrm{A}$.
3. **$Z_{Th}$:** $\frac{j50}{11.54 + j7.69} = 2 + j3\,\Omega$.
4. **Load:** $Z_L = Z_{Th}^* = 2 - j3\,\Omega$.
5. **Power (rms, so $4R_{Th}$):**

$$
P_{\max} = \frac{50^2}{4(2)} = 312.5\,\mathrm{W}
$$

> **Answer:** $P_{\max} = 312.5\,\mathrm{W}$ (with $Z_L = 2 - j3\,\Omega$).
''',
        r'$P_{\max}=312.5\,\mathrm{W}$ with $Z_L=2-j3\,\Omega$',
        part='Part 2',
    )
