"""Build and publish the reworked, combined ELEC 271 Final Exam Study Notes (Sections 1-6).

Clean, spacious TA-at-a-whiteboard layout:
- One idea per short paragraph; H3 subheadings for each rule/method
- Concrete display-equation example + 1-sentence "Why:" for every rule
- No grey inline-code pills around 0/1; no jammed 4-line bullet walls
- Interactive `steps` and `logicsteps` cards where they genuinely teach
- All Fall 2025 Final & custom exam practice problems integrated into their sections

Run:
    .\\.venv\\Scripts\\python.exe scripts/notes271/final_notes.py
"""

from __future__ import annotations

import json
import re
import sys
import uuid
from pathlib import Path
from types import SimpleNamespace

from open_lecture import digital, schematic
from open_lecture.config import Settings
from open_lecture.schemas import DocumentEdit
from open_lecture.workspace import Workspace

COURSE_ID = "d0b18428-9c03-4bbf-87af-7a1169d667ab"
STUDY_DOC_ID = "6482cfd8-3e61-4b98-84c3-32ff34039087"
PRACTICE_DOC_ID = "97e83fd9-1f3f-4dc3-a20e-c2b35d146776"


def dig(spec: dict) -> str:
    raw = json.dumps(spec, separators=(",", ":"))
    digital.render_svg(raw)  # validate immediately
    return f"```digital\n{raw}\n```"


def sch(source: str) -> str:
    src = source.strip()
    schematic.render_svg(src)  # validate immediately
    return f"```schematic\n{src}\n```"


def S(explanation: str, latex: str = "") -> dict:
    return {"explanation": explanation, "latex": latex}


class Builder:
    def __init__(self) -> None:
        self.blocks: list[dict] = []

    def _add(self, kind: str, **kw) -> None:
        idx = len(self.blocks)
        bid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"elec271/final-cram-v3/{idx}"))
        self.blocks.append({"type": kind, "id": bid, "citations": [], **kw})

    def H1(self, text: str) -> None:
        self._add("heading", level=1, text=text)

    def H2(self, text: str) -> None:
        self._add("heading", level=2, text=text)

    def H3(self, text: str) -> None:
        self._add("heading", level=3, text=text)

    def P(self, text: str) -> None:
        self._add("paragraph", text=text.strip())

    def E(self, latex: str) -> None:
        self._add("equation", latex=latex.strip(), display=True)

    def CALL(self, text: str, tone: str = "info") -> None:
        self._add("callout", text=text.strip(), tone=tone)

    def UL(self, items: list[str]) -> None:
        self._add("list", items=items, ordered=False)

    def OL(self, items: list[str]) -> None:
        self._add("list", items=items, ordered=True)

    def T(self, columns: list[str], rows: list[list[str]]) -> None:
        self._add("table", columns=columns, rows=[[str(c) for c in r] for r in rows])

    def STEPS(self, title: str, items: list[tuple[str, str]]) -> None:
        lines = ["```steps", f'title "{title}"']
        for latex, note in items:
            lines.append(f"$$ {latex} $$")
            lines.append(note)
        lines.append("```")
        self.P("\n".join(lines))

    def LOGICSTEPS(self, title: str, steps: list[tuple[str, dict | str, str]]) -> None:
        lines = ["```logicsteps", f'title "{title}"']
        for step_title, body, note in steps:
            lines.append(f"== {step_title}")
            if isinstance(body, dict):
                raw = json.dumps(body, separators=(",", ":"))
                digital.render_svg(raw)
                lines.append(raw)
            else:
                lines.append(body.strip())
            lines.append("--")
            lines.append(note.strip())
        lines.append("```")
        self.P("\n".join(lines))

    def EX(self, title: str, prompt: str, steps: list[dict], answer: str) -> None:
        self._add("worked_example", title=title, prompt=prompt.strip(), steps=steps, answer=answer.strip())

    def PROB(
        self,
        title: str,
        prompt: str,
        steps: list[dict] | None = None,
        solution: str = "",
        answer: str = "",
        difficulty: str = "intermediate",
    ) -> None:
        kw: dict = {
            "title": title,
            "prompt": prompt.strip(),
            "answer": answer.strip(),
            "difficulty": difficulty,
            "origin": "original",
        }
        if steps:
            kw["steps"] = steps
        if solution:
            kw["solution"] = solution.strip()
        self._add("practice_problem", **kw)


def build_blocks() -> list[dict]:
    b = Builder()

    # =========================================================================
    # OVERVIEW & 2-DAY CRAM PLAN
    # =========================================================================
    b.CALL(
        "**Final Exam Scope (Weeks 1–12 · PS1–PS5 · No VHDL):**\n"
        "- **Tested:** Sections 1–5 complete, Section 6 Lecture 1 (Multiplexers & Shannon's Expansion), plus PS5 decoders, 2-input LUTs, and shifters.\n"
        "- **Not tested:** VHDL, latches, flip-flops, registers, counters, and FSMs (PS6–PS7).\n"
        "- **All-in-one:** Study notes and all exam practice problems (Fall 2025 Final + custom drills) are combined here.",
        tone="info",
    )

    b.T(
        ["Cram Block", "Sections", "Target"],
        [
            ["**Day 1 · Morning**", "1 · Binary & 2 · Boolean Algebra", "Skim Sec 1 (20 min); nail SOP/POS, DeMorgan, NAND/NOR"],
            ["**Day 1 · Afternoon**", "3 · Implementation Technology", "Master CMOS drawing, transistor counts, noise margins, PLA/PAL/LUT"],
            ["**Day 2 · Morning**", "4 · Optimized Logic", "Learn K-maps from scratch: PIs/EPIs, POS, don't-cares, cost, factoring"],
            ["**Day 2 · Afternoon**", "5 · Arithmetic & Blocks + Mock", "Learn 2's comp, adder–subtractor, CLA, MUX/Shannon, shifters, decoders, LUTs"],
        ],
    )

    b.CALL(
        "**Timed Mock Final (50 marks · 90 min):** After Day 2, redo these 8 problems straight through on paper with only the official Formula Sheet:\n"
        "Practice 1.1 [3], 3.1 [6], 4.1 [5], 4.2 [6], 5.1 [2], 5.2 [8], 5.3 [6], 5.4 [10], 5.5 [4].",
        tone="tip",
    )

    # =========================================================================
    # SECTION 1 · BINARY NUMBERS (ULTRA-SHORT CHEAT SHEET)
    # =========================================================================
    b.H1("Section 1 · Binary Numbers (Quick Cheat Sheet)")

    b.P("Binary works just like decimal, except each place is worth 2× the place to its right instead of 10×. Keep these two tables handy and you can do every Section 1 question fast.")

    b.T(
        ["Place", "$2^7$", "$2^6$", "$2^5$", "$2^4$", "$2^3$", "$2^2$", "$2^1$", "$2^0$", "$2^{-1}$", "$2^{-2}$", "$2^{-3}$", "$2^{-4}$"],
        [["Worth", "128", "64", "32", "16", "8", "4", "2", "1", "0.5", "0.25", "0.125", "0.0625"]],
    )

    b.T(
        ["Dec", "Bin", "Hex", "Dec", "Bin", "Hex"],
        [
            ["0", "0000", "0", "8", "1000", "8"],
            ["1", "0001", "1", "9", "1001", "9"],
            ["2", "0010", "2", "10", "1010", "A"],
            ["3", "0011", "3", "11", "1011", "B"],
            ["4", "0100", "4", "12", "1100", "C"],
            ["5", "0101", "5", "13", "1101", "D"],
            ["6", "0110", "6", "14", "1110", "E"],
            ["7", "0111", "7", "15", "1111", "F"],
        ],
    )

    b.H3("The 4 conversion moves")
    b.UL([
        "**Binary → Decimal:** add the place values under every 1. Example: $(1010.01)_2 = 8 + 2 + 0.25 = 10.25$.",
        "**Decimal → Binary (whole part):** divide by 2 repeatedly, keep the remainders, read **bottom to top**. Example: $14 \\to 7\\text{ R }0,\\; 3\\text{ R }1,\\; 1\\text{ R }1,\\; 0\\text{ R }1 \\implies 1110_2$.",
        "**Decimal → Binary (fraction):** multiply the fraction part by 2 repeatedly, keep the digit in front of the point, read **top to bottom**. Stop after $m$ steps if asked for $m$ places.",
        "**Binary ↔ Hex:** group bits in **4s** outward from the binary point (pad outer ends with 0s). Example: $11001.1011_2 = 0001\\;1001\\;.\\;1011 = 19.\\mathrm{B}_{16}$.",
    ])

    b.P("**Octal (1-line rule):** exact same grouping trick as hex, just **3 bits** per digit instead of 4: $10110_2 = 010\\;110 = 26_8$.")

    b.EX(
        "F25 Midterm Q2: Fractions & Truncation Error",
        "Convert (a) $(14.3125)_{10}$ to binary, and (b) $2/3$ to 4 fractional binary places and find the truncation error.",
        [
            S("Whole part 14 = $8+4+2 = 1110_2$. Fraction 0.3125: $\\times 2 = 0.625$ (0), $\\times 2 = 1.25$ (1), $0.25\\times 2 = 0.5$ (0), $0.5\\times 2 = 1.0$ (1).", "(14.3125)_{10} = (1110.0101)_2"),
            S("Multiply $2/3$ by 2 four times: $4/3$ (1), $2/3$ (0), $4/3$ (1), $2/3$ (0).", "(2/3)_{10} \\approx (0.1010)_2 = 0.5 + 0.125 = 0.625"),
            S("Subtract from $2/3$ to get the truncation error.", "\\left|\\frac{2}{3} - \\frac{5}{8}\\right| = \\frac{1}{24} \\approx 0.04167"),
        ],
        "(a) (1110.0101)₂; (b) 0.1010₂ = 0.625, error = 1/24 ≈ 0.04167.",
    )

    b.H2("Section 1 Practice")

    b.PROB(
        "Practice 1.1 · F25 Final Q2(a): 8-Bit Dec / Bin / Hex Table [3 marks]",
        "Fill the missing values using 8-bit unsigned binary:\n"
        "- Row 1: Binary = 01010111\n"
        "- Row 2: Decimal = 37\n"
        "- Row 3: Hex = 2F",
        steps=[
            S("Row 1 (01010111): split into 4-bit nibbles 0101 (5) and 0111 (7). Decimal = $5(16)+7 = 87$.", "87_{10} = 01010111_2 = 57_{16}"),
            S("Row 2 (37): $37 = 32 + 4 + 1 = 00100101_2$. Nibbles 0010 (2) and 0101 (5).", "37_{10} = 00100101_2 = 25_{16}"),
            S("Row 3 (2F): 2 = 0010 and F = 1111, giving 00101111. Decimal = $2(16)+15 = 47$.", "47_{10} = 00101111_2 = 2\\mathrm{F}_{16}"),
        ],
        answer="Row 1: 87 / 01010111 / 57 · Row 2: 37 / 00100101 / 25 · Row 3: 47 / 00101111 / 2F",
        difficulty="introductory",
    )

    b.PROB(
        "Practice 1.2 · Quick Fraction & Hex Drill",
        "Convert $(25.6875)_{10}$ into binary and hexadecimal.",
        steps=[
            S("Whole part 25 = $16 + 8 + 1 = 11001_2$. Fraction 0.6875: $\\times 2 = 1.375$ (1), $0.375\\times 2 = 0.75$ (0), $0.75\\times 2 = 1.5$ (1), $0.5\\times 2 = 1.0$ (1).", "25.6875_{10} = 11001.1011_2"),
            S("Group outward from the binary point in 4s: 0001 1001 . 1011.", "11001.1011_2 = 19.\\mathrm{B}_{16}"),
        ],
        answer="11001.1011₂ = 19.B₁₆",
        difficulty="introductory",
    )

    # =========================================================================
    # SECTION 2 · LOGIC CIRCUITS & BOOLEAN ALGEBRA (SOLID FOUNDATION)
    # =========================================================================
    b.H1("Section 2 · Logic Circuits & Boolean Algebra")

    b.P("Everything in Sections 3, 4, and 5 builds on this section. Master gates, minterms/maxterms, the 7 algebra rules, DeMorgan, and NAND/NOR conversion.")

    b.H2("2.1 Basic Gates, Precedence & Reading Circuits")

    b.P("Every signal is 0 or 1. Without parentheses, do **NOT** ($\\bar{x}$) first, then **AND** ($xy$), then **OR** ($x+y$)—just like exponents, multiplication, and addition in regular math.")

    b.P("**NAND** is AND with a bubble (invert). **NOR** is OR with a bubble. **XOR** ($A\\oplus B$) is 1 when the two inputs are different.")

    b.T(
        ["$A$", "$B$", "AND $AB$", "OR $A+B$", "NAND $\\overline{AB}$", "NOR $\\overline{A+B}$", "XOR $A\\oplus B$"],
        [
            ["0", "0", "0", "0", "1", "1", "0"],
            ["0", "1", "0", "1", "1", "0", "1"],
            ["1", "0", "0", "1", "1", "0", "1"],
            ["1", "1", "1", "1", "0", "0", "0"],
        ],
    )

    b.P("**Reading a gate circuit:** What function $F(A,B,C)$ does the circuit below compute, and what is $F$ when $A=0, B=1, C=0$?")
    b.P(
        dig({
            "kind": "circuit",
            "title": "Gate network F = (A + B)C",
            "nodes": [
                {"id": "A", "gate": "INPUT", "x": 70, "y": 90},
                {"id": "B", "gate": "INPUT", "x": 70, "y": 170},
                {"id": "C", "gate": "INPUT", "x": 250, "y": 250},
                {"id": "G", "gate": "OR", "x": 250, "y": 130},
                {"id": "H", "gate": "AND", "x": 440, "y": 190},
                {"id": "F", "gate": "OUTPUT", "x": 620, "y": 190},
            ],
            "wires": [
                {"start": "A.out", "end": "G.0"},
                {"start": "B.out", "end": "G.1"},
                {"start": "G.out", "end": "H.0"},
                {"start": "C.out", "end": "H.1"},
                {"start": "H.out", "end": "F.0"},
            ],
        })
    )
    b.P("Label each wire left to right: the OR gate outputs $G = A + B$, and the AND gate outputs $F = (A+B)C$. At $(0,1,0)$, $G=1$ and $F = 1\\cdot 0 = 0$.")

    b.H2("2.2 Truth Tables, Minterms, Maxterms & Canonical SOP / POS")

    b.P("A truth table lists every input combination in binary order (000 to 111, with $x_1$ on the left). From any truth table, there are two standard ways to write the formula for $f$.")

    b.H3("Minterms and Canonical SOP (use the 1 rows)")

    b.P("A **minterm** $m_i$ is an AND of all the variables that equals 1 on **only** row $i$ and 0 everywhere else.")
    b.P("**Rule:** look at the bits in row $i$. A 1 bit stays plain; a 0 bit gets a bar.")
    b.E("\\text{Row 5} = 101 \\quad\\Longrightarrow\\quad m_5 = x_1\\,\\bar{x}_2\\,x_3")
    b.P("**Why:** an AND is 1 only when every piece is 1. Here $x_1$, $\\bar{x}_2$, and $x_3$ are all 1 only when $(x_1, x_2, x_3) = (1, 0, 1)$.")

    b.P("To get **Canonical SOP** (sum of products), OR together the minterms of every row where $f = 1$. For example, if $f = 1$ on rows 1, 2, and 5:")
    b.E("f = m_1 + m_2 + m_5 = \\bar{x}_1\\bar{x}_2 x_3 + \\bar{x}_1 x_2\\bar{x}_3 + x_1\\bar{x}_2 x_3 = \\sum m(1, 2, 5)")

    b.H3("Maxterms and Canonical POS (use the 0 rows)")

    b.P("A **maxterm** $M_i$ is an OR of all the variables that equals 0 on **only** row $i$ and 1 everywhere else.")
    b.P("**Rule (opposite of minterms):** a 0 bit stays plain; a 1 bit gets a bar.")
    b.E("\\text{Row 5} = 101 \\quad\\Longrightarrow\\quad M_5 = \\bar{x}_1 + x_2 + \\bar{x}_3")
    b.P("**Why:** an OR is 0 only when every piece is 0. Here $\\bar{x}_1$, $x_2$, and $\\bar{x}_3$ are all 0 only at $(1, 0, 1)$.")

    b.P("To get **Canonical POS** (product of sums), AND together the maxterms of every row where $f = 0$. For example, if $f = 0$ only on rows 0 and 5:")
    b.E("f = M_0 \\cdot M_5 = (x_1 + x_2 + x_3)(\\bar{x}_1 + x_2 + \\bar{x}_3) = \\prod M(0, 5)")

    b.H3("Reference table & complement shortcut")

    b.P("Both forms describe the **same** function—they just split up the rows into the 1 rows ($\\sum m$) and the 0 rows ($\\prod M$).")

    b.T(
        ["Row", "$x_1 x_2 x_3$", "Minterm $m_i$ (1 on this row)", "Maxterm $M_i$ (0 on this row)"],
        [
            ["0", "000", "$\\bar{x}_1\\bar{x}_2\\bar{x}_3$", "$x_1 + x_2 + x_3$"],
            ["1", "001", "$\\bar{x}_1\\bar{x}_2 x_3$", "$x_1 + x_2 + \\bar{x}_3$"],
            ["2", "010", "$\\bar{x}_1 x_2\\bar{x}_3$", "$x_1 + \\bar{x}_2 + x_3$"],
            ["3", "011", "$\\bar{x}_1 x_2 x_3$", "$x_1 + \\bar{x}_2 + \\bar{x}_3$"],
            ["4", "100", "$x_1\\bar{x}_2\\bar{x}_3$", "$\\bar{x}_1 + x_2 + x_3$"],
            ["5", "101", "$x_1\\bar{x}_2 x_3$", "$\\bar{x}_1 + x_2 + \\bar{x}_3$"],
            ["6", "110", "$x_1 x_2\\bar{x}_3$", "$\\bar{x}_1 + \\bar{x}_2 + x_3$"],
            ["7", "111", "$x_1 x_2 x_3$", "$\\bar{x}_1 + \\bar{x}_2 + \\bar{x}_3$"],
        ],
    )

    b.P("**Complement shortcut:** flipping $f$ to $\\bar{f}$ swaps the 1 rows and 0 rows:")
    b.E("f = \\sum m(1,2,4,7) = \\prod M(0,3,5,6) \\quad\\Longrightarrow\\quad \\bar{f} = \\sum m(0,3,5,6) = \\prod M(1,2,4,7)")

    b.EX(
        "Three-Way Light Switch (Description → Canonical SOP & POS)",
        "A light $f(x_1, x_2, x_3)$ turns ON when an **odd** number of switches are 1. Write its canonical SOP and POS.",
        [
            S("Find rows with 1 or 3 ones: 001 (1), 010 (2), 100 (4), 111 (7).", "f = \\sum m(1,2,4,7)"),
            S("Write one minterm per 1 row (0 gets a bar, 1 stays plain).", "f_{\\text{SOP}} = \\bar{x}_1\\bar{x}_2 x_3 + \\bar{x}_1 x_2\\bar{x}_3 + x_1\\bar{x}_2\\bar{x}_3 + x_1 x_2 x_3"),
            S("The leftover rows 0, 3, 5, 6 are the 0 rows. Write one maxterm per 0 row (0 stays plain, 1 gets a bar).", "f_{\\text{POS}} = (x_1+x_2+x_3)(x_1+\\bar{x}_2+\\bar{x}_3)(\\bar{x}_1+x_2+\\bar{x}_3)(\\bar{x}_1+\\bar{x}_2+x_3)"),
        ],
        "f = Σm(1,2,4,7) = ΠM(0,3,5,6).",
    )

    b.H2("2.3 The 7 Boolean Laws You Actually Use")

    b.P("The full axiom list is on Page 1 of your Formula Sheet. Remember there is **no subtraction or division** ($x + x = x$, never $2x$). These 7 laws do almost all the work:")

    b.T(
        ["Law", "SOP Form", "POS Form", "What it does"],
        [
            ["Constants", "$x\\cdot 0=0,\\; x\\cdot 1=x,\\; x\\bar{x}=0$", "$x+1=1,\\; x+0=x,\\; x+\\bar{x}=1$", "Drop 0s, 1s, duplicates"],
            ["Distributive", "$x(y+z)=xy+xz$", "$x+yz=(x+y)(x+z)$", "Factor or expand `+` over `·`"],
            ["Absorption", "$x+xy=x$", "$x(x+y)=x$", "Delete a bigger term with $x$"],
            ["Combining", "$xy+x\\bar{y}=x$", "$(x+y)(x+\\bar{y})=x$", "Drop a variable that flips"],
            ["Simplification", "$x+\\bar{x}y=x+y$", "$x(\\bar{x}+y)=xy$", "Drop $\\bar{x}$ next to $x$"],
            ["DeMorgan", "$\\overline{xy}=\\bar{x}+\\bar{y}$", "$\\overline{x+y}=\\bar{x}\\bar{y}$", "Push bar in, swap `·` ↔ `+`"],
            ["Consensus", "$xy+yz+\\bar{x}z=xy+\\bar{x}z$", "$(x+y)(y+z)(\\bar{x}+z)=(x+y)(\\bar{x}+z)$", "Drop the redundant $yz$ term"],
        ],
    )

    b.STEPS(
        "Proof of Simplification: x + NOT(x)y = x + y",
        [
            ("x + \\bar{x}y", "Start with the left side."),
            ("\\hl{(x + \\bar{x})(x + y)}", "Apply Distributive POS form: $A + BC = (A+B)(A+C)$."),
            ("\\hl{1} \\cdot (x + y)", "Since $x + \\bar{x} = 1$, the first factor drops out."),
            ("\\hl{x + y}", "Done. Use this shortcut whenever you see $x + \\bar{x}y$."),
        ],
    )

    b.H3("Fast DeMorgan recipe (complementing any expression)")
    b.P("To find $\\bar{f}$ without dropping parentheses: **keep all parentheses**, swap every AND (`·`) with OR (`+`), and flip every letter ($x \\leftrightarrow \\bar{x}$).")
    b.E("f = x_1(\\bar{x}_2 + x_3) + \\bar{x}_1 x_2 \\quad\\Longrightarrow\\quad \\bar{f} = (\\bar{x}_1 + x_2\\bar{x}_3)(x_1 + \\bar{x}_2)")
    b.P("**Watch the Consensus trap:** in $x_1\\bar{x}_2 + \\bar{x}_1 x_3$, the consensus term is $\\bar{x}_2 x_3$ (the exact partners of $x_1$ and $\\bar{x}_1$), NOT $x_2 x_3$.")

    b.H2("2.4 Two-Level NAND–NAND & NOR–NOR Conversion")

    b.P("CMOS builds NAND and NOR smaller and faster than AND and OR, so exams often ask you to convert a 2-level circuit to all-NAND or all-NOR.")

    b.H3("SOP (AND–OR) → NAND–NAND")
    b.P("Replace every AND gate and the final OR gate with **NAND** gates. Two bubbles placed back-to-back on a wire cancel out, and DeMorgan turns an inverted-input OR into a NAND.")
    b.P("**Single-literal trap:** if a single variable (like $x_2$) goes straight into the final OR without an AND gate, you **must invert it** with `NAND(x2, x2)` before feeding the final NAND.")
    b.E("f = x_2 + x_1\\bar{x}_3 = \\overline{\\overline{x_2} \\cdot \\overline{x_1\\bar{x}_3}}")

    b.H3("POS (OR–AND) → NOR–NOR")
    b.P("Exact mirror image: replace every OR gate and the final AND gate with **NOR** gates, and invert any single variable that feeds the final NOR directly.")

    b.H2("2.5 Quick Minor Topics: Venn & Timing Diagrams")

    b.P("**Venn diagrams:** two expressions are equal iff they shade the exact same regions. Below, $\\overline{xy}$ (outside the overlap) matches $\\bar{x} + \\bar{y}$ (outside $x$ union outside $y$).")
    b.P(
        dig({
            "kind": "venn",
            "title": "DeMorgan: NOT(x*y) = NOT x + NOT y",
            "variables": ["x", "y"],
            "shaded": [0, 1, 2],
        })
    )

    b.P("**Timing diagrams:** just a truth table turned sideways—read each column vertically. Below, $(A,B) = 00\\to 1,\\; 01\\to 1,\\; 10\\to 0,\\; 11\\to 1$, which gives $f = \\bar{A} + B$.")
    b.P(
        dig({
            "kind": "timing",
            "title": "Read timing waveforms vertically",
            "unit": "equal intervals; zero delay",
            "signals": [
                {"name": "A", "wave": "0011"},
                {"name": "B", "wave": "0101"},
                {"name": "f", "wave": "1101"},
            ],
        })
    )

    b.H2("Section 2 Practice")

    b.PROB(
        "Practice 2.1 · F25 Midterm Q1: Canonical SOP → Min SOP → NAND-Only",
        "Given $f(x_1, x_2, x_3) = \\sum m(2,3,4,6,7)$: (a) write the canonical SOP, (b) simplify to minimum SOP, and (c) build it using **NAND gates only** (true inputs only).",
        steps=[
            S("(a) Write minterms for rows 010, 011, 100, 110, 111.", "f = \\bar{x}_1 x_2\\bar{x}_3 + \\bar{x}_1 x_2 x_3 + x_1\\bar{x}_2\\bar{x}_3 + x_1 x_2\\bar{x}_3 + x_1 x_2 x_3"),
            S("(b) Combine $m_2+m_3=\\bar{x}_1 x_2$ and $m_6+m_7=x_1 x_2$, which combine to $x_2$. Then use Simplification ($x_2 + x_1\\bar{x}_2\\bar{x}_3 = x_2 + x_1\\bar{x}_3$).", "f = x_2 + x_1\\bar{x}_3"),
            S("(c) Invert $x_3$ with NAND(x3,x3), build NAND(x1, NOT x3), and invert the lone literal $x_2$ with NAND(x2,x2) before feeding the final NAND.", "f = \\overline{\\overline{x_2} \\cdot \\overline{x_1\\bar{x}_3}}"),
        ],
        answer="f = x₂ + x₁x̄₃; 4 two-input NAND gates.",
        difficulty="intermediate",
    )

    b.P("**NAND-only solution diagram for Practice 2.1** (note `Nx2` inverting the single literal $x_2$):")
    b.P(
        dig({
            "kind": "circuit",
            "title": "Practice 2.1: NAND-only circuit",
            "nodes": [
                {"id": "x1", "gate": "INPUT", "x": 70, "y": 80},
                {"id": "x3", "gate": "INPUT", "x": 70, "y": 160},
                {"id": "x2", "gate": "INPUT", "x": 70, "y": 250},
                {"id": "Nx3", "gate": "NAND", "x": 220, "y": 160, "inputs": 2},
                {"id": "Nx2", "gate": "NAND", "x": 220, "y": 250, "inputs": 2},
                {"id": "P", "gate": "NAND", "x": 390, "y": 120},
                {"id": "Out", "gate": "NAND", "x": 560, "y": 185},
                {"id": "f", "gate": "OUTPUT", "x": 720, "y": 185},
            ],
            "wires": [
                {"start": "x3.out", "end": "Nx3.0"},
                {"start": "x3.out", "end": "Nx3.1"},
                {"start": "x2.out", "end": "Nx2.0"},
                {"start": "x2.out", "end": "Nx2.1"},
                {"start": "x1.out", "end": "P.0"},
                {"start": "Nx3.out", "end": "P.1"},
                {"start": "P.out", "end": "Out.0"},
                {"start": "Nx2.out", "end": "Out.1"},
                {"start": "Out.out", "end": "f.0"},
            ],
        })
    )

    b.PROB(
        "Practice 2.2 · Exam Q11: Boolean Proof Trap, Canonical Forms & Timing [7 marks]",
        "(a) [3] Prove or disprove: $f = x_1\\bar{x}_2 + \\bar{x}_1 x_3 + x_2 x_3$ equals $g = x_1\\bar{x}_2 + \\bar{x}_1 x_3$.\n"
        "(b) [2] Write the canonical SOP ($\\sum m$) and canonical POS ($\\prod M$) of $g(x_1, x_2, x_3)$.\n"
        "(c) [2] Given $x_1 = 00110011$, $x_2 = 01010101$, $x_3 = 00001111$, write the 8-bit output string for $g$.",
        steps=[
            S("(a) Test $(x_1,x_2,x_3) = (1,1,1)$: $f(1,1,1) = 1$, while $g(1,1,1) = 0$. One counterexample disproves it! (The real consensus term would be $\\bar{x}_2 x_3$, not $x_2 x_3$.)", "f(1,1,1) = 1 \\neq 0 = g(1,1,1) \\implies f \\neq g"),
            S("(b) $g = x_1\\bar{x}_2 + \\bar{x}_1 x_3$ equals 1 on rows 001, 011, 100, 101 (minterms 1, 3, 4, 5). The remaining rows are the maxterms.", "g = \\sum m(1,3,4,5) = \\prod M(0,2,6,7)"),
            S("(c) Read each column $(x_1,x_2,x_3)$: 000→0, 010→0, 100→1, 110→0, 001→1, 011→1, 101→1, 111→0.", "g = 00101110"),
        ],
        answer="(a) f ≠ g (at 111); (b) Σm(1,3,4,5) = ΠM(0,2,6,7); (c) 00101110.",
        difficulty="intermediate",
    )

    # =========================================================================
    # SECTION 3 · IMPLEMENTATION TECHNOLOGY (THOROUGH & SUPER CLEAR)
    # =========================================================================
    b.H1("Section 3 · Implementation Technology")

    b.P("This section looks scary because it mixes voltages, transistors, and chip names—but there are only 5 straightforward ideas. Take them one at a time.")

    b.H2("3.1 Voltage Levels & Noise Margins")

    b.P("On a real wire, logic 0 is a low voltage (near 0 V) and logic 1 is a high voltage (near $V_{DD}$). Wires pick up electrical noise, so the **sender** promises a strict voltage while the **receiver** accepts a wider band.")

    b.T(
        ["Symbol", "Meaning"],
        [
            ["$V_{OH}$", "Lowest voltage the **sender** guarantees for a 1"],
            ["$V_{IH}$", "Lowest voltage the **receiver** still reads as 1"],
            ["$V_{IL}$", "Highest voltage the **receiver** still reads as 0"],
            ["$V_{OL}$", "Highest voltage the **sender** allows for a 0"],
        ],
    )

    b.P("The gap between $V_{IL}$ and $V_{IH}$ is the **undefined zone** (voltages here can be misread). Always check $V_{OL} < V_{IL} < V_{IH} < V_{OH}$.")

    b.E("NM_H = V_{OH} - V_{IH}, \\qquad NM_L = V_{IL} - V_{OL}")

    b.P("**Example:** If $V_{OH}=4.6\\,\\text{V},\\; V_{IH}=3.5\\,\\text{V},\\; V_{IL}=1.5\\,\\text{V},\\; V_{OL}=0.3\\,\\text{V}$, then $NM_H = 4.6 - 3.5 = 1.1\\,\\text{V}$ and $NM_L = 1.5 - 0.3 = 1.2\\,\\text{V}$.")
    b.P("**Why it matters:** $NM_H = 1.1\\,\\text{V}$ means a HIGH wire can take up to $1.1\\,\\text{V}$ of noise before the receiver misreads it.")

    b.H2("3.2 Transistors as Switches (NMOS vs. PMOS)")

    b.P("Treat every MOSFET as a simple on/off switch controlled by its gate input (this table is on Page 2 of your Formula Sheet):")

    b.T(
        ["Transistor", "ON when input is", "Where it sits in CMOS"],
        [
            ["**NMOS** (no bubble)", "**1** ($V_{DD}$)", "Bottom (**PDN** — pulls $f$ down to Gnd = 0)"],
            ["**PMOS** (has bubble)", "**0** (0 V)", "Top (**PUN** — pulls $f$ up to $V_{DD}$ = 1)"],
        ],
    )

    b.P("Every CMOS gate has the same sandwich layout: **PMOS on top, NMOS on the bottom, output $f$ in the middle.**")

    b.H3("Why old Resistor-Load NMOS wasted power")
    b.P("Older chips put NMOS switches on the bottom and a plain resistor on top. Look at this resistor-load NAND—what happens when $A = 1$ and $B = 1$?")
    b.P(
        sch("""
terminal 0,6 "VDD" above
R1 0,6 -> 0,4 "pull-up"
S1 0,4 -> 0,2 "A"
S2 0,2 -> 0,0 "B"
wire 0,4 -> 2,4
terminal 2,4 "f" right
ground 0,0
""")
    )
    b.P("When $A = B = 1$, both switches close and pull $f$ down to 0 ($f = \\overline{AB}$). The problem is that current keeps flowing from $V_{DD}$ through the resistor straight to Gnd, wasting **static power** the whole time $f$ stays 0.")

    b.H2("3.3 Drawing Any Static CMOS Gate (The Easy 3-Shape Rule)")

    b.P("**CMOS** replaces that resistor with a **PMOS network (PUN)** on top. Because top and bottom are exact opposites, one side is always OFF—so **zero static current** flows.")

    b.P("Every wiring connection follows just two rules:")
    b.UL([
        "**AND** ($\\cdot$) = **series** (stacked one under the other)",
        "**OR** ($+$) = **parallel** (side by side)",
    ])

    b.P("Draw one half **normal** (matching the formula) and the other half **swapped** (series ↔ parallel). Always label every transistor with the **plain** letter ($x_1$, never $\\bar{x}_1$):")

    b.T(
        ["Shape of $f$", "PMOS (top)", "NMOS (bottom)"],
        [
            ["**Every letter barred:** $\\bar{x}_1 + \\bar{x}_2\\bar{x}_3$", "**normal**", "swapped"],
            ["**One bar over plain letters:** $\\overline{x_1 + x_2 x_3}$", "swapped", "**normal**"],
            ["**No bars at all:** $x_1 + x_2 x_3$", "swapped", "**normal**, then add a 2T NOT on the output"],
        ],
    )

    b.P("**Watch it step by step** (click Next on each card):")

    b.LOGICSTEPS(
        "Shape 1 — Every letter barred: f = NOT x1 + NOT x2 NOT x3",
        [
            (
                "PMOS (top) normal",
                {"kind": "cmos", "title": "f = NOT x1 + NOT x2 NOT x3", "pdn": {"series": [{"gate": "x1"}, {"parallel": [{"gate": "x2"}, {"gate": "x3"}]}]}, "show": "pun"},
                "Read $\\bar{x}_1 + \\bar{x}_2\\bar{x}_3$ directly onto PMOS: $x_1$ in **parallel** with ($x_2$ in **series** with $x_3$).",
            ),
            (
                "NMOS (bottom) swapped",
                {"kind": "cmos", "title": "f = NOT x1 + NOT x2 NOT x3", "pdn": {"series": [{"gate": "x1"}, {"parallel": [{"gate": "x2"}, {"gate": "x3"}]}]}},
                "Keep the exact same letters and swap series ↔ parallel: $x_1$ in **series** with ($x_2$ in **parallel** with $x_3$). Done!",
            ),
        ],
    )

    b.LOGICSTEPS(
        "Shape 2 — One bar over plain letters: f = NOT(x1 + x2 x3)",
        [
            (
                "NMOS (bottom) normal",
                {"kind": "cmos", "title": "f = NOT(x1 + x2 x3)", "pdn": {"parallel": [{"gate": "x1"}, {"series": [{"gate": "x2"}, {"gate": "x3"}]}]}, "show": "pdn"},
                "Read $x_1 + x_2 x_3$ directly onto NMOS: $x_1$ in **parallel** with ($x_2$ in **series** with $x_3$).",
            ),
            (
                "PMOS (top) swapped",
                {"kind": "cmos", "title": "f = NOT(x1 + x2 x3)", "pdn": {"parallel": [{"gate": "x1"}, {"series": [{"gate": "x2"}, {"gate": "x3"}]}]}},
                "Swap series ↔ parallel for PMOS: $x_1$ in **series** with ($x_2$ in **parallel** with $x_3$). Done!",
            ),
        ],
    )

    b.P("**The 3 starter CMOS gates** — check how every top half is the series ↔ parallel mirror of the bottom half:")
    b.P(dig({"kind": "cmos", "title": "CMOS Inverter (2T)", "pdn": {"gate": "A"}}))
    b.P(dig({"kind": "cmos", "title": "CMOS 2-NAND (4T): NMOS series", "pdn": {"series": [{"gate": "A"}, {"gate": "B"}]}}))
    b.P(dig({"kind": "cmos", "title": "CMOS 2-NOR (4T): NMOS parallel", "pdn": {"parallel": [{"gate": "A"}, {"gate": "B"}]}}))

    b.H3("Transistor counting shortcut")
    b.T(
        ["Gate", "Static CMOS Transistors"],
        [
            ["NOT", "2"],
            ["$n$-input NAND or NOR", "$2n$"],
            ["$n$-input AND or OR", "$2n + 2$ (NAND/NOR + 2T inverter)"],
            ["Single complex inverting gate", "$2 \\times (\\text{number of NMOS transistors})$"],
        ],
    )

    b.EX(
        "PS2 Q1: Counting Transistors in a Drawn Schematic",
        "A circuit uses **3 NOT gates**, **4 three-input AND gates**, and **1 four-input OR gate**. How many CMOS transistors does it need?",
        [
            S("3 NOT gates: $3 \\times 2 = 6$.", "3 \\times 2 = 6"),
            S("4 three-input AND gates: each is 3-NAND (6T) + inverter (2T) = 8T.", "4 \\times 8 = 32"),
            S("1 four-input OR gate: 4-NOR (8T) + inverter (2T) = 10T. Add them up.", "6 + 32 + 10 = 48\\text{ transistors}"),
        ],
        "48 transistors.",
    )

    b.H2("3.4 Going Both Ways: Factor Before CMOS & Reading a Drawn CMOS Gate")

    b.EX(
        "Ch 3 Slides 54 & 56: Minimal CMOS for F = xy + xz and F = xy + xz + yz",
        "Design minimal static CMOS circuits for (a) $F = xy + xz$ and (b) $F = xy + xz + yz$.",
        [
            S("(a) Always factor first to save transistors: $F = x(y+z)$. No bars → Shape 3! Build $G = \\overline{x(y+z)}$ first: NMOS has $x$ in series with $(y \\parallel z)$ (3 NMOS), PMOS is the dual (3 PMOS).", "G = \\overline{x(y+z)}"),
            S("(a) Add a 2T output inverter to flip $G$ to $F$. Total = $3 + 3 + 2 = 8$ transistors.", "F = \\bar{G} = x(y+z)\\quad (8\\text{T})"),
            S("(b) Factor $F = x(y+z) + yz$. Build $G = \\overline{x(y+z) + yz}$ (5 NMOS + 5 PMOS), plus a 2T inverter = 12 transistors.", "F = \\overline{\\overline{x(y+z) + yz}}\\quad (12\\text{T})"),
        ],
        "(a) 8 transistors; (b) 12 transistors.",
    )

    b.P("**Going backward (PS2 Q4):** How do you read $f(A,B,C,D)$ from a drawn CMOS circuit?")
    b.P(
        dig({
            "kind": "cmos",
            "title": "PS2 Q4: Read the bottom NMOS network",
            "pdn": {"series": [{"gate": "A"}, {"parallel": [{"gate": "D"}, {"series": [{"gate": "B"}, {"gate": "C"}]}]}]},
        })
    )
    b.P("Ignore the top PMOS half and just read the bottom NMOS path to Gnd: `A` is in **series** with (`D` in **parallel** with `B` series `C`), so the bottom conducts when $\\bar{f} = A(D + BC)$.")
    b.E("f = \\overline{A(D + BC)} = \\bar{A} + \\bar{D}(\\bar{B} + \\bar{C}) = \\sum m(0,1,2,3,4,5,6,7,8,10,12)")

    b.H2("3.5 Chips: 7400, PLA, PAL, CPLD, FPGA (LUTs) & ASIC")

    b.T(
        ["Chip", "How it builds logic", "Main trade-off"],
        [
            ["**7400 Series**", "Fixed tiny chips (a few gates)", "Simple, too small for big systems"],
            ["**PLA**", "Programmable AND + Programmable OR", "Very flexible (shares terms); slower & costlier"],
            ["**PAL**", "Programmable AND + Fixed OR + macrocell", "Cheaper & faster than PLA; less flexible"],
            ["**CPLD**", "Many PAL-like blocks + routing + macrocells", "Nonvolatile (keeps config off); ~10k gates"],
            ["**FPGA**", "Grid of **LUTs** + flip-flops + routing", "Huge capacity; **no AND/OR planes**; volatile SRAM"],
            ["**ASIC / Custom**", "Full-custom, Standard Cells, Gate Arrays", "Fastest & smallest; expensive & slow to design"],
        ],
    )

    b.H3("How an FPGA Lookup Table (LUT) works")
    b.P("A $k$-input LUT does not use AND/OR gates at all. It stores all $2^k$ output bits of a truth table inside tiny **SRAM memory cells**, and uses a **$2^k$-to-1 MUX** driven by the $k$ inputs to pick the right row.")
    b.P("A 2-input LUT holds **4** bits; a 3-input LUT holds **8** bits; commercial FPGAs usually use 4-to-6-input LUTs.")

    b.H2("3.6 Delay, Fan-In, Fan-Out & Tri-State Buffers")

    b.UL([
        "**Rise time ($t_r$):** time for a node voltage to climb from **10% to 90%** of $V_{DD}$.",
        "**Propagation delay ($t_p$):** time from an input changing to the output changing.",
        "**Fan-in (inputs to one gate):** a $K$-input gate stacks $K$ transistors in **series**. That increases delay AND raises $V_{OL}$ (shrinking your noise margin!). That is why real gates cap fan-in around 2–4.",
        "**Fan-out (gates driven by one output):** each extra gate adds capacitance ($C_n = nC$), so delay grows linearly with $n$. Fix it by inserting a **buffer** ($f = x$, built with bigger transistors).",
        "**Tri-state buffer:** has input $x$, output $f$, and enable $e$. When $e=1$, $f=x$; when $e=0$, output disconnects into **high-impedance ($Z$)**. Two tri-state buffers enabled by $s$ and $\\bar{s}$ share one wire to make a 2-to-1 MUX.",
    ])

    b.H2("Section 3 Practice")

    b.PROB(
        "Practice 3.1 · F25 Final Q5: CMOS Gate Analysis & ON/OFF Table [6 marks]",
        "In a 2-input CMOS NAND gate, $T_1, T_2$ are parallel PMOS (gates $x_1, x_2$) and $T_3, T_4$ are series NMOS (gates $x_1, x_2$).\n"
        "(a) [3] Identify the logic function $f(x_1, x_2)$.\n"
        "(b) [3] Fill in on or off for $T_1, T_2, T_3, T_4$ and output $f$ across all four rows.",
        solution=(
            "**(a)** Both series NMOS ($T_3, T_4$) must turn ON to pull $f$ to Gnd, which happens only when $x_1=x_2=1$. So $\\bar{f} = x_1 x_2$, giving $f = \\overline{x_1 x_2}$ (2-NAND).\n\n"
            "**(b)** PMOS ($T_1,T_2$) is ON when its gate is 0; NMOS ($T_3,T_4$) is ON when its gate is 1:\n\n"
            "| $x_1$ | $x_2$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $f$ |\n"
            "|---|---|---|---|---|---|---|\n"
            "| 0 | 0 | on | on | off | off | 1 |\n"
            "| 0 | 1 | on | off | off | on | 1 |\n"
            "| 1 | 0 | off | on | on | off | 1 |\n"
            "| 1 | 1 | off | off | on | on | 0 |"
        ),
        answer="f = NOT(x₁x₂); only row 11 turns both NMOS on and pulls f to 0.",
        difficulty="introductory",
    )

    b.PROB(
        "Practice 3.2 · PS2 Q3 & Q5: Missing PUN & Simplify Before CMOS",
        "(a) **PS2 Q3:** An NMOS PDN has $x_2$ in parallel with series $(x_1, x_3)$. Find the dual PMOS PUN and $f$.\n"
        "(b) **PS2 Q5:** Simplify $f(x_1,x_2,x_3,x_4) = \\sum m(0,1,2,4,6,8,10,12,14)$ and design its CMOS circuit.",
        steps=[
            S("(a) Bottom NMOS conducts on $x_2 + x_1 x_3$, so $f = \\overline{x_2 + x_1 x_3}$. Swap series ↔ parallel for top PMOS: $x_2$ in series with $(x_1 \\parallel x_3)$ (6 transistors).", "f = \\overline{x_2 + x_1 x_3}"),
            S("(b) All 8 even minterms ($x_4=0$) collapse to $\\bar{x}_4$; row 1 (0001) pairs with row 0 (0000) to give $\\bar{x}_1\\bar{x}_2\\bar{x}_3$.", "f = \\bar{x}_4 + \\bar{x}_1\\bar{x}_2\\bar{x}_3"),
            S("(b) Notice every letter is barred (Shape 1)! Top PMOS is normal: $x_4$ parallel $(x_1\\text{ series }x_2\\text{ series }x_3)$. Bottom NMOS is swapped: $x_4$ series $(x_1 \\parallel x_2 \\parallel x_3)$. 8 transistors, no inverter needed!", "\\bar{f} = x_4(x_1 + x_2 + x_3)"),
        ],
        answer="(a) 6T, PUN = x₂ series (x₁ || x₃); (b) 8T, no inverter needed.",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 3.3 · Exam Q12: Noise Margins, PLDs, Fan-In & Tri-State [7 marks]",
        "(a) [2] A logic family has $V_{OH}=4.6\\,\\text{V},\\; V_{IH}=3.3\\,\\text{V},\\; V_{IL}=1.4\\,\\text{V},\\; V_{OL}=0.2\\,\\text{V}$. Find $NM_H$ and $NM_L$.\n"
        "(b) [2] Compare a PLA, a PAL, and an FPGA LUT.\n"
        "(c) [3] Why does high fan-in hurt speed and $V_{OL}$, and how do two tri-state buffers make a 2-to-1 MUX?",
        steps=[
            S("(a) Subtract the sender and receiver thresholds.", "NM_H = 4.6 - 3.3 = 1.3\\,\\text{V}, \\qquad NM_L = 1.4 - 0.2 = 1.2\\,\\text{V}"),
            S("(b) PLA: programmable AND + programmable OR. PAL: programmable AND + fixed OR (cheaper/faster, less flexible). FPGA LUT: $2^k$ SRAM bits storing the truth table + a MUX (no AND/OR planes)."),
            S("(c) High fan-in puts $K$ transistors in series, raising resistance/capacitance (slower) and voltage drop across the pull-down path (higher $V_{OL}$, smaller noise margin). Two tri-state buffers on one wire—enabled by $s$ (for $w_1$) and $\\bar{s}$ (for $w_0$)—ensure one drives the wire while the other stays disconnected ($Z$)."),
        ],
        answer="(a) 1.3 V, 1.2 V; (b) PLA/PAL/LUT; (c) series transistors + tri-state MUX.",
        difficulty="intermediate",
    )

    # =========================================================================
    # SECTION 4 · OPTIMIZED LOGIC IMPLEMENTATION (TAUGHT FROM SCRATCH)
    # =========================================================================
    b.H1("Section 4 · Optimized Logic Implementation (From Scratch)")

    b.P("If you skipped Section 4, relax—it is actually the most visual, mechanical part of the exam. A **Karnaugh map (K-map)** is just a truth table arranged as a grid so neighboring squares differ by **1 variable**. Circling neighbors replaces Boolean algebra.")

    b.H2("4.1 How to Draw & Fill a K-Map")

    b.CALL(
        "**Formula Sheet Layout (required on the exam):**\n"
        "Put **$x_1 x_2$ across the top columns** (00, 01, 11, 10) and **$x_3$** or **$x_3 x_4$** **down the side rows** (00, 01, 11, 10).\n"
        "Notice **11 comes before 10** (Gray order) so moving 1 square—or wrapping off an edge to the opposite side—always flips **exactly 1 bit**.",
        tone="warning",
    )

    b.P("Here is where every minterm number $m_0$–$m_{15}$ lands on the Formula Sheet 4-variable K-map:")

    b.T(
        ["$x_3 x_4 \\backslash x_1 x_2$", "00", "01", "11", "10"],
        [
            ["00", "$m_0$", "$m_4$", "$m_{12}$", "$m_8$"],
            ["01", "$m_1$", "$m_5$", "$m_{13}$", "$m_9$"],
            ["11", "$m_3$", "$m_7$", "$m_{15}$", "$m_{11}$"],
            ["10", "$m_2$", "$m_6$", "$m_{14}$", "$m_{10}$"],
        ],
    )

    b.H3("The 3 grouping rules")
    b.OL([
        "**Power-of-2 rectangles only:** circle 1, 2, 4, 8, or 16 cells (never 3, 6, or diagonals).",
        "**Wraparound is legal:** top touches bottom, left touches right, and all 4 corners form one legal 4-cell group.",
        "**Bigger group = fewer letters:** a group of $2^k$ cells drops $k$ variables. Keep only the variables that stay constant inside the rectangle; drop any variable that changes between 0 and 1.",
    ])

    b.H2("4.2 Minimum SOP, Prime Implicants & Essential PIs")

    b.P("For SOP, circle the **1s**. Look at $f(x_1, x_2, x_3) = \\sum m(1, 2, 3, 5)$ below. *(Note: the SVG renderer puts $x_1$ on rows and $x_2 x_3$ on columns, which gives the exact same minterms and groups.)*")
    b.P(
        dig({
            "kind": "kmap",
            "title": "PS3 Q1: Minimum SOP",
            "variables": ["x1", "x2", "x3"],
            "ones": [1, 2, 3, 5],
            "groups": [
                {"cells": [2, 3], "label": "x1=0, x2=1 -> NOT x1 * x2"},
                {"cells": [1, 5], "label": "x2=0, x3=1 -> NOT x2 * x3"},
            ],
        })
    )
    b.P("In group {2, 3}, $x_1=0$ and $x_2=1$ stay constant while $x_3$ changes → $\\bar{x}_1 x_2$. In group {1, 5}, $x_2=0$ and $x_3=1$ stay constant → $\\bar{x}_2 x_3$.")
    b.E("f_{\\text{SOP}} = \\bar{x}_1 x_2 + \\bar{x}_2 x_3")

    b.H3("PIs and EPIs (exam vocabulary)")
    b.UL([
        "**Implicant:** any legal rectangle of 1s (and optional don't-cares) containing no 0s.",
        "**Prime Implicant (PI):** a rectangle that **cannot grow any bigger** without hitting a 0.",
        "**Essential Prime Implicant (EPI):** a PI that covers at least one 1 that **no other PI covers**. You must pick every EPI.",
    ])
    b.P("**3-step algorithm:** (1) Find all PIs. (2) Lock in every EPI first. (3) If any 1 is still uncovered, pick the cheapest leftover PIs.")

    b.H2("4.3 Minimum POS (Grouping 0s) & Don't-Cares")

    b.H3("Minimum POS: circle the 0s")
    b.P("Circle the largest rectangles of **0s** using the same rules, then write a **sum term** for each group using the **maxterm sign rule**: constant 0 stays plain ($x$), constant 1 gets a bar ($\\bar{x}$).")
    b.P("*(Backup method: find minimum SOP of $\\bar{f}$ by treating 0s as 1s, then apply DeMorgan once.)*")

    b.P("**Same function (PS3 Q1) as minimum POS:** circle zero-groups {0, 4} and {6, 7}:")
    b.P(
        dig({
            "kind": "kmap",
            "title": "PS3 Q1: Minimum POS (group zeros)",
            "variables": ["x1", "x2", "x3"],
            "ones": [1, 2, 3, 5],
            "target": 0,
            "groups": [
                {"cells": [0, 4], "label": "x2=0, x3=0 -> (x2 + x3)"},
                {"cells": [6, 7], "label": "x1=1, x2=1 -> (NOT x1 + NOT x2)"},
            ],
        })
    )
    b.E("f_{\\text{POS}} = (x_2 + x_3)(\\bar{x}_1 + \\bar{x}_2)")

    b.H3("Don't-Cares (D or X)")
    b.P("Some input rows can never happen (like 1010–1111 in BCD). Treat each **d** as a wildcard: include it in a group **only if it makes a required group bigger**. Never add a group just to cover leftover **d** cells.")
    b.P("**5-variable K-map note:** draw two 4-variable maps side by side ($x_5=0$ and $x_5=1$). Cells in the exact same position on both maps are neighbors and drop $x_5$.")

    b.H2("4.4 Circuit Cost & Multiple-Output Sharing")

    b.E("\\text{Cost} = (\\text{number of gates}) + (\\text{total number of gate inputs})")

    b.UL([
        "**Complemented inputs:** if $\\bar{x}_i$ is available, don't count NOT gates. If only true inputs are available, add +2 (1 gate + 1 input) per inverted variable (shared if used more than once).",
        "**Single-literal term:** a lone variable like $x_2$ going straight into the final OR needs no AND gate.",
        "**Multi-output sharing:** when building $f_1$ and $f_2$ together, a shared AND gate is built only **once**. Sharing a smaller product term between both outputs often beats optimizing $f_1$ and $f_2$ separately.",
    ])

    b.H2("4.5 Multilevel Synthesis: Factoring, Decomposition & Multilevel NAND/NOR")

    b.P("Two-level SOP/POS fails when gates have a **maximum fan-in** (like 2-input gates) or when terms repeat. Multilevel circuits add extra levels of delay in exchange for way fewer gates.")

    b.H3("Factoring (Distributive Law)")
    b.P("Pull out common letters just like high-school algebra to shrink fan-in:")
    b.E("x_1 x_3 x_6 + x_1 x_4 x_5 x_6 + x_2 x_3 x_7 + x_2 x_4 x_5 x_7 = (x_1 x_6 + x_2 x_7)(x_3 + x_4 x_5)")
    b.P("Now every single gate has fan-in 2.")

    b.H3("Functional Decomposition")
    b.P("Spot a repeated mini-function (like $g = x_3 \\oplus x_4$) and build it once:")
    b.E("f = x_1(\\bar{x}_3 x_4 + x_3\\bar{x}_4) + x_2(\\bar{x}_3\\bar{x}_4 + x_3 x_4) = x_1 g + x_2\\bar{g}")
    b.P("That cuts the cost from 25 down to 14.")

    b.H3("Tracing a multilevel NAND–NOR circuit (Ch 4 Ex 8.9)")
    b.P("To analyze a drawn multilevel NAND–NOR network, work backward from $f$ using DeMorgan at each gate:")
    b.P(
        dig({
            "kind": "circuit",
            "title": "Ex 8.9: Multilevel NAND-NOR network",
            "nodes": [
                {"id": "x1", "gate": "INPUT", "x": 70, "y": 80},
                {"id": "x2", "gate": "INPUT", "x": 70, "y": 150},
                {"id": "x3", "gate": "INPUT", "x": 70, "y": 230},
                {"id": "x4", "gate": "INPUT", "x": 70, "y": 310},
                {"id": "x5", "gate": "INPUT", "x": 450, "y": 310},
                {"id": "P1", "gate": "NAND", "x": 230, "y": 180},
                {"id": "P2", "gate": "NAND", "x": 400, "y": 115},
                {"id": "P3", "gate": "NAND", "x": 400, "y": 250},
                {"id": "P4", "gate": "NOR", "x": 580, "y": 180},
                {"id": "OUT", "gate": "NOR", "x": 760, "y": 235},
                {"id": "f", "gate": "OUTPUT", "x": 930, "y": 235},
            ],
            "wires": [
                {"start": "x2.out", "end": "P1.0"},
                {"start": "x3.out", "end": "P1.1"},
                {"start": "x1.out", "end": "P2.0"},
                {"start": "P1.out", "end": "P2.1"},
                {"start": "x3.out", "end": "P3.0", "via": [[150, 230], [150, 240]]},
                {"start": "x4.out", "end": "P3.1"},
                {"start": "P2.out", "end": "P4.0"},
                {"start": "P3.out", "end": "P4.1"},
                {"start": "P4.out", "end": "OUT.0"},
                {"start": "x5.out", "end": "OUT.1"},
                {"start": "OUT.out", "end": "f.0"},
            ],
        })
    )
    b.EX(
        "Ch 4 Example 8.9: Backward Analysis",
        "Find the simplified SOP for $f$ in the NAND–NOR circuit above.",
        [
            S("Start at the output NOR and cancel the double bar on $P_4 = \\overline{P_2 + P_3}$.", "f = \\overline{P_4 + x_5} = \\bar{P}_4\\bar{x}_5 = (P_2 + P_3)\\bar{x}_5"),
            S("Expand the NAND gates with DeMorgan: $P_1 = \\overline{x_2 x_3}$, so $P_2 = \\bar{x}_1 + x_2 x_3$ and $P_3 = \\bar{x}_3 + \\bar{x}_4$.", "f = (\\bar{x}_1 + x_2 x_3 + \\bar{x}_3 + \\bar{x}_4)\\bar{x}_5"),
            S("Use Simplification ($x_2 x_3 + \\bar{x}_3 = x_2 + \\bar{x}_3$) and distribute $\\bar{x}_5$.", "f = \\bar{x}_1\\bar{x}_5 + x_2\\bar{x}_5 + \\bar{x}_3\\bar{x}_5 + \\bar{x}_4\\bar{x}_5"),
        ],
        "f = x̄₁x̄₅ + x₂x̄₅ + x̄₃x̄₅ + x̄₄x̄₅.",
    )

    b.H2("Section 4 Practice")

    b.PROB(
        "Practice 4.1 · F25 Final Q1 & PS3 Q2: 4-Var K-Map POS with Don't-Cares [5 marks]",
        "Using the Formula Sheet K-map layout, find the **minimum-cost POS** (and list all PIs and EPIs of zeros) for:\n"
        "$$f(x_1,x_2,x_3,x_4) = \\sum m(0,2,8,9,10,15) + D(1,3,6,7)$$",
        solution=(
            "1. **Required 0 cells:** everything not in ones or D is **{4, 5, 11, 12, 13, 14}**.\n"
            "2. **Maximal zero-groups (using d at 3 and 6):**\n"
            "   - {4, 5, 12, 13} ($x_2=1, x_3=0$) $\\to (\\bar{x}_2 + x_3)$ *(EPI: uniquely covers 5, 13)*.\n"
            "   - {4, 6, 12, 14} ($x_2=1, x_4=0$, using $d_6$) $\\to (\\bar{x}_2 + x_4)$ *(EPI: uniquely covers 14)*.\n"
            "   - {3, 11} ($x_2=0, x_3=1, x_4=1$, using $d_3$) $\\to (x_2 + \\bar{x}_3 + \\bar{x}_4)$ *(EPI: uniquely covers 11)*.\n\n"
            + dig({
                "kind": "kmap",
                "title": "F25 Q1 Solution: Minimum POS (zeros)",
                "variables": ["x1", "x2", "x3", "x4"],
                "ones": [0, 2, 8, 9, 10, 15],
                "dont_cares": [1, 3, 6, 7],
                "target": 0,
                "groups": [
                    {"cells": [4, 5, 12, 13], "label": "NOT x2 + x3 (EPI: 5,13)"},
                    {"cells": [4, 6, 12, 14], "label": "NOT x2 + x4 (EPI: 14)"},
                    {"cells": [3, 11], "label": "x2 + NOT x3 + NOT x4 (EPI: 11)"},
                ],
            })
            + "\n\n*(Bonus check: minimum SOP is $\\bar{x}_2\\bar{x}_3 + \\bar{x}_2\\bar{x}_4 + x_2 x_3 x_4$, also 3 EPIs.)*"
        ),
        answer="f = (x̄₂ + x₃)(x̄₂ + x₄)(x₂ + x̄₃ + x̄₄); all 3 PIs are essential.",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 4.2 · Exam Q7: Multi-Output K-Map Sharing & Cost [6 marks]",
        "Two outputs share inputs (complemented inputs available):\n"
        "$$f_1 = \\sum m(1,3,5,7,12,14) + D(9,15), \\qquad f_2 = \\sum m(1,5,10,11,12,14) + D(7,15)$$\n"
        "(a) [2] Find minimum SOP for $f_1$ and $f_2$ separately and compute total separate cost.\n"
        "(b) [4] Share gates between $f_1$ and $f_2$ and find the cost savings.",
        solution=(
            "**(a) Separate optimization:**\n"
            "- $f_1$: {1,3,5,7} ($\\bar{x}_1 x_4$) + {12,14} ($x_1 x_2\\bar{x}_4$). Cost = 3 gates + (2+3+2 = 7) inputs = **10**.\n"
            "- $f_2$: {1,5} ($\\bar{x}_1\\bar{x}_3 x_4$) + {10,11} ($x_1\\bar{x}_2 x_3$) + {12,14} ($x_1 x_2\\bar{x}_4$). Cost = 4 gates + (3+3+3+3 = 12) inputs = **16**.\n"
            "- Separate total = $10 + 16 = \\mathbf{26}$.\n\n"
            + dig({
                "kind": "kmap",
                "title": "Q7: f1 & f2 share x1*x2*NOT(x4)",
                "variables": ["x1", "x2", "x3", "x4"],
                "ones": [1, 3, 5, 7, 12, 14],
                "dont_cares": [9, 15],
                "groups": [
                    {"cells": [1, 3, 5, 7], "label": "NOT x1 * x4 (f1)"},
                    {"cells": [12, 14], "label": "x1 * x2 * NOT x4 (SHARED!)"},
                ],
            })
            + "\n\n**(b) Shared circuit:** Build $P = x_1 x_2\\bar{x}_4$ (12,14) **once** and feed it to both OR gates: 4 ANDs + 2 ORs = 6 gates, inputs = (2+3+3+3)+(2+3) = 16. Total = $6 + 16 = \\mathbf{22}$ (**saves 4**)."
        ),
        answer="(a) Separate cost = 26; (b) Shared cost = 22 (saves 4).",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 4.3 · Exam Q8: Factoring, 2-Input NAND & Circuit Analysis [8 marks]",
        "(a) [4] Factor $f = x_1\\bar{x}_2 x_4 + x_1 x_3 x_4 + \\bar{x}_2 x_5 + x_3 x_5$ so every gate has **max fan-in 2**, then convert to **2-input NAND gates only** (complemented inputs available).\n"
        "(b) [4] Trace the NAND–NOR circuit below and simplify $g(x_1, x_2, x_3, x_4)$:\n\n"
        + dig({
            "kind": "circuit",
            "title": "Q8(b): Multilevel NAND-NOR circuit",
            "nodes": [
                {"id": "x1", "gate": "INPUT", "x": 70, "y": 80},
                {"id": "x2", "gate": "INPUT", "x": 70, "y": 150},
                {"id": "x3", "gate": "INPUT", "x": 70, "y": 230},
                {"id": "x4", "gate": "INPUT", "x": 70, "y": 300},
                {"id": "N1", "gate": "NAND", "x": 240, "y": 115},
                {"id": "N2", "gate": "NAND", "x": 240, "y": 265},
                {"id": "NO", "gate": "NOR", "x": 430, "y": 190},
                {"id": "G", "gate": "OUTPUT", "x": 600, "y": 190, "label": "g"},
            ],
            "wires": [
                {"start": "x1.out", "end": "N1.0"},
                {"start": "x2.out", "end": "N1.1"},
                {"start": "x3.out", "end": "N2.0"},
                {"start": "x4.out", "end": "N2.1"},
                {"start": "N1.out", "end": "NO.0"},
                {"start": "N2.out", "end": "NO.1"},
                {"start": "NO.out", "end": "G.0"},
            ],
        }),
        steps=[
            S("(a) Pull out $(\\bar{x}_2 + x_3)$ from all four terms.", "f = (x_1 x_4 + x_5)(\\bar{x}_2 + x_3)"),
            S("(a) Build each 2-input piece with NANDs: $A = \\text{NAND}(x_1,x_4) = \\overline{x_1 x_4}$, $B = \\text{NAND}(A,\\bar{x}_5) = x_1 x_4 + x_5$, $C = \\text{NAND}(x_2,\\bar{x}_3) = \\bar{x}_2 + x_3$, $D = \\text{NAND}(B,C) = \\bar{f}$, and $f = \\text{NAND}(D,D)$ (5 two-input NANDs)."),
            S("(b) $P_1 = \\overline{x_1 x_2}$, $P_2 = \\overline{x_3 x_4}$. Output NOR applies DeMorgan:", "g = \\overline{P_1 + P_2} = \\bar{P}_1 \\bar{P}_2 = x_1 x_2 x_3 x_4"),
        ],
        answer="(a) f = (x₁x₄ + x₅)(x̄₂ + x₃), 5 two-input NANDs; (b) g = x₁x₂x₃x₄.",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 4.4 · PS3 Q7 & Q10: Fan-In-2 XOR Trick & Complementing First",
        "(a) **PS3 Q7:** Find the simplest realization of $f = \\sum m(0,3,4,7,9,10,13,14)$ with **max fan-in 2**.\n"
        "(b) **PS3 Q10:** Build $g = \\sum m(0,1,2,3,4,6,8,9,12)$ with the fewest **2-input NAND gates** (hint: look at $\\bar{g}$!).",
        steps=[
            S("(a) K-map pairs {0,4}, {3,7}, {9,13}, {10,14} drop $x_2$ completely. Factor $x_1$ and spot $p = x_3 \\oplus x_4$.", "f = \\bar{x}_1\\bar{p} + x_1 p = \\overline{x_1 \\oplus (x_3 \\oplus x_4)}"),
            S("(b) The zeros of $g$ are {5,7,10,11,13,14,15}, which group into just two quads: $\\bar{g} = x_2 x_4 + x_1 x_3$. Complement once!", "g = \\overline{x_2 x_4 + x_1 x_3} = \\overline{x_2 x_4} \\cdot \\overline{x_1 x_3}"),
            S("(b) Two NANDs build $\\overline{x_2 x_4}$ and $\\overline{x_1 x_3}$, then a NAND + tied-input NAND inverter ANDs them together = 4 two-input NANDs."),
        ],
        answer="(a) 1 XOR + 1 XNOR (2 gates); (b) 4 two-input NANDs.",
        difficulty="advanced",
    )

    # =========================================================================
    # SECTION 5 · ARITHMETIC & COMBINATIONAL BLOCKS (TAUGHT FROM SCRATCH)
    # =========================================================================
    b.H1("Section 5 · Arithmetic & Combinational Blocks (From Scratch)")

    b.P("This section is worth about **half the final exam**. Part 5A covers signed numbers and adders; Part 5B covers MUXes, Shannon's expansion, shifters, decoders, and 2-input LUTs.")

    b.H2("5.1 Signed Binary Numbers (Sign-Mag, 1's Comp, 2's Comp)")

    b.P("In every signed system, the **leftmost bit (MSB)** is the sign bit: 0 means positive, 1 means negative. The three systems only differ in how they store negative numbers:")

    b.T(
        ["Encoding ($n$ bits)", "Range", "Zeros", "How to make $-P$", "8-bit -5"],
        [
            ["Unsigned", "$0$ to $2^n - 1$", "One (0000)", "N/A", "N/A"],
            ["Sign-Magnitude", "$-(2^{n-1}-1)$ to $+(2^{n-1}-1)$", "Two (+0, -0)", "Flip **only MSB**", "10000101"],
            ["1's Complement", "$-(2^{n-1}-1)$ to $+(2^{n-1}-1)$", "Two (0000, 1111)", "Flip **all bits**", "11111010"],
            ["2's Complement", "$-2^{n-1}$ to $+(2^{n-1}-1)$", "**One** (0000)", "Flip all bits, **+ 1**", "11111011"],
        ],
    )

    b.E("V_{\\text{2C}} = -b_{n-1} 2^{n-1} + \\sum_{i=0}^{n-2} b_i 2^i")

    b.H3("Two 2's-complement shortcuts")
    b.UL([
        "**Fast decode:** read the bits as unsigned $U$; if MSB is 1, subtract $2^n$. Example (10-bit 1011100111): unsigned = 743, MSB = 1 → $743 - 1024 = -281$.",
        "**Sign extension (widening):** copy the leftmost sign bit to the left. Example: 8-bit 11111011 (-5) becomes 12-bit 111111111011 (-5).",
    ])

    b.H2("5.2 Half Adder, Full Adder & Ripple-Carry Adder")

    b.P("A **Half Adder (HA)** adds two 1-bit inputs $x, y$. A **Full Adder (FA)** adds three 1-bit inputs ($x_i, y_i$, plus carry-in $c_i$):")
    b.E("\\text{HA: } s = x\\oplus y,\\;\\; c = xy \\qquad\\qquad \\text{FA: } s_i = x_i\\oplus y_i\\oplus c_i,\\;\\; c_{i+1} = x_i y_i + x_i c_i + y_i c_i")

    b.P("**Full Adder built from 2 Half Adders + 1 OR gate** (chain $n$ Full Adders together to make an $n$-bit **Ripple-Carry Adder**):")
    b.P(
        dig({
            "kind": "circuit",
            "title": "Full Adder (2 Half Adders + 1 OR)",
            "nodes": [
                {"id": "x", "gate": "INPUT", "x": 70, "y": 80},
                {"id": "y", "gate": "INPUT", "x": 70, "y": 150},
                {"id": "ci", "gate": "INPUT", "x": 250, "y": 360, "label": "cin"},
                {"id": "X1", "gate": "XOR", "x": 250, "y": 115},
                {"id": "A1", "gate": "AND", "x": 250, "y": 215},
                {"id": "X2", "gate": "XOR", "x": 450, "y": 115},
                {"id": "A2", "gate": "AND", "x": 450, "y": 300},
                {"id": "OR1", "gate": "OR", "x": 640, "y": 245},
                {"id": "s", "gate": "OUTPUT", "x": 640, "y": 115},
                {"id": "co", "gate": "OUTPUT", "x": 810, "y": 245, "label": "cout"},
            ],
            "wires": [
                {"start": "x.out", "end": "X1.0"},
                {"start": "y.out", "end": "X1.1"},
                {"start": "x.out", "end": "A1.0", "via": [[150, 80], [150, 205]]},
                {"start": "y.out", "end": "A1.1", "via": [[175, 150], [175, 225]]},
                {"start": "X1.out", "end": "X2.0"},
                {"start": "ci.out", "end": "X2.1", "via": [[360, 360], [360, 125]]},
                {"start": "X1.out", "end": "A2.0", "via": [[340, 115], [340, 290]]},
                {"start": "ci.out", "end": "A2.1"},
                {"start": "A1.out", "end": "OR1.0"},
                {"start": "A2.out", "end": "OR1.1"},
                {"start": "X2.out", "end": "s.0"},
                {"start": "OR1.out", "end": "co.0"},
            ],
        })
    )
    b.P("**Multiply-by-3 hardware trick:** $3A = 2A + A$. Shifting $A$ left by 1 bit (appending a 0) gives $2A$ for free, so you only need one adder.")

    b.H2("5.3 2's Complement Adder–Subtractor, Carry & Overflow")

    b.P("CPUs use 2's complement because **one binary adder** handles both addition and subtraction—just drop the final carry $c_n$:")
    b.E("A - B = A + \\overline{B} + 1 \\pmod{2^n}")

    b.H3("How the Adder–Subtractor switches modes")
    b.P("Feed every $B_i$ through an XOR gate controlled by mode bit $M$, and wire $M$ directly into $c_0$:")
    b.UL([
        "**$M = 0$ (Add):** $B_i \\oplus 0 = B_i$ and $c_0 = 0 \\implies A + B$.",
        "**$M = 1$ (Subtract):** $B_i \\oplus 1 = \\bar{B}_i$ and $c_0 = 1 \\implies A + \\bar{B} + 1 = A - B$.",
    ])

    b.H3("Carry C vs. Overflow V (never mix these up)")
    b.E("\\text{Carry } C = c_n, \\qquad \\text{Overflow } V = c_n \\oplus c_{n-1}")
    b.UL([
        "**Unsigned math** checks Carry $C = c_n$.",
        "**Signed 2's complement** ignores $C$ and checks **Overflow $V = c_n \\oplus c_{n-1}$** (carry out of the sign bit XOR carry into the sign bit).",
        "**Instant sanity check:** opposite signs can **never** overflow ($V=0$). Two positives giving a negative, or two negatives giving a positive, means **overflow** ($V=1$). For $A-B$, rewrite as $A+(-B)$ first.",
    ])

    b.H2("5.4 Carry-Lookahead Adder (CLA)")

    b.P("An $n$-bit Ripple-Carry Adder is slow because carry has to ripple bit by bit, taking **$2n + 1$ gate delays** (65 delays for 32 bits). A **Carry-Lookahead Adder (CLA)** computes all carries in parallel from $x_i, y_i, c_0$.")

    b.E("g_i = x_i y_i\\;(\\text{generate}), \\qquad p_i = x_i + y_i\\;(\\text{propagate}), \\qquad c_{i+1} = g_i + p_i c_i")

    b.UL([
        "**Generate ($g_i = x_i y_i$):** both bits are 1, so this column creates a carry on its own.",
        "**Propagate ($p_i = x_i + y_i$):** at least one bit is 1, so an incoming carry passes straight through. *(Note: $x_i \\oplus y_i$ works too.)*",
    ])

    b.P("Unrolling $c_{i+1} = g_i + p_i c_i$ removes every intermediate carry:")
    b.E("c_1 = g_0 + p_0 c_0, \\qquad c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0, \\qquad c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0")

    b.UL([
        "**Flat CLA delay (no fan-in limit):** **3 gate delays** for all carries (1 for $g/p$ + 2 for AND–OR), and **4 gate delays** for all sums $s_i = x_i \\oplus y_i \\oplus c_i$.",
        "**Hierarchical CLA (for wide adders):** flat CLAs hit fan-in limits, so group bits into blocks (e.g. four 8-bit blocks for 32 bits) with block $G_j, P_j$ feeding a second-level CLA → **8 delays for 32 bits** vs. **65** for ripple-carry.",
    ])

    b.H2("5.5 Multiplexers (MUXes) & MUX Shifters")

    b.P("A **Multiplexer (MUX)** is a digital selector switch: $k$ select bits pick which of $2^k$ data inputs goes to the output $f$. For a 2-to-1 MUX ($s=0$ picks $w_0$, $s=1$ picks $w_1$):")
    b.E("f = \\bar{s}\\,w_0 + s\\,w_1")

    b.P("**Cascading bigger MUXes:** three 2:1 MUXes build a 4:1 MUX; five 4:1 MUXes build a 16:1 MUX.")

    b.H3("MUX Shifters")
    b.P("Put **one MUX per output bit**. Wire pin 0 to the unshifted bit and pin 1 to the shifted neighbor. Below is the F25 Final Q3 4-bit right shifter (Shift = 0 holds $W$ with $k=0$; Shift = 1 shifts right with $y_3=0$ and $k=w_0$):")
    b.P(
        dig({
            "kind": "circuit",
            "title": "F25 Q3: 4-bit right shifter (y3,y2,k)",
            "nodes": [
                {"id": "ZERO", "gate": "INPUT", "x": 70, "y": 70, "label": "0"},
                {"id": "W3", "gate": "INPUT", "x": 70, "y": 140, "label": "w3"},
                {"id": "W2", "gate": "INPUT", "x": 70, "y": 210, "label": "w2"},
                {"id": "W0", "gate": "INPUT", "x": 70, "y": 280, "label": "w0"},
                {"id": "SH", "gate": "INPUT", "x": 70, "y": 350, "label": "Shift"},
                {"id": "M3", "gate": "MUX", "x": 300, "y": 100},
                {"id": "M2", "gate": "MUX", "x": 300, "y": 190},
                {"id": "MK", "gate": "MUX", "x": 300, "y": 280},
                {"id": "Y3", "gate": "OUTPUT", "x": 500, "y": 100, "label": "y3"},
                {"id": "Y2", "gate": "OUTPUT", "x": 500, "y": 190, "label": "y2"},
                {"id": "K", "gate": "OUTPUT", "x": 500, "y": 280, "label": "k"},
            ],
            "wires": [
                {"start": "W3.out", "end": "M3.0"},
                {"start": "ZERO.out", "end": "M3.1"},
                {"start": "SH.out", "end": "M3.2", "via": [[200, 350], [200, 120]]},
                {"start": "W2.out", "end": "M2.0"},
                {"start": "W3.out", "end": "M2.1", "via": [[170, 140], [170, 195]]},
                {"start": "SH.out", "end": "M2.2", "via": [[210, 350], [210, 210]]},
                {"start": "ZERO.out", "end": "MK.0", "via": [[150, 70], [150, 270]]},
                {"start": "W0.out", "end": "MK.1"},
                {"start": "SH.out", "end": "MK.2", "via": [[220, 350], [220, 300]]},
                {"start": "M3.out", "end": "Y3.0"},
                {"start": "M2.out", "end": "Y2.0"},
                {"start": "MK.out", "end": "K.0"},
            ],
        })
    )

    b.H2("5.6 Shannon's Expansion Theorem (Turning Any Function into a MUX)")

    b.P("**Shannon's Expansion** (Page 3 of Formula Sheet) splits any function around one variable $w_1$ by plugging in $w_1 = 0$ and $w_1 = 1$:")
    b.E("f(w_1, w_2, \\dots, w_n) = \\bar{w}_1\\,f(0, w_2, \\dots, w_n) + w_1\\,f(1, w_2, \\dots, w_n) = \\bar{w}_1 f_{\\bar{w}_1} + w_1 f_{w_1}")

    b.P("**Why it matters:** compare that formula with the 2:1 MUX equation $f = \\bar{s} w_0 + s w_1$—**they are the exact same equation!**")
    b.UL([
        "**2:1 MUX:** put $w_1$ on select $S$, put $f(0, \\dots)$ on pin 0, and put $f(1, \\dots)$ on pin 1.",
        "**4:1 MUX (for 3 variables, zero extra gates):** put 2 variables (like $w_1, w_2$) on the select lines, and plug 00, 01, 10, 11 into $f$. Each pin only gets 0, 1, $w_3$, or $\\bar{w}_3$.",
    ])

    b.EX(
        "Ch 6 Slides 18–19: 2:1 MUX and 4:1 MUX Synthesis",
        "Realize $f = \\bar{w}_1\\bar{w}_3 + w_1 w_2 + w_1 w_3$ using (a) a 2:1 MUX + gates and (b) a 4:1 MUX.",
        [
            S("(a) Expand on $w_1$: plug $w_1=0 \\implies \\bar{w}_3$; plug $w_1=1 \\implies w_2 + w_3$. Wire $S=w_1$, pin 0 = $\\bar{w}_3$ (1 NOT), pin 1 = $w_2+w_3$ (1 OR).", "f = \\bar{w}_1(\\bar{w}_3) + w_1(w_2 + w_3)"),
            S("(b) Expand on $(w_1, w_2)$ for a 4:1 MUX: 00→$\\bar{w}_3$, 01→$\\bar{w}_3$, 10→$w_3$, 11→1 (since $w_1=w_2=1$ makes $w_1 w_2 = 1$).", "D_0 = \\bar{w}_3,\\; D_1 = \\bar{w}_3,\\; D_2 = w_3,\\; D_3 = 1"),
        ],
        "(a) 2:1 MUX with S=w₁, D₀=w̄₃, D₁=w₂+w₃; (b) 4:1 MUX with pins (w̄₃, w̄₃, w₃, 1).",
    )

    b.H2("5.7 Decoders & Minimal 2-Input LUTs (PS5)")

    b.H3("Binary Decoder + 1 Gate")
    b.P("An active-high $n$-to-$2^n$ decoder turns binary inputs into one-hot minterm lines $Y_i = m_i$. To build $f = \\sum m(\\dots)$, just **OR** the matching $Y_i$ outputs.")
    b.P("If the decoder has **active-low** outputs ($\\bar{m}_i$), replace the OR gate with a **NAND** gate.")

    b.H3("Minimal 2-Input LUTs")
    b.P("Each 2-input LUT stores any 2-variable truth table as 4 bits (address order 00, 01, 10, 11). To use the fewest LUTs on a 3-variable function, Shannon-expand until you spot a shared 2-variable subfunction—that often cuts you from 3 LUTs down to **2 LUTs** (see Practice 5.6 below).")

    b.H2("Section 5 Practice")

    b.PROB(
        "Practice 5.1 · F25 Final Q2(b) & PS4 Q3: 12-Bit Signed Encoding [2 marks]",
        "Convert $-95_{10}$ into a **12-bit signed number** in (i) Sign-and-Magnitude, (ii) 1's Complement, and (iii) 2's Complement.",
        steps=[
            S("Write $+95 = 64 + 16 + 8 + 4 + 2 + 1$ in 12 bits.", "+95 = 0000\\,0101\\,1111_2"),
            S("(i) Sign-Magnitude (flip only MSB): 100001011111. (ii) 1's Comp (flip all 12 bits): 111110100000. (iii) 2's Comp (add 1 to 1's comp): 111110100001."),
        ],
        answer="SM: 100001011111 · 1C: 111110100000 · 2C: 111110100001",
        difficulty="introductory",
    )

    b.PROB(
        "Practice 5.2 · F25 Final Q6: 4-Bit Adder–Subtractor, Carry & Overflow [8 marks]",
        "In a 4-bit 2's-complement adder–subtractor ($B_i \\oplus M$, $c_0 = M$, $C = c_4$, $V = c_4 \\oplus c_3$), find the 4-bit **Sum**, **$C$**, and **$V$** for:\n"
        "- **(a)** $M=0,\\; A=0111,\\; B=0110$\n"
        "- **(b)** $M=0,\\; A=1000,\\; B=1001$\n"
        "- **(c)** $M=1,\\; A=1100,\\; B=1000$\n"
        "- **(d)** $M=1,\\; A=0101,\\; B=1010$\n"
        "- **(e)** $M=1,\\; A=0000,\\; B=0001$",
        solution=(
            "| Case | Effective Sum ($A + (B\\oplus M) + M$) | $(c_4, c_3)$ | Sum | $C$ | $V$ | Decimal Check |\n"
            "|---|---|---|---|---|---|---|\n"
            "| (a) | 0111 + 0110 + 0 = 0 1101 | (0, 1) | **1101** | 0 | **1** | $+7+6=+13 > 7$ (overflow) |\n"
            "| (b) | 1000 + 1001 + 0 = 1 0001 | (1, 0) | **0001** | 1 | **1** | $-8-7=-15 < -8$ (overflow) |\n"
            "| (c) | 1100 + 0111 + 1 = 1 0100 | (1, 1) | **0100** | 1 | **0** | $-4-(-8)=+4$ (valid) |\n"
            "| (d) | 0101 + 0101 + 1 = 0 1011 | (0, 1) | **1011** | 0 | **1** | $+5-(-6)=+11 > 7$ (overflow) |\n"
            "| (e) | 0000 + 1110 + 1 = 0 1111 | (0, 0) | **1111** | 0 | **0** | $0-1=-1$ (valid) |"
        ),
        answer="(a) 1101 C=0 V=1 · (b) 0001 C=1 V=1 · (c) 0100 C=1 V=0 · (d) 1011 C=0 V=1 · (e) 1111 C=0 V=0",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 5.3 · Exam Q9: 4-Bit Carry-Lookahead Adder (CLA) [8 marks]",
        "A 4-bit CLA adds $X = 1011_2$ and $Y = 0110_2$ with $c_0 = 1$ ($x_0, y_0$ are LSBs).\n"
        "(a) [2] Compute $g_i = x_i y_i$ and $p_i = x_i + y_i$ for $i = 0,1,2,3$.\n"
        "(b) [4] Write the expanded CLA equations for $c_1, c_2, c_3, c_4$, evaluate them, and find $s_3 s_2 s_1 s_0$.\n"
        "(c) [2] Compare the gate delay for $c_4$ and $s_3$ in this 4-bit CLA vs. a 4-bit RCA (no fan-in limit).",
        steps=[
            S("(a) Bit-by-bit ($i=0,1,2,3$): $g = (0, 1, 0, 0)$ and $p = (1, 1, 1, 1)$.", "g_0=0,g_1=1,g_2=0,g_3=0;\\quad p_0=p_1=p_2=p_3=1"),
            S("(b) Evaluate carries: $c_1 = g_0 + p_0 c_0 = 1$, $c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0 = 1$, $c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0 = 1$, $c_4 = g_3 + p_3 g_2 + p_3 p_2 g_1 + p_3 p_2 p_1 g_0 + p_3 p_2 p_1 p_0 c_0 = 1$."),
            S("(b) Sums $s_i = x_i \\oplus y_i \\oplus c_i$: $s_0=0, s_1=1, s_2=0, s_3=0$. Check: $11 + 6 + 1 = 18 = (1\\,0010)_2$.", "c_4 = 1,\\quad S = 0010"),
            S("(c) 4-bit CLA: 3 gate delays for $c_4$ (1 for $g/p$ + 2 for AND–OR), 4 for $s_3$. 4-bit RCA: $2(4)+1 = 9$ gate delays for $c_4$."),
        ],
        answer="(a) g=(0,1,0,0), p=(1,1,1,1); (b) c₁..c₄ all 1, S=0010; (c) CLA 3/4 delays vs RCA 9 delays.",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 5.4 · F25 Final Q4: Shannon's Expansion & MUX Synthesis [10 marks]",
        "For the 3-input majority function $f(w_1,w_2,w_3) = w_1 w_2 + w_1 w_3 + w_2 w_3$:\n"
        "(a) [4] Apply Shannon's expansion with respect to **each** variable ($w_1$, $w_2$, and $w_3$ individually).\n"
        "(b) [4] Build $f$ with a **2-to-1 MUX** and any needed gates.\n"
        "(c) [2] Build $f$ with a **4-to-1 MUX** using $(w_2, w_3)$ as select lines.",
        solution=(
            "**(a)** Plug 0 and 1 in for each variable in turn:\n"
            "- $f = \\bar{w}_1(w_2 w_3) + w_1(w_2 + w_3)$\n"
            "- $f = \\bar{w}_2(w_1 w_3) + w_2(w_1 + w_3)$\n"
            "- $f = \\bar{w}_3(w_1 w_2) + w_3(w_1 + w_2)$\n\n"
            "**(b)** Pick $S = w_1$: pin 0 gets $w_2 w_3$ (1 AND), pin 1 gets $w_2 + w_3$ (1 OR):\n\n"
            + dig({
                "kind": "circuit",
                "title": "F25 Q4(b): Majority via 2:1 MUX",
                "nodes": [
                    {"id": "w2", "gate": "INPUT", "x": 70, "y": 90},
                    {"id": "w3", "gate": "INPUT", "x": 70, "y": 180},
                    {"id": "w1", "gate": "INPUT", "x": 70, "y": 270},
                    {"id": "AND1", "gate": "AND", "x": 240, "y": 95},
                    {"id": "OR1", "gate": "OR", "x": 240, "y": 175},
                    {"id": "MUX1", "gate": "MUX", "x": 450, "y": 150},
                    {"id": "f", "gate": "OUTPUT", "x": 630, "y": 150},
                ],
                "wires": [
                    {"start": "w2.out", "end": "AND1.0"},
                    {"start": "w3.out", "end": "AND1.1", "via": [[150, 180], [150, 105]]},
                    {"start": "w2.out", "end": "OR1.0", "via": [[130, 90], [130, 165]]},
                    {"start": "w3.out", "end": "OR1.1"},
                    {"start": "AND1.out", "end": "MUX1.0"},
                    {"start": "OR1.out", "end": "MUX1.1"},
                    {"start": "w1.out", "end": "MUX1.2", "via": [[340, 270], [340, 170]]},
                    {"start": "MUX1.out", "end": "f.0"},
                ],
            })
            + "\n\n**(c)** Plug $(w_2, w_3) = 00, 01, 10, 11$ into $f$: pins get **0, $w_1$, $w_1$, 1** (zero extra gates)."
        ),
        answer="(b) 2:1 MUX with S=w₁, D₀=w₂w₃, D₁=w₂+w₃; (c) 4:1 MUX with pins (0, w₁, w₁, 1).",
        difficulty="intermediate",
    )

    b.PROB(
        "Practice 5.5 · F25 Final Q3 & PS5 Q10: Shifters with MUXes [4 marks]",
        "(a) [3] Specify the 5 two-to-one MUX connections for the 4-bit right shifter (Shift=0 → $Y=W, k=0$; Shift=1 → $y_3=0, y_2=w_3, y_1=w_2, y_0=w_1, k=w_0$).\n"
        "(b) [1] How do you upgrade it to a **4-bit bidirectional shifter** with Left and Right controls (never both 1)?",
        steps=[
            S("(a) All five 2:1 MUXes share select $S = \\text{Shift}$: $y_3=(w_3, 0)$, $y_2=(w_2, w_3)$, $y_1=(w_1, w_2)$, $y_0=(w_0, w_1)$, $k=(0, w_0)$."),
            S("(b) Use four 4:1 MUXes with select (Left, Right): 00 = $w_i$ (hold), 01 = $w_{i+1}$ (right shift, 0 at $y_3$), 10 = $w_{i-1}$ (left shift, 0 at $y_0$), 11 = don't-care."),
        ],
        answer="(a) Five 2:1 MUXes; (b) Four 4:1 MUXes with select (Left, Right).",
        difficulty="introductory",
    )

    b.PROB(
        "Practice 5.6 · Exam Q10: Decoders & Minimal 2-Input LUTs [6 marks]",
        "(a) [2] Implement $f(w_1,w_2,w_3) = \\sum m(1,2,4,6,7)$ using an active-high **3-to-8 decoder** + 1 gate. What gate replaces it if outputs are **active-low**?\n"
        "(b) [4] Realize $h(w_1,w_2,w_3) = \\bar{w}_1\\bar{w}_2 + \\bar{w}_2\\bar{w}_3 + w_1 w_2 w_3$ using the **minimal number of 2-input LUTs** and give each LUT's 4-bit truth table (00, 01, 10, 11).",
        steps=[
            S("(a) Active-high: feed $w_1,w_2,w_3$ to the decoder and OR outputs $Y_1, Y_2, Y_4, Y_6, Y_7$. Active-low: replace the OR gate with a 5-input NAND gate."),
            S("(b) Expand $h$ on $w_2$: $h = \\bar{w}_2(\\bar{w}_1+\\bar{w}_3) + w_2(w_1 w_3) = \\bar{w}_2\\overline{(w_1 w_3)} + w_2(w_1 w_3)$.", "h = \\overline{w_2 \\oplus (w_1 w_3)}"),
            S("(b) LUT 1 (inputs $w_1, w_3$): $p = w_1 w_3 \\implies$ 0, 0, 0, 1. LUT 2 (inputs $w_2, p$): $h = \\overline{w_2 \\oplus p}$ (XNOR) $\\implies$ 1, 0, 0, 1. Minimal = 2 LUTs."),
        ],
        answer="(a) OR (active-high) / NAND (active-low); (b) 2 two-input LUTs: 0001 and 1001.",
        difficulty="advanced",
    )

    b.PROB(
        "Practice 5.7 · PS4 Q10 & Q12: Popcount & Equality Comparator",
        "(a) Simplest circuit to count how many 1s are in 3-bit $A = a_2 a_1 a_0$.\n"
        "(b) Simplest circuit to check if two 4-bit numbers $A$ and $B$ are equal.",
        steps=[
            S("(a) Adding $a_2 + a_1 + a_0$ gives a 2-bit count $(N_1 N_0)$—that is literally 1 Full Adder ($c_{\\text{out}} = N_1,\\; s = N_0$)."),
            S("(b) Two bits match iff $a_i \\odot b_i = \\overline{a_i \\oplus b_i} = 1$. Use 4 XNOR gates feeding one 4-input AND gate.", "\\text{Equal} = (a_3\\odot b_3)(a_2\\odot b_2)(a_1\\odot b_1)(a_0\\odot b_0)"),
        ],
        answer="(a) 1 Full Adder; (b) 4 XNORs + one 4-input AND.",
        difficulty="introductory",
    )

    return b.blocks


def _steps_md(items: list[dict]) -> str:
    return "\n".join(
        f"{i}. {s['explanation']}" + (f"\n\n   $${s['latex']}$$" if s.get("latex") else "")
        for i, s in enumerate(items, 1)
    )


def _block_md(b: dict) -> str:
    t = b["type"]
    if t == "heading":
        return "#" * b["level"] + " " + b["text"]
    if t == "paragraph":
        return b["text"]
    if t == "callout":
        return "> " + b["text"].replace("\n", "\n> ")
    if t == "equation":
        return f"$$\n{b['latex']}\n$$"
    if t == "list":
        return "\n".join((f"{i}. " if b["ordered"] else "- ") + x for i, x in enumerate(b["items"], 1))
    if t == "table":
        head = "| " + " | ".join(b["columns"]) + " |\n|" + "---|" * len(b["columns"])
        return head + "\n" + "\n".join("| " + " | ".join(c.replace("\n", " ") for c in r) + " |" for r in b["rows"])
    if t == "worked_example":
        return f"**Example: {b['title']}**\n\n{b['prompt']}\n\n{_steps_md(b['steps'])}\n\n**Answer:** {b['answer']}"
    if t == "practice_problem":
        body = _steps_md(b["steps"]) if b.get("steps") else b.get("solution", "")
        return (
            f"**Problem: {b.get('title', '')}** ({b['difficulty']})\n\n"
            f"{b['prompt']}\n\n<details><summary>Solution</summary>\n\n{body}\n\n"
            f"**Answer:** {b.get('answer', '')}\n\n</details>"
        )
    if t == "solution":
        return f"<details><summary>{b['title']}</summary>\n\n{b['text']}\n\n</details>"
    if t == "schematic":
        return f"```schematic\n{b['source']}\n```"
    if t == "code":
        return f"```{b['language']}\n{b['text']}\n```"
    return ""


def export_markdown(doc: dict) -> None:
    md = f"# {doc['title']}\n\n" + "\n\n".join(filter(None, (_block_md(b) for b in doc["blocks"]))) + "\n"
    out = Path("notes/ELEC-271-Final-Study-Notes.md")
    out.write_text(md, encoding="utf-8", newline="\n")
    old_p = Path("notes/ELEC-271-Final-Practice-Problems.md")
    if old_p.exists():
        old_p.unlink()
        print(f"Removed merged duplicate {old_p}")

    digs = re.findall(r"```digital\n(.*?)\n```", md, re.S)
    schs = re.findall(r"```schematic\n(.*?)\n```", md, re.S)
    for d in digs:
        digital.render_svg(d)
    for s in schs:
        schematic.render_svg(s)
    print(f"Exported {out} ({len(md.splitlines())} lines); verified {len(digs)} digital + {len(schs)} schematic SVGs.")


def publish(skip_update: bool = False) -> None:
    blocks = build_blocks()
    print(f"Built and validated {len(blocks)} blocks.")

    ws = Workspace(Settings(agent_runner=False))
    try:
        doc = ws.read_document(COURSE_ID, STUDY_DOC_ID)
        if not skip_update:
            old_ids = [blk["id"] for blk in doc["blocks"]]
            ops = [{"op": "remove", "block_id": bid} for bid in old_ids]
            prev_id = None
            for blk in blocks:
                op: dict = {"op": "insert", "block": blk}
                if prev_id is not None:
                    op["after_id"] = prev_id
                ops.append(op)
                prev_id = blk["id"]

            rev = doc["revision"]
            for i in range(0, len(ops), 90):
                chunk = ops[i : i + 90]
                edit = DocumentEdit(
                    expected_revision=rev,
                    actor="agent",
                    operations=chunk,
                )
                doc = ws.edit_document(COURSE_ID, STUDY_DOC_ID, edit)
                rev = doc["revision"]
            print(f"Updated '{doc['title']}' to revision {doc['revision']} ({len(doc['blocks'])} blocks).")

        practice_doc = ws.read_document(COURSE_ID, PRACTICE_DOC_ID)
        if not practice_doc.get("deleted"):
            ws.set_document_deleted(
                COURSE_ID,
                PRACTICE_DOC_ID,
                SimpleNamespace(expected_revision=practice_doc["revision"], actor="agent"),
                True,
            )
            print(f"Soft-deleted merged duplicate '{practice_doc['title']}'.")

        export_markdown(doc)
    finally:
        ws.close()


if __name__ == "__main__":
    publish(skip_update="--export-only" in sys.argv)
