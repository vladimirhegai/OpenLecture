# 04 · Implementation Technology — Final (rest of Section 3)

**Final exam, Section 3.** You already did the CMOS half of Section 3 in note 03. This note is the rest of the chapter plus the gate tables the prof said to memorize. **About 1.5 hours.** No VHDL (not on the final).

| Section | What the exam asks | Time |
|---|---|---|
| 1. Gate truth tables | Fill AND/OR/XOR/XNOR for 2 and 3 inputs (**not on the formula sheet**, Dec 9 announcement) | 15 min |
| 2. CMOS ON/OFF table | Fall 2025 **Q5 [6 marks]**: name the function, fill ON/OFF for each transistor | 15 min |
| 3. Noise margin | Two subtractions | 10 min |
| 4. Which chip is which | Short-answer recall: PLA, PAL, CPLD, FPGA, gate array, standard cells | 15 min |
| 5. PLA, LUT, gate-array cell | PS2 Q6, Q7, Q8: program a device for a given $f$ | 25 min |
| 6. Delay, fan-in, fan-out, tri-state | Definitions + one tri-state design | 10 min |

## 1. Gate truth tables (memorize)

> **Warning:** **Dec 9 announcement:** know AND, OR, NOT, XOR and XNOR for **two and three inputs**. They are **not** on the formula sheet.

| Gate | Output is 1 when… |
|---|---|
| **AND** | **all** inputs are 1 |
| **OR** | **at least one** input is 1 |
| **NOT** | the input is 0 |
| **XOR** $\oplus$ | an **odd** number of inputs are 1 |
| **XNOR** $\odot$ | an **even** number of inputs are 1 (= NOT XOR). With 2 inputs: the inputs are **equal** |
| NAND / NOR | NOT AND / NOT OR: NAND is 0 only at all-1s; NOR is 1 only at all-0s |

| $x_1$ | $x_2$ | AND | OR | XOR | XNOR | NAND | NOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |

| $x_1$ | $x_2$ | $x_3$ | Number of 1s | AND | OR | XOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 2 | 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 2 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 2 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 3 | 1 | 1 | 1 | 0 |

- **XOR as gates** (lecture slide): $x_1\oplus x_2=\bar x_1x_2+x_1\bar x_2$. **XNOR:** $\bar x_1\bar x_2+x_1x_2$.
- 3-input XOR $=x_1\oplus x_2\oplus x_3=\sum m(1,2,4,7)$ — it is the **sum bit of a full adder** (note 06).
- 3-input XNOR $=\sum m(0,3,5,6)$: just flip the XOR column.

> **Warning:** **Trap:** chaining two 2-input XNORs does **not** give the 3-input XNOR: $(x_1\odot x_2)\odot x_3 = x_1\oplus x_2\oplus x_3$. Always get XNOR by flipping the XOR column.

**Q1.** Without looking: write the 3-input XOR and XNOR columns for rows 000 to 111.

<details><summary>Answer</summary>

Count the 1s in each row: 0,1,1,2,1,2,2,3.

- **XOR** (odd): 0 1 1 0 1 0 0 1
- **XNOR** (even): 1 0 0 1 0 1 1 0

</details>

**Q2.** For $F=x_1+x_2$ and $G=x_1\oplus x_2$, in which rows do $F$ and $G$ differ?

<details><summary>Answer</summary>

Only $x_1x_2=11$: OR gives 1, XOR gives 0.

</details>

**Q3 (PS2 Q1).** PS2 Q1's circuit is four 3-input AND gates for $\bar x_1\bar x_2x_3$, $\bar x_1x_2\bar x_3$, $x_1\bar x_2\bar x_3$, $x_1x_2x_3$ into one OR gate. Which single 3-input gate is it?

<details><summary>Answer</summary>

The 1-rows are 001, 010, 100, 111: exactly the rows with an **odd** number of 1s. So $f=x_1\oplus x_2\oplus x_3$, a **3-input XOR**.

</details>

**Q4.** What is $1\oplus1\oplus1$? What is the 3-input XNOR of 1,1,1?

<details><summary>Answer</summary>

Three 1s is odd → XOR $=1$. XNOR is the opposite → $0$.

</details>

## 2. CMOS ON/OFF table (Fall 2025 Q5)

Same rules as note 03, used row by row. **Formula sheet:** NMOS is ON when its gate is **1**; PMOS (bubble) is ON when its gate is **0**.

1. For each row, mark every transistor ON/OFF from its own gate input only.
2. $f=1$ if the ON PMOS transistors connect $f$ to $V_{DD}$; $f=0$ if the ON NMOS transistors connect $f$ to ground.
3. To name the function: read the NMOS half (series = AND, parallel = OR), then put one bar over it.

**Q5 (Fall 2025 final, 6 marks).** T1 and T2 are PMOS in parallel (gates $x_1$, $x_2$) from $V_{DD}$ to $f$. T3 and T4 are NMOS in series (gates $x_1$, $x_2$) from $f$ to ground. (a) What is $f(x_1,x_2)$? (b) Fill ON/OFF for T1–T4.

```digital
{"kind":"cmos","title":"Fall 2025 Q5","pdn":{"series":[{"gate":"x1"},{"gate":"x2"}]}}
```

*T1 = PMOS x1, T2 = PMOS x2 (top, parallel). T3 = NMOS x1, T4 = NMOS x2 (bottom, series).*

<details><summary>Fall 2025 Q5: answer</summary>

NMOS read normally: $x_1$ series $x_2$ = $x_1x_2$. Bar over it: $f=\overline{x_1x_2}$, a **NAND**.

| $x_1$ | $x_2$ | T1 | T2 | T3 | T4 | $f$ |
|---|---|---|---|---|---|---|
| 0 | 0 | on | on | off | off | 1 |
| 0 | 1 | on | off | off | on | 1 |
| 1 | 0 | off | on | on | off | 1 |
| 1 | 1 | off | off | on | on | 0 |

PMOS columns are ON where the input is 0; NMOS columns are ON where it is 1. Only 11 turns both series NMOS on, so only 11 gives $f=0$.

```digital
{"kind":"cmos","title":"Row 11","pdn":{"series":[{"gate":"x1"},{"gate":"x2"}]},"inputs":{"x1":1,"x2":1}}
```

</details>

**Q6 (variation).** Same layout, but T1, T2 (PMOS) are in **series** and T3, T4 (NMOS) are in **parallel**. Name $f$ and fill the table.

<details><summary>Answer</summary>

NMOS: $x_1+x_2$ → $f=\overline{x_1+x_2}$, a **NOR**.

| $x_1$ | $x_2$ | T1 | T2 | T3 | T4 | $f$ |
|---|---|---|---|---|---|---|
| 0 | 0 | on | on | off | off | 1 |
| 0 | 1 | on | off | off | on | 0 |
| 1 | 0 | off | on | on | off | 0 |
| 1 | 1 | off | off | on | on | 0 |

The ON/OFF columns are **identical** to Q5 (they only depend on the inputs). Only $f$ changes.

</details>

**Q7 (variation).** For note 03's $f=\overline{x_1(x_2+x_3)}$ (NMOS: $x_1$ series [$x_2$ parallel $x_3$]), which transistors are ON at $x_1x_2x_3=101$, and what is $f$?

<details><summary>Answer</summary>

NMOS ON: $x_1$, $x_3$ (gates are 1). PMOS ON: $x_2$ (gate is 0).

NMOS path: $x_1$ is on, and the $x_3$ branch is on → path to ground → $f=0$. Check: $\overline{1\cdot(0+1)}=0$.

```digital
{"kind":"cmos","title":"Row 101","pdn":{"series":[{"gate":"x1"},{"parallel":[{"gate":"x2"},{"gate":"x3"}]}]},"inputs":{"x1":1,"x2":0,"x3":1}}
```

</details>

## 3. Voltage levels and noise margin

- **Positive logic** (the one we use): low voltage = 0, high voltage = 1. $V_{SS}=0$ V (ground), $V_{DD}$ = supply.
- Below $V_{0,\max}$ reads as 0; above $V_{1,\min}$ reads as 1; **in between is undefined** (not a third value).
- **Noise margin** = how much noise a signal can pick up between gate N1's output and gate N2's input and still be read correctly.

$$NM_H = V_{OH(\min)} - V_{IH(\min)}\qquad NM_L = V_{IL(\max)} - V_{OL(\max)}$$

**Memory trick:** always **(the safe side) − (the threshold)**, so both come out positive. High: the output's worst high minus the input's lowest accepted high. Low: the input's highest accepted low minus the output's worst low.

**Q8.** A gate guarantees $V_{OH(\min)}=2.4$ V and $V_{OL(\max)}=0.4$ V. The next gate reads high above $V_{IH(\min)}=2.0$ V and low below $V_{IL(\max)}=0.8$ V. Find $NM_H$ and $NM_L$.

<details><summary>Answer</summary>

$NM_H=2.4-2.0=0.4$ V. $NM_L=0.8-0.4=0.4$ V.

</details>

**Q9.** A 5 V CMOS family has $V_{OH(\min)}=4.9$, $V_{OL(\max)}=0.1$, $V_{IH(\min)}=3.5$, $V_{IL(\max)}=1.5$ (volts). Find both margins. Will a 1.2 V noise spike on a **low** output be misread?

<details><summary>Answer</summary>

$NM_H=4.9-3.5=1.4$ V, $NM_L=1.5-0.1=1.4$ V.

Worst low output $0.1+1.2=1.3$ V $<1.5$ V, so it still reads as 0. **Not misread** (1.2 < 1.4).

</details>

**Q10.** Why does a large fan-in NMOS gate have a smaller noise margin?

<details><summary>Answer</summary>

Many NMOS in series each add a little voltage, so the low output $V_{OL}$ rises. A higher $V_{OL(\max)}$ makes $NM_L=V_{IL(\max)}-V_{OL(\max)}$ smaller.

</details>

## 4. Which chip is which (short answer)

| Device | What is programmable / how it works | Remember |
|---|---|---|
| **Standard chips** (7400 series) | Nothing: fixed gates, you wire chips together | 7404 = six NOTs, 7408 = AND, 7432 = OR. DIP package. SSI (few gates) < MSI (10–100) < LSI < VLSI |
| **PLA** | **Both** AND plane and OR plane programmable | Most flexible SOP device. Typical: 16 inputs, 32 product terms, 8 outputs |
| **PAL** | AND plane programmable, **OR plane fixed** (each OR has its own hardwired product terms) | Cheaper and faster than PLA, less flexible. **Macrocell** after each OR: flip-flop + mux + tri-state |
| **CPLD** | Many **PAL-like blocks** + interconnection wires + I/O blocks on one chip | 2 to 100+ blocks. Programmed **in-system (ISP)** by a cable; **nonvolatile**. QFP / PLCC package |
| **FPGA** | **No AND/OR planes.** 2-D array of logic blocks (**LUTs** + flip-flop), I/O blocks, routing channels with programmable switches | Biggest circuits. LUT storage cells are **volatile**. PGA package |
| **Full-custom chip** | Designed from scratch | Best size/speed/power, **worst time-to-market**, highest cost (microprocessors, memory) |
| **Standard cells** (ASIC) | Library of pre-designed cells; CAD places them in rows and routes wires between rows | Semi-custom |
| **Gate array** (sea-of-gates) | Chip of identical pre-fabricated cells; only the wiring is made for your circuit | Semi-custom, cheaper than custom (the 'gate-array template') |

**Why not always a PLD?** The programmable switches take chip area (cost), slow the circuit, and use more power. Custom chips avoid that.

**Size ladder:** macrocell ≈ 20 gates; PAL ≈ 8 macrocells (160 gates); CPLD ≈ 500 macrocells (10,000 gates); FPGA = billions of transistors.

**Q11.** Which device has a programmable AND plane but a fixed OR plane?

<details><summary>Answer</summary>

**PAL.**

</details>

**Q12.** Which device has no AND or OR planes, and what does it use instead?

<details><summary>Answer</summary>

**FPGA.** It uses logic blocks, usually **lookup tables (LUTs)** with a flip-flop, joined by programmable routing switches.

</details>

**Q13.** Give three disadvantages of programmable devices compared with custom chips.

<details><summary>Answer</summary>

The programmable switches (1) take a lot of chip area → higher cost, (2) reduce speed, (3) increase power.

</details>

**Q14.** What is the difference between a standard-cell ASIC and a gate array?

<details><summary>Answer</summary>

**Standard cells:** chosen from a library of different pre-designed cells, placed in rows. **Gate array:** the chip is already pre-fabricated with identical cells; only the final wiring is custom. Gate arrays save cost; standard cells give more freedom.

</details>

**Q15.** What is in a PAL macrocell, and why add a flip-flop to an FPGA logic block?

<details><summary>Answer</summary>

Macrocell: a **flip-flop**, a **multiplexer** (choose the OR output or the stored value) and a **tri-state buffer** to the pin. The flip-flop lets the block **store** its output at a clock edge, so you can build synchronous (clocked) circuits.

</details>

## 5. Program a PLA, a LUT, a gate-array cell

### PLA

1. Write each output as an **SOP** (simplify first; a K-map if needed).
2. Each distinct product term gets one row $P_i$. In the **AND plane**, put an X where $P_i$ uses $x_j$ or $\bar x_j$.
3. In the **OR plane**, put an X where output $f_k$ uses $P_i$. A product term used by two outputs is made once and **shared**.

On the exam, draw the vertical input lines $x_1,\bar x_1,x_2,\bar x_2,x_3,\bar x_3$, one horizontal line per $P_i$, and X's at the connections (textbook Figure 3.66 style). The table below is the same information.

**Q16 (PS2 Q6).** Draw a PLA programmed to implement $f(x_1,x_2,x_3)=\sum m(1,2,4,7)$. Use inputs $x_1,x_2,x_3$; product terms $P_1$–$P_4$; outputs $f_1, f_2$.

<details><summary>PS2 Q6: answer</summary>

$\sum m(1,2,4,7)$ is the 3-input XOR (section 1): **no two 1s are adjacent**, so it doesn't simplify. Four product terms:

$P_1=\bar x_1\bar x_2x_3$, $P_2=\bar x_1x_2\bar x_3$, $P_3=x_1\bar x_2\bar x_3$, $P_4=x_1x_2x_3$

| | $x_1$ | $\bar x_1$ | $x_2$ | $\bar x_2$ | $x_3$ | $\bar x_3$ | $f_1$ | $f_2$ |
|---|---|---|---|---|---|---|---|---|
| $P_1$ | | X | | X | X | | X | |
| $P_2$ | | X | X | | | X | X | |
| $P_3$ | X | | | X | | X | X | |
| $P_4$ | X | | X | | X | | X | |

$f_1=P_1+P_2+P_3+P_4$. $f_2$ is not used (no X's).

</details>

**Q17 (variation).** Program a PLA for $f_1=x_1x_2+\bar x_1x_3$ and $f_2=x_1x_2+x_2x_3$. How many product terms? How would a PAL differ?

<details><summary>Answer</summary>

Product terms: $P_1=x_1x_2$ (shared), $P_2=\bar x_1x_3$, $P_3=x_2x_3$ → **3 product terms**.

| | $x_1$ | $\bar x_1$ | $x_2$ | $\bar x_2$ | $x_3$ | $\bar x_3$ | $f_1$ | $f_2$ |
|---|---|---|---|---|---|---|---|---|
| $P_1$ | X | | X | | | | X | X |
| $P_2$ | | X | | | X | | X | |
| $P_3$ | | | X | | X | | | X |

In a **PAL** the OR plane is fixed, so each output has its own product terms: $x_1x_2$ must be made **twice** (4 product terms).

</details>

### LUT (FPGA)

- A **$k$-input LUT** stores a $k$-variable truth table in **$2^k$ storage cells**, and a tree of 2-to-1 muxes picks the cell addressed by the inputs.
- 2 inputs → 4 cells, 3 inputs → 8 cells. Real FPGAs: 4–6 inputs → 16–64 cells.
- To 'program' a LUT, list its output column in address order: $00,01,10,11$.
- If $f$ has more variables than one LUT, give each **product term** its own LUT, then OR them together in more LUTs.

**Q18.** What 4 bits are stored in a 2-input LUT for XOR? For $x_1\bar x_2$?

<details><summary>Answer</summary>

XOR: **0 1 1 0**. $x_1\bar x_2$ is 1 only at $x_1x_2=10$: **0 0 1 0**.

</details>

**Q19 (PS2 Q7).** Show a circuit of **5 two-input LUTs** for $f=x_1\bar x_2+x_1x_3+x_2\bar x_3$. Give each LUT's truth table.

<details><summary>PS2 Q7: answer</summary>

One LUT per product term, then two OR LUTs. Rows in order $00,01,10,11$:

| LUT | Inputs | Stored bits | Does |
|---|---|---|---|
| 1 | $x_1,x_2$ | 0 0 1 0 | $x_1\bar x_2$ |
| 2 | $x_1,x_3$ | 0 0 0 1 | $x_1x_3$ |
| 3 | $x_2,x_3$ | 0 0 1 0 | $x_2\bar x_3$ |
| 4 | LUT1, LUT2 | 0 1 1 1 | OR |
| 5 | LUT4, LUT3 | 0 1 1 1 | OR → $f$ |

```digital
{"kind":"circuit","title":"PS2 Q7: five 2-input LUTs","nodes":[{"id":"x1","gate":"INPUT","x":80,"y":100,"label":"x1"},{"id":"x2","gate":"INPUT","x":80,"y":220,"label":"x2"},{"id":"x3","gate":"INPUT","x":80,"y":340,"label":"x3"},{"id":"L1","gate":"BLOCK","x":300,"y":100,"label":"LUT1 0010"},{"id":"L2","gate":"BLOCK","x":300,"y":220,"label":"LUT2 0001"},{"id":"L3","gate":"BLOCK","x":300,"y":340,"label":"LUT3 0010"},{"id":"L4","gate":"BLOCK","x":520,"y":160,"label":"LUT4 0111"},{"id":"L5","gate":"BLOCK","x":740,"y":250,"label":"LUT5 0111"},{"id":"f","gate":"OUTPUT","x":940,"y":250,"label":"f"}],"wires":[{"start":"x1.out","end":"L1.0"},{"start":"x2.out","end":"L1.1"},{"start":"x1.out","end":"L2.0"},{"start":"x3.out","end":"L2.1"},{"start":"x2.out","end":"L3.0"},{"start":"x3.out","end":"L3.1"},{"start":"L1.out","end":"L4.0"},{"start":"L2.out","end":"L4.1"},{"start":"L4.out","end":"L5.0"},{"start":"L3.out","end":"L5.1"},{"start":"L5.out","end":"f.0"}]}
```

*Each LUT's top input is the first address bit.*

</details>

**Q20 (variation).** (a) What does a single **3-input** LUT store for the majority function $f=x_1x_2+x_1x_3+x_2x_3$? (b) Do it with five 2-input LUTs instead.

<details><summary>Answer</summary>

(a) 1 when two or more inputs are 1. Rows 000…111: **0 0 0 1 0 1 1 1** (8 cells).

(b) LUT1 $=x_1x_2$: 0001. LUT2 $=x_1x_3$: 0001. LUT3 $=x_2x_3$: 0001. LUT4 = LUT1 OR LUT2: 0111. LUT5 = LUT4 OR LUT3: 0111 → $f$.

</details>

### Gate-array logic cell made of muxes

PS2 Q8's cell: an upper 2-to-1 mux (data $in_1$, $in_2$, select $in_3$), a lower one (data $in_4$, $in_5$, select $in_6$), and a final mux choosing upper/lower with select $in_7$. Each input can be 0, 1 or any signal.

$$\text{2-to-1 mux: } out=\bar s\cdot d_0+s\cdot d_1$$

**Trick:** put the variable that appears alone (or in every term) on the **final select**, then build what's left with the first-stage muxes.

**Q21 (PS2 Q8).** Use the cell to realize $f=x_1x_2+x_3$.

<details><summary>PS2 Q8: answer</summary>

Final select $=x_3$: when $x_3=1$, $f=1$; when $x_3=0$, $f=x_1x_2$.

- Upper mux: $d_0=0$, $d_1=x_2$, select $x_1$ → $\bar x_1\cdot0+x_1x_2=x_1x_2$
- Lower mux: $d_0=d_1=1$ (any select) → $1$
- Final mux: $d_0$ = upper, $d_1$ = lower, select $x_3$ → $\bar x_3\,x_1x_2+x_3=x_1x_2+x_3$ ✓

</details>

**Q22 (variation).** Use the same cell to realize $f=x_1x_3+x_2x_3$.

<details><summary>Answer</summary>

Factor: $f=x_3(x_1+x_2)$. Final select $=x_3$: when $x_3=0$, $f=0$; when $x_3=1$, $f=x_1+x_2$.

- Upper mux: $d_0=d_1=0$ → $0$
- Lower mux: $d_0=x_2$, $d_1=1$, select $x_1$ → $\bar x_1x_2+x_1=x_1+x_2$
- Final mux, select $x_3$ → $\bar x_3\cdot0+x_3(x_1+x_2)$ ✓

</details>

## 6. Delay, fan-in, fan-out, buffers, tri-state

| Term | Meaning |
|---|---|
| **Propagation delay** $t_p$ | Time from an input change to the output change. Caused by the **capacitive load** of the gates being driven. |
| **Rise time** $t_r$ / **fall time** $t_f$ | Time for the output to go from **10% to 90%** of $V_{DD}$ (rise), or 90% to 10% (fall). |
| **Fan-in** | Number of **inputs** of a gate. Large fan-in = long series chains → slower and (NMOS) higher $V_{OL}$, smaller noise margin. So fan-in is kept small. |
| **Fan-out** | Number of gates a gate **drives**. Each adds capacitance $C$: total $C_n=nC$, so **delay grows in proportion to $n$**. |
| **Buffer** | $f=x$. Two inverters with larger transistors; used to drive large loads (big fan-out) faster. |
| **Tri-state buffer** | Inputs $x$ and enable $e$. $e=1$: $f=x$. $e=0$: output **disconnected**, state **Z** (high impedance, not 0). |

Tri-state variants: a bubble on $e$ means enabled when $e=0$; a bubble on the output means $f=\bar x$ when enabled.

**Q23.** An inverter drives 1 identical inverter with delay $t_p$. About what delay when it drives 4?

<details><summary>Answer</summary>

Load $C_n=4C$, delay ∝ $n$ → about **$4t_p$**. Fix: add a **buffer**.

</details>

**Q24 (lecture).** Build a 2-to-1 multiplexer ($f=x_1$ when $s=0$, $f=x_2$ when $s=1$) from two tri-state buffers.

<details><summary>Answer</summary>

Tie both buffer outputs to $f$. Buffer on $x_1$ enabled by $\bar s$; buffer on $x_2$ enabled by $s$. Exactly one drives $f$ at a time; the other is Z.

| $s$ | Buffer 1 | Buffer 2 | $f$ |
|---|---|---|---|
| 0 | on ($x_1$) | Z | $x_1$ |
| 1 | Z | on ($x_2$) | $x_2$ |

</details>

**Q25.** Two tri-state buffers drive the same wire, both enabled, one with 1 and one with 0. What is on the wire?

<details><summary>Answer</summary>

Neither: **contention** (a short from $V_{DD}$ to ground). It is not an OR. That's why the enables must never be on together.

</details>

## ★ Checklist before you move on

- Write the 2- and 3-input AND, OR, XOR, XNOR columns from memory.
- Given a CMOS drawing: name $f$ and fill ON/OFF for every transistor (Fall 2025 Q5).
- Compute $NM_H$ and $NM_L$.
- Say what is programmable in a PLA, PAL, CPLD, FPGA, and what a gate array / standard cell is.
- Program a PLA (X-table), a set of 2-input LUTs, and the mux logic cell for a given $f$.
- Define propagation delay, rise time, fan-in, fan-out, buffer, tri-state (Z).
