# 06 · Numbers and Adders — Final (Section 5)

Start with the two past-final skills: **convert between decimal, binary and hex (Q2, 3 marks)** and **trace SUM, carry and overflow through an adder–subtractor (Q6, 8 marks)**. Then practise the PS4 carry-lookahead and circuit questions.

## Convert between bases

In binary, add the place values where you see a 1. From the right, those values are $1,2,4,8,16,\ldots$. For hex, read 4 bits at a time. For octal, read 3 bits at a time. Group whole numbers from the **right** and pad the left group with zeros.

**Worked conversion.** $00101101_2=32+8+4+1=45$. Split it as $0010\;1101$: the groups are 2 and 13, so it’s $2D_{16}$. In groups of three it’s $000\;101\;101$, or $55_8$.

**Try it · Fall 2025 Q2 (3 marks).** Complete the table. Each row is one unsigned value; use 8 binary digits.

| Decimal | Binary | Hexadecimal |
|---|---|---|
| ? | 01010111 | ? |
| 37 | ? | ? |
| ? | ? | 2F |

<details><summary>Solution</summary>

| Decimal | Binary | Hex |
|---|---|---|
| **87** | 01010111 | **57** |
| 37 | **00100101** | **25** |
| **47** | **00101111** | 2F |

- $0101\,0111$: hex $5,7$ → **57**; decimal $64+16+4+2+1=$ **87**.
- $37=32+4+1$ → $0010\,0101$ → hex **25**.
- 2F → $0010\,1111$ → $32+8+4+2+1=$ **47**.

</details>

## Read and make signed bit patterns

Pick the width before encoding. All three systems store $+37$ the same way in 8 bits, as $00100101$. Here’s how to make $-37$.

| Representation | Change to the positive pattern | $-37$ in 8 bits |
|---|---|---|
| Sign-magnitude | Set the sign bit | $10100101$ |
| One’s complement | Flip every bit | $11011010$ |
| Two’s complement | Flip every bit, then add 1 | $11011011$ |

To **read** an $n$-bit two’s-complement word with leading 1, subtract $2^n$ from its unsigned value. For instance $11011011_2$ is 219 unsigned, so its signed value is $219-256=-37$. A leading 0 reads as usual. The $n$-bit signed range is $-2^{n-1}$ through $2^{n-1}-1$.

**Try it · Decode 10-bit values (PS4 Q2).** Decimal value of the 10-bit 2's complement numbers (a) 1011100111 (b) 1111111110.

<details><summary>Solution</summary>

(a) Unsigned value $743$; MSB is 1, so subtract $2^{10}$: $743-1024=$ **−281**. (Check: negate → 0100011001 = 281.)

(b) Negate: 0000000010 = 2 → **−2**.

</details>

**Try it · Encode 12-bit values (PS4 Q3).** Write 73, 1906 and −95 as 12-bit numbers in sign-magnitude, 1's complement and 2's complement.

<details><summary>Solution</summary>

Positives are the same in all three:

- $73$ = **0000 0100 1001**
- $1906=1024+512+256+64+32+16+2$ = **0111 0111 0010**

For $-95$: $95$ = 0000 0101 1111.

| | −95 |
|---|---|
| Sign-magnitude | **1000 0101 1111** |
| 1's complement | **1111 1010 0000** |
| 2's complement | **1111 1010 0001** |

</details>

## Worked exam question · Adder–subtractor

At each bit, the full adder adds $A_i$, $B_i\oplus M$, and the incoming carry $C_i$. Each stage sends its carry to the bit on its left.

| Mode | $B$ input to the adder | Initial carry $C_0$ | What the circuit computes |
|---|---|---:|---|
| $M=0$ | $B$ | 0 | $A+B$ |
| $M=1$ | $\bar B$ | 1 | $A+\bar B+1=A-B$ |

**Fall 2025 Q6(d).** $M=1$, $A=0101$, $B=1010$. Flip $B$ to get $0101$ and start the rightmost bit with $C_0=1$.

| Bit $i$ (right to left) | $A_i$ | $B_i\oplus M$ | $C_i$ in | Total | $S_i$ | $C_{i+1}$ out |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 3 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| 2 | 1 | 1 | 0 | 2 | 0 | 1 |
| 3 (sign) | 0 | 0 | 1 | 1 | 1 | 0 |

Read the sum from bit 3 down to bit 0: **$1011$**. Carry is **$C=C_4=0$**. The carry into the sign bit is 1 and the carry out is 0, so **$V=C_3\oplus C_4=1$**. As a signed check, $5-(-6)=11$, outside the 4-bit range $-8$ through $7$.

For unsigned addition, $C=1$ signals a carry past the word. For unsigned subtraction, $C=1$ means no borrow. For signed arithmetic use $V$. You can check signed overflow by signs: adding two numbers with the same sign overflows when the result has the opposite sign. Subtracting opposite-sign operands overflows when the result’s sign differs from $A$.

**Try the other four rows · Fall 2025 Q6 (8 marks altogether).** Find the 4-bit sum, $C$ and $V$ for each.

| Row | $M$ | $A$ | $B$ |
|---|---:|---:|---:|
| a | 0 | 0111 | 0110 |
| b | 0 | 1000 | 1001 |
| c | 1 | 1100 | 1000 |
| e | 1 | 0000 | 0001 |

<details><summary>Solution · Fall 2025 Q6</summary>

| Row | Add inside the circuit | Sum | $C_3$ | $C_4=C$ | $V$ |
|---|---|---|---:|---:|---:|
| a | $0111+0110$ | 1101 | 1 | 0 | 1 |
| b | $1000+1001$ | 0001 | 0 | 1 | 1 |
| c | $1100+0111+1$ | 0100 | 1 | 1 | 0 |
| e | $0000+1110+1$ | 1111 | 0 | 0 | 0 |

Row (c) has a carry out and no signed overflow: $-4-(-8)=4$. In row (b), $-8+(-7)=-15$ is outside the signed range.

</details>

**Try it · 8-bit arithmetic (PS4 Q4).** 8-bit 2's complement. Compute each and say if overflow occurs: (a) 00110110 + 01000101 (b) 11011111 + 10111000 (c) 01110101 − 11010110 (d) 00110110 − 00101011.

<details><summary>Solution</summary>

| | Decimal | Result | Overflow? |
|---|---|---|---|
| (a) | $54+69=123$ | 01111011 | no |
| (b) | $-33+(-72)=-105$ | 10010111 (carry out thrown away) | no |
| (c) | $117-(-42)=159$ | 10011111 (reads as −97) | **yes**: 159 > 127 |
| (d) | $54-43=11$ | 00001011 | no |

(c): two positives ($117$ and $+42$) gave a negative pattern → overflow.

</details>

**Try it · Why the carry XOR detects overflow (PS4 Q6).** Prove $\text{Overflow}=c_n\oplus c_{n-1}$ for adding $n$-bit signed numbers.

<details><summary>Solution</summary>

Look at the sign-bit stage: inputs $x_{n-1},y_{n-1}$, carry-in $c_{n-1}$.

- Both positive ($0,0$): $c_n=0$. Result negative only if $c_{n-1}=1$ → overflow exactly when $c_{n-1}\ne c_n$.
- Both negative ($1,1$): $c_n=1$. Result positive only if $c_{n-1}=0$ → overflow exactly when $c_{n-1}\ne c_n$.
- Opposite signs: never overflow, and $c_n=c_{n-1}$ (sum bit $=\bar c_{n-1}$, carry $=c_{n-1}$).

So overflow $\iff c_n\ne c_{n-1}\iff c_n\oplus c_{n-1}=1$.

</details>

## Build a full adder and speed up its carry

A half adder adds two bits. Its sum is $a\oplus b$ and its carry is $ab$. A full adder adds three bits: the same $a,b$ plus $c_i$. For example, $1+1+0=2$, so it outputs sum 0 and carry 1.

**Two half adders (PS4 Q5).** Add $a,b$ in the first half adder. Add its sum $a\oplus b$ and $c_i$ in a second one. OR the two carry outputs: $ab+(a\oplus b)c_i$. The first carry handles $a=b=1$. The second handles exactly one of $a,b$ being 1 and $c_i=1$.

**Carry-lookahead.** Use $g_i=a_ib_i$ and $p_i=a_i+b_i$ for the carry equations. A bit makes a carry on its own if $g_i=1$. It can also send an incoming carry through when $p_i=1$.

$$
c_{i+1}=g_i+p_ic_i,\qquad s_i=a_i\oplus b_i\oplus c_i
$$

**Worked expansion.** Bit 1 makes $c_2=g_1+p_1c_1$. Substitute the bit-0 equation for $c_1$:

$$
c_2=g_1+p_1g_0+p_1p_0c_0
$$

The three terms mean a carry made by bit 1, a carry made by bit 0 and passed through bit 1, or the original input carry passed through both. Expanded equations let the carries compute in parallel. With unrestricted fan-in and unit gate delays, $g,p$ take one level, AND–OR takes two more, and the sum XOR takes one more. That gives carries at 3 levels and sums at 4.

**Try it · Two-block lookahead (PS4 Q8).** Show the complete equations for a **4-bit hierarchical carry-lookahead adder** built from two 2-bit blocks.

<details><summary>Solution</summary>

Every bit: $g_i=x_iy_i$, $p_i=x_i+y_i$, $s_i=x_i\oplus y_i\oplus c_i$.

**Block 0** (bits 0, 1): $c_1=g_0+p_0c_0$. Block signals $G_0=g_1+p_1g_0$, $P_0=p_1p_0$.

**Block 1** (bits 2, 3): $c_3=g_2+p_2c_2$. Block signals $G_1=g_3+p_3g_2$, $P_1=p_3p_2$.

**Second level:** $c_2=G_0+P_0c_0$, $c_4=G_1+P_1G_0+P_1P_0c_0$.

</details>

**Try it · Count lookahead gates (PS4 Q7).** How many gates does an $n$-bit carry-lookahead adder need (AND, OR, XOR with any number of inputs)?

<details><summary>Solution</summary>

Count each part:

- $g_i$: $n$ ANDs. $p_i$: $n$ ORs. Sums: $n$ three-input XORs.
- Carry $c_{i+1}$ has $i+1$ product terms (each one AND) and one OR. Over $i=0\ldots n-1$: $1+2+\cdots+n=\tfrac{n(n+1)}2$ ANDs and $n$ ORs.

$$\text{Total}=4n+\frac{n(n+1)}{2}$$

(e.g. $n=4$: 26 gates.) Growing like $n^2$ is why large adders are built hierarchically.

</details>

## Short circuit design practice

**Count the 1s in three input bits (PS4 Q10).** Design the simplest circuit that counts how many bits of a 3-bit number are 1.

<details><summary>Solution</summary>

The count (0–3) needs 2 bits, and it is exactly what a **full adder** computes: count $=2c+s$ with $s=x_1\oplus x_2\oplus x_3$, $c=$ majority. **One full adder.**

</details>

**Count the 1s in six input bits (PS4 Q11).** Repeat for a 6-bit number.

<details><summary>Solution</summary>

Two full adders count each half: $(c_1s_1)$ and $(c_2s_2)$, each 0–3. Add these 2-bit numbers (result 0–6, 3 bits):

- bit 0: half adder on $s_1,s_2$ → $b_0$, carry $k$
- bit 1: full adder on $c_1,c_2,k$ → $b_1$, carry = $b_2$

**3 full adders + 1 half adder.**

</details>

**Compare two 4-bit words for equality (PS4 Q12).** Design the simplest circuit that checks whether two 4-bit numbers $A$ and $B$ are equal.

<details><summary>Solution</summary>

Bits equal ↔ XNOR is 1. $E=(a_3\odot b_3)(a_2\odot b_2)(a_1\odot b_1)(a_0\odot b_0)$: **4 XNOR gates + one 4-input AND** (or 4 XORs into a 4-input NOR).

</details>
