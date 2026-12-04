# Final Exam Practice Problems

> **ELEC 271 Final Exam Practice Set (Exam-Style)**
> - **Scope:** Weeks 1–12 (**Problem Sets 1–5 only**, **NO VHDL**). Closed book with the official Final Formula Sheet.
> - **How to use this:** **Part A** covers the updated Fall 2025 Final Exam and core PS3–PS5 problems; **Part B** adds custom exam-style problems written in your professor's exact format to test every topic not on F25's sheet.
> - **Solve every part on paper first**, then open *Solution* to check your steps, K-map groupings, carries, and cost counts.

| Exam Topic | Questions | Total Marks |
|---|---|---|
| 1 · Number Conversions & Signed 2's Complement | Q2, Q4 | 13 |
| 2 · Boolean Proofs, Canonical Forms & Timing | Q11 | 7 |
| 3 · CMOS, Noise Margins, PLDs & Delay | Q3, Q12 | 13 |
| 4 · K-Maps, Multi-Output, Factoring & Multilevel NAND/NOR | Q1, Q7, Q8 | 21 |
| 5 · Adders, Overflow & Carry-Lookahead | Q4, Q9 | 16 |
| 6 · MUXes, Shannon's Expansion, Shifters, Decoders & LUTs | Q5, Q6, Q10 | 20 |

> **Full Timed Mock Final (50 marks · 90 minutes):** Do **Q1 [5], Q2 [5], Q3 [6], Q4 [8], Q5 [10], Q6 [4], Q7 [6], Q9 [6]** straight through using only the official `ELEC 271 FInal Formula Sheet.pdf` and a basic calculator.

# Part A · Past Final Exam & Core Problem-Set Questions

## Question 1 · Optimized Logic Functions (K-Map POS) [5 marks]

*From Fall 2025 Final Q1 & PS3 Q2.*

Using a Karnaugh map formatted like the official Formula Sheet ($x_1 x_2$ across the top columns `00, 01, 11, 10`, $x_3 x_4$ down the side rows `00, 01, 11, 10`), find the **minimum-cost POS** form for:
$$f(x_1,x_2,x_3,x_4) = \sum m(0,2,8,9,10,15) + D(1,3,6,7)$$
Clearly identify all prime implicants (of zeros) and state which ones are essential.

<details><summary>Solution · Question 1</summary>

1. **Identify required `0` cells:** all indices not in $\{0,2,8,9,10,15\}\cup\{1,3,6,7\}$ are **$M_4, M_5, M_{11}, M_{12}, M_{13}, M_{14}$**.
2. **Form maximal zero-groups** (allowed to absorb `d`s at $1,3,6,7$):
   - **Group 1:** $\{4, 5, 12, 13\}$ ($x_2=1, x_3=0$) $\to (\bar{x}_2 + x_3)$ *(Essential: uniquely covers $M_5$ and $M_{13}$)*.
   - **Group 2:** $\{4, 6, 12, 14\}$ ($x_2=1, x_4=0$, using $d_6$) $\to (\bar{x}_2 + x_4)$ *(Essential: uniquely covers $M_{14}$)*.
   - **Group 3:** $\{3, 11\}$ ($x_2=0, x_3=1, x_4=1$, using $d_3$) $\to (x_2 + \bar{x}_3 + \bar{x}_4)$ *(Essential: uniquely covers $M_{11}$)*.

```digital
{"kind":"kmap","title":"Q1 Solution: Minimum POS (zeros)","variables":["x1","x2","x3","x4"],"ones":[0,2,8,9,10,15],"dont_cares":[1,3,6,7],"target":0,"groups":[{"cells":[4,5,12,13],"label":"NOT x2 + x3 (covers 5,13)"},{"cells":[4,6,12,14],"label":"NOT x2 + x4 (covers 14)"},{"cells":[3,11],"label":"x2 + NOT x3 + NOT x4 (covers 11)"}]}
```

3. **Answer:** $f = (\bar{x}_2 + x_3)(\bar{x}_2 + x_4)(x_2 + \bar{x}_3 + \bar{x}_4)$. All three prime implicants are essential.

</details>

## Question 2 · Number Representation & Signed Encoding [5 marks]

*From Fall 2025 Final Q2 & PS4 Q3.*

**(a) [3]** Complete the 8-bit unsigned conversion table:

| Decimal | Binary (8-bit) | Hexadecimal |
|---|---|---|
| | `01010111` | |
| `37` | | |
| | | `2F` |

**(b) [2]** Convert $-95_{10}$ into a **12-bit signed number** in (i) Sign-and-Magnitude, (ii) 1's Complement, and (iii) 2's Complement.

<details><summary>Solution · Question 2</summary>

**(a) Unsigned table:**
- Row 1 (`01010111`₂): nibbles `0101` (`5`) and `0111` (`7`) $\implies$ Hex = **`57`**, Decimal = $5(16)+7 = \mathbf{87}$.
- Row 2 (`37`₁₀): $37 = 32 + 4 + 1 = \mathbf{00100101}_2$; nibbles `0010` (`2`), `0101` (`5`) $\implies$ Hex = **`25`**.
- Row 3 (`2F`₁₆): `2` = `0010`, `F` = `1111` $\implies$ Binary = **`00101111`**; Decimal = $2(16)+15 = \mathbf{47}$.

**(b) $-95_{10}$ at 12 bits:**
- First write $+95 = 64+16+8+4+2+1 = (0000\,0101\,1111)_2$.
- (i) **Sign-and-Magnitude** (flip only MSB): **`100001011111`**.
- (ii) **1's Complement** (flip all 12 bits): **`111110100000`**.
- (iii) **2's Complement** (add 1 to 1's comp): **`111110100001`**.

</details>

## Question 3 · Implementation Technology (CMOS Analysis) [6 marks]

*From Fall 2025 Final Q5.*

For the CMOS circuit below ($T_1, T_2$ are parallel PMOS controlled by $x_1, x_2$; $T_3, T_4$ are series NMOS controlled by $x_1, x_2$):
**(a) [3]** Identify the logic function $f(x_1, x_2)$ implemented by the circuit.
**(b) [3]** Fill in `on` or `off` for each transistor $T_1, T_2, T_3, T_4$ and the output $f$ across all four rows.

```digital
{"kind":"cmos","title":"Q3: CMOS gate","pdn":{"series":[{"gate":"x1"},{"gate":"x2"}]}}
```

<details><summary>Solution · Question 3</summary>

**(a)** Both NMOS $T_3$ and $T_4$ must conduct to pull $f$ down to `Gnd`, which happens only when $x_1=1$ and $x_2=1$. Thus $\bar{f} = x_1 x_2$, so **$f = \overline{x_1 x_2}$** (2-input NAND).

**(b)** PMOS ($T_1, T_2$) is `on` when gate $= 0$; NMOS ($T_3, T_4$) is `on` when gate $= 1$:

| $x_1$ | $x_2$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $f$ |
|---|---|---|---|---|---|---|
| 0 | 0 | `on` | `on` | `off` | `off` | `1` |
| 0 | 1 | `on` | `off` | `off` | `on` | `1` |
| 1 | 0 | `off` | `on` | `on` | `off` | `1` |
| 1 | 1 | `off` | `off` | `on` | `on` | `0` |

</details>

## Question 4 · 4-Bit Adder–Subtractor, Carry & Overflow [8 marks]

*From Fall 2025 Final Q6.*

The standard 4-bit 2's complement adder–subtractor ($B_i \oplus M$ into each FA, $c_0 = M$, $C = c_4$, $V = c_4 \oplus c_3$) has inputs $(M, A, B)$ below. Determine the 4-bit **Sum**, carry **$C$**, and overflow **$V$** for each case:
- **(a)** $M=0,\; A=0111,\; B=0110$
- **(b)** $M=0,\; A=1000,\; B=1001$
- **(c)** $M=1,\; A=1100,\; B=1000$
- **(d)** $M=1,\; A=0101,\; B=1010$
- **(e)** $M=1,\; A=0000,\; B=0001$

<details><summary>Solution · Question 4</summary>

| Case | Effective Addition ($A + (B\oplus M) + M$) | Carries $(c_4, c_3)$ | Sum | $C$ ($c_4$) | $V$ ($c_4\oplus c_3$) | Decimal Check |
|---|---|---|---|---|---|---|
| (a) | `0111 + 0110 + 0 = 0 1101` | `(0, 1)` | **`1101`** | **`0`** | **`1`** | $+7+6=+13 > 7$ (overflow) |
| (b) | `1000 + 1001 + 0 = 1 0001` | `(1, 0)` | **`0001`** | **`1`** | **`1`** | $-8-7=-15 < -8$ (overflow) |
| (c) | `1100 + 0111 + 1 = 1 0100` | `(1, 1)` | **`0100`** | **`1`** | **`0`** | $-4-(-8) = +4$ (valid) |
| (d) | `0101 + 0101 + 1 = 0 1011` | `(0, 1)` | **`1011`** | **`0`** | **`1`** | $+5-(-6)=+11 > 7$ (overflow) |
| (e) | `0000 + 1110 + 1 = 0 1111` | `(0, 0)` | **`1111`** | **`0`** | **`0`** | $0 - 1 = -1$ (valid) |

</details>

## Question 5 · Shannon's Expansion & MUX Synthesis [10 marks]

*From Fall 2025 Final Q4.*

For the 3-input majority function $f(w_1,w_2,w_3) = w_1 w_2 + w_1 w_3 + w_2 w_3$ (complemented inputs available):
**(a) [4]** Use Shannon's expansion with respect to **all three** inputs ($w_1$, $w_2$, and $w_3$ individually).
**(b) [4]** Draw/specify the circuit using a **2-to-1 MUX** and any necessary gates.
**(c) [2]** Realize $f$ using a **4-to-1 MUX** with $(w_2, w_3)$ as select lines.

<details><summary>Solution · Question 5</summary>

**(a)** Set each variable to `0` and `1` in turn:
- $f = \bar{w}_1(w_2 w_3) + w_1(w_2 + w_3)$
- $f = \bar{w}_2(w_1 w_3) + w_2(w_1 + w_3)$
- $f = \bar{w}_3(w_1 w_2) + w_3(w_1 + w_2)$

**(b)** Choosing $S = w_1$: data pin `0` gets $w_2 w_3$ (1 AND gate), data pin `1` gets $w_2 + w_3$ (1 OR gate):

```digital
{"kind":"circuit","title":"Q5(b): Majority via 2:1 MUX","nodes":[{"id":"w2","gate":"INPUT","x":70,"y":90},{"id":"w3","gate":"INPUT","x":70,"y":180},{"id":"w1","gate":"INPUT","x":70,"y":270},{"id":"AND1","gate":"AND","x":240,"y":95},{"id":"OR1","gate":"OR","x":240,"y":175},{"id":"MUX1","gate":"MUX","x":450,"y":150},{"id":"f","gate":"OUTPUT","x":630,"y":150}],"wires":[{"start":"w2.out","end":"AND1.0"},{"start":"w3.out","end":"AND1.1","via":[[150,180],[150,105]]},{"start":"w2.out","end":"OR1.0","via":[[130,90],[130,165]]},{"start":"w3.out","end":"OR1.1"},{"start":"AND1.out","end":"MUX1.0"},{"start":"OR1.out","end":"MUX1.1"},{"start":"w1.out","end":"MUX1.2","via":[[340,270],[340,170]]},{"start":"MUX1.out","end":"f.0"}]}
```

**(c)** Expanding on $(w_2, w_3)$: $f = \bar{w}_2\bar{w}_3(0) + \bar{w}_2 w_3(w_1) + w_2\bar{w}_3(w_1) + w_2 w_3(1)$. Connect **`0, w1, w1, 1`** to pins `00, 01, 10, 11`.

</details>

## Question 6 · Shifter Design with Multiplexers [4 marks]

*From Fall 2025 Final Q3 & PS5 Q10.*

**(a) [3]** Design a 4-bit right-shift circuit using **2-to-1 MUXes** with input $W = w_3 w_2 w_1 w_0$, control `Shift`, outputs $Y = y_3 y_2 y_1 y_0$, and extra output $k$: when `Shift = 1`, $y_3=0, y_2=w_3, y_1=w_2, y_0=w_1, k=w_0$; when `Shift = 0`, $Y = W$ and $k = 0$.
**(b) [1]** How does the circuit change for **PS5 Q10** (4-bit bidirectional shifter with `Right` and `Left` controls, where `Right=Left=1` never occurs)?

<details><summary>Solution · Question 6</summary>

**(a)** Use **five 2-to-1 MUXes** all sharing select `S = Shift`:
- $y_3$: `0`=$w_3$, `1`=$0$
- $y_2$: `0`=$w_2$, `1`=$w_3$
- $y_1$: `0`=$w_1$, `1`=$w_2$
- $y_0$: `0`=$w_0$, `1`=$w_1$
- $k$: `0`=$0$, `1`=$w_0$

**(b)** Replace the four bit MUXes with **four 4-to-1 MUXes** driven by select `(Left, Right)`: pin `00` = $w_i$ (hold), pin `01` = $w_{i+1}$ (right shift, `0` at $y_3$), pin `10` = $w_{i-1}$ (left shift, `0` at $y_0$), pin `11` = don't-care.

</details>

# Part B · Custom Exam-Style Final Questions

## Question 7 · Multiple-Output K-Map Optimization & Cost [6 marks]

*Custom exam question (PS3 Q5 style).*

A two-output combinational circuit implements:
$$f_1(x_1,x_2,x_3,x_4) = \sum m(1,3,5,7,12,14) + D(9,15)$$
$$f_2(x_1,x_2,x_3,x_4) = \sum m(1,5,10,11,12,14) + D(7,15)$$
Assume both true and complemented inputs are available.
**(a) [2]** Find the minimum-cost SOP for $f_1$ and $f_2$ separately and compute the combined cost (`gates + total gate inputs`).
**(b) [4]** Redesign $f_1$ and $f_2$ as a shared two-output circuit and calculate the cost savings.

<details><summary>Solution · Question 7</summary>

**(a) Separate optimization:**
- For $f_1$: group `{1,3,5,7}` ($\bar{x}_1 x_4$) and `{12,14}` ($x_1 x_2\bar{x}_4$). Cost = 2 ANDs + 1 OR ($3$ gates) + $(2+3+2=7)$ inputs = **10**.
- For $f_2$: group `{1,5}` ($\bar{x}_1\bar{x}_3 x_4$), `{10,11}` ($x_1\bar{x}_2 x_3$), and `{12,14}` ($x_1 x_2\bar{x}_4$). Cost = 3 ANDs + 1 OR ($4$ gates) + $(3+3+3+3=12)$ inputs = **16**.
- Total separate cost = $10 + 16 = \mathbf{26}$.

```digital
{"kind":"kmap","title":"Q7: f1 & f2 share x1*x2*NOT(x4)","variables":["x1","x2","x3","x4"],"ones":[1,3,5,7,12,14],"dont_cares":[9,15],"groups":[{"cells":[1,3,5,7],"label":"NOT x1 * x4 (f1)"},{"cells":[12,14],"label":"x1 * x2 * NOT x4 (SHARED!)"}]}
```

**(b) Shared circuit:** The term $P = x_1 x_2\bar{x}_4$ (`12,14`) appears in both! Build $P$ once and feed it to both output OR gates: 4 ANDs + 2 ORs = **6 gates**, inputs = $(2+3+3+3) + (2+3) = \mathbf{16}$. Total shared cost = $6 + 16 = \mathbf{22}$ (**saves 4**).

</details>

## Question 8 · Multilevel Factoring, NAND Conversion & Analysis [8 marks]

*Custom exam question (PS3 Q6, Q7, Q10 & Ch 4 Ex 8.9 style).*

**(a) [4]** Factor $f = x_1\bar{x}_2 x_4 + x_1 x_3 x_4 + \bar{x}_2 x_5 + x_3 x_5$ so every gate has **maximum fan-in 2**, then convert the factored circuit to **2-input NAND gates only** (complemented inputs available).
**(b) [4]** Trace the multilevel NAND–NOR circuit below and simplify $g(x_1, x_2, x_3, x_4)$ to minimum SOP.

```digital
{"kind":"circuit","title":"Q8(b): Multilevel NAND-NOR circuit","nodes":[{"id":"x1","gate":"INPUT","x":70,"y":80},{"id":"x2","gate":"INPUT","x":70,"y":150},{"id":"x3","gate":"INPUT","x":70,"y":230},{"id":"x4","gate":"INPUT","x":70,"y":300},{"id":"N1","gate":"NAND","x":240,"y":115},{"id":"N2","gate":"NAND","x":240,"y":265},{"id":"NO","gate":"NOR","x":430,"y":190},{"id":"G","gate":"OUTPUT","x":600,"y":190,"label":"g"}],"wires":[{"start":"x1.out","end":"N1.0"},{"start":"x2.out","end":"N1.1"},{"start":"x3.out","end":"N2.0"},{"start":"x4.out","end":"N2.1"},{"start":"N1.out","end":"NO.0"},{"start":"N2.out","end":"NO.1"},{"start":"NO.out","end":"G.0"}]}
```

<details><summary>Solution · Question 8</summary>

**(a) Factoring + 2-input NAND conversion:**
1. Factor $(\bar{x}_2 + x_3)$ from all four terms:
   $$f = (x_1 x_4 + x_5)(\bar{x}_2 + x_3)$$
2. Convert to 2-input NANDs:
   - $A = \text{NAND}(x_1, x_4) = \overline{x_1 x_4}$
   - $B = \text{NAND}(A, \bar{x}_5) = \overline{\overline{x_1 x_4}\cdot\bar{x}_5} = x_1 x_4 + x_5$
   - $C = \text{NAND}(x_2, \bar{x}_3) = \overline{x_2\bar{x}_3} = \bar{x}_2 + x_3$
   - $D = \text{NAND}(B, C) = \bar{f}$, then $f = \text{NAND}(D, D)$ (**5 two-input NANDs total**).

**(b) Circuit analysis:**
- $P_1 = \overline{x_1 x_2}$, $P_2 = \overline{x_3 x_4}$.
- Output NOR gives $g = \overline{P_1 + P_2} = \bar{P}_1 \cdot \bar{P}_2 = (x_1 x_2)(x_3 x_4) = \mathbf{x_1 x_2 x_3 x_4}$.

</details>

## Question 9 · 4-Bit Carry-Lookahead Adder (CLA) [8 marks]

*Custom exam question (PS4 Q7–Q8 & Ch 5 Slides 35–43 style).*

A 4-bit **Carry-Lookahead Adder** adds $X = 1011_2$ and $Y = 0110_2$ with carry-in $c_0 = 1$ ($x_0, y_0$ are LSBs).
**(a) [2]** Compute $g_i = x_i y_i$ and $p_i = x_i + y_i$ for $i = 0, 1, 2, 3$.
**(b) [4]** Write the expanded CLA equations for $c_1, c_2, c_3, c_4$, evaluate all four carries, and find the sum $s_3 s_2 s_1 s_0$.
**(c) [2]** Compare the gate delay to compute $c_4$ and $s_3$ in this 4-bit CLA vs. a 4-bit ripple-carry adder (assuming no fan-in constraints).

<details><summary>Solution · Question 9</summary>

**(a)** $X = 1011\;(x_3=1, x_2=0, x_1=1, x_0=1)$, $Y = 0110\;(y_3=0, y_2=1, y_1=1, y_0=0)$:
- $i=0$: $g_0 = 1\cdot 0 = 0,\; p_0 = 1+0 = 1$
- $i=1$: $g_1 = 1\cdot 1 = 1,\; p_1 = 1+1 = 1$
- $i=2$: $g_2 = 0\cdot 1 = 0,\; p_2 = 0+1 = 1$
- $i=3$: $g_3 = 1\cdot 0 = 0,\; p_3 = 1+0 = 1$

**(b)**
- $c_1 = g_0 + p_0 c_0 = 0 + 1(1) = \mathbf{1}$
- $c_2 = g_1 + p_1 g_0 + p_1 p_0 c_0 = 1 + 0 + 1 = \mathbf{1}$
- $c_3 = g_2 + p_2 g_1 + p_2 p_1 g_0 + p_2 p_1 p_0 c_0 = 0 + 1 + 0 + 1 = \mathbf{1}$
- $c_4 = g_3 + p_3 g_2 + p_3 p_2 g_1 + p_3 p_2 p_1 g_0 + p_3 p_2 p_1 p_0 c_0 = \mathbf{1}$
- Sums ($s_i = x_i\oplus y_i\oplus c_i$): $s_0 = 1\oplus 0\oplus 1 = 0$, $s_1 = 1\oplus 1\oplus 1 = 1$, $s_2 = 0\oplus 1\oplus 1 = 0$, $s_3 = 1\oplus 0\oplus 1 = 0$.
- Check: $11 + 6 + 1 = 18 = (1\,0010)_2 \implies c_4=1,\; S=\mathbf{0010}$.

**(c)** **4-bit CLA:** **3 gate delays** for $c_4$ (1 for $g_i/p_i$ + 2 for AND–OR), **4 gate delays** for $s_3$. **4-bit RCA:** $2(4)+1 = \mathbf{9}$ gate delays for $c_4$ (Slide 37).

</details>

## Question 10 · Decoders & Minimal 2-Input LUT Realization [6 marks]

*Custom exam question (PS5 Q1 & Q5 style).*

**(a) [2]** Show how to implement $f(w_1,w_2,w_3) = \sum m(1,2,4,6,7)$ using an active-high **3-to-8 binary decoder** and one logic gate. What output gate is needed if the decoder has **active-low** outputs instead?
**(b) [4]** Realize $h(w_1,w_2,w_3) = \bar{w}_1\bar{w}_2 + \bar{w}_2\bar{w}_3 + w_1 w_2 w_3$ using the **minimal number of 2-input LUTs** and show the 4-bit truth table stored inside each LUT (address order `00, 01, 10, 11`).

<details><summary>Solution · Question 10</summary>

**(a)**
- **Active-high decoder:** connect $w_1, w_2, w_3$ to the decoder inputs and **OR** outputs $Y_1, Y_2, Y_4, Y_6, Y_7$.
- **Active-low decoder:** each output is $\overline{Y}_i = \bar{m}_i$, so replace the OR gate with a **5-input NAND gate** ($\overline{\bar{m}_1\bar{m}_2\bar{m}_4\bar{m}_6\bar{m}_7} = m_1+m_2+m_4+m_6+m_7$).

**(b)** Expand $h$ on $w_2$:
$$h = \bar{w}_2(\bar{w}_1 + \bar{w}_3) + w_2(w_1 w_3) = \bar{w}_2\overline{(w_1 w_3)} + w_2(w_1 w_3) = \overline{w_2 \oplus (w_1 w_3)}$$
- **LUT 1** (inputs $w_1, w_3$): computes $g = w_1 w_3$ $\implies$ truth table **`0, 0, 0, 1`**.
- **LUT 2** (inputs $w_2, g$): computes $h = \overline{w_2 \oplus g}$ (XNOR) $\implies$ truth table **`1, 0, 0, 1`**.
- Minimal count = **2 two-input LUTs**.

</details>

## Question 11 · Boolean Proof Trap, Canonical Forms & Timing [7 marks]

*Custom exam question (PS2 & Section 2 style).*

**(a) [3]** Prove or disprove: $f = x_1\bar{x}_2 + \bar{x}_1 x_3 + x_2 x_3$ equals $g = x_1\bar{x}_2 + \bar{x}_1 x_3$.
**(b) [2]** Write the canonical SOP ($\sum m$) and canonical POS ($\prod M$) of $g(x_1, x_2, x_3)$.
**(c) [2]** Given waveforms $x_1 = 00110011$, $x_2 = 01010101$, $x_3 = 00001111$ over 8 equal intervals, write the 8-sample output waveform string for $g$.

<details><summary>Solution · Question 11</summary>

**(a)** Try expanding $x_2 x_3 = (x_1+\bar{x}_1)x_2 x_3$: $x_1\bar{x}_2 + x_1 x_2 x_3 = x_1(\bar{x}_2 + x_3) = x_1\bar{x}_2 + x_1 x_3$, which leaves an extra $x_1 x_3$ term! Testing $(x_1, x_2, x_3) = (1, 1, 1)$ gives $f(1,1,1)=1$ whereas $g(1,1,1)=0$, so **$f \neq g$**. *(Why: the consensus term for $x_1\bar{x}_2 + \bar{x}_1 x_3$ is $\bar{x}_2 x_3$, not $x_2 x_3$.)*

**(b)** $g = x_1\bar{x}_2 + \bar{x}_1 x_3$ equals `1` on rows `001, 011, 100, 101`: $\sum m(1, 3, 4, 5) = \prod M(0, 2, 6, 7)$.

**(c)** At the 8 intervals $(000, 010, 100, 110, 001, 011, 101, 111)$, $g$ evaluates to **`00101110`**.

</details>

## Question 12 · Noise Margins, PLDs, Fan-In/Out & Tri-State Buffers [7 marks]

*Custom exam question (Section 3 complete chapter style).*

**(a) [2]** A logic family has $V_{OH}=4.6\,\text{V}$, $V_{IH}=3.3\,\text{V}$, $V_{IL}=1.4\,\text{V}$, and $V_{OL}=0.2\,\text{V}$. Calculate $NM_H$ and $NM_L$.
**(b) [2]** Compare a **PLA**, a **PAL**, and an **FPGA LUT** in terms of how they implement logic functions.
**(c) [3]** Why does high **fan-in** degrade both speed and $V_{OL}$, and how do two **tri-state buffers** implement a 2-to-1 MUX?

<details><summary>Solution · Question 12</summary>

**(a)** $NM_H = V_{OH} - V_{IH} = 4.6 - 3.3 = \mathbf{1.3\,\text{V}}$; $NM_L = V_{IL} - V_{OL} = 1.4 - 0.2 = \mathbf{1.2\,\text{V}}$.

**(b)** A **PLA** has programmable AND and programmable OR planes; a **PAL** has a programmable AND plane with fixed OR gates (cheaper and faster, less flexible); an **FPGA** uses **LUTs** (SRAM cells storing a $2^k$-row truth table selected by a MUX) instead of AND/OR planes.

**(c)** A $K$-input gate places $K$ transistors in series, raising resistance and capacitance (slower propagation delay) and increasing the voltage drop across the pull-down path (higher $V_{OL}$, lower noise margin). Two tri-state buffers sharing a single output wire—one enabled by $s$ (driving $w_1$) and the other by $\bar{s}$ (driving $w_0$)—ensure one driver controls the wire while the other stays in high-impedance $Z$.

</details>
