# 04 · Implementation Technology — Final (rest of Section 3)

For a quick review, use the gate table, redo the **Fall 2025 CMOS question (6 marks)**, and read the voltage diagram. Then use the three PS2 problems to practise programming a PLA, a LUT and a mux cell.

## Gate outputs by number of 1s

Count the 1s in the input row. AND needs all inputs high, OR needs at least one, XOR needs an odd count and XNOR needs an even count. NOT flips one bit.

| Inputs | Number of 1s | AND | OR | XOR | XNOR |
|---|---:|---:|---:|---:|---:|
| 2 or 3 | 0 | 0 | 0 | 0 | 1 |
| 2 or 3 | 1 | 0 | 1 | 1 | 0 |
| 2 | 2 | 1 | 1 | 0 | 1 |
| 3 | 2 | 0 | 1 | 0 | 1 |
| 3 | 3 | 1 | 1 | 1 | 0 |

Example for $101$: two 1s give AND $=0$, OR $=1$, XOR $=0$, XNOR $=1$. For three inputs, XNOR is $\overline{x_1\oplus x_2\oplus x_3}$.

## Worked exam question · CMOS ON/OFF table

**Fall 2025 Q5.** Name the gate and fill in its four transistor columns. $T_1,T_2$ are PMOS controlled by $x_1,x_2$. $T_3,T_4$ are NMOS controlled by the same inputs.

```digital
{"kind":"cmos","title":"Fall 2025 Q5 · Input row 11","pdn":{"series":[{"gate":"x1"},{"gate":"x2"}]},"inputs":{"x1":1,"x2":1}}
```

Read each transistor’s own input. **NMOS turns on at 1. PMOS turns on at 0.** At $11$, both NMOS switches close, so their series path connects $f$ to ground. The NMOS path conducts exactly when $x_1x_2=1$, so $f=\overline{x_1x_2}$ (NAND). In the other rows at least one parallel PMOS connects $f$ to the supply.

| $x_1x_2$ | $T_1$ PMOS | $T_2$ PMOS | $T_3$ NMOS | $T_4$ NMOS | $f$ |
|---|---|---|---|---|---:|
| 00 | ON | ON | OFF | OFF | 1 |
| 01 | ON | OFF | OFF | ON | 1 |
| 10 | OFF | ON | ON | OFF | 1 |
| 11 | OFF | OFF | ON | ON | 0 |

**Try it.** Put the NMOS in parallel and PMOS in series. Which row gives $f=1$?

<details><summary>Solution · CMOS variation</summary>

Only $00$. The NMOS pull-down now conducts whenever either input is 1, so the function is NOR. The individual ON/OFF columns stay the same.

</details>

## Voltage levels and noise margin

Read both bars on the same voltage scale. The **output** bar shows what the first gate guarantees. The **input** bar shows what the next gate accepts. The highlighted gaps show how far noise can move the signal toward the middle before the next gate stops reading it reliably.

```graph
x -0.2 3.5 label="Voltage (V)" height=230
y -0.25 2.7
region "(x>=0.4)*(x<=0.8)*(y>=0.63)*(y<=2.05)" color=2
region "(x>=2)*(x<=2.4)*(y>=0.63)*(y<=2.05)" color=2
segment 0 1.95 0.4 1.95 color=1
segment 2.4 1.95 3.3 1.95 color=3
segment 0 0.72 0.8 0.72 color=1
segment 0.8 0.72 2 0.72 color=0 dash
segment 2 0.72 3.3 0.72 color=3
segment 0.4 1.81 0.4 2.1 color=1
segment 2.4 1.81 2.4 2.1 color=3
segment 0.8 0.57 0.8 0.87 color=1
segment 2 0.57 2 0.87 color=3
text 1.47 2.46 "OUTPUT GUARANTEES"
text 1.47 0.1 "INPUT ACCEPTS"
text 0.04 2.12 "0"
text 3.25 2.12 "1"
text 0.04 0.39 "0"
text 3.25 0.39 "1"
text 1.4 0.4 "undefined"
text 0.4 2.25 "$V_{OL}$"
text 2.4 2.25 "$V_{OH}$"
text 0.8 0.35 "$V_{IL}$"
text 2 0.35 "$V_{IH}$"
text 0.59 1.32 "$NM_L$"
text 2.21 1.32 "$NM_H$"
```

- **Low.** Output 0 can be as high as $V_{OL(\max)}=0.4$ V. The next gate accepts 0 up to $V_{IL(\max)}=0.8$ V. Noise can raise the low signal by $NM_L=0.8-0.4=0.4$ V.
- **High.** Output 1 can be as low as $V_{OH(\min)}=2.4$ V. The next gate accepts 1 down to $V_{IH(\min)}=2.0$ V. Noise can lower the high signal by $NM_H=2.4-2.0=0.4$ V.

**Try it.** A low output can reach $0.1$ V and the next gate accepts low through $1.5$ V. Does a $+1.2$ V spike cross the threshold?

<details><summary>Solution · Noise spike</summary>

No. The low margin is $1.5-0.1=1.4$ V. Even at the worst starting level, the spike raises the output to $1.3$ V, below the $1.5$ V threshold.

</details>

## Programmable logic · PS2 design practice

| Device | What to remember |
|---|---|
| PLA | Programmable AND and OR planes. An AND term can feed several outputs. |
| PAL | Programmable AND plane, fixed OR connections. |
| CPLD | Several programmable logic blocks with configurable wiring. |
| FPGA | LUT-based logic blocks with configurable wiring. |
| Gate array / standard-cell ASIC | A gate array starts with prefabricated cells and customizes their wiring. A standard-cell design chooses and places cells from a library. |

**PLA (PS2 Q6).** Program a PLA for $f=\sum m(1,2,4,7)$.

<details><summary>Solution · PLA</summary>

Make four AND rows from the input patterns $001,010,100,111$. For each row connect the plain input for every 1 and the complemented input for every 0. For example, row $001$ connects $\bar x_1,\bar x_2,x_3$. Connect all four AND rows to the output OR.

</details>

**LUT (PS2 Q7).** Implement $f=x_1\bar x_2+x_1x_3+x_2\bar x_3$ using five 2-input LUTs. List the bits you store in each.

<details><summary>Solution · LUT</summary>

A LUT stores the output for each input address. In order $00,01,10,11$, the three product tables store $0010$ (inputs $x_1,x_2$), $0001$ ($x_1,x_3$), and $0010$ ($x_2,x_3$). Feed the first two outputs into an OR LUT, then combine its output with the third product in another OR LUT. Both OR tables store $0111$.

</details>

**Mux cell (PS2 Q8).** Use a 2-to-1 mux for $f=x_1x_2+x_3$. You can use a second mux to produce one data input.

<details><summary>Solution · Mux cell</summary>

Use $x_3$ as the final select. When $x_3=0$ you need $x_1x_2$, so build that with a mux that selects between 0 and $x_2$ using $x_1$. When $x_3=1$ you need 1, so tie the final mux’s data-1 pin high.

</details>

## Delay and tri-state outputs

**Fan-in** is the number of inputs on a gate. **Fan-out** is the load it drives. More driven inputs generally add capacitance and increase propagation delay. Propagation delay measures input-to-output response time, while rise and fall times measure the output transition (typically between 10% and 90%).

A disabled tri-state buffer disconnects its output ($Z$). To share a wire safely between two buffers, enable only one at a time. A 2-to-1 mux can use enables $\bar s$ and $s$ so exactly one data input drives the wire.
