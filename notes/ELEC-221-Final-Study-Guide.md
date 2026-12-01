# ELEC 221 Final Study Guide

[Open the interactive guide](https://openlecture-notes.vercel.app/courses/4f61c7c9-90ce-4e64-8e1b-b7fb2f198e0b/docs/fe21b4d2-da53-4e4c-a807-ae6c2b92bf28)

Start with **§§4–5** if you have one long session for your weakest material. Do one worked example, then solve the next card on paper. Open **Show solution** when you have a setup to compare. Use **§§1–2** for a quick DC check, **§3** for port equivalents, and **§§6–8** for the new AC material.

The route is DC circuits → switching and transients → AC circuits → AC power. It follows the supplied Weeks 1–12 and the syllabus. Finish with the mixed practice at the bottom. ELEC 221_Syllabus_Fall2026 · p. 5

### 1 · DC circuit basics and resistive networks

Pick a **ground** ($0$ V), mark the voltage polarity, and pick a current arrow. Voltage is measured between two nodes. A negative current means the actual current runs opposite your arrow. An ideal wire has zero voltage across it. An open branch carries zero current.

**Power sign.** When the reference current enters the marked $+$ terminal, $p=vi$ is absorbed power. If your reference arrow enters the $-$ terminal, use $p=-vi$ for absorbed power. Negative absorbed power means the element delivers power.

**KCL counts current at a junction.** In equals out. **KVL counts voltage around a loop.** Rises equal falls. In series, the same current passes through each element. In parallel, each branch has the same voltage across it.

![Circuit diagram](assets/final-study-guides/circuit-8fb270ada288611b.svg)

Parallel branches share $6$ V. KCL gives $2+1=3$ A supplied, and KVL gives a $6$ V rise and a $6$ V fall in either loop.

**Bridge reminder.** For a delta between $a,b,c$, a wye leg at a terminal uses the two delta resistors touching that terminal. For example, $R_a=R_{ab}R_{ca}/(R_{ab}+R_{bc}+R_{ca})$. To go back, $R_{ab}=R_a+R_b+R_aR_b/R_c$. Try Midterm 1 Q3 below if the bridge still feels unfamiliar.

![Circuit diagram](assets/final-study-guides/circuit-c5e266f92626b322.svg)

Follow the connections. The delta has one resistor between each pair of terminals, even when the wires are drawn as a rectangle.

#### Example · Use power to check a divider

![Circuit diagram](assets/final-study-guides/circuit-40f16f1b47ae955a.svg)

Series elements share $2$ A. Follow the loop from ground to see a rise of $12$ V and falls of $4$ V and $8$ V.

$i=12/(2+4)=2$ A. The two resistors absorb $i^2R$, or $8$ W and $16$ W. Current exits the source's $+$ terminal, so the source delivers $12(2)=24$ W. Check $-24+8+16=0$.

**Problem: Nilsson P2.15 — decide whether the device is a resistor** (intermediate)

Use the measured voltage and current table to decide whether one constant resistance explains the device.

![Original question and circuit, PDF page 78](assets/final-study-guides/exercise-d7b9d0ce137e294a.webp)

<details><summary>Solution</summary>

Use the stated voltage/current references. A linear resistor must have the same $v/i$ at every nonzero current and pass through the origin. For example, $11.2\,\mathrm V/(20\,\mathrm{mA})=560\,\Omega$. The other rows give the same value.

</details>

**Problem: Midterm 1 Q3 — delta-to-wye and source power** (intermediate)

Reduce the bridge, calculate $v_1$ and report the power delivered by the 200 mA source.

![Original question and circuit, PDF page 6](assets/final-study-guides/exercise-4c0baeebd259c641.webp)

<details><summary>Solution</summary>

Transform the upper $10/20/30\,\Omega$ delta. Its top, left and right legs are $10/3$, $5$ and $10\,\Omega$. The input resistance is $10/3+(45\parallel60)=29.0476\,\Omega$. Thus $v_1=5.8095$ V and the source delivers $1.162$ W because its current enters the negative terminal.

</details>

### 2 · Nodal and mesh analysis

**Nodal gives voltages.** Ground a node. At each unknown node, add currents leaving, using $(V_{\rm here}-V_{\rm next})/R$ for each resistor. Set that sum equal to injected current. A voltage source between two unknowns gives a supernode. Write KCL around both nodes and use the source to relate their voltages.

**Mesh gives loop currents.** Draw clockwise arrows and write KVL. A shared resistor contributes $R(I_{\rm here}-I_{\rm other})$. A current source shared by two meshes gives a supermesh. Write KVL around the outside and use the source to relate the mesh currents.

#### Example · Same shared branch, two ways

![Circuit diagram](assets/final-study-guides/circuit-bc4b9977239d8901.svg)

For clockwise mesh currents $I_1$ on the left and $I_2$ on the right, the center branch reference points down.

**Nodal:** $(V_a-12)/2+V_a/6+(V_a-6)/3=0$. **Mesh:** the current down the middle branch is $I_1-I_2$, so use $6(I_1-I_2)$ in the left loop and $6(I_2-I_1)$ in the right. Either way, $V_a=8$ V and $i_s=4/3$ A.

**Problem: Midterm 1 Q1 — find a branch current and power** (intermediate)

Use nodal or mesh analysis, then do it with the other method on your second pass.

![Original question and circuit, PDF page 1](assets/final-study-guides/exercise-cc1be08d3b80313c.webp)

<details><summary>Solution</summary>

Ground the bottom. The left node is 20 V. If $v_m$ and $v_r$ are the middle and right node voltages, KCL gives $3v_m-v_r=20$ and $2v_r-v_m=10$. Both nodes are 10 V. The top resistor carries $i_x=2$ A to the right and absorbs 20 W.

</details>

**Problem: Nilsson Assessment 4.12 — mesh and resistor power** (intermediate)

Use the mesh-current method to find the power dissipated in the $100\,\Omega$ resistor in the circuit shown.

![Original question and circuit, PDF page 138](assets/final-study-guides/exercise-56166f1be724c938.webp)

The left source is 30 V with its positive terminal on top.

<details><summary>Solution</summary>

1. **Choose three clockwise meshes.** Call them $I_1,I_2,I_3$ from left to right. The source arrow is up between the middle and right loops.

   $$I_3-I_2=0.15$$
2. **Write left loop KVL.** The center 100 Ω branch has downward current $I_1-I_2$.

   $$60I_1+100(I_1-I_2)=30$$
3. **Write the supermesh.** Go around the 150 mA source branch using the two right loops' outer perimeter.

   $$100(I_2-I_1)+70I_2+32I_3=0$$
4. **Solve and square.** The system gives $I_1=0.25$ A, $I_2=0.10$ A, $I_3=0.25$ A.

   $$P_{100}=100(0.25-0.10)^2=2.25\,\mathrm W$$

**Answer:** $2.25$ W.

</details>

### 3 · Thévenin, Norton, superposition and DC maximum power

An equivalent answers one question: **what does the load see at terminals $a,b$?** Pull out only the load. Mark $V_{ab}=V_a-V_b$. Keep those same two terminals for every calculation.

**Open the port to get $V_{\rm Th}$.** Leave the original sources active. With the load removed, measure or solve $V_{ab}$. An open port has zero load current. Internal branches can still carry current.

**Look into the port to get $R_{\rm Th}$.** Zero independent sources: replace a voltage source with a short and a current source with an open. Keep dependent sources active. If you cannot read the resistance by reduction, apply a test source across $a,b$ and use $R_{\rm Th}=V_{\rm test}/I_{\rm test}$ with test current entering at $a$.

**Short the port to get $I_{\rm N}$.** Restore the original independent sources and find the current through the short from $a$ to $b$. In the Norton drawing the source drives current internally from $b$ toward $a$. You can also compute $I_{\rm N}=V_{\rm Th}/R_{\rm Th}$ when $R_{\rm Th}\ne0$.

**When you reconnect the load:** use the Thévenin series circuit for a voltage divider, or the Norton parallel circuit for a current divider. For maximum DC power with $R_{\rm Th}>0$, choose $R_L=R_{\rm Th}$. For superposition, add signed currents or voltages from the independent sources, then compute power from the total.

#### Example · Follow the same port from original to Norton

**Original circuit with the load removed**

![Circuit diagram](assets/final-study-guides/circuit-40d1d37999e88a8e.svg)

The 4 Ω and 8 Ω resistors still form a loop with the 12 V source. The open port sees the voltage across the 8 Ω resistor, so $V_{\rm Th}=12(8/12)=8$ V.

**Turn off the source to find port resistance**

![Circuit diagram](assets/final-study-guides/circuit-4283d33204fa4f43.svg)

The two resistors now share both nodes. Looking in from the port gives $R_{\rm Th}=4\parallel8=8/3$ Ω.

**Thévenin equivalent**

![Circuit diagram](assets/final-study-guides/circuit-bb1d9391e4cb8fd6.svg)

The equivalent source is 8 V. Its series resistance is $8/3$ Ω. The short would draw $8/(8/3)=3$ A externally from $a$ to $b$.

**Norton equivalent**

![Circuit diagram](assets/final-study-guides/circuit-60c086f1f49f9754.svg)

The upward source arrow makes $a$ the positive open-circuit terminal. Attach an $8/3$ Ω load and the current splits equally: 1.5 A in either parallel branch. The Thévenin divider also gives 4 V at the load.

**Problem: Find both equivalents when a dependent source is present** (intermediate)

Find $V_{\rm Th}$, $R_{\rm Th}$ and $I_{\rm N}$. The downward dependent current is $v_a/10$ amperes. Then connect $R_L=10\,\Omega$ and find the load voltage.

![Circuit diagram](assets/final-study-guides/circuit-57a251d87f24bed9.svg)

<details><summary>Solution</summary>

1. **Open the load port.** The dependent source is an internal branch. Keep it in the equation.

   $$(v_a-10)/5+v_a/10=0\quad\Rightarrow\quad V_{\rm Th}=20/3\,\mathrm V$$
2. **Apply a test voltage.** Short the 10 V source and force $v_a=1$ V using a test source. Both internal currents leave node $a$.

   $$I_{\rm test}=1/5+1/10=0.3\,\mathrm A$$
3. **Convert.** The test current enters the network at $a$. The external short current exits at $a$.

   $$R_{\rm Th}=10/3\,\Omega,\quad I_{\rm N}=(20/3)/(10/3)=2\,\mathrm A$$
4. **Reconnect the load.** Use the Thévenin voltage divider.

   $$V_L=(20/3)\frac{10}{10+10/3}=5\,\mathrm V$$

**Answer:** $V_{\rm Th}=20/3$ V, $R_{\rm Th}=10/3\,\Omega$, $I_{\rm N}=2$ A, and $V_L=5$ V.

</details>

**Problem: Midterm 1 Q2 — match the resistive load** (intermediate)

Find the optimum $R$ at $a,b$ and the power it receives.

![Original question and circuit, PDF page 4](assets/final-study-guides/exercise-d99ee9861a884c54.webp)

<details><summary>Solution</summary>

1. **Open the load port.** No current flows through the $2\,\Omega$ resistor next to the open port, so its drop is zero. Call the internal node voltage $V$.

   $$(V-10)/2+V/2-2=0\quad\Rightarrow\quad V_{\rm Th}=7\,\mathrm V$$
2. **Find port resistance.** Short the 10 V source, open the 2 A source and look in from the load side.

   $$R_{\rm Th}=2+(2\parallel2)=3\,\Omega$$
3. **Reconnect a matching resistor.** The matched load gets half the open-circuit voltage.

   $$V_L=3.5\,\mathrm V,\qquad P_L=3.5^2/3=49/12\,\mathrm W$$

**Answer:** $R_L=3\,\Omega$ and $P_{\max}\approx4.083$ W.

</details>

**Problem: Nilsson P4.93 — DC superposition** (intermediate)

Find the indicated current by activating one independent source at a time.

![Original question and circuit, PDF page 173](assets/final-study-guides/exercise-80310350e66fc77b.webp)

<details><summary>Solution</summary>

1. **Set one common reference.** Let the bottom of the 45 V source be ground. Call the center top and bottom nodes $x,y$, and the right bottom node $z$. Replace the three source values by $V_1,V_2,I_s$. The right top node is $z+V_2$.

   $$i_o=(V_1-x)/5$$
2. **Write KCL once.** Use the top center, bottom center and right supernode. The 8 A arrow leaves the right supernode.

   $$\begin{gathered}(x-V_1)/5+(x-y)/40+(x-z-V_2)/10=0\\y/15+(y-x)/40+(y-z)/30=0\\(z+V_2-x)/10+(z-y)/30+I_s=0\end{gathered}$$
3. **Activate one source at a time.** Solving the same equations with the inactive source values set to zero gives $V_1/40$ from the left source, $-V_2/80$ from the right, and $3I_s/4$ from the current source.

   $$i_o=45/40-10/80+3(8)/4=7\,\mathrm A$$

**Answer:** $i_o=7$ A upward.

</details>

### 4 · Capacitors, inductors and first-order switching

**Start by naming what can carry over.** A capacitor carries its voltage $v_C$. An inductor carries its current $i_L$. Under ordinary switching, those values are continuous. Capacitor current and inductor voltage can jump.

**DC that has been connected a long time:** replace $C$ with an open and $L$ with a short. **Immediately after the switch:** draw the new connections and use the carried value. To solve the rest of the circuit right at that instant, you can model $C$ with a voltage source equal to $v_C(0^-)$ and $L$ with a current source equal to $i_L(0^-)$. Use the same polarity and arrow.

1. **Before.** Use the old switch position to find the stored value.
2. **At the switch.** Move the switch and carry the stored value into the new circuit. Call it $x_0$.
3. **Far after.** Use the new switch position with the sources active. Replace $C$ with an open or $L$ with a short to find $x_f$.
4. **Resistance seen.** Still in the new position, remove the storage element and look back into its two terminals. Turn off independent sources for this calculation. Leave controlled sources active and use a test source when needed.
5. **Write and check.** Use the exponential below. At the switch it should give $x_0$. Far after, it should give $x_f$.

$$
\begin{gathered}
x(t)=x_f+[x(t_0^+)-x_f]e^{-(t-t_0)/\tau}\\[4pt]
\tau_{\rm RC}=R_{\rm seen}C,\qquad \tau_{\rm RL}=L/R_{\rm seen}
\end{gathered}
$$

Solve $v_C$ or $i_L$ first. For another output, use Ohm's law, KCL or KVL, or use $i_C=Cv_C'$ and $v_L=Li_L'$ with passive references. The initial slope of the stored variable is $(x_f-x_0)/\tau$, which gives a quick sign check.

**Natural response:** the final value is zero in a source-free discharge with a resistive path. **Step response:** find the new final DC value. **Second switch:** evaluate the first expression at the switch, then start the new exponential with elapsed time $t-t_{\rm switch}$. Recompute $x_f$ and $\tau$.

For energy use $\tfrac12 Cv_C^2$ or $\tfrac12 Li_L^2$. Half the stored voltage or current leaves **one quarter** of the energy.

#### Worked example · One RC switch, three circuit snapshots

**Before closing**

![Circuit diagram](assets/final-study-guides/circuit-f14301a5472fb4b0.svg)

The capacitor is initially uncharged, so $v_C(0^-)=0$ V. The open switch leaves no path for charging current before $t=0$.

**Just after closing**

![Circuit diagram](assets/final-study-guides/circuit-7b5c25bc9a5bb8ef.svg)

Voltage across the capacitor is still 0 V at this instant. The resistor now sees the full 12 V, so the initial charging current is $12/2000=6$ mA.

**After a long time**

![Circuit diagram](assets/final-study-guides/circuit-4aaa45a3c3dab143.svg)

Treat the capacitor as an open for DC. Current is zero and the resistor has no drop. The final capacitor voltage is 12 V.

**Look back into the capacitor terminals**

![Circuit diagram](assets/final-study-guides/circuit-bb2ea309770a152c.svg)

For the resistance calculation, pull out the capacitor and replace the 12 V source with a wire. The only path between $a,b$ goes through 2 kΩ. Thus $\tau=RC=2$ s. Using the original 0 V start and 12 V finish, $v_C(t)=12(1-e^{-t/2})$ V and $i_C(t)=6e^{-t/2}$ mA.

```graph
title "Watch the RC voltage move toward 12 V"
x 0 10 label="$t$ (s)"
y 0 13 label="$v_C$ (V)"
slider t0 0 10 2 step=0.1 label="Time (s)" animate
curve "12*(1-exp(-x/2))" label="$v_C(t)$"
hline 12 label="Final voltage"
point "t0" "12*(1-exp(-t0/2))"
readout "Capacitor voltage" "12*(1-exp(-t0/2))" unit="V"
```

**Problem: RL warm-up · Find the voltage that jumps** (introductory)

The inductor starts with zero current. The switch closes at $t=0$. Find $i_L(t)$ and $v_L(t)$ for $t\ge0$.

![Circuit diagram](assets/final-study-guides/circuit-dda0c9e95c71ce65.svg)

<details><summary>Solution</summary>

1. **Carry the current.** At the instant after closing the $5\,\Omega$ resistor still has zero current, so it has zero drop.

   $$i_L(0^+)=0,\qquad v_L(0^+)=10\,\mathrm V$$
2. **Find the final current.** A short replaces the inductor in the final DC picture.

   $$i_L(\infty)=10/5=2\,\mathrm A$$
3. **Find the time constant.** Short the independent voltage source and look into the inductor terminals.

   $$R_{\rm seen}=5\,\Omega,\qquad \tau=0.5/5=0.1\,\mathrm s$$
4. **Recover the voltage.** Use the passive convention $v_L=Li_L'$ or use KVL to subtract the resistor drop from 10 V.

   $$v_L=10-5i_L$$

**Answer:** $i_L=2(1-e^{-10t})$ A and $v_L=10e^{-10t}$ V.

</details>

**Problem: Nilsson P6.2 — current, voltage and energy** (intermediate)

Start from the given inductor current and differentiate only after converting inductance to henries.

![Original question and circuit, PDF page 238](assets/final-study-guides/exercise-2bbbf99c8eb54e50.webp)

<details><summary>Solution</summary>

From $i_L=8(e^{-300t}-e^{-1200t})$ A, $v_L(0^+)=28.8$ V under passive sign convention. The current peaks at $t=\ln(4)/900\approx1.54$ ms, where its slope and $v_L$ are zero. Use the peak current in $Li_L^2/2$ to get about $28.57$ mJ.

</details>

**Problem: Week 8 Tutorial Q1 — natural RL, find L and energy remaining** (intermediate)

Use the half-voltage condition to determine the time constant.

![Original question and circuit, PDF page 1](assets/final-study-guides/exercise-5c5711f6f5aa0bd9.webp)

<details><summary>Solution</summary>

1. **Read the after circuit.** The open switch disconnects the source side. The inductor discharges through the 10 Ω branch, so $i_L$ and the marked voltage share the same exponential.

   $$v_o(t)/v_o(0^+)=e^{-t/\tau}$$
2. **Fit the half-value.** Take logs at 1 ms. The logarithm of one half is $-\ln2$.

   $$\tau=\frac{0.001}{\ln2}\,\mathrm s,\qquad L=10\tau=14.43\,\mathrm{mH}$$
3. **Square the current ratio for energy.** The resistor is the only dissipative branch after the switch.

   $$w_L(1\,\mathrm{ms})/w_L(0)=(1/2)^2=1/4$$

**Answer:** $L=14.43$ mH and 75% of the initial energy has dissipated.

</details>

**Problem: Week 8 Tutorial Q2 — natural RC and initial energy** (intermediate)

Find the starting capacitor voltage, stored energy, time constant and discharge waveform.

![Original question and circuit, PDF page 4](assets/final-study-guides/exercise-41decc3982a59ce7.webp)

<details><summary>Solution</summary>

1. **Before and just after.** The capacitor was open at DC, so the left 10 kΩ resistor had no voltage drop. Carry the 150 V across.

   $$v_C(0^+)=150\,\mathrm V$$
2. **Find stored energy.** Use $C=40\times10^{-9}$ F.

   $$w_C(0^+)=\tfrac12(40\times10^{-9})(150)^2=450\,\mu\mathrm J$$
3. **Look right after switching.** The new path has $5\,\mathrm{k\Omega}$ in series with $30\parallel60=20\,\mathrm{k\Omega}$. The source is disconnected, so $v_f=0$.

   $$\tau=(25\times10^3)(40\times10^{-9})=1\,\mathrm{ms}$$
4. **Check the waveform.** At zero it is 150 V. At one time constant it is $150/e$ V.

**Answer:** $v_C(t)=150e^{-1000t}$ V, with $t$ in seconds.

</details>

**Problem: RC practice · Carry the voltage through a second switch** (intermediate)

A $1$ mF capacitor starts at 2 V. From $t=0$ to $t=2$ s it is connected to a 10 V source through 2 kΩ. At $t=2$ s it is disconnected from the source and connected across 1 kΩ. Find $v_C(t)$ in both intervals and $i_C(2^+)$ with current defined into the positive plate.

<details><summary>Solution</summary>

1. **First interval.** The final value for this circuit would be 10 V. The time constant is $2$ s.

   $$v_C(t)=10-8e^{-t/2},\qquad 0\le t<2$$
2. **Carry the boundary value.** Evaluate the first expression at the switch. This voltage is the new initial condition.

   $$v_C(2^-)=v_C(2^+)=10-8/e\approx7.057\,\mathrm V$$
3. **Second interval.** There is no source and the new time constant is one second. Count time from two.

   $$v_C(t)=(10-8/e)e^{-(t-2)},\qquad t\ge2$$
4. **Find the current after switching.** The resistor carries discharge current out of the positive plate, so the passive capacitor current is negative.

   $$i_C(2^+)=-\frac{10-8/e}{1000}\,\mathrm A$$

**Answer:** $i_C(2^+)\approx-7.057$ mA. The two voltage formulas meet at about $7.057$ V.

</details>

**Problem: Nilsson P7.35 — RL response and initial terminal voltages** (intermediate)

Find $i_L(t)$ first and calculate $v_L(0^+)$ and $v_o(0^+)$ at the end.

![Original question and circuit, PDF page 287](assets/final-study-guides/exercise-9ef6df51e56f4fd0.webp)

<details><summary>Solution</summary>

1. **Follow the arrow in the original figure.** Before the switch opens, the switch and inductor are shorts. The entire 6 A source current goes through the inductor from right to left, the positive $i_L$ direction.

   $$i_L(0^+)=6\,\mathrm A$$
2. **Find the final current.** With the switch open and the inductor short in the final DC circuit, both of its terminals meet at $v_o$. The source on the left sets its upper node to $-32$ V.

   $$\frac{v_o+32}{12}+\frac{v_o}{8}=6\ \Rightarrow\ v_o=16\,\mathrm V$$
3. **Use the left-branch current and find the time constant.** The current through 12 Ω is 4 A. For resistance seen, short the 32 V source and open the 6 A source.

   $$i_f=4\,\mathrm A,\quad R_{\rm seen}=12+8,\quad \tau=0.005/20$$
4. **Recover the two voltages.** Right-node KCL gives $v_o=8(6-i_L)$. The marked $+$ of $v_L$ is on the right, where positive $i_L$ enters.

   $$v_L=0.005i_L'=-40e^{-4000t}\,\mathrm V$$

**Answer:** $i_L=4+2e^{-4000t}$ A, $v_o=16-16e^{-4000t}$ V, $v_o(0^+)=0$ V, and $v_L(0^+)=-40$ V.

</details>

**Problem: Week 9 Tutorial Q3 — sequential switching** (intermediate)

Solve each time interval, starting fresh when each switch moves.

![Original question and circuit, PDF page 7](assets/final-study-guides/exercise-cc02a3adf5a51d2f.webp)

<details><summary>Solution</summary>

1. **Before either switch moves.** Short the inductor for the old DC circuit. Current divides between $10\,\Omega$ and $5\,\Omega$. The inductor branch gets $15(10/15)=10$ A down.
2. **From 0 to 10 ms.** Switch 1 grounds the left end of $5\,\Omega$. Switch 2 is open. The time constant is $0.05/5=10$ ms.

   $$i_L(10\,\mathrm{ms})=10e^{-1}\,\mathrm A$$
3. **From 10 to 20 ms.** Switch 2 adds $20\,\Omega$ in parallel, making $R_{\rm seen}=4\,\Omega$ and $\tau=12.5$ ms.

   $$i_L(20\,\mathrm{ms})=10e^{-1}e^{-0.8}=10e^{-1.8}\,\mathrm A$$
4. **From 20 to 25 ms.** The 20 Ω branch disconnects. Use the 10 ms time constant again for the five elapsed milliseconds.

   $$i_L(25\,\mathrm{ms})=10e^{-2.3}\,\mathrm A$$
5. **Read the marked voltage.** The resistor carries the return current, so the top of the inductor is negative.

   $$v_o(25\,\mathrm{ms})=-5(10e^{-2.3})=-5.01294\,\mathrm V$$

**Answer:** $v_o(25\,\mathrm{ms})\approx-5.01$ V using unrounded intermediate values. The tutorial reports $-5.003$ V.

</details>

### 5 · Parallel and series RLC transients

An RLC has two stored values. Carry **both** $v_C(0^-)$ and $i_L(0^-)$ through the switch. To get the two constants in the answer, you need **the starting value and the starting slope of the same output**. The other stored value helps you find that slope.

**Before doing any root algebra, write three blanks on paper:** $x(0^+)=\_\_$, $x'(0^+)=\_\_$, $x(\infty)=\_\_$. Get the first from continuity, the second from a component law or KCL/KVL in the new circuit, and the last from the final DC circuit.

| Circuit after the switch | Convenient output | Get the slope in the new circuit |
| --- | --- | --- |
| Parallel RLC, current step | $x=i_L$ | The branches share voltage, so $i_L'(0^+)=v_C(0^+)/L$. |
| Parallel RLC, natural voltage | $x=v_C$ | Use KCL for $i_C(0^+)$, then divide by $C$. |
| Series RLC, voltage step | $x=v_C$ | The elements share current, so $v_C'(0^+)=i_L(0^+)/C$. |
| Series RLC, natural current | $x=i_L$ | Use KVL for $v_L(0^+)$, then divide by $L$. |

The formulas assume passive references for the storage elements. Label the arrows and polarities before using them.

**Why series and parallel use different damping.** For the parallel current-step circuit, KCL reads $I=i_R+i_C+i_L$. Substitute $v=Li_L'$ to get $LCi_L''+(L/R)i_L'+i_L=I$. For the series voltage-step circuit, KVL reads $V=v_R+v_L+v_C$. Substitute $i=Cv_C'$ to get $LCv_C''+RCv_C'+v_C=V$.

Divide by $LC$ and compare with $x''+2\alpha x'+\omega_0^2x=$ constant. Both circuits use $\omega_0=1/\sqrt{LC}$. **Parallel** gives $\alpha=1/(2RC)$. **Series** gives $\alpha=R/(2L)$. Use the resistance and connections after the switch.

| Compare | Transient part $x(t)-x_f$ |
| --- | --- |
| $\alpha>\omega_0$, overdamped | $A_1e^{s_1t}+A_2e^{s_2t}$, with $s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$. |
| $\alpha=\omega_0$, critically damped | $(D_1+D_2t)e^{-\alpha t}$. |
| $\alpha<\omega_0$, underdamped | $e^{-\alpha t}(B_1\cos\omega_dt+B_2\sin\omega_dt)$, with $\omega_d=\sqrt{\omega_0^2-\alpha^2}$. |

**Fit the initial data.** Write the full response with $x_f$ included. Plug in $t=0$ to match the starting value, then differentiate and plug in $t=0$ to match the starting slope. The first sine term vanishes at zero, but its derivative contributes $\omega_d B_2$.

With $\Delta=x(0^+)-x_f$ and $m=x'(0^+)$:

- **Two real roots:** $A_1+A_2=\Delta$ and $s_1A_1+s_2A_2=m$.
- **Repeated root:** $D_1=\Delta$ and $D_2=m+\alpha D_1$.
- **Oscillation:** $B_1=\Delta$ and $B_2=(m+\alpha B_1)/\omega_d$.

Check the starting value, slope and final value before solving for a different output such as $v_L(t)$.

#### Worked example · Series RLC step, from the drawing to the answer

![Circuit diagram](assets/final-study-guides/circuit-d05210e444a850d5.svg)

The loop current through $C$ gives the slope of $v_C$. Both stored values are zero before the switch.

1. **Carry** $v_C(0^+)=0$ and $i_L(0^+)=0$. The new series loop gives $v_C'(0^+)=i_L(0^+)/C=0$.
2. **Find the final value.** At DC, the capacitor opens the loop. With zero current, there is no drop across $R$ or $L$, so $v_C(\infty)=48$ V.
3. **Pick the shape.** $\alpha=280/(2\cdot0.1)=1400$ and $\omega_0=1/\sqrt{0.1(0.4\times10^{-6})}=5000$. Since $1400<5000$, write the oscillating form with $\omega_d=4800$ rad/s.
4. **Match the start.** $48+B_1=0$ gives $B_1=-48$. The starting slope is $-1400B_1+4800B_2=0$, so $B_2=-14$.

Week 9 lecture, slide 19

$$
v_C(t)=48-e^{-1400t}[48\cos(4800t)+14\sin(4800t)]\ \mathrm V.
$$

```graph
title "Series RLC step response"
x 0 4 label="Time (ms)"
y 0 80 label="$v_C$ (V)"
curve "48-exp(-1.4*x)*(48*cos(4.8*x)+14*sin(4.8*x))" label="Capacitor voltage"
hline 48 label="Final 48 V"
point "0" "0"
```

**Problem: Parallel RLC warm-up · Find the slope and the repeated-root constants** (intermediate)

For the source-free circuit below, $v_C(0)=4$ V and $i_L(0)=0$ A. Find $v_C'(0^+)$ and $v_C(t)$.

![Circuit diagram](assets/final-study-guides/circuit-35aca5bebc71b865.svg)

<details><summary>Solution</summary>

1. **Find the slope.** At zero, the resistor current is $4/1=4$ A down and $i_L=0$. KCL makes $i_C=-4$ A with the marked down reference.

   $$v_C'(0^+)=-4/0.25=-16\,\mathrm{V/s}$$
2. **Pick the shape.** The circuit is parallel and source-free, so the final voltage is zero.

   $$\alpha=\frac{1}{2(1)(0.25)}=2=\omega_0$$
3. **Fit the constants.** Use the initial value and then differentiate the full expression.

   $$D_1=4,\quad D_2-2(4)=-16\quad\Rightarrow\quad D_2=-8$$

**Answer:** $v_C(t)=(4-8t)e^{-2t}$ V, with $t$ in seconds.

</details>

**Problem: Week 9 lecture — parallel current step** (intermediate)

Solve the zero-energy parallel circuit for the 24 mA step with $R=400\,\Omega$. Then repeat with $R=625\,\Omega$ and $R=500\,\Omega$.

![Original question and circuit, PDF page 7](assets/final-study-guides/exercise-838fbf106bd9d101.webp)

<details><summary>Solution</summary>

1. **Use the same start and finish for all three.** Zero stored energy means $i_L(0^+)=0$ and $i_L'(0^+)=v_C(0^+)/L=0$. In the final DC circuit the inductor takes all 24 mA.

   $$\Delta=-24\,\mathrm{mA},\qquad \omega_0=40000\,\mathrm{rad/s}$$
2. **400 Ω · two roots.** $\alpha=50000$, so the roots are $-20000$ and $-80000$. Solve $A_1+A_2=-24$ and $-20000A_1-80000A_2=0$.

   $$i_L=24-32e^{-20000t}+8e^{-80000t}$$
3. **625 Ω · oscillation.** $\alpha=32000$ and $\omega_d=24000$. Use $B_1=-24$ and $B_2=(0+32000B_1)/24000=-32$.

   $$i_L=24-e^{-32000t}[24\cos(24000t)+32\sin(24000t)]$$
4. **500 Ω · repeated root.** $\alpha=\omega_0=40000$. Set $D_1=-24$ and $D_2=40000D_1=-960000$.

   $$i_L=24-(24+960000t)e^{-40000t}$$

**Answer:** All three expressions above give current in mA with time in seconds. Each starts flat at zero and tends to 24 mA.

</details>

```graph
title "Same parallel RLC step, three damping cases"
x 0 240 label="Time (µs)"
y 0 26 label="$i_L$ (mA)"
hline 24 label="Final 24 mA"
curve "24-32*exp(-0.02*x)+8*exp(-0.08*x)" label="400 Ω · overdamped" color=1
curve "24-(24+0.96*x)*exp(-0.04*x)" label="500 Ω · critical" color=2
curve "24-exp(-0.032*x)*(24*cos(0.024*x)+32*sin(0.024*x))" label="625 Ω · underdamped" color=3
```

**Problem: Week 10 Tutorial Q1 — series RLC and the first peak** (intermediate)

Solve for the inductor voltage. Set its derivative to zero for the first positive maximum, then repeat for the smaller resistance.

![Original question and circuit, PDF page 1](assets/final-study-guides/exercise-c87c31d8dde0317f.webp)

<details><summary>Solution</summary>

1. **Find the two starting data for the output.** The old switch shorts $C$ and the old DC inductor is short. Carry $v_C(0)=0$ and $i_L(0)=-72/R$. New KVL gives $v_o(0^+)=-72-Ri_L(0)-v_C(0)=0$.
2. **Find the slope.** Differentiate $v_o=-72-Ri_L-v_C$. Since $i_L'(0)=v_o(0)/L=0$, the slope is $-i_L(0)/C=72/(RC)$. At final DC, inductor voltage is zero.

   $$v_o(t)=K e^{-\alpha t}\sin(\omega_dt),\qquad K=\frac{72}{RC\omega_d}$$
3. **Find the first peak.** Differentiate the whole product. The first positive maximum has $\omega_dt_p$ in the first quadrant.

   $$t_p=\frac{\arctan(\omega_d/\alpha)}{\omega_d}$$
4. **Evaluate both resistances.** For 4800 Ω, $(\alpha,\omega_d,K)=(37500,50000,75)$. For 480 Ω, the values are about $(3750,62387.4,601.08)$. Recompute $i_L(0)$ in the smaller-$R$ case too.

**Answer:** $4800\,\Omega$: $v_o=75e^{-37500t}\sin(50000t)$ V, peak $29.93$ V at $18.55\,\mu$s. $480\,\Omega$: $v_o\approx601.08e^{-3750t}\sin(62387.4t)$ V, peak $547.92$ V at $24.22\,\mu$s.

</details>

**Problem: Week 10 Tutorial Q2 — parallel RLC with stored energy** (intermediate)

Find the new response after the synchronized switches move.

![Original question and circuit, PDF page 4](assets/final-study-guides/exercise-65d2398b1e99cd75.webp)

<details><summary>Solution</summary>

1. **Before.** The left divider charges the open capacitor. The right inductor shorts the 500 Ω resistor, so it takes the 100 mA source current.

   $$v_C(0^-)=150\frac{3750}{7500+3750}=50\,\mathrm V,\qquad i_L(0^-)=0.100\,\mathrm A$$
2. **At and after the switch.** Both stored values carry. The left network now feeds the parallel circuit. Its Norton values are $150/7500=20$ mA and $7500\parallel3750=2500$ Ω.

   $$i_L'(0^+)=50/4=12.5\,\mathrm{A/s},\qquad i_L(\infty)=0.020\,\mathrm A$$
3. **Pick the shape.** $C=250$ nF and $L=4$ H. Use the parallel formulas.

   $$\alpha=800,\qquad \omega_0=1000,\qquad \omega_d=600$$
4. **Fit the constants in amperes.** $B_1=0.100-0.020=0.080$ A. Use the slope equation for the sine coefficient.

   $$B_2=\frac{12.5+800(0.080)}{600}=0.1275\,\mathrm A$$

**Answer:** $i_L=20+e^{-800t}[80\cos(600t)+127.5\sin(600t)]$ mA.

</details>

**Problem: Nilsson P8.27 — parallel step with a nonzero initial state** (intermediate)

Find $i_o(t)$ and use P8.28 on the same page as a follow-up if you want the associated voltage.

![Original question and circuit, PDF page 338](assets/final-study-guides/exercise-53907c526c6b5fa3.webp)

<details><summary>Solution</summary>

1. **Carry both states.** The open switch isolates the inductor and leaves the capacitor charged from the 30 V DC source. When the switch closes, the inductor sees the capacitor's voltage.

   $$i_o(0^+)=0,\qquad i'_o(0^+)=30/25=1.2\,\mathrm{A/s}$$
2. **Find the final current and damping.** The 30 V and 800 Ω branch is equivalent to 37.5 mA in parallel with 800 Ω. At long-time DC that current goes through the inductor.

   $$\alpha=100,\quad \omega_0=80,\quad s_1=-40,\quad s_2=-160$$
3. **Use consistent units.** For a response in mA, the initial slope is 1200 mA/s.

   $$A_1+A_2=-37.5,\qquad -40A_1-160A_2=1200$$
4. **Solve and check.** $A_1=-40$, $A_2=2.5$. The derivative times 25 H gives the associated voltage.

   $$v_o=40e^{-40t}-10e^{-160t}\,\mathrm V$$

**Answer:** $i_o=37.5-40e^{-40t}+2.5e^{-160t}$ mA. For P8.28, $v_o=40e^{-40t}-10e^{-160t}$ V.

</details>

### 6 · Sinusoids, RMS, phasors and impedance

A phasor is a shortcut for a steady cosine. Keep its magnitude and phase on paper. Keep $\omega$ beside the circuit so you can put it back at the end.

1. **Get a cosine.** $\sin(\omega t+\phi)=\cos(\omega t+\phi-90^\circ)$. A negative amplitude can be made positive by adding $180^\circ$ to the phase.
2. **Write a magnitude and angle.** $X_m\cos(\omega t+\phi)$ gives the peak phasor $X_m\angle\phi$. For RMS, divide the magnitude by $\sqrt2$. Keep the same phase. Use one convention throughout, and use RMS for AC power.
3. **Use the right form for the calculation.** Add and subtract in rectangular form $a+jb$. Multiply or divide in polar form. For a sum, the frequencies must match.
4. **Return to time.** Restore $\omega t$ inside the cosine. If you solved in RMS, multiply the answer's magnitude by $\sqrt2$ to get the time-domain peak.

**Impedance is the AC version of resistance.** Use $V=ZI$. The magnitude of $Z$ scales the voltage relative to the current. Its angle tells you the shift.

| Element | Impedance | Phase of voltage relative to current |
| --- | --- | --- |
| Resistor | $R$ | Same phase |
| Inductor | $j\omega L$ | Voltage leads by $90^\circ$ |
| Capacitor | $1/(j\omega C)=-j/(\omega C)$ | Voltage lags by $90^\circ$ |

Use $\omega=2\pi f$ if frequency is given in Hz. The $\sqrt2$ shortcut is for a pure sinusoid. For another periodic waveform, RMS is the square root of the mean of $x^2$ over a period.

```graph
title "A phase lead shifts the peak left"
x -1 6.28 label="$\omega t$ (rad)"
y -1.15 1.15 label="Normalized amplitude"
curve "cos(x)" label="Current reference" color=1
curve "cos(x+pi/2)" label="Inductor voltage" color=2
curve "cos(x-pi/2)" label="Capacitor voltage" color=3
```

#### Example · Week 10 lecture — from current to inductor voltage

**Convert.** The cosine gives a peak current phasor $I=10\angle30^\circ$ mA at $\omega=10000$ rad/s. **Multiply.** For $L=20$ mH, $Z_L=j200=200\angle90^\circ\,\Omega$. Multiply magnitudes and add angles to get $V_L=2\angle120^\circ$ V peak. **Return to time.** $v_L(t)=2\cos(10000t+120^\circ)$ V.

Week 10 lecture, slide 24

**Problem: Phasor warm-up · Recover a capacitor's phase and RMS current** (introductory)

Across a $100\,\mu\mathrm F$ capacitor, $v_C(t)=10\cos(1000t-30^\circ)$ V. Find the RMS current phasor and write $i_C(t)$ with the passive reference.

<details><summary>Solution</summary>

1. **Convert.** The RMS voltage is $(10/\sqrt2)\angle-30^\circ$ V.
2. **Find impedance.** Use radians per second and farads.

   $$Z_C=\frac{1}{j(1000)(100\times10^{-6})}=10\angle-90^\circ\,\Omega$$
3. **Divide.** Divide the magnitudes and subtract the impedance angle. Current leads voltage by $90^\circ$.

   $$I_C=\frac{1}{\sqrt2}\angle60^\circ\,\mathrm A$$
4. **Return to time.** Multiply the RMS magnitude by $\sqrt2$ to get the peak.

**Answer:** $I_C=0.7071\angle60^\circ$ A RMS and $i_C(t)=\cos(1000t+60^\circ)$ A.

</details>

**Problem: Week 10 lecture — phasor conversions** (intermediate)

Do the four conversions on slide 17. Use the inverse conversions on slide 18 to check that you can go both directions.

![Original question and circuit, PDF page 17](assets/final-study-guides/exercise-b125fbd2d5c8d2d6.webp)

<details><summary>Solution</summary>

1. **Parts a and b · read the cosine.** (a) is already cosine. In (b), $10\sin(1000t+20^\circ)=10\cos(1000t-70^\circ)$.
2. **Part c · add in rectangular form.** Both terms share the same frequency.

   $$5\angle36.87^\circ+10\angle(-53.13^\circ)\simeq(4+j3)+(6-j8)=10-j5$$
3. **Part d · convert the negative sine.** $-100\sin(\omega t+30^\circ)=100\cos(\omega t+120^\circ)$.

   $$300\angle45^\circ+100\angle120^\circ\approx162.13+j298.73$$

**Answer:** Peak phasors: (a) $170\angle-40^\circ$ V, (b) $10\angle-70^\circ$ A, (c) $11.18\angle-26.57^\circ$ A, (d) $339.90\angle61.51^\circ$ mV.

</details>

**Problem: Week 11 Tutorial Q1 — use a voltage/current pair to infer C** (intermediate)

Use the measurements to find $\omega$, phase, reactance and capacitance.

![Original question and circuit, PDF page 1](assets/final-study-guides/exercise-95bb300746119935.webp)

<details><summary>Solution</summary>

1. **Convert frequency.** The current has the same frequency as the given 50 kHz voltage.

   $$\omega=2\pi(50000)=314159\,\mathrm{rad/s}$$
2. **Read magnitude and phase.** For a capacitor, current leads voltage by $90^\circ$. Divide the two peak magnitudes and subtract their phases.

   $$Z_C=\frac{10\,\mathrm{mV}}{628.32\,\mu\mathrm A}\angle(0^\circ-90^\circ)=-j15.92\,\Omega$$
3. **Recover capacitance.** Use the magnitude in $|Z_C|=1/(\omega C)$.

   $$C=\frac1{314159(15.92)}\approx0.2\,\mu\mathrm F$$

**Answer:** $\omega=314159$ rad/s. Current phase $+90^\circ$, capacitive reactance $-15.92\,\Omega$, $C\approx0.2\,\mu\mathrm F$, $Z_C=-j15.92\,\Omega$.

</details>

### 7 · Solve AC networks with the same circuit methods

**It’s the same circuit solving you already know.** Draw the AC equivalent by replacing each inductor and capacitor with its impedance at the given $\omega$. Then write KCL, KVL or a divider exactly as in DC, with $Z$ where you would have used $R$.

- **Series:** add impedances. **Parallel:** add admittances $Y=1/Z$. Invert only if you need $Z_{\rm eq}$.
- **AC nodal:** current from $a$ to $b$ is $(V_a-V_b)/Z$. Write KCL in rectangular form.
- **AC Thévenin:** remove the load to get $V_{\rm oc}$. To find $Z_{\rm Th}$, zero independent sources and keep dependent sources active. Apply a port test when needed.
- **Purely resistive at a particular frequency:** find $Z_{\rm in}(\omega)$ with $\omega$ left symbolic. Set $\operatorname{Im}Z_{\rm in}=0$, solve for positive $\omega$, and substitute that frequency back.

**More than one frequency?** Solve one frequency at a time, with its own $Z_L$ and $Z_C$. Convert each result back to time and add the waveforms. A DC component gets its own DC circuit with $C$ open and $L$ short.

#### Example · Week 11 Tutorial Q2 — parallel branches in admittance form

![Circuit diagram](assets/final-study-guides/circuit-3e1800e59c9cf75e.svg)

One unknown node voltage sits across all three branches. The right-hand impedance already combines its series resistor and inductor.

**Convert.** At $\omega=20000$ rad/s, the three branches become $10$, $-j10$, and $8+j6$ Ω.

**Add admittances.** They share the same voltage, so the left-hand side of KCL is voltage times the sum of admittances.

$$Y_{\rm eq}=0.1+j0.1+(0.08-j0.06)=0.18+j0.04\ \mathrm S.$$

**Solve and return to time.** Divide $I_s=922\angle30^\circ$ A peak by $Y_{\rm eq}=0.1844\angle12.53^\circ$ S. The requested voltage rise is $v(t)\approx5000\cos(20000t+17.47^\circ)$ V.

Week 11 Tutorial Q2

**Problem: AC divider · Find the output and check its phase** (introductory)

A source $v_s(t)=20\cos(1000t)$ V drives a $4\,\Omega$ resistor in series with a $250\,\mu\mathrm F$ capacitor. The output is the capacitor voltage.

![Circuit diagram](assets/final-study-guides/circuit-9af0c70dda163205.svg)

<details><summary>Solution</summary>

1. **Convert.** Use peak phasors. The capacitor impedance at $1000$ rad/s is $-j4\,\Omega$.
2. **Use the divider.** The numerator is the impedance across the asked-for output.

   $$V_o=20\frac{-j4}{4-j4}=10-j10\,\mathrm V$$
3. **Return to time.** Convert the rectangular result to polar and use its peak magnitude.

   $$V_o=10\sqrt2\angle-45^\circ\,\mathrm V$$

**Answer:** $v_o(t)=10\sqrt2\cos(1000t-45^\circ)$ V.

</details>

**Problem: Week 11 Tutorial Q3 and Q4 — impedance reduction and real input impedance** (intermediate)

Do Q3 first. For Q4, leave $\omega$ symbolic until you have the input impedance.

![Original question and circuit, PDF page 5](assets/final-study-guides/exercise-8e15f39bd5bc63cf.webp)

![Original question and circuit, PDF page 7](assets/final-study-guides/exercise-3365b5889a88933c.webp)

<details><summary>Solution</summary>

1. **Q3 · combine the four inside branches.** Use admittance inside the parallel block and impedance for the two parts outside it.

   $$Y_p=\frac1{6-j2}+\frac1{4+j12}+\frac15+\frac1{j10}=0.375-j0.125$$
2. **Q3 · add series pieces, then invert.** $1/Y_p=2.4+j0.8\,\Omega$. Add the top and bottom series impedances.

   $$Z_{ab}=13.6-j12.8+2.4+j0.8=16-j12\,\Omega$$
3. **Q4 · keep frequency symbolic.** The inductor is in series with the parallel resistor and capacitor.

   $$Z_{ab}=j\omega L+\frac R{1+j\omega RC}$$
4. **Q4 · cancel the imaginary part.** Multiply the fraction top and bottom by $1-j\omega RC$, then set the imaginary part of the complete impedance to zero.

   $$\omega L-\frac{\omega R^2C}{1+(\omega RC)^2}=0$$
5. **Q4 · read the real part.** The positive solution is $3.00\times10^5$ rad/s, so $\omega RC=0.75$.

   $$\operatorname{Re}Z_{ab}=\frac{100}{1+0.75^2}=64\,\Omega$$

**Answer:** Q3: $Y_{ab}=40+j30$ mS or $50\angle36.87^\circ$ mS. Q4: $\omega=300000$ rad/s and $Z_{ab}=64\,\Omega$.

</details>

**Problem: Week 11 lecture slides 11, 13 and 17 — equivalents, nodal and superposition** (intermediate)

Do slide 11 first for an AC Thévenin equivalent, then slide 13 for branch currents. Finish with both cases on slide 17.

![Original question and circuit, PDF page 11](assets/final-study-guides/exercise-5582dd4b36865dbe.webp)

![Original question and circuit, PDF page 13](assets/final-study-guides/exercise-ff7f7a40f270042c.webp)

![Original question and circuit, PDF page 17](assets/final-study-guides/exercise-b9543c7c42c972de.webp)

<details><summary>Solution</summary>

1. **Slide 11 · open the port.** Ground $b$ and write KCL at $x$ and $a$. The dependent voltage source fixes its top node at $10V_x$.

   $$\begin{gathered}(V_x-120)/12+V_x/60+(V_x-V_a)/(-j40)=0\\(V_a-V_x)/(-j40)+(V_a-10V_x)/120=0\end{gathered}$$
2. **Slide 11 · test the same port.** Short 120 V, force $V_a=1$ V, solve the first KCL equation again, and use the second equation's left side as $I_{\rm test}$.

   $$V_{\rm Th}=784-j288\,\mathrm V,\quad Z_{\rm Th}=1/I_{\rm test}=91.2-j38.4\,\Omega$$
3. **Slide 13 · write the two nodes.** Let $A$ be the 10 Ω top and $B$ the capacitor top. Then $I_x=(A-B)/(1+j2)$ and the rightmost node is $20I_x$.

   $$A/10+I_x=10.6,\qquad B/(-j5)+(B-20I_x)/5=I_x$$
4. **Slide 13 · recover the requested currents.** The node equations give $A=68.4-j16.8$ V and $B=68-j26$ V.

   $$\begin{gathered}I_a=6.84-j1.68\,\mathrm A,\quad I_b=-1.44-j11.92\,\mathrm A\\I_c=5.2+j13.6\,\mathrm A\end{gathered}$$
5. **Slide 17 · solve each frequency separately.** Use $H_C=Z_C/(2+Z_L+Z_C)$. The $\omega=1$ source gives $-1-j$ V. At $\omega=2$, $Z_L=j8$ and $Z_C=-j$, so the second cosine gives $1\angle-119.05^\circ$ V. For part (b), the 10 V DC source gives 10 V across the open capacitor.

**Answer:** Slide 17(a): $v_C=\sqrt2\cos(t-135^\circ)+\cos(2t-119.05^\circ)$ V. Slide 17(b): $v_C=10+\sqrt2\cos(t-135^\circ)$ V. Slides 11 and 13 are solved above.

</details>

**Problem: Nilsson P9.55 — time-domain output from nodal phasors** (intermediate)

Use the source's frequency to build the complex branch admittances. Then convert your solved voltage back to $v(t)$.

![Original question and circuit, PDF page 394](assets/final-study-guides/exercise-2ceb4d7fe50b36d3.webp)

<details><summary>Solution</summary>

1. **Convert using peak values.** At $\omega=50000$, the current source is 10 A, the sine voltage source is $-j100$ V, $Y_C=j0.45$ S, and $Y_L=1/(j5)=-j0.2$ S.
2. **Write the top-node KCL.** The right resistor connects to $-j100$ V. The remaining passive branches connect to ground.

   $$V/5+j0.45V-j0.2V+(V+j100)/20=10$$
3. **Solve and return to time.** Collect the coefficient of $V$ and divide. Put the common frequency back in the cosine.

   $$V=\frac{10-j5}{0.25+j0.25}=10-j30\,\mathrm V$$

**Answer:** $v(t)=31.62\cos(50000t-71.57^\circ)$ V.

</details>

### 8 · AC power, power factor and maximum transfer

Mark the current entering the load's $+$ terminal. Convert the voltage and current phasors to **RMS**, then use $S=VI^*=P+jQ$. Conjugating $I$ flips its angle, so the angle of $S$ is $\theta_v-\theta_i$.

- $P=\operatorname{Re}S$ is average power in watts.
- $Q=\operatorname{Im}S$ is reactive power in var. A consuming inductive load has $Q>0$ and lagging current. A consuming capacitive load has $Q<0$ and leading current.
- $|S|$ is apparent power in VA. For a consuming load, $\mathrm{pf}=P/|S|$. Give the power factor together with **leading** or **lagging**.

If you are given peak phasors and keep them as peak, use $S=VI^*/2$.

```graph
title "Power triangle for an 8 kW lagging load"
x 0 11 label="$P$ (kW)"
y 0 8 label="$Q$ (kvar)"
segment "0" "0" "8" "0" color=1
segment "8" "0" "8" "6" color=2
arrow "8" "6" x0="0" y0="0" label="10 kVA" color=3
text "4" "0.8" "$8\,\mathrm{kW}$"
text "9.2" "3" "$6\,\mathrm{kvar}$"
```

**Pick the equation from the givens.** If you know $I$ and $Z$, use $S=|I|^2Z$. If you know $V$ and $S$, use $I=(S/V)^*$. For several loads, add their $P$ values and their **signed** $Q$ values before finding $|S|$ or power factor.

Instantaneous power is the product $v(t)i(t)$. For RMS magnitudes $V,I$, its average is $VI\cos(\theta_v-\theta_i)$. The remaining term oscillates at twice the supply frequency.

**Power-factor correction:** first find the total $P+jQ$ at the load terminals. A parallel capacitor supplies negative $Q$. For unity power factor in a net inductive load, choose $\omega C|V_{\rm load}|^2=Q_{\rm load}$. For a non-unity target, find the signed target $Q=P\tan\theta$ and subtract the current $Q$ to get the capacitor's required contribution. Use the **load's RMS voltage**. At fixed load voltage, the same real power then draws less current, so line loss $|I|^2R_{\rm line}$ falls.

**AC maximum power:** first find $V_{\rm Th}$ and $Z_{\rm Th}=R_{\rm Th}+jX_{\rm Th}$ at the load port. For $R_{\rm Th}>0$, a freely adjustable load uses $Z_L=R_{\rm Th}-jX_{\rm Th}$. The reactances cancel and the resistances match. Then $P_{\max}=|V_{\rm Th,rms}|^2/(4R_{\rm Th})$.

If only a resistor is allowed, choose $R_L=|Z_{\rm Th}|$. The reactance is still present in the current calculation. Use $P_L=|V_{\rm Th}/(Z_{\rm Th}+R_L)|^2R_L$.

#### Example · Week 12 lecture — from power factor to impedance

1. **Read the givens.** $P=8$ kW, $\mathrm{pf}=0.8$ lagging, and $|V|=240$ V RMS.
2. **Find complex power.** $|S|=8/0.8=10$ kVA. By the triangle, $|Q|=\sqrt{10^2-8^2}=6$ kvar. Lagging means positive $Q$, so $S=8000+j6000$ VA.
3. **Recover current and impedance.** Take voltage at angle zero. $I=(S/V)^*=33.33-j25$ A. Then $Z=V/I=4.608+j3.456\,\Omega$. The positive imaginary part agrees with lagging current.

Week 12 lecture, slide 17

**Problem: AC power warm-up · Find what the line delivers** (introductory)

A load of $6+j8\,\Omega$ has $I=5\angle0^\circ$ A RMS entering its positive terminal. Find the load voltage, $P$, $Q$, $|S|$ and power factor.

<details><summary>Solution</summary>

1. **Find voltage.** Multiply the current by the actual impedance, including its imaginary part.

   $$V=5(6+j8)=30+j40\,\mathrm V$$
2. **Find power.** The squared RMS current is $25$.

   $$S=|I|^2 Z=150+j200\,\mathrm{VA}$$
3. **Read the triangle.** The apparent power is $\sqrt{150^2+200^2}=250$ VA. Positive $Q$ means lagging.

   $$\mathrm{pf}=150/250=0.6$$

**Answer:** $V=50\angle53.13^\circ$ V RMS. $P=150$ W, $Q=200$ var, $|S|=250$ VA, and power factor $0.6$ lagging.

</details>

**Problem: Week 12 lecture slide 21 — power in a load and transmission line** (intermediate)

Calculate line current, load voltage and complex power for both impedances.

![Original question and circuit, PDF page 21](assets/final-study-guides/exercise-6e06dfa7762c23e3.webp)

<details><summary>Solution</summary>

1. **Find the common series current.** Use the given 250 V as an RMS phasor. Add the impedances before dividing.

   $$I_L=\frac{250}{40+j30}=4-j3=5\angle-36.87^\circ\,\mathrm A$$
2. **Find the load terminal voltage.** Multiply by the load impedance alone.

   $$V_L=(4-j3)(39+j26)=234-j13\,\mathrm V$$
3. **Use the squared current for each impedance.** The line and load carry the same RMS current.

   $$S_L=25(39+j26)=975+j650,\quad S_{\rm line}=25(1+j4)=25+j100$$
4. **Check source power.** The current exits the source's positive terminal. By the delivery reference, $V_s I_L^*=250(4+j3)=1000+j750$ VA, which equals line plus load.

**Answer:** $I_L=4-j3$ A and $V_L=234-j13$ V RMS. The source supplies $1000$ W and $750$ var.

</details>

**Problem: Week 12 lecture slide 22 — combine loads and correct power factor** (intermediate)

Start with each load's signed complex power. Compute the before-and-after line current using the voltage shown in the diagram.

![Original question and circuit, PDF page 22](assets/final-study-guides/exercise-5b04f785143ade69.webp)

<details><summary>Solution</summary>

1. **Give each Q its sign.** Load 1 is leading, so $S_1=8-j6$ kVA. For load 2, $P_2=20(0.6)=12$ kW and lagging means $Q_2=+16$ kvar.

   $$S_{\rm loads}=20+j10\,\mathrm{kVA},\qquad \mathrm{pf}=20/\sqrt{500}=0.894\ {\rm lagging}$$
2. **Before correction.** Use the given 250 V RMS at the load bus. The line resistance is 0.05 Ω.

   $$|S|=22.36\,\mathrm{kVA},\quad |I_s|=89.44\,\mathrm A,\quad P_{\rm line}=400\,\mathrm W$$
3. **Cancel the load's reactive power.** The capacitor must contribute $-10000$ var at the same load voltage.

   $$C=\frac{10000}{2\pi(60)(250)^2}=424.4\,\mu\mathrm F$$
4. **After correction.** The load bus has $S=20+j0$ kVA. The series line still has its own reactance.

   $$|S|=20\,\mathrm{kVA},\quad |I_s|=80\,\mathrm A,\quad P_{\rm line}=320\,\mathrm W$$

**Answer:** $C\approx424\,\mu\mathrm F$ for unity power factor at the load bus. Line loss drops by $80$ W.

</details>

**Problem: AC matching warm-up · Read what the load is allowed to be** (introductory)

The port has $V_{\rm Th}=20\angle0^\circ$ V RMS and $Z_{\rm Th}=4+j3\,\Omega$. Find the optimum load and delivered power if it can be complex. Repeat if it has to be a resistor.

<details><summary>Solution</summary>

1. **Match a complex load.** Cancel the series reactance and match the resistance. The remaining series resistance is 8 Ω.

   $$Z_L=4-j3\,\Omega,\qquad P_L=(20/8)^2(4)=25\,\mathrm W$$
2. **Match a resistor.** Use the magnitude of $Z_{\rm Th}$, so $R_L=5\,\Omega$. Include the source reactance in the total impedance.

   $$P_L=\frac{20^2}{9^2+3^2}(5)=\frac{200}{9}\,\mathrm W$$

**Answer:** Complex load $4-j3\,\Omega$: $25$ W. Resistor $5\,\Omega$: about $22.22$ W.

</details>

**Problem: Nilsson P10.47 — compare resistive and conjugate matching** (intermediate)

Find the equivalent seen by the load, then compare the power for the two allowed load types.

![Original question and circuit, PDF page 434](assets/final-study-guides/exercise-f77978cc53a00dd4.webp)

<details><summary>Solution</summary>

1. **Open the port for the voltage.** Call the load node $a$ and the inductor voltage $V_\phi$. The port KCL includes the controlled current flowing into $a$.

   $$\begin{gathered}(V_\phi-600)/10+V_\phi/(j10)+(V_\phi-V_a)/(-j20)=0\\(V_a-V_\phi)/(-j20)-V_\phi/20=0\end{gathered}$$
2. **Test the port for impedance.** Zero the independent 600 V source and set $V_a=1$. Reuse the first equation. The left side of the port equation now equals the test current.

   $$V_{\rm Th}=720+j240\,\mathrm V,\qquad Z_{\rm Th}=1/I_{\rm test}=12-j16\,\Omega$$
3. **If the load must be real.** Choose $R_o=|12-j16|=20\,\Omega$. Use the full impedance to calculate current.

   $$P_o=20\left|\frac{720+j240}{32-j16}\right|^2=9000\,\mathrm W$$
4. **If a complex load is allowed.** Choose $Z_o=12+j16\,\Omega$. The total impedance becomes $24\,\Omega$ and the load current is $30+j10$ A RMS.

   $$P_o=12|30+j10|^2=12000\,\mathrm W$$
5. **Check the original circuit's developed power.** The matched port voltage is $200+j600$ V. Substitution into the original node equation gives $V_\phi=200+j200$ V, so the internal 10 Ω resistor absorbs 20 kW. The reactive elements average zero. Both sources deliver average power, totaling 32 kW.

   $$100(12/32)=37.5\%$$

**Answer:** $R_o=20\,\Omega$ gives 9 kW. $Z_o=12+j16\,\Omega$ gives 12 kW, which is 37.5% of the original circuit's developed power.

</details>

### Mixed practice before the final

1. **First-order switching.** Do the original RC two-switch problem and Week 9 Tutorial Q3 cold. Write each interval's starting value, final value and time constant before computing anything.
2. **RLC.** Do Week 10 Tutorial Q2, then take a different damping case from the Week 9 current-step problem. For each, write $x(0^+)$, $x'(0^+)$ and $x_f$ before finding any roots.
3. **AC.** Do Nilsson P9.55 and Week 12 slide 22. Then do either the AC matching warm-up or P10.47. Check peak versus RMS before every power calculation.
4. **DC check.** Redo Midterm 1 Q1 or Q2. Before opening the solution, check your current arrows and write whether the calculated power is absorbed or delivered.

On a second pass, redo the problem where you missed the first setup step, using a blank page.
