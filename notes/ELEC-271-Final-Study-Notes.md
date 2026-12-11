# Final Exam Study Notes (Sections 1–6)

> **Info:** **Final Exam Scope (Weeks 1–12 · Problem Sets 1–5 · No VHDL):**
> - **Tested:** Sections 1–6. Section 6 is now complete: multiplexers, Shannon's expansion, decoders, demultiplexers, encoders, priority encoders, code converters and comparators.
> - **Formula sheet** gives: positional-number formula and conversion table, all Boolean laws 1–17, 3-variable minterm/maxterm table, NMOS/PMOS switch pictures, 3- and 4-variable K-map layouts, Shannon's expansion. **Not on it:** gate truth tables (know AND, OR, NOT, XOR, XNOR for 2 and 3 inputs), the 2's complement rules, adder equations, carry-lookahead, decoder/encoder/comparator equations.
> - **Not tested:** VHDL, ROM examples, latches, flip-flops, registers, counters, FSMs (PS6–PS7).
> - **Fall 2025 final structure (50 marks):** Q1 K-map POS with don't-cares [5]; Q2 number conversion [3]; Q3 mux shifter [4]; Q4 Shannon/mux realization [12]; Q5 CMOS circuit analysis [6]; Q6 adder-subtractor with carry and overflow [8].

| Cram Block | Sections | Target |
|---|---|---|
| **Day 1 · Morning** | 1 · Binary & 2 · Boolean Algebra | Skim Sec 1 (20 min); nail SOP/POS, DeMorgan, NAND/NOR |
| **Day 1 · Afternoon** | 3 · Implementation Technology | Master CMOS drawing, transistor counts, noise margins, PLA/PAL/LUT |
| **Day 2 · Morning** | 4 · Optimized Logic | Learn K-maps from scratch: PIs/EPIs, POS, don't-cares, cost, factoring |
| **Day 2 · Afternoon** | 5 · Arithmetic & Blocks + Mock | Learn 2's comp, adder–subtractor, CLA, MUX/Shannon, shifters, decoders, LUTs |

> **Tip:** **Timed Mock Final (50 marks · 90 min):** After Day 2, redo these 8 problems straight through on paper with only the official Formula Sheet:
> Practice 1.1 [3], 3.1 [6], 4.1 [5], 4.2 [6], 5.1 [2], 5.2 [8], 5.3 [6], 5.4 [10], 5.5 [4].

## Section 1 · Binary Numbers (Quick Cheat Sheet)

Binary works just like decimal, except each place is worth 2× the place to its right instead of 10×. Keep these two tables handy and you can do every Section 1 question fast.

| Place | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ | $2^{-1}$ | $2^{-2}$ | $2^{-3}$ | $2^{-4}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worth | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | 0.5 | 0.25 | 0.125 | 0.0625 |

| Dec | Bin | Hex | Dec | Bin | Hex |
|---|---|---|---|---|---|
| 0 | 0000 | 0 | 8 | 1000 | 8 |
| 1 | 0001 | 1 | 9 | 1001 | 9 |
| 2 | 0010 | 2 | 10 | 1010 | A |
| 3 | 0011 | 3 | 11 | 1011 | B |
| 4 | 0100 | 4 | 12 | 1100 | C |
| 5 | 0101 | 5 | 13 | 1101 | D |
| 6 | 0110 | 6 | 14 | 1110 | E |
| 7 | 0111 | 7 | 15 | 1111 | F |

#### The 4 conversion moves

- **Binary → Decimal:** add the place values under every 1. Example: $(1010.01)_2 = 8 + 2 + 0.25 = 10.25$.
- **Decimal → Binary (whole part):** divide by 2 repeatedly, keep the remainders, read **bottom to top**. Example: $14 \to 7\text{ R }0,\; 3\text{ R }1,\; 1\text{ R }1,\; 0\text{ R }1 \implies 1110_2$.
- **Decimal → Binary (fraction):** multiply the fraction part by 2 repeatedly, keep the digit in front of the point, read **top to bottom**. Stop after $m$ steps if asked for $m$ places.
- **Binary ↔ Hex:** group bits in **4s** outward from the binary point (pad outer ends with 0s). Example: $11001.1011_2 = 0001\;1001\;.\;1011 = 19.\mathrm{B}_{16}$.

**Octal (1-line rule):** exact same grouping trick as hex, just **3 bits** per digit instead of 4: $10110_2 = 010\;110 = 26_8$.

**Example: F25 Midterm Q2: Fractions & Truncation Error**

Convert (a) $(14.3125)_{10}$ to binary, and (b) $2/3$ to 4 fractional binary places and find the truncation error.

1. Whole part 14 = $8+4+2 = 1110_2$. Fraction 0.3125: $\times 2 = 0.625$ (0), $\times 2 = 1.25$ (1), $0.25\times 2 = 0.5$ (0), $0.5\times 2 = 1.0$ (1).

   $$(14.3125)_{10} = (1110.0101)_2$$
2. Multiply $2/3$ by 2 four times: $4/3$ (1), $2/3$ (0), $4/3$ (1), $2/3$ (0).

   $$(2/3)_{10} \approx (0.1010)_2 = 0.5 + 0.125 = 0.625$$
3. Subtract from $2/3$ to get the truncation error.

   $$\left|\frac{2}{3} - \frac{5}{8}\right| = \frac{1}{24} \approx 0.04167$$

**Answer:** (a) (1110.0101)₂; (b) 0.1010₂ = 0.625, error = 1/24 ≈ 0.04167.

### Section 1 Practice

**Problem: Practice 1.1 · F25 Final Q2(a): 8-Bit Dec / Bin / Hex Table [3 marks]** (introductory)

Fill the missing values using 8-bit unsigned binary:
- Row 1: Binary = 01010111
- Row 2: Decimal = 37
- Row 3: Hex = 2F

<details><summary>Solution</summary>

1. Row 1 (01010111): split into 4-bit nibbles 0101 (5) and 0111 (7). Decimal = $5(16)+7 = 87$.

   $$87_{10} = 01010111_2 = 57_{16}$$
2. Row 2 (37): $37 = 32 + 4 + 1 = 00100101_2$. Nibbles 0010 (2) and 0101 (5).

   $$37_{10} = 00100101_2 = 25_{16}$$
3. Row 3 (2F): 2 = 0010 and F = 1111, giving 00101111. Decimal = $2(16)+15 = 47$.

   $$47_{10} = 00101111_2 = 2\mathrm{F}_{16}$$

**Answer:** Row 1: 87 / 01010111 / 57 · Row 2: 37 / 00100101 / 25 · Row 3: 47 / 00101111 / 2F

</details>

**Problem: Practice 1.2 · Quick Fraction & Hex Drill** (introductory)

Convert $(25.6875)_{10}$ into binary and hexadecimal.

<details><summary>Solution</summary>

1. Whole part 25 = $16 + 8 + 1 = 11001_2$. Fraction 0.6875: $\times 2 = 1.375$ (1), $0.375\times 2 = 0.75$ (0), $0.75\times 2 = 1.5$ (1), $0.5\times 2 = 1.0$ (1).

   $$25.6875_{10} = 11001.1011_2$$
2. Group outward from the binary point in 4s: 0001 1001 . 1011.

   $$11001.1011_2 = 19.\mathrm{B}_{16}$$

**Answer:** 11001.1011₂ = 19.B₁₆

</details>

## Section 2 · Logic Circuits & Boolean Algebra

Everything in Sections 3, 4, and 5 builds on this section. Master gates, minterms/maxterms, the 7 algebra rules, DeMorgan, and NAND/NOR conversion.

### 2.1 Basic Gates, Precedence & Reading Circuits

Every signal is 0 or 1. Without parentheses, do **NOT** ($\bar{x}$) first, then **AND** ($xy$), then **OR** ($x+y$)—just like exponents, multiplication, and addition in regular math.

**NAND** is AND with a bubble (invert). **NOR** is OR with a bubble. **XOR** ($A\oplus B$) is 1 when the two inputs are different.

| $A$ | $B$ | AND $AB$ | OR $A+B$ | NAND $\overline{AB}$ | NOR $\overline{A+B}$ | XOR $A\oplus B$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

**Reading a gate circuit:** What function $F(A,B,C)$ does the circuit below compute, and what is $F$ when $A=0, B=1, C=0$?

```digital
{"kind":"circuit","title":"Gate network F = (A + B)C","nodes":[{"id":"A","gate":"INPUT","x":70,"y":90},{"id":"B","gate":"INPUT","x":70,"y":170},{"id":"C","gate":"INPUT","x":250,"y":250},{"id":"G","gate":"OR","x":250,"y":130},{"id":"H","gate":"AND","x":440,"y":190},{"id":"F","gate":"OUTPUT","x":620,"y":190}],"wires":[{"start":"A.out","end":"G.0"},{"start":"B.out","end":"G.1"},{"start":"G.out","end":"H.0"},{"start":"C.out","end":"H.1"},{"start":"H.out","end":"F.0"}]}
```

Label each wire left to right: the OR gate outputs $G = A + B$, and the AND gate outputs $F = (A+B)C$. At $(0,1,0)$, $G=1$ and $F = 1\cdot 0 = 0$.

### Required: truth tables of the basic gates (2 and 3 inputs)

> **Warning:** **The instructor's Dec 9 announcement:** you must know the truth tables of AND, OR, NOT, XOR and XNOR for both **two-input and three-input** cases. They are **not** on the formula sheet.

**Two inputs**

| A | B | AND | OR | XOR | XNOR | NAND | NOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |

**NOT (one input)**

| A | NOT A |
|---|---|
| 0 | 1 |
| 1 | 0 |

**Three inputs**

| A | B | C | AND | OR | XOR | XNOR | NAND | NOR | number of 1s |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 2 |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 2 |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 2 |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 3 |

- **AND** is 1 only when **all** inputs are 1. **OR** is 1 when **at least one** input is 1. **NOT** inverts.
- **XOR** (the *odd function*) is 1 when an **odd number** of inputs are 1. For three inputs it is $A\oplus B\oplus C$ and it is the **sum bit of a full adder**.
- **XNOR** is the complement of XOR (the *coincidence function*). For two inputs it is 1 when the inputs are **equal**. For three inputs it is 1 when an **even number** of inputs are 1 (including 000).
- **Trap:** chaining two-input XNORs does not give the three-input XNOR: $(A\odot B)\odot C=A\oplus B\oplus C$. Always take the **complement of the three-input XOR column**.
- NAND = NOT AND, NOR = NOT OR. NAND is 0 only when all inputs are 1; NOR is 1 only when all inputs are 0.

### 2.2 Truth Tables, Minterms, Maxterms & Canonical SOP / POS

A truth table lists every input combination in binary order (000 to 111, with $x_1$ on the left). From any truth table, there are two standard ways to write the formula for $f$.

#### Minterms and Canonical SOP (use the 1 rows)

A **minterm** $m_i$ is an AND of all the variables that equals 1 on **only** row $i$ and 0 everywhere else.

**Rule:** look at the bits in row $i$. A 1 bit stays plain; a 0 bit gets a bar.

$$\text{Row 5} = 101 \quad\Longrightarrow\quad m_5 = x_1\,\bar{x}_2\,x_3$$

**Why:** an AND is 1 only when every piece is 1. Here $x_1$, $\bar{x}_2$, and $x_3$ are all 1 only when $(x_1, x_2, x_3) = (1, 0, 1)$.

To get **Canonical SOP** (sum of products), OR together the minterms of every row where $f = 1$. For example, if $f = 1$ on rows 1, 2, and 5:

$$f = m_1 + m_2 + m_5 = \bar{x}_1\bar{x}_2 x_3 + \bar{x}_1 x_2\bar{x}_3 + x_1\bar{x}_2 x_3 = \sum m(1, 2, 5)$$

#### Maxterms and Canonical POS (use the 0 rows)

A **maxterm** $M_i$ is an OR of all the variables that equals 0 on **only** row $i$ and 1 everywhere else.

**Rule (opposite of minterms):** a 0 bit stays plain; a 1 bit gets a bar.

$$\text{Row 5} = 101 \quad\Longrightarrow\quad M_5 = \bar{x}_1 + x_2 + \bar{x}_3$$

**Why:** an OR is 0 only when every piece is 0. Here $\bar{x}_1$, $x_2$, and $\bar{x}_3$ are all 0 only at $(1, 0, 1)$.

To get **Canonical POS** (product of sums), AND together the maxterms of every row where $f = 0$. For example, if $f = 0$ only on rows 0 and 5:

$$f = M_0 \cdot M_5 = (x_1 + x_2 + x_3)(\bar{x}_1 + x_2 + \bar{x}_3) = \prod M(0, 5)$$

#### Reference table & complement shortcut

Both forms describe the **same** function—they just split up the rows into the 1 rows ($\sum m$) and the 0 rows ($\prod M$).

| Row | $x_1 x_2 x_3$ | Minterm $m_i$ (1 on this row) | Maxterm $M_i$ (0 on this row) |
|---|---|---|---|
| 0 | 000 | $\bar{x}_1\bar{x}_2\bar{x}_3$ | $x_1 + x_2 + x_3$ |
| 1 | 001 | $\bar{x}_1\bar{x}_2 x_3$ | $x_1 + x_2 + \bar{x}_3$ |
| 2 | 010 | $\bar{x}_1 x_2\bar{x}_3$ | $x_1 + \bar{x}_2 + x_3$ |
| 3 | 011 | $\bar{x}_1 x_2 x_3$ | $x_1 + \bar{x}_2 + \bar{x}_3$ |
| 4 | 100 | $x_1\bar{x}_2\bar{x}_3$ | $\bar{x}_1 + x_2 + x_3$ |
| 5 | 101 | $x_1\bar{x}_2 x_3$ | $\bar{x}_1 + x_2 + \bar{x}_3$ |
| 6 | 110 | $x_1 x_2\bar{x}_3$ | $\bar{x}_1 + \bar{x}_2 + x_3$ |
| 7 | 111 | $x_1 x_2 x_3$ | $\bar{x}_1 + \bar{x}_2 + \bar{x}_3$ |

**Complement shortcut:** flipping $f$ to $\bar{f}$ swaps the 1 rows and 0 rows:

$$f = \sum m(1,2,4,7) = \prod M(0,3,5,6) \quad\Longrightarrow\quad \bar{f} = \sum m(0,3,5,6) = \prod M(1,2,4,7)$$

**Example: Three-Way Light Switch (Description → Canonical SOP & POS)**

A light $f(x_1, x_2, x_3)$ turns ON when an **odd** number of switches are 1. Write its canonical SOP and POS.

1. Find rows with 1 or 3 ones: 001 (1), 010 (2), 100 (4), 111 (7).

   $$f = \sum m(1,2,4,7)$$
2. Write one minterm per 1 row (0 gets a bar, 1 stays plain).

   $$f_{\text{SOP}} = \bar{x}_1\bar{x}_2 x_3 + \bar{x}_1 x_2\bar{x}_3 + x_1\bar{x}_2\bar{x}_3 + x_1 x_2 x_3$$
3. The leftover rows 0, 3, 5, 6 are the 0 rows. Write one maxterm per 0 row (0 stays plain, 1 gets a bar).

   $$f_{\text{POS}} = (x_1+x_2+x_3)(x_1+\bar{x}_2+\bar{x}_3)(\bar{x}_1+x_2+\bar{x}_3)(\bar{x}_1+\bar{x}_2+x_3)$$

**Answer:** f = Σm(1,2,4,7) = ΠM(0,3,5,6).

### 2.3 The 7 Boolean Laws You Actually Use

The full axiom list is on Page 1 of your Formula Sheet. Remember there is **no subtraction or division** ($x + x = x$, never $2x$). These 7 laws do almost all the work:

| Law | SOP Form | POS Form | What it does |
|---|---|---|---|
| Constants | $x\cdot 0=0,\; x\cdot 1=x,\; x\bar{x}=0$ | $x+1=1,\; x+0=x,\; x+\bar{x}=1$ | Drop 0s, 1s, duplicates |
| Distributive | $x(y+z)=xy+xz$ | $x+yz=(x+y)(x+z)$ | Factor or expand `+` over `·` |
| Absorption | $x+xy=x$ | $x(x+y)=x$ | Delete a bigger term with $x$ |
| Combining | $xy+x\bar{y}=x$ | $(x+y)(x+\bar{y})=x$ | Drop a variable that flips |
| Simplification | $x+\bar{x}y=x+y$ | $x(\bar{x}+y)=xy$ | Drop $\bar{x}$ next to $x$ |
| DeMorgan | $\overline{xy}=\bar{x}+\bar{y}$ | $\overline{x+y}=\bar{x}\bar{y}$ | Push bar in, swap `·` ↔ `+` |
| Consensus | $xy+yz+\bar{x}z=xy+\bar{x}z$ | $(x+y)(y+z)(\bar{x}+z)=(x+y)(\bar{x}+z)$ | Drop the redundant $yz$ term |

```steps
title "Proof of Simplification: x + NOT(x)y = x + y"
$$ x + \bar{x}y $$
Start with the left side.
$$ \hl{(x + \bar{x})(x + y)} $$
Apply Distributive POS form: $A + BC = (A+B)(A+C)$.
$$ \hl{1} \cdot (x + y) $$
Since $x + \bar{x} = 1$, the first factor drops out.
$$ \hl{x + y} $$
Done. Use this shortcut whenever you see $x + \bar{x}y$.
```

#### Fast DeMorgan recipe (complementing any expression)

To find $\bar{f}$ without dropping parentheses: **keep all parentheses**, swap every AND (`·`) with OR (`+`), and flip every letter ($x \leftrightarrow \bar{x}$).

$$f = x_1(\bar{x}_2 + x_3) + \bar{x}_1 x_2 \quad\Longrightarrow\quad \bar{f} = (\bar{x}_1 + x_2\bar{x}_3)(x_1 + \bar{x}_2)$$

**Watch the Consensus trap:** in $x_1\bar{x}_2 + \bar{x}_1 x_3$, the consensus term is $\bar{x}_2 x_3$ (the exact partners of $x_1$ and $\bar{x}_1$), NOT $x_2 x_3$.

### 2.4 Two-Level NAND–NAND & NOR–NOR Conversion

CMOS builds NAND and NOR smaller and faster than AND and OR, so exams often ask you to convert a 2-level circuit to all-NAND or all-NOR.

#### SOP (AND–OR) → NAND–NAND

Replace every AND gate and the final OR gate with **NAND** gates. Two bubbles placed back-to-back on a wire cancel out, and DeMorgan turns an inverted-input OR into a NAND.

**Single-literal trap:** if a single variable (like $x_2$) goes straight into the final OR without an AND gate, you **must invert it** with `NAND(x2, x2)` before feeding the final NAND.

$$f = x_2 + x_1\bar{x}_3 = \overline{\overline{x_2} \cdot \overline{x_1\bar{x}_3}}$$

#### POS (OR–AND) → NOR–NOR

Exact mirror image: replace every OR gate and the final AND gate with **NOR** gates, and invert any single variable that feeds the final NOR directly.

### 2.5 Quick Minor Topics: Venn & Timing Diagrams

**Venn diagrams:** two expressions are equal iff they shade the exact same regions. Below, $\overline{xy}$ (outside the overlap) matches $\bar{x} + \bar{y}$ (outside $x$ union outside $y$).

```digital
{"kind":"venn","title":"DeMorgan: NOT(x*y) = NOT x + NOT y","variables":["x","y"],"shaded":[0,1,2]}
```

**Timing diagrams:** just a truth table turned sideways—read each column vertically. Below, $(A,B) = 00\to 1,\; 01\to 1,\; 10\to 0,\; 11\to 1$, which gives $f = \bar{A} + B$.

```digital
{"kind":"timing","title":"Read timing waveforms vertically","unit":"equal intervals; zero delay","signals":[{"name":"A","wave":"0011"},{"name":"B","wave":"0101"},{"name":"f","wave":"1101"}]}
```

### Section 2 Practice

**Problem: Practice 2.1 · F25 Midterm Q1: Canonical SOP → Min SOP → NAND-Only** (intermediate)

Given $f(x_1, x_2, x_3) = \sum m(2,3,4,6,7)$: (a) write the canonical SOP, (b) simplify to minimum SOP, and (c) build it using **NAND gates only** (true inputs only).

<details><summary>Solution</summary>

1. (a) Write minterms for rows 010, 011, 100, 110, 111.

   $$f = \bar{x}_1 x_2\bar{x}_3 + \bar{x}_1 x_2 x_3 + x_1\bar{x}_2\bar{x}_3 + x_1 x_2\bar{x}_3 + x_1 x_2 x_3$$
2. (b) Combine $m_2+m_3=\bar{x}_1 x_2$ and $m_6+m_7=x_1 x_2$, which combine to $x_2$. Then use Simplification ($x_2 + x_1\bar{x}_2\bar{x}_3 = x_2 + x_1\bar{x}_3$).

   $$f = x_2 + x_1\bar{x}_3$$
3. (c) Invert $x_3$ with NAND(x3,x3), build NAND(x1, NOT x3), and invert the lone literal $x_2$ with NAND(x2,x2) before feeding the final NAND.

   $$f = \overline{\overline{x_2} \cdot \overline{x_1\bar{x}_3}}$$

**Answer:** f = x₂ + x₁x̄₃; 4 two-input NAND gates.

</details>

**NAND-only solution diagram for Practice 2.1** (note `Nx2` inverting the single literal $x_2$):

```digital
{"kind":"circuit","title":"Practice 2.1: NAND-only circuit","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x3","gate":"INPUT","x":70,"y":160},{"id":"x2","gate":"INPUT","x":70,"y":250},{"id":"Nx3","gate":"NAND","x":220,"y":160,"inputs":2},{"id":"Nx2","gate":"NAND","x":220,"y":250,"inputs":2},{"id":"P","gate":"NAND","x":390,"y":120},{"id":"Out","gate":"NAND","x":560,"y":185},{"id":"f","gate":"OUTPUT","x":720,"y":185}],"wires":[{"start":"x3.out","end":"Nx3.0"},{"start":"x3.out","end":"Nx3.1"},{"start":"x2.out","end":"Nx2.0"},{"start":"x2.out","end":"Nx2.1"},{"start":"x1.out","end":"P.0"},{"start":"Nx3.out","end":"P.1"},{"start":"P.out","end":"Out.0"},{"start":"Nx2.out","end":"Out.1"},{"start":"Out.out","end":"f.0"}]}
```

**Problem: Practice 2.2 · Exam Q11: Boolean Proof Trap, Canonical Forms & Timing [7 marks]** (intermediate)

(a) [3] Prove or disprove: $f = x_1\bar{x}_2 + \bar{x}_1 x_3 + x_2 x_3$ equals $g = x_1\bar{x}_2 + \bar{x}_1 x_3$.
(b) [2] Write the canonical SOP ($\sum m$) and canonical POS ($\prod M$) of $g(x_1, x_2, x_3)$.
(c) [2] Given $x_1 = 00110011$, $x_2 = 01010101$, $x_3 = 00001111$, write the 8-bit output string for $g$.

<details><summary>Solution</summary>

1. (a) Test $(x_1,x_2,x_3) = (1,1,1)$: $f(1,1,1) = 1$, while $g(1,1,1) = 0$. One counterexample disproves it! (The real consensus term would be $\bar{x}_2 x_3$, not $x_2 x_3$.)

   $$f(1,1,1) = 1 \neq 0 = g(1,1,1) \implies f \neq g$$
2. (b) $g = x_1\bar{x}_2 + \bar{x}_1 x_3$ equals 1 on rows 001, 011, 100, 101 (minterms 1, 3, 4, 5). The remaining rows are the maxterms.

   $$g = \sum m(1,3,4,5) = \prod M(0,2,6,7)$$
3. (c) Read each column $(x_1,x_2,x_3)$: 000→0, 010→0, 100→1, 110→0, 001→1, 011→1, 101→1, 111→0.

   $$g = 00101110$$

**Answer:** (a) f ≠ g (at 111); (b) Σm(1,3,4,5) = ΠM(0,2,6,7); (c) 00101110.

</details>

## Section 3 · Implementation Technology

This section looks scary because it mixes voltages, transistors, and chip names—but there are only 5 straightforward ideas. Take them one at a time.

### 3.1 Voltage Levels & Noise Margins

On a real wire, logic 0 is a low voltage (near 0 V) and logic 1 is a high voltage (near $V_{DD}$). Wires pick up electrical noise, so the **sender** promises a strict voltage while the **receiver** accepts a wider band.

| Symbol | Meaning |
|---|---|
| $V_{OH}$ | Lowest voltage the **sender** guarantees for a 1 |
| $V_{IH}$ | Lowest voltage the **receiver** still reads as 1 |
| $V_{IL}$ | Highest voltage the **receiver** still reads as 0 |
| $V_{OL}$ | Highest voltage the **sender** allows for a 0 |

The gap between $V_{IL}$ and $V_{IH}$ is the **undefined zone** (voltages here can be misread). Always check $V_{OL} < V_{IL} < V_{IH} < V_{OH}$.

$$NM_H = V_{OH} - V_{IH}, \qquad NM_L = V_{IL} - V_{OL}$$

**Example:** If $V_{OH}=4.6\,\text{V},\; V_{IH}=3.5\,\text{V},\; V_{IL}=1.5\,\text{V},\; V_{OL}=0.3\,\text{V}$, then $NM_H = 4.6 - 3.5 = 1.1\,\text{V}$ and $NM_L = 1.5 - 0.3 = 1.2\,\text{V}$.

**Why it matters:** $NM_H = 1.1\,\text{V}$ means a HIGH wire can take up to $1.1\,\text{V}$ of noise before the receiver misreads it.

### 3.2 Transistors as Switches (NMOS vs. PMOS)

Treat every MOSFET as a simple on/off switch controlled by its gate input (this table is on Page 2 of your Formula Sheet):

| Transistor | ON when input is | Where it sits in CMOS |
|---|---|---|
| **NMOS** (no bubble) | **1** ($V_{DD}$) | Bottom (**PDN** — pulls $f$ down to Gnd = 0) |
| **PMOS** (has bubble) | **0** (0 V) | Top (**PUN** — pulls $f$ up to $V_{DD}$ = 1) |

Every CMOS gate has the same sandwich layout: **PMOS on top, NMOS on the bottom, output $f$ in the middle.**

#### Why old Resistor-Load NMOS wasted power

Older chips put NMOS switches on the bottom and a plain resistor on top. Look at this resistor-load NAND—what happens when $A = 1$ and $B = 1$?

```schematic
terminal 0,6 "VDD" above
R1 0,6 -> 0,4 "pull-up"
S1 0,4 -> 0,2 "A"
S2 0,2 -> 0,0 "B"
wire 0,4 -> 2,4
terminal 2,4 "f" right
ground 0,0
```

When $A = B = 1$, both switches close and pull $f$ down to 0 ($f = \overline{AB}$). The problem is that current keeps flowing from $V_{DD}$ through the resistor straight to Gnd, wasting **static power** the whole time $f$ stays 0.

### 3.3 Drawing Any Static CMOS Gate (The Easy 3-Shape Rule)

**CMOS** replaces that resistor with a **PMOS network (PUN)** on top. Because top and bottom are exact opposites, one side is always OFF—so **zero static current** flows.

Every wiring connection follows just two rules:

- **AND** ($\cdot$) = **series** (stacked one under the other)
- **OR** ($+$) = **parallel** (side by side)

Draw one half **normal** (matching the formula) and the other half **swapped** (series ↔ parallel). Always label every transistor with the **plain** letter ($x_1$, never $\bar{x}_1$):

| Shape of $f$ | PMOS (top) | NMOS (bottom) |
|---|---|---|
| **Every letter barred:** $\bar{x}_1 + \bar{x}_2\bar{x}_3$ | **normal** | swapped |
| **One bar over plain letters:** $\overline{x_1 + x_2 x_3}$ | swapped | **normal** |
| **No bars at all:** $x_1 + x_2 x_3$ | swapped | **normal**, then add a 2T NOT on the output |

**Watch it step by step** (click Next on each card):

```logicsteps
title "Shape 1 — Every letter barred: f = NOT x1 + NOT x2 NOT x3"
== PMOS (top) normal
{"kind":"cmos","title":"f = NOT x1 + NOT x2 NOT x3","pdn":{"series":[{"gate":"x1"},{"parallel":[{"gate":"x2"},{"gate":"x3"}]}]},"show":"pun"}
--
Read $\bar{x}_1 + \bar{x}_2\bar{x}_3$ directly onto PMOS: $x_1$ in **parallel** with ($x_2$ in **series** with $x_3$).
== NMOS (bottom) swapped
{"kind":"cmos","title":"f = NOT x1 + NOT x2 NOT x3","pdn":{"series":[{"gate":"x1"},{"parallel":[{"gate":"x2"},{"gate":"x3"}]}]}}
--
Keep the exact same letters and swap series ↔ parallel: $x_1$ in **series** with ($x_2$ in **parallel** with $x_3$). Done!
```

```logicsteps
title "Shape 2 — One bar over plain letters: f = NOT(x1 + x2 x3)"
== NMOS (bottom) normal
{"kind":"cmos","title":"f = NOT(x1 + x2 x3)","pdn":{"parallel":[{"gate":"x1"},{"series":[{"gate":"x2"},{"gate":"x3"}]}]},"show":"pdn"}
--
Read $x_1 + x_2 x_3$ directly onto NMOS: $x_1$ in **parallel** with ($x_2$ in **series** with $x_3$).
== PMOS (top) swapped
{"kind":"cmos","title":"f = NOT(x1 + x2 x3)","pdn":{"parallel":[{"gate":"x1"},{"series":[{"gate":"x2"},{"gate":"x3"}]}]}}
--
Swap series ↔ parallel for PMOS: $x_1$ in **series** with ($x_2$ in **parallel** with $x_3$). Done!
```

**The 3 starter CMOS gates** — check how every top half is the series ↔ parallel mirror of the bottom half:

```digital
{"kind":"cmos","title":"CMOS Inverter (2T)","pdn":{"gate":"A"}}
```

```digital
{"kind":"cmos","title":"CMOS 2-NAND (4T): NMOS series","pdn":{"series":[{"gate":"A"},{"gate":"B"}]}}
```

```digital
{"kind":"cmos","title":"CMOS 2-NOR (4T): NMOS parallel","pdn":{"parallel":[{"gate":"A"},{"gate":"B"}]}}
```

#### Transistor counting shortcut

| Gate | Static CMOS Transistors |
|---|---|
| NOT | 2 |
| $n$-input NAND or NOR | $2n$ |
| $n$-input AND or OR | $2n + 2$ (NAND/NOR + 2T inverter) |
| Single complex inverting gate | $2 \times (\text{number of NMOS transistors})$ |

**Example: PS2 Q1: Counting Transistors in a Drawn Schematic**

A circuit uses **3 NOT gates**, **4 three-input AND gates**, and **1 four-input OR gate**. How many CMOS transistors does it need?

1. 3 NOT gates: $3 \times 2 = 6$.

   $$3 \times 2 = 6$$
2. 4 three-input AND gates: each is 3-NAND (6T) + inverter (2T) = 8T.

   $$4 \times 8 = 32$$
3. 1 four-input OR gate: 4-NOR (8T) + inverter (2T) = 10T. Add them up.

   $$6 + 32 + 10 = 48\text{ transistors}$$

**Answer:** 48 transistors.

### 3.4 Going Both Ways: Factor Before CMOS & Reading a Drawn CMOS Gate

**Example: Ch 3 Slides 54 & 56: Minimal CMOS for F = xy + xz and F = xy + xz + yz**

Design minimal static CMOS circuits for (a) $F = xy + xz$ and (b) $F = xy + xz + yz$.

1. (a) Always factor first to save transistors: $F = x(y+z)$. No bars → Shape 3! Build $G = \overline{x(y+z)}$ first: NMOS has $x$ in series with $(y \parallel z)$ (3 NMOS), PMOS is the dual (3 PMOS).

   $$G = \overline{x(y+z)}$$
2. (a) Add a 2T output inverter to flip $G$ to $F$. Total = $3 + 3 + 2 = 8$ transistors.

   $$F = \bar{G} = x(y+z)\quad (8\text{T})$$
3. (b) Factor $F = x(y+z) + yz$. Build $G = \overline{x(y+z) + yz}$ (5 NMOS + 5 PMOS), plus a 2T inverter = 12 transistors.

   $$F = \overline{\overline{x(y+z) + yz}}\quad (12\text{T})$$

**Answer:** (a) 8 transistors; (b) 12 transistors.

**Going backward (PS2 Q4):** How do you read $f(A,B,C,D)$ from a drawn CMOS circuit?

```digital
{"kind":"cmos","title":"PS2 Q4: Read the bottom NMOS network","pdn":{"series":[{"gate":"A"},{"parallel":[{"gate":"D"},{"series":[{"gate":"B"},{"gate":"C"}]}]}]}}
```

Ignore the top PMOS half and just read the bottom NMOS path to Gnd: `A` is in **series** with (`D` in **parallel** with `B` series `C`), so the bottom conducts when $\bar{f} = A(D + BC)$.

$$f = \overline{A(D + BC)} = \bar{A} + \bar{D}(\bar{B} + \bar{C}) = \sum m(0,1,2,3,4,5,6,7,8,10,12)$$

### 3.5 Chips: 7400, PLA, PAL, CPLD, FPGA (LUTs) & ASIC

| Chip | How it builds logic | Main trade-off |
|---|---|---|
| **7400 Series** | Fixed tiny chips (a few gates) | Simple, too small for big systems |
| **PLA** | Programmable AND + Programmable OR | Very flexible (shares terms); slower & costlier |
| **PAL** | Programmable AND + Fixed OR + macrocell | Cheaper & faster than PLA; less flexible |
| **CPLD** | Many PAL-like blocks + routing + macrocells | Nonvolatile (keeps config off); ~10k gates |
| **FPGA** | Grid of **LUTs** + flip-flops + routing | Huge capacity; **no AND/OR planes**; volatile SRAM |
| **ASIC / Custom** | Full-custom, Standard Cells, Gate Arrays | Fastest & smallest; expensive & slow to design |

#### How an FPGA Lookup Table (LUT) works

A $k$-input LUT does not use AND/OR gates at all. It stores all $2^k$ output bits of a truth table inside tiny **SRAM memory cells**, and uses a **$2^k$-to-1 MUX** driven by the $k$ inputs to pick the right row.

A 2-input LUT holds **4** bits; a 3-input LUT holds **8** bits; commercial FPGAs usually use 4-to-6-input LUTs.

### 3.6 Delay, Fan-In, Fan-Out & Tri-State Buffers

- **Rise time ($t_r$):** time for a node voltage to climb from **10% to 90%** of $V_{DD}$.
- **Propagation delay ($t_p$):** time from an input changing to the output changing.
- **Fan-in (inputs to one gate):** a $K$-input gate stacks $K$ transistors in **series**. That increases delay AND raises $V_{OL}$ (shrinking your noise margin!). That is why real gates cap fan-in around 2–4.
- **Fan-out (gates driven by one output):** each extra gate adds capacitance ($C_n = nC$), so delay grows linearly with $n$. Fix it by inserting a **buffer** ($f = x$, built with bigger transistors).
- **Tri-state buffer:** has input $x$, output $f$, and enable $e$. When $e=1$, $f=x$; when $e=0$, output disconnects into **high-impedance ($Z$)**. Two tri-state buffers enabled by $s$ and $\bar{s}$ share one wire to make a 2-to-1 MUX.

### Section 3 Practice

**Problem: Practice 3.1 · F25 Final Q5: CMOS Gate Analysis & ON/OFF Table [6 marks]** (introductory)

In a 2-input CMOS NAND gate, $T_1, T_2$ are parallel PMOS (gates $x_1, x_2$) and $T_3, T_4$ are series NMOS (gates $x_1, x_2$).
(a) [3] Identify the logic function $f(x_1, x_2)$.
(b) [3] Fill in on or off for $T_1, T_2, T_3, T_4$ and output $f$ across all four rows.

<details><summary>Solution</summary>

**(a)** Both series NMOS ($T_3, T_4$) must turn ON to pull $f$ to Gnd, which happens only when $x_1=x_2=1$. So $\bar{f} = x_1 x_2$, giving $f = \overline{x_1 x_2}$ (2-NAND).

**(b)** PMOS ($T_1,T_2$) is ON when its gate is 0; NMOS ($T_3,T_4$) is ON when its gate is 1:

| $x_1$ | $x_2$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $f$ |
|---|---|---|---|---|---|---|
| 0 | 0 | on | on | off | off | 1 |
| 0 | 1 | on | off | off | on | 1 |
| 1 | 0 | off | on | on | off | 1 |
| 1 | 1 | off | off | on | on | 0 |

**Answer:** f = NOT(x₁x₂); only row 11 turns both NMOS on and pulls f to 0.

</details>

**Problem: Practice 3.2 · PS2 Q3 & Q5: Missing PUN & Simplify Before CMOS** (intermediate)

(a) **PS2 Q3:** An NMOS PDN has $x_2$ in parallel with series $(x_1, x_3)$. Find the dual PMOS PUN and $f$.
(b) **PS2 Q5:** Simplify $f(x_1,x_2,x_3,x_4) = \sum m(0,1,2,4,6,8,10,12,14)$ and design its CMOS circuit.

<details><summary>Solution</summary>

1. (a) Bottom NMOS conducts on $x_2 + x_1 x_3$, so $f = \overline{x_2 + x_1 x_3}$. Swap series ↔ parallel for top PMOS: $x_2$ in series with $(x_1 \parallel x_3)$ (6 transistors).

   $$f = \overline{x_2 + x_1 x_3}$$
2. (b) All 8 even minterms ($x_4=0$) collapse to $\bar{x}_4$; row 1 (0001) pairs with row 0 (0000) to give $\bar{x}_1\bar{x}_2\bar{x}_3$.

   $$f = \bar{x}_4 + \bar{x}_1\bar{x}_2\bar{x}_3$$
3. (b) Notice every letter is barred (Shape 1)! Top PMOS is normal: $x_4$ parallel $(x_1\text{ series }x_2\text{ series }x_3)$. Bottom NMOS is swapped: $x_4$ series $(x_1 \parallel x_2 \parallel x_3)$. 8 transistors, no inverter needed!

   $$\bar{f} = x_4(x_1 + x_2 + x_3)$$

**Answer:** (a) 6T, PUN = x₂ series (x₁ || x₃); (b) 8T, no inverter needed.

</details>

**Problem: Practice 3.3 · Exam Q12: Noise Margins, PLDs, Fan-In & Tri-State [7 marks]** (intermediate)

(a) [2] A logic family has $V_{OH}=4.6\,\text{V},\; V_{IH}=3.3\,\text{V},\; V_{IL}=1.4\,\text{V},\; V_{OL}=0.2\,\text{V}$. Find $NM_H$ and $NM_L$.
(b) [2] Compare a PLA, a PAL, and an FPGA LUT.
(c) [3] Why does high fan-in hurt speed and $V_{OL}$, and how do two tri-state buffers make a 2-to-1 MUX?

<details><summary>Solution</summary>

1. (a) Subtract the sender and receiver thresholds.

   $$NM_H = 4.6 - 3.3 = 1.3\,\text{V}, \qquad NM_L = 1.4 - 0.2 = 1.2\,\text{V}$$
2. (b) PLA: programmable AND + programmable OR. PAL: programmable AND + fixed OR (cheaper/faster, less flexible). FPGA LUT: $2^k$ SRAM bits storing the truth table + a MUX (no AND/OR planes).
3. (c) High fan-in puts $K$ transistors in series, raising resistance/capacitance (slower) and voltage drop across the pull-down path (higher $V_{OL}$, smaller noise margin). Two tri-state buffers on one wire—enabled by $s$ (for $w_1$) and $\bar{s}$ (for $w_0$)—ensure one drives the wire while the other stays disconnected ($Z$).

**Answer:** (a) 1.3 V, 1.2 V; (b) PLA/PAL/LUT; (c) series transistors + tri-state MUX.

</details>

## Section 4 · Optimized Logic Implementation (From Scratch)

If you skipped Section 4, relax—it is actually the most visual, mechanical part of the exam. A **Karnaugh map (K-map)** is just a truth table arranged as a grid so neighboring squares differ by **1 variable**. Circling neighbors replaces Boolean algebra.

### 4.1 How to Draw & Fill a K-Map

> **Warning:** **Formula Sheet Layout (required on the exam):**
> Put **$x_1 x_2$ across the top columns** (00, 01, 11, 10) and **$x_3$** or **$x_3 x_4$** **down the side rows** (00, 01, 11, 10).
> Notice **11 comes before 10** (Gray order) so moving 1 square—or wrapping off an edge to the opposite side—always flips **exactly 1 bit**.

Here is where every minterm number $m_0$–$m_{15}$ lands on the Formula Sheet 4-variable K-map:

| $x_3 x_4 \backslash x_1 x_2$ | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | $m_0$ | $m_4$ | $m_{12}$ | $m_8$ |
| 01 | $m_1$ | $m_5$ | $m_{13}$ | $m_9$ |
| 11 | $m_3$ | $m_7$ | $m_{15}$ | $m_{11}$ |
| 10 | $m_2$ | $m_6$ | $m_{14}$ | $m_{10}$ |

#### The 3 grouping rules

1. **Power-of-2 rectangles only:** circle 1, 2, 4, 8, or 16 cells (never 3, 6, or diagonals).
2. **Wraparound is legal:** top touches bottom, left touches right, and all 4 corners form one legal 4-cell group.
3. **Bigger group = fewer letters:** a group of $2^k$ cells drops $k$ variables. Keep only the variables that stay constant inside the rectangle; drop any variable that changes between 0 and 1.

### 4.2 Minimum SOP, Prime Implicants & Essential PIs

For SOP, circle the **1s**. Look at $f(x_1, x_2, x_3) = \sum m(1, 2, 3, 5)$ below. *(Note: the SVG renderer puts $x_1$ on rows and $x_2 x_3$ on columns, which gives the exact same minterms and groups.)*

```digital
{"kind":"kmap","title":"PS3 Q1: Minimum SOP","variables":["x1","x2","x3"],"ones":[1,2,3,5],"groups":[{"cells":[2,3],"label":"x1=0, x2=1 -> NOT x1 * x2"},{"cells":[1,5],"label":"x2=0, x3=1 -> NOT x2 * x3"}]}
```

In group {2, 3}, $x_1=0$ and $x_2=1$ stay constant while $x_3$ changes → $\bar{x}_1 x_2$. In group {1, 5}, $x_2=0$ and $x_3=1$ stay constant → $\bar{x}_2 x_3$.

$$f_{\text{SOP}} = \bar{x}_1 x_2 + \bar{x}_2 x_3$$

#### PIs and EPIs (exam vocabulary)

- **Implicant:** any legal rectangle of 1s (and optional don't-cares) containing no 0s.
- **Prime Implicant (PI):** a rectangle that **cannot grow any bigger** without hitting a 0.
- **Essential Prime Implicant (EPI):** a PI that covers at least one 1 that **no other PI covers**. You must pick every EPI.

**3-step algorithm:** (1) Find all PIs. (2) Lock in every EPI first. (3) If any 1 is still uncovered, pick the cheapest leftover PIs.

### 4.3 Minimum POS (Grouping 0s) & Don't-Cares

#### Minimum POS: circle the 0s

Circle the largest rectangles of **0s** using the same rules, then write a **sum term** for each group using the **maxterm sign rule**: constant 0 stays plain ($x$), constant 1 gets a bar ($\bar{x}$).

*(Backup method: find minimum SOP of $\bar{f}$ by treating 0s as 1s, then apply DeMorgan once.)*

**Same function (PS3 Q1) as minimum POS:** circle zero-groups {0, 4} and {6, 7}:

```digital
{"kind":"kmap","title":"PS3 Q1: Minimum POS (group zeros)","variables":["x1","x2","x3"],"ones":[1,2,3,5],"target":0,"groups":[{"cells":[0,4],"label":"x2=0, x3=0 -> (x2 + x3)"},{"cells":[6,7],"label":"x1=1, x2=1 -> (NOT x1 + NOT x2)"}]}
```

$$f_{\text{POS}} = (x_2 + x_3)(\bar{x}_1 + \bar{x}_2)$$

#### Don't-Cares (D or X)

Some input rows can never happen (like 1010–1111 in BCD). Treat each **d** as a wildcard: include it in a group **only if it makes a required group bigger**. Never add a group just to cover leftover **d** cells.

**5-variable K-map note:** draw two 4-variable maps side by side ($x_5=0$ and $x_5=1$). Cells in the exact same position on both maps are neighbors and drop $x_5$.

### 4.4 Circuit Cost & Multiple-Output Sharing

$$\text{Cost} = (\text{number of gates}) + (\text{total number of gate inputs})$$

- **Complemented inputs:** if $\bar{x}_i$ is available, don't count NOT gates. If only true inputs are available, add +2 (1 gate + 1 input) per inverted variable (shared if used more than once).
- **Single-literal term:** a lone variable like $x_2$ going straight into the final OR needs no AND gate.
- **Multi-output sharing:** when building $f_1$ and $f_2$ together, a shared AND gate is built only **once**. Sharing a smaller product term between both outputs often beats optimizing $f_1$ and $f_2$ separately.

### 4.5 Multilevel Synthesis: Factoring, Decomposition & Multilevel NAND/NOR

Two-level SOP/POS fails when gates have a **maximum fan-in** (like 2-input gates) or when terms repeat. Multilevel circuits add extra levels of delay in exchange for way fewer gates.

#### Factoring (Distributive Law)

Pull out common letters just like high-school algebra to shrink fan-in:

$$x_1 x_3 x_6 + x_1 x_4 x_5 x_6 + x_2 x_3 x_7 + x_2 x_4 x_5 x_7 = (x_1 x_6 + x_2 x_7)(x_3 + x_4 x_5)$$

Now every single gate has fan-in 2.

#### Functional Decomposition

Spot a repeated mini-function (like $g = x_3 \oplus x_4$) and build it once:

$$f = x_1(\bar{x}_3 x_4 + x_3\bar{x}_4) + x_2(\bar{x}_3\bar{x}_4 + x_3 x_4) = x_1 g + x_2\bar{g}$$

That cuts the cost from 25 down to 14.

#### Tracing a multilevel NAND–NOR circuit (Ch 4 Ex 8.9)

To analyze a drawn multilevel NAND–NOR network, work backward from $f$ using DeMorgan at each gate:

```digital
{"kind":"circuit","title":"Ex 8.9: Multilevel NAND-NOR network","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x2","gate":"INPUT","x":70,"y":150},{"id":"x3","gate":"INPUT","x":70,"y":230},{"id":"x4","gate":"INPUT","x":70,"y":310},{"id":"x5","gate":"INPUT","x":450,"y":310},{"id":"P1","gate":"NAND","x":230,"y":180},{"id":"P2","gate":"NAND","x":400,"y":115},{"id":"P3","gate":"NAND","x":400,"y":250},{"id":"P4","gate":"NOR","x":580,"y":180},{"id":"OUT","gate":"NOR","x":760,"y":235},{"id":"f","gate":"OUTPUT","x":930,"y":235}],"wires":[{"start":"x2.out","end":"P1.0"},{"start":"x3.out","end":"P1.1"},{"start":"x1.out","end":"P2.0"},{"start":"P1.out","end":"P2.1"},{"start":"x3.out","end":"P3.0","via":[[150,230],[150,240]]},{"start":"x4.out","end":"P3.1"},{"start":"P2.out","end":"P4.0"},{"start":"P3.out","end":"P4.1"},{"start":"P4.out","end":"OUT.0"},{"start":"x5.out","end":"OUT.1"},{"start":"OUT.out","end":"f.0"}]}
```

**Example: Ch 4 Example 8.9: Backward Analysis**

Find the simplified SOP for $f$ in the NAND–NOR circuit above.

1. Start at the output NOR and cancel the double bar on $P_4 = \overline{P_2 + P_3}$.

   $$f = \overline{P_4 + x_5} = \bar{P}_4\bar{x}_5 = (P_2 + P_3)\bar{x}_5$$
2. Expand the NAND gates with DeMorgan: $P_1 = \overline{x_2 x_3}$, so $P_2 = \bar{x}_1 + x_2 x_3$ and $P_3 = \bar{x}_3 + \bar{x}_4$.

   $$f = (\bar{x}_1 + x_2 x_3 + \bar{x}_3 + \bar{x}_4)\bar{x}_5$$
3. Use Simplification ($x_2 x_3 + \bar{x}_3 = x_2 + \bar{x}_3$) and distribute $\bar{x}_5$.

   $$f = \bar{x}_1\bar{x}_5 + x_2\bar{x}_5 + \bar{x}_3\bar{x}_5 + \bar{x}_4\bar{x}_5$$

**Answer:** f = x̄₁x̄₅ + x₂x̄₅ + x̄₃x̄₅ + x̄₄x̄₅.

### Section 4 Practice

**Problem: Practice 4.1 · F25 Final Q1 & PS3 Q2: 4-Var K-Map POS with Don't-Cares [5 marks]** (intermediate)

Using the Formula Sheet K-map layout, find the **minimum-cost POS** (and list all PIs and EPIs of zeros) for:
$$f(x_1,x_2,x_3,x_4) = \sum m(0,2,8,9,10,15) + D(1,3,6,7)$$

<details><summary>Solution</summary>

1. **Required 0 cells:** everything not in ones or D is **{4, 5, 11, 12, 13, 14}**.
2. **Maximal zero-groups (using d at 3 and 6):**
   - {4, 5, 12, 13} ($x_2=1, x_3=0$) $\to (\bar{x}_2 + x_3)$ *(EPI: uniquely covers 5, 13)*.
   - {4, 6, 12, 14} ($x_2=1, x_4=0$, using $d_6$) $\to (\bar{x}_2 + x_4)$ *(EPI: uniquely covers 14)*.
   - {3, 11} ($x_2=0, x_3=1, x_4=1$, using $d_3$) $\to (x_2 + \bar{x}_3 + \bar{x}_4)$ *(EPI: uniquely covers 11)*.

```digital
{"kind":"kmap","title":"F25 Q1 Solution: Minimum POS (zeros)","variables":["x1","x2","x3","x4"],"ones":[0,2,8,9,10,15],"dont_cares":[1,3,6,7],"target":0,"groups":[{"cells":[4,5,12,13],"label":"NOT x2 + x3 (EPI: 5,13)"},{"cells":[4,6,12,14],"label":"NOT x2 + x4 (EPI: 14)"},{"cells":[3,11],"label":"x2 + NOT x3 + NOT x4 (EPI: 11)"}]}
```

*(Bonus check: minimum SOP is $\bar{x}_2\bar{x}_3 + \bar{x}_2\bar{x}_4 + x_2 x_3 x_4$, also 3 EPIs.)*

**Answer:** f = (x̄₂ + x₃)(x̄₂ + x₄)(x₂ + x̄₃ + x̄₄); all 3 PIs are essential.

</details>

**Problem: Practice 4.2 · Exam Q7: Multi-Output K-Map Sharing & Cost [6 marks]** (intermediate)

Two outputs share inputs (complemented inputs available):
$$f_1 = \sum m(1,3,5,7,12,14) + D(9,15), \qquad f_2 = \sum m(1,5,10,11,12,14) + D(7,15)$$
(a) [2] Find minimum SOP for $f_1$ and $f_2$ separately and compute total separate cost.
(b) [4] Share gates between $f_1$ and $f_2$ and find the cost savings.

<details><summary>Solution</summary>

**(a) Separate optimization:**
- $f_1$: {1,3,5,7} ($\bar{x}_1 x_4$) + {12,14} ($x_1 x_2\bar{x}_4$). Cost = 3 gates + (2+3+2 = 7) inputs = **10**.
- $f_2$: {1,5} ($\bar{x}_1\bar{x}_3 x_4$) + {10,11} ($x_1\bar{x}_2 x_3$) + {12,14} ($x_1 x_2\bar{x}_4$). Cost = 4 gates + (3+3+3+3 = 12) inputs = **16**.
- Separate total = $10 + 16 = \mathbf{26}$.

```digital
{"kind":"kmap","title":"Q7: f1 & f2 share x1*x2*NOT(x4)","variables":["x1","x2","x3","x4"],"ones":[1,3,5,7,12,14],"dont_cares":[9,15],"groups":[{"cells":[1,3,5,7],"label":"NOT x1 * x4 (f1)"},{"cells":[12,14],"label":"x1 * x2 * NOT x4 (SHARED!)"}]}
```

**(b) Shared circuit:** Build $P = x_1 x_2\bar{x}_4$ (12,14) **once** and feed it to both OR gates: 4 ANDs + 2 ORs = 6 gates, inputs = (2+3+3+3)+(2+3) = 16. Total = $6 + 16 = \mathbf{22}$ (**saves 4**).

**Answer:** (a) Separate cost = 26; (b) Shared cost = 22 (saves 4).

</details>

**Problem: Practice 4.3 · Exam Q8: Factoring, 2-Input NAND & Circuit Analysis [8 marks]** (intermediate)

(a) [4] Factor $f = x_1\bar{x}_2 x_4 + x_1 x_3 x_4 + \bar{x}_2 x_5 + x_3 x_5$ so every gate has **max fan-in 2**, then convert to **2-input NAND gates only** (complemented inputs available).
(b) [4] Trace the NAND–NOR circuit below and simplify $g(x_1, x_2, x_3, x_4)$:

```digital
{"kind":"circuit","title":"Q8(b): Multilevel NAND-NOR circuit","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x2","gate":"INPUT","x":70,"y":150},{"id":"x3","gate":"INPUT","x":70,"y":230},{"id":"x4","gate":"INPUT","x":70,"y":300},{"id":"N1","gate":"NAND","x":240,"y":115},{"id":"N2","gate":"NAND","x":240,"y":265},{"id":"NO","gate":"NOR","x":430,"y":190},{"id":"G","gate":"OUTPUT","x":600,"y":190,"label":"g"}],"wires":[{"start":"x1.out","end":"N1.0"},{"start":"x2.out","end":"N1.1"},{"start":"x3.out","end":"N2.0"},{"start":"x4.out","end":"N2.1"},{"start":"N1.out","end":"NO.0"},{"start":"N2.out","end":"NO.1"},{"start":"NO.out","end":"G.0"}]}
```

<details><summary>Solution</summary>

1. (a) Pull out $(\bar{x}_2 + x_3)$ from all four terms.

   $$f = (x_1 x_4 + x_5)(\bar{x}_2 + x_3)$$
2. (a) Build each 2-input piece with NANDs: $A = \text{NAND}(x_1,x_4) = \overline{x_1 x_4}$, $B = \text{NAND}(A,\bar{x}_5) = x_1 x_4 + x_5$, $C = \text{NAND}(x_2,\bar{x}_3) = \bar{x}_2 + x_3$, $D = \text{NAND}(B,C) = \bar{f}$, and $f = \text{NAND}(D,D)$ (5 two-input NANDs).
3. (b) $P_1 = \overline{x_1 x_2}$, $P_2 = \overline{x_3 x_4}$. Output NOR applies DeMorgan:

   $$g = \overline{P_1 + P_2} = \bar{P}_1 \bar{P}_2 = x_1 x_2 x_3 x_4$$

**Answer:** (a) f = (x₁x₄ + x₅)(x̄₂ + x₃), 5 two-input NANDs; (b) g = x₁x₂x₃x₄.

</details>

**Problem: Practice 4.4 · PS3 Q7 & Q10: Fan-In-2 XOR Trick & Complementing First** (advanced)

(a) **PS3 Q7:** Find the simplest realization of $f = \sum m(0,3,4,7,9,10,13,14)$ with **max fan-in 2**.
(b) **PS3 Q10:** Build $g = \sum m(0,1,2,3,4,6,8,9,12)$ with the fewest **2-input NAND gates** (hint: look at $\bar{g}$!).

<details><summary>Solution</summary>

1. (a) K-map pairs {0,4}, {3,7}, {9,13}, {10,14} drop $x_2$ completely. Factor $x_1$ and spot $p = x_3 \oplus x_4$.

   $$f = \bar{x}_1\bar{p} + x_1 p = \overline{x_1 \oplus (x_3 \oplus x_4)}$$
2. (b) The zeros of $g$ are {5,7,10,11,13,14,15}, which group into just two quads: $\bar{g} = x_2 x_4 + x_1 x_3$. Complement once!

   $$g = \overline{x_2 x_4 + x_1 x_3} = \overline{x_2 x_4} \cdot \overline{x_1 x_3}$$
3. (b) Two NANDs build $\overline{x_2 x_4}$ and $\overline{x_1 x_3}$, then a NAND + tied-input NAND inverter ANDs them together = 4 two-input NANDs.

**Answer:** (a) 1 XOR + 1 XNOR (2 gates); (b) 4 two-input NANDs.

</details>

## Section 5 · Arithmetic & Combinational Blocks (From Scratch)

This section is worth about **half the final exam**. Part 5A covers signed numbers and adders; Part 5B covers MUXes, Shannon's expansion, shifters, decoders, and 2-input LUTs.

### 5.1 Signed Binary Numbers (Sign-Mag, 1's Comp, 2's Comp)

In every signed system, the **leftmost bit (MSB)** is the sign bit: 0 means positive, 1 means negative. The three systems only differ in how they store negative numbers:

| Encoding ($n$ bits) | Range | Zeros | How to make $-P$ | 8-bit -5 |
|---|---|---|---|---|
| Unsigned | $0$ to $2^n - 1$ | One (0000) | N/A | N/A |
| Sign-Magnitude | $-(2^{n-1}-1)$ to $+(2^{n-1}-1)$ | Two (+0, -0) | Flip **only MSB** | 10000101 |
| 1's Complement | $-(2^{n-1}-1)$ to $+(2^{n-1}-1)$ | Two (0000, 1111) | Flip **all bits** | 11111010 |
| 2's Complement | $-2^{n-1}$ to $+(2^{n-1}-1)$ | **One** (0000) | Flip all bits, **+ 1** | 11111011 |

$$V_{\text{2C}} = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$$

#### Two 2's-complement shortcuts

- **Fast decode:** read the bits as unsigned $U$; if MSB is 1, subtract $2^n$. Example (10-bit 1011100111): unsigned = 743, MSB = 1 → $743 - 1024 = -281$.
- **Sign extension (widening):** copy the leftmost sign bit to the left. Example: 8-bit 11111011 (-5) becomes 12-bit 111111111011 (-5).

### 5.2 Half Adder, Full Adder & Ripple-Carry Adder

A **Half Adder (HA)** adds two 1-bit inputs $x, y$. A **Full Adder (FA)** adds three 1-bit inputs ($x_i, y_i$, plus carry-in $c_i$):

$$\text{HA: } s = x\oplus y,\;\; c = xy \qquad\qquad \text{FA: } s_i = x_i\oplus y_i\oplus c_i,\;\; c_{i+1} = x_i y_i + x_i c_i + y_i c_i$$

**Full Adder built from 2 Half Adders + 1 OR gate** (chain $n$ Full Adders together to make an $n$-bit **Ripple-Carry Adder**):

```digital
{"kind":"circuit","title":"Full Adder (2 Half Adders + 1 OR)","nodes":[{"id":"x","gate":"INPUT","x":70,"y":80},{"id":"y","gate":"INPUT","x":70,"y":150},{"id":"ci","gate":"INPUT","x":250,"y":360,"label":"cin"},{"id":"X1","gate":"XOR","x":250,"y":115},{"id":"A1","gate":"AND","x":250,"y":215},{"id":"X2","gate":"XOR","x":450,"y":115},{"id":"A2","gate":"AND","x":450,"y":300},{"id":"OR1","gate":"OR","x":640,"y":245},{"id":"s","gate":"OUTPUT","x":640,"y":115},{"id":"co","gate":"OUTPUT","x":810,"y":245,"label":"cout"}],"wires":[{"start":"x.out","end":"X1.0"},{"start":"y.out","end":"X1.1"},{"start":"x.out","end":"A1.0","via":[[150,80],[150,205]]},{"start":"y.out","end":"A1.1","via":[[175,150],[175,225]]},{"start":"X1.out","end":"X2.0"},{"start":"ci.out","end":"X2.1","via":[[360,360],[360,125]]},{"start":"X1.out","end":"A2.0","via":[[340,115],[340,290]]},{"start":"ci.out","end":"A2.1"},{"start":"A1.out","end":"OR1.0"},{"start":"A2.out","end":"OR1.1"},{"start":"X2.out","end":"s.0"},{"start":"OR1.out","end":"co.0"}]}
```

**Multiply-by-3 hardware trick:** $3A = 2A + A$. Shifting $A$ left by 1 bit (appending a 0) gives $2A$ for free, so you only need one adder.

### 5.3 2's Complement Adder–Subtractor, Carry & Overflow

CPUs use 2's complement because **one binary adder** handles both addition and subtraction—just drop the final carry $c_n$:

$$A - B = A + \overline{B} + 1 \pmod{2^n}$$

#### How the Adder–Subtractor switches modes

Feed every $B_i$ through an XOR gate controlled by mode bit $M$, and wire $M$ directly into $c_0$:

- **$M = 0$ (Add):** $B_i \oplus 0 = B_i$ and $c_0 = 0 \implies A + B$.
- **$M = 1$ (Subtract):** $B_i \oplus 1 = \bar{B}_i$ and $c_0 = 1 \implies A + \bar{B} + 1 = A - B$.

#### Carry C vs. Overflow V (never mix these up)

$$\text{Carry } C = c_n, \qquad \text{Overflow } V = c_n \oplus c_{n-1}$$

- **Unsigned math** checks Carry $C = c_n$.
- **Signed 2's complement** ignores $C$ and checks **Overflow $V = c_n \oplus c_{n-1}$** (carry out of the sign bit XOR carry into the sign bit).
- **Instant sanity check:** opposite signs can **never** overflow ($V=0$). Two positives giving a negative, or two negatives giving a positive, means **overflow** ($V=1$). For $A-B$, rewrite as $A+(-B)$ first.

### 5.4 Carry-Lookahead Adder (CLA)

An $n$-bit Ripple-Carry Adder is slow because carry has to ripple bit by bit, taking **$2n + 1$ gate delays** (65 delays for 32 bits). A **Carry-Lookahead Adder (CLA)** computes all carries in parallel from $x_i, y_i, c_0$.

$$g_i = x_i y_i\;(\text{generate}), \qquad p_i = x_i + y_i\;(\text{propagate}), \qquad c_{i+1} = g_i + p_i c_i$$

- **Generate ($g_i = x_i y_i$):** both bits are 1, so this column creates a carry on its own.
- **Propagate ($p_i = x_i + y_i$):** at least one bit is 1, so an incoming carry passes straight through. *(Note: $x_i \oplus y_i$ works too.)*

Unrolling $c_{i+1} = g_i + p_i c_i$ removes every intermediate carry:

$$c_1 = g_0 + p_0 c_0, \qquad c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0, \qquad c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0$$

- **Flat CLA delay (no fan-in limit):** **3 gate delays** for all carries (1 for $g/p$ + 2 for AND–OR), and **4 gate delays** for all sums $s_i = x_i \oplus y_i \oplus c_i$.
- **Hierarchical CLA (for wide adders):** flat CLAs hit fan-in limits, so group bits into blocks (e.g. four 8-bit blocks for 32 bits) with block $G_j, P_j$ feeding a second-level CLA → **8 delays for 32 bits** vs. **65** for ripple-carry.

### 5.5 Multiplexers (MUXes) & MUX Shifters

A **Multiplexer (MUX)** is a digital selector switch: $k$ select bits pick which of $2^k$ data inputs goes to the output $f$. For a 2-to-1 MUX ($s=0$ picks $w_0$, $s=1$ picks $w_1$):

$$f = \bar{s}\,w_0 + s\,w_1$$

**Cascading bigger MUXes:** three 2:1 MUXes build a 4:1 MUX; five 4:1 MUXes build a 16:1 MUX.

#### MUX Shifters

Put **one MUX per output bit**. Wire pin 0 to the unshifted bit and pin 1 to the shifted neighbor. Below is the F25 Final Q3 4-bit right shifter (Shift = 0 holds $W$ with $k=0$; Shift = 1 shifts right with $y_3=0$ and $k=w_0$):

```digital
{"kind":"circuit","title":"F25 Q3: 4-bit right shifter (y3,y2,k)","nodes":[{"id":"ZERO","gate":"INPUT","x":70,"y":70,"label":"0"},{"id":"W3","gate":"INPUT","x":70,"y":140,"label":"w3"},{"id":"W2","gate":"INPUT","x":70,"y":210,"label":"w2"},{"id":"W0","gate":"INPUT","x":70,"y":280,"label":"w0"},{"id":"SH","gate":"INPUT","x":70,"y":350,"label":"Shift"},{"id":"M3","gate":"MUX","x":300,"y":100},{"id":"M2","gate":"MUX","x":300,"y":190},{"id":"MK","gate":"MUX","x":300,"y":280},{"id":"Y3","gate":"OUTPUT","x":500,"y":100,"label":"y3"},{"id":"Y2","gate":"OUTPUT","x":500,"y":190,"label":"y2"},{"id":"K","gate":"OUTPUT","x":500,"y":280,"label":"k"}],"wires":[{"start":"W3.out","end":"M3.0"},{"start":"ZERO.out","end":"M3.1"},{"start":"SH.out","end":"M3.2","via":[[200,350],[200,120]]},{"start":"W2.out","end":"M2.0"},{"start":"W3.out","end":"M2.1","via":[[170,140],[170,195]]},{"start":"SH.out","end":"M2.2","via":[[210,350],[210,210]]},{"start":"ZERO.out","end":"MK.0","via":[[150,70],[150,270]]},{"start":"W0.out","end":"MK.1"},{"start":"SH.out","end":"MK.2","via":[[220,350],[220,300]]},{"start":"M3.out","end":"Y3.0"},{"start":"M2.out","end":"Y2.0"},{"start":"MK.out","end":"K.0"}]}
```

### 5.6 Shannon's Expansion Theorem (Turning Any Function into a MUX)

**Shannon's Expansion** (Page 3 of Formula Sheet) splits any function around one variable $w_1$ by plugging in $w_1 = 0$ and $w_1 = 1$:

$$f(w_1, w_2, \dots, w_n) = \bar{w}_1\,f(0, w_2, \dots, w_n) + w_1\,f(1, w_2, \dots, w_n) = \bar{w}_1 f_{\bar{w}_1} + w_1 f_{w_1}$$

**Why it matters:** compare that formula with the 2:1 MUX equation $f = \bar{s} w_0 + s w_1$—**they are the exact same equation!**

- **2:1 MUX:** put $w_1$ on select $S$, put $f(0, \dots)$ on pin 0, and put $f(1, \dots)$ on pin 1.
- **4:1 MUX (for 3 variables, zero extra gates):** put 2 variables (like $w_1, w_2$) on the select lines, and plug 00, 01, 10, 11 into $f$. Each pin only gets 0, 1, $w_3$, or $\bar{w}_3$.

**Example: Ch 6 Slides 18–19: 2:1 MUX and 4:1 MUX Synthesis**

Realize $f = \bar{w}_1\bar{w}_3 + w_1 w_2 + w_1 w_3$ using (a) a 2:1 MUX + gates and (b) a 4:1 MUX.

1. (a) Expand on $w_1$: plug $w_1=0 \implies \bar{w}_3$; plug $w_1=1 \implies w_2 + w_3$. Wire $S=w_1$, pin 0 = $\bar{w}_3$ (1 NOT), pin 1 = $w_2+w_3$ (1 OR).

   $$f = \bar{w}_1(\bar{w}_3) + w_1(w_2 + w_3)$$
2. (b) Expand on $(w_1, w_2)$ for a 4:1 MUX: 00→$\bar{w}_3$, 01→$\bar{w}_3$, 10→$w_3$, 11→1 (since $w_1=w_2=1$ makes $w_1 w_2 = 1$).

   $$D_0 = \bar{w}_3,\; D_1 = \bar{w}_3,\; D_2 = w_3,\; D_3 = 1$$

**Answer:** (a) 2:1 MUX with S=w₁, D₀=w̄₃, D₁=w₂+w₃; (b) 4:1 MUX with pins (w̄₃, w̄₃, w₃, 1).

### 5.7 Decoders & Minimal 2-Input LUTs (PS5)

#### Binary Decoder + 1 Gate

An active-high $n$-to-$2^n$ decoder turns binary inputs into one-hot minterm lines $Y_i = m_i$. To build $f = \sum m(\dots)$, just **OR** the matching $Y_i$ outputs.

If the decoder has **active-low** outputs ($\bar{m}_i$), replace the OR gate with a **NAND** gate.

#### Minimal 2-Input LUTs

Each 2-input LUT stores any 2-variable truth table as 4 bits (address order 00, 01, 10, 11). To use the fewest LUTs on a 3-variable function, Shannon-expand until you spot a shared 2-variable subfunction—that often cuts you from 3 LUTs down to **2 LUTs** (see Practice 5.6 below).

### Section 5 Practice

**Problem: Practice 5.1 · F25 Final Q2(b) & PS4 Q3: 12-Bit Signed Encoding [2 marks]** (introductory)

Convert $-95_{10}$ into a **12-bit signed number** in (i) Sign-and-Magnitude, (ii) 1's Complement, and (iii) 2's Complement.

<details><summary>Solution</summary>

1. Write $+95 = 64 + 16 + 8 + 4 + 2 + 1$ in 12 bits.

   $$+95 = 0000\,0101\,1111_2$$
2. (i) Sign-Magnitude (flip only MSB): 100001011111. (ii) 1's Comp (flip all 12 bits): 111110100000. (iii) 2's Comp (add 1 to 1's comp): 111110100001.

**Answer:** SM: 100001011111 · 1C: 111110100000 · 2C: 111110100001

</details>

**Problem: Practice 5.2 · F25 Final Q6: 4-Bit Adder–Subtractor, Carry & Overflow [8 marks]** (intermediate)

In a 4-bit 2's-complement adder–subtractor ($B_i \oplus M$, $c_0 = M$, $C = c_4$, $V = c_4 \oplus c_3$), find the 4-bit **Sum**, **$C$**, and **$V$** for:
- **(a)** $M=0,\; A=0111,\; B=0110$
- **(b)** $M=0,\; A=1000,\; B=1001$
- **(c)** $M=1,\; A=1100,\; B=1000$
- **(d)** $M=1,\; A=0101,\; B=1010$
- **(e)** $M=1,\; A=0000,\; B=0001$

<details><summary>Solution</summary>

| Case | Effective Sum ($A + (B\oplus M) + M$) | $(c_4, c_3)$ | Sum | $C$ | $V$ | Decimal Check |
|---|---|---|---|---|---|---|
| (a) | 0111 + 0110 + 0 = 0 1101 | (0, 1) | **1101** | 0 | **1** | $+7+6=+13 > 7$ (overflow) |
| (b) | 1000 + 1001 + 0 = 1 0001 | (1, 0) | **0001** | 1 | **1** | $-8-7=-15 < -8$ (overflow) |
| (c) | 1100 + 0111 + 1 = 1 0100 | (1, 1) | **0100** | 1 | **0** | $-4-(-8)=+4$ (valid) |
| (d) | 0101 + 0101 + 1 = 0 1011 | (0, 1) | **1011** | 0 | **1** | $+5-(-6)=+11 > 7$ (overflow) |
| (e) | 0000 + 1110 + 1 = 0 1111 | (0, 0) | **1111** | 0 | **0** | $0-1=-1$ (valid) |

**Answer:** (a) 1101 C=0 V=1 · (b) 0001 C=1 V=1 · (c) 0100 C=1 V=0 · (d) 1011 C=0 V=1 · (e) 1111 C=0 V=0

</details>

**Problem: Practice 5.3 · Exam Q9: 4-Bit Carry-Lookahead Adder (CLA) [8 marks]** (intermediate)

A 4-bit CLA adds $X = 1011_2$ and $Y = 0110_2$ with $c_0 = 1$ ($x_0, y_0$ are LSBs).
(a) [2] Compute $g_i = x_i y_i$ and $p_i = x_i + y_i$ for $i = 0,1,2,3$.
(b) [4] Write the expanded CLA equations for $c_1, c_2, c_3, c_4$, evaluate them, and find $s_3 s_2 s_1 s_0$.
(c) [2] Compare the gate delay for $c_4$ and $s_3$ in this 4-bit CLA vs. a 4-bit RCA (no fan-in limit).

<details><summary>Solution</summary>

1. (a) Bit-by-bit ($i=0,1,2,3$): $g = (0, 1, 0, 0)$ and $p = (1, 1, 1, 1)$.

   $$g_0=0,g_1=1,g_2=0,g_3=0;\quad p_0=p_1=p_2=p_3=1$$
2. (b) Evaluate carries: $c_1 = g_0 + p_0 c_0 = 1$, $c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0 = 1$, $c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0 = 1$, $c_4 = g_3 + p_3 g_2 + p_3 p_2 g_1 + p_3 p_2 p_1 g_0 + p_3 p_2 p_1 p_0 c_0 = 1$.
3. (b) Sums $s_i = x_i \oplus y_i \oplus c_i$: $s_0=0, s_1=1, s_2=0, s_3=0$. Check: $11 + 6 + 1 = 18 = (1\,0010)_2$.

   $$c_4 = 1,\quad S = 0010$$
4. (c) 4-bit CLA: 3 gate delays for $c_4$ (1 for $g/p$ + 2 for AND–OR), 4 for $s_3$. 4-bit RCA: $2(4)+1 = 9$ gate delays for $c_4$.

**Answer:** (a) g=(0,1,0,0), p=(1,1,1,1); (b) c₁..c₄ all 1, S=0010; (c) CLA 3/4 delays vs RCA 9 delays.

</details>

**Problem: Practice 5.4 · F25 Final Q4: Shannon's Expansion & MUX Synthesis [10 marks]** (intermediate)

For the 3-input majority function $f(w_1,w_2,w_3) = w_1 w_2 + w_1 w_3 + w_2 w_3$:
(a) [4] Apply Shannon's expansion with respect to **each** variable ($w_1$, $w_2$, and $w_3$ individually).
(b) [4] Build $f$ with a **2-to-1 MUX** and any needed gates.
(c) [2] Build $f$ with a **4-to-1 MUX** using $(w_2, w_3)$ as select lines.

<details><summary>Solution</summary>

**(a)** Plug 0 and 1 in for each variable in turn:
- $f = \bar{w}_1(w_2 w_3) + w_1(w_2 + w_3)$
- $f = \bar{w}_2(w_1 w_3) + w_2(w_1 + w_3)$
- $f = \bar{w}_3(w_1 w_2) + w_3(w_1 + w_2)$

**(b)** Pick $S = w_1$: pin 0 gets $w_2 w_3$ (1 AND), pin 1 gets $w_2 + w_3$ (1 OR):

```digital
{"kind":"circuit","title":"F25 Q4(b): Majority via 2:1 MUX","nodes":[{"id":"w2","gate":"INPUT","x":70,"y":90},{"id":"w3","gate":"INPUT","x":70,"y":180},{"id":"w1","gate":"INPUT","x":70,"y":270},{"id":"AND1","gate":"AND","x":240,"y":95},{"id":"OR1","gate":"OR","x":240,"y":175},{"id":"MUX1","gate":"MUX","x":450,"y":150},{"id":"f","gate":"OUTPUT","x":630,"y":150}],"wires":[{"start":"w2.out","end":"AND1.0"},{"start":"w3.out","end":"AND1.1","via":[[150,180],[150,105]]},{"start":"w2.out","end":"OR1.0","via":[[130,90],[130,165]]},{"start":"w3.out","end":"OR1.1"},{"start":"AND1.out","end":"MUX1.0"},{"start":"OR1.out","end":"MUX1.1"},{"start":"w1.out","end":"MUX1.2","via":[[340,270],[340,170]]},{"start":"MUX1.out","end":"f.0"}]}
```

**(c)** Plug $(w_2, w_3) = 00, 01, 10, 11$ into $f$: pins get **0, $w_1$, $w_1$, 1** (zero extra gates).

**Answer:** (b) 2:1 MUX with S=w₁, D₀=w₂w₃, D₁=w₂+w₃; (c) 4:1 MUX with pins (0, w₁, w₁, 1).

</details>

**Problem: Practice 5.5 · F25 Final Q3 & PS5 Q10: Shifters with MUXes [4 marks]** (introductory)

(a) [3] Specify the 5 two-to-one MUX connections for the 4-bit right shifter (Shift=0 → $Y=W, k=0$; Shift=1 → $y_3=0, y_2=w_3, y_1=w_2, y_0=w_1, k=w_0$).
(b) [1] How do you upgrade it to a **4-bit bidirectional shifter** with Left and Right controls (never both 1)?

<details><summary>Solution</summary>

1. (a) All five 2:1 MUXes share select $S = \text{Shift}$: $y_3=(w_3, 0)$, $y_2=(w_2, w_3)$, $y_1=(w_1, w_2)$, $y_0=(w_0, w_1)$, $k=(0, w_0)$.
2. (b) Use four 4:1 MUXes with select (Left, Right): 00 = $w_i$ (hold), 01 = $w_{i+1}$ (right shift, 0 at $y_3$), 10 = $w_{i-1}$ (left shift, 0 at $y_0$), 11 = don't-care.

**Answer:** (a) Five 2:1 MUXes; (b) Four 4:1 MUXes with select (Left, Right).

</details>

**Problem: Practice 5.6 · Exam Q10: Decoders & Minimal 2-Input LUTs [6 marks]** (advanced)

(a) [2] Implement $f(w_1,w_2,w_3) = \sum m(1,2,4,6,7)$ using an active-high **3-to-8 decoder** + 1 gate. What gate replaces it if outputs are **active-low**?
(b) [4] Realize $h(w_1,w_2,w_3) = \bar{w}_1\bar{w}_2 + \bar{w}_2\bar{w}_3 + w_1 w_2 w_3$ using the **minimal number of 2-input LUTs** and give each LUT's 4-bit truth table (00, 01, 10, 11).

<details><summary>Solution</summary>

1. (a) Active-high: feed $w_1,w_2,w_3$ to the decoder and OR outputs $Y_1, Y_2, Y_4, Y_6, Y_7$. Active-low: replace the OR gate with a 5-input NAND gate.
2. (b) Expand $h$ on $w_2$: $h = \bar{w}_2(\bar{w}_1+\bar{w}_3) + w_2(w_1 w_3) = \bar{w}_2\overline{(w_1 w_3)} + w_2(w_1 w_3)$.

   $$h = \overline{w_2 \oplus (w_1 w_3)}$$
3. (b) LUT 1 (inputs $w_1, w_3$): $p = w_1 w_3 \implies$ 0, 0, 0, 1. LUT 2 (inputs $w_2, p$): $h = \overline{w_2 \oplus p}$ (XNOR) $\implies$ 1, 0, 0, 1. Minimal = 2 LUTs.

**Answer:** (a) OR (active-high) / NAND (active-low); (b) 2 two-input LUTs: 0001 and 1001.

</details>

**Problem: Practice 5.7 · PS4 Q10 & Q12: Popcount & Equality Comparator** (introductory)

(a) Simplest circuit to count how many 1s are in 3-bit $A = a_2 a_1 a_0$.
(b) Simplest circuit to check if two 4-bit numbers $A$ and $B$ are equal.

<details><summary>Solution</summary>

1. (a) Adding $a_2 + a_1 + a_0$ gives a 2-bit count $(N_1 N_0)$—that is literally 1 Full Adder ($c_{\text{out}} = N_1,\; s = N_0$).
2. (b) Two bits match iff $a_i \odot b_i = \overline{a_i \oplus b_i} = 1$. Use 4 XNOR gates feeding one 4-input AND gate.

   $$\text{Equal} = (a_3\odot b_3)(a_2\odot b_2)(a_1\odot b_1)(a_0\odot b_0)$$

**Answer:** (a) 1 Full Adder; (b) 4 XNORs + one 4-input AND.

</details>

## Section 6 · Decoders, Encoders, Code Converters & Comparators (Week 12)

Multiplexers and Shannon's expansion are in 5.5 and 5.6 above. This section covers the rest of Section 6. Every item below is examinable except where marked.

### Decoders, demultiplexers and trees of decoders

- A binary **decoder** has $n$ inputs, $2^n$ outputs and an **enable** $En$. When $En=1$ exactly one output is 1 (**one-hot**): output $y_i$ is 1 when the input number equals $i$. When $En=0$ all outputs are 0. Each output is one minterm: $y_i=En\cdot m_i$.
- Outputs can be **active-high** (asserted = 1) or **active-low** (asserted = 0).

| En | w1 | w0 | y0 | y1 | y2 | y3 |
|---|---|---|---|---|---|---|
| 0 | x | x | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 |

- **3-to-8 from two 2-to-4 decoders:** $w_2$ drives the enable inputs. The top decoder is enabled when $w_2=0$ (outputs $y_0$ to $y_3$); the bottom one when $w_2=1$ (outputs $y_4$ to $y_7$). $w_1w_0$ go to both.
- **4-to-16 from five 2-to-4 decoders:** a top decoder takes $w_3w_2$, and each of its four outputs enables one of four bottom decoders that all take $w_1w_0$.
- **4-to-1 mux from a decoder:** feed $s_1s_0$ to a 2-to-4 decoder (enable = 1), AND each output $y_i$ with data $w_i$, and OR the four products. With tri-state buffers, each $y_i$ enables a buffer that drives $w_i$ onto a shared output.
- **Demultiplexer from a decoder:** an $n$-to-$2^n$ decoder is a 1-to-$2^n$ demux. Use $En$ as the data input and $w_{n-1}\dots w_0$ as the select: the selected output $y_i$ equals $En$, and all others are 0. In practice decoders are used far more often as decoders.
- **Any function with a decoder:** a decoder generates all minterms. Connect an OR gate to the outputs of the minterms of $f$ (active-high decoder). With an **active-low** decoder use a **NAND** instead.
- A decoder with $2^m$ outputs plus OR gates is a **ROM**. The ROM example in the lecture is **not tested on the final**.

**Example: A full adder from a 3-to-8 decoder**

Implement the sum $s$ and carry $c_{out}$ of a full adder with inputs $x,y,c_{in}$ using one 3-to-8 decoder and OR gates.

1. The decoder outputs are the minterms $y_0,\dots,y_7$ with index $=xyc_{in}$ as a binary number.
2. Sum is 1 when an odd number of inputs are 1: minterms 1, 2, 4, 7.

   $$s=y_1+y_2+y_4+y_7$$
3. Carry is 1 when at least two inputs are 1: minterms 3, 5, 6, 7.

   $$c_{out}=y_3+y_5+y_6+y_7$$

**Answer:** One 3-to-8 decoder and two 4-input OR gates (use NAND gates if the decoder is active-low).

*Source: Section 6 lecture, 'Decoders'.*

### Encoders and priority encoders

An **encoder** does the opposite of a decoder: $2^n$ inputs, $n$ output bits. It is used to reduce the number of wires needed to send information, or the number of bits stored. A plain binary encoder assumes that **exactly one** input is 1.

| w3 | w2 | w1 | w0 | y1 | y0 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |

$$y_0=w_1+w_3,\qquad y_1=w_2+w_3$$

A **priority encoder** allows several inputs to be 1 and outputs the index of the **highest-priority** one ($w_3$ highest, $w_0$ lowest). Lower-priority inputs are ignored (x = don't-care). The extra output $z$ is 1 when at least one input is 1; when $z=0$ the outputs $y_1y_0$ are don't-cares.

| w3 | w2 | w1 | w0 | y1 | y0 | z |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | d | d | 0 |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | x | 0 | 1 | 1 |
| 0 | 1 | x | x | 1 | 0 | 1 |
| 1 | x | x | x | 1 | 1 | 1 |

$$y_1=w_3+w_2,\qquad y_0=w_3+\bar w_2w_1,\qquad z=w_3+w_2+w_1+w_0$$

Derivation of $y_0$: it must be 1 for outputs 01 and 11. Output 11 happens whenever $w_3=1$. Output 01 needs $w_1=1$ but only if $w_3=w_2=0$; since $w_3$ is already in the OR, only $\bar w_2$ is needed.

*Source: Section 6 lecture, 'Encoders'. The lecture's VHDL for the priority encoder is not tested.*

### Code converters and the 7-segment display

A decoder and an encoder are both **code converters**: they change information from one binary code to another. The standard example is a **BCD-to-7-segment** converter that turns the 4-bit digit $w_3w_2w_1w_0$ into the seven LED segment signals $a,b,c,d,e,f,g$. A similar converter displays hexadecimal digits. Segment 1 = LED on.

| Digit | w3 w2 w1 w0 | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|---|
| 0 | 0000 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1 | 0001 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 0010 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 0011 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 4 | 0100 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 5 | 0101 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 6 | 0110 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 7 | 0111 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 8 | 1000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | 1001 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

The inputs 1010 to 1111 never occur in BCD, so those outputs can be don't-cares when you minimize each segment function. Each segment ($a$ to $g$) is a separate 4-variable function that you can minimize with a K-map. *Source: Section 6 lecture, 'Code Converters'.*

### Arithmetic comparison circuits

A comparator has outputs $AeqB$, $AgtB$, $AltB$. A truth table is not feasible for large $n$, so use the bit-by-bit method. For $A=a_3a_2a_1a_0$ and $B=b_3b_2b_1b_0$ define the equality of each bit pair with an **XNOR**:

$$i_k=\overline{a_k\oplus b_k}\qquad AeqB=i_3i_2i_1i_0$$

For $A>B$ scan from the **most significant bit**: the first position where the bits differ decides. If $a_k=1,b_k=0$ then $A>B$; if $a_k=0,b_k=1$ then $A<B$.

$$AgtB=a_3\bar b_3+i_3a_2\bar b_2+i_3i_2a_1\bar b_1+i_3i_2i_1a_0\bar b_0$$

$$AltB=\overline{AeqB+AgtB}$$

The $i_k$ signals make sure only the **first** (most significant) differing bit counts. The circuit uses 4 XNOR gates, one 4-input AND for $AeqB$, four AND gates feeding one OR for $AgtB$, and one NOR for $AltB$.

**Example: Compare 1011 and 1001**

Evaluate the comparator for $A=1011$ and $B=1001$.

1. Bit by bit: $a_3b_3=11$, $a_2b_2=00$, $a_1b_1=10$, $a_0b_0=11$.
2. Equality signals: $i_3=1,i_2=1,i_1=0,i_0=1$. So $AeqB=1\cdot1\cdot0\cdot1=0$.

   $$AeqB=0$$
3. $AgtB$: terms $a_3\bar b_3=0$, $i_3a_2\bar b_2=0$, $i_3i_2a_1\bar b_1=1\cdot1\cdot1\cdot1=1$. The first difference is at bit 1 with $a_1=1,b_1=0$.

   $$AgtB=1$$
4. $AltB=\overline{0+1}=0$.

   $$AltB=0$$

**Answer:** $AeqB=0$, $AgtB=1$, $AltB=0$ (indeed $11>9$).

*Source: Section 6 lecture, 'Arithmetic Comparison Circuits' (Chapter 6 textbook, 4-bit comparator figure).*

### What is not tested in Section 6

- **All VHDL** in the chapter: selected and conditional signal assignment, generate statements, process/if/case, the VHDL 16-to-1 mux, priority encoder, comparator, seg7 and decoder code (announced on Nov 26).
- The **ROM** examples (lecture says 'will not be tested on final').
- The SRAM and DRAM cell figures ('bonus material').
- Problem sets 6 and 7 (latches, flip-flops, FSMs).

### Section 6 Practice

**Problem: Mux from a truth table** (intermediate)

Implement $f(w_1,w_2,w_3)=\sum m(0,1,3,6)$ with one 4-to-1 mux whose selects are $w_1,w_2$.

<details><summary>Solution</summary>

1. $w_1w_2=00$: $m_0=1,m_1=1$, so the output is 1.
2. $w_1w_2=01$: $m_2=0,m_3=1$, so the output is $w_3$.
3. $w_1w_2=10$: $m_4=0,m_5=0$, so 0.
4. $w_1w_2=11$: $m_6=1,m_7=0$, so the output is $\bar w_3$.

   $$(1,\;w_3,\;0,\;\bar w_3)$$

**Answer:** Data inputs $(1,\,w_3,\,0,\,\bar w_3)$.

</details>

**Problem: Priority encoder values** (introductory)

A 4-to-2 priority encoder ($w_3$ highest) receives $w_3w_2w_1w_0=0110$. Find $y_1y_0$ and $z$. Then repeat for $0001$ and $0000$.

<details><summary>Solution</summary>

1. $0110$: highest asserted input is $w_2$, so $y_1y_0=10$, $z=1$. ($y_1=w_3+w_2=1$, $y_0=w_3+\bar w_2w_1=0+0\cdot1=0$.)
2. $0001$: only $w_0$, so $y_1y_0=00$, $z=1$.
3. $0000$: $z=0$ and $y_1y_0$ are don't-cares.

**Answer:** $0110\to(y_1y_0,z)=(10,1)$; $0001\to(00,1)$; $0000\to(dd,0)$.

</details>

**Problem: Decoder tree** (intermediate)

You have only 2-to-4 decoders with enable. Which decoder and which output produce $y_{11}$ of a 4-to-16 decoder? How many decoders are needed in total?

<details><summary>Solution</summary>

1. $11=1011_2$, so $w_3w_2w_1w_0=1011$.
2. The top decoder takes $w_3w_2=10$, so its output $y_2$ is asserted. That enables bottom decoder number 2 (outputs $y_8$ to $y_{11}$).
3. That decoder takes $w_1w_0=11$, so its output $y_3$ gives overall $y_{4\cdot2+3}=y_{11}$.
4. Total: $1+4=5$ decoders.

**Answer:** Output 3 of the third bottom decoder (the one enabled by the top decoder's $y_2$); five decoders in total.

</details>

**Problem: Build a 2-bit equality comparator** (introductory)

Write $AeqB$ for 2-bit numbers $A=a_1a_0$, $B=b_1b_0$ using XNOR gates, then say how many gates are needed.

<details><summary>Solution</summary>

1. Bit equality: $i_1=\overline{a_1\oplus b_1}$, $i_0=\overline{a_0\oplus b_0}$.
2. All bits must match.

   $$AeqB=i_1i_0$$

**Answer:** Two XNOR gates and one 2-input AND gate.

</details>

### Exam-day checklist

- Know the **gate truth tables** (2 and 3 inputs) from memory.
- K-maps use the **sheet layout**: $x_1x_2$ across, $x_3x_4$ down, Gray order 00, 01, 11, 10.
- POS from a K-map: circle 0s; 0 stays plain, 1 gets a bar.
- 2's complement: negate by flipping and adding 1; ignore the carry out of the sign bit; $V=c_{n-1}\oplus c_n$.
- Adder-subtractor: $M=1$ inverts $B$ and sets $c_0=1$; report **Sum, C and V** separately.
- Mux synthesis: choose selects, read the data pins off the truth table (0, 1, $x$, $\bar x$); Shannon: $f=\bar w f_{\bar w}+wf_w$.
- Decoder: $y_i=En\cdot m_i$; function = OR of minterm outputs (NAND if active-low).
- Priority encoder: $y_1=w_3+w_2$, $y_0=w_3+\bar w_2w_1$, $z=$ OR of all inputs.
- Comparator: $i_k=\overline{a_k\oplus b_k}$, $AeqB=\prod i_k$, $AgtB$ uses the first differing bit from the MSB.
- CMOS: PMOS network is the dual of the NMOS network; transistor count = 2 x number of inputs for a simple gate; a conducting NMOS has $V_G=V_{DD}$, a conducting PMOS has $V_G=0$.
