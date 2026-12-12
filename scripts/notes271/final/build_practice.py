"""Note: Final Practice Problems — the professor's own problems for the ELEC 271 final, mixed into 6 rounds.

Every question is copied from the Fall 2025 final, the Fall 2025 midterm, Problem Sets 2–5 or a lecture example
(wording kept). The only additions are marked "added variation". Each round has one question from each strand
(CMOS · K-maps · numbers · adders · muxes/Shannon · decoders/shifters/LUTs) so topics keep coming back.
Solutions use one method per strand (see METHODS) and every drawn circuit is simulated in check().
Creates the document on first run (id kept in practice_id.txt), then replaces it.
Run from the repo root: .venv/Scripts/python.exe scripts/notes271/final/build_practice.py [--dry]
"""
import itertools
from pathlib import Path
from textwrap import dedent

from flib import *
from figs import (BAR, Circ, P, S, T, add_table, cmos, cmos_f, data_in, imp, km, logicsteps, mux2, mux4, mux4_unit,
                  pdn_conducts, rows, same, simulate, tc, three_mux)
from kmaptool import analyse, cells, primes

TITLE = "Final Practice Problems (exam-style)"
IDFILE = Path(__file__).with_name("practice_id.txt")
X4 = ["x1", "x2", "x3", "x4"]
X3 = ["x1", "x2", "x3"]
W3 = ["w1", "w2", "w3"]

B = []
A = B.append
n = 0
CHECKS = []  # (circuit spec, input names, function, output) simulated in check()


def md(s):
    return dedent(s).strip()


def Q(topic, src, prompt, answer):
    global n
    n += 1
    A(p(f"**Q{n} · {topic}** *({src})*\n\n" + md(prompt)))
    A(ans(md(answer), "Solution"))


def sim(c, names, f, out="f"):
    CHECKS.append((c.spec(), names, f, out))
    return c.md()


CM, KM, NU, AD, MX, BL = "CMOS", "K-map", "Numbers", "Adders", "Mux · Shannon", "Decoder · Shifter · LUT"

# ================================================================== intro
A(p("**What this is:** 36 questions copied straight from the **Fall 2025 final, the Fall 2025 midterm, Problem Sets 2–5 "
    "and the lecture examples**, worded exactly like the originals. I didn't make any up, except one extra part marked "
    "*added variation*."))
A(p("**Why it's mixed up:** every round has one question from each of the six topics, and each round is a little harder than "
    "the one before. You never do two of the same kind in a row, so every topic comes back about every half hour and you "
    "don't forget the early stuff. Do the rounds in order, about **30–40 min each**."))
A(tbl(["Round", "Questions", "What it does"], [
    ["1", "Q1–Q6", "Warm-up: the easiest version of each topic"],
    ["2", "Q7–Q12", "Same topics, one step further (subtracting, Shannon, shifter)"],
    ["3", "Q13–Q18", "Read circuits, last year's K-map, signed numbers, LUTs"],
    ["4", "Q19–Q24", "Design: CMOS complex gate, full adder, minimum LUTs"],
    ["5", "Q25–Q30", "Exam-size questions (Fall 2025 Q4, left/right shifter)"],
    ["6", "Q31–Q36", "Mux logic cells, NAND-only, carry-lookahead, comparator, PLA"],
]))
A(h("The methods (one per topic)"))
A(p("Every solution below uses one of these five, nothing else. If a question looks new, figure out which of these it is "
    "and use that one."))
A(tbl(["Topic", "Method", "How"], [
    ["Adders", "**Column table**",
     "Columns: Bit · $A_i$ · $B_i^*$ · Carry in · Total · CS. Add the three numbers in a row to get Total, then write Total "
     "as two bits (CS). C carries down to the next row, S is that bit of the answer. At the end: C = last carry, "
     "V = 1 if the last two carries are different."],
    ["Mux · Shannon · shifter · LUT · decoder", "**Plug-in table**",
     "Make one row for each value of the select variable(s). Plug that value into $f$ and simplify. Whatever is left "
     "(0, 1, a variable, or a small gate) is what you wire into that mux input."],
    ["CMOS", "**Switch rule**",
     "Bottom transistors (NMOS) turn ON when their input is 1. Top ones (PMOS, with the bubble) turn ON when it's 0. "
     "If the ON ones connect f to ground, f = 0. If they connect f to VDD, f = 1. Series = AND, parallel = OR."],
    ["K-maps", "**Circle 1s or 0s**", "SOP: circle the 1s. POS: circle the 0s, and write each group's variables flipped, "
     "joined with +."],
    ["Numbers", "**Place-value row**",
     "Write 128 64 32 16 8 4 2 1 above the bits and add up the ones under a 1. For 2's complement, the leftmost one counts "
     "as negative (−128 for 8 bits). For hex, cut the bits into groups of 4 from the right (octal: groups of 3)."],
]))

# ================================================================== ROUND 1
A(h("Round 1 — warm-up"))

nand = S(T("x1", "T3", "T1"), T("x2", "T4", "T2"))
Q(CM, "Fall 2025 Final Q5", r"""
For the circuit below, identify:

a. What is the logic function, $f(x_1,x_2)$, being implemented in the circuit? **[3]**

b. Fill in the blanks in the table with either ON or OFF. ON indicates that the transistor is activated and a channel is
formed, and OFF means that the transistor is acting as an open circuit. **[3]**

""" + fig(cmos("Fall 2025 Q5 circuit", nand)) + r"""

| $x_1$ | $x_2$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $f$ |
|---|---|---|---|---|---|---|
| 0 | 0 | | | | | |
| 0 | 1 | | | | | |
| 1 | 0 | | | | | |
| 1 | 1 | | | | | |
""", r"""
**Approach.** Think of each transistor as a switch.
- $T_1$ and $T_2$ are on top and have the little bubble, so they're PMOS. They turn ON when their input is **0**.
- $T_3$ and $T_4$ are on the bottom, so they're NMOS. They turn ON when their input is **1**.

Then follow the ON switches. If they connect $f$ to ground, $f=0$. If they connect $f$ to VDD, $f=1$.

**(a)** Just look at the bottom half. $T_3$ and $T_4$ are stacked one after the other (in series), so current only gets
to ground if **both** are ON. That happens when $x_1=1$ and $x_2=1$, so that's the only time $f=0$.
"Zero only when both are 1" is a NAND:

$$f=\overline{x_1x_2}\quad\text{(NAND)}$$

**(b)** Do the T columns first, using only the inputs. Don't think about $f$ yet. Then use the path to get $f$.
Click through the rows:

""" + logicsteps("NAND: one row at a time", [
    (f"Row {a}{b}", cmos(f"x1x2 = {a}{b}", nand, {"x1": a, "x2": b}),
     f"Top ones are ON where the input is 0, bottom ones where it's 1. "
     + ("Both bottom ones are ON, so f connects to ground: **f = 0**." if a and b
        else "At least one bottom one is OFF, so there's no way to ground. A top one is ON, so **f = 1**."))
    for a, b in itertools.product([0, 1], repeat=2)]) + r"""

> **Final answer.** $f=\overline{x_1x_2}$
>
> | $x_1$ | $x_2$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $f$ |
> |---|---|---|---|---|---|---|
> | 0 | 0 | ON | ON | OFF | OFF | 1 |
> | 0 | 1 | ON | OFF | OFF | ON | 1 |
> | 1 | 0 | OFF | ON | ON | OFF | 1 |
> | 1 | 1 | OFF | OFF | ON | ON | 0 |

**Takeaway.** A bottom T column is just a copy of its input (1 = ON), and a top one is the opposite (0 = ON). You only
need to look at the circuit for $f$.
""")

Q(KM, "Problem Set 3 Q1", r"""
Find the minimum-cost SOP and POS forms for the function
$$f(x_1,x_2,x_3)=\sum m(1,2,3,5).$$
""", r"""
**Approach.** Draw one K-map the way the formula sheet does: $x_1x_2$ across the top (00, 01, 11, 10), $x_3$ down the side.
Circle the 1s to get the SOP, and circle the 0s to get the POS.

**SOP.** The 1s are in cells 1, 2, 3, 5, and two pairs cover all of them:
- cells 2, 3 (column $x_1x_2=01$): $x_1=0,x_2=1$ → $\bar x_1x_2$
- cells 1, 5 (row $x_3=1$, columns 00 and 10 — the map wraps around): $x_2=0,x_3=1$ → $\bar x_2x_3$

""" + km("PS3 Q1 — SOP (circle the 1s)", X3, [1, 2, 3, 5], [("01-", "x̄1x2"), ("-01", "x̄2x3")]) + r"""

**POS.** The 0s are cells 0, 4, 6, 7. For each group, look at which variables stay the same, then write them **flipped**
and join them with +. (So a variable that's 0 in the group shows up as $x$, and one that's 1 shows up as $\bar x$.)
- cells 0, 4: $x_2=0,x_3=0$ → $(x_2+x_3)$
- cells 6, 7: $x_1=1,x_2=1$ → $(\bar x_1+\bar x_2)$

""" + km("PS3 Q1 — POS (circle the 0s)", X3, [1, 2, 3, 5], [("-00", "x2+x3"), ("11-", "x̄1+x̄2")], target=0) + r"""

**Cost** = number of gates + number of gate inputs. The SOP has two 2-input ANDs and one 2-input OR, so 3 gates + 6 inputs = 9.
The POS has the same shape, so it's also 9.

> **Final answer.** $f=\bar x_1x_2+\bar x_2x_3$ (cost 9) $\quad f=(x_2+x_3)(\bar x_1+\bar x_2)$ (cost 9)
""")

Q(NU, "Fall 2025 Final Q2", r"""
Complete the following table. Each row represents a specific unsigned integer value in the different radix forms
listed in the table. Use 8 digits for your binary values. **[3]**

| Decimal | Binary | Hexadecimal |
|---|---|---|
| 87 | | |
| | 00100101 | |
| | | 2F |
""", r"""
**Approach.** Whatever you're given, turn it into binary first. Everything else is easy from there:
- **Decimal ↔ binary:** use the place-value row (128, 64, 32, …).
- **Binary ↔ hex:** cut the 8 bits into two groups of 4 and look each group up in the formula-sheet table.

**Row 1 (87).** Take the biggest place value that fits, subtract it, and repeat: $87=64+16+4+2+1$. Put a 1 under each of those.

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |

Groups: 0101 | 0111 → 5 | 7.

**Row 2 (00100101).** Add up the place values that have a 1 under them: $32+4+1=37$. Groups: 0010 | 0101 → 2 | 5.

**Row 3 (2F).** Go the other way: 2 → 0010 and F → 1111, so it's 00101111 = $32+8+4+2+1=47$.

> **Final answer.**
>
> | Decimal | Binary | Hexadecimal |
> |---|---|---|
> | 87 | 01010111 | 57 |
> | 37 | 00100101 | 25 |
> | 47 | 00101111 | 2F |
""")

# Fall 2025 Q6 adder–subtractor figure (drawn top to bottom: bit 0 at the top)
c = Circ("Adder-subtractor (bit 0 at the top)")
fas = []
for i in range(4):
    y0 = 100 + 135 * i
    fa = c.node("BLOCK", 430, y0, id=f"FA{i}", label=f"FA bit {i}", inputs=3, outputs=2,
                pins=["A", "B*", "Cin"], outlabels=["S", "Cout"])
    x = c.node("XOR", 260, y0 + 5, id=f"X{i}", label=f"B{i} ⊕ M")
    c.wire(c.inp(f"A{i}", 90, y0 - 45), f"{fa}.0", [(340, y0 - 45), (340, y0 - 20)])
    c.wire(c.inp(f"B{i}", 90, y0 - 5), f"{x}.0")
    c.wire(c.inp("M", 90, y0 + 30), f"{x}.1")
    c.wire(x, f"{fa}.1")
    c.out(f"S{i}", 600, y0 - 10, f"{fa}.out0")
    fas.append((fa, y0))
c.wire(c.inp("M (= c0)", 250, 170), "FA0.2", [(360, 170), (360, 120)])
for (a, y0), (b, y1) in zip(fas, fas[1:]):
    c.wire(f"{a}.out1", f"{b}.2", [(500, y0 + 10), (500, y0 + 75), (365, y0 + 75), (365, y1 + 20)])
c.out("C", 720, 525, "FA3.out1", [(560, 515), (560, 525)])
v = c.node("XOR", 640, 610, id="V", label="V = c3 ⊕ c4")
c.wire("FA2.out1", "V.0", [(520, 380), (520, 600)])
c.wire("FA3.out1", "V.1", [(560, 515), (560, 620)])
c.out("V", 760, 610, "V")
ADDSUB = c.md()

ADD_HOWTO = r"""
**Approach.** Use the column table: one row per bit, starting with bit 0 (the rightmost bit). Here's what each column means:

- **$A_i$:** bit $i$ of $A$, copied as is.
- **$B_i^*$:** the bit that actually goes into the adder. Each $B_i$ goes through an XOR with M first, so if M = 0 you copy
  $B_i$, and if M = 1 you flip it.
- **Carry in:** for bit 0 it's M (that's the wire $C_0=M$). For every other row, it's the C you got in the row above.
- **Total:** add the three numbers in the row: $A_i+B_i^*+$ carry in. It's always 0, 1, 2 or 3.
- **CS:** Total written as two bits (0 → 00, 1 → 01, 2 → 10, 3 → 11). The first bit, **C**, carries down into the next row.
  The second bit, **S**, is that bit of the answer.

When you're done, read the S bits from **bottom to top** to get SUM. $C$ is the very last carry ($c_4$), and $V=1$ if the
last two carries ($c_3$ and $c_4$) are different.
"""


def add_part(label, A_, B_, M):
    t, s, C_, V_, _ = add_table(A_, B_, M)
    flip = f"$B^*=\\overline{{{B_}}}={''.join('1' if ch == '0' else '0' for ch in B_)}$, carry into bit 0 = 1." if M else \
        f"$B^*=B={B_}$, carry into bit 0 = 0."
    return f"**{label}** $A={A_}$, $B={B_}$, M = {M}. {flip}\n\n{t}\n\nSUM = **{s}**, C = **{C_}**, V = **{V_}** " \
           f"(the last two carries are {_[-2]} and {_[-1]}).", (s, C_, V_)


ADD_Q = r"""
The adder–subtractor circuit of the figure has the following values for mode input $M$ and data inputs $A$ and $B$.
In each case, determine the values of the four SUM outputs, the carry $C$, and overflow $V$. **[8]**

""" + ADDSUB + r"""

Each $B_i$ passes through an XOR gate with $M$. The first carry is $C_0=M$, the carry output is $C=C_4$, and overflow is $V=C_3\oplus C_4$.
"""
pa, ra = add_part("(a)", "0111", "0110", 0)
pb, rb = add_part("(b)", "1000", "1001", 0)
Q(AD, "Fall 2025 Final Q6 (a)(b)", ADD_Q + r"""
| Case | $M$ | $A$ | $B$ |
|---|---|---|---|
| (a) | 0 | 0111 | 0110 |
| (b) | 0 | 1000 | 1001 |
""", ADD_HOWTO + "\n\n" + pa + "\n\n" + pb + r"""

> **Final answer.** (a) SUM 1101, C = 0, V = 1 (b) SUM 0001, C = 1, V = 1

**Sanity check.** (a) is $7+6=13$, but 4 signed bits only go up to +7, so overflow makes sense ✓. (b) is $(-8)+(-7)=-15$,
and 4 bits only go down to −8, so overflow again ✓.
""")

c = mux2("PS5 Q2: f with a 2-to-1 mux", "w1", "1", ("AND", ["w̄2", "w3"], "w̄2w3"))
Q(MX, "Problem Set 5 Q2", r"""
Consider the function $f=\bar w_1\bar w_3+\bar w_2w_3+\bar w_1w_2$. Use the truth table to derive a circuit for $f$ that
uses a 2-to-1 multiplexer and any other necessary gates.
""", r"""
**Approach.** Use $w_1$ as the mux select. Then the mux just has to answer two questions: what is $f$ when $w_1=0$,
and what is $f$ when $w_1=1$? To find out, split the truth table into those two halves and look at each one.

| $w_1$ | $w_2w_3$ = 00 | 01 | 10 | 11 | so $f$ = |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | **1** |
| 1 | 0 | 1 | 0 | 0 | **$\bar w_2w_3$** |

(To fill an entry, plug the values into $f$. For example, at $w_1w_2w_3=101$ the middle term is $\bar w_2w_3=1\cdot1=1$, so $f=1$.)

The top half is all 1s, so input 0 of the mux is just **1**. The bottom half is 1 only at $w_2w_3=01$, which is
**$\bar w_2w_3$**, so input 1 gets one AND gate.

""" + sim(c, W3, lambda w1, w2, w3: (not w1 and not w3) or (not w2 and w3) or (not w1 and w2)) + r"""

> **Final answer.** $f=\bar w_1\cdot 1+w_1(\bar w_2w_3)$: 2-to-1 mux, select $w_1$, inputs 1 and $\bar w_2w_3$.
""")

c = Circ("PS5 Q1: decoder + OR")
dec = c.node("BLOCK", 300, 200, id="D", label="3-to-8 decoder", inputs=4, outputs=8,
             pins=["w1", "w2", "w3", "En"], outlabels=[f"y{k}" for k in range(8)])
for i, lab in enumerate(["w1", "w2", "w3", "1"]):
    c.wire(c.inp(lab, 150, 140 + 40 * i), f"D.{i}", [(220, 140 + 40 * i), (220, 170 + 20 * i)])
orr = c.node("OR", 600, 200, id="OR", inputs=6, label="f")
for j, k in enumerate([0, 2, 3, 4, 5, 7]):
    c.wire(f"D.out{k}", f"OR.{j}", [(420 + (40 if k in (0, 7) else 0), 130 + 20 * k), (420 + (40 if k in (0, 7) else 0), 150 + 20 * j)])
c.out("f", 720, 200, "OR")
Q(BL, "Problem Set 5 Q1", r"""
Show how the function $f(w_1,w_2,w_3)=\sum m(0,2,3,4,5,7)$ can be implemented using a 3-to-8 binary decoder and an OR gate.
""", r"""
**Approach.** A 3-to-8 decoder has 8 outputs, one for each row of the truth table. Output $y_k$ turns on only when the
inputs $w_1w_2w_3$ spell out the number $k$ in binary ($w_1$ is the leftmost bit). For example, $w_1w_2w_3=101$ turns on
$y_5$ and nothing else. (The enable input En has to be 1 for any of this to work.)

So the decoder hands you every minterm for free. All you do is OR together the outputs for the rows where $f=1$.

**Working.** $f=1$ on rows 0, 2, 3, 4, 5, 7, so $f=y_0+y_2+y_3+y_4+y_5+y_7$ (one 6-input OR). $y_1$ and $y_6$ just aren't connected.

""" + sim(c, W3, lambda w1, w2, w3: 4 * w1 + 2 * w2 + w3 in (0, 2, 3, 4, 5, 7)) + r"""

Quick check: $w_1w_2w_3=110$ turns on only $y_6$, which isn't connected, so $f=0$ ✓ (6 isn't in the list).

> **Final answer.** Inputs $w_1,w_2,w_3$ to the decoder (En = 1); $f=y_0+y_2+y_3+y_4+y_5+y_7$.
""")

# ================================================================== ROUND 2
A(h("Round 2"))

ps2q3 = P(T("x2", "T5", "T2"), S(T("x1", "T4", "T1"), T("x3", "T6", "T3")))
Q(CM, "Problem Set 2 Q3 + (b) added variation", r"""
The following circuit shows half of a CMOS circuit. Derive the other half that contains PMOS transistors.

""" + fig(cmos("PS2 Q3: the NMOS half", ps2q3, show="pdn")) + r"""

**(b)** *(added variation, Fall 2025 Q5 style)* The PMOS you drew are $T_1$ ($x_1$), $T_2$ ($x_2$), $T_3$ ($x_3$); the NMOS
are $T_4$ ($x_1$), $T_5$ ($x_2$), $T_6$ ($x_3$). Fill in ON/OFF for all six and give $f$ for $x_1x_2x_3=100$ and $101$.
""", r"""
**Approach.** The top half (PUN) is always the mirror image of the bottom half (PDN). Use the same inputs, but:
- use PMOS instead of NMOS, and
- wherever the bottom has transistors in series, put them in parallel on top (and the other way around).

**Read the bottom half first.** $x_2$ sits on its own branch, side by side (parallel) with a stack of $x_1$ then $x_3$
(series). Side by side means OR, stacked means AND, so the bottom conducts when $x_2+x_1x_3=1$. That's when
$f=0$, so $f=\overline{x_2+x_1x_3}$.

**Now flip it.** On top, $x_2$ goes in series with a parallel pair $x_1$ ∥ $x_3$.

""" + fig(cmos("PS2 Q3: both halves", ps2q3)) + r"""

**(b)** Same as Fall 2025 Q5: decide ON/OFF for each transistor from its input alone, then look for a complete path.

""" + fig(cmos("Row 100", ps2q3, {"x1": 1, "x2": 0, "x3": 0})) + "\n\n" + fig(cmos("Row 101", ps2q3, {"x1": 1, "x2": 0, "x3": 1})) + r"""

| $x_1x_2x_3$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $T_5$ | $T_6$ | $f$ |
|---|---|---|---|---|---|---|---|
| 100 | OFF | ON | ON | ON | OFF | OFF | 1 |
| 101 | OFF | ON | OFF | ON | OFF | ON | 0 |

In row 100, $T_2$ and $T_3$ are both ON, which makes a path from VDD to $f$, so $f=1$.
In row 101, $T_4$ and $T_6$ are both ON, which makes a path from $f$ to ground, so $f=0$.
The formula agrees: $\overline{x_2+x_1x_3}$ gives $\overline{0+0}=1$ and $\overline{0+1}=0$ ✓.

> **Final answer.** Top half: PMOS $x_2$ in series with a parallel pair (PMOS $x_1$ ∥ PMOS $x_3$). $f=\overline{x_2+x_1x_3}$.
""")

c = Circ("Midterm Q1: NAND-only")
x2 = c.inp("x2", 90, 80)
n1 = c.node("NAND", 250, 80, label="x̄2")
c.wire(x2, n1 + ".0")
c.wire(x2, n1 + ".1")
x3 = c.inp("x3", 90, 250)
n2 = c.node("NAND", 250, 250, label="x̄3")
c.wire(x3, n2 + ".0")
c.wire(x3, n2 + ".1")
n3 = c.node("NAND", 420, 210, label="NOT(x1·x̄3)")
c.wire(c.inp("x1", 90, 175), n3 + ".0", [(330, 175), (330, 200)])
c.wire(n2, n3 + ".1", [(340, 250), (340, 220)])
n4 = c.node("NAND", 590, 140, label="f")
c.wire(n1, n4 + ".0", [(520, 80), (520, 130)])
c.wire(n3, n4 + ".1", [(530, 210), (530, 150)])
c.out("f", 710, 140, n4)
Q(KM, "Fall 2025 Midterm Q1", r"""
For $f(x_1,x_2,x_3)=\sum m(2,3,4,6,7)$: (a) write the canonical SOP, (b) find the minimum SOP, (c) implement $f$ using only
NAND gates.
""", r"""
**Approach.** Three parts, three quick jobs:
- **Canonical SOP:** one term for every row where $f=1$.
- **Minimum SOP:** K-map.
- **NAND-only:** take the AND–OR circuit and swap every gate for a NAND. The one catch: a single letter that goes straight
  into the OR has to be flipped first.

**(a)** For minterm $k$, write $k$ in binary as $x_1x_2x_3$. Wherever there's a 0, that variable gets a bar.
For example, 2 = 010 gives $\bar x_1x_2\bar x_3$.
$$f=\bar x_1x_2\bar x_3+\bar x_1x_2x_3+x_1\bar x_2\bar x_3+x_1x_2\bar x_3+x_1x_2x_3$$

**(b)** Cells 2, 3, 6, 7 fill the two middle columns, where $x_2=1$, so that group is just $x_2$.
Cells 4 and 6 are in the top row ($x_3=0$) under columns 11 and 10 ($x_1=1$), so that group is $x_1\bar x_3$.

""" + km("Midterm Q1", X3, [2, 3, 4, 6, 7], [("-1-", "x2"), ("1-0", "x1x̄3")]) + r"""

$$f=x_2+x_1\bar x_3$$

**(c)** Use DeMorgan to turn the OR into a NAND: $f=\overline{\bar x_2\cdot\overline{x_1\bar x_3}}$. So the last gate is a NAND,
and it needs two inputs:
- $\bar x_2$: a NAND with both inputs tied to $x_2$ works as a NOT.
- $\overline{x_1\bar x_3}$: a NAND of $x_1$ and $\bar x_3$. Since complements aren't given, make $\bar x_3$ with another tied NAND.

""" + sim(c, X3, lambda x1, x2, x3: x2 or (x1 and not x3)) + r"""

> **Final answer.** (b) $f=x_2+x_1\bar x_3$ (c) 4 NAND gates as drawn.
""")

Q(NU, "Problem Set 4 Q1", r"""
Determine the decimal values of the following unsigned numbers:
(a) $(0111011110)_2$ (b) $(3751)_8$ (c) $(A25F)_{16}$
""", r"""
**Approach.** Same place-value idea for every base. Going from the right, the places are $1, k, k^2, k^3,\dots$ where $k$ is
the base. Multiply each digit by its place and add.

**(a)** In binary the places double. With 10 bits they go up to 512:

| 512 | 256 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |

$256+128+64+16+8+4+2=478$.

**(b)** Octal places are 512, 64, 8, 1: $3\cdot512+7\cdot64+5\cdot8+1=1536+448+40+1=2025$.

**(c)** Hex places are 4096, 256, 16, 1, and A = 10, F = 15: $10\cdot4096+2\cdot256+5\cdot16+15=40960+512+80+15=41567$.

> **Final answer.** (a) 478 (b) 2025 (c) 41567
""")

pc, rc = add_part("(c)", "1100", "1000", 1)
pd, rd = add_part("(d)", "0101", "1010", 1)
pe, re_ = add_part("(e)", "0000", "0001", 1)
Q(AD, "Fall 2025 Final Q6 (c)(d)(e)", ADD_Q + r"""
| Case | $M$ | $A$ | $B$ |
|---|---|---|---|
| (c) | 1 | 1100 | 1000 |
| (d) | 1 | 0101 | 1010 |
| (e) | 1 | 0000 | 0001 |
""", r"""
**Approach.** Exactly the same column table as Q4. With **M = 1**, only two things change:
- every $B_i$ gets flipped before you write it in the $B_i^*$ column, and
- the carry into bit 0 starts at **1** instead of 0.

That's why it subtracts: flipping $B$ and adding 1 is how you make $-B$, so the circuit is really doing $A+(-B)$.

""" + pc + "\n\n" + pd + "\n\n" + pe + r"""

> **Final answer.** (c) SUM 0100, C = 1, V = 0 (d) SUM 1011, C = 0, V = 1 (e) SUM 1111, C = 0, V = 0

**Sanity check.** (c) $-4-(-8)=+4$, which fits, so no overflow ✓. (d) $5-(-6)=11$, too big for 4 bits, so V = 1 ✓.
(e) $0-1=-1$, and −1 is 1111 ✓.
""")

c = mux2("PS5 Q3: Shannon on w1", "w1", ("AND", ["w̄2", "w̄3"], "w̄2w̄3"), ("OR", ["w2", "w̄3"], "w2+w̄3"))
Q(MX, "Problem Set 5 Q3", r"""
For the function $f(w_1,w_2,w_3)=\sum m(0,4,6,7)$, use Shannon's expansion to derive an implementation using a 2-to-1 Mux
and any other necessary gates.
""", r"""
**Approach.** Shannon's expansion on $w_1$ looks scary but just says this:
$$f=\bar w_1\,f_{\bar w_1}+w_1\,f_{w_1}$$
- $f_{\bar w_1}$ = what $f$ is when $w_1=0$ (top half of the truth table)
- $f_{w_1}$ = what $f$ is when $w_1=1$ (bottom half)

So it's the same plug-in table as before. Each half becomes one input of the mux.

| $w_1$ | rows | $f$ at $w_2w_3$ = 00, 01, 10, 11 | so the cofactor is |
|---|---|---|---|
| 0 | 0–3 | 1, 0, 0, 0 | $f_{\bar w_1}=\bar w_2\bar w_3$ |
| 1 | 4–7 | 1, 0, 1, 1 | $f_{w_1}=w_2+\bar w_3$ (0 only at 01) |

$$f=\bar w_1(\bar w_2\bar w_3)+w_1(w_2+\bar w_3)$$

So $w_1$ is the select. Input 0 gets an AND of $\bar w_2$ and $\bar w_3$, and input 1 gets an OR of $w_2$ and $\bar w_3$.

""" + sim(c, W3, lambda w1, w2, w3: 4 * w1 + 2 * w2 + w3 in (0, 4, 6, 7)) + r"""

> **Final answer.** $f=\bar w_1(\bar w_2\bar w_3)+w_1(w_2+\bar w_3)$, built as drawn.

**Takeaway.** You can use any variable as the select. With $w_2$ you'd get $f=\bar w_2(\bar w_3)+w_2(w_1)$, which needs no
extra gates at all. If the question says "of your choice", any of them gets full marks.
""")

c = Circ("Fall 2025 Q3: right shifter")
for i, (lab, d0, d1) in enumerate([("y3", "w3", "0"), ("y2", "w2", "w3"), ("y1", "w1", "w2"), ("y0", "w0", "w1"), ("k", "0", "w0")]):
    y = 90 + 125 * i
    m = c.node("MUX", 360, y, label=f"mux {lab}")
    c.wire(c.inp(d0, 200, y - 40), m + ".0")
    c.wire(c.inp(d1, 200, y), m + ".1")
    c.wire(c.inp("Shift", 200, y + 40), m + ".2")
    c.out(lab, 490, y, m)
SHIFTER = c
CHECKS.append((c.spec(), ["w3", "w2", "w1", "w0", "Shift"], None, None))
Q(BL, "Fall 2025 Final Q3", r"""
Design a circuit that can shift a four-bit number $W=w_3w_2w_1w_0$ one bit position to the right when a control signal
$\text{shift}$ is equal to 1. Let the outputs of the circuit be a four-bit number $Y$ and a signal $K$ such that if
$\text{shift}=1$, $y_3=0,\ y_2=w_3,\ y_1=w_2,\ y_0=w_1$ and $k=w_0$. If $\text{shift}=0$, then the output is equal to $W$. **[4]**
""", r"""
**Approach.** Each output bit gets its own 2-to-1 mux, and Shift is the select on all of them. For each output, just ask:
what should it be when Shift = 0 (that goes on input 0), and what should it be when Shift = 1 (that goes on input 1)?

| Output | Shift = 0 (input 0) | Shift = 1 (input 1) |
|---|---|---|
| $y_3$ | $w_3$ | 0 |
| $y_2$ | $w_2$ | $w_3$ |
| $y_1$ | $w_1$ | $w_2$ |
| $y_0$ | $w_0$ | $w_1$ |
| $k$ | 0 | $w_0$ |

When Shift = 0, $Y$ is just $W$ and no bit falls off the end, so $k=0$.

""" + c.md() + r"""

> **Final answer.** Five 2-to-1 muxes, select = Shift, inputs as in the table.
""")

# ================================================================== ROUND 3
A(h("Round 3"))

ps2q4 = S(T("x1"), P(T("x4"), S(T("x2"), T("x3"))))
f13 = [k for k in range(16) if cmos_f(ps2q4, dict(zip(X4, map(int, f"{k:04b}"))))]
Q(CM, "Problem Set 2 Q4", r"""
Give the truth table for the CMOS circuit below. Derive a canonical SOP expression for the truth table.

""" + fig(cmos("PS2 Q4 circuit", ps2q4)) + r"""
""", r"""
**Approach.** Don't check 16 rows transistor by transistor. Instead, turn the bottom half into an expression
(stacked = AND, side by side = OR). $f$ is 0 exactly when that expression is 1, and 1 everywhere else.

**Bottom half.** $x_1$ is stacked on top of a pair of branches: one branch is $x_4$, the other is $x_2$ stacked on $x_3$.
So it connects to ground when $x_1(x_4+x_2x_3)=1$.

That means $f=0$ when $x_1=1$ and either $x_4=1$ or $x_2=x_3=1$. Those rows are 1001, 1011, 1101, 1111 (the $x_4=1$ ones)
and 1110 (the $x_2x_3=11$ one). Every other row is 1.

| $x_1x_2x_3x_4$ | 0000–0111 | 1000 | 1001 | 1010 | 1011 | 1100 | 1101 | 1110 | 1111 |
|---|---|---|---|---|---|---|---|---|---|
| $f$ | 1 (all eight) | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |

**Canonical SOP** means one term for every row where $f=1$: $f=\sum m(0,1,2,3,4,5,6,7,8,10,12)$. Written out:

$$f=\bar x_1\bar x_2\bar x_3\bar x_4+\bar x_1\bar x_2\bar x_3x_4+\bar x_1\bar x_2x_3\bar x_4+\bar x_1\bar x_2x_3x_4+\bar x_1x_2\bar x_3\bar x_4+\bar x_1x_2\bar x_3x_4$$

$$+\bar x_1x_2x_3\bar x_4+\bar x_1x_2x_3x_4+x_1\bar x_2\bar x_3\bar x_4+x_1\bar x_2x_3\bar x_4+x_1x_2\bar x_3\bar x_4$$

> **Final answer.** $f=\overline{x_1(x_4+x_2x_3)}$ $=\sum m(0\text{–}8,10,12)$, truth table above.
""")

f14, d14 = [0, 2, 8, 9, 10, 15], [1, 3, 6, 7]
Q(KM, "Fall 2025 Final Q1 (= Problem Set 3 Q2)", r"""
Using a Karnaugh map, find the minimum-cost POS form for the function $f$. Clearly identify the prime implicants and the
essential prime implicants. Note: Karnaugh maps must use the formatting included in the datasheet; do not reorder the
$x$ values outside that format. **[5]**
$$f(x_1,x_2,x_3,x_4)=\sum m(0,2,8,9,10,15)+D(1,3,6,7)$$
""", r"""
**Approach.** POS means you circle the **0s**. They aren't listed, so find them: any cell that isn't a 1 and isn't a d.
Here that's **4, 5, 11, 12, 13, 14**. You're allowed to treat a d as a 0 if it helps you make a bigger group.

**Prime implicants (PIs)** are all the groups of 0s that you can't make any bigger. Here there are five:

| Group (cells) | Fixed variables | Sum term |
|---|---|---|
| 4, 5, 12, 13 | $x_2=1,x_3=0$ | $(\bar x_2+x_3)$ |
| 4, 6, 12, 14 | $x_2=1,x_4=0$ | $(\bar x_2+x_4)$ |
| 3, 11 | $x_2=0,x_3=1,x_4=1$ | $(x_2+\bar x_3+\bar x_4)$ |
| 4, 5, 6, 7 | $x_1=0,x_2=1$ | $(x_1+\bar x_2)$ |
| 1, 3, 5, 7 | $x_1=0,x_4=1$ | $(x_1+\bar x_4)$ |

**Essential prime implicants (EPIs)** are the PIs you can't skip, because some 0 is only inside that one group:
- 13 is only in $(\bar x_2+x_3)$
- 14 is only in $(\bar x_2+x_4)$
- 11 is only in $(x_2+\bar x_3+\bar x_4)$

Those three already cover all six 0s, so you don't need the other two.

""" + km("Fall 2025 Q1 — circle the 0s", X4, f14, [("-10-", "x̄2+x3"), ("-1-0", "x̄2+x4"), ("-011", "x2+x̄3+x̄4")],
         dc=d14, target=0) + r"""

> **Final answer.** $f=(\bar x_2+x_3)(\bar x_2+x_4)(x_2+\bar x_3+\bar x_4)$. PIs: the five above. EPIs: these three.
""")

Q(NU, "Problem Set 4 Q2", r"""
Determine the decimal values of the following 2's complement numbers: (a) $1011100111$ (b) $1111111110$
""", r"""
**Approach.** Same place-value row as usual, with one change: in 2's complement the leftmost place counts as **negative**.
These are 10 bits, so the leftmost place is $-512$ instead of $+512$.

**(a)**

| −512 | 256 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |

$-512+128+64+32+4+2+1=-512+231=-281$.

**(b)** $-512+256+128+64+32+16+8+4+2=-512+510=-2$.

**Double-check (a):** to find the size of a negative number, flip all the bits and add 1: $0100011000+1=0100011001=281$, so it's −281 ✓.

> **Final answer.** (a) −281 (b) −2
""")

ops = [("00110110", "01000101", 0, "+"), ("11011111", "10111000", 0, "+"), ("01110101", "11010110", 1, "−"), ("00110110", "00101011", 1, "−")]
parts = []
for k, (a_, b_, m_, sgn) in enumerate(ops):
    t, s_, C_, V_, cs = add_table(a_, b_, m_)
    da, db = tc(a_), tc(b_)
    exp = da + db if m_ == 0 else da - db
    head = f"**({'abcd'[k]})** ${a_}\\ {sgn}\\ {b_}$ → $({da:+d}){sgn}({db:+d})={exp:+d}$. " + (
        "It's an add, so M = 0." if m_ == 0 else f"It's a subtract, so M = 1: flip $B$ to get $B^*={''.join('1' if ch == '0' else '0' for ch in b_)}$, and start with a carry of 1.")
    parts.append(f"{head}\n\n{t}\n\nResult **{s_}** = {tc(s_):+d}. The last two carries are {cs[-2]} and {cs[-1]}, so "
                 + ("they're different: **overflow**. Makes sense, since the real answer {0:+d} doesn't fit in −128…+127.".format(exp)
                    if V_ else "they match: no overflow ✓."))
Q(AD, "Problem Set 4 Q4", r"""
Perform the following operations involving eight-bit 2's complement numbers and indicate whether arithmetic overflow occurs.
Check your answers by converting to decimal sign-and-magnitude representation.

$00110110+01000101\qquad 11011111+10111000\qquad 01110101-11010110\qquad 00110110-00101011$
""", r"""
**Approach.** It's the adder–subtractor column table again, just with 8 rows instead of 4.
- A "+" means M = 0: copy $B$, start with carry 0.
- A "−" means M = 1: flip $B$, start with carry 1.

Overflow is the same test as before: the last two carries are different. To check each answer, read the numbers in decimal
with the place-value row (the leftmost place is −128).

""" + "\n\n".join(parts) + r"""

> **Final answer.** 01111011 (no overflow) · 10010111 (no overflow) · 10011111 (**overflow**) · 00001011 (no overflow)
""")

c1 = mux2("Lecture: 2-to-1 mux, select w1", "w1", "w̄3", ("OR", ["w2", "w3"], "w2+w3"))
c2 = mux4("Lecture: 4-to-1 mux, selects w1 w2", ["w̄3", "w̄3", "w3", "1"], ["w1", "w2"])
fl = lambda w1, w2, w3: (not w1 and not w3) or (w1 and w2) or (w1 and w3)
Q(MX, "Section 6 lecture example (slides 18–19)", r"""
Implement the function $f=\bar w_1\bar w_3+w_1w_2+w_1w_3$ using a 2-to-1 Mux and any other necessary logic.
Then use a 4-to-1 Mux: decompose with respect to $w_1$ and $w_2$.
""", r"""
**Approach.** Plug-in table, twice.
- **2-to-1 mux:** two rows, $w_1=0$ and $w_1=1$.
- **4-to-1 mux:** four rows, one for each $w_1w_2$ (00, 01, 10, 11). After plugging in, only $w_3$ is left, so each input
  ends up being 0, 1, $w_3$ or $\bar w_3$.

**2-to-1 (select $w_1$):**

| $w_1$ | plug in | simplify |
|---|---|---|
| 0 | $1\cdot\bar w_3+0+0$ | $\bar w_3$ |
| 1 | $0+w_2+w_3$ | $w_2+w_3$ |

""" + sim(c1, W3, fl) + r"""

**4-to-1 (selects $w_1w_2$):**

| $w_1w_2$ | plug in | data input |
|---|---|---|
| 00 | $\bar w_3+0+0$ | $\bar w_3$ |
| 01 | $\bar w_3+0+0$ | $\bar w_3$ |
| 10 | $0+0+w_3$ | $w_3$ |
| 11 | $0+1+w_3$ | 1 |

""" + sim(c2, W3, fl) + r"""

> **Final answer.** $f=\bar w_1(\bar w_3)+w_1(w_2+w_3)$; 4-to-1 data inputs $\bar w_3,\bar w_3,w_3,1$.
""")

c = Circ("PS2 Q7: five 2-input LUTs")
L = {}
for name, x, y, tab, ins in [("LUT1", 330, 90, "0001", ["x1", "x2"]), ("LUT2", 330, 230, "0001", ["x1", "x3"]),
                             ("LUT3", 330, 370, "0001", ["x2", "x3"])]:
    L[name] = c.node("BLOCK", x, y, id=name, label=f"{name}: {tab}", inputs=2, pins=["a", "b"])
    for i, lab in enumerate(ins):
        c.wire(c.inp(lab, 150, y - 25 + 50 * i), f"{name}.{i}")
c.node("BLOCK", 560, 160, id="LUT4", label="LUT4: 0111", inputs=2, pins=["a", "b"])
c.wire("LUT1", "LUT4.0", [(450, 90), (450, 150)])
c.wire("LUT2", "LUT4.1", [(450, 230), (450, 170)])
c.node("BLOCK", 780, 260, id="LUT5", label="LUT5: 0111", inputs=2, pins=["a", "b"])
c.wire("LUT4", "LUT5.0", [(680, 160), (680, 250)])
c.wire("LUT3", "LUT5.1", [(680, 370), (680, 270)])
c.out("f", 920, 260, "LUT5")
LUTS5 = c.md()
Q(BL, "Problem Set 2 Q7", r"""
Consider the function $f(x_1,x_2,x_3)=x_1x_2+x_1x_3+x_2x_3$. Show a circuit using 5 two-input lookup-tables (LUTs) to
implement this expression. Give the truth table implemented in each LUT. You do not need to show the wires in the FPGA.
""", r"""
**Approach.** A LUT is a tiny memory that holds a truth table. You give it 2 inputs, it looks up that row and outputs
whatever is stored there. So "give the truth table in each LUT" just means: write its output for inputs 00, 01, 10, 11.

Each LUT only takes 2 inputs, so split the job up: one LUT for each AND term, then two more LUTs to OR them together.

| LUT | Inputs | Does | Stored column (00, 01, 10, 11) |
|---|---|---|---|
| 1 | $x_1,x_2$ | $x_1x_2$ | 0, 0, 0, 1 |
| 2 | $x_1,x_3$ | $x_1x_3$ | 0, 0, 0, 1 |
| 3 | $x_2,x_3$ | $x_2x_3$ | 0, 0, 0, 1 |
| 4 | LUT1, LUT2 | OR | 0, 1, 1, 1 |
| 5 | LUT4, LUT3 | OR | 0, 1, 1, 1 |

""" + LUTS5 + r"""

> **Final answer.** Three AND LUTs (0001) and two OR LUTs (0111), wired as drawn.
""")

# ================================================================== ROUND 4
A(h("Round 4"))

ps2q5 = S(T("x4"), P(T("x1"), T("x2"), T("x3")))
Q(CM, "Problem Set 2 Q5", r"""
Derive a CMOS complex gate for the minimum SOP expression for the logic function
$$f(x_1,x_2,x_3,x_4)=\sum m(0,1,2,4,6,8,10,12,14).$$
""", r"""
**Approach.** Three steps:
1. **K-map** to get the minimum SOP.
2. **Build the bottom half from $\bar f$.** A CMOS gate always outputs the *opposite* of what its bottom half does
   (bottom conducts → $f=0$). So the bottom half has to be $\bar f$. Get $\bar f$ with DeMorgan, then stacked = AND,
   side by side = OR.
3. **Flip it** to get the top half.

**(1)** Every even cell is a 1, and those are exactly the cells with $x_4=0$, so one big group gives $\bar x_4$.
That leaves cell 1, which pairs with cell 0 to give $\bar x_1\bar x_2\bar x_3$.

""" + km("PS2 Q5", X4, [0, 1, 2, 4, 6, 8, 10, 12, 14], [("---0", "x̄4"), ("000-", "x̄1x̄2x̄3")]) + r"""

$$f=\bar x_4+\bar x_1\bar x_2\bar x_3$$

**(2)** DeMorgan: flip every letter and swap + with ·.
$$\bar f=\overline{\bar x_4+\bar x_1\bar x_2\bar x_3}=x_4\cdot(x_1+x_2+x_3)$$
So the bottom half is $x_4$ stacked on top of three side-by-side transistors $x_1$, $x_2$, $x_3$.

**(3)** Flip it for the top half: $x_4$ goes side by side with a stack of $x_1$, $x_2$, $x_3$.

""" + fig(cmos("PS2 Q5 complex gate", ps2q5)) + r"""

Quick check: at 0000 no bottom transistor is ON, so $f=1$ ✓ (cell 0 is a 1). At 1001, the bottom $x_4$ and $x_1$ are both ON,
which reaches ground, so $f=0$ ✓ (cell 9 isn't in the list).

> **Final answer.** Bottom: NMOS $x_4$ in series with ($x_1$ ∥ $x_2$ ∥ $x_3$). Top: PMOS $x_4$ in parallel with a series
> stack $x_1$, $x_2$, $x_3$. 8 transistors.
""")

f20 = [3, 5, 6, 7, 9, 10, 11, 12, 13, 14]
Q(KM, "Problem Set 3 Q4", r"""
Derive a minimum-cost SOP and POS realization of the four-variable function that is equal to 1 if exactly two or three of
its variables are equal to 1; otherwise, it is equal to 0.
""", r"""
**Approach.** First turn the sentence into minterms: go through the rows and count the 1s in each one. Then it's a normal
K-map: circle 1s for SOP, 0s for POS.

**Minterms.**
- Exactly two 1s: 0011, 0101, 0110, 1001, 1010, 1100 → 3, 5, 6, 9, 10, 12
- Exactly three 1s: 0111, 1011, 1101, 1110 → 7, 11, 13, 14

So $f=\sum m(3,5,6,7,9,10,11,12,13,14)$, and the 0s are 0, 1, 2, 4, 8, 15.

**SOP.** Every group of four you try would include a 0, so the best you can do is six pairs. Each pair is a 3-letter term:

""" + km("PS3 Q4 — SOP", X4, f20, [("0-11", "x̄1x3x4"), ("01-1", "x̄1x2x4"), ("011-", "x̄1x2x3"), ("10-1", "x1x̄2x4"),
                                  ("1-10", "x1x3x̄4"), ("110-", "x1x2x̄3")]) + r"""

$f=\bar x_1x_3x_4+\bar x_1x_2x_4+\bar x_1x_2x_3+x_1\bar x_2x_4+x_1x_3\bar x_4+x_1x_2\bar x_3$, cost $6\times(1+3)+(1+6)=31$.

**POS.** The 0s are easier: cell 0 pairs up with each of 1, 2, 4 and 8, and cell 15 stays on its own.

""" + km("PS3 Q4 — POS", X4, f20, [("000-", "x1+x2+x3"), ("00-0", "x1+x2+x4"), ("0-00", "x1+x3+x4"), ("-000", "x2+x3+x4"),
                                  ("1111", "x̄1+x̄2+x̄3+x̄4")], target=0) + r"""

$f=(x_1+x_2+x_3)(x_1+x_2+x_4)(x_1+x_3+x_4)(x_2+x_3+x_4)(\bar x_1+\bar x_2+\bar x_3+\bar x_4)$, cost $4\times4+5+(1+5)=27$.

> **Final answer.** SOP above (cost 31); POS above (cost 27) — the POS is cheaper.
""")

Q(NU, "Problem Set 4 Q3", r"""
Convert the decimal numbers 73, 1906, and −95 into signed 12-bit numbers in the following representations:
(a) Sign and magnitude (b) 1's complement (c) 2's complement
""", r"""
**Approach.** Always start by writing the **positive** version in 12 bits, using the place-value row
(2048 1024 512 256 128 64 32 16 8 4 2 1).

A positive number looks the same in all three forms, so you're done with those. For a negative number, start from the
positive pattern and then:
- **sign and magnitude:** flip only the leftmost bit
- **1's complement:** flip every bit
- **2's complement:** flip every bit, then add 1

**73** $=64+8+1$ → 0000 0100 1001 (all three forms).

**1906** $=1024+512+256+64+32+16+2$ → 0111 0111 0010 (all three forms).

**−95.** $+95=64+16+8+4+2+1$ → 0000 0101 1111.

| Form | Rule | −95 |
|---|---|---|
| Sign and magnitude | flip the leftmost bit | 1000 0101 1111 |
| 1's complement | flip all | 1111 1010 0000 |
| 2's complement | flip all, +1 | 1111 1010 0001 |

**Double-check the 2's complement** by reading it back (leftmost place is −2048): $-2048+1024+512+256+128+32+1=-95$ ✓.

> **Final answer.** 73 = 000001001001 and 1906 = 011101110010 in all three; −95 = 100001011111 / 111110100000 / 111110100001.
""")

c = Circ("Fig 5.5: full adder from 2 half-adders")
X1 = c.node("XOR", 250, 90, label="x⊕y")
c.wire(c.inp("x", 90, 65), X1 + ".0")
c.wire(c.inp("y", 90, 115), X1 + ".1")
A1 = c.node("AND", 250, 330, label="xy")
c.wire(c.inp("x", 90, 305), A1 + ".0")
c.wire(c.inp("y", 90, 355), A1 + ".1")
X2 = c.node("XOR", 460, 110, label="s")
c.wire(c.inp("c", 330, 60), X2 + ".0")
c.wire(X1, X2 + ".1", [(355, 90), (355, 120)])
A2 = c.node("AND", 460, 210, label="(x⊕y)c")
c.wire(X1, A2 + ".0", [(355, 90), (355, 200)])
c.wire(c.inp("c", 330, 270), A2 + ".1")
O = c.node("OR", 640, 260, label="carry")
c.wire(A2, O + ".0", [(560, 210), (560, 250)])
c.wire(A1, O + ".1", [(580, 330), (580, 270)])
c.out("s", 640, 110, X2)
c.out("cout", 770, 260, O)
FA_FIG = c
CHECKS.append((c.spec(), ["x", "y", "c"], lambda x, y, c: (x + y + c) % 2, "s"))
CHECKS.append((c.spec(), ["x", "y", "c"], lambda x, y, c: (x + y + c) // 2, "cout"))
fa_rows = "\n".join(
    f"| {c_} | {x} | {y} | {x ^ y} | {x & y} | {x ^ y ^ c_} | {(x ^ y) & c_} | {(x & y) | ((x ^ y) & c_)} | {x + y + c_} → {(x + y + c_) // 2}{(x + y + c_) % 2} |"
    for c_, x, y in itertools.product([0, 1], repeat=3))
Q(AD, "Problem Set 4 Q5", r"""
Prove that the circuit in Figure 5.5 of textbook implements the full-adder specified in Figure 5.4a.

""" + FA_FIG.md() + r"""

*Figure 5.5: two half-adders and an OR gate. Figure 5.4a: the full-adder truth table ($c_i,x_i,y_i$ → $c_{i+1},s_i$).*
""", r"""
**Approach.** A full adder is just **one row of your column table**: it adds three bits and gives back the answer as two
bits, CS. So to prove the circuit is a full adder, try all 8 input combinations, work out every wire, and check the outputs
always match CS.

Here's what each wire carries, left to right:
- first half-adder: $x\oplus y$ and $xy$
- second half-adder: $s=(x\oplus y)\oplus c$ and $(x\oplus y)c$
- the OR gate: $c_{i+1}=xy+(x\oplus y)c$

| $c$ | $x$ | $y$ | $x\oplus y$ | $xy$ | $s$ | $(x\oplus y)c$ | $c_{i+1}$ | Total → CS |
|---|---|---|---|---|---|---|---|---|
""" + fa_rows + r"""

In every row, the circuit's carry and sum match the CS column. ∎

> **Final answer.** Figure 5.5 matches the full-adder table in all 8 rows, so it is a full adder.

**Takeaway.** Whenever you see "full adder", think "add 3 bits and write the answer as CS". It's the same thing you do in
every row of the adder table.
""")

Q(MX, "Problem Set 5 Q4", r"""
Consider the function $f=\bar w_2+w_1\bar w_3+w_1w_3$. Show how repeated application of Shannon's expansion can be used to
derive the minterms of $f$.
""", r"""
**Approach.** Plug in one variable at a time. Each time, every piece splits into a "this variable is 0" part and a
"this variable is 1" part. Keep going until every piece is just 0 or 1. The pieces that are 1 are your minterms.

**Split on $w_1$:** with $w_1=0$ you're left with $\bar w_2$. With $w_1=1$ you get $\bar w_2+\bar w_3+w_3$, and since
$\bar w_3+w_3=1$, that whole thing is 1.
$$f=\bar w_1(\bar w_2)+w_1(1)$$

**Split each part on $w_2$:** $\bar w_2$ is 1 when $w_2=0$ and 0 when $w_2=1$. The 1 just stays 1 either way.
$$f=\bar w_1\bar w_2(1)+\bar w_1w_2(0)+w_1\bar w_2(1)+w_1w_2(1)$$

**Split on $w_3$:** the 0 term disappears, and each remaining 1 turns into $\bar w_3+w_3$:
$$f=\bar w_1\bar w_2\bar w_3+\bar w_1\bar w_2w_3+w_1\bar w_2\bar w_3+w_1\bar w_2w_3+w_1w_2\bar w_3+w_1w_2w_3$$

> **Final answer.** $f=\sum m(0,1,4,5,6,7)$.
""")

c = Circ("PS5 Q5: two 2-input LUTs")
c.node("BLOCK", 330, 120, id="LUT1", label="LUT1: 0001", inputs=2, pins=["a", "b"])
c.wire(c.inp("w1", 150, 95), "LUT1.0")
c.wire(c.inp("w3", 150, 145), "LUT1.1")
c.node("BLOCK", 560, 170, id="LUT2", label="LUT2: 1001", inputs=2, pins=["a", "b"])
c.wire("LUT1", "LUT2.0", [(450, 120), (450, 160)])
c.wire(c.inp("w2", 380, 230), "LUT2.1", [(470, 230), (470, 180)])
c.out("f", 700, 170, "LUT2")
Q(BL, "Problem Set 5 Q5", r"""
Consider the function $f=\bar w_1\bar w_2+\bar w_2\bar w_3+w_1w_2w_3$. Give a circuit that implements $f$ using the minimal
number of two-input LUTs. Show the truth table implemented inside each LUT.
""", r"""
**Approach.** $f$ has three inputs, but each LUT can only take two, so you need to break $f$ into 2-input pieces.
Use the plug-in table on the variable that shows up in every term, $w_2$:

| $w_2$ | plug in | simplify |
|---|---|---|
| 0 | $\bar w_1+\bar w_3+0$ | $\bar w_1+\bar w_3=\overline{w_1w_3}$ |
| 1 | $0+0+w_1w_3$ | $w_1w_3$ |

Look at the two answers: one is $w_1w_3$ and the other is the exact opposite, $\overline{w_1w_3}$. Call $g=w_1w_3$. Then
$f=\bar w_2\,\bar g+w_2\,g$, which is 1 whenever $w_2$ and $g$ are the same. That's an XNOR of $w_2$ and $g$.
(The lecture's 3-input LUT example uses the same trick.)

| LUT | Inputs | Does | Stored column (00, 01, 10, 11) |
|---|---|---|---|
| 1 | $w_1,w_3$ | $g=w_1w_3$ | 0, 0, 0, 1 |
| 2 | $g,w_2$ | XNOR | 1, 0, 0, 1 |

""" + c.md() + r"""

You can't do it with one LUT because $f$ has 3 inputs, so **2 is the minimum**.

> **Final answer.** $f=w_2\odot(w_1w_3)$: LUT1 = AND (0001), LUT2 = XNOR (1001).
""")
CHECKS.append((c.spec(), W3, lambda w1, w2, w3: (not w1 and not w2) or (not w2 and not w3) or (w1 and w2 and w3), "f"))

# ================================================================== ROUND 5
A(h("Round 5"))

Q(CM, "Problem Set 2 Q1", r"""
Consider the circuit shown below. Show the truth table for the logic function $f$. If each gate in the circuit is implemented
as a CMOS gate, how many transistors are needed?

*Circuit: inputs $x_1,x_2,x_3$ each go through a NOT gate so both forms are available. Four 3-input AND gates make
$\bar x_1\bar x_2x_3$, $\bar x_1x_2\bar x_3$, $x_1\bar x_2\bar x_3$, $x_1x_2x_3$, and a 4-input OR gate combines them into $f$.*
""", r"""
**Approach.** Two separate jobs.
- **Truth table:** $f=1$ exactly on the rows that match one of the four AND terms, and 0 everywhere else.
- **Transistor count:** CMOS can only build NAND, NOR and NOT directly. Each gate input costs 2 transistors (one on top,
  one on the bottom). An AND or OR is a NAND or NOR with a NOT stuck on the end, so it costs 2 more.

| Gate | Built as | Transistors |
|---|---|---|
| NOT | itself | 2 |
| $n$-input NAND / NOR | itself | $2n$ |
| $n$-input AND / OR | NAND / NOR + NOT | $2n+2$ |

**Truth table.** The four terms match rows 001, 010, 100 and 111. Those are the rows with an odd number of 1s, so this is
a 3-input XOR:

| $x_1x_2x_3$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| $f$ | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

**Count.**
- 3 NOTs × 2 = 6
- 4 three-input ANDs × (6 + 2) = 32
- 1 four-input OR × (8 + 2) = 10

Total: **48**.

> **Final answer.** $f=x_1\oplus x_2\oplus x_3$ (table above); 48 transistors.
""")

f26, d26 = [0, 2, 4, 6, 7, 9], [10, 11]
g26, e26 = [2, 4, 9, 10, 15], [0, 13, 14]
Q(KM, "Problem Set 3 Q5", r"""
A circuit with two outputs has to implement the following functions:
$$f(x_1,\dots,x_4)=\sum m(0,2,4,6,7,9)+D(10,11)\qquad g(x_1,\dots,x_4)=\sum m(2,4,9,10,15)+D(0,13,14)$$
Design the minimum-cost circuit and compare its cost with the combined costs of two circuits that implement $f$ and $g$
separately. Assume that the input variables are available in both uncomplemented and complemented forms.
""", r"""
**Approach.** Two steps.
1. Minimize $f$ and $g$ on their own with K-maps, and add up the two costs.
2. Look for AND terms that **both** outputs can use. A shared AND gate only gets paid for once. This means a smaller group
   can sometimes win, if the other output can reuse it.

**(1) Separately.**
- $f=\bar x_1\bar x_4+\bar x_1x_2x_3+x_1\bar x_2x_4$: three ANDs (3 + 4 + 4) plus a 3-input OR (4) = **15**
- $g=\bar x_1\bar x_3\bar x_4+x_1\bar x_3x_4+\bar x_2x_3\bar x_4+x_1x_2x_4$: four 3-input ANDs (16) plus a 4-input OR (5) = **21**

Total: **36**.

**(2) Shared.** Look for cells that are 1 (or d) in **both** maps:
- Cell 9 is a 1 in both. Cover it with the single cell $x_1\bar x_2\bar x_3x_4$ and both outputs can use that gate.
- Cells 0 and 4 work in both, so both can use $\bar x_1\bar x_3\bar x_4$.
- Cells 2 and 10 work in both, so both can use $\bar x_2x_3\bar x_4$.

""" + km("PS3 Q5 — f (shared terms)", X4, f26, [("1001", "x1x̄2x̄3x4"), ("011-", "x̄1x2x3"), ("0-00", "x̄1x̄3x̄4"),
                                              ("-010", "x̄2x3x̄4")], dc=d26) + "\n\n" + km(
    "PS3 Q5 — g (shared terms)", X4, g26, [("1001", "x1x̄2x̄3x4"), ("111-", "x1x2x3"), ("0-00", "x̄1x̄3x̄4"), ("-010", "x̄2x3x̄4")],
    dc=e26) + r"""

$f=x_1\bar x_2\bar x_3x_4+\bar x_1x_2x_3+\bar x_1\bar x_3\bar x_4+\bar x_2x_3\bar x_4$

$g=x_1\bar x_2\bar x_3x_4+x_1x_2x_3+\bar x_1\bar x_3\bar x_4+\bar x_2x_3\bar x_4$

| AND gate | Cost (1 + inputs) | Used by |
|---|---|---|
| $x_1\bar x_2\bar x_3x_4$ | 5 | f, g |
| $\bar x_1\bar x_3\bar x_4$ | 4 | f, g |
| $\bar x_2x_3\bar x_4$ | 4 | f, g |
| $\bar x_1x_2x_3$ | 4 | f |
| $x_1x_2x_3$ | 4 | g |
| two OR4 | 2 × 5 | |

Total: $21+10=$ **31**.

> **Final answer.** Shared circuit cost 31 vs 36 for two separate circuits (saves 5).
""")

Q(NU, "Fall 2025 Midterm Q2", r"""
(a) Convert the decimal number 14.3125 to binary. (b) Find the binary equivalent of 2/3 to four fractional places, convert it
back to decimal, and find how close it is to 2/3.
""", r"""
**Approach.** Do the two sides of the point separately.
- **Whole part:** place-value row, like always.
- **Fraction part:** keep **multiplying by 2**. Each time, the digit in front of the point (0 or 1) is your next bit.
  Then drop it and keep going with just the fraction.

**(a)** $14=8+4+2$ → 1110. Now the fraction:

| × 2 | result | bit |
|---|---|---|
| 0.3125 | 0.625 | 0 |
| 0.625 | 1.25 | 1 |
| 0.25 | 0.5 | 0 |
| 0.5 | 1.0 | 1 |

So $14.3125=1110.0101_2$.

**(b)** Same doubling trick, but stop after four bits:

| × 2 | result | bit |
|---|---|---|
| 2/3 | 4/3 = 1.333 | 1 |
| 1/3 | 2/3 = 0.667 | 0 |
| 2/3 | 1.333 | 1 |
| 1/3 | 0.667 | 0 |

So $2/3\approx0.1010_2$.
To go back to decimal, the places after the point are 1/2, 1/4, 1/8, 1/16: $1/2+1/8=0.625$.
That's off by $2/3-0.625=1/24\approx0.0417$.

> **Final answer.** (a) 1110.0101 (b) 0.1010₂ = 0.625, off by 1/24 ≈ 0.0417.
""")

c = Circ("PS4 Q11: count the 1s in 6 bits")
for name, y, labs in [("FA1", 120, ["x1", "x2", "x3"]), ("FA2", 330, ["x4", "x5", "x6"])]:
    c.node("BLOCK", 260, y, id=name, label=f"FA {name[-1]}", inputs=3, outputs=2, pins=labs, outlabels=["sum", "carry"])
    for i in range(3):
        c.wire(c.inp(" ", 180, y - 20 + 20 * i), f"{name}.{i}")
c.node("BLOCK", 600, 170, id="FA3", label="FA 3 (bit 0)", inputs=3, outputs=2, pins=["", "", ""], outlabels=["sum", "carry"])
c.node("BLOCK", 600, 300, id="FA4", label="FA 4 (bit 1)", inputs=3, outputs=2, pins=["", "", ""], outlabels=["sum", "carry"])
c.wire(c.inp("0", 470, 90), "FA3.0", [(520, 90), (520, 150)])
c.wire("FA1.out0", "FA3.1", [(500, 110), (500, 170)])
c.wire("FA2.out0", "FA3.2", [(440, 320), (440, 190)])
c.wire("FA3.out1", "FA4.0", [(665, 180), (665, 235), (540, 235), (540, 280)])
c.wire("FA1.out1", "FA4.1", [(470, 130), (470, 300)])
c.wire("FA2.out1", "FA4.2", [(490, 340), (490, 320)])
c.out("n0", 780, 160, "FA3.out0")
c.out("n1", 780, 260, "FA4.out0", [(700, 290), (700, 260)])
c.out("n2", 780, 350, "FA4.out1", [(700, 310), (700, 350)])
COUNT6 = c
Q(AD, "Problem Set 4 Q10 + Q11", r"""
Suppose that we want to determine how many of the bits in a three-bit unsigned number are equal to 1. Design the simplest
circuit that can accomplish this task. Then repeat for a six-bit unsigned number.
""", r"""
**Approach.** Here's the trick: counting the 1s is the same as **adding the bits**. Three bits add up to 0–3, and you
write that as two bits. That's exactly the "Total → CS" step in your adder table, and the circuit that does it is a
**full adder**.

**3 bits.** One full adder with inputs $x_1,x_2,x_3$. Its carry is the 2s digit of the count and its sum is the 1s digit.
For example, 101 has Total 2, so CS = 10, which is binary for "two 1s" ✓.

**6 bits.** Count each half with its own full adder, then add the two counts together with the column table:
- FA1 counts $x_1x_2x_3$ and gives $c_1s_1$. FA2 counts $x_4x_5x_6$ and gives $c_2s_2$.
- **Bit 0:** add $s_1+s_2$ (no carry in yet). FA3 does this and gives $n_0$ plus a carry $k$.
- **Bit 1:** add $c_1+c_2+k$. FA4 does this and gives $n_1$ and $n_2$.

The count can be at most 6 = 110, so 3 output bits are enough.

""" + COUNT6.md() + r"""

Quick check with 110111. The halves are 110 (two 1s) and 111 (three 1s), so FA1 gives 10 and FA2 gives 11.
- Bit 0: 0 + 1 = 1 → CS = 01, so $n_0=1$ and $k=0$.
- Bit 1: 1 + 1 + 0 = 2 → CS = 10, so $n_1=0$ and $n_2=1$.

Answer 101 = 5 ✓.

> **Final answer.** 3 bits: one full adder. 6 bits: four full adders as drawn (the one with a 0 input could be a half adder).
""")
CHECKS.append((COUNT6.spec(), ["x1", "x2", "x3", "x4", "x5", "x6"], None, "count"))

c1 = mux2("F25 Q4(b): select w1", "w1", ("AND", ["w2", "w3"], "w2w3"), ("OR", ["w2", "w3"], "w2+w3"))
c2 = mux4("F25 Q4(c): selects w2 w3", ["0", "w1", "w1", "1"], ["w2", "w3"])
maj = lambda w1, w2, w3: w1 + w2 + w3 >= 2
Q(MX, "Fall 2025 Final Q4", r"""
For the function $f(w_1,w_2,w_3)=w_1w_2+w_1w_3+w_2w_3$,

a. Use Shannon's decomposition with respect to all of its inputs $(w_1,w_2,w_3)$. That is, give the result of
$f=\bar w_1f_{\bar w_1}+w_1f_{w_1}$, $f=\bar w_2f_{\bar w_2}+w_2f_{w_2}$, and $f=\bar w_3f_{\bar w_3}+w_3f_{w_3}$. **[4]**

b. Realize the circuit using a 2-to-1 multiplexer and other necessary gates. Use the decomposition of your choice. **[4]**

c. Realize the circuit using a 4-to-1 multiplexer. **[4]**
""", r"""
**Approach.** It's the plug-in table for all three parts:
- **(a)** three small tables, one for each variable
- **(b)** take any one of them and build it with a 2-to-1 mux
- **(c)** one table with two select variables

**(a)** Plug in $w_1$:

| $w_1$ | plug in | simplify |
|---|---|---|
| 0 | $0+0+w_2w_3$ | $w_2w_3$ |
| 1 | $w_2+w_3+w_2w_3$ | $w_2+w_3$ (absorption, 13a) |

You don't need to redo the work for $w_2$ and $w_3$. If you swap any two variables, $f$ stays the same, so the other two
expansions follow the same pattern:
$$f=\bar w_1(w_2w_3)+w_1(w_2+w_3)\qquad f=\bar w_2(w_1w_3)+w_2(w_1+w_3)\qquad f=\bar w_3(w_1w_2)+w_3(w_1+w_2)$$

**(b)** Take the $w_1$ one. $w_1$ is the select, input 0 gets an AND of $w_2,w_3$, and input 1 gets an OR of $w_2,w_3$.

""" + sim(c1, W3, maj) + r"""

**(c)** Use $w_2w_3$ as the selects. After plugging in, only $w_1$ is left:

| $w_2w_3$ | plug in | data input |
|---|---|---|
| 00 | $0+0+0$ | 0 |
| 01 | $0+w_1+0$ | $w_1$ |
| 10 | $w_1+0+0$ | $w_1$ |
| 11 | $w_1+w_1+1$ | 1 |

""" + sim(c2, W3, maj) + r"""

> **Final answer.** (a) the three expansions above; (b) mux on $w_1$ with $w_2w_3$ and $w_2+w_3$; (c) 4-to-1 with selects
> $w_2w_3$ and data $0,w_1,w_1,1$.
""")

c = Circ("PS5 Q10: left/right shifter")
SH = {"y3": ["w3", "w2", "0", "0"], "y2": ["w2", "w1", "w3", "0"], "y1": ["w1", "w0", "w2", "0"], "y0": ["w0", "0", "w1", "0"]}
for k, (out, data) in enumerate(SH.items()):
    mux4_unit(c, 540 * (k % 2), 310 * (k // 2), data, ["Right", "Left"], out)
LR = c
CHECKS.append((c.spec(), ["w3", "w2", "w1", "w0", "Right", "Left"], None, "lr"))
Q(BL, "Problem Set 5 Q10", r"""
Design a shifter circuit, similar to the one in Figure 6.55 of textbook, which can shift a four-bit input vector,
$W=w_3w_2w_1w_0$, one bit-position to the right when the control signal Right is equal to 1, and one bit-position to the left
when the control signal Left is equal to 1. When Right = Left = 0, the output of the circuit should be the same as the input
vector. Assume that the condition Right = Left = 1 will never occur.
""", r"""
**Approach.** This is Fall 2025 Q3 again, except now each output has **three** options (keep, left, right). A 2-to-1 mux
only has two inputs, so use a 4-to-1 mux per output, with Right and Left as the selects. For each output:
- **00 (keep):** its own bit
- **01 (Left):** the bit to its right moves into it
- **10 (Right):** the bit to its left moves into it
- **11:** never happens, so just connect 0

Anything shifted in from outside the 4 bits is 0.

| Output | 00 (keep) | 01 (Left) | 10 (Right) | 11 |
|---|---|---|---|---|
| $y_3$ | $w_3$ | $w_2$ | 0 | 0 |
| $y_2$ | $w_2$ | $w_1$ | $w_3$ | 0 |
| $y_1$ | $w_1$ | $w_0$ | $w_2$ | 0 |
| $y_0$ | $w_0$ | 0 | $w_1$ | 0 |

Quick check: Left gives $Y=w_2w_1w_0\,0$ ✓ and Right gives $Y=0\,w_3w_2w_1$ ✓.

""" + LR.md() + r"""

> **Final answer.** Four 4-to-1 muxes (selects Right, Left) with the inputs in the table.
""")

# ================================================================== ROUND 6
A(h("Round 6"))

c = three_mux("PS2 Q8: gate-array cell", ("in1 = 0", "in2 = 0", "in3 = 0"), ("in4 = x2", "in5 = 1", "in6 = x1"),
              "in7 = x3", labels=("upper mux", "lower mux", "final mux"), out="out")
Q(CM, "Problem Set 2 Q8", r"""
Assume that a gate array contains the type of logic cell depicted in the following figure. The inputs
$in_1,in_2,\ldots,in_7$ can be connected to either 1, 0, or any logic signal. Show how the logic cell can be used to realize
$$f=x_1x_3+x_2x_3.$$

*Logic cell: two first-stage 2-to-1 multiplexers feed a third 2-to-1 multiplexer. The upper mux has inputs $in_1,in_2$ and
select $in_3$; the lower has inputs $in_4,in_5$ and select $in_6$; the final mux is selected by $in_7$.*
""", r"""
**Approach.** The cell is just three 2-to-1 muxes. Work backwards with the plug-in table: first decide what the final mux
needs, then make the two first-stage muxes produce that.

**Final mux.** Factor first: $f=x_3(x_1+x_2)$. Since $x_3$ is in front of everything, use it as the select:

| $x_3$ | $f$ |
|---|---|
| 0 | 0 → from the upper mux |
| 1 | $x_1+x_2$ → from the lower mux |

**Upper mux** has to output 0. Tie both of its inputs to 0, so $in_1=in_2=0$. Its select doesn't matter then, so make it 0 too.

**Lower mux** has to output $x_1+x_2$. Plug-in table on $x_1$: if $x_1=0$ you get $x_2$, and if $x_1=1$ you get 1.
So $in_4=x_2$, $in_5=1$ and the select $in_6=x_1$.

""" + sim(c, X3, lambda x1, x2, x3: (x1 and x3) or (x2 and x3), "out") + r"""

> **Final answer.** $in_1=in_2=in_3=0$, $in_4=x_2$, $in_5=1$, $in_6=x_1$, $in_7=x_3$.
""")

c = Circ("PS3 Q10: 2-input NANDs only")
n1 = c.node("NAND", 250, 85, label="NOT(x2x4)")
c.wire(c.inp("x2", 90, 60), n1 + ".0")
c.wire(c.inp("x4", 90, 110), n1 + ".1")
n2 = c.node("NAND", 250, 225, label="NOT(x1x3)")
c.wire(c.inp("x1", 90, 200), n2 + ".0")
c.wire(c.inp("x3", 90, 250), n2 + ".1")
n3 = c.node("NAND", 420, 155, label="NOT f")
c.wire(n1, n3 + ".0", [(340, 85), (340, 145)])
c.wire(n2, n3 + ".1", [(340, 225), (340, 165)])
n4 = c.node("NAND", 580, 155, label="f")
c.wire(n3, n4 + ".0")
c.wire(n3, n4 + ".1")
c.out("f", 700, 155, n4)
f32 = [0, 1, 2, 3, 4, 6, 8, 9, 12]
Q(KM, "Problem Set 3 Q10", r"""
Find the minimum-cost circuit consisting of only two-input NAND gates for the function
$$f(x_1,x_2,x_3,x_4)=\sum m(0,1,2,3,4,6,8,9,12).$$
Assume that the input variables are available in both uncomplemented and complemented forms. Hint: Consider the complement
of the function.
""", r"""
**Approach.** If you circle the 1s, you need four 2-letter terms ($\bar x_1\bar x_2+\bar x_3\bar x_4+\bar x_2\bar x_3+\bar x_1\bar x_4$),
which is a lot of gates. So do what the hint says: circle the **0s** to get $\bar f$, then turn that into NANDs.

The 0s are 5, 7, 10, 11, 13, 14, 15, and two groups of four cover all of them:

""" + km("PS3 Q10 — the 0s give f̄", X4, f32, [("-1-1", "x2x4"), ("1-1-", "x1x3")], target=0) + r"""

$$\bar f=x_2x_4+x_1x_3\quad\Rightarrow\quad f=\overline{x_2x_4+x_1x_3}=\overline{x_2x_4}\cdot\overline{x_1x_3}$$

So $f$ is an AND of two NANDs. To make an AND out of NANDs, use a NAND followed by a NOT. And a NOT is just a NAND with
both inputs tied together:
1. $a=$ NAND($x_2,x_4$), $b=$ NAND($x_1,x_3$)
2. $\bar f=$ NAND($a,b$)
3. $f=$ NAND($\bar f,\bar f$)

""" + sim(c, X4, lambda x1, x2, x3, x4: 8 * x1 + 4 * x2 + 2 * x3 + x4 in f32) + r"""

> **Final answer.** 4 two-input NAND gates as drawn.
""")

c = Circ("PS4 Q8: 4-bit hierarchical CLA")
c.node("BLOCK", 300, 150, id="B0", label="2-bit block 0", inputs=5, outputs=4, pins=["x1", "x0", "y1", "y0", "c0"],
       outlabels=["s1", "s0", "G0", "P0"])
c.node("BLOCK", 300, 400, id="B1", label="2-bit block 1", inputs=5, outputs=4, pins=["x3", "x2", "y3", "y2", "c2"],
       outlabels=["s3", "s2", "G1", "P1"])
c.node("BLOCK", 650, 280, id="LA", label="2nd-level lookahead", inputs=5, outputs=2, pins=["c0", "G0", "P0", "G1", "P1"],
       outlabels=["c4", "c2"])
for blk, y in (("B0", 150), ("B1", 400)):
    for i in range(4):
        c.wire(c.inp(" ", 204, y - 40 + 20 * i), f"{blk}.{i}")
c0 = c.inp("c0", 90, 70)
c.wire(c0, "B0.4", [(150, 70), (150, 190)])
c.wire(c0, "LA.0", [(560, 70), (560, 240)])
c.wire("B0.out2", "LA.1", [(470, 160), (470, 260)])
c.wire("B0.out3", "LA.2", [(450, 180), (450, 280)])
c.wire("B1.out2", "LA.3", [(450, 410), (450, 300)])
c.wire("B1.out3", "LA.4", [(470, 430), (470, 320)])
c.wire("LA.out1", "B1.4", [(720, 290), (720, 490), (225, 490), (225, 440)])
c.out("c4", 800, 270, "LA.out0")
CLA = c.md()
Q(AD, "Problem Set 4 Q8 (+ Section 5 lecture, slides 33–41)", r"""
Show the complete circuit for a four-bit hierarchical carry-lookahead adder, built using 2 two-bit blocks.
""", r"""
**Approach.** The problem with a normal adder is that each bit has to wait for the carry from the bit before it.
Carry-lookahead fixes that by writing every carry straight in terms of the inputs. Start from the full-adder carry and
give its two parts names:
$$c_{i+1}=x_iy_i+(x_i+y_i)c_i=g_i+p_ic_i$$
- **Generate**, $g_i=x_iy_i$: if it's 1, this bit makes a carry on its own.
- **Propagate**, $p_i=x_i+y_i$: if it's 1, this bit passes along any carry that comes in.

**Inside each 2-bit block**, don't wait for $c_1$. Plug its formula into $c_2$ instead:
$$c_1=g_0+p_0c_0,\qquad c_2=g_1+p_1g_0+p_1p_0c_0$$
That carry-out looks like "something + something × carry in", just like one bit did. So each block reports its own
generate $G$ and propagate $P$:
$$G_0=g_1+p_1g_0,\quad P_0=p_1p_0\qquad G_1=g_3+p_3g_2,\quad P_1=p_3p_2$$

**Second level.** Now do the exact same trick one level up, treating each block like one big bit:
$$c_2=G_0+P_0c_0,\qquad c_4=G_1+P_1G_0+P_1P_0c_0$$
Block 1 gets $c_2$ as its carry in, and inside it $c_3=g_2+p_2c_2$. The sums don't change: $s_i=x_i\oplus y_i\oplus c_i$.

""" + CLA + r"""

**Quick check** with $X=1011$, $Y=0110$, $c_0=0$. For bits 3…0, $g=(0,0,1,0)$ and $p=(1,1,1,1)$.
- $G_0=g_1+p_1g_0=1$, so $c_2=1$.
- $G_1=g_3+p_3g_2=0$ and $P_1=1$, so $c_4=0+1\cdot1+0=1$.

That matches $11+6=17=1\,0001$ ✓.

> **Final answer.** The equations above, wired as drawn: two 2-bit lookahead blocks giving $G_j,P_j$ and a second-level
> lookahead giving $c_2$ and $c_4$.
""")

c = Circ("PS4 Q12: 4-bit equality")
for i in range(4):
    y = 80 + 90 * i
    x = c.node("XNOR", 260, y, id=f"E{3 - i}", label=f"a{3 - i} = b{3 - i}?")
    c.wire(c.inp(f"a{3 - i}", 90, y - 22), x + ".0")
    c.wire(c.inp(f"b{3 - i}", 90, y + 22), x + ".1")
c.node("AND", 480, 215, id="AND", inputs=4, label="all equal?")
for i, (vx, py) in enumerate([(410, 185), (390, 205), (390, 225), (410, 245)]):
    c.wire(f"E{3 - i}", f"AND.{i}", [(vx, 80 + 90 * i), (vx, py)])
c.out("e", 600, 215, "AND")
CHECKS.append((c.spec(), ["a3", "a2", "a1", "a0", "b3", "b2", "b1", "b0"],
               lambda a3, a2, a1, a0, b3, b2, b1, b0: (a3, a2, a1, a0) == (b3, b2, b1, b0), "e"))
Q(AD, "Problem Set 4 Q12", r"""
Design the simplest circuit that determines whether 2 four-bit numbers are equal.
""", r"""
**Approach.** Two numbers are equal when **every** pair of bits matches. Checking if two bits match is exactly what an
XNOR does (it's 1 for 00 and 11). So put an XNOR on each pair, then AND all four together.
$$e=(a_3\odot b_3)(a_2\odot b_2)(a_1\odot b_1)(a_0\odot b_0)$$

""" + c.md() + r"""

> **Final answer.** Four XNOR gates into one 4-input AND.
""")

c = three_mux("Lecture: majority with 2-to-1 muxes", ("0", "w3", "w2"), ("w3", "1", "w2"), "w1", labels=("g", "h", "f"))
Q(MX, "Section 6 lecture example (slide 20)", r"""
Implement the 3-input majority function using 2-to-1 Muxes: $f=w_1w_2+w_1w_3+w_2w_3$.
""", r"""
**Approach.** You're only allowed muxes, so even the AND and OR from Fall 2025 Q4 have to become muxes. Use the plug-in
table twice: once on $w_1$ for the last mux, then on $w_2$ to build each of its inputs.

**Split on $w_1$** (same as Fall 2025 Q4a): when $w_1=0$ you need $g=w_2w_3$, and when $w_1=1$ you need $h=w_2+w_3$.

**Split $g$ and $h$ on $w_2$:**

| | $w_2=0$ | $w_2=1$ |
|---|---|---|
| $g=w_2w_3$ | 0 | $w_3$ |
| $h=w_2+w_3$ | $w_3$ | 1 |

So:
- $g$ is a mux with select $w_2$ and inputs 0, $w_3$
- $h$ is a mux with select $w_2$ and inputs $w_3$, 1
- $f$ is a mux with select $w_1$ and inputs $g$, $h$

""" + sim(c, W3, maj) + r"""

> **Final answer.** Three 2-to-1 muxes as drawn, no other gates.
""")

Q(BL, "Problem Set 2 Q6", r"""
Using the style of drawing in Figure 3.66 of the textbook, draw a picture of a PLA programmed to implement
$$f(x_1,x_2,x_3)=\sum m(1,2,4,7).$$
The PLA should have inputs $x_1,x_2,x_3$; product terms $P_1,P_2,P_3,P_4$; and outputs $f_1,f_2$.
""", r"""
**Approach.** A PLA is a grid with two halves:
- **AND plane:** each horizontal line $P_k$ is an AND of whichever input lines you connect to it.
- **OR plane:** each output is an OR of whichever $P$ lines you connect to it.

Every input shows up twice, as $x_i$ and as $\bar x_i$. "Programming" the PLA just means picking which crosspoints to
connect, and you mark those with ×.

**Product terms.** None of the 1s can be grouped (it's the 3-input XOR again), so each $P$ is one minterm:
$P_1=\bar x_1\bar x_2x_3$, $P_2=\bar x_1x_2\bar x_3$, $P_3=x_1\bar x_2\bar x_3$, $P_4=x_1x_2x_3$. Then $f_1=P_1+P_2+P_3+P_4$.
You don't need $f_2$, so it gets no ×s.

| | $x_1$ | $\bar x_1$ | $x_2$ | $\bar x_2$ | $x_3$ | $\bar x_3$ | ‖ | $f_1$ | $f_2$ |
|---|---|---|---|---|---|---|---|---|---|
| $P_1$ | | × | | × | × | | ‖ | × | |
| $P_2$ | | × | × | | | × | ‖ | × | |
| $P_3$ | × | | | × | | × | ‖ | × | |
| $P_4$ | × | | × | | × | | ‖ | × | |

To draw it:
1. Six vertical input lines on the left.
2. Four horizontal $P$ lines across them, each ending in an AND. Put an × wherever the table has one.
3. Two vertical output lines $f_1,f_2$ crossing the $P$ lines, each ending in an OR. Again, × where the table says.

> **Final answer.** The crosspoint table above; $f_1=f$, $f_2$ unused.
""")

# ================================================================== end
A(h("Before the exam"))
A(ul([
    "**Last year's paper, in order:** Q14 (K-map POS) · Q3 (number table) · Q12 (right shifter) · Q29 (Shannon + muxes) · "
    "Q1 (CMOS T-table) · Q4 + Q10 (adder–subtractor). About 75 minutes.",
    "**If a question looks new**, it's still one of the five methods at the top. Figure out which one, then do its table.",
    "**Left out on purpose** (not in PS1–5, or not the kind of thing the exam asks): VHDL, 5-variable maps (PS3 Q3), "
    "functional decomposition (PS3 Q8), the Act 1 block (PS5 Q6).",
]))


# ------------------------------------------------------------------ self-checks
def check():
    for spec, names, f, out in CHECKS:
        if out is None:  # right shifter
            for e in rows(names):
                r = simulate(spec, e)
                w = [e["w3"], e["w2"], e["w1"], e["w0"]]
                want = [0] + w[:3] + [w[3]] if e["Shift"] else w + [0]
                assert [r["y3"], r["y2"], r["y1"], r["y0"], r["k"]] == want, e
        elif out == "count":
            for e in rows(names):
                r = simulate(spec, e)
                assert 4 * r["n2"] + 2 * r["n1"] + r["n0"] == sum(e.values()), e
        elif out == "lr":
            for e in rows(names):
                if e["Right"] and e["Left"]:
                    continue
                r = simulate(spec, e)
                w = [e["w3"], e["w2"], e["w1"], e["w0"]]
                want = (w[1:] + [0]) if e["Left"] else ([0] + w[:3]) if e["Right"] else w
                assert [r["y3"], r["y2"], r["y1"], r["y0"]] == want, e
        else:
            same(spec, names, f, out)
    # F25 Q6 answer key
    assert ra == ("1101", 0, 1) and rb == ("0001", 1, 1) and rc == ("0100", 1, 0) and rd == ("1011", 0, 1) and re_ == ("1111", 0, 0)
    # CMOS functions
    for e in rows(X3):
        assert cmos_f(ps2q3, e) == int(not (e["x2"] or (e["x1"] and e["x3"])))
    assert f13 == [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]
    for k in range(16):
        e = dict(zip(X4, map(int, f"{k:04b}")))
        assert cmos_f(ps2q5, e) == int(k in (0, 1, 2, 4, 6, 8, 10, 12, 14))
    # K-maps
    z = lambda nv, ones, dc=(): sorted(set(range(2 ** nv)) - set(ones) - set(dc))
    assert analyse(3, [1, 2, 3, 5])[3] == 9 and analyse(3, z(3, [1, 2, 3, 5]))[3] == 9
    assert set(primes(4, z(4, f14, d14), d14)) == {imp(4, s) for s in ("-10-", "-1-0", "-011", "01--", "0--1")}
    assert set(analyse(4, z(4, f14, d14), d14)[1]) == {imp(4, s) for s in ("-011", "-10-", "-1-0")}
    assert analyse(4, f20)[3] == 31 and analyse(4, z(4, f20))[3] == 27
    assert analyse(4, f26, d26)[3] == 15 and analyse(4, g26, e26)[3] == 21
    for pats, ones, dc in [(("1001", "011-", "0-00", "-010"), f26, d26), (("1001", "111-", "0-00", "-010"), g26, e26)]:
        cov = set().union(*[cells(4, imp(4, s)) for s in pats])
        assert set(ones) <= cov <= set(ones) | set(dc)
    assert analyse(4, z(4, f32))[3] == 9
    # numbers
    assert int("0111011110", 2) == 478 and int("3751", 8) == 2025 and int("A25F", 16) == 41567
    assert tc("1011100111") == -281 and tc("1111111110") == -2
    assert format(73, "012b") == "000001001001" and format(1906, "012b") == "011101110010"
    assert format(-95 & 0xFFF, "012b") == "111110100001"
    assert format(int(14.3125 * 16), "b") == "11100101"
    # Shannon minterms PS5 Q4
    assert [k for k in range(8) if (not (k >> 1 & 1)) or (k >> 2 & 1)] == [0, 1, 4, 5, 6, 7]


check()

if __name__ == "__main__":
    if IDFILE.exists():
        doc_id = IDFILE.read_text().strip()
    elif DRY:
        doc_id = None
    else:
        r = api(f"courses/{C}/documents", {"title": TITLE, "document_type": "study_notes", "blocks": [], "actor": "agent"})
        doc = r.get("document", r)
        doc_id = doc.get("document_id") or doc.get("id")
        IDFILE.write_text(doc_id)
        print("created", doc_id)
    if doc_id is None:
        check_figures(B)
        print(TITLE, "dry ok (new):", len(B), "blocks")
    else:
        replace_doc(doc_id, TITLE, B)
