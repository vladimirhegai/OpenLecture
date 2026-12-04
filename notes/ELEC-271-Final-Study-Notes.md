# Final Exam Study Notes (Sections 1–6)

> **Final Exam Scope (Weeks 1–12 · Problem Sets 1–5 · NO VHDL):**
> - **Included:** Sections 1–5 complete chapters, Section 6 Lecture 1 (Multiplexers & Shannon's Expansion), and **Problem Sets 1–5**.
> - **Excluded:** **VHDL** is not tested, and **Problem Sets 6–7** (latches, flip-flops, registers, counters, FSMs) are excluded.
> - **Week 12 note:** Section 6 Lecture 1 (Multiplexers) plus PS5 decoders, 2-input LUTs, and shifters are covered in Section 5; Week 12 slides (encoders, code converters, comparators) have not been posted yet.

| Section | What You Must Master | Problem Sets & Past Exams |
|---|---|---|
| 1 · Binary Numbers | Place values, dec ↔ bin ↔ hex ↔ oct, fractions, truncation error | PS1, Tutorial W2, F25 Midterm Q2, F25 Final Q2 |
| 2 · Logic Circuits & Boolean Algebra | Truth tables, minterms/maxterms, canonical SOP/POS, Boolean laws, DeMorgan, Venn, timing, NAND/NOR | PS2 Q1–Q2, Ch 2 Practice, F25 Midterm Q1 & Q3 |
| 3 · Implementation Technology | Voltage levels, noise margins, NMOS/PMOS switches, CMOS PDN/PUN duality, transistor counts, PLA/PAL/CPLD/FPGA/LUT, delay, fan-in/out, tri-state, XOR | PS2 Q3–Q5, Ch 3 Slides 54–56, F25 Final Q5 |
| 4 · Optimized Logic Implementation | Formula-sheet K-maps, SOP/POS, PIs/EPIs, don't-cares, circuit cost, multi-output sharing, factoring, functional decomposition, multilevel NAND/NOR | PS3 Q1–Q11, Ch 4 Ex 8.7 & 8.9, F25 Final Q1 |
| 5 · Arithmetic & Combinational Blocks | Sign-mag/1C/2C, HA/FA, adder–subtractor, carry vs overflow, RCA vs CLA & hierarchical CLA, MUXes, Shannon expansion, shifters, decoders, 2-LUTs | PS4 Q1–Q8/10–12, PS5 Q1–Q6/10, F25 Final Q3, Q4, Q6 |

# Section 1 · Binary Numbers & Positional Representation

Normal (decimal) numbers use ten digits, 0 to 9, and each place is worth **10 times** the place to its right. Binary works the exact same way using only two digits, **0** and **1** (each called a **bit**), where each place is worth **2 times** the place to its right.

| Place | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ | $2^{-1}$ | $2^{-2}$ | $2^{-3}$ | $2^{-4}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worth | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | 0.5 | 0.25 | 0.125 | 0.0625 |

- **MSB (Most Significant Bit):** the leftmost bit (worth the most).
- **LSB (Least Significant Bit):** the rightmost bit (worth the least).
- **Nibble:** 4 bits (equals 1 hex digit). **Byte:** 8 bits (equals 2 hex digits).
- **Subscript tells you the base:** $(1011)_2$ is base 2 (eleven); $(1011)_{10}$ is base 10 (one thousand eleven).

## 1.1 Any Base → Decimal (Positional Expansion)

The formula sheet writes the general rule for base $k$ as one sum. Position $0$ sits immediately to the left of the point; positions to the right have negative indices $-1, -2, \dots$

$$
\text{Value} = \sum_{i=-m}^{n-1} b_i \, k^i
$$

- $k$ = the base ($2$ for binary, $8$ for octal, $16$ for hexadecimal).
- $n$ = number of digits before the point; $m$ = number of digits after the point.
- $b_i$ = digit in slot $i$. For binary, simply add up the place worths that have a `1` under them.

**Example: Lecture 1 & PS4 Q1: Binary, Octal, and Hex → Decimal**

Convert (a) $(1010.01)_2$, (b) $(0111011110)_2$, (c) $(3751)_8$, and (d) $(\mathrm{A25F})_{16}$ to decimal.

1. (a) Add the weights under the 1-bits: $2^3$, $2^1$, and $2^{-2}$.

   $$8 + 2 + 0.25 = 10.25$$
2. (b) Active bit positions are $8, 7, 6, 4, 3, 2, 1$.

   $$256 + 128 + 64 + 16 + 8 + 4 + 2 = 478$$
3. (c) Expand in powers of $8$ ($8^3=512, 8^2=64, 8^1=8, 8^0=1$).

   $$3(512) + 7(64) + 5(8) + 1(1) = 1536 + 448 + 40 + 1 = 2025$$
4. (d) Replace $\mathrm{A}=10$ and $\mathrm{F}=15$, then expand in powers of $16$ ($16^3=4096, 16^2=256$).

   $$10(4096) + 2(256) + 5(16) + 15(1) = 40960 + 512 + 80 + 15 = 41567$$

**Answer:** (a) 10.25, (b) 478, (c) 2025, (d) 41567

**Problem: Tutorial Week 2 Q1.6: Quick Binary → Decimal Drill** (introductory)

Convert to decimal: (a) $(11100)_2$, (b) $(111111)_2$, (c) $(101010101010)_2$, (d) $(110.101)_2$.

<details><summary>Solution</summary>

1. (a) 1s sit in the 16, 8, and 4 places.

   $$16 + 8 + 4 = 28$$
2. (b) Six 1s in a row is one less than $2^6 = 64$.

   $$64 - 1 = 63$$
3. (c) 1s sit in odd places $11, 9, 7, 5, 3, 1$.

   $$2048 + 512 + 128 + 32 + 8 + 2 = 2730$$
4. (d) Add integer places $4+2$ and fraction places $0.5 + 0.125$.

   $$4 + 2 + 0.5 + 0.125 = 6.625$$

**Answer:** 28, 63, 2730, 6.625

</details>

## 1.2 Decimal → Binary (Whole Part vs. Fraction Part)

Split the number at the decimal point. The whole part and the fraction part use **opposite** methods—don't mix them up!

- **Whole part (divide by 2):** repeatedly divide the integer by 2 and record the remainder (`0` or `1`) until the quotient is `0`. Read remainders **bottom to top**. *(Why: the first remainder tells you whether the number is odd—the $2^0$ bit.)*
- **Fraction part (multiply by 2):** repeatedly multiply only the fractional part by 2. Record the digit in front of the point (`0` or `1`) as your next bit, drop that integer digit, and keep multiplying until you hit `.0` or reach the requested precision. Read bits **top to bottom**. *(Why: multiplying by 2 slides the binary point one slot right, popping the next bit out front.)*

**Example: F25 Midterm Q2(a): Convert 14.3125 to Binary**

Convert $(14.3125)_{10}$ to binary and double-check by converting back.

1. Whole part `14`: divide by 2 repeatedly → $14\div 2=7\text{ R }0$, $7\div 2=3\text{ R }1$, $3\div 2=1\text{ R }1$, $1\div 2=0\text{ R }1$. Read bottom-up.

   $$14_{10} = (1110)_2$$
2. Fraction part `0.3125`: $0.3125\times 2=0.625$ (bit `0`), $0.625\times 2=1.25$ (bit `1`), $0.25\times 2=0.5$ (bit `0`), $0.5\times 2=1.0$ (bit `1`). Read top-down.

   $$0.3125_{10} = (.0101)_2$$
3. Combine and check: $8+4+2 + 0.25 + 0.0625 = 14.3125$.

   $$(14.3125)_{10} = (1110.0101)_2$$

**Answer:** (1110.0101)₂

## 1.3 Repeating Fractions & Limited-Precision Truncation Error

Some simple decimal fractions (like $0.1$ or $2/3$) repeat forever in binary. When a question asks for **$m$ fractional places**, stop after $m$ multiplications by 2, convert the truncated binary number back to decimal, and subtract to find how close it is.

**Example: F25 Midterm Q2(b): 2/3 to Four Fractional Places**

Find the binary equivalent of $2/3$ to 4 fractional places, convert that binary back to decimal, and find the absolute error.

1. Multiply $2/3$ by 2 four times: $\frac{4}{3}=1+\frac{1}{3}$ (bit `1`), $\frac{2}{3}=0+\frac{2}{3}$ (bit `0`), $\frac{4}{3}=1+\frac{1}{3}$ (bit `1`), $\frac{2}{3}=0+\frac{2}{3}$ (bit `0`).

   $$(2/3)_{10} \approx (0.1010)_2$$
2. Convert $(0.1010)_2$ back to decimal.

   $$0.1010_2 = 2^{-1} + 2^{-3} = \frac{1}{2} + \frac{1}{8} = \frac{5}{8} = 0.625$$
3. Subtract from $2/3$ to find the truncation error.

   $$\left|\frac{2}{3} - \frac{5}{8}\right| = \frac{16 - 15}{24} = \frac{1}{24} \approx 0.04167$$

**Answer:** 0.1010₂ = 0.625₁₀; truncation error = 1/24 ≈ 0.04167.

## 1.4 Binary ↔ Hexadecimal ↔ Octal (Grouping Shortcut)

Long binary strings are hard to read without making mistakes, so engineers write them in **octal** (3 bits per digit) or **hexadecimal** (4 bits per digit). You don't need to convert through decimal—just group bits outward from the binary point!

| Dec | Bin | Hex | Dec | Bin | Hex |
|---|---|---|---|---|---|
| 0 | `0000` | 0 | 8 | `1000` | 8 |
| 1 | `0001` | 1 | 9 | `1001` | 9 |
| 2 | `0010` | 2 | 10 | `1010` | A |
| 3 | `0011` | 3 | 11 | `1011` | B |
| 4 | `0100` | 4 | 12 | `1100` | C |
| 5 | `0101` | 5 | 13 | `1101` | D |
| 6 | `0110` | 6 | 14 | `1110` | E |
| 7 | `0111` | 7 | 15 | `1111` | F |

- **Binary → Hex:** group in **4s** starting at the binary point. Pad the far left (and far right after a point) with `0`s if needed. Example: `11001`₂ → `0001 1001` → `19`₁₆.
- **Hex → Binary:** replace each hex digit with its exact **4-bit** nibble. Example: `A6E`₁₆ → `1010 0110 1110`₂.
- **Binary ↔ Octal:** same rule with **3-bit** groups. Example: `10110`₂ → `010 110` → `26`₈.

**Example: F25 Final Q2: Decimal–Binary–Hex Table (8-Bit Width)**

Fill the missing cells using 8-bit binary: Row 1 has binary `01010111`; Row 2 has decimal `37`; Row 3 has hex `2F`.

1. Row 1 (`01010111`₂): split into nibbles `0101` (`5`) and `0111` (`7`). Value = $5(16)+7 = 87$.

   $$87_{10} = 01010111_2 = 57_{16}$$
2. Row 2 (`37`₁₀): $37 = 32 + 4 + 1 = 00100101_2$; nibbles `0010` (`2`) and `0101` (`5`).

   $$37_{10} = 00100101_2 = 25_{16}$$
3. Row 3 (`2F`₁₆): `2` = `0010`, `F` = `1111` → `00101111`₂; value = $2(16)+15 = 47$.

   $$47_{10} = 00101111_2 = 2\mathrm{F}_{16}$$

**Answer:** Row 1: 87 / 01010111 / 57; Row 2: 37 / 00100101 / 25; Row 3: 47 / 00101111 / 2F

**Problem: Tutorial W2 Q1.1 & PS1 Style: Fractions + Hex Together** (introductory)

Convert $(260)_{10}$ and $(25.6875)_{10}$ into both binary and hexadecimal.

<details><summary>Solution</summary>

1. 260 = $256 + 4 = 2^8 + 2^2 = (100000100)_2$. Group in 4s from the right: `0001 0000 0100`.

   $$260_{10} = 100000100_2 = 104_{16}$$
2. 25 = $16+8+1 = 11001_2$. Multiply fraction `0.6875` by 2: `1.375` (`1`), `0.75` (`0`), `1.5` (`1`), `1.0` (`1`) → `.1011`₂.

   $$25.6875_{10} = 11001.1011_2$$
3. Group outward from the binary point in 4s: `0001 1001 . 1011`.

   $$11001.1011_2 = 19.\mathrm{B}_{16}$$

**Answer:** 260 = 100000100₂ = 104₁₆; 25.6875 = 11001.1011₂ = 19.B₁₆

</details>

# Section 2 · Logic Circuits & Boolean Algebra

Logic variables only ever take two values: **0** and **1**. Every combinational logic circuit is built from three basic operations—**NOT** ($\bar{x}$), **AND** ($x\cdot y$ or $xy$), and **OR** ($x+y$)—plus their inverted twins **NAND** and **NOR**.

## 2.1 Basic Gates, Operator Precedence & Reading Circuits

When reading an unparenthesized expression, evaluate **NOT first**, then **AND**, then **OR** (just like exponents, multiplication, and addition in regular algebra). A small circle (**bubble**) on a gate output means invert.

| $A$ | $B$ | $AB$ (AND) | $A+B$ (OR) | $\overline{AB}$ (NAND) | $\overline{A+B}$ (NOR) | $A\oplus B$ (XOR) |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

**Tracing a circuit:** What function $F(A,B,C)$ does the gate network below compute, and what is $F$ when $A=0, B=1, C=0$?

```digital
{"kind":"circuit","title":"Section 2: Gate network F=(A+B)C","nodes":[{"id":"A","gate":"INPUT","x":70,"y":90},{"id":"B","gate":"INPUT","x":70,"y":170},{"id":"C","gate":"INPUT","x":250,"y":250},{"id":"G","gate":"OR","x":250,"y":130},{"id":"H","gate":"AND","x":440,"y":190},{"id":"F","gate":"OUTPUT","x":620,"y":190}],"wires":[{"start":"A.out","end":"G.0"},{"start":"B.out","end":"G.1"},{"start":"G.out","end":"H.0"},{"start":"C.out","end":"H.1"},{"start":"H.out","end":"F.0"}]}
```

Label internal wires left-to-right: the OR gate produces $G = A+B$, and the AND gate outputs $F = G\cdot C = (A+B)C$. At $(0,1,0)$, $G=1$ and $F = 1\cdot 0 = 0$.

## 2.2 Truth Tables, Minterms, Maxterms & Canonical Forms

A truth table lists all $2^n$ input combinations in standard binary order ($000$ up to $111$, with $x_1$ as MSB). From that table you can always write down two exact, standardized algebraic forms:

| Row | $x_1\;x_2\;x_3$ | Minterm $m_i$ (equals 1 only on row $i$) | Maxterm $M_i$ (equals 0 only on row $i$) |
|---|---|---|---|
| 0 | `0 0 0` | $m_0 = \bar{x}_1\bar{x}_2\bar{x}_3$ | $M_0 = x_1 + x_2 + x_3$ |
| 1 | `0 0 1` | $m_1 = \bar{x}_1\bar{x}_2 x_3$ | $M_1 = x_1 + x_2 + \bar{x}_3$ |
| 2 | `0 1 0` | $m_2 = \bar{x}_1 x_2\bar{x}_3$ | $M_2 = x_1 + \bar{x}_2 + x_3$ |
| 3 | `0 1 1` | $m_3 = \bar{x}_1 x_2 x_3$ | $M_3 = x_1 + \bar{x}_2 + \bar{x}_3$ |
| 4 | `1 0 0` | $m_4 = x_1\bar{x}_2\bar{x}_3$ | $M_4 = \bar{x}_1 + x_2 + x_3$ |
| 5 | `1 0 1` | $m_5 = x_1\bar{x}_2 x_3$ | $M_5 = \bar{x}_1 + x_2 + \bar{x}_3$ |
| 6 | `1 1 0` | $m_6 = x_1 x_2\bar{x}_3$ | $M_6 = \bar{x}_1 + \bar{x}_2 + x_3$ |
| 7 | `1 1 1` | $m_7 = x_1 x_2 x_3$ | $M_7 = \bar{x}_1 + \bar{x}_2 + \bar{x}_3$ |

- **Minterm rule (`0` → bar, `1` → plain):** OR together the minterms for every row where $f = 1$ to get the **Canonical SOP**: $f = \sum m(\text{1-rows})$.
- **Maxterm rule (`0` → plain, `1` → bar):** AND together the maxterms for every row where $f = 0$ to get the **Canonical POS**: $f = \prod M(\text{0-rows})$.
- **Complement shortcut:** because $\overline{m_i} = M_i$, taking $\bar{f}$ simply flips the active set! If $f = \sum m(S) = \prod M(\text{rest})$, then $\bar{f} = \sum m(\text{rest}) = \prod M(S)$.

**Example: Section 2 Lecture: Three-Way Light Controller (Description → Canonical SOP & POS)**

A hall light $f$ controlled by three switches $(x_1, x_2, x_3)$ should be ON whenever an **odd** number of switches are closed (`1`). Write the canonical SOP and canonical POS.

1. Find the 3-bit patterns with 1 or 3 ones: `001` (1), `010` (2), `100` (4), `111` (7).

   $$f = \sum m(1,2,4,7)$$
2. Expand each minterm (`0` gets a bar).

   $$f_{\text{SOP}} = \bar{x}_1\bar{x}_2 x_3 + \bar{x}_1 x_2\bar{x}_3 + x_1\bar{x}_2\bar{x}_3 + x_1 x_2 x_3$$
3. The remaining rows `{0, 3, 5, 6}` are the 0-rows → write their maxterms (`1` gets a bar).

   $$f_{\text{POS}} = (x_1+x_2+x_3)(x_1+\bar{x}_2+\bar{x}_3)(\bar{x}_1+x_2+\bar{x}_3)(\bar{x}_1+\bar{x}_2+x_3)$$

**Answer:** f = Σm(1,2,4,7) = ΠM(0,3,5,6) = x₁ ⊕ x₂ ⊕ x₃.

## 2.3 Boolean Algebra Laws & Algebraic Proofs

The full table of Boolean axioms and theorems is printed on Page 1 of your Final Formula Sheet. Unlike ordinary algebra, **there is no subtraction or division** (`x + x = x`, never `2x`). Here are the theorems you will actually use to simplify and prove expressions:

| Number & Name | AND/SOP Form (a) | OR/POS Form (b) | What It Does |
|---|---|---|---|
| 1–8 Basics | $x\cdot 0=0,\; x\cdot 1=x,\; x\cdot x=x,\; x\bar{x}=0$ | $x+1=1,\; x+0=x,\; x+x=x,\; x+\bar{x}=1$ | Collapse constants & duplicates |
| 9 Involution | $\overline{\bar{x}} = x$ | — | Double bar cancels |
| 12 Distributive | $x(y+z)=xy+xz$ | $x+yz=(x+y)(x+z)$ | Multiply out OR factor; **12b** expands `+` over `·`! |
| 13 Absorption | $x+xy=x$ | $x(x+y)=x$ | Delete a bigger term that repeats $x$ |
| 14 Combining | $xy+x\bar{y}=x$ | $(x+y)(x+\bar{y})=x$ | Merge two terms differing in 1 variable |
| 15 DeMorgan | $\overline{x\cdot y}=\bar{x}+\bar{y}$ | $\overline{x+y}=\bar{x}\cdot\bar{y}$ | Push a bar inside and swap `·` ↔ `+` |
| 16 Simplification | $x+\bar{x}y=x+y$ | $x(\bar{x}+y)=xy$ | Drop an unneeded $\bar{x}$ next to $x$ |
| 17 Consensus | $xy+yz+\bar{x}z=xy+\bar{x}z$ | $(x+y)(y+z)(\bar{x}+z)=(x+y)(\bar{x}+z)$ | Drop the term whose variables sit opposite $x$ and $\bar{x}$ |

```steps
title "Prove Rule 16a: x + NOT(x)y = x + y"
$$ x + \bar{x}y $$
Start with the left-hand side.
$$ \hl{(x + \bar{x})(x + y)} $$
Apply Distributive Rule 12b: $A + BC = (A+B)(A+C)$.
$$ \hl{1} \cdot (x + y) $$
Apply Complement Rule 8b: $x + \bar{x} = 1$.
$$ \hl{x + y} $$
Identity Rule 6a gives the right-hand side.
```

**Example: Ch 2 Practice 2.1 & 2.3: Algebraic Proofs Using Distributive & Consensus**

(a) Prove $x + yz = (x+y)(x+z)$ starting from the RHS. (b) Prove $xy + yz + \bar{x}z = xy + \bar{x}z$ without citing Consensus directly.

1. (a) Multiply out the RHS using 12a, then use $xx=x$ (7a).

   $$(x+y)(x+z) = xx + xz + xy + yz = x + xz + xy + yz$$
2. (a) Factor $x$ out of the first three terms (or absorb $x+xz=x$ then $x+xy=x$ via 13a).

   $$x(1 + z + y) + yz = x\cdot 1 + yz = x + yz$$
3. (b) Multiply the consensus term $yz$ by $1 = (x+\bar{x})$ so $x$ appears.

   $$xy + \bar{x}z + yz(x+\bar{x}) = xy + \bar{x}z + xyz + \bar{x}yz$$
4. (b) Group $xy + xyz$ and $\bar{x}z + \bar{x}yz$, then apply Absorption (13a).

   $$xy(1+z) + \bar{x}z(1+y) = xy + \bar{x}z$$

**Answer:** Both identities hold for all inputs.

## 2.4 Complementing Expressions & DeMorgan's Law

To find $\bar{f}$ of any Boolean expression cleanly without dropping parentheses: **swap every AND (`·`) with OR (`+`), replace every `0`/`1` with `1`/`0`, and invert every single literal** ($x \leftrightarrow \bar{x}$)—while keeping all parentheses intact!

**Example: Complementing a Multi-Term Expression Carefully**

Find the complement $\bar{f}$ of $f = x_1(\bar{x}_2 + x_3) + \bar{x}_1 x_2$.

1. Wrap the outer terms in parentheses, swap `+` ↔ `·`, and flip every literal.

   $$\bar{f} = \overline{x_1(\bar{x}_2 + x_3) + \bar{x}_1 x_2} = \left(\bar{x}_1 + x_2 \bar{x}_3\right)\cdot\left(x_1 + \bar{x}_2\right)$$
2. Check by distributing if POS or SOP is requested: $x_2\bar{x}_3\bar{x}_2 = 0$, leaving $\bar{x}_1 x_1 + \bar{x}_1\bar{x}_2 + x_1 x_2\bar{x}_3$.

   $$\bar{f} = \bar{x}_1\bar{x}_2 + x_1 x_2\bar{x}_3$$

**Answer:** f̄ = (x̄₁ + x₂x̄₃)(x₁ + x̄₂) = x̄₁x̄₂ + x₁x₂x̄₃.

## 2.5 Venn Diagrams (Visual Proofs)

A **Venn diagram** draws the whole universe of minterms as a rectangle and each variable as a circle. Two expressions are equal if and only if they shade the **exact same regions**.

**F25 Midterm Q3:** How does a Venn diagram prove DeMorgan's law $\overline{x\cdot y} = \bar{x} + \bar{y}$? Left: $x\cdot y$ is the lens where circles $x$ and $y$ overlap, so $\overline{x\cdot y}$ shades everything *outside* that lens (regions $0, 1, 2$). Right: $\bar{x}$ (outside $x$: regions $0, 1$) union $\bar{y}$ (outside $y$: regions $0, 2$) shades the exact same three regions!

```digital
{"kind":"venn","title":"DeMorgan 15a: NOT(x*y) = NOT x + NOT y","variables":["x","y"],"shaded":[0,1,2]}
```

## 2.6 Timing Diagrams (Forward & Backward)

A **timing diagram** is just a truth table drawn sideways across time. Read **vertically** at each interval to pair input values with the output $f$. *(Warning: if an input combination never appears in the waveform, that row of the truth table is unknown from the waveform alone!)*

**Lecture Pattern:** Recover $f(A, B)$ from the waveform below (time intervals left to right).

```digital
{"kind":"timing","title":"Ideal waveform: read rows vertically","unit":"equal intervals; zero gate delay","signals":[{"name":"A","wave":"0011"},{"name":"B","wave":"0101"},{"name":"f","wave":"1101"}]}
```

Reading vertically: $(A,B) = 00\to 1$, $01\to 1$, $10\to 0$, $11\to 1$. That gives $f = \bar{A}\bar{B} + \bar{A}B + AB = \bar{A} + AB = \bar{A} + B$.

## 2.7 Two-Level NAND–NAND and NOR–NOR Conversion

Because CMOS naturally builds inverting gates (NAND and NOR are smaller and faster than AND and OR), we often convert a two-level circuit to **all-NAND** or **all-NOR**:

- **SOP (AND–OR) → NAND–NAND:** replace every AND gate and the final OR gate with **NAND** gates. Why it works: pushing output bubbles onto the final OR's inputs turns that OR into $\overline{\bar{P}_1 \cdot \bar{P}_2 \cdots} = P_1 + P_2 + \dots$ (DeMorgan!).
- **Single-literal trap:** if a literal (like $x_2$) goes straight into the final OR without an AND gate, you **must invert it** ($\bar{x}_2$, using `NAND(x2, x2)`) before feeding the final NAND! Otherwise you'll get $\bar{x}_2$ instead of $x_2$.
- **POS (OR–AND) → NOR–NOR:** replace every OR gate and the final AND gate with **NOR** gates (and invert any ungrouped single literal feeding the final NOR).

**Problem: F25 Midterm Q1: Canonical SOP → Minimum SOP → NAND-Only Circuit** (intermediate)

Given $f(x_1, x_2, x_3) = \sum m(2,3,4,6,7)$: (a) write the canonical SOP, (b) simplify to minimum SOP, and (c) implement using **NAND gates only** (true inputs only).

<details><summary>Solution</summary>

1. (a) Write minterms for rows `010, 011, 100, 110, 111`.

   $$f = \bar{x}_1 x_2\bar{x}_3 + \bar{x}_1 x_2 x_3 + x_1\bar{x}_2\bar{x}_3 + x_1 x_2\bar{x}_3 + x_1 x_2 x_3$$
2. (b) Combine $m_2+m_3=\bar{x}_1 x_2$ and $m_6+m_7=x_1 x_2$, which combine to $x_2$. Then use Rule 16a: $x_2 + x_1\bar{x}_2\bar{x}_3 = x_2 + x_1\bar{x}_3$.

   $$f = x_2 + x_1\bar{x}_3$$
3. (c) Invert $x_3$ with `NAND(x3,x3)`, compute `NAND(x1, NOT x3)`, invert single literal $x_2$ with `NAND(x2,x2)`, and feed both into the final `NAND`.

   $$f = \overline{\overline{x_2} \cdot \overline{x_1\bar{x}_3}}$$

**Answer:** f = x₂ + x₁x̄₃; 4 two-input NAND gates.

</details>

```digital
{"kind":"circuit","title":"Midterm Q1: f = x2 + x1*NOT(x3) NAND","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x3","gate":"INPUT","x":70,"y":160},{"id":"x2","gate":"INPUT","x":70,"y":250},{"id":"Nx3","gate":"NAND","x":220,"y":160,"inputs":2},{"id":"Nx2","gate":"NAND","x":220,"y":250,"inputs":2},{"id":"P","gate":"NAND","x":390,"y":120},{"id":"Out","gate":"NAND","x":560,"y":185},{"id":"f","gate":"OUTPUT","x":720,"y":185}],"wires":[{"start":"x3.out","end":"Nx3.0"},{"start":"x3.out","end":"Nx3.1"},{"start":"x2.out","end":"Nx2.0"},{"start":"x2.out","end":"Nx2.1"},{"start":"x1.out","end":"P.0"},{"start":"Nx3.out","end":"P.1"},{"start":"P.out","end":"Out.0"},{"start":"Nx2.out","end":"Out.1"},{"start":"Out.out","end":"f.0"}]}
```

# Section 3 · Implementation Technology

Now we drop one level below abstract `0`s and `1`s to see how real chips build gates out of **voltages, transistors, PLDs, and FPGAs**, and what limits their speed.

## 3.1 Logic Voltage Levels & Noise Margins

In **positive logic**, low voltage means `0` and high voltage means `1`. Because real wires pick up electrical noise, a driving gate promises tighter output voltages than the receiving gate demands:

- $V_{OH}$ = lowest voltage a driving gate guarantees when outputting `1`.
- $V_{OL}$ = highest voltage a driving gate allows when outputting `0`.
- $V_{IH}$ = lowest input voltage a receiving gate safely reads as `1`.
- $V_{IL}$ = highest input voltage a receiving gate safely reads as `0`.
- **Undefined zone ($V_{IL} < V < V_{IH}$):** never a valid logic value—voltages here can be misread.

$$
NM_H = V_{OH} - V_{IH}, \qquad NM_L = V_{IL} - V_{OL}
$$

**Why it matters:** $NM_H$ and $NM_L$ tell you how many volts of noise can hit a wire before a `1` or `0` gets corrupted. Always satisfy $V_{OL} < V_{IL} < V_{IH} < V_{OH}$.

**Example: Noise Margin Check**

A logic family has $V_{DD}=5.0\,\text{V}$, $V_{OH}=4.6\,\text{V}$, $V_{IH}=3.5\,\text{V}$, $V_{IL}=1.5\,\text{V}$, and $V_{OL}=0.3\,\text{V}$. Find both noise margins.

1. Subtract the minimum input-high threshold from the guaranteed output-high voltage.

   $$NM_H = 4.6 - 3.5 = 1.1\,\mathrm{V}$$
2. Subtract the maximum output-low voltage from the input-low threshold.

   $$NM_L = 1.5 - 0.3 = 1.2\,\mathrm{V}$$

**Answer:** NM_H = 1.1 V, NM_L = 1.2 V (noise up to 1.1 V on a HIGH line or 1.2 V on a LOW line is tolerated).

## 3.2 Transistor Switches & Resistor-Load NMOS Gates

Digital circuits treat MOSFETs as ideal switches controlled by the gate voltage $V_G$ (shown on Page 2 of your Final Formula Sheet):

| Transistor | Symbol Clue | When $V_G = V_{DD}$ (`1`) | When $V_G = 0\,\text{V}$ (`0`) | Job in CMOS |
|---|---|---|---|---|
| **NMOS** | No bubble on gate | **ON** (closed switch) | **OFF** (open switch) | Pulls output down to `Gnd` (**PDN**) |
| **PMOS** | Bubble on gate | **OFF** (open switch) | **ON** (closed switch) | Pulls output up to $V_{DD}$ (**PUN**) |

**Resistor-load NMOS logic (earlier technology):** puts NMOS switches between $f$ and `Gnd`, with one pull-up resistor to $V_{DD}$. When the NMOS path is **open**, the resistor pulls $f$ to `1`. When the NMOS path **conducts**, $f$ drops to `0`—but current flows continuously through the resistor, wasting static power!

```schematic
terminal 0,6 "VDD" above
R1 0,6 -> 0,4 "pull-up"
S1 0,4 -> 0,2 "A"
S2 0,2 -> 0,0 "B"
wire 0,4 -> 2,4
terminal 2,4 "f" right
ground 0,0
```

*Resistor-load NMOS NAND: switches A and B are in series, so f pulls down to 0 only when A = B = 1, giving $f = \overline{AB}$.*

## 3.3 Complementary CMOS (PDN / PUN Duality & Transistor Counts)

**CMOS (Complementary MOS)** replaces the power-wasting pull-up resistor with a **PMOS Pull-Up Network (PUN)** above $f$, paired with an **NMOS Pull-Down Network (PDN)** below $f$. For every valid input row, **exactly one** of the two networks conducts: either the PUN connects $f$ to $V_{DD}$ (`1`) or the PDN connects $f$ to `Gnd` (`0`), with zero steady-state current!

> **The Golden CMOS Design Recipe:**
> 1. **Complement $f$ to get $\bar{f}$** (because the NMOS PDN conducts when $f=0$, i.e., when $\bar{f}=1$).
> 2. **Draw the PDN (NMOS, bottom):** turn every **AND** in $\bar{f}$ into transistors in **series**, and every **OR** into transistors in **parallel**.
> 3. **Draw the PUN (PMOS, top) by taking the dual of the PDN:** swap **series ↔ parallel** while keeping the **exact same input labels** on the gates! *(Why: PMOS already conducts on `0`, so swapping series/parallel automatically applies DeMorgan for you.)*
> 4. **If $f$ is non-inverting** (like AND or OR): build the inverting gate first (NAND or NOR), then add a **2-transistor CMOS inverter** at the output.

**Standard CMOS building blocks & transistor counts:** every input literal inside a single complex inverting gate needs **1 NMOS + 1 PMOS = 2 transistors**. An $n$-input NAND or NOR uses **$2n$ transistors**; an $n$-input AND or OR adds a 2-transistor inverter, costing **$2n + 2$ transistors**.

```digital
{"kind":"cmos","title":"CMOS Inverter (2 transistors)","pdn":{"gate":"A"}}
```

```digital
{"kind":"cmos","title":"CMOS 2-NAND (4 transistors)","pdn":{"series":[{"gate":"A"},{"gate":"B"}]}}
```

```digital
{"kind":"cmos","title":"CMOS 2-NOR (4 transistors)","pdn":{"parallel":[{"gate":"A"},{"gate":"B"}]}}
```

**Example: PS2 Q1: Counting Transistors in a Drawn Gate Circuit**

A gate-level schematic contains **3 NOT gates**, **4 three-input AND gates**, and **1 four-input OR gate**. How many transistors are needed in basic static CMOS?

1. Each NOT gate uses 1 NMOS + 1 PMOS = 2 transistors.

   $$3 \times 2 = 6$$
2. Each 3-input AND = 3-input NAND ($2\times 3 = 6$) + inverter ($+2$) = 8 transistors.

   $$4 \times 8 = 32$$
3. The 4-input OR = 4-input NOR ($2\times 4 = 8$) + inverter ($+2$) = 10 transistors.

   $$1 \times 10 = 10$$
4. Sum the transistor counts for the exact drawn gates.

   $$6 + 32 + 10 = 48\text{ transistors}$$

**Answer:** 48 transistors.

## 3.4 Function → CMOS & CMOS → Function + Transistor Tables

On exams, you get tested in **both directions**: (1) draw a CMOS gate from an equation, or (2) read a drawn CMOS schematic to recover $f$ and fill in an ON/OFF transistor table.

**Example: Ch 3 Extra Examples (Slides 54 & 56): Complex CMOS Gates for F = xy + xz and F = xy + xz + yz**

Design minimal static CMOS circuits for (a) $F = xy + xz$ and (b) $F = xy + xz + yz$ (3-input majority).

1. (a) Factor first: $F = x(y+z)$. Build the inverting CMOS stage $G = \overline{x(y+z)}$ first and invert it to $F = \bar{G}$: the PDN of $G$ implements $x(y+z)$ → NMOS $x$ in **series** with $(y \parallel z)$ (3 NMOS).

   $$G = \overline{x(y+z)}$$
2. (a) Dualize for the PUN of $G$: PMOS $x$ in **parallel** with $(y \text{ series } z)$ (3 PMOS). Add a 2-transistor inverter to flip $G$ back to $F$ → **8 transistors total**.

   $$F = \overline{G} = x(y+z)$$
3. (b) Factor $F = x(y+z) + yz$. Build $G = \overline{x(y+z)+yz}$ first: PDN has $[x \text{ series } (y \parallel z)]$ in **parallel** with $[y \text{ series } z]$ (5 NMOS), PUN has the dual (5 PMOS), plus 2-transistor output inverter → **12 transistors**.

   $$F = \overline{\overline{x(y+z)+yz}}$$

**Answer:** (a) 8 transistors; (b) 12 transistors (AOI gate + output inverter).

**PS2 Q4:** Read the 4-input CMOS circuit below ($A=x_1, B=x_2, C=x_3, D=x_4$). Find $f$ and its canonical minterms.

```digital
{"kind":"cmos","title":"PS2 Q4: Read PDN path to Gnd","pdn":{"series":[{"gate":"A"},{"parallel":[{"gate":"D"},{"series":[{"gate":"B"},{"gate":"C"}]}]}]}}
```

**Example: PS2 Q4 & F25 Final Q5: Recovering f and Transistor States from a CMOS Circuit**

(a) Recover $f(A,B,C,D)$ from the PS2 Q4 diagram above. (b) For the 2-input CMOS NAND gate (F25 Final Q5), fill in `on`/`off` for all four transistors ($T_1,T_2$ PMOS; $T_3,T_4$ NMOS).

1. (a) Trace the NMOS paths to Gnd: `A` in series with (`D` in parallel with `BC`). So PDN conducts when $\bar{f} = A(D + BC)$.

   $$f = \overline{A(D + BC)} = \bar{A} + \bar{D}(\bar{B} + \bar{C})$$
2. (a) Whenever $A=0$, $f=1$ (rows 0–7). When $A=1$, $f=1$ only if $D=0$ and $(B,C)\neq(1,1)$, i.e., rows `8, 10, 12`.

   $$f = \sum m(0,1,2,3,4,5,6,7,8,10,12)$$
3. (b) For 2-NAND: PMOS $T_1,T_2$ are `on` when their gate is `0`; NMOS $T_3,T_4$ are `on` when their gate is `1`. Only row `11` activates both $T_3$ and $T_4$ to pull $f$ down to `0`.

   $$f = \overline{x_1 x_2}$$

**Answer:** (a) f = Σm(0–8,10,12); (b) f = NOT(x₁x₂) with T₁,T₂ on when gate=0 and T₃,T₄ on when gate=1.

**Problem: PS2 Q3 & Q5: Complete a Missing PMOS Half & Simplify Before Drawing CMOS** (intermediate)

(a) **PS2 Q3:** An NMOS PDN has $x_2$ in parallel with series $(x_1, x_3)$. What is the dual PMOS PUN and $f$? (b) **PS2 Q5:** Simplify $f(x_1,x_2,x_3,x_4) = \sum m(0,1,2,4,6,8,10,12,14)$ and design its CMOS circuit.

<details><summary>Solution</summary>

1. (a) PDN conducts on $x_2 + x_1 x_3$, so $f = \overline{x_2 + x_1 x_3}$. Dual PUN puts PMOS $x_2$ in **series** with parallel PMOS $(x_1 \parallel x_3)$.

   $$f = \overline{x_2 + x_1 x_3} = \bar{x}_2(\bar{x}_1 + \bar{x}_3)$$
2. (b) All 8 even minterms ($x_4=0$) give $\bar{x}_4$; row `1` (`0001`) pairs with row `0` (`0000`) to give $\bar{x}_1\bar{x}_2\bar{x}_3$.

   $$f = \bar{x}_4 + \bar{x}_1\bar{x}_2\bar{x}_3$$
3. (b) Complement to get the PDN: $\bar{f} = x_4(x_1 + x_2 + x_3)$! PDN = NMOS $x_4$ in series with parallel $(x_1, x_2, x_3)$; PUN = PMOS $x_4$ in parallel with series $(x_1, x_2, x_3)$ (8 transistors, **no extra inverter**!).

   $$\bar{f} = x_4(x_1 + x_2 + x_3)$$

**Answer:** (a) 6 transistors, PUN = x₂ series (x₁ || x₃); (b) 8 transistors, no inverter needed.

</details>

## 3.5 Standard Chips, PLDs, FPGAs (LUTs) & Custom ASICs

How do companies actually put logic onto silicon? Choose along the spectrum from off-the-shelf small chips to programmable devices to custom chips:

| Technology | How Logic Is Realized | Pros & Cons |
|---|---|---|
| **7400 Standard Chips** | Fixed DIP chips with a few SSI gates (e.g., 7404 = six NOTs) | Simple, obsolete for large systems |
| **PLA** (Programmable Logic Array) | **Programmable AND** plane + **Programmable OR** plane (SOP) | Very flexible; product terms shared across outputs; slower/costlier |
| **PAL** (Programmable Array Logic) | **Programmable AND** plane + **Fixed (hardwired) OR** gates + macrocell | Cheaper & faster than PLA; less flexible |
| **CPLD** | 2 to 100 **PAL-like blocks** + interconnect + I/O + macrocells (FF/MUX/tri-state) | Nonvolatile in-system programming (ISP); ~10k gates |
| **FPGA** | 2D array of **LUTs** (SRAM truth tables) + flip-flops + programmable routing channels | Billions of transistors; no AND/OR planes; volatile SRAM |
| **ASICs / Custom** | Full-custom, Standard Cells (pre-designed gate library), or Gate Arrays (sea-of-gates) | Smallest, fastest, lowest power; expensive & slow time-to-market |

**How an FPGA Lookup Table (LUT) works:** A $k$-input LUT does not use AND/OR gates at all—it stores all $2^k$ output bits of a truth table inside **SRAM cells** and uses a **$2^k$-to-1 MUX** driven by the $k$ inputs to select the right row. A **2-input LUT** holds **4** SRAM bits; a **3-input LUT** holds **8** SRAM bits; commercial FPGAs typically use 4-to-6-input LUTs (16–64 cells).

## 3.6 Propagation Delay, Fan-In, Fan-Out, Tri-State Buffers & XOR

- **Rise time $t_r$:** time for node voltage $V_A$ to climb from **$10\%$ to $90\%$** of $V_{DD}$ (caused by parasitic capacitance at the next gate's input).
- **Propagation delay $t_p$:** time from an input transition to the resulting output transition.
- **Fan-in problem:** fan-in = number of inputs to one gate. A $K$-input gate puts $K$ NMOS or $K$ PMOS transistors in series, increasing delay AND raising $V_{OL}$ (shrinking noise margin!). That's why real gates limit fan-in (e.g., max 2–4 inputs).
- **Fan-out problem:** fan-out = number of gate inputs $n$ connected to one gate output. Capacitance adds up ($C_n = n \times C$), so delay grows in direct proportion to $n$. Solution: insert a **buffer** ($f = x$, built with larger transistors or two inverters) to drive heavy capacitive loads.
- **Tri-state buffer:** has data input $x$, output $f$, and enable $e$. When $e=1$, $f=x$ (or $\bar{x}$); when $e=0$, the output enters **high-impedance ($Z$)** (electrically disconnected), letting two drivers share one wire as a 2-to-1 MUX.
- **XOR ($x_1 \oplus x_2 = \bar{x}_1 x_2 + x_1\bar{x}_2$):** outputs `1` when inputs are unequal (odd function); **XNOR** outputs `1` when inputs are equal (coincidence).

# Section 4 · Optimized Logic Implementation

Algebraic simplification works for tiny expressions, but it gives you no systematic guarantee that your answer is actually minimum-cost. **Karnaugh maps (K-maps)** turn Boolean Combining (Rule 14a: $xy + x\bar{y} = x$) into a visual pattern-matching grid.

> **Exam Format Rule (Formula Sheet & F25 Final Q1):**
> On the exam, **Karnaugh maps MUST follow the exact Formula Sheet variable layout**:
> - **3-variable:** $x_1 x_2$ across the top columns (`00, 01, 11, 10`), $x_3$ down the rows (`0, 1`).
> - **4-variable:** $x_1 x_2$ across the top columns (`00, 01, 11, 10`), $x_3 x_4$ down the rows (`00, 01, 11, 10`).
> Do **not** swap or reorder variables on paper! *(In the interactive SVG K-maps below, the renderer puts the first two variables on the rows and the last two on the columns; every minterm number $m_0\text{–}m_{15}$ and every resulting group is identical.)*

## 4.1 K-Map Grids, Gray Adjacency & Wraparound (2, 3, 4, and 5 Variables)

Every cell in a K-map is one row of the truth table. The axes use **Gray order** (`00, 01, 11, 10`) so moving horizontally or vertically—including **wrapping around opposite edges or the 4 corners**—always changes **exactly 1 variable**.

- **Power-of-2 rule:** legal rectangles contain **1, 2, 4, 8, or 16** cells (never 3, 6, or diagonal pairs).
- **Variables dropped:** a group of $2^k$ cells eliminates **$k$ variables** (whichever variables take both `0` and `1` inside the rectangle). Larger group = fewer literals = cheaper gate!
- **5-variable K-map (Slide 16 & PS3 Q3):** draw **two** 4-variable maps side-by-side: Map A for $x_5 = 0$ (even minterms $0,2,4,\dots,30$) and Map B for $x_5 = 1$ (odd minterms $1,3,5,\dots,31$). Cells in the **same position** on both maps are adjacent and drop $x_5$ when grouped together!

## 4.2 SOP Minimization: Implicants, Prime & Essential Prime Implicants

For functions of 4+ variables, guessing groups by eye often misses the cheapest cover. Learn the exact definitions from Slides 19–26 because **exam questions explicitly ask you to list Prime Implicants (PIs) and Essential Prime Implicants (EPIs)**:

- **Implicant:** any product term (valid rectangle of `1`s and allowed `d`s) that covers only valid `1`s/`d`s and zero `0`s.
- **Prime Implicant (PI):** an implicant that **cannot be expanded** into a larger rectangle without hitting a `0`.
- **Essential Prime Implicant (EPI):** a PI that covers at least one required `1` that **no other PI covers**. Every EPI *must* be included in the final SOP.
- **Minimum-Cost SOP Algorithm (Slide 23):** (1) Find **all** PIs. (2) Pick all **EPIs** first. (3) If every `1` is covered, stop! Otherwise, cover the remaining `1`s with the cheapest non-essential PIs (if tied, branch by trying *with* vs. *without* one non-essential PI and comparing costs, Slides 24–26).

**PS3 Q1:** Find the minimum-cost SOP and POS for $f(x_1, x_2, x_3) = \sum m(1, 2, 3, 5)$.

```digital
{"kind":"kmap","title":"PS3 Q1: SOP f = NOT(x1)x2 + NOT(x2)x3","variables":["x1","x2","x3"],"ones":[1,2,3,5],"groups":[{"cells":[2,3],"label":"x1=0, x2=1 -> NOT x1 * x2"},{"cells":[1,5],"label":"x2=0, x3=1 -> NOT x2 * x3"}]}
```

## 4.3 POS Minimization (Two Equivalent Methods)

To find a **minimum-cost POS**, you can either group the **`0`s directly** or negate the SOP of $\bar{f}$:

- **Method 1 (Group `0`s directly — fastest):** circle the largest rectangles covering all `0` cells. For each zero-group, write a **sum term**: a constant **`0`** becomes an **uncomplemented** variable ($x$), and a constant **`1`** becomes a **complemented** variable ($\bar{x}$). *(Check: that sum term evaluates to `0` on every cell in the group!)*
- **Method 2 (Complement $\bar{f}$):** find the minimum SOP for $\bar{f}$ (grouping the `0`s as if they were `1`s), then apply DeMorgan's law once to turn $\bar{f}$ back into POS for $f$.

```digital
{"kind":"kmap","title":"PS3 Q1: POS f = (x2+x3)(NOT x1+NOT x2)","variables":["x1","x2","x3"],"ones":[1,2,3,5],"target":0,"groups":[{"cells":[0,4],"label":"x2=0,x3=0 -> (x2 + x3)"},{"cells":[6,7],"label":"x1=1,x2=1 -> (NOT x1 + NOT x2)"}]}
```

## 4.4 Incompletely Specified Functions (Don't-Cares $D$)

Sometimes certain input combinations can never occur (for example, `1010`–`1111` in a 4-bit **BCD** counter from Slide 31). Those rows get a **don't-care `d`** (or `X`).

- **Rule for SOP:** treat a `d` cell as `1` **only if** it lets you make a required `1`-group larger. Never add an extra group just to cover leftover `d` cells!
- **Rule for POS:** treat a `d` cell as `0` **only if** it lets you make a required `0`-group larger.
- **SOP and POS don't have to agree on `d` rows (Slide 34):** SOP might treat $d_7=1$ while POS treats $d_7=0$. Both circuits are 100% valid because don't-care inputs never happen.

**F25 Final Q1 / PS3 Q2:** Find the minimum-cost **POS** (and compare with SOP) for $f(x_1,x_2,x_3,x_4) = \sum m(0,2,8,9,10,15) + D(1,3,6,7)$.

```digital
{"kind":"kmap","title":"F25 Q1 / PS3 Q2: Minimum POS (zeros)","variables":["x1","x2","x3","x4"],"ones":[0,2,8,9,10,15],"dont_cares":[1,3,6,7],"target":0,"groups":[{"cells":[4,5,12,13],"label":"x2=1,x3=0 -> (NOT x2+x3)"},{"cells":[4,6,12,14],"label":"x2=1,x4=0 -> (NOT x2+x4)"},{"cells":[3,11],"label":"x2=0,x3=1,x4=1 -> (x2+NOT x3+NOT x4)"}]}
```

**Example: F25 Final Q1 & PS3 Q2: Full POS & SOP Solution with PI/EPI Justification**

Find all PIs, EPIs, and minimum POS and SOP for $f(x_1,x_2,x_3,x_4) = \sum m(0,2,8,9,10,15) + D(1,3,6,7)$.

1. Required `0` cells are $16 - (\{0,2,8,9,10,15\}\cup\{1,3,6,7\}) = \{4, 5, 11, 12, 13, 14\}$.

   $$\text{Required }0\text{s} = \{4, 5, 11, 12, 13, 14\}$$
2. Zero-PIs using helpful `d`s: $\{4,5,12,13\} \to (\bar{x}_2+x_3)$ (uniquely covers `5, 13`), $\{4,6,12,14\} \to (\bar{x}_2+x_4)$ (uniquely covers `14`), $\{3,11\} \to (x_2+\bar{x}_3+\bar{x}_4)$ (uniquely covers `11`). All 3 are essential!

   $$f_{\text{POS}} = (\bar{x}_2 + x_3)(\bar{x}_2 + x_4)(x_2 + \bar{x}_3 + \bar{x}_4)$$
3. For SOP, group `1`s with helpful `d`s (`1, 7`): $\{0,1,8,9\} \to \bar{x}_2\bar{x}_3$ (uniquely covers `9`), $\{0,2,8,10\} \to \bar{x}_2\bar{x}_4$ (uniquely covers `2, 10`), $\{7,15\} \to x_2 x_3 x_4$ (uniquely covers `15`).

   $$f_{\text{SOP}} = \bar{x}_2\bar{x}_3 + \bar{x}_2\bar{x}_4 + x_2 x_3 x_4$$

**Answer:** POS = (x̄₂+x₃)(x̄₂+x₄)(x₂+x̄₃+x̄₄); SOP = x̄₂x̄₃ + x̄₂x̄₄ + x₂x₃x₄ (both have 3 essential PIs).

**Problem: PS3 Q3 & Q4: 5-Variable K-Map and 4-Variable '2 or 3 Ones' Function** (advanced)

(a) **PS3 Q4:** Derive minimum SOP and POS for the 4-variable function $f(x_1,x_2,x_3,x_4)$ that equals `1` iff **exactly 2 or 3** inputs are `1`. (b) **PS3 Q3:** Find minimum SOP and POS for $f(x_1,\dots,x_5) = \prod M(1,4,6,7,9,12,15,17,20,21,22,23,28,31)$.

<details><summary>Solution</summary>

1. (a) Minterms with weight 2 or 3 are `{3,5,6,7,9,10,11,12,13,14}`; the zeros are `{0,1,2,4,8,15}`. No pair of zeros is adjacent except `{0,1}`, `{0,2}`, `{0,4}`, `{0,8}`! Grouping each zero-pair leaves 15 alone.

   $$f_{\text{POS}} = (x_1+x_2+x_3)(x_1+x_2+x_4)(x_1+x_3+x_4)(x_2+x_3+x_4)(\bar{x}_1+\bar{x}_2+\bar{x}_3+\bar{x}_4)$$
2. (a) For SOP, cover the 10 ones with 6 essential pairs (no quads exist because `0` and `15` block every 4-cell group).

   $$f_{\text{SOP}} = \bar{x}_1 x_3 x_4 + x_1\bar{x}_2 x_4 + \bar{x}_2 x_3 x_4 + x_2 x_3\bar{x}_4 + x_1 x_2\bar{x}_3 + x_1\bar{x}_3 x_4$$
3. (b) Split the 5-var map into $x_5=0$ (even indices `0..15` via `idx//2`) and $x_5=1$ (odd indices). For SOP, `{1,5,9,13}` appears in **both** maps ($\bar{x}_3 x_4$); in $x_5=0$, `{0,1,4,5,8,9,12,13}` gives $\bar{x}_3\bar{x}_5$ and `{5,7,13,15}` gives $x_2 x_4\bar{x}_5$; in $x_5=1$, `{2,6}` gives $\bar{x}_1 x_3\bar{x}_4 x_5$ and `{12,14}` gives $x_1 x_2\bar{x}_4 x_5$.

   $$f_{\text{SOP}} = \bar{x}_3 x_4 + \bar{x}_3\bar{x}_5 + x_2 x_4\bar{x}_5 + \bar{x}_1 x_3\bar{x}_4 x_5 + x_1 x_2\bar{x}_4 x_5$$

**Answer:** (a) 5-term POS vs 6-term SOP (POS is cheaper!). (b) 5-term SOP verified for all 32 inputs.

</details>

## 4.5 Circuit Cost & Multiple-Output Sharing (PS3 Q5)

$$
\text{Cost} = \text{total number of gates} + \text{total number of gate inputs}
$$

**Check the input rule on every problem:** if complemented inputs ($\bar{x}_i$) are **available**, do not count input NOT gates. If only true inputs are available, add each NOT gate ($+1\text{ gate} + 1\text{ input} = +2$ per inverted variable, shared if used multiple times). Note also that a **1-literal product term** doesn't need an AND gate—it wires straight into the final OR!

**Why multiple-output circuits break the single-function K-map rule:** When building two outputs $f$ and $g$ together, you only build a shared AND gate **once**. Sharing a smaller *non-prime* implicant that works for both $f$ and $g$ often beats using each function's separate prime implicants!

**Example: PS3 Q5: Separate vs. Shared Cost for Two 4-Variable Functions**

Design the minimum-cost two-output circuit for $f = \sum m(0,2,4,6,7,9)+D(10,11)$ and $g = \sum m(2,4,9,10,15)+D(0,13,14)$ (complemented inputs available), and compare to separate costs.

1. Separate $f$: $\bar{x}_1\bar{x}_4$ (`0,2,4,6`), $\bar{x}_1 x_2 x_3$ (`6,7`), $x_1\bar{x}_2 x_4$ (`9,11`). 3 ANDs + 1 OR = 4 gates, inputs $2+3+3+3=11$.

   $$\text{Cost}(f) = 4 + 11 = 15$$
2. Separate $g$: $\bar{x}_1\bar{x}_3\bar{x}_4$ (`0,4`), $\bar{x}_2 x_3\bar{x}_4$ (`2,10`), $x_1\bar{x}_3 x_4$ (`9,13`), $x_1 x_2 x_4$ (`13,15`). 4 ANDs + 1 OR = 5 gates, inputs $3+3+3+3+4=16$. Total separate = $15+21=36$.

   $$\text{Cost}(g) = 5 + 16 = 21,\quad \text{Total}_{\text{sep}} = 36$$
3. Look at minterms/don't-cares shared by both (`0, 2, 4, 9, 10`): share $P_1=\bar{x}_1\bar{x}_3\bar{x}_4$ (`0,4`), $P_2=\bar{x}_2 x_3\bar{x}_4$ (`2,10`), and $P_3=x_1\bar{x}_2\bar{x}_3 x_4$ (`9`), plus $P_4=\bar{x}_1 x_2 x_3$ (`6,7`) for $f$ and $P_5=x_1 x_2 x_4$ (`13,15`) for $g$.

   $$f = P_1+P_2+P_3+P_4,\qquad g = P_1+P_2+P_3+P_5$$
4. Total shared hardware: 5 ANDs + 2 ORs = 7 gates; inputs = $(3+3+4+3+3) + (4+4) = 24$.

   $$\text{Cost}_{\text{shared}} = 7 + 24 = 31 \quad (\text{saves } 5!)$$

**Answer:** Shared cost = 31 vs. separate cost = 36.

## 4.6 Multilevel Synthesis: Factoring & Functional Decomposition

Two-level SOP/POS circuits hit two real-world walls: (1) gates have a **maximum fan-in** (like 2-input LUTs or 4-input CMOS gates), and (2) pulling out repeated subfunctions can drastically cut cost. The trade-off is **longer propagation delay** because signals pass through more levels.

- **Factoring (Distributive Law 12a):** factor out shared literals to shrink gate inputs and fan-in. Example (Slides 39–40): $x_1 x_3 x_6 + x_1 x_4 x_5 x_6 + x_2 x_3 x_7 + x_2 x_4 x_5 x_7 = (x_1 x_6 + x_2 x_7)(x_3 + x_4 x_5)$—now every single gate has **fan-in 2**!
- **Disjoint Functional Decomposition (Slides 46–48):** spot a subfunction $g$ on a subset of variables (such as $g(x_3,x_4) = x_3 \oplus x_4$) so the outer function shrinks to $f = x_1 g + x_2\bar{g}$.
- **Non-disjoint Decomposition (Slides 50–51):** subfunctions share primary inputs with the rest of the circuit—for example, implementing $x_1 \oplus x_2$ using **5 two-input NAND gates** via $g = \overline{x_1 x_2}$ feeding $\text{NAND}(x_1,g)$ and $\text{NAND}(x_2,g)$ into the output NAND!

**Example: Section 4 Slides 46–47: Functional Decomposition Cuts Cost from 25 to 14**

Decompose $f = x_1\bar{x}_3 x_4 + x_1 x_3\bar{x}_4 + x_2\bar{x}_3\bar{x}_4 + x_2 x_3 x_4$ (only true inputs supplied).

1. Direct SOP uses 2 NOTs + 4 three-input ANDs + 1 four-input OR = 7 gates + 18 inputs = **25**.

   $$\text{Cost}_{\text{SOP}} = 7 + 18 = 25$$
2. Factor $x_1$ and $x_2$: $f = x_1(\bar{x}_3 x_4 + x_3\bar{x}_4) + x_2(\bar{x}_3\bar{x}_4 + x_3 x_4)$.

   $$g = x_3 \oplus x_4,\qquad \bar{g} = \bar{x}_3\bar{x}_4 + x_3 x_4$$
3. Rewrite $f$ using $g$ and $\bar{g}$: 1 XOR + 1 NOT + 2 ANDs + 1 OR = 5 gates + 9 inputs = **14**.

   $$f = x_1 g + x_2 \bar{g}$$

**Answer:** f = x₁(x₃⊕x₄) + x₂ NOT(x₃⊕x₄), cutting cost from 25 to 14.

**Problem: PS3 Q7: Simplest Realization With Maximum Fan-In of 2** (intermediate)

Find the simplest realization of $f(x_1,x_2,x_3,x_4) = \sum m(0,3,4,7,9,10,13,14)$ assuming all gates have **maximum fan-in 2**.

<details><summary>Solution</summary>

1. Fill the K-map: `0,4` ($\bar{x}_1\bar{x}_3\bar{x}_4$), `3,7` ($\bar{x}_1 x_3 x_4$), `9,13` ($x_1\bar{x}_3 x_4$), `10,14` ($x_1 x_3\bar{x}_4$). Notice **$x_2$ drops out completely**!

   $$f = \bar{x}_1(\bar{x}_3\bar{x}_4 + x_3 x_4) + x_1(\bar{x}_3 x_4 + x_3\bar{x}_4)$$
2. Recognize XOR and XNOR: let $g = x_3 \oplus x_4$. Then $f = \bar{x}_1\bar{g} + x_1 g = \overline{x_1 \oplus g}$!

   $$f = \overline{x_1 \oplus (x_3 \oplus x_4)}$$
3. Build with just **2 two-input gates** (1 XOR + 1 XNOR), or 1 XOR + 1 NOT + 2 AND + 1 OR if XOR/XNOR aren't both allowed.

   $$g = x_3\oplus x_4,\qquad f = \overline{x_1 \oplus g}$$

**Answer:** f = NOT(x₁ ⊕ x₃ ⊕ x₄) = x₁ XNOR (x₃ XOR x₄) — just 2 two-input gates!

</details>

## 4.7 Multilevel NAND/NOR Conversion, Circuit Analysis & PS3 Traps

To convert **any multilevel circuit** to NAND-only (or NOR-only), insert pairs of canceling bubbles on internal wires so every AND becomes NAND and every OR gets inverted inputs (= NAND). To **analyze** a multilevel NAND–NOR network (Lecture Ex 8.7 & Ex 8.9), trace node-by-node from inputs or backward from $f$ using DeMorgan's law at each gate.

**Section 4 Example 8.9:** Trace the multilevel NAND–NOR circuit below to simplify $f(x_1, x_2, x_3, x_4, x_5)$.

```digital
{"kind":"circuit","title":"Ex 8.9: Multilevel NAND-NOR network","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x2","gate":"INPUT","x":70,"y":150},{"id":"x3","gate":"INPUT","x":70,"y":230},{"id":"x4","gate":"INPUT","x":70,"y":310},{"id":"x5","gate":"INPUT","x":450,"y":310},{"id":"P1","gate":"NAND","x":230,"y":180},{"id":"P2","gate":"NAND","x":400,"y":115},{"id":"P3","gate":"NAND","x":400,"y":250},{"id":"P4","gate":"NOR","x":580,"y":180},{"id":"OUT","gate":"NOR","x":760,"y":235},{"id":"f","gate":"OUTPUT","x":930,"y":235}],"wires":[{"start":"x2.out","end":"P1.0"},{"start":"x3.out","end":"P1.1"},{"start":"x1.out","end":"P2.0"},{"start":"P1.out","end":"P2.1"},{"start":"x3.out","end":"P3.0","via":[[150,230],[150,240]]},{"start":"x4.out","end":"P3.1"},{"start":"P2.out","end":"P4.0"},{"start":"P3.out","end":"P4.1"},{"start":"P4.out","end":"OUT.0"},{"start":"x5.out","end":"OUT.1"},{"start":"OUT.out","end":"f.0"}]}
```

**Example: Ch 4 Example 8.9: Backward Analysis of the NAND–NOR Circuit Above**

Derive the simplified SOP expression for $f$ in the circuit above.

1. Write the output NOR, then cancel the double bar on $P_4 = \overline{P_2 + P_3}$.

   $$f = \overline{P_4 + x_5} = \bar{P}_4 \bar{x}_5 = (P_2 + P_3)\bar{x}_5$$
2. Expand the NAND gates using DeMorgan: $P_1=\overline{x_2 x_3}$, $P_2 = \bar{x}_1 + \bar{P}_1 = \bar{x}_1 + x_2 x_3$, and $P_3 = \bar{x}_3 + \bar{x}_4$.

   $$f = (\bar{x}_1 + x_2 x_3 + \bar{x}_3 + \bar{x}_4)\bar{x}_5$$
3. Apply Rule 16a ($x_2 x_3 + \bar{x}_3 = x_2 + \bar{x}_3$) and distribute $\bar{x}_5$.

   $$f = (\bar{x}_1 + x_2 + \bar{x}_3 + \bar{x}_4)\bar{x}_5 = \bar{x}_1\bar{x}_5 + x_2\bar{x}_5 + \bar{x}_3\bar{x}_5 + \bar{x}_4\bar{x}_5$$

**Answer:** f = x̄₁x̄₅ + x₂x̄₅ + x̄₃x̄₅ + x̄₄x̄₅.

**Problem: PS3 Q9, Q10 & Q11: Classic Problem Set 3 Traps** (advanced)

Solve these three PS3 problems: (a) **Q9:** Prove or disprove $f=g$ where $f=x_1\bar{x}_2\bar{x}_3 + x_2 x_4 + x_1\bar{x}_2\bar{x}_4 + \bar{x}_2\bar{x}_3 x_4 + \bar{x}_1 x_2 x_3$ and $g=(\bar{x}_2+x_3+x_4)(\bar{x}_1+\bar{x}_2+x_4)(x_2+\bar{x}_3+\bar{x}_4)(x_1+x_2+\bar{x}_3)(x_1+x_2+\bar{x}_4)$. (b) **Q10:** Minimum 2-input NAND circuit for $f=\sum m(0,1,2,3,4,6,8,9,12)$ (hint: look at $\bar{f}$!). (c) **Q11:** Simplify $f = \overline{x_1+x_3+x_4} + (x_1+x_3+x_4)(x_1 x_2\bar{x}_3\bar{x}_4) + (\bar{x}_1+\bar{x}_2+x_3)$.

<details><summary>Solution</summary>

1. (a) Test $(x_1,x_2,x_3,x_4) = (0,0,0,0)$: every product term in $f$ evaluates to `0`, so $f(0,0,0,0)=0$. Every sum factor in $g$ contains a complemented variable (`x̄2`, `x̄1`, `x̄3`), so $g(0,0,0,0)=1$!

   $$f(0,0,0,0)=0 \neq 1=g(0,0,0,0) \implies f \neq g$$
2. (b) The zeros of $f$ are $\sum m(5,7,10,11,13,14,15) \implies \bar{f} = x_2 x_4 + x_1 x_3$. Complement once: $f = \overline{x_2 x_4 + x_1 x_3} = \overline{x_2 x_4}\cdot\overline{x_1 x_3}$. Use 2 NANDs for $\overline{x_2 x_4}$ and $\overline{x_1 x_3}$, then a NAND + tied-input NAND inverter for their AND = **4 two-input NANDs**.

   $$f = \text{NAND}(\text{NAND}(\overline{x_2 x_4},\,\overline{x_1 x_3}),\text{same})$$
3. (c) Look at the 0-conditions of $f$: $\bar{x}_1+\bar{x}_2+x_3 = 0$ only when $x_1=1, x_2=1, x_3=0$. When $x_4=0$, the middle term $x_1 x_2\bar{x}_3\bar{x}_4 = 1$, making $f=1$. Only row `1101` ($m_{13}$) makes all three terms `0`!

   $$f = \overline{x_1 x_2 \bar{x}_3 x_4} = \bar{x}_1 + \bar{x}_2 + x_3 + \bar{x}_4 \quad (\text{1 four-input OR gate, cost } 5!)$$

**Answer:** (a) Disproved: f ≠ g at (0,0,0,0) and (0,0,0,1); (b) 4 two-input NAND gates; (c) f = x̄₁ + x̄₂ + x₃ + x̄₄ (cost 5).

</details>

# Section 5 · Arithmetic Circuits & Combinational Building Blocks

This final section combines **Chapter 5** (signed numbers, adders/subtractors, overflow, carry-lookahead, PS4) and **Chapter 6 up to Week 11** (multiplexers, Shannon's expansion, shifters, plus PS5 decoders and 2-input LUTs).

## 5.1 Unsigned vs. Signed Numbers (Sign-Mag, 1's Comp, 2's Comp)

The exact same bit pattern can mean different integers depending on the **width** and **encoding**. Always check which encoding a question asks for! In all three signed encodings, the leftmost bit (MSB) is the **sign bit** (`0` = positive, `1` = negative).

| Encoding ($n$ bits) | Range | Representations of 0 | How to Negate $P$ | 8-bit `-5` |
|---|---|---|---|---|
| **Unsigned** | $0$ to $2^n - 1$ | `0000` (one) | N/A (positive only) | N/A |
| **Sign-and-Magnitude** | $-(2^{n-1}-1)$ to $+(2^{n-1}-1)$ | **Two** (`0000`, `1000`) | Flip only the MSB | `10000101` |
| **1's Complement** | $-(2^{n-1}-1)$ to $+(2^{n-1}-1)$ | **Two** (`0000`, `1111`) | Invert every bit: $(2^n-1)-P$ | `11111010` |
| **2's Complement** | $-2^{n-1}$ to $+(2^{n-1}-1)$ | **One** (`0000`) | Invert every bit and **add 1**: $2^n - P$ | `11111011` |

**3-Bit Comparison Table (Slide 26):** notice how **2's complement** drops the duplicate `-0` and gains one extra negative number ($-4$ for 3 bits; $-8$ for 4 bits; $-2^{n-1}$ in general).

| Bits | Unsigned | Sign-Mag | 1's Comp | 2's Comp |
|---|---|---|---|---|
| `011` | 3 | +3 | +3 | +3 |
| `010` | 2 | +2 | +2 | +2 |
| `001` | 1 | +1 | +1 | +1 |
| `000` | 0 | +0 | +0 | 0 |
| `100` | 4 | -0 | -3 | **-4** |
| `101` | 5 | -1 | -2 | -3 |
| `110` | 6 | -2 | -1 | -2 |
| `111` | 7 | -3 | -0 | -1 |

$$
V_{\text{2C}} = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i
$$

**Two quick shortcuts:** (1) To decode any 2's-complement binary number quickly, read it as unsigned $U$ and if the MSB is `1`, subtract $2^n$. (2) To widen a 2's-complement number (**sign extension**), repeat the sign bit to the left (`11111011` at 8 bits = `111111111011` at 12 bits = `-5`).

**Example: PS4 Q2 & Q3: Decoding and Encoding Signed Numbers**

(a) Decode the 10-bit 2's-complement number `1011100111`. (b) Encode `73`, `1906`, and `-95` as 12-bit numbers in Sign-and-Magnitude, 1's Complement, and 2's Complement.

1. (a) Interpret `1011100111` as unsigned ($512+128+64+32+4+2+1=743$), then subtract $2^{10}=1024$ because MSB=1.

   $$743 - 1024 = -281$$
2. (b) Positive `73` ($64+8+1$) and `1906` ($1024+512+256+64+32+16+2$) are identical in all three signed systems.

   $$+73 = 000001001001_2,\qquad +1906 = 011101110010_2$$
3. (b) Start with 12-bit $+95 = 0000\,0101\,1111_2$. Sign-mag flips MSB; 1's comp flips all bits; 2's comp flips all bits and adds 1.

   $$\text{SM: }100001011111,\quad \text{1C: }111110100000,\quad \text{2C: }111110100001$$

**Answer:** (a) -281; (b) -95 in 12-bit 2C is 111110100001.

## 5.2 Half Adder, Full Adder, Ripple-Carry & Shift-and-Add

A **Half Adder (HA)** adds two 1-bit inputs $x, y$ to give Sum $s$ and Carry $c$. A **Full Adder (FA)** adds three 1-bit inputs ($x_i, y_i$, and incoming carry $c_i$) to give $s_i$ and carry-out $c_{i+1}$.

$$
\text{HA: } s = x\oplus y,\;\; c = xy \qquad\qquad \text{FA: } s_i = x_i\oplus y_i\oplus c_i,\;\; c_{i+1} = x_i y_i + x_i c_i + y_i c_i = x_i y_i + (x_i\oplus y_i)c_i
$$

**PS4 Q5:** Notice that a Full Adder is simply **two Half Adders + one OR gate** (Slide 12), shown below:

```digital
{"kind":"circuit","title":"Full Adder built from XOR/AND/OR (2 HAs)","nodes":[{"id":"x","gate":"INPUT","x":70,"y":80},{"id":"y","gate":"INPUT","x":70,"y":150},{"id":"ci","gate":"INPUT","x":250,"y":360,"label":"cin"},{"id":"X1","gate":"XOR","x":250,"y":115},{"id":"A1","gate":"AND","x":250,"y":215},{"id":"X2","gate":"XOR","x":450,"y":115},{"id":"A2","gate":"AND","x":450,"y":300},{"id":"OR1","gate":"OR","x":640,"y":245},{"id":"s","gate":"OUTPUT","x":640,"y":115},{"id":"co","gate":"OUTPUT","x":810,"y":245,"label":"cout"}],"wires":[{"start":"x.out","end":"X1.0"},{"start":"y.out","end":"X1.1"},{"start":"x.out","end":"A1.0","via":[[150,80],[150,205]]},{"start":"y.out","end":"A1.1","via":[[175,150],[175,225]]},{"start":"X1.out","end":"X2.0"},{"start":"ci.out","end":"X2.1","via":[[360,360],[360,125]]},{"start":"X1.out","end":"A2.0","via":[[340,115],[340,290]]},{"start":"ci.out","end":"A2.1"},{"start":"A1.out","end":"OR1.0"},{"start":"A2.out","end":"OR1.1"},{"start":"X2.out","end":"s.0"},{"start":"OR1.out","end":"co.0"}]}
```

**Smart hardware trick (Slides 15–16 — multiplying an 8-bit number by 3):** Instead of chaining two adders to compute $A+A+A$, note that $3A = 2A + A$, and **$2A$ is free in hardware**—just wire $A$ shifted left by 1 bit (`a7 a6 ... a0 0`) into one 9-bit adder alongside `0 a7 a6 ... a0`!

## 5.3 2's Complement Addition, Adder–Subtractor & Overflow

Why do all modern CPUs use **2's complement** instead of sign-magnitude or 1's complement? Because addition uses the **exact same binary adder** regardless of signs—just add all $n$ bits and **discard the carry-out $c_n$**! And subtraction is just addition with the subtrahend negated:

$$
X - Y = X + (-Y) = X + \overline{Y} + 1 \pmod{2^n}
$$

**The Adder–Subtractor Circuit (Slide 31 & F25 Final Q6):** feed each $Y_i$ through a 2-input XOR gate controlled by mode bit $M$ (`Add/Sub`), and connect $M$ to $c_0$. When $M=0$, $Y_i\oplus 0 = Y_i$ and $c_0=0$ (gives $X+Y$). When $M=1$, $Y_i\oplus 1 = \bar{Y}_i$ and $c_0=1$ (gives $X + \bar{Y} + 1 = X - Y$).

$$
\text{Overflow } V = c_n \oplus c_{n-1}
$$

> **Carry $C = c_n$ vs. Overflow $V = c_n \oplus c_{n-1}$ (PS4 Q6 Proof):**
> - **Different-sign operands ($0 + 1$):** their sum always fits inside $[-2^{n-1}, 2^{n-1}-1]$, and $c_n = c_{n-1}$ always, so $V = 0$.
> - **Both positive ($0 + 0$):** $c_n = 0$; if a carry $c_{n-1}=1$ spills into the sign bit, the result turns negative (overflow!), and $0 \oplus 1 = 1$.
> - **Both negative ($1 + 1$):** $c_n = 1$; if $c_{n-1}=0$, the result turns positive (overflow!), and $1 \oplus 0 = 1$.
> - **Rule of thumb for subtraction:** convert $A - B$ into $A + (-B)$ *first*, then check if the two added operands have the same sign and flipped result sign!

**Example: PS4 Q4: 8-Bit 2's Complement Addition, Subtraction & Overflow Check**

Evaluate these 8-bit 2's-complement operations, find $c_8$, $c_7$, and $V$, and verify in decimal: (a) `00110110 + 01000101`, (b) `11011111 + 10111000`, (c) `01110101 - 11010110`, (d) `00110110 - 00101011`.

1. (a) $+54 + (+69)$: sum = `01111011` ($+123$), $c_8=0, c_7=0 \implies V=0$ (fits in $[-128, 127]$).

   $$01111011_2 = +123,\quad V = 0$$
2. (b) $-33 + (-72)$: sum = `1 10010111` (`10010111` = $-105$), $c_8=1, c_7=1 \implies V=0$. Ignore $c_8$!

   $$10010111_2 = -105,\quad V = 0$$
3. (c) $+117 - (-42) = 01110101 + 00101001 + 1 = 10011111$ ($-97$): $c_8=0, c_7=1 \implies V=1$! ($+117+42=+159 > 127$).

   $$10011111_2,\quad c_8=0,\; c_7=1 \implies V=1\text{ (overflow!)}$$
4. (d) $+54 - (+43) = 00110110 + 11010100 + 1 = 1\,00001011$ ($+11$): $c_8=1, c_7=1 \implies V=0$.

   $$00001011_2 = +11,\quad V = 0$$

**Answer:** (a) 01111011 (V=0); (b) 10010111 (V=0); (c) 10011111 (V=1); (d) 00001011 (V=0).

## 5.4 Fast Adders: Ripple-Carry vs. Carry-Lookahead (CLA)

An $n$-bit **ripple-carry adder (RCA)** is slow because carry $c_i$ has to crawl through all $n$ stages one by one—taking **$2n + 1$ gate delays** (Slide 37: 1 delay for $g_0, p_0$, then 2 delays per stage to reach $c_n$, or 65 delays for 32 bits!). A **Carry-Lookahead Adder (CLA)** computes all carries directly from $x_i, y_i, c_0$ in parallel.

$$
g_i = x_i y_i \;\text{(generate)}, \qquad p_i = x_i + y_i \;\text{(propagate)}, \qquad c_{i+1} = g_i + p_i c_i
$$

**Why these names:** if $x_i=y_i=1$, stage $i$ **generates** a carry $g_i=1$ no matter what $c_i$ is. If at least one input is 1 ($p_i=1$), stage $i$ **propagates** an incoming carry $c_i=1$ straight to $c_{i+1}$. *(Note Slide 44: $p_i = x_i \oplus y_i$ also works because the `11` case is already covered by $g_i$!)* Expanding recursively eliminates every intermediate carry:

$$
c_1 = g_0 + p_0 c_0, \qquad c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0, \qquad c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0
$$

- **Flat CLA delay (no fan-in limit, Slide 38):** **1** delay for all $g_i, p_i$ + **2** delays (AND–OR) for every carry $c_1\dots c_n$ = **3 gate delays** for all carries, and **4 gate delays** for all sums $s_i = x_i \oplus y_i \oplus c_i$!
- **PS4 Q7 (Gate count for an $n$-bit flat CLA):** $n$ ANDs for $g_i$ + $n$ ORs for $p_i$ + $n$ XORs for $s_i$ (or $2n$ 2-input XORs) + for stage $i$ ($i=1\dots n$), $i$ AND gates and $1$ OR gate for $c_i$ → total AND/OR lookahead gates = $\frac{n(n+1)}{2} + n$.
- **Fan-in limit & Hierarchical CLA (Slides 39–43, PS4 Q8):** wide $n$-bit flat CLAs need $(n+1)$-input gates, which fail fan-in limits. Split into blocks (e.g., two 2-bit blocks for a 4-bit adder, or four 8-bit blocks for 32 bits) where each block outputs **block generate** $G_j$ and **block propagate** $P_j$ to a second-level CLA—giving **8 gate delays for a 32-bit adder** vs. **65** for ripple-carry!

## 5.5 Population Count & Equality Comparator (PS4 Q10–Q12)

**Problem: PS4 Q10, Q11 & Q12: Arithmetic Building Tricks** (intermediate)

(a) **Q10:** Simplest circuit to count how many bits in 3-bit $A=a_2 a_1 a_0$ equal `1`. (b) **Q11:** Repeat for 6-bit $A$. (c) **Q12:** Simplest circuit to test if two 4-bit numbers $A$ and $B$ are equal.

<details><summary>Solution</summary>

1. (a) Adding $a_2 + a_1 + a_0$ produces a 2-bit binary count $(N_1 N_0)$—that is literally **1 Full Adder** (`cout = N1`, `s = N0`)!

   $$N_1 = a_2 a_1 + a_2 a_0 + a_1 a_0,\qquad N_0 = a_2\oplus a_1\oplus a_0$$
2. (b) Split 6 bits into two 3-bit groups using 2 Full Adders to get two 2-bit counts $(c_A, s_A)$ and $(c_B, s_B)$, then add them with 1 Half Adder (`s_A + s_B -> c_1, N_0`) and 1 Full Adder (`c_A + c_B + c_1 -> N_2, N_1`) = **3 FAs + 1 HA**.

   $$\text{Count} = N_2 N_1 N_0 \in \{0\dots 6\}$$
3. (c) Two bits $a_i, b_i$ are equal iff $a_i \odot b_i = \overline{a_i \oplus b_i} = 1$. AND all four XNOR outputs together!

   $$\text{Equal} = (a_3\odot b_3)(a_2\odot b_2)(a_1\odot b_1)(a_0\odot b_0)$$

**Answer:** (a) 1 Full Adder; (b) 3 Full Adders + 1 Half Adder; (c) 4 two-input XNORs feeding one 4-input AND.

</details>

## 5.6 Multiplexers & MUX Shifters (Section 6 L1, F25 Q3, PS5 Q10)

A **Multiplexer (MUX)** routes one of $2^k$ data inputs ($w_0, w_1, \dots$) to a single output $f$ based on $k$ select bits. For a **2-to-1 MUX** ($s=0 \implies w_0$, $s=1 \implies w_1$):

$$
f = \bar{s}\,w_0 + s\,w_1
$$

- **Cascading larger MUXes (Slides 6–7):** three 2:1 MUXes build a 4:1 MUX ($s_0$ drives the two input MUXes; $s_1$ drives the final MUX). Five 4:1 MUXes build a 16:1 MUX.
- **Crossbar switch (Slide 8):** two 2:1 MUXes sharing select $s$ route $(x_1,x_2)$ straight through when $s=0$ and swap them when $s=1$.
- **MUX Shifters (F25 Final Q3 & PS5 Q10):** put one MUX per output bit! For a 1-way right shifter (`Shift=0` → hold $W$, `Shift=1` → shift right to $0 w_3 w_2 w_1$ with shifted-out bit $k=w_0$), wire **five 2:1 MUXes** all controlled by `Shift`.

**F25 Final Q3:** Verify how the 2-to-1 MUX right-shifter below outputs $Y = w_3 w_2 w_1 w_0, k=0$ when `Shift=0` and $Y = 0 w_3 w_2 w_1, k=w_0$ when `Shift=1`.

```digital
{"kind":"circuit","title":"F25 Q3: 4-bit right shifter (y3,y2,k)","nodes":[{"id":"ZERO","gate":"INPUT","x":70,"y":70,"label":"0"},{"id":"W3","gate":"INPUT","x":70,"y":140,"label":"w3"},{"id":"W2","gate":"INPUT","x":70,"y":210,"label":"w2"},{"id":"W0","gate":"INPUT","x":70,"y":280,"label":"w0"},{"id":"SH","gate":"INPUT","x":70,"y":350,"label":"Shift"},{"id":"M3","gate":"MUX","x":300,"y":100},{"id":"M2","gate":"MUX","x":300,"y":190},{"id":"MK","gate":"MUX","x":300,"y":280},{"id":"Y3","gate":"OUTPUT","x":500,"y":100,"label":"y3"},{"id":"Y2","gate":"OUTPUT","x":500,"y":190,"label":"y2"},{"id":"K","gate":"OUTPUT","x":500,"y":280,"label":"k"}],"wires":[{"start":"W3.out","end":"M3.0"},{"start":"ZERO.out","end":"M3.1"},{"start":"SH.out","end":"M3.2","via":[[200,350],[200,120]]},{"start":"W2.out","end":"M2.0"},{"start":"W3.out","end":"M2.1","via":[[170,140],[170,195]]},{"start":"SH.out","end":"M2.2","via":[[210,350],[210,210]]},{"start":"ZERO.out","end":"MK.0","via":[[150,70],[150,270]]},{"start":"W0.out","end":"MK.1"},{"start":"SH.out","end":"MK.2","via":[[220,350],[220,300]]},{"start":"M3.out","end":"Y3.0"},{"start":"M2.out","end":"Y2.0"},{"start":"MK.out","end":"K.0"}]}
```

**PS5 Q10 (Bidirectional Shifter):** To support Hold (`00`), Shift Right (`01`), and Shift Left (`10`) on $W = w_3 w_2 w_1 w_0$, use four **4-to-1 MUXes** with select `(Left, Right)`: pin `00` = $w_i$, pin `01` = $w_{i+1}$ (`0` at $y_3$), pin `10` = $w_{i-1}$ (`0` at $y_0$), pin `11` = don't-care.

## 5.7 Shannon's Expansion Theorem & MUX / LUT Synthesis

**Shannon's Expansion Theorem** (on Page 3 of your Final Formula Sheet) splits any Boolean function around one variable $w_1$ into two smaller **cofactors**: $f_{\bar{w}_1}$ (set $w_1=0$) and $f_{w_1}$ (set $w_1=1$).

$$
f(w_1,w_2,\dots,w_n) = \bar{w}_1\,f(0,w_2,\dots,w_n) + w_1\,f(1,w_2,\dots,w_n) = \bar{w}_1 f_{\bar{w}_1} + w_1 f_{w_1}
$$

- **Look at the 2:1 MUX formula:** $f = \bar{s} w_0 + s w_1$ IS Shannon's expansion! Put $w_1$ on select $s$, put $f_{\bar{w}_1}$ on data pin `0`, and put $f_{w_1}$ on data pin `1`.
- **Using a $2^{n-1}$-to-1 MUX (zero extra gates, Slides 11–13):** expand on **$n-1$** variables as the select lines; each data pin only receives `0`, `1`, the remaining variable $w_n$, or $\bar{w}_n$.
- **Using a 4-to-1 MUX for 3 variables (Slide 19):** expand on two variables ($w_1, w_2$) so the four pins `00, 01, 10, 11` get $f_{\bar{w}_1\bar{w}_2}, f_{\bar{w}_1 w_2}, f_{w_1\bar{w}_2}, f_{w_1 w_2}$.
- **3-input LUT decomposition (Slides 21–22):** expanding a 4-variable function on one variable needs **at most three 3-input LUTs** (two LUTs for the cofactors + one 2:1 MUX/3-LUT to pick between them)—and picking a variable whose two cofactors match or simplify can drop it to **two 3-input LUTs**!

**Example: Ch 6 Slides 18–19 & F25 Final Q4: Shannon's Expansion with 2:1 and 4:1 MUXes**

(a) **Slide 18–19:** Realize $f = \bar{w}_1\bar{w}_3 + w_1 w_2 + w_1 w_3$ using (i) a 2:1 MUX + gates and (ii) a 4:1 MUX. (b) **F25 Final Q4:** Expand $g(w_1,w_2,w_3) = w_1 w_2 + w_1 w_3 + w_2 w_3$ with respect to all 3 variables and build it with a 2:1 MUX and a 4:1 MUX.

1. (a-i) Expand $f$ on $w_1$: set $w_1=0 \implies \bar{w}_3$; set $w_1=1 \implies w_2 + w_3$. Wire $S=w_1$, `0`=$\bar{w}_3$ (1 NOT), `1`=$w_2+w_3$ (1 OR).

   $$f = \bar{w}_1(\bar{w}_3) + w_1(w_2 + w_3)$$
2. (a-ii) Expand $f$ on $(w_1, w_2)$ for a 4:1 MUX: `00`→$\bar{w}_3$, `01`→$\bar{w}_3$, `10`→$w_3$, `11`→$1$.

   $$D_0=\bar{w}_3,\; D_1=\bar{w}_3,\; D_2=w_3,\; D_3=1$$
3. (b) For majority $g$: expand on $w_1$, $w_2$, and $w_3$ separately.

   $$g = \bar{w}_1(w_2 w_3)+w_1(w_2+w_3) = \bar{w}_2(w_1 w_3)+w_2(w_1+w_3) = \bar{w}_3(w_1 w_2)+w_3(w_1+w_2)$$
4. (b) 2:1 MUX ($S=w_1$): `0`=$w_2 w_3$, `1`=$w_2+w_3$. 4:1 MUX ($S=w_2, w_3$): `00`→$0$, `01`→$w_1$, `10`→$w_1$, `11`→$1$.

   $$D = (0,\, w_1,\, w_1,\, 1)$$

**Answer:** Both functions reduce cleanly via cofactors; 4:1 MUX needs no logic gates (at most one inverter).

## 5.8 Decoders, Minimal 2-Input LUTs & Act 1 Blocks (PS5)

Even before Week 12 slides are posted, **Problem Set 5** uses three key combinational building blocks that are fair game on the final:

- **Binary Decoder + OR gate (PS5 Q1):** an active-high $n$-to-$2^n$ decoder turns each binary input into one active output line $Y_i = m_i$. To implement $f(w_1,w_2,w_3) = \sum m(0,2,3,4,5,7)$, simply feed $w_1, w_2, w_3$ to the decoder and OR outputs $Y_0, Y_2, Y_3, Y_4, Y_5, Y_7$. *(If outputs are active-low, replace the OR gate with a NAND gate!)*
- **Repeated Shannon Expansion → Minterms (PS5 Q4):** expanding $f = \bar{w}_2 + \bar{w}_1\bar{w}_3 + w_1 w_3$ on $w_1$, then $w_2$, then $w_3$ automatically yields all minterms (`0, 1, 2, 3, 5, 7`, i.e., every row except `100` and `110`).
- **Minimal 2-Input LUTs (PS5 Q5) & Act 1 FPGA Block (PS5 Q6):** factor/Shannon-expand until each subfunction depends on $\le 2$ inputs (for 2-LUTs) or matches the 3-MUX Act 1 block (`select = i1+i2`).

**Problem: PS5 Q2, Q5 & Q6: MUX from Truth Table, 2-LUTs & Act 1 Logic Block** (advanced)

(a) **PS5 Q2:** Use a truth table to realize $f = \bar{w}_1\bar{w}_3 + w_2\bar{w}_3 + \bar{w}_1 w_2$ with one 2:1 MUX + gates. (b) **PS5 Q5:** Realize $g = \bar{w}_1\bar{w}_2 + \bar{w}_2\bar{w}_3 + w_1 w_2 w_3$ using the **minimal number of 2-input LUTs** and give each LUT's truth table. (c) **PS5 Q6:** Realize $h = w_1\bar{w}_3 + \bar{w}_1 w_3 + w_2\bar{w}_3 + w_1\bar{w}_2$ using Act 1 logic blocks (no standalone NOT gates!).

<details><summary>Solution</summary>

1. (a) Truth table rows where $f=1$ are `0, 2, 3, 6`. Selecting on $w_1$: when $w_1=0$, $f = \bar{w}_3 + w_2$; when $w_1=1$, $f = w_2\bar{w}_3$.

   $$S=w_1,\quad D_0 = w_2 + \bar{w}_3,\quad D_1 = w_2\bar{w}_3$$
2. (b) Expand $g$ on $w_2$: $g = \bar{w}_2(\bar{w}_1+\bar{w}_3) + w_2(w_1 w_3) = \bar{w}_2\overline{(w_1 w_3)} + w_2(w_1 w_3)$. Let $p = w_1 w_3$ (**LUT 1**: `0001`), then $g = \overline{w_2 \oplus p}$ (**LUT 2**: `1001`). Only **2 two-input LUTs**!

   $$p = w_1 w_3\;(0001),\qquad g = \overline{w_2\oplus p}\;(1001)$$
3. (c) $h = \sum m(1,2,3,4,5,6) = \bar{w}_1(w_2+w_3) + w_1(\bar{w}_2+\bar{w}_3)$. Use Act 1 **Block 1** as an inverter for $\bar{w}_3$ (`i1=0, i2=w3, i3=0, i4=1, i6=0, i7=0`). On **Block 2**, set `i1=0, i2=w1` (select=$w_1$); top MUX (`i3=w2, i4=w3, i5=1`) gives $w_2+w_3$; bottom MUX (`i6=w2, i7=1, i8=NOT w3`) gives $\bar{w}_2+\bar{w}_3$.

   $$h = \bar{w}_1(w_2+w_3) + w_1(\bar{w}_2+\bar{w}_3) \;\text{(2 Act 1 blocks)}$$

**Answer:** (a) 2:1 MUX with D₀ = w₂+w̄₃, D₁ = w₂w̄₃; (b) 2 two-input LUTs (AND + XNOR); (c) 2 Act 1 blocks.

</details>
