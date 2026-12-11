# 07 · Muxes, Shannon, Decoders — Final (Section 6)

**Final exam, Section 6.** Fall 2025 had **Q3 [4 marks]** (a shifter from 2-to-1 muxes) and **Q4 [12 marks]** (Shannon's expansion → 2-to-1 mux → 4-to-1 mux). That's 16 marks, the biggest chunk of the exam. **About 2 hours.** Not tested: VHDL, ROM, SRAM/DRAM cells.

| Section | What the exam asks | Time |
|---|---|---|
| 1. Multiplexers | How a mux works; build $f$ from a mux (lecture, PS5 Q2) | 20 min |
| 2. Shannon's expansion | **Fall 2025 Q4**, PS5 Q3–Q5 (on the formula sheet) | 40 min |
| 3. Shifters and mux-based cells | **Fall 2025 Q3**, PS5 Q10, PS5 Q6 | 25 min |
| 4. Decoders and demultiplexers | Implement $f$ with a decoder (PS5 Q1), decoder trees | 15 min |
| 5. Encoders, 7-segment, comparators | Priority encoder table, comparator equations | 15 min |

## 1. Multiplexers

| Mux | Output |
|---|---|
| 2-to-1 (select $s$) | $f=\bar s\,w_0+s\,w_1$ |
| 4-to-1 (selects $s_1s_0$) | $f=\bar s_1\bar s_0w_0+\bar s_1s_0w_1+s_1\bar s_0w_2+s_1s_0w_3$ |
| Bigger | Build from smaller ones: a 4-to-1 = three 2-to-1; a 16-to-1 = five 4-to-1 |

**Build any $f$ with a mux:** put some variables on the **selects**. For each select combination, look at the rows of the truth table and write what $f$ equals there: **0, 1, the remaining variable, or its complement**. A $2^{n-1}$-to-1 mux can make any function of $n$ variables.

**Q1 (lecture).** Lecture: implement $f(A,B,C)=\sum m(0,2,6,7)$ with a 4-to-1 mux, selects $A,B$.

<details><summary>Answer</summary>

| $AB$ | rows | $f$ | data input |
|---|---|---|---|
| 00 | $m_0{=}1$, $m_1{=}0$ | $\bar C$ | $w_0=\bar C$ |
| 01 | $m_2{=}1$, $m_3{=}0$ | $\bar C$ | $w_1=\bar C$ |
| 10 | $m_4{=}0$, $m_5{=}0$ | 0 | $w_2=0$ |
| 11 | $m_6{=}1$, $m_7{=}1$ | 1 | $w_3=1$ |

$f=\bar A\bar B(\bar C)+\bar AB(\bar C)+A\bar B(0)+AB(1)$

</details>

**Q2.** Implement $f=w_1\oplus w_2$ with one 2-to-1 mux.

<details><summary>Answer</summary>

Select $w_1$: when $w_1=0$, $f=w_2$; when $w_1=1$, $f=\bar w_2$. So $w_0=w_2$, $w_1$-input $=\bar w_2$.

</details>

**Q3 (PS5 Q2).** Use the truth table to build $f=\bar w_1\bar w_3+\bar w_2w_3+\bar w_1w_2$ from one 2-to-1 mux and any other gates.

<details><summary>PS5 Q2: answer</summary>

Truth table ($w_1w_2w_3$ = 000…111): 1 1 1 1 0 1 0 0.

Top half ($w_1=0$): all 1s → $f=1$. Bottom half ($w_1=1$): only 101 → $f=\bar w_2w_3$.

**Mux with select $w_1$:** data 0 = **1**, data 1 = $\bar w_2w_3$ (one AND gate).

</details>

## 2. Shannon's expansion

$$f=\bar w_1\,f_{\bar w_1}+w_1\,f_{w_1}\qquad f_{\bar w_1}=f(0,w_2,\ldots),\; f_{w_1}=f(1,w_2,\ldots)$$

1. **Cofactor:** set the chosen variable to 0 everywhere in $f$ and simplify → $f_{\bar w}$. Set it to 1 → $f_w$.
2. Write $f=\bar w\,f_{\bar w}+w\,f_w$.
3. **2-to-1 mux:** select = $w$, data 0 = $f_{\bar w}$, data 1 = $f_w$ (build the cofactors with gates).
4. **4-to-1 mux:** expand on two variables → four cofactors, each must be 0, 1, a variable or its complement.
5. Pick the variable that makes the cofactors **simplest** (try each; the exam may ask for all of them).

**Q4 (Fall 2025 final Q4, 12 marks).** For $f(w_1,w_2,w_3)=w_1w_2+w_1w_3+w_2w_3$: (a) Use Shannon's expansion with respect to **each** of $w_1$, $w_2$, $w_3$. [4] (b) Realize $f$ with a 2-to-1 mux and other gates. [4] (c) Realize $f$ with a 4-to-1 mux. [4] (Complemented inputs are available.)

<details><summary>Fall 2025 Q4: answer</summary>

**(a)** Set $w_1=0$: $f=w_2w_3$. Set $w_1=1$: $f=w_2+w_3+w_2w_3=w_2+w_3$. The function is symmetric, so all three look alike:

$$f=\bar w_1(w_2w_3)+w_1(w_2+w_3)$$

$$f=\bar w_2(w_1w_3)+w_2(w_1+w_3)$$

$$f=\bar w_3(w_1w_2)+w_3(w_1+w_2)$$

**(b)** Use the first one: select $w_1$, data 0 = AND($w_2,w_3$), data 1 = OR($w_2,w_3$).

```digital
{"kind":"circuit","title":"f with one 2-to-1 mux (select w1)","nodes":[{"id":"a2","gate":"INPUT","x":80,"y":80,"label":"w2"},{"id":"a3","gate":"INPUT","x":80,"y":170,"label":"w3"},{"id":"w1","gate":"INPUT","x":80,"y":300,"label":"w1"},{"id":"AND","gate":"AND","x":280,"y":100},{"id":"OR","gate":"OR","x":280,"y":200},{"id":"M","gate":"MUX","x":480,"y":150},{"id":"f","gate":"OUTPUT","x":680,"y":150,"label":"f"}],"wires":[{"start":"a2.out","end":"AND.0"},{"start":"a3.out","end":"AND.1"},{"start":"a2.out","end":"OR.0"},{"start":"a3.out","end":"OR.1"},{"start":"AND.out","end":"M.0"},{"start":"OR.out","end":"M.1"},{"start":"w1.out","end":"M.2"},{"start":"M.out","end":"f.0"}]}
```

**(c)** Selects $w_2w_3$; read $f$ for each combination:

| $w_2w_3$ | $f$ | data input |
|---|---|---|
| 00 | $0$ | 0 |
| 01 | $w_1$ | $w_1$ |
| 10 | $w_1$ | $w_1$ |
| 11 | $1$ | 1 |

$$f=\bar w_2\bar w_3(0)+\bar w_2w_3(w_1)+w_2\bar w_3(w_1)+w_2w_3(1)$$

Matches the exam key.

</details>

**Q5 (lecture).** Lecture: $f=\bar w_1\bar w_3+w_1w_2+w_1w_3$. Expand on $w_1$ and build it with a 2-to-1 mux.

<details><summary>Answer</summary>

$w_1=0$: $f=\bar w_3$. $w_1=1$: $f=w_2+w_3$.

$$f=\bar w_1(\bar w_3)+w_1(w_2+w_3)$$

Mux select $w_1$: data 0 = $\bar w_3$, data 1 = OR($w_2,w_3$).

</details>

**Q6 (PS5 Q3).** For $f(w_1,w_2,w_3)=\sum m(0,4,6,7)$, use Shannon's expansion to build $f$ from a 2-to-1 mux and any other gates.

<details><summary>PS5 Q3: answer</summary>

Try each variable and keep the simplest:

- On $w_1$: $f=\bar w_1(\bar w_2\bar w_3)+w_1(w_2+\bar w_3)$ (needs 2 gates)
- On $w_2$: rows with $w_2=0$ are 000, 001, 100, 101 → 1 0 1 0 → $\bar w_3$. Rows with $w_2=1$: 010, 011, 110, 111 → 0 0 1 1 → $w_1$.

$$f=\bar w_2\,\bar w_3+w_2\,w_1$$

**Mux with select $w_2$: data 0 = $\bar w_3$, data 1 = $w_1$. No extra gates.**

</details>

**Q7 (PS5 Q4).** For $f=\bar w_2+w_1\bar w_3+w_1w_3$, use repeated Shannon expansion to find the minterms.

<details><summary>PS5 Q4: answer</summary>

On $w_1$: $f=\bar w_1(\bar w_2)+w_1(1)$.

On $w_2$ inside each: $\bar w_1(\bar w_2\cdot1+w_2\cdot0)+w_1(\bar w_2\cdot1+w_2\cdot1)=\bar w_1\bar w_2+w_1\bar w_2+w_1w_2$.

On $w_3$: each term becomes two minterms ($\bar w_3$ and $w_3$):

$$f=\sum m(0,1,4,5,6,7)$$

</details>

**Q8 (PS5 Q5).** Give a circuit for $f=\bar w_1\bar w_2+\bar w_2\bar w_3+w_1w_2w_3$ with the **minimum number of 2-input LUTs**. Show each LUT's table.

<details><summary>PS5 Q5: answer</summary>

Expand on $w_2$: $f_{\bar w_2}=\bar w_1+\bar w_3=\overline{w_1w_3}$ and $f_{w_2}=w_1w_3$. Let $g=w_1w_3$:

$$f=\bar w_2\,\bar g+w_2\,g=w_2\odot g$$

**Two LUTs** (rows 00, 01, 10, 11):

| LUT | Inputs | Stored | Does |
|---|---|---|---|
| 1 | $w_1,w_3$ | 0 0 0 1 | $g=w_1w_3$ |
| 2 | $w_2,g$ | 1 0 0 1 | XNOR → $f$ |

</details>

## 3. Shifters and mux-based logic cells

**Shifter rule:** one mux per output bit. Each data input is the bit that output should take for that control value. Bits shifted in from outside are **0**.

**Q9 (Fall 2025 final Q3, 4 marks).** Design a circuit that shifts $W=w_3w_2w_1w_0$ one bit to the **right** when $Shift=1$: $y_3=0$, $y_2=w_3$, $y_1=w_2$, $y_0=w_1$, $k=w_0$. If $Shift=0$, $Y=W$ (and $k=0$).

<details><summary>Fall 2025 Q3: answer</summary>

Five 2-to-1 muxes, all with select $Shift$ (data 0 = no shift, data 1 = shifted):

| Output | data 0 ($Shift=0$) | data 1 ($Shift=1$) |
|---|---|---|
| $y_3$ | $w_3$ | 0 |
| $y_2$ | $w_2$ | $w_3$ |
| $y_1$ | $w_1$ | $w_2$ |
| $y_0$ | $w_0$ | $w_1$ |
| $k$ | 0 | $w_0$ |

On paper: draw the five muxes side by side, $Shift$ into every select, and wire each data input from this table.

</details>

**Q10 (PS5 Q10).** Design a 4-bit shifter: shift right one bit when $Right=1$, left one bit when $Left=1$, no shift when both are 0 ($Right=Left=1$ never happens).

<details><summary>PS5 Q10: answer</summary>

One **4-to-1 mux per output**, selects $(Right, Left)$: 00 → no shift, 01 → left, 10 → right, 11 → don't care.

| Output | 00 | 01 (Left) | 10 (Right) |
|---|---|---|---|
| $y_3$ | $w_3$ | $w_2$ | 0 |
| $y_2$ | $w_2$ | $w_1$ | $w_3$ |
| $y_1$ | $w_1$ | $w_0$ | $w_2$ |
| $y_0$ | $w_0$ | 0 | $w_1$ |

</details>

**Q11 (PS5 Q6).** Act 1 logic block: $i_1,i_2$ → OR gate → select of a final 2-to-1 mux. Its data 0 comes from an upper mux (data $i_3,i_4$, select $i_5$) and data 1 from a lower mux (data $i_6,i_7$, select $i_8$). Realize $f=w_1w_3+\bar w_1w_3+\bar w_2w_3+w_1\bar w_2$ (no NOT gates available).

<details><summary>PS5 Q6: answer</summary>

Simplify: $w_1w_3+\bar w_1w_3=w_3$, which absorbs $\bar w_2w_3$:

$$f=w_3+w_1\bar w_2$$

- OR: $i_1=w_3$, $i_2=0$ → final select $=w_3$.
- $w_3=1$ → $f=1$: lower mux $i_6=i_7=1$ (any $i_8$).
- $w_3=0$ → $f=w_1\bar w_2$: upper mux with select $i_5=w_2$, data $i_3=w_1$ (when $w_2=0$), $i_4=0$ (when $w_2=1$). This makes $\bar w_2$ without a NOT gate.

(Assumes each mux passes its first data input when its select is 0.)

</details>

## 4. Decoders and demultiplexers

- **$n$-to-$2^n$ decoder:** $n$ inputs, $2^n$ outputs, plus enable $En$. When $En=1$, exactly one output is 1: the one whose number equals the input (**one-hot**). When $En=0$, all outputs are 0.
- Each output is one **minterm**: $y_i=En\cdot m_i$. So **any function = decoder + an OR of its minterm outputs**.
- **Decoder tree:** 3-to-8 = two 2-to-4 decoders; $w_2$ enables the top one when 0 (through a NOT) and the bottom one when 1. 4-to-16 = **five** 2-to-4 decoders (one in front drives the four enables).
- **Demultiplexer** (1-to-$n$): a decoder with $En$ used as the data input; the select inputs choose which output gets it.
- A 4-to-1 mux can be built from a 2-to-4 decoder + AND–OR (or tri-state buffers).

**Q12 (PS5 Q1).** Show how $f(w_1,w_2,w_3)=\sum m(0,2,3,4,5,7)$ is built from a 3-to-8 decoder and an OR gate.

<details><summary>PS5 Q1: answer</summary>

Connect $w_1w_2w_3$ to the decoder (MSB $w_1$), $En=1$. OR the outputs of the minterms:

$$f=y_0+y_2+y_3+y_4+y_5+y_7$$

(Equivalent: $f=\overline{y_1+y_6}$, a NOR of the two missing ones.)

</details>

**Q13.** Write the truth table of a 2-to-4 decoder with enable.

<details><summary>Answer</summary>

| $En$ | $w_1$ | $w_0$ | $y_0$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 |
| 0 | x | x | 0 | 0 | 0 | 0 |

</details>

**Q14.** How many 2-to-4 decoders make a 4-to-16 decoder? A 3-to-8 decoder?

<details><summary>Answer</summary>

4-to-16: **five** (1 front + 4 outputs). 3-to-8: **two** ($w_2$ picks which is enabled).

</details>

## 5. Encoders, 7-segment, comparators

- **Binary encoder** ($2^n$-to-$n$): the opposite of a decoder. Exactly one input is 1; the output is its number. 4-to-2: $y_1=w_2+w_3$, $y_0=w_1+w_3$.
- **Priority encoder:** several inputs may be 1; the output is the **highest-priority** one ($w_3$ highest). $z=0$ means no input is 1.

| $w_3$ | $w_2$ | $w_1$ | $w_0$ | $y_1$ | $y_0$ | $z$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | d | d | 0 |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | x | 0 | 1 | 1 |
| 0 | 1 | x | x | 1 | 0 | 1 |
| 1 | x | x | x | 1 | 1 | 1 |

$$y_1=w_3+w_2\qquad y_0=w_3+\bar w_2w_1\qquad z=w_0+w_1+w_2+w_3$$

**BCD-to-7-segment converter:** 4 inputs (a digit 0–9) → 7 outputs $a$–$g$, one per segment; inputs 10–15 are don't-cares. Each segment is its own 4-variable K-map problem.

| Digit | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 4 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 5 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 6 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 7 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

**Comparator** ($A$ vs $B$, 4 bits): let $i_k=a_k\odot b_k$ (bit $k$ equal).

$$A{=}B:\; i_3i_2i_1i_0\qquad A{>}B:\; a_3\bar b_3+i_3a_2\bar b_2+i_3i_2a_1\bar b_1+i_3i_2i_1a_0\bar b_0\qquad A{<}B=\overline{(A{=}B)+(A{>}B)}$$

In words: scan from the MSB; the **first** bit where they differ decides.

**Q15.** A priority encoder has $w_3w_2w_1w_0=0110$. What are $y_1y_0$ and $z$?

<details><summary>Answer</summary>

Highest input that is 1 is $w_2$ → $y_1y_0=10$, $z=1$.

</details>

**Q16.** Compare $A=1011$ and $B=1001$ with the comparator equations.

<details><summary>Answer</summary>

$i_3=1$, $i_2=1$; bit 1: $a_1=1$, $b_1=0$ → the term $i_3i_2a_1\bar b_1=1$ → **$A>B$**. (11 > 9.)

</details>

**Q17.** Use the segment table: write the minterms for segment $e$ with don't-cares for 10–15.

<details><summary>Answer</summary>

$e=1$ for digits 0, 2, 6, 8: $e=\sum m(0,2,6,8)+D(10,11,12,13,14,15)$. (K-map: $e=\bar w_2\bar w_0+w_1\bar w_0$ with $w_3w_2w_1w_0$ as the inputs.)

</details>

## ★ Checklist

- Write a 2-to-1 and 4-to-1 mux equation; build $f$ from a mux by reading the truth table per select value.
- Do Shannon on any variable, then draw the 2-to-1 and 4-to-1 versions (Fall 2025 Q4).
- Draw a shifter with one mux per output bit (Fall 2025 Q3).
- Implement $f$ = decoder + OR; build bigger decoders from 2-to-4s.
- Fill a priority encoder table; use the comparator equations.
