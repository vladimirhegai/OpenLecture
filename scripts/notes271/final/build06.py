"""Note 06: Section 5, number representation and arithmetic circuits (final). Answers script-checked."""
from flib import *

DOC = "24cd951d-3484-4122-931d-a6e1bf806334"
TITLE = "06 · Numbers and Adders — Final (Section 5)"

B = []
A = B.append
E = B.extend

A(p("**Final exam, Section 5.** Fall 2025 had **Q2 [3 marks]** (fill a decimal/binary/hex table) and **Q6 [8 marks]** (adder–subtractor: sum, carry $C$, overflow $V$). "
    "Both are mechanical once you know the rules below. **About 2 hours.** VHDL is not tested."))
A(tbl(["Section", "What the exam asks", "Time"], [
    ["1. Converting unsigned numbers", "Decimal ↔ binary ↔ hex ↔ octal (Fall 2025 Q2, PS4 Q1)", "15 min"],
    ["2. Signed numbers", "Sign-magnitude, 1's and 2's complement (PS4 Q2, Q3)", "20 min"],
    ["3. Add/subtract and overflow", "2's complement arithmetic, carry vs. overflow (PS4 Q4)", "20 min"],
    ["4. Adder circuits", "Half/full adder, ripple carry, adder–subtractor (**Fall 2025 Q6**, PS4 Q5, Q6)", "30 min"],
    ["5. Fast adders", "Generate/propagate, carry-lookahead, gate delays (PS4 Q7, Q8)", "25 min"],
    ["6. Small arithmetic circuits", "Count the 1s, equality (PS4 Q10–Q12)", "10 min"],
]))

# ------------------------------------------------------------------ 1
A(h("1. Converting unsigned numbers"))
A(ul([
    "**Any base → decimal:** $V=\\sum b_i k^i$ (on the formula sheet). Fractions use negative powers: $0.101_2=\\tfrac12+\\tfrac18=0.625$.",
    "**Decimal → binary:** subtract powers of 2 from the top (128, 64, 32, 16, 8, 4, 2, 1), or divide by 2 and read the remainders bottom-up.",
    "**Binary ↔ hex:** groups of **4** bits from the right (the conversion table is on the formula sheet).",
    "**Binary ↔ octal:** groups of **3** bits from the right. Pad with 0s on the left.",
    "**Octal ↔ hex:** go through binary.",
]))
A(p("**Q1 (Fall 2025 final Q2, 3 marks).** Complete the table. Each row is one unsigned value; use 8 binary digits."))
A(tbl(["Decimal", "Binary", "Hexadecimal"], [["?", "01010111", "?"], ["37", "?", "?"], ["?", "?", "2F"]]))
A(ans("| Decimal | Binary | Hex |\n|---|---|---|\n| **87** | 01010111 | **57** |\n| 37 | **00100101** | **25** |\n| **47** | **00101111** | 2F |\n\n"
      "- $0101\\,0111$: hex $5,7$ → **57**; decimal $64+16+4+2+1=$ **87**.\n"
      "- $37=32+4+1$ → $0010\\,0101$ → hex **25**.\n"
      "- 2F → $0010\\,1111$ → $32+8+4+2+1=$ **47**.", "Fall 2025 Q2: answer"))
E(q(2, "Find the decimal values of the unsigned numbers (a) $(0111011110)_2$ (b) $(3751)_8$ (c) $(\\mathrm{A25F})_{16}$.",
    "(a) $256+64+32+16+8+4+2=$ **478**\n\n(b) $3\\cdot512+7\\cdot64+5\\cdot8+1=1536+448+40+1=$ **2025**\n\n(c) $10\\cdot4096+2\\cdot256+5\\cdot16+15=40960+512+80+15=$ **41567**",
    "PS4 Q1", "PS4 Q1: answer"))
E(q(3, "Convert $(10110110)_2$ to hex and to octal. Convert $(11010.101)_2$ to decimal.",
    "Hex: $1011\\,0110$ = **B6**. Octal: $010\\,110\\,110$ = **266**. (Both = 182.)\n\n$11010.101=16+8+2+0.5+0.125=$ **26.625**."))

# ------------------------------------------------------------------ 2
A(h("2. Signed numbers"))
A(tbl(["", "Positive $+5$ (4 bits)", "Negative $-5$", "How to negate", "Range ($n$ bits)"], [
    ["**Sign-magnitude**", "0101", "**1**101", "flip the sign bit only", "$-(2^{n-1}-1)$ to $2^{n-1}-1$, two zeros"],
    ["**1's complement**", "0101", "1010", "flip **every** bit", "$-(2^{n-1}-1)$ to $2^{n-1}-1$, two zeros"],
    ["**2's complement**", "0101", "1011", "flip every bit, **then add 1**", "$-2^{n-1}$ to $2^{n-1}-1$, one zero"],
]))
A(ul([
    "Positive numbers look the same in all three. Only negatives differ.",
    "**Read a 2's complement number:** the MSB is worth $-2^{n-1}$; the rest are positive. Or: if MSB = 1, negate it and put a minus sign.",
    "**Shortcut for 2's complement:** from the right, copy bits up to and including the first 1, then flip the rest.",
    "4-bit 2's complement goes from $-8$ (1000) to $+7$ (0111). $-8$ has no positive partner: negating 1000 gives 1000.",
]))
E(q(4, "Decimal value of the 10-bit 2's complement numbers (a) 1011100111 (b) 1111111110.",
    "(a) Unsigned value $743$; MSB is 1, so subtract $2^{10}$: $743-1024=$ **−281**. (Check: negate → 0100011001 = 281.)\n\n(b) Negate: 0000000010 = 2 → **−2**.",
    "PS4 Q2", "PS4 Q2: answer"))
E(q(5, "Write 73, 1906 and −95 as 12-bit numbers in sign-magnitude, 1's complement and 2's complement.",
    "Positives are the same in all three:\n\n- $73$ = **0000 0100 1001**\n- $1906=1024+512+256+64+32+16+2$ = **0111 0111 0010**\n\n"
    "For $-95$: $95$ = 0000 0101 1111.\n\n| | −95 |\n|---|---|\n| Sign-magnitude | **1000 0101 1111** |\n| 1's complement | **1111 1010 0000** |\n| 2's complement | **1111 1010 0001** |",
    "PS4 Q3", "PS4 Q3: answer"))
E(q(6, "Write −37 in 8 bits in all three systems.",
    "$37$ = 0010 0101. S-M: **1010 0101**. 1's: **1101 1010**. 2's: **1101 1011**."))

# ------------------------------------------------------------------ 3
A(h("3. Add and subtract (2's complement) and overflow"))
A(ol([
    "**Add:** add the bit patterns normally, **throw away** the carry out of the MSB.",
    "**Subtract** $X-Y$: add $X+(-Y)$, i.e. flip every bit of $Y$ and add 1.",
    "**Overflow** happens only when both operands have the **same sign** and the result has the **other sign** (two positives give a negative, or two negatives give a positive). Opposite signs never overflow.",
    "Circuit test: $V=c_n\\oplus c_{n-1}$ (carry **into** the sign bit ≠ carry **out** of it).",
]))
A(note("**Carry ≠ overflow.** The carry-out $C=c_n$ matters for **unsigned** numbers. Overflow $V$ matters for **signed** numbers. You can have $C=1,V=0$ (e.g. $-1+1$) or $C=0,V=1$ (e.g. $7+6$ in 4 bits).", "warning"))
A(p("**1's complement** addition needs an extra step: if there is a carry out of the MSB, add it back into the LSB (**end-around carry**). That's why 2's complement is used in practice."))
E(q(7, "8-bit 2's complement. Compute each and say if overflow occurs: (a) 00110110 + 01000101 (b) 11011111 + 10111000 (c) 01110101 − 11010110 (d) 00110110 − 00101011.",
    "| | Decimal | Result | Overflow? |\n|---|---|---|---|\n"
    "| (a) | $54+69=123$ | 01111011 | no |\n"
    "| (b) | $-33+(-72)=-105$ | 10010111 (carry out thrown away) | no |\n"
    "| (c) | $117-(-42)=159$ | 10011111 (reads as −97) | **yes**: 159 > 127 |\n"
    "| (d) | $54-43=11$ | 00001011 | no |\n\n"
    "(c): two positives ($117$ and $+42$) gave a negative pattern → overflow.", "PS4 Q4", "PS4 Q4: answer"))
E(q(8, "In 4 bits, add $(+5)+(-2)$ in 1's complement.", "0101 + 1101 = 1 0010. Carry out = 1 → end-around: 0010 + 1 = **0011 = +3**."))

# ------------------------------------------------------------------ 4
A(h("4. Adder circuits"))
A(tbl(["Circuit", "Equations", "Notes"], [
    ["**Half adder** (2 inputs)", "$s=x\\oplus y$, $c=xy$", "No carry-in"],
    ["**Full adder** (3 inputs)", "$s=x\\oplus y\\oplus c_{in}$, $c_{out}=xy+xc_{in}+yc_{in}$", "$s$ = 3-input XOR (odd # of 1s); $c_{out}$ = majority (2+ ones)"],
    ["**Ripple-carry adder**", "$n$ full adders, $c_{i+1}$ feeds the next stage", "Slow: carry ripples through every stage"],
    ["**Adder–subtractor**", "Each $y_i$ goes through an XOR with $M$; $c_0=M$", "$M=0$: $X+Y$. $M=1$: XOR flips $Y$, $c_0=1$ adds 1 → $X-Y$"],
]))
A(p("XOR as a **controlled inverter**: $y\\oplus0=y$, $y\\oplus1=\\bar y$. In the adder–subtractor: $C=c_4$ (carry out), $V=c_4\\oplus c_3$."))
A(p("**Q9 (Fall 2025 final Q6, 8 marks).** A 4-bit adder–subtractor (XOR on each $B_i$ with mode $M$, $C_0=M$, $C=C_4$, $V=C_4\\oplus C_3$). "
    "Find the 4-bit SUM, $C$ and $V$ for: (a) $M=0$, $A=0111$, $B=0110$ (b) $M=0$, $A=1000$, $B=1001$ (c) $M=1$, $A=1100$, $B=1000$ (d) $M=1$, $A=0101$, $B=1010$ (e) $M=1$, $A=0000$, $B=0001$."))
A(ans("**Method:** if $M=1$, flip $B$ and add with carry-in 1. Track the carry into the MSB ($C_3$) and out of it ($C_4$).\n\n"
      "| | Work | Sum | C | V | Signed check |\n|---|---|---|---|---|---|\n"
      "| (a) | 0111 + 0110 | **1101** | **0** | **1** | $7+6=13>7$ overflow |\n"
      "| (b) | 1000 + 1001 | **0001** | **1** | **1** | $-8+(-7)=-15$ overflow |\n"
      "| (c) | 1100 + 0111 + 1 | **0100** | **1** | **0** | $-4-(-8)=4$ ✓ |\n"
      "| (d) | 0101 + 0101 + 1 | **1011** | **0** | **1** | $5-(-6)=11>7$ overflow |\n"
      "| (e) | 0000 + 1110 + 1 | **1111** | **0** | **0** | $0-1=-1$ ✓ |\n\n"
      "Matches the exam key.", "Fall 2025 Q6: answer"))
E(q(10, "Same circuit: $M=1$, $A=0011$, $B=0101$. Sum, $C$, $V$?",
    "0011 + 1010 + 1 = **1110**, $C=0$, $C_3=0$ → $V=0$. Signed: $3-5=-2$ ✓ (1110 = −2).", "variation"))
E(q(11, "Prove that two half adders and an OR gate make a full adder (first HA adds $x,y$; second adds that sum and $c_{in}$; OR the two carries).",
    "First HA: $s_1=x\\oplus y$, $c_1=xy$. Second HA: $s=s_1\\oplus c_{in}=x\\oplus y\\oplus c_{in}$ ✓, $c_2=(x\\oplus y)c_{in}$.\n\n"
    "$c_{out}=xy+(x\\bar y+\\bar xy)c_{in}=xy+x\\bar yc_{in}+\\bar xyc_{in}$. Since $xy=xy+xyc_{in}$, this equals $xy+xc_{in}+yc_{in}$ ✓ (the full-adder carry).",
    "PS4 Q5", "PS4 Q5: answer"))
E(q(12, "Prove $\\text{Overflow}=c_n\\oplus c_{n-1}$ for adding $n$-bit signed numbers.",
    "Look at the sign-bit stage: inputs $x_{n-1},y_{n-1}$, carry-in $c_{n-1}$.\n\n"
    "- Both positive ($0,0$): $c_n=0$. Result negative only if $c_{n-1}=1$ → overflow exactly when $c_{n-1}\\ne c_n$.\n"
    "- Both negative ($1,1$): $c_n=1$. Result positive only if $c_{n-1}=0$ → overflow exactly when $c_{n-1}\\ne c_n$.\n"
    "- Opposite signs: never overflow, and $c_n=c_{n-1}$ (sum bit $=\\bar c_{n-1}$, carry $=c_{n-1}$).\n\n"
    "So overflow $\\iff c_n\\ne c_{n-1}\\iff c_n\\oplus c_{n-1}=1$.", "PS4 Q6", "PS4 Q6: answer"))

# ------------------------------------------------------------------ 5
A(h("5. Fast adders: carry-lookahead and gate delays"))
A(eq("g_i=x_iy_i\\qquad p_i=x_i+y_i\\qquad c_{i+1}=g_i+p_ic_i"))
A(ul([
    "**Generate** $g_i$: this stage makes a carry by itself. **Propagate** $p_i$: this stage passes a carry-in along.",
    "Expand so every carry depends only on $g$, $p$ and $c_0$ (no ripple):",
]))
A(eq("c_1=g_0+p_0c_0\\qquad c_2=g_1+p_1g_0+p_1p_0c_0\\qquad c_3=g_2+p_2g_1+p_2p_1g_0+p_2p_1p_0c_0"))
A(tbl(["Adder", "Gate delays (lecture)"], [
    ["Ripple-carry, $n$ bits", "2 per stage: $c_n$ at $2n$, $s_{n-1}$ at $2n-1$ (32 bits: $c_{32}$ @64, $s_{31}$ @63). With the subtract XOR in front: $2n+1$ = **65**"],
    ["Carry-lookahead (any $n$, no fan-in limit)", "$g,p$ @1 → all carries @**3** → all sums @**4**"],
    ["CLA with fan-in 4 (8-bit block)", "Carry needs two levels of AND–OR: **5** delays instead of 3"],
    ["32 bits, four 8-bit CLA blocks rippling", "Block carries at @3, @6, @9, @12 (slide)"],
    ["32 bits, **second-level lookahead**", "Block $G_j,P_j$ @3 → $c_8,c_{16},c_{24},c_{32}$ @5 → sums @**8** (vs 65 ripple)"],
]))
A(p("**Hierarchical:** each block gives a block generate and propagate, e.g. for 8-bit block 0: $P_0=p_7p_6\\cdots p_0$, $G_0=g_7+p_7g_6+\\cdots+p_7\\cdots p_1g_0$. Then $c_8=G_0+P_0c_0$, $c_{16}=G_1+P_1G_0+P_1P_0c_0$, and so on — the same formula one level up."))
E(q(13, "Show the complete equations for a **4-bit hierarchical carry-lookahead adder** built from two 2-bit blocks.",
    "Every bit: $g_i=x_iy_i$, $p_i=x_i+y_i$, $s_i=x_i\\oplus y_i\\oplus c_i$.\n\n"
    "**Block 0** (bits 0, 1): $c_1=g_0+p_0c_0$. Block signals $G_0=g_1+p_1g_0$, $P_0=p_1p_0$.\n\n"
    "**Block 1** (bits 2, 3): $c_3=g_2+p_2c_2$. Block signals $G_1=g_3+p_3g_2$, $P_1=p_3p_2$.\n\n"
    "**Second level:** $c_2=G_0+P_0c_0$, $c_4=G_1+P_1G_0+P_1P_0c_0$.", "PS4 Q8", "PS4 Q8: answer"))
E(q(14, "How many gates does an $n$-bit carry-lookahead adder need (AND, OR, XOR with any number of inputs)?",
    "Count each part:\n\n- $g_i$: $n$ ANDs. $p_i$: $n$ ORs. Sums: $n$ three-input XORs.\n"
    "- Carry $c_{i+1}$ has $i+1$ product terms (each one AND) and one OR. Over $i=0\\ldots n-1$: $1+2+\\cdots+n=\\tfrac{n(n+1)}2$ ANDs and $n$ ORs.\n\n"
    "$$\\text{Total}=4n+\\frac{n(n+1)}{2}$$\n\n(e.g. $n=4$: 26 gates.) Growing like $n^2$ is why large adders are built hierarchically.", "PS4 Q7", "PS4 Q7: answer"))
E(q(15, "A 16-bit ripple-carry adder: when are $c_{16}$ and $s_{15}$ ready? A 16-bit CLA with no fan-in limit?",
    "Ripple: $c_{16}$ @32, $s_{15}$ @31. CLA: carries @3, sums @4."))

# ------------------------------------------------------------------ 6
A(h("6. Small arithmetic circuits"))
E(q(16, "Design the simplest circuit that counts how many bits of a 3-bit number are 1.",
    "The count (0–3) needs 2 bits, and it is exactly what a **full adder** computes: count $=2c+s$ with $s=x_1\\oplus x_2\\oplus x_3$, $c=$ majority. **One full adder.**",
    "PS4 Q10", "PS4 Q10: answer"))
E(q(17, "Repeat for a 6-bit number.",
    "Two full adders count each half: $(c_1s_1)$ and $(c_2s_2)$, each 0–3. Add these 2-bit numbers (result 0–6, 3 bits):\n\n"
    "- bit 0: half adder on $s_1,s_2$ → $b_0$, carry $k$\n- bit 1: full adder on $c_1,c_2,k$ → $b_1$, carry = $b_2$\n\n"
    "**3 full adders + 1 half adder.**", "PS4 Q11", "PS4 Q11: answer"))
E(q(18, "Design the simplest circuit that checks whether two 4-bit numbers $A$ and $B$ are equal.",
    "Bits equal ↔ XNOR is 1. $E=(a_3\\odot b_3)(a_2\\odot b_2)(a_1\\odot b_1)(a_0\\odot b_0)$: **4 XNOR gates + one 4-input AND** (or 4 XORs into a 4-input NOR).",
    "PS4 Q12", "PS4 Q12: answer"))

A(h("★ Checklist"))
A(ul([
    "Convert between decimal, binary (8 bits), hex and octal quickly (Fall 2025 Q2).",
    "Write a negative number in sign-magnitude, 1's and 2's complement; read a 2's complement pattern.",
    "Add/subtract in 2's complement; spot overflow from the signs; know carry ≠ overflow.",
    "Fill the adder–subtractor table: Sum, $C=c_4$, $V=c_4\\oplus c_3$ (Fall 2025 Q6).",
    "Write $g$, $p$, $c_{i+1}=g_i+p_ic_i$ and expanded carries; quote ripple vs. lookahead delays.",
]))

if __name__ == "__main__":
    replace_doc(DOC, TITLE, B)
