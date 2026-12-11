"""Note: Final Practice Problems — exam-style questions for the ELEC 271 final (Sections 1–6, PS1–5).

Modelled on the Fall 2025 final (6 questions), the Fall 2025 midterm and PS2–PS5, with new numbers.
Every answer was checked by script (K-maps with kmaptool.py; arithmetic, Shannon and CMOS tables by brute force).
Creates the document on first run (id kept in practice_id.txt), then replaces it.
Run from the repo root: .venv/Scripts/python.exe scripts/notes271/final/build_practice.py [--dry]
"""
import itertools
import json
from pathlib import Path

from flib import *
from kmaptool import cells, primes

TITLE = "Final Practice Problems (exam-style)"
IDFILE = Path(__file__).with_name("practice_id.txt")
X4 = ["x1", "x2", "x3", "x4"]
X3 = ["x1", "x2", "x3"]


def imp(n, lits):
    """'1-0-' style pattern → kmaptool implicant (value, mask)."""
    v = m = 0
    for i, ch in enumerate(lits):
        b = 1 << (n - 1 - i)
        if ch == "-":
            m |= b
        elif ch == "1":
            v |= b
    return v, m


def km(title, vars_, ones, groups, dc=(), target=1):
    n = len(vars_)
    o = {"kind": "kmap", "title": title, "variables": vars_, "msb": "columns", "ones": list(ones),
         "groups": [{"cells": sorted(cells(n, imp(n, pat))), "label": lab} for pat, lab in groups]}
    if dc:
        o["dont_cares"] = list(dc)
    if target == 0:
        o["target"] = 0
    return fig(o)


def cmos(title, pdn, inputs=None):
    o = {"kind": "cmos", "title": title, "pdn": pdn}
    if inputs:
        o["inputs"] = inputs
    return fig(o)


B = []
A = B.append
E = B.extend
n = 0


def Q(prompt, answer, tag=""):
    global n
    n += 1
    E(q(n, prompt, answer, tag))


# ------------------------------------------------------------------ intro
A(p("**What this is:** about 20 questions in the style of the final, mostly new numbers on the professor's question types "
    "(Fall 2025 final, Fall 2025 midterm, PS2–PS5). Use the **official final formula sheet** only. Answers are hidden: "
    "try first, then open. **About 2.5 hours** for all of it, or do one section when you have 30 minutes."))
A(tbl(["Section", "Fall 2025 final question it copies", "Marks then", "Questions"], [
    ["1. Gates and CMOS", "Q5 CMOS function + ON/OFF table", "6", "Q1–Q5"],
    ["2. Algebra and K-maps", "Q1 minimum POS with don't-cares, PIs/EPIs", "5", "Q6–Q10"],
    ["3. Numbers and adders", "Q2 dec/bin/hex table · Q6 adder–subtractor", "3 + 8", "Q11–Q16"],
    ["4. Muxes, Shannon, decoders, shifters", "Q4 Shannon with 2-to-1 and 4-to-1 mux · Q3 shifter", "12 + 4", "Q17–Q21"],
]))
A(note("**Mock exam (75 min, Saturday morning option):** Q2, Q8, Q11, Q14, Q17, Q21. Same six types as last year's final, "
       "about the same size.", "tip"))

# ------------------------------------------------------------------ 1
A(h("1. Gates and CMOS"))

Q("Give the output of each gate for the inputs shown. (a) 3-input XOR, $x_1x_2x_3=101$. (b) 3-input XNOR, $101$. "
  "(c) 3-input XOR, $111$. (d) 3-input NAND, $110$. (e) 3-input NOR, $000$.",
  "| Gate | Rule | Answer |\n|---|---|---|\n"
  "| (a) XOR, 101 | 1 when an **odd** number of inputs are 1 | two 1s → **0** |\n"
  "| (b) XNOR, 101 | opposite of XOR (even number of 1s) | **1** |\n"
  "| (c) XOR, 111 | three 1s is odd | **1** |\n"
  "| (d) NAND, 110 | 0 only when **all** inputs are 1 | **1** |\n"
  "| (e) NOR, 000 | 1 only when **all** inputs are 0 | **1** |",
  "Dec 9 announcement: memorize these")

pdn2 = {"parallel": [{"series": [{"gate": "x1"}, {"gate": "x2"}]}, {"gate": "x3"}]}
Q("A CMOS gate has this pull-down network: NMOS $x_1$ and $x_2$ **in series**, and that pair **in parallel** with NMOS $x_3$. "
  "(a) What function $f$ does it make? (b) Draw the pull-up network. (c) Give the truth table and, for input $x_1x_2x_3=100$, "
  "say which of the six transistors are ON. (d) How many transistors?\n\n" + cmos("Q2 pull-down network", pdn2),
  "**(a)** The PDN conducts (pulls $f$ to 0) when $x_1x_2 + x_3 = 1$, so $f=\\overline{x_1x_2+x_3}$.\n\n"
  "**(b)** The PUN is the **dual**: swap series ↔ parallel and use PMOS. PMOS $x_1$ ∥ PMOS $x_2$, that pair in **series** with PMOS $x_3$.\n\n"
  "**(c)**\n\n| $x_1x_2x_3$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |\n|---|---|---|---|---|---|---|---|---|\n"
  "| $f$ | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |\n\n"
  "Row 100: NMOS $x_1$ **ON**, NMOS $x_2$ OFF, NMOS $x_3$ OFF (an NMOS is ON when its input is 1). "
  "PMOS $x_1$ OFF, PMOS $x_2$ **ON**, PMOS $x_3$ **ON** (a PMOS is ON when its input is 0). "
  "The PUN path ($x_2$ then $x_3$) conducts, so $f=1$. ✓\n\n"
  + cmos("Row 100", pdn2, {"x1": 1, "x2": 0, "x3": 0}) +
  "\n\n**(d)** 3 inputs × 2 = **6** transistors.",
  "Fall 2025 Q5 type")

Q("Design a CMOS complex gate for $f=\\overline{x_1(x_2+x_3x_4)}$. Give the PDN, the PUN and the transistor count.",
  "**PDN (NMOS):** copy the expression inside the bar; AND = series, OR = parallel. $x_1$ in series with "
  "[$x_2$ ∥ ($x_3$ series $x_4$)].\n\n"
  + cmos("Q3 pull-down network", {"series": [{"gate": "x1"}, {"parallel": [{"gate": "x2"}, {"series": [{"gate": "x3"}, {"gate": "x4"}]}]}]}) +
  "\n\n**PUN (PMOS):** the dual. $x_1$ in **parallel** with [$x_2$ in **series** with ($x_3$ ∥ $x_4$)].\n\n"
  "**Count:** 4 inputs × 2 = **8** transistors (a NAND + NOR circuit would need more).",
  "PS2 Q5 type")

Q("Implement $f=x_1\\oplus x_2\\oplus x_3$ with **two** 2-input LUTs. Give the truth table stored in each LUT.",
  "LUT1 takes $x_1,x_2$ and makes $g=x_1\\oplus x_2$. LUT2 takes $g,x_3$ and makes $f=g\\oplus x_3$.\n\n"
  "| inputs | 00 | 01 | 10 | 11 |\n|---|---|---|---|---|\n| LUT1 ($x_1x_2$) → $g$ | 0 | 1 | 1 | 0 |\n"
  "| LUT2 ($g\\,x_3$) → $f$ | 0 | 1 | 1 | 0 |\n\nBoth LUTs store the XOR table **0110**.",
  "PS2 Q7 / PS5 Q5 type")

Q("A logic family has $V_{OH}=4.4$ V, $V_{OL}=0.3$ V, $V_{IH}=3.5$ V, $V_{IL}=1.5$ V. Find both noise margins.",
  "$NM_H=V_{OH}-V_{IH}=4.4-3.5=$ **0.9 V**. $NM_L=V_{IL}-V_{OL}=1.5-0.3=$ **1.2 V**.\n\n"
  "Memory trick: each margin is *output minus input* on the high side, *input minus output* on the low side, so both come out positive.",
  "Section 3")

# ------------------------------------------------------------------ 2
A(h("2. Boolean algebra and K-maps"))
A(note("Exam rule: K-maps must use the **formula-sheet layout**: $x_1x_2$ across the top, $x_3x_4$ down the side, both 00, 01, 11, 10.", "warning"))

Q("Prove with the Boolean algebra theorems (name each one): $(x_1+x_2)(\\bar x_1+x_3)=x_1x_3+\\bar x_1x_2$.",
  "$(x_1+x_2)(\\bar x_1+x_3)$\n\n"
  "$=x_1\\bar x_1+x_1x_3+x_2\\bar x_1+x_2x_3$ (12a distributive)\n\n"
  "$=0+x_1x_3+\\bar x_1x_2+x_2x_3$ (8a, 10a commutative)\n\n"
  "$=x_1x_3+\\bar x_1x_2$ (6b, then 17a **consensus**: $x_2x_3$ is the consensus of $x_1x_3$ and $\\bar x_1x_2$) ∎",
  "midterm Q3 / PS3 Q9 type")

f7 = [1, 3, 4, 5, 9, 11, 12, 13]
Q("$f(x_1,\\dots,x_4)=\\sum m(1,3,4,5,9,11,12,13)$. Find the minimum-cost SOP and the minimum-cost POS. Give both costs.",
  "**SOP** (group the 1s): $f=\\bar x_2x_4+x_2\\bar x_3$, cost 9 (2 ANDs with 2 inputs + 1 OR with 2 inputs = 3 gates + 6 inputs).\n\n"
  + km("Q7 SOP", X4, f7, [("-0-1", "x̄2x4"), ("-10-", "x2x̄3")]) +
  "\n\n**POS** (group the 0s, write each group as a sum with literals flipped): $f=(x_2+x_4)(\\bar x_2+\\bar x_3)$, cost 9.\n\n"
  + km("Q7 POS", X4, f7, [("-0-0", "x2+x4"), ("-11-", "x̄2+x̄3")], target=0),
  "PS3 Q1–Q3 type")

f8, d8 = [0, 1, 4, 6, 8, 9, 12], [2, 13, 14]
Q("$f(x_1,\\dots,x_4)=\\sum m(0,1,4,6,8,9,12)+D(2,13,14)$. (a) Find the minimum-cost **POS**. "
  "(b) List all prime implicants of $\\bar f$ (the POS sum terms) and say which are essential.",
  "Zeros: $M(3,5,7,10,11,15)$. Don't-cares 2, 13, 14 may be used as 0s if they help.\n\n"
  "**(a)** $f=(x_2+\\bar x_3)(\\bar x_2+\\bar x_4)$, cost 9.\n\n"
  + km("Q8 POS", X4, f8, [("-01-", "x2+x̄3"), ("-1-1", "x̄2+x̄4")], dc=d8, target=0) +
  "\n\n**(b)** Prime implicants (sum terms): $(x_2+\\bar x_3)$, $(\\bar x_3+\\bar x_4)$, $(\\bar x_2+\\bar x_4)$, $(\\bar x_1+\\bar x_3)$.\n\n"
  "Essential: only $(\\bar x_2+\\bar x_4)$ (it alone covers 0-cell 5). "
  "Then $(x_2+\\bar x_3)$ covers the leftover 0s 10 and 11 at the lowest cost.\n\n"
  "For comparison, the minimum SOP is $\\bar x_2\\bar x_3+x_2\\bar x_4$ (also cost 9).",
  "Fall 2025 Q1 type")

Q("$f(x_1,x_2,x_3)=\\sum m(1,3,5,6,7)$. (a) Write the canonical SOP. (b) Find the minimum SOP. (c) Draw it with **NAND gates only** "
  "(complements not available).",
  "**(a)** $f=\\bar x_1\\bar x_2x_3+\\bar x_1x_2x_3+x_1\\bar x_2x_3+x_1x_2\\bar x_3+x_1x_2x_3$.\n\n"
  "**(b)** $f=x_3+x_1x_2$ (cost 6).\n\n"
  + km("Q9", X3, [1, 3, 5, 6, 7], [("--1", "x3"), ("11-", "x1x2")]) +
  "\n\n**(c)** Write $f=\\overline{\\overline{x_1x_2}\\cdot\\bar x_3}$ (DeMorgan). So:\n\n"
  "1. $a=\\text{NAND}(x_1,x_2)$\n2. $b=\\text{NAND}(x_3,x_3)=\\bar x_3$\n3. $f=\\text{NAND}(a,b)$\n\n3 NAND gates.",
  "midterm Q1 type")

f10, g10 = [0, 1, 5, 7, 13, 15], [5, 7, 8, 10, 13, 15]
Q("Design the cheapest 2-output circuit for $f=\\sum m(0,1,5,7,13,15)$ and $g=\\sum m(5,7,8,10,13,15)$. "
  "Compare with two separate circuits.",
  "Separately: $f=\\bar x_1\\bar x_2\\bar x_3+x_2x_4$ (cost 10), $g=x_2x_4+x_1\\bar x_2\\bar x_4$ (cost 10). Total **20**.\n\n"
  + km("Q10 f", X4, f10, [("000-", "x̄1x̄2x̄3"), ("-1-1", "x2x4")]) + "\n\n"
  + km("Q10 g", X4, g10, [("-1-1", "x2x4"), ("10-0", "x1x̄2x̄4")]) +
  "\n\n**Shared:** build $x_2x_4$ once and send it to both OR gates.\n\n"
  "ANDs: $\\bar x_1\\bar x_2\\bar x_3$ (1+3), $x_2x_4$ (1+2), $x_1\\bar x_2\\bar x_4$ (1+3) = 11. ORs: two × (1+2) = 6. Total **17**, "
  "saving 3.",
  "PS3 Q5 type")

# ------------------------------------------------------------------ 3
A(h("3. Numbers and adders"))

Q("Fill in the table (unsigned numbers).\n\n| Decimal | Binary | Hexadecimal |\n|---|---|---|\n| 157 | ? | ? |\n| ? | ? | 3C7 |\n| ? | 1 0110 1101 | ? |",
  "| Decimal | Binary | Hexadecimal |\n|---|---|---|\n| 157 | 1001 1101 | 9D |\n| 967 | 11 1100 0111 | 3C7 |\n| 365 | 1 0110 1101 | 16D |\n\n"
  "Binary ⇄ hex: group 4 bits from the **right**. Hex → decimal: $3\\cdot256+12\\cdot16+7=967$. "
  "Decimal → binary: $157=128+16+8+4+1$.",
  "Fall 2025 Q2 type")

Q("(a) Write $-75$ as an 8-bit number in sign-and-magnitude, 1's complement and 2's complement. "
  "(b) What decimal value is the 8-bit 2's complement number $11010110$?",
  "**(a)** $+75=01001011$.\n\n| Form | How | $-75$ |\n|---|---|---|\n| Sign and magnitude | flip only the sign bit | 11001011 |\n"
  "| 1's complement | flip every bit | 10110100 |\n| 2's complement | 1's complement + 1 | 10110101 |\n\n"
  "**(b)** It starts with 1, so it's negative. 2's complement it: $00101001+1=00101010=42$. Value **−42**.",
  "PS4 Q2–Q3 type")

Q("Do these 8-bit 2's complement additions. Give the 8-bit result, the carry-out $c_8$, and whether there is overflow. "
  "(a) $(+90)+(+50)$ (b) $(-100)+(-30)$ (c) $(+60)-(-20)$ (d) $(-20)+(+50)$",
  "Overflow rule: $V=c_8\\oplus c_7$, or: two same-sign numbers give a result of the other sign.\n\n"
  "| | Bits | Result | $c_8$ | Overflow? |\n|---|---|---|---|---|\n"
  "| (a) | 01011010 + 00110010 | 10001100 (reads −116) | 0 | **yes** (+140 > +127) |\n"
  "| (b) | 10011100 + 11100010 | 01111110 (reads +126) | 1 | **yes** (−130 < −128) |\n"
  "| (c) | 00111100 + 00010100 | 01010000 = +80 | 0 | no |\n"
  "| (d) | 11101100 + 00110010 | 00011110 = +30 | 1 | no (carry-out is ignored) |\n\n"
  "(c) Subtracting −20 means adding +20 (2's complement of 11101100 is 00010100).",
  "PS4 Q4 type")

Q("A 4-bit adder–subtractor gets $X=0110$ and $Y=1011$ (2's complement). For **Add/Sub = 0** and then **Add/Sub = 1**, give the "
  "sum bits $S$, the carry-out $c_4$, and the overflow $V$.",
  "The circuit XORs each $y_i$ with Add/Sub and feeds Add/Sub into $c_0$. So Add/Sub = 1 computes $X+\\bar Y+1=X-Y$. "
  "$V=c_4\\oplus c_3$.\n\n"
  "| Add/Sub | Adds | $S$ | $c_4$ | $c_3$ | $V$ | Meaning |\n|---|---|---|---|---|---|---|\n"
  "| 0 | 0110 + 1011 + 0 | 0001 | 1 | 1 | **0** | $6+(-5)=1$ ✓ |\n"
  "| 1 | 0110 + 0100 + 1 | 1011 | 0 | 1 | **1** | $6-(-5)=11$ doesn't fit in 4 bits (max +7) |",
  "Fall 2025 Q6 type")

Q("(a) Convert $13.6875$ to binary. (b) Convert $0.3$ to binary with 5 fractional bits, convert back, and give the error.",
  "**(a)** $13=1101$. Fraction: $0.6875\\times2=1.375$ → 1, $0.375\\times2=0.75$ → 0, $0.75\\times2=1.5$ → 1, $0.5\\times2=1.0$ → 1. "
  "So **1101.1011**.\n\n"
  "**(b)** $0.3$ → 0.6 (0), 1.2 (1), 0.4 (0), 0.8 (0), 1.6 (1): **0.01001**$_2=1/4+1/32=0.28125$. Error $0.3-0.28125=$ **0.01875**.",
  "midterm Q2 type")

Q("Carry-lookahead: (a) write $c_2$ using only $g_i$, $p_i$ and $c_0$. (b) For $X=1011$, $Y=0110$, $c_0=0$, find every $g_i$, $p_i$ and the carries "
  "$c_1\\dots c_4$.",
  "$g_i=x_iy_i$ (generate), $p_i=x_i+y_i$ (propagate), $c_{i+1}=g_i+p_ic_i$.\n\n"
  "**(a)** $c_2=g_1+p_1g_0+p_1p_0c_0$.\n\n"
  "**(b)**\n\n| $i$ | $x_i$ | $y_i$ | $g_i$ | $p_i$ | $c_{i+1}$ |\n|---|---|---|---|---|---|\n"
  "| 0 | 1 | 0 | 0 | 1 | $c_1=0+1\\cdot0=0$ |\n| 1 | 1 | 1 | 1 | 1 | $c_2=1$ |\n| 2 | 0 | 1 | 0 | 1 | $c_3=0+1\\cdot1=1$ |\n"
  "| 3 | 1 | 0 | 0 | 1 | $c_4=1$ |\n\nCheck: $11+6=17=1\\,0001$, so $c_4=1$. ✓",
  "PS4 Q7–Q8 type")

# ------------------------------------------------------------------ 4
A(h("4. Muxes, Shannon, decoders, shifters"))

Q("$f=\\bar w_1w_3+w_2\\bar w_3+w_1w_2$. (a) Use Shannon's expansion on $w_1$ and build $f$ with one **2-to-1 mux** plus gates. "
  "(b) Build $f$ with one **4-to-1 mux** with selects $w_1w_2$. (c) Check one row.",
  "**(a)** Set $w_1=0$: $f_{\\bar w_1}=w_3+w_2\\bar w_3=w_2+w_3$ (16a). Set $w_1=1$: $f_{w_1}=w_2\\bar w_3+w_2=w_2$.\n\n"
  "$f=\\bar w_1(w_2+w_3)+w_1w_2$ → 2-to-1 mux, select $w_1$: input 0 = $w_2+w_3$ (one OR gate), input 1 = $w_2$.\n\n"
  "**(b)** Expand on $w_1w_2$: put each pair into $f$ and simplify what's left in $w_3$.\n\n"
  "| $w_1w_2$ | $f$ | Data input |\n|---|---|---|\n| 00 | $w_3$ | $w_3$ |\n| 01 | $w_3+\\bar w_3$ | 1 |\n| 10 | 0 | 0 |\n| 11 | $\\bar w_3+1$ | 1 |\n\n"
  "**(c)** $w_1w_2w_3=001$: original $f=1\\cdot1=1$. Mux picks input 00 = $w_3=1$. ✓",
  "Fall 2025 Q4 type")

Q("$f(w_1,w_2,w_3)=\\sum m(1,2,4,7)$. Implement it with a 4-to-1 mux (selects $w_1w_2$) and at most one NOT gate.",
  "Read the truth table in pairs (same $w_1w_2$, $w_3=0$ then 1):\n\n"
  "| $w_1w_2$ | $f$ at $w_3=0,1$ | Data input |\n|---|---|---|\n| 00 | 0, 1 | $w_3$ |\n| 01 | 1, 0 | $\\bar w_3$ |\n| 10 | 1, 0 | $\\bar w_3$ |\n| 11 | 0, 1 | $w_3$ |\n\n"
  "One NOT gate makes $\\bar w_3$. (This $f$ is the 3-input XOR.)",
  "PS5 Q2 type")

Q("Implement $f(w_1,w_2,w_3)=\\sum m(1,3,6,7)$ with a 3-to-8 decoder and one OR gate.",
  "Connect $w_1w_2w_3$ to the decoder inputs (with $w_1$ the MSB) and enable $En=1$. Output $y_k$ is 1 only for minterm $k$.\n\n"
  "$f=y_1+y_3+y_6+y_7$: one 4-input OR gate.",
  "PS5 Q1 type")

Q("Use Shannon's expansion twice (on $w_1$, then on $w_2$) to find the minterms of $f=w_1\\bar w_3+w_2w_3$.",
  "$f=\\bar w_1(w_2w_3)+w_1(\\bar w_3+w_2w_3)=\\bar w_1(w_2w_3)+w_1(\\bar w_3+w_2)$.\n\n"
  "Expand each cofactor on $w_2$: $\\bar w_1\\bar w_2(0)+\\bar w_1w_2(w_3)+w_1\\bar w_2(\\bar w_3)+w_1w_2(1)$.\n\n"
  "Read the minterms: $\\bar w_1w_2w_3$ = m3, $w_1\\bar w_2\\bar w_3$ = m4, $w_1w_2$ = m6, m7. So $f=\\sum m(3,4,6,7)$.",
  "PS5 Q4 type")

Q("Design a 4-bit **left** shifter from 2-to-1 muxes. Input $W=w_3w_2w_1w_0$. When $Shift=1$ the output is $Y=w_2w_1w_0\\,0$ "
  "(shift left by one, fill with 0); when $Shift=0$, $Y=W$. Give each mux's two inputs. Then: how would you make it a **rotate**?",
  "One 2-to-1 mux per output bit, all with select $Shift$:\n\n"
  "| Output | input 0 (Shift = 0) | input 1 (Shift = 1) |\n|---|---|---|\n| $y_3$ | $w_3$ | $w_2$ |\n| $y_2$ | $w_2$ | $w_1$ |\n| $y_1$ | $w_1$ | $w_0$ |\n| $y_0$ | $w_0$ | 0 |\n\n"
  "**Rotate left:** change only $y_0$'s input 1 from 0 to $w_3$, so the bit that falls off the left end comes back in on the right.\n\n"
  "(Fall 2025 was the **right** shifter: there $y_i$ takes $w_{i+1}$ and the top bit gets 0.)",
  "Fall 2025 Q3 type")

A(h("★ checklist", 2))
A(ul([
    "XOR = odd number of 1s; NAND = 0 only when all inputs are 1; NOR = 1 only when all inputs are 0.",
    "CMOS: PDN = the expression under the bar (AND series, OR parallel); PUN = the dual. NMOS ON at 1, PMOS ON at 0.",
    "K-maps in the formula-sheet layout. POS: group the 0s, flip the literals. Don't-cares only when they make a group bigger.",
    "EPI = the only prime implicant covering some cell.",
    "2's complement = flip all bits + 1. Overflow $V=c_n\\oplus c_{n-1}$.",
    "Adder–subtractor: Add/Sub XORs Y and is the carry-in $c_0$.",
    "Shannon: $f=\\bar w f_{\\bar w}+w f_w$; for a 4-to-1 mux, simplify $f$ for each select pair.",
    "Shifter: one 2-to-1 mux per bit; the end bit gets 0 (shift) or the wrapped bit (rotate).",
]))


# ------------------------------------------------------------------ self-checks
def check():
    from kmaptool import analyse
    def mincost(nv, ones, dc=()):
        return analyse(nv, ones, dc)[3]
    z = lambda nv, ones, dc=(): sorted(set(range(2 ** nv)) - set(ones) - set(dc))
    assert mincost(4, f7) == 9 and mincost(4, z(4, f7)) == 9
    assert mincost(4, z(4, f8, d8), d8) == 9
    assert {p for p in primes(4, z(4, f8, d8), d8)} == {imp(4, s) for s in ("-01-", "--11", "-1-1", "1-1-")}
    for pats, ones, dc in [(("-0-1", "-10-"), f7, ()), (("-01-", "-1-1"), z(4, f8, d8), d8),
                           (("000-", "-1-1"), f10, ()), (("-1-1", "10-0"), g10, ())]:
        cov = set().union(*[cells(4, imp(4, s)) for s in pats])
        assert set(ones) <= cov <= set(ones) | set(dc), pats
    for w1, w2, w3 in itertools.product([0, 1], repeat=3):
        f = (w1 and not w3) or (w2 and w3)
        assert bool(f) == ((4 * w1 + 2 * w2 + w3) in (3, 4, 6, 7))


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
