"""Note 05: Section 4, K-maps and optimized logic (final). Answers checked with kmaptool.py."""
from flib import *

DOC = "94194019-710f-4708-a832-334dfe2a94ce"
TITLE = "05 · K-maps and Minimum-Cost Logic — Final (Section 4)"
X4 = ["x1", "x2", "x3", "x4"]
X3 = ["x1", "x2", "x3"]


def km(title, vars_, ones, groups, dc=(), target=1):
    o = {"kind": "kmap", "title": title, "variables": vars_, "msb": "columns", "ones": list(ones),
         "groups": [{"cells": c, "label": l} for c, l in groups]}
    if dc:
        o["dont_cares"] = list(dc)
    if target == 0:
        o["target"] = 0
    return fig(o)


B = []
A = B.append
E = B.extend

A(p("**Final exam, Section 4.** Fall 2025 **Q1 [5 marks]** was: K-map → minimum-cost POS with don't-cares, and name the prime and essential prime implicants. "
    "That one skill is most of this note. **About 2 hours.** VHDL and CAD tools are not tested."))
A(tbl(["Section", "What the exam asks", "Time"], [
    ["1. The exam map", "Draw it in the formula-sheet layout (**required**)", "10 min"],
    ["2. The words", "Implicant, prime implicant (PI), essential PI (EPI), cover, cost", "10 min"],
    ["3. Minimum SOP and POS", "Group 1s for SOP, 0s for POS; list PIs and EPIs", "35 min"],
    ["4. Don't-cares", "Fall 2025 Q1 (= PS3 Q2)", "25 min"],
    ["5. Cost and shared outputs", "Count gates + inputs; share terms between $f$ and $g$ (PS3 Q5)", "20 min"],
    ["6. Multilevel: factoring, fan-in, NAND-only", "PS3 Q7, Q10, lecture factoring example", "20 min"],
]))

# ------------------------------------------------------------------ 1
A(h("1. The exam map (formula-sheet layout)"))
A(note("The final says: *\"Karnaugh maps must use the formatting included in the datasheet, do not re-order the x values.\"* "
       "So: **$x_1x_2$ across the top**, **$x_3x_4$ (or $x_3$) down the side**, both in the order **00, 01, 11, 10**.", "warning"))
A(tbl(["$x_3x_4$ \\ $x_1x_2$", "00", "01", "11", "10"], [
    ["00", "$m_0$", "$m_4$", "$m_{12}$", "$m_8$"], ["01", "$m_1$", "$m_5$", "$m_{13}$", "$m_9$"],
    ["11", "$m_3$", "$m_7$", "$m_{15}$", "$m_{11}$"], ["10", "$m_2$", "$m_6$", "$m_{14}$", "$m_{10}$"]]))
A(tbl(["$x_3$ \\ $x_1x_2$", "00", "01", "11", "10"], [
    ["0", "$m_0$", "$m_2$", "$m_6$", "$m_4$"], ["1", "$m_1$", "$m_3$", "$m_7$", "$m_5$"]]))
A(p("**Fill it fast:** the top row is 0, 4, 12, 8; going down a column add 0, 1, 3, 2. The formula sheet has both maps, so copy them."))
A(ul([
    "Groups are **rectangles of 1, 2, 4, 8 or 16** cells. Never 3 or 6, never diagonal.",
    "**Wraparound:** the left and right edges touch; the top and bottom edges touch. The four corners are one group.",
    "A group of $2^k$ cells removes $k$ variables: keep only the variables that **don't change** inside the group.",
    "**SOP (circle the 1s):** variable stays 1 → plain, stays 0 → barred. Write a product, e.g. $\\bar x_2\\bar x_4$.",
    "**POS (circle the 0s):** variable stays 0 → plain, stays 1 → barred. Write a sum, e.g. $(\\bar x_2+x_3)$. (Opposite of SOP.)",
]))
E(q(1, "In the 4-variable map, which minterms are in the column $x_1x_2=11$? Which are in the bottom row $x_3x_4=10$?",
    "Column 11: $m_{12},m_{13},m_{15},m_{14}$. Row 10: $m_2,m_6,m_{14},m_{10}$."))
E(q(2, "A group of 0s covers $m_4,m_5,m_{12},m_{13}$. Write its POS factor.",
    "Those cells: $x_2=1$ and $x_3=0$ in all four; $x_1$ and $x_4$ change. POS: 1 → barred, 0 → plain: $(\\bar x_2+x_3)$."))

# ------------------------------------------------------------------ 2
A(h("2. The words (they ask you to name them)"))
A(tbl(["Word", "Meaning on the map"], [
    ["**Literal**", "One appearance of a variable, e.g. $\\bar x_1x_3$ has 2 literals"],
    ["**Implicant**", "Any legal group of 1s (a single minterm is an implicant too)"],
    ["**Prime implicant (PI)**", "A group that **cannot be made bigger**"],
    ["**Essential PI (EPI)**", "A PI that covers some 1 that **no other PI covers**. It must be in the answer"],
    ["**Cover**", "A set of implicants that covers every 1 = one implementation of $f$"],
    ["**Cost**", "**number of gates + number of gate inputs** (inputs and their complements are free unless told otherwise)"],
]))
A(p("**Cost counting:** each product term with 2+ literals is one AND gate (inputs = its literals); a single literal goes straight into the OR; the OR gate counts 1 + number of terms. "
    "Example: $\\bar x_2x_3+\\bar x_1x_2$ → two ANDs (2+2 inputs) + one OR (2 inputs) = 3 gates + 6 inputs = **9**."))

# ------------------------------------------------------------------ 3
A(h("3. Minimum SOP and POS"))
A(ol([
    "Draw the map (formula-sheet layout), fill 1s and 0s.",
    "Circle **every prime implicant**: each 1 (for SOP) grown as large as possible.",
    "Mark the **EPIs**: look for a 1 inside only one circle. That circle is essential.",
    "If the EPIs cover every 1, done. Otherwise add the **cheapest** extra PIs (bigger group = fewer literals = cheaper).",
    "**POS:** do the same with the **0s**, then write sum terms. (Or: find the min SOP of $\\bar f$ and apply De Morgan.)",
    "If asked for 'minimum cost', compute both and pick the cheaper one.",
]))
E(q(3, "Find the minimum-cost SOP and POS for $f(x_1,x_2,x_3)=\\sum m(1,2,3,5)$.",
    km("PS3 Q1 SOP", X3, [1, 2, 3, 5], [([1, 5], "x2' x3"), ([2, 3], "x1' x2")]) + "\n\n"
    "1s: $m_1,m_5$ → $\\bar x_2x_3$; $m_2,m_3$ → $\\bar x_1x_2$. (A third PI, $\\bar x_1x_3$ = $m_1,m_3$, is not needed.) Both chosen PIs are essential ($m_5$ and $m_2$).\n\n"
    "$$f=\\bar x_2x_3+\\bar x_1x_2\\quad(\\text{cost }9)$$\n\n"
    + km("PS3 Q1 POS", X3, [1, 2, 3, 5], [([0, 4], "(x2 + x3)"), ([6, 7], "(x1' + x2')")], target=0) + "\n\n"
    "0s: $m_0,m_4$ → $(x_2+x_3)$; $m_6,m_7$ → $(\\bar x_1+\\bar x_2)$.\n\n$$f=(x_2+x_3)(\\bar x_1+\\bar x_2)\\quad(\\text{cost }9)$$\n\nSame cost: either is minimum.",
    "PS3 Q1", "PS3 Q1: answer"))
E(q(4, "Find all prime implicants, the EPIs, and a minimum SOP for $f(x_1,\\ldots,x_4)=\\sum m(0,2,4,5,10,11,13,15)$.",
    "Every 1 has exactly two neighbours in two different pairs, so there are **8 PIs (all pairs) and no EPI**. "
    "Use the lecture's trick: **include** one PI, finish the cover; then **exclude** it and finish again; keep the cheaper. Here both give cost 21:\n\n"
    + km("Cover 1", X4, [0, 2, 4, 5, 10, 11, 13, 15], [([0, 2], "x1'x2'x4'"), ([4, 5], "x1'x2x3'"), ([10, 11], "x1x2'x3"), ([13, 15], "x1x2x4")]) + "\n\n"
    "$$f=\\bar x_1\\bar x_2\\bar x_4+\\bar x_1x_2\\bar x_3+x_1\\bar x_2x_3+x_1x_2x_4$$\n\n"
    "or $f=\\bar x_1\\bar x_3\\bar x_4+\\bar x_2x_3\\bar x_4+x_2\\bar x_3x_4+x_1x_3x_4$ (same cost).",
    "lecture: no EPI", "Answer"))
E(q(5, "Find a minimum-cost SOP **and** POS for the 4-variable $f$ that is 1 when **exactly two or three** inputs are 1. Which is cheaper?",
    "1s: $m_3,5,6,7,9,10,11,12,13,14$. 0s: $m_0,1,2,4,8$ (zero or one 1) and $m_{15}$ (four 1s).\n\n"
    "**SOP:** every PI is a 3-literal pair and **none is essential**; you need 6 of them, e.g.\n\n"
    "$$f=\\bar x_1x_3x_4+\\bar x_1x_2x_4+\\bar x_1x_2x_3+x_1\\bar x_2x_4+x_1x_3\\bar x_4+x_1x_2\\bar x_3$$\n\ncost $7+24=31$.\n\n"
    "**POS:** group the 0s. $m_0$ pairs with each of $m_1,m_2,m_4,m_8$; $m_{15}$ is alone.\n\n"
    "$$f=(x_1+x_2+x_3)(x_1+x_2+x_4)(x_1+x_3+x_4)(x_2+x_3+x_4)(\\bar x_1+\\bar x_2+\\bar x_3+\\bar x_4)$$\n\n"
    "cost $6+21=27$. All 5 POS PIs are essential. **POS is cheaper.**", "PS3 Q4", "PS3 Q4: answer"))

# ------------------------------------------------------------------ 4
A(h("4. Don't-cares (Fall 2025 Q1)"))
A(ul([
    "$D(\\ldots)$ or $d$ = input rows that never happen. Mark them **d** on the map.",
    "Use a d as 1 (SOP) or as 0 (POS) **only if it makes a group bigger**. You never have to cover a d.",
    "Never circle a group of only d's. SOP and POS may use the same d differently — that's fine.",
]))
A(p("**Q6 (Fall 2025 final Q1, 5 marks = PS3 Q2).** Using a K-map in the formula-sheet format, find the minimum-cost **POS** for "
    "$f(x_1,x_2,x_3,x_4)=\\sum m(0,2,8,9,10,15)+D(1,3,6,7)$. Identify the prime implicants and the essential prime implicants."))
A(ans("**0s** are the rows not listed: $m_4,m_5,m_{11},m_{12},m_{13},m_{14}$. Use d's as 0 where they help.\n\n"
      + km("Fall 2025 Q1: group the 0s", X4, [0, 2, 8, 9, 10, 15], [([4, 5, 12, 13], "(x2' + x3)"), ([4, 6, 12, 14], "(x2' + x4)"), ([3, 11], "(x2 + x3' + x4')")], dc=[1, 3, 6, 7], target=0) + "\n\n"
      "1. $m_4,m_5,m_{12},m_{13}$: $x_2=1$, $x_3=0$ → $(\\bar x_2+x_3)$\n"
      "2. $m_4,m_{12},m_{14}$ + d6: $x_2=1$, $x_4=0$ → $(\\bar x_2+x_4)$\n"
      "3. $m_{11}$ + d3: $x_2=0$, $x_3=1$, $x_4=1$ → $(x_2+\\bar x_3+\\bar x_4)$\n\n"
      "$$f=(\\bar x_2+x_3)(x_2+\\bar x_3+\\bar x_4)(\\bar x_2+x_4)$$\n\n"
      "**PIs/EPIs:** each of these three is the only group covering one 0 ($m_5$, $m_{11}$, $m_{14}$), so **all three are essential prime implicants** (the exam key says the same).\n\n"
      "**For comparison, SOP** (group the 1s, use d1, d3, d7):\n\n"
      + km("Fall 2025 Q1: SOP", X4, [0, 2, 8, 9, 10, 15], [([0, 1, 8, 9], "x2'x3'"), ([0, 2, 8, 10], "x2'x4' (corners)"), ([7, 15], "x2x3x4")], dc=[1, 3, 6, 7]) + "\n\n"
      "$$f=\\bar x_2\\bar x_3+\\bar x_2\\bar x_4+x_2x_3x_4$$",
      "Fall 2025 Q1: answer"))
E(q(7, "Lecture example: find the minimum SOP and POS of $f=\\sum m(4,6,8,10,11,12,15)+D(3,5,7,9)$. Which d's did each one use as 1?",
    "**SOP** (use d3, d5, d7, d9 as 1):\n\n"
    + km("SOP", X4, [4, 6, 8, 10, 11, 12, 15], [([3, 7, 11, 15], "x3x4"), ([4, 5, 6, 7], "x1'x2"), ([8, 9, 10, 11], "x1x2'"), ([8, 12], "x1x3'x4'")], dc=[3, 5, 7, 9]) + "\n\n"
    "$$f=x_3x_4+\\bar x_1x_2+x_1\\bar x_2+x_1\\bar x_3\\bar x_4\\quad(\\text{cost }18)$$\n\n($x_2\\bar x_3\\bar x_4$ works instead of the last term.)\n\n"
    "**POS** (use d3, d5, d9 as 0, d7 as 1):\n\n"
    + km("POS", X4, [4, 6, 8, 10, 11, 12, 15], [([0, 1, 2, 3], "(x1 + x2)"), ([1, 5, 9, 13], "(x3 + x4')"), ([14], "(x1'+x2'+x3'+x4)")], dc=[3, 5, 7, 9], target=0) + "\n\n"
    "$$f=(x_1+x_2)(x_3+\\bar x_4)(\\bar x_1+\\bar x_2+\\bar x_3+x_4)\\quad(\\text{cost }15)$$\n\n"
    "The two answers disagree on the d rows. That's allowed: those inputs never happen.", "lecture", "Answer"))
E(q(8, "Exam-style: minimum-cost POS of $f(x_1,x_2,x_3)=\\sum m(0,2,3,4,5,7)$. Name the PIs and EPIs.",
    "0s: $m_1$ (001) and $m_6$ (110). They are not adjacent, so each is its own group.\n\n"
    + km("Two lonely zeros", X3, [0, 2, 3, 4, 5, 7], [([1], "(x1+x2+x3')"), ([6], "(x1'+x2'+x3)")], target=0) + "\n\n"
    "$$f=(x_1+x_2+\\bar x_3)(\\bar x_1+\\bar x_2+x_3)\\quad(\\text{cost }11)$$\n\nBoth PIs are essential. (The SOP needs 3 terms, cost 13, and has **no** EPIs: POS wins.)", "variation"))

# ------------------------------------------------------------------ 5
A(h("5. Cost and shared outputs"))
A(ul([
    "**Cost = gates + gate inputs.** Complemented inputs are free unless the question says otherwise; then each NOT adds 2 (1 gate + 1 input).",
    "**Two outputs $f$ and $g$:** an AND gate used by both outputs is built **once**. Sometimes a non-prime term is better because both can share it.",
    "Compare: (cost of $f$ alone) + (cost of $g$ alone) vs. the combined circuit.",
]))
E(q(9, "Compare the cost of $f=x_1x_2+x_3$ and $g=x_1x_2+x_4$ built separately vs. sharing.",
    "Separate: each is 1 AND (2 inputs) + 1 OR (2 inputs) = 6 → total **12**. Shared: one AND $x_1x_2$ (3) + two ORs (3 + 3) = **9**."))
E(q(10, "$f=\\sum m(0,2,4,6,7,9)+D(10,11)$ and $g=\\sum m(2,4,9,10,15)+D(0,13,14)$. Find the minimum-cost two-output circuit and compare it with $f$ and $g$ built separately.",
    "**Separately:** $f=\\bar x_1\\bar x_4+\\bar x_1x_2x_3+x_1\\bar x_2x_4$ (cost 15) and $g=\\bar x_1\\bar x_3\\bar x_4+\\bar x_2x_3\\bar x_4+x_1\\bar x_3x_4+x_1x_2x_4$ (cost 21). Total **36**.\n\n"
    "**Together:** give $f$ the same terms $g$ already needs, even though they are smaller groups:\n\n"
    "$$f=\\bar x_1\\bar x_3\\bar x_4+\\bar x_2x_3\\bar x_4+\\bar x_1x_2x_3+x_1\\bar x_2\\bar x_3x_4$$\n\n"
    "$$g=\\bar x_1\\bar x_3\\bar x_4+\\bar x_2x_3\\bar x_4+x_1x_2x_3+x_1\\bar x_2\\bar x_3x_4$$\n\n"
    "Shared ANDs: $\\bar x_1\\bar x_3\\bar x_4$, $\\bar x_2x_3\\bar x_4$, $x_1\\bar x_2\\bar x_3x_4$. ANDs: 5 gates, 3+3+3+3+4 = 16 inputs. ORs: 2 gates, 8 inputs. "
    "Total $7+24=$ **31** (saves 5). ($x_1x_2x_4$ works in place of $x_1x_2x_3$ in $g$.)", "PS3 Q5", "PS3 Q5: answer"))

# ------------------------------------------------------------------ 6
A(h("6. Multilevel circuits: factoring, fan-in, NAND-only"))
A(ul([
    "A min SOP/POS is a **two-level** circuit. If the gates have a **fan-in limit** (e.g. 2-input LUTs or gates), factor into more levels.",
    "**Factoring** = pull out common literals (distributive law). Pros: fixes fan-in, often cheaper, fewer wires. Con: **more levels = longer delay**.",
    "**Functional decomposition:** name a repeated sub-expression (like $x_3\\oplus x_4$) and reuse it.",
    "**NAND-only:** SOP → NAND–NAND (note 02). For 2-input NANDs, try the complement: a short $\\bar f$ is often cheapest.",
    "**Analyzing** a multilevel circuit: label each gate's output from the inputs forward, then simplify.",
]))
E(q(11, "Lecture example: $f=x_1x_3x_6+x_1x_4x_5x_6+x_2x_3x_7+x_2x_4x_5x_7$. Factor it so every gate has fan-in 2. Compare cost with the SOP.",
    "Factor $x_1x_6$ and $x_2x_7$, then the common $(x_3+x_4x_5)$:\n\n"
    "$$f=x_1x_6(x_3+x_4x_5)+x_2x_7(x_3+x_4x_5)=(x_1x_6+x_2x_7)(x_3+x_4x_5)$$\n\n"
    "Gates: AND $x_1x_6$, AND $x_2x_7$, OR; AND $x_4x_5$, OR with $x_3$; final AND = 6 gates, all 2-input → cost $6+12=$ **18**. "
    "SOP: 4 ANDs (3+4+3+4) + a 4-input OR = $5+18=$ **23**, and needs fan-in 4.", "lecture"))
E(q(12, "Find the simplest realization of $f=\\sum m(0,3,4,7,9,10,13,14)$ with gates of fan-in at most 2.",
    "The K-map gives 4 PIs, all essential, and **$x_2$ never appears**:\n\n"
    "$$f=\\bar x_1\\bar x_3\\bar x_4+\\bar x_1x_3x_4+x_1\\bar x_3x_4+x_1x_3\\bar x_4=\\bar x_1(x_3\\odot x_4)+x_1(x_3\\oplus x_4)$$\n\n"
    "That is $x_1$ XOR (the XNOR of $x_3,x_4$):\n\n$$f=x_1\\oplus(x_3\\odot x_4)$$\n\n"
    "**Two 2-input gates**: one XNOR and one XOR. (The SOP would cost 21 and needs fan-in 3 and 4.)", "PS3 Q7", "PS3 Q7: answer"))
E(q(13, "Find the minimum-cost circuit of **only two-input NAND gates** for $f=\\sum m(0,1,2,3,4,6,8,9,12)$ (complements available). Hint: look at $\\bar f$.",
    "The 0s are $m_5,7,10,11,13,14,15$. Group them: $\\bar f=x_2x_4+x_1x_3$. So\n\n"
    "$$f=\\overline{x_2x_4}\\cdot\\overline{x_1x_3}$$\n\n"
    "- NAND 1: $\\overline{x_2x_4}$\n- NAND 2: $\\overline{x_1x_3}$\n- NAND 3 of those two gives $\\bar f$; NAND 4 (both inputs tied) inverts it to $f$.\n\n"
    "**4 two-input NAND gates** (cost 12). The SOP of $f$ needs 4 terms (cost 17).", "PS3 Q10", "PS3 Q10: answer"))

A(h("★ Checklist"))
A(ul([
    "Draw both maps in the formula-sheet layout from memory (0 4 12 8 / 0 1 3 2).",
    "Read a group as an SOP product **and** as a POS sum (opposite bar rules).",
    "List all PIs, mark the EPIs, finish a minimum cover; say 'no EPI' when that happens.",
    "Use don't-cares only when they enlarge a group (Fall 2025 Q1).",
    "Compute cost = gates + inputs, and the saving from sharing terms.",
    "Factor for fan-in 2; spot XOR/XNOR patterns; use $\\bar f$ for NAND-only.",
]))

if __name__ == "__main__":
    replace_doc(DOC, TITLE, B)
