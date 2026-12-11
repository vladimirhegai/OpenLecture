# 07 · Muxes, Shannon, Decoders — Final (Section 6)

Do the two past-final designs first: **Shannon expansion and mux wiring (Q4, 12 marks)** and **the right shifter (Q3, 4 marks)**. Then use the PS5 problems to practise picking selects, wiring a decoder and using LUTs.

## Worked exam question · Shannon expansion and mux wiring

A **mux** picks one data input. A 2-to-1 mux outputs $D_0$ when its select $s=0$ and $D_1$ when $s=1$. Shannon expansion gives you those two data inputs by plugging in $s=0$ and $s=1$.

$$
f=\bar s\,f|_{s=0}+s\,f|_{s=1}
$$

**Fall 2025 Q4.** For $f=w_1w_2+w_1w_3+w_2w_3$, expand about each variable. Then implement it with a 2-to-1 mux and with a 4-to-1 mux.

**1. Plug in the select value.** Set $w_1=0$: the terms with $w_1$ vanish, so only $w_2w_3$ is left. Set $w_1=1$: you get $w_2+w_3+w_2w_3=w_2+w_3$. The last term is already covered by the OR.

| Select | Data $D_0$ from setting select to 0 | Data $D_1$ from setting select to 1 |
|---|---|---|
| $w_1$ | $w_2w_3$ | $w_2+w_3$ |
| $w_2$ | $w_1w_3$ | $w_1+w_3$ |
| $w_3$ | $w_1w_2$ | $w_1+w_2$ |

**2. Write all three expansions.** Multiply the data-0 expression by the barred select and the data-1 expression by the plain select.

$$
\begin{aligned}
f&=\bar w_1(w_2w_3)+w_1(w_2+w_3)\\
 &=\bar w_2(w_1w_3)+w_2(w_1+w_3)\\
 &=\bar w_3(w_1w_2)+w_3(w_1+w_2)
\end{aligned}
$$

**3. Wire a 2-to-1 mux.** Pick any row from the table. Using $w_1$, connect AND($w_2,w_3$) to pin 0, OR($w_2,w_3$) to pin 1, and $w_1$ to the select pin.

```digital
{"kind":"circuit","title":"f with one 2-to-1 mux (select w1)","nodes":[{"id":"a2","gate":"INPUT","x":80,"y":80,"label":"w2"},{"id":"a3","gate":"INPUT","x":80,"y":170,"label":"w3"},{"id":"w1","gate":"INPUT","x":80,"y":300,"label":"w1"},{"id":"AND","gate":"AND","x":280,"y":100},{"id":"OR","gate":"OR","x":280,"y":200},{"id":"M","gate":"MUX","x":480,"y":150},{"id":"f","gate":"OUTPUT","x":680,"y":150,"label":"f"}],"wires":[{"start":"a2.out","end":"AND.0"},{"start":"a3.out","end":"AND.1"},{"start":"a2.out","end":"OR.0"},{"start":"a3.out","end":"OR.1"},{"start":"AND.out","end":"M.0"},{"start":"OR.out","end":"M.1"},{"start":"w1.out","end":"M.2"},{"start":"M.out","end":"f.0"}]}
```

**4. Wire a 4-to-1 mux.** Choose two selects. With $w_2$ as the high select bit and $w_3$ as the low select bit, pins $D_0,D_1,D_2,D_3$ correspond to $00,01,10,11$. Substitute both select bits into the original expression. For example, at $01$, $w_1w_2$ and $w_2w_3$ vanish, leaving $w_1w_3=w_1$.

| $w_2w_3$ | Pin | Connect |
|---|---|---|
| 00 | $D_0$ | 0 |
| 01 | $D_1$ | $w_1$ |
| 10 | $D_2$ | $w_1$ |
| 11 | $D_3$ | 1 |

When one variable is left, each data input is one of $0,1,w,\bar w$. Read its two truth-table values in order: $00\to 0$, $11\to 1$, $01\to w$, $10\to\bar w$.

**Try it · Read a truth table into a mux (PS5 Q2).** Use the truth table to build $f=\bar w_1\bar w_3+\bar w_2w_3+\bar w_1w_2$ from one 2-to-1 mux and any other gates.

<details><summary>Solution</summary>

Truth table ($w_1w_2w_3$ = 000…111): 1 1 1 1 0 1 0 0.

Top half ($w_1=0$): all 1s → $f=1$. Bottom half ($w_1=1$): only 101 → $f=\bar w_2w_3$.

**Mux with select $w_1$:** data 0 = **1**, data 1 = $\bar w_2w_3$ (one AND gate).

</details>

**Try it · Pick the cheaper select (PS5 Q3).** For $f(w_1,w_2,w_3)=\sum m(0,4,6,7)$, use Shannon's expansion to build $f$ from a 2-to-1 mux and any other gates.

<details><summary>Solution</summary>

Compare two possible selects.

- On $w_1$: $f=\bar w_1(\bar w_2\bar w_3)+w_1(w_2+\bar w_3)$ (needs 2 gates)
- On $w_2$: rows with $w_2=0$ are 000, 001, 100, 101 → 1 0 1 0 → $\bar w_3$. Rows with $w_2=1$: 010, 011, 110, 111 → 0 0 1 1 → $w_1$.

$$f=\bar w_2\,\bar w_3+w_2\,w_1$$

**Mux with select $w_2$: data 0 = $\bar w_3$, data 1 = $w_1$. No extra gates.**

</details>

**Try it · Expand to minterms (PS5 Q4).** For $f=\bar w_2+w_1\bar w_3+w_1w_3$, use repeated Shannon expansion to find the minterms.

<details><summary>Solution</summary>

On $w_1$: $f=\bar w_1(\bar w_2)+w_1(1)$.

On $w_2$ inside each: $\bar w_1(\bar w_2\cdot1+w_2\cdot0)+w_1(\bar w_2\cdot1+w_2\cdot1)=\bar w_1\bar w_2+w_1\bar w_2+w_1w_2$.

On $w_3$: each term becomes two minterms ($\bar w_3$ and $w_3$):

$$f=\sum m(0,1,4,5,6,7)$$

</details>

## Worked exam question · Right shifter

**Fall 2025 Q3.** When $Shift=0$, output $Y=W$ and $k=0$. When $Shift=1$, shift $W=w_3w_2w_1w_0$ right by one bit and output the bit that falls off as $k$.

Write the two versions of each output first. For example, $y_2$ takes $w_2$ when you hold and $w_3$ when you shift. So its mux takes $w_2$ on pin 0 and $w_3$ on pin 1. All five muxes share the select $Shift$.

| Output | $D_0$ · hold | $D_1$ · shift right |
|---|---|---|
| $y_3$ | $w_3$ | 0 |
| $y_2$ | $w_2$ | $w_3$ |
| $y_1$ | $w_1$ | $w_2$ |
| $y_0$ | $w_0$ | $w_1$ |
| $k$ | 0 | $w_0$ |

Check with $W=1011$: the hold case gives $Y=1011,\ k=0$ and the shift case gives $Y=0101,\ k=1$.

**Try it · Left and right shifter (PS5 Q10).** Design a 4-bit shifter: shift right one bit when $Right=1$, left one bit when $Left=1$, no shift when both are 0 ($Right=Left=1$ never happens).

<details><summary>Solution</summary>

One **4-to-1 mux per output**, selects $(Right, Left)$: 00 → no shift, 01 → left, 10 → right, 11 → don't care.

| Output | 00 | 01 (Left) | 10 (Right) |
|---|---|---|---|
| $y_3$ | $w_3$ | $w_2$ | 0 |
| $y_2$ | $w_2$ | $w_1$ | $w_3$ |
| $y_1$ | $w_1$ | $w_0$ | $w_2$ |
| $y_0$ | $w_0$ | 0 | $w_1$ |

</details>

## Decoders and LUTs

An active-high decoder turns an input number into one active output. With enable $E=1$, input $011$ turns on $y_3$ and leaves every other output low. At $E=0$ all outputs are low. Each $y_i$ is the minterm for row $i$, so wire the outputs named by $\sum m(\ldots)$ into an OR gate.

**Build a bigger decoder.** For a 3-to-8 decoder, send the lower two address bits to two 2-to-4 decoders. Use the top bit to enable the low bank ($y_0$–$y_3$) when 0 and the high bank ($y_4$–$y_7$) when 1. For $101$, the top bit enables the high bank and the lower bits $01$ pick its second output, $y_5$.

A **LUT** stores the output bits for addresses $00,01,10,11$. For example, a 2-input AND is stored as $0001$. For a larger function, try using each LUT to calculate a subexpression and feed its output to another LUT.

**Try it · Decoder plus OR (PS5 Q1).** Show how $f(w_1,w_2,w_3)=\sum m(0,2,3,4,5,7)$ is built from a 3-to-8 decoder and an OR gate.

<details><summary>Solution</summary>

Connect $w_1w_2w_3$ to the decoder (MSB $w_1$), $En=1$. OR the outputs of the minterms:

$$f=y_0+y_2+y_3+y_4+y_5+y_7$$

(Equivalent: $f=\overline{y_1+y_6}$, a NOR of the two missing ones.)

</details>

**Try it · Minimize the LUT count (PS5 Q5).** Give a circuit for $f=\bar w_1\bar w_2+\bar w_2\bar w_3+w_1w_2w_3$ with the **minimum number of 2-input LUTs**. Show each LUT's table.

<details><summary>Solution</summary>

Expand on $w_2$: $f_{\bar w_2}=\bar w_1+\bar w_3=\overline{w_1w_3}$ and $f_{w_2}=w_1w_3$. Let $g=w_1w_3$:

$$f=\bar w_2\,\bar g+w_2\,g=w_2\odot g$$

**Two LUTs** (rows 00, 01, 10, 11):

| LUT | Inputs | Stored | Does |
|---|---|---|---|
| 1 | $w_1,w_3$ | 0 0 0 1 | $g=w_1w_3$ |
| 2 | $w_2,g$ | 1 0 0 1 | XNOR → $f$ |

One 2-input LUT can only read two signals directly. Since changing any one of $w_1,w_2,w_3$ can change $f$, two LUTs are the minimum.

</details>

**Try it · Wire a mux-based logic cell (PS5 Q6).** Act 1 logic block: $i_1,i_2$ → OR gate → select of a final 2-to-1 mux. Its data 0 comes from an upper mux (data $i_3,i_4$, select $i_5$) and data 1 from a lower mux (data $i_6,i_7$, select $i_8$). Realize $f=w_1w_3+\bar w_1w_3+\bar w_2w_3+w_1\bar w_2$ (no NOT gates available).

<details><summary>Solution</summary>

Simplify: $w_1w_3+\bar w_1w_3=w_3$, which absorbs $\bar w_2w_3$:

$$f=w_3+w_1\bar w_2$$

- OR: $i_1=w_3$, $i_2=0$ → final select $=w_3$.
- $w_3=1$ → $f=1$: lower mux $i_6=i_7=1$ (any $i_8$).
- $w_3=0$ → $f=w_1\bar w_2$: upper mux with select $i_5=w_2$, data $i_3=w_1$ (when $w_2=0$), $i_4=0$ (when $w_2=1$). This makes $\bar w_2$ without a NOT gate.

(Assumes each mux passes its first data input when its select is 0.)

</details>

## Other Section 6 building blocks

- **Demultiplexer.** A decoder used to route one data bit to one output. Feed the bit into the enable and use the address to pick the output line.
- **Encoder.** Turn a one-hot input into the number of the active line. A priority encoder handles more than one active line by choosing the highest-priority one and has a valid output.
- **Code converter.** Write a truth-table column for each output and minimize each column. For an active-high BCD-to-seven-segment converter, input codes 10–15 can be don’t-cares.
- **Magnitude comparator.** Find the first different bit starting at the most significant end. If that bit is 1 in $A$ and 0 in $B$, then $A>B$. If all bit pairs match, $A=B$.

**Try it · Priority encoder.** A priority encoder has $w_3w_2w_1w_0=0110$. What are the encoded bits $y_1y_0$ and the valid bit $z$?

<details><summary>Solution</summary>

Highest input that is 1 is $w_2$ → $y_1y_0=10$, $z=1$.

</details>

**Try it · Magnitude comparator.** Which is larger, $A=1011$ or $B=1001$? Identify the bit that decides.

<details><summary>Solution</summary>

Bits 3 and 2 match. Bit 1 is the first difference ($a_1=1$, $b_1=0$), so $A>B$.

</details>
