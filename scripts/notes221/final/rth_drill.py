r"""Part 3 · "Finding R_Th seen by the L or C" drill (the user's weak spot: looking from the element's side).

Eight problems, easiest first. Each solution redraws what the element "sees" with its two terminals a and b.
Course problems first (Midterm 2 Fall 2026, sheet examples), then a few variations for the edge cases.
"""


def build_rth(H3, P, CO, PRAC, sch, near, par):
    # ---------------- checks ----------------
    near(par(500, 2000), 400.0); near(400 * 8e-6, 3.2e-3)                       # R-1 (MT2 Q2)
    near(par(4, 12) + 2, 5.0); near(5 * 20e-6, 100e-6)                           # R-2
    near(par(30, 12 + 8) + 6, 18.0); near(0.036 / 18, 2e-3)                      # R-3 (MT2 Q1)
    near(par(4, 12) + par(3, 6), 5.0); near(0.01 / 5, 2e-3)                      # R-4
    near(1 / (2 * 125 * 40e-6), 100.0)                                           # R-5 (MT2 Q3)
    near(par(120, 120), 60.0); near(60 / (2 * 0.05), 600.0)                      # R-6
    ix = 1 / (1 - 0.5); near(ix, 2.0); near(6 * ix + 1 * 2, 14.0); near(14 * 10e-6, 140e-6)   # R-7
    z = 10 * (-10j) / (10 - 10j) + 5j; near(z.real, 5.0); near(abs(z.imag), 0.0)              # R-8

    H3('2.0 · Warm-up: the R that the L or C sees')

    P(r'''
Every RL, RC and RLC problem needs one resistance: the $R$ that the $L$ or $C$ "sees". It sets $\tau = L/R$, $\tau = RC$, or $\alpha$. Looking at the circuit "from the capacitor's side" feels weird, so here's a way to make it mechanical.

Picture this: you pull the $L$ or $C$ out and plug an ohmmeter into the two holes it left. Whatever the ohmmeter reads is $R_{Th}$.
''')

    P(r'''
**The recipe**
1. **Use the circuit after the switch.** Draw it the way it is for the interval you're solving.
2. **Pull the element out.** Mark its two ends $a$ and $b$. These are your new terminals.
3. **Turn the independent sources off:** a voltage source becomes a **wire**, a current source becomes an **open** (a gap). Dependent sources stay on.
4. **Throw away dead resistors:**
   - in series with a current source (the gap means no path through it),
   - across a wire (shorted out, often by a dead voltage source),
   - with one end hanging free (no current can flow through it).
5. **Walk from $a$ to $b$.** Combine what's left with series and parallel. If ground shows up on the way, walk down to ground and back up.
6. **Only dependent sources left?** Push $1\,\mathrm{A}$ into $a$, find the voltage at $a$. $R_{Th} = V_a/1\,\mathrm{A}$.
''')

    CO('tip', r'''
**Redraw it.** Put $a$ and $b$ on the right edge of the page, like the terminals in a Thévenin problem. Then the rest of the circuit is just a normal "find $R_{eq}$" problem you've done since week 2. Every solution below does this.
''')

    # ---- R-1 ----
    PRAC(
        r'$R_{Th}$ for the second interval of an RC switch problem',
        'ELEC 221 Midterm 2, Fall 2026, Q2',
        r'''For $t \ge 2.5\,\mathrm{ms}$ both switches are closed. Find the resistance the $8\,\mu\mathrm{F}$ capacitor sees, and $\tau$.

''' + sch(r'''
V1 0,0 -> 0,2 "$20\,\mathrm{V}$"
R1 0,2 -> 2.2,2 "$500\,\Omega$"
S1 2.2,2 -> 4.8,2 "$t=0$" action=close
C1 4.8,2 -> 4.8,0 "$8\,\mu\mathrm{F}$" v="$v_o$"
S2 4.8,2 -> 7.8,2 "$2.5\,\mathrm{ms}$" action=close
R2 7.8,2 -> 7.8,0 "$2\,\mathrm{k\Omega}$"
wire 7.8,2 -> 9.8,2
I1 9.8,0 -> 9.8,2 "$25\,\mathrm{mA}$"
wire 9.8,0 -> 0,0
'''),
        r'''
**Method:** the recipe. Pull out the $C$, turn sources off, walk from $a$ to $b$.

**Working.**
1. **After both switches close,** everything is connected.
2. **Sources off:** the $20\,\mathrm{V}$ becomes a wire, so the $500\,\Omega$ now goes from the top node straight down to the bottom. The $25\,\mathrm{mA}$ becomes a gap, so it's gone.
3. **What the capacitor sees:**

''' + sch(r'''
wire 0,2 -> 0,0
R1 0,2 -> 3,2 "$500\,\Omega$"
R2 3,2 -> 3,0 "$2\,\mathrm{k\Omega}$"
wire 3,0 -> 0,0
wire 3,2 -> 5,2
wire 3,0 -> 5,0
terminal 5,2 "$a$" right
terminal 5,0 "$b$" right
''') + r'''

4. Both resistors go from $a$ to $b$, so they're in parallel: $R_{Th} = 500 \parallel 2000 = 400\,\Omega$.

> **Answer:** $R_{Th} = 400\,\Omega$, $\tau = 400(8\,\mu\mathrm{F}) = 3.2\,\mathrm{ms}$.
''',
        r'$R_{Th}=400\,\Omega$, $\tau=3.2\,\mathrm{ms}$',
        part='Part 2',
    )

    # ---- R-2 ----
    PRAC(
        'Dead resistors: across a source, and in series with a current source',
        'Variation (edge cases from MT1 Q2 and Tutorial 4)',
        r'''Find the resistance the $20\,\mu\mathrm{F}$ capacitor sees, and $\tau$.

''' + sch(r'''
V1 0,2 -> 0,0 "$12\,\mathrm{V}$"
wire 0,2 -> 2,2
R5 2,2 -> 2,0 "$10\,\Omega$"
R1 2,2 -> 4.5,2 "$4\,\Omega$"
R2 4.5,2 -> 4.5,0 "$12\,\Omega$"
R3 4.5,2 -> 7,2 "$2\,\Omega$"
C1 7,2 -> 7,0 "$20\,\mu\mathrm{F}$" v="$v_C$"
wire 7,2 -> 9.5,2
R4 9.5,2 -> 9.5,1 "$5\,\Omega$"
I1 9.5,0 -> 9.5,1 "$3\,\mathrm{A}$"
wire 9.5,0 -> 0,0
ground 0,0
'''),
        r'''
**Method:** the recipe, with two dead resistors to spot in step 4.

**Working.**
1. **Sources off:** the $12\,\mathrm{V}$ becomes a wire. The $3\,\mathrm{A}$ becomes a gap.
2. **Dead resistors:**
   - The $10\,\Omega$ sits right across the dead source, which is now a wire. It's shorted out, gone.
   - The $5\,\Omega$ is in series with the gap. No current can get through it, gone.
3. **What the capacitor sees:**

''' + sch(r'''
wire 0,2 -> 0,0
R1 0,2 -> 2.5,2 "$4\,\Omega$"
R2 2.5,2 -> 2.5,0 "$12\,\Omega$"
R3 2.5,2 -> 5,2 "$2\,\Omega$"
wire 2.5,0 -> 0,0
wire 2.5,0 -> 5,0
terminal 5,2 "$a$" right
terminal 5,0 "$b$" right
''') + r'''

4. **Walk from $a$:** through the $2\,\Omega$, then you hit a node where the $4\,\Omega$ and the $12\,\Omega$ both go down to $b$. So $R_{Th} = 2 + (4 \parallel 12) = 2 + 3 = 5\,\Omega$.

> **Answer:** $R_{Th} = 5\,\Omega$, $\tau = 5(20\,\mu\mathrm{F}) = 100\,\mu\mathrm{s}$.

**Takeaway:** a resistor in series with a current source never shows up in $R_{Th}$ (or in KCL). That's the same trap as Midterm 1 Q2.
''',
        r'$R_{Th}=5\,\Omega$, $\tau=100\,\mu\mathrm{s}$',
        part='Part 2',
    )

    # ---- R-3 ----
    PRAC(
        'Switch cuts off the source, and the L floats',
        'ELEC 221 Midterm 2, Fall 2026, Q1',
        r'''At $t = 0$ switch 1 opens and switch 2 closes. Find the resistance the $36\,\mathrm{mH}$ inductor sees for $t > 0$, and $\tau$.

''' + sch(r'''
V1 0,2 -> 0,0 "$90\,\mathrm{V}$"
R1 0,2 -> 2.2,2 "$13\,\Omega$"
S1 2.2,2 -> 4.6,2 "$1$" state=closed action=open
S2 4.6,2 -> 4.6,1 "$2$" action=close
R2 4.6,1 -> 4.6,0 "$8\,\Omega$"
R3 4.6,2 -> 7.2,2 "$12\,\Omega$"
R4 7.2,2 -> 7.2,0 "$30\,\Omega$"
L1 7.2,2 -> 9.6,2 "$36\,\mathrm{mH}$"
R5 9.6,2 -> 9.6,0 "$6\,\Omega$" v="$v_o$"
wire 9.6,0 -> 0,0
'''),
        r'''
**Method:** the recipe. The new thing: neither end of the $L$ is at the bottom wire, so $a$ and $b$ are both "up in the air".

**Working.**
1. **After the switches:** switch 1 is open, so the $90\,\mathrm{V}$ and the $13\,\Omega$ are cut off completely. Switch 2 is closed, so the $8\,\Omega$ is now in the circuit.
2. **Pull out the $L$.** Its left end is $a$ (top of the $30\,\Omega$), its right end is $b$ (top of the $6\,\Omega$).
3. **What the inductor sees:**

''' + sch(r'''
R1 0,2 -> 0,0 "$12+8=20\,\Omega$"
wire 0,2 -> 2.5,2
R2 2.5,2 -> 2.5,0 "$30\,\Omega$"
wire 2.5,2 -> 4,2
terminal 4,2 "$a$" right
R3 6.5,2 -> 6.5,0 "$6\,\Omega$"
terminal 6.5,2 "$b$" left
wire 6.5,0 -> 0,0
''') + r'''

4. **Walk from $a$ to $b$:** from $a$ you go down to the bottom wire through $30 \parallel 20 = 12\,\Omega$. Then you go up to $b$ through the $6\,\Omega$. Those two are in series: $R_{Th} = 12 + 6 = 18\,\Omega$.

> **Answer:** $R_{Th} = 18\,\Omega$, $\tau = \frac{0.036}{18} = 2\,\mathrm{ms}$.

**Takeaway:** when the element floats, the bottom wire is just a stop on the walk from $a$ to $b$. Add the resistance down to it and back up.
''',
        r'$R_{Th}=18\,\Omega$, $\tau=2\,\mathrm{ms}$',
        part='Part 2',
    )

    # ---- R-4 ----
    PRAC(
        'Inductor across a bridge',
        'Variation (bridge from Midterm 1 Q3 style)',
        r'''Find the resistance the $10\,\mathrm{mH}$ inductor sees, and $\tau$.

''' + sch(r'''
V1 0,3 -> 0,0 "$10\,\mathrm{V}$"
wire 0,3 -> 2,3
wire 2,3 -> 6,3
R1 2,3 -> 2,1.5 "$4\,\Omega$"
R2 2,1.5 -> 2,0 "$12\,\Omega$"
R3 6,3 -> 6,1.5 "$3\,\Omega$"
R4 6,1.5 -> 6,0 "$6\,\Omega$"
L1 2,1.5 -> 6,1.5 "$10\,\mathrm{mH}$"
wire 0,0 -> 2,0
wire 2,0 -> 6,0
ground 0,0
'''),
        r'''
**Method:** the recipe. The trick is what the dead source does: it joins the top wire to the bottom wire.

**Working.**
1. **Source off:** the $10\,\mathrm{V}$ becomes a wire, so the top wire and the bottom wire are now the **same node**.
2. **Look at $a$** (left end of $L$): the $4\,\Omega$ goes up to the top, the $12\,\Omega$ goes down to the bottom. Top = bottom now, so these are in parallel: $4 \parallel 12 = 3\,\Omega$.
3. **Look at $b$** (right end): same idea, $3 \parallel 6 = 2\,\Omega$.
4. **What the inductor sees:**

''' + sch(r'''
R1 0,2 -> 0,0 "$4\parallel 12=3\,\Omega$"
wire 0,2 -> 1.5,2
terminal 1.5,2 "$a$" right
R2 4.5,2 -> 4.5,0 "$3\parallel 6=2\,\Omega$"
wire 4.5,2 -> 3,2
terminal 3,2 "$b$" left
wire 4.5,0 -> 0,0
''') + r'''

5. **Walk:** $a$ → $3\,\Omega$ → top/bottom node → $2\,\Omega$ → $b$. In series: $R_{Th} = 5\,\Omega$.

> **Answer:** $R_{Th} = 5\,\Omega$, $\tau = \frac{0.01}{5} = 2\,\mathrm{ms}$.
''',
        r'$R_{Th}=5\,\Omega$, $\tau=2\,\mathrm{ms}$',
        part='Part 2',
    )

    # ---- R-5 ----
    PRAC(
        r'The $R$ in $\alpha$ for a parallel RLC',
        'ELEC 221 Midterm 2, Fall 2026, Q3',
        r'''At $t = 0$ the switch moves to the right. Find the $R$ to use in $\alpha = \frac{1}{2RC}$ for $t > 0$, and $\alpha$.

''' + sch(r'''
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
'''),
        r'''
**Method:** for RLC, pull out **both** the $L$ and the $C$. The $R$ in $\alpha$ is what's left between their shared top node and the bottom.

**Working.**
1. **After the switch:** the left part ($100\,\mathrm{V}$, $1\,\mathrm{k\Omega}$, $3\,\mathrm{k\Omega}$) is cut off. It doesn't matter any more.
2. **Pull out $L$ and $C$.** They both sit between the top node ($a$) and the bottom ($b$).
3. **Source off:** the $100\,\mathrm{mA}$ becomes a gap. The only thing left from $a$ to $b$ is the $125\,\Omega$.

''' + sch(r'''
R1 0,2 -> 0,0 "$125\,\Omega$"
wire 0,2 -> 2,2
wire 0,0 -> 2,0
terminal 2,2 "$a$" right
terminal 2,0 "$b$" right
''') + r'''

4. **$\alpha$:** $\alpha = \frac{1}{2(125)(40\,\mu\mathrm{F})} = 100\,\mathrm{s^{-1}}$.

> **Answer:** $R = 125\,\Omega$, $\alpha = 100\,\mathrm{s^{-1}}$.
''',
        r'$R=125\,\Omega$, $\alpha=100\,\mathrm{s^{-1}}$',
        part='Part 2',
    )

    # ---- R-6 ----
    PRAC(
        r'The $R$ in $\alpha$ for a series RLC (Thévenin first)',
        'Variation (Tutorial 10 style)',
        r'''Find the $R$ to use in $\alpha = \frac{R}{2L}$ for the series RLC, and $\alpha$.

''' + sch(r'''
V1 0,2 -> 0,0 "$40\,\mathrm{V}$"
R1 0,2 -> 2.5,2 "$120\,\Omega$"
R2 2.5,2 -> 2.5,0 "$120\,\Omega$"
L1 2.5,2 -> 5.5,2 "$50\,\mathrm{mH}$"
C1 5.5,2 -> 5.5,0 "$20\,\mu\mathrm{F}$" v="$v_C$"
wire 5.5,0 -> 0,0
ground 0,0
'''),
        r'''
**Method:** this isn't plain series yet (there's a resistor across the source). Pull out the $L$–$C$ string and find what it sees at its two ends.

**Working.**
1. **Pull out the $L$ and $C$ together.** The string connects the top of the right $120\,\Omega$ ($a$) to the bottom ($b$).
2. **Source off:** the $40\,\mathrm{V}$ is a wire, so the left $120\,\Omega$ also goes from $a$ to the bottom.
3. **What the string sees:**

''' + sch(r'''
wire 0,2 -> 0,0
R1 0,2 -> 2.5,2 "$120\,\Omega$"
R2 2.5,2 -> 2.5,0 "$120\,\Omega$"
wire 2.5,0 -> 0,0
wire 2.5,2 -> 4.5,2
wire 2.5,0 -> 4.5,0
terminal 4.5,2 "$a$" right
terminal 4.5,0 "$b$" right
''') + r'''

4. Parallel: $R = 120 \parallel 120 = 60\,\Omega$. So the circuit acts like a series RLC with $60\,\Omega$ (and $V_{Th} = 20\,\mathrm{V}$).
5. **$\alpha$:** $\frac{60}{2(0.05)} = 600\,\mathrm{s^{-1}}$.

> **Answer:** $R = 60\,\Omega$, $\alpha = 600\,\mathrm{s^{-1}}$.

**Takeaway:** using $R = 120 + 120$ here is the classic mistake. The two resistors are in parallel from the $L$–$C$ string's point of view.
''',
        r'$R=60\,\Omega$, $\alpha=600\,\mathrm{s^{-1}}$',
        part='Part 2',
    )

    # ---- R-7 ----
    PRAC(
        'Dependent source: use a 1 A test source',
        'Variation (Tutorial 9 Q1 / P4.80 style)',
        r'''The capacitor starts charged and discharges into the circuit. Find the resistance it sees, and $\tau$.

''' + sch(r'''
R1 0,2 -> 0,0 "$6\,\Omega$" i="$i_x$"
wire 0,2 -> 2.5,2
G1 2.5,0 -> 2.5,2 "$0.5i_x$"
R2 2.5,2 -> 5.5,2 "$2\,\Omega$"
C1 5.5,2 -> 5.5,0 "$10\,\mu\mathrm{F}$"
wire 0,0 -> 5.5,0
'''),
        r'''
**Method:** only a dependent source is left, so you can't just combine resistors. Pull out the $C$, push $1\,\mathrm{A}$ into $a$, and find $V_a$.

**Working.**
1. **Test source:** $1\,\mathrm{A}$ goes into $a$ (top of where the $C$ was), through the $2\,\Omega$, into the middle node.
2. **KCL at the middle node** (into $=$ out of): in come the $1\,\mathrm{A}$ and the $0.5i_x$; out goes $i_x$ down the $6\,\Omega$.

$$
1 + 0.5i_x = i_x \implies i_x = 2\,\mathrm{A}
$$

3. **Voltage at $a$:** $V_a = 6i_x + 2(1) = 12 + 2 = 14\,\mathrm{V}$.
4. $R_{Th} = \frac{14\,\mathrm{V}}{1\,\mathrm{A}} = 14\,\Omega$.

> **Answer:** $R_{Th} = 14\,\Omega$, $\tau = 14(10\,\mu\mathrm{F}) = 140\,\mu\mathrm{s}$.

**Takeaway:** $14\,\Omega$ is bigger than $6 + 2 = 8$. The dependent source pushes back, so you can never just "turn it off".
''',
        r'$R_{Th}=14\,\Omega$, $\tau=140\,\mu\mathrm{s}$',
        part='Part 2',
    )

    # ---- R-8 ----
    PRAC(
        r'Same idea in AC: $Z_{Th}$ seen by a load',
        'Variation (AC Thévenin, Ch 9.9)',
        r'''Find $Z_{Th}$ seen from $a$–$b$.

''' + sch(r'''
V1 0,2 -> 0,0 "$100\angle 0^\circ$"
R1 0,2 -> 3,2 "$10\,\Omega$"
C1 3,2 -> 3,0 "$-j10\,\Omega$"
L1 3,2 -> 6,2 "$j5\,\Omega$"
wire 6,0 -> 0,0
terminal 6,2 "$a$" right
terminal 6,0 "$b$" right
ground 0,0
'''),
        r'''
**Method:** exactly the same recipe, with impedances instead of resistors.

**Working.**
1. **Source off:** the $100\,\mathrm{V}$ becomes a wire, so the $10\,\Omega$ goes from the middle node down to $b$.
2. **Walk from $a$:** through the $j5$, then the $10\,\Omega$ and the $-j10$ are in parallel down to $b$.

$$
10 \parallel (-j10) = \frac{10(-j10)}{10 - j10} = 5 - j5\,\Omega
$$

3. **Add the $j5$:** $Z_{Th} = (5 - j5) + j5 = 5\,\Omega$.

> **Answer:** $Z_{Th} = 5\,\Omega$ (the $j$ parts cancel).
''',
        r'$Z_{Th}=5\,\Omega$',
        part='Part 2',
    )
