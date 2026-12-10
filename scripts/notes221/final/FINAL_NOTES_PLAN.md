# ELEC 221 Final: plan for the three new-material notes

Written 2026-12-05 for the writing agent. It covers everything taught **after Midterm 2**. Midterm 2 tested textbook 6.1–6.3, 7.1–7.5 and 8.1–8.3 (inductors and capacitors, RL/RC, parallel RLC).

| Note | Title | Textbook | Lectures | Tutorials |
|---|---|---|---|---|
| 1 | **Final · 1. RL/RC Review and Series RLC Circuits** | 8.4 | Eren W9 p10–20; Bakhshai W8 p30–38 | Week 9 Tutorial (RL/RC), Week 10 Tutorial |
| 2 | **Final · 2. Phasors and AC Circuit Analysis** | 9.1–9.9 | Eren W10, W11; Bakhshai W9 (Section 0011) | Week 11 Tutorial |
| 3 | **Final · 3. AC Power** | 10.1–10.6 | Eren W12; Bakhshai W10, W11 (Sec001) | none (use textbook) |

The order 1 → 2 → 3 is also the study order. Note 1 finishes the time-domain (switching) chapter. Note 2 introduces the frequency domain. Note 3 uses Note 2's phasors to compute power.

---

## 0. About the student and what they want

- They did well on Midterm 1 (DC: KVL/KCL, node, mesh, Thévenin, superposition) and **badly on Midterm 2 (RL, RC and RLC circuits)**. Note 1 should therefore be the most careful and explicit, especially about signs and initial conditions.
- The final is "heavily inspired by the tutorials and textbook". **Practice comes only from lectures, tutorials and the textbook.** Do not invent practice problems. The only exception is a tiny made-up example (one or two lines) whose sole job is to introduce an idea, such as "convert 5 sin(10t) to a cosine".
- **Optimise for solving final-exam problems, not for understanding.** Teach rules in the form "when you see X, do Y". Explain *why* only when the student would otherwise solve the problem wrong. For example, the sign rule in Note 1 needs a sentence of why; "where phasors come from" does not. Cut derivations, theory, intuition paragraphs and "Why?" boxes. If a sentence does not help solve a problem, delete it.
- They want a **systematic method, not "notice that…" leaps**. Every solution uses the same named steps, in the same order, every time.
- **Mnemonics are fine when they genuinely help solve problems.** Use one where it saves a real mistake, but don't turn everything into a mnemonic. Recommended:
  - **"ELI the ICE man"**: in an inductor (L), voltage (E) comes before current (I); in a capacitor (C), current comes before voltage. Use it in Note 2 (lead/lag) and Note 3 (lagging pf = inductive, leading = capacitive).
  - **"Add in rectangular, multiply in polar"** for phasor arithmetic.
  - Add no others unless one is clearly useful.
- Explain each new rule once, briefly, then let examples and practice do the rest. Do not repeat an explanation.
- **Each note is ONE smooth guide, not a set of sections.** The student memorises headings as separate topics, so headings fragment the material for them.
  - **No headings in the teaching part.** The whole teaching part is one continuous flow. The only headings in a note are **"Final practice"** and **"★ checklist"** (2 H2s, nothing else, no H3).
  - The "Parts A, B, C…" in this plan are **ordering units for you, not headings**. Do not print "Part A" anywhere.
  - Move between stages with a linking sentence that says what new kind of problem the student can now solve, for example "You can now do any first-order switch question. A series RLC question uses exactly the same snapshots, plus one more number at t = 0⁺."
  - Bold lead-in words at the start of a paragraph are fine to help scanning ("**Sign rule.**", "**New case: two sources at different frequencies.**"). Worked examples and Try-its are blocks, not headings.
- **Build up, and reinforce.** Each stage lets the student solve one more type of problem and **reuses the earlier steps by name**. Each new example should visibly use the earlier steps: Note 1's series RLC examples run the same Before/Final/Start snapshots as the RL/RC review; Note 2's circuit methods reuse Midterm 1's node/mesh/Thévenin; Note 3 starts every power problem with Note 2's phasor recipe.
  - By the end of the note, the student can solve every question type in it.
  - The final practice set **mixes** the types, so that new problems also exercise the earlier ones.
- Difficulty ramps up gradually: rule → tiny example → lecture example → Try it. The final practice set runs from easy to medium. Nothing should be harder than the tutorial problems.

## 1. Writing rules that apply to all three notes

### 1.1 Shape of a note

1. **Intro (2–3 sentences, no heading).** Say which exam questions this note teaches you to solve. No "What you'll learn" table.
2. **The guide (no headings).** Follow the plan's Parts in order, as one continuous flow. For each stage:
   - the rule: one display equation or a small table, plus 1–2 sentences of "when you see this, do that";
   - a worked example, preferably a ★ lecture example, solved with the note's step names;
   - one or two "Try it" problems, ★ lecture or tutorial problems, each with a collapsible solution.
3. **"When you see → do" table (end of the guide, before Final practice).** One row per question type in the note, with the first move to make. This is the student's exam cheat card. Keep it to about 8–12 rows.
4. **Final practice (H2).** Open it with the step names as one line. Then list 8–10 problems in rising difficulty, mixed types, each with a collapsible full solution and a one-line answer.
5. **★ checklist (H2, last).** A table of every ★ lecture and tutorial problem in the note, with its source. The student uses it as a final-run list.

### 1.2 Problem tags and sources

- Mark lecture and tutorial problems with ★ and name their source in the problem title, for example "★ Week 10 Tutorial Q1" or "★ Eren Week 9 lecture, p19". Mark textbook problems by number, for example "Textbook P8.44 (p. 313)".
- **Textbook page numbers.** The PDF page equals the printed page + 26: printed p. 313 is PDF page 339. Before you write a textbook problem, open its page with `source_page` and read the figure's values and polarities yourself. The values in this plan were read from those figures, but check them.
- Draw **every circuit** in the schematic language and confirm it with `schematic_check`, including polarities, current arrows and the switch position before and after t = 0. Put the question text before each figure.
- Cite sparingly: one citation per problem (its page) is enough.

### 1.3 Solutions

- Use the note's **step names in bold**, in the same order every time (see each note). If a step is trivial, still write it in one line, so the student practises the habit.
- Show the substitution with numbers and units. Round to 4 significant figures and keep angles to 2 decimals.
- Every answer in this plan has been checked numerically. If you get something different, re-read the figure; do not silently change the answer. Where a source is wrong, say so briefly (see §5, Errata).
- Answers in collapsible solutions are Markdown: wrap LaTeX in `$…$`.
- Use the course notation (it matches the Midterm 2 formula sheet): α, ω₀, ω_d, s₁,₂; natural constants A₁, A₂ / B₁, B₂ / D₁, D₂; step-response constants with primes A₁′ …; final value x_f (V_f or I_f); phasors in bold capitals (**V**, **I**); Z = R + jX; Y = G + jB; S = P + jQ.

### 1.4 Things to avoid

- Shortcut formulas presented as things to memorise, such as Tutorial 10's closed form v_o = −V_g/(RCω_d)·e^{−αt} sin ω_d t. Derive results from the method instead. Mentioning that a closed form exists is fine.
- Topics that were not taught: transformers (9.10–9.11), phasor diagrams (9.12), op-amp phasor circuits, integrating amplifiers (8.5), Bakhshai's "SWAT" method, "design with Appendix H" problem parts.
- Theory, derivations, "where this comes from", intuition paragraphs and "Why?" boxes. If the student needs a formula, give it as a rule. **Wherever this plan says "Why?" box, derivation or "explain", only keep what helps solve the problem.**
- Headings, other than "Final practice" and "★ checklist".

---

## 2. Note 1: **Final · 1. RL/RC Review and Series RLC Circuits**

**Intro (2–3 sentences).** Every switching question is solved the same way: take three snapshots (just before, just after, long after the switch), then join them with the right time function. The note first drills this on RL/RC (Week 9 Tutorial), then reuses the same snapshots for series RLC.

**"When you see → do" rows for this note:** switch + one L or C → snapshots, τ = L/R_Th or R_Th·C; dependent source in the R_Th → test source; several switching times → the end of one interval is the start of the next; R, L, C in one loop after the switch → series RLC: α = R/2L, ω₀ = 1/√LC; source in the loop → step, track v_C (V_f = V); no source → natural, track i; asked for v_L, v_R or i_C → find i_L or v_C first, then differentiate; "maximum" or "how long until peak" → set the derivative to 0; R chosen for critical damping → α = ω₀; roots given → α and ω₀² from the roots.

**Step names for the whole note (bold in every solution):**
**Before** (t = 0⁻ circuit: L = short, C = open, find i_L(0⁻) and v_C(0⁻)) → **Shape** (first order: τ; second order: α, ω₀ and which damping) → **Final** (t → ∞ circuit, x_f) → **Start** (t = 0⁺ circuit: x(0⁺), and for RLC also dx/dt(0⁺)) → **Constants** → **Answer** (write x(t), then any other quantity derived from it).

### Part A: The snapshot method (RL/RC review through Tutorial 9)

Goal: solve any first-order switching question with the same steps.

- Rules table (keep it short):

  | | Inductor | Capacitor |
  |---|---|---|
  | Never jumps | i_L | v_C |
  | DC steady state | short circuit | open circuit |
  | at t = 0⁺ acts like | current source i_L(0⁻) | voltage source v_C(0⁻) |
  | v–i | v = L di/dt | i = C dv/dt |

- First order: x(t) = x_f + [x(t₀) − x_f] e^{−(t−t₀)/τ}, with τ = L/R_eq or R_eq·C. R_eq is the Thévenin resistance seen by the L or C. If the circuit has a dependent source, find R_eq with a test source.
- **Sign rule (state it once, clearly; it is the student's main source of errors):** if the reference current enters the + terminal of the L or C, use i = C dv/dt and v = L di/dt. If it leaves the + terminal, put a minus sign in front.
- Worked example: **★ Week 9 Tutorial Q1** (p1–3). The circuit has a 20 mA source, 10/15/5 Ω, a 4 mH inductor, a switch closing at t = 0 onto 8 Ω, a 9i_Δ dependent source and a 50 mA source.
  - Before: i_L(0) = 20 mA·15/(15+5) = 15 mA.
  - Start: node equations at 0⁺ with the inductor as a 15 mA source. There are three equations in three unknowns (V_A, v_o, i_Δ): V_A = 15 mV, **v_o(0⁺) = −80 mV**, i_Δ = 4 mA. The value v_o(0⁺) jumps, which is allowed because it is not i_L.
  - Final: v_o(∞) = 0, because the inductor is a short.
  - Shape: deactivate the independent sources and apply a test voltage V_T. This gives i_Δ = V_T/80 and **R_Th = 16 Ω**, so τ = 4 mH/16 Ω = 0.25 ms.
  - Answer: **v_o(t) = −80 e^{−4000t} mV**.
- Try it: **★ Week 9 Tutorial Q3** (p7–9), sequential switching. Here x(t₀) is the end value of the previous interval.
  - 0–10 ms: τ = 10 ms, i_L = 10e^{−100t} A, so i_L(10 ms) = 3.679 A.
  - 10–20 ms: 5‖20 = 4 Ω, τ = 12.5 ms, so i_L(20 ms) = 1.653 A.
  - After 20 ms: τ = 10 ms, so i_L(25 ms) = 1.003 A.
  - v₀ = −5 i_L ≈ **−5.01 V**. The answer sheet says −5.003 V; the difference is rounding.

### Part B: Series RLC: what changes from parallel

Goal: recognise a series RLC circuit and find its shape.

- Rule to state: **how to recognise a series RLC circuit after the switch**: R, L and C sit in one loop and carry the same current i. Then use the table below.
- Comparison table (the core of this Part):

  | | Parallel RLC (Midterm 2) | Series RLC (new) |
  |---|---|---|
  | Shared quantity | voltage v | current i |
  | Natural response: track | v (or i_L) | i |
  | Step response: track | i_L → I_f = I | v_C → V_f = V |
  | α | 1/(2RC) | **R/(2L)** |
  | ω₀ | 1/√(LC) | 1/√(LC) (same) |
  | Roots | s₁,₂ = −α ± √(α² − ω₀²) | same |
  | Second initial value | dv/dt(0⁺) = i_C(0⁺)/C | **di/dt(0⁺) = v_L(0⁺)/L** (KVL at 0⁺) or dv_C/dt(0⁺) = i(0⁺)/C |

- The three shapes table (same as parallel): overdamped α > ω₀ gives A₁e^{s₁t} + A₂e^{s₂t}; critical α = ω₀ gives D₁te^{−αt} + D₂e^{−αt}; underdamped α < ω₀ gives e^{−αt}(B₁cos ω_d t + B₂ sin ω_d t) with ω_d = √(ω₀² − α²). For a step response, add x_f in front and prime the constants.
- Small example: **★ Eren W9 p16**. With 0.1 μF and 100 mH, ω₀ = 10 000 rad/s. For R = 500, 2000 and 3500 Ω, α = 2500, 10 000 and 17 500 s⁻¹, giving underdamped, critical and overdamped. Then say the opposite trend from parallel in words: in series, bigger R means more damping.

### Part C: Natural and step response, step by step

Goal: run the six steps on the two lecture examples.

- Worked example 1: **★ Eren W9 p14–15 (textbook Example 8.11)**. A 0.1 μF capacitor charged to 100 V discharges through 100 mH + 560 Ω when the switch closes. Find i(t) and v_C(t).
  - Before: v_C(0⁻) = 100 V, i(0⁻) = 0.
  - Shape: α = 560/(2·0.1) = 2800 s⁻¹ < ω₀ = 10 000, so underdamped with ω_d = 9600 rad/s.
  - Final: 0, because there is no source.
  - Start: i(0⁺) = 0. KVL around the loop at 0⁺ gives v_L(0⁺) = v_C(0⁺) − R·i(0⁺) = 100 V, so di/dt(0⁺) = 100/0.1 = 1000 A/s. The current leaves the capacitor's + plate.
  - Constants: B₁ = 0 and ω_d B₂ − αB₁ = 1000, so B₂ = 0.1042 A.
  - Answer: **i = 104.2 e^{−2800t} sin 9600t mA**. Then v_C = V₀ − (1/C)∫i dt, or KVL, gives **v_C = e^{−2800t}(100 cos 9600t + 29.17 sin 9600t) V**.
  - One sentence: the lecture's next slide (p15) writes V₀ = −100 V because its current arrow enters the capacitor's + terminal. Apply the sign rule to the arrows as drawn and you get the same answer either way.
- Worked example 2: **★ Eren W9 p19–20 (textbook Example 8.12)**. A 48 V step is applied to 100 mH, 280 Ω and 0.4 μF with no initial energy. Find v_C(t).
  - Shape: α = 1400 s⁻¹, ω₀ = 5000, so underdamped with ω_d = 4800 rad/s.
  - Final: V_f = 48 V.
  - Start: v_C(0⁺) = 0, and dv_C/dt(0⁺) = i(0⁺)/C = 0.
  - Constants: 0 = 48 + B₁′ gives B₁′ = −48. Then 0 = −αB₁′ + ω_d B₂′ gives B₂′ = −14.
  - Answer: **v_C = 48 − 48e^{−1400t} cos 4800t − 14e^{−1400t} sin 4800t V**. Then i = C dv_C/dt = **100 e^{−1400t} sin 4800t mA** (show that the cosine terms cancel).
- Rule: **always solve for the continuous quantity first (i_L or v_C), then derive everything else from it.** Teach only this route; skip Bakhshai's alternative routes.

### Part D: Quantities that are not continuous, and their maximum

Goal: get v_L, v_R or any other quantity, and find when it peaks.

- Rule: first find the continuous quantity (i_L or v_C) with the six steps. Then **derive**: v_L = L di/dt, i = C dv_C/dt, v_R = Ri. For a maximum, set the derivative of that quantity to 0 and solve for t.
- Worked example: **★ Week 10 Tutorial Q1** (p1–3; textbook P8.58 with other values). V_g = −72 V, R = 4800 Ω, L = 64 mH, C = 4 nF. The switch across C opens at t = 0, and v_o is across L.
  - Before: C is shorted and L is a short, so i_L(0⁻) = V_g/R = −15 mA and v_C(0⁻) = 0.
  - Shape: α = 37 500 s⁻¹, ω₀² = 3.906×10⁹, so underdamped with ω_d = 50 000 rad/s.
  - Final: I_f = 0, because C blocks DC.
  - Start: i_L(0⁺) = −15 mA. KVL at 0⁺ gives v_L(0⁺) = V_g − R·i_L − v_C = −72 + 72 − 0 = 0, so di_L/dt(0⁺) = 0.
  - Constants: B₁ = −0.015 A and B₂ = αB₁/ω_d = −0.01125 A.
  - Answer: i_L = −(15 cos 50 000t + 11.25 sin 50 000t) e^{−37 500t} mA. Then v_o = L di_L/dt = **75 e^{−37 500t} sin 50 000t V** (show the cosine terms cancel).
  - Maximum: dv_o/dt = 0 gives tan(ω_d t) = ω_d/α, so **t = 18.55 μs** and **v_o,max = 29.93 V**.
- Try it: the same tutorial part (d) with R = 480 Ω. α = 3750 s⁻¹, ω_d = 62 387 rad/s, v_o = 601.1 e^{−3750t} sin 62 387t V, t = 24.22 μs, v_max = 547.9 V.

### Part E: Final practice (easy → medium, mixed)

Open with the step checklist: Before → Shape → Final → Start → Constants → Answer, plus the sign rule. Solutions must follow it exactly.

1. **Textbook P8.44** (printed p. 313). 70 V and 50 Ω charge a 200 nF capacitor in position a. In position b the capacitor discharges through 200 Ω + 100 mH; find i(t). α = 1000, ω_d = 7000, i(0⁺) = 0, di/dt(0⁺) = 70/0.1 = 700 A/s. **i = 100 e^{−1000t} sin 7000t mA.**
2. **Textbook P8.53** (p. 314). 4 Ω, 40 mH and 10 mF in series; the source drops from 200 V to 100 V at t = 0. Before: v_o = 200 V, i = 0. α = 50 = ω₀, so the response is **critically damped**. v_o = 100 + D₁′te^{−50t} + D₂′e^{−50t}, with D₂′ = 100 and D₁′ − 50D₂′ = 0, so D₁′ = 5000. **v_o = 100 + 5000t e^{−50t} + 100e^{−50t} V.**
3. **Textbook P8.45** (p. 314). The switch opens; the 5 kΩ + 1 H + 250 nF loop is left.
   - Before: i_o = 120/8k = 15 mA and v_o = 75 V.
   - α = 2500, ω₀ = 2000, so overdamped with s = −1000 and −4000.
   - KVL at 0⁺: L di_o/dt = v_o − 5000·i_o = 0.
   - **i_o = 20e^{−1000t} − 5e^{−4000t} mA**, and **v_o = 5000 i_o + L di_o/dt = 80e^{−1000t} − 5e^{−4000t} V** (check: v_o(0) = 75).
4. **Textbook P8.42** (p. 313). Critical damping sets R: R = 2√(L/C) = **2500 Ω** (ω₀ = 5000).
   - Start: v_C(0) = 90 V, i(0) = 24 mA. i leaves the + plate, so dv_C/dt(0⁺) = −i(0)/C = −150 000 V/s.
   - KVL also gives di/dt(0⁺) = (90 − 2500·0.024)/0.25 = **120 A/s**.
   - **v_C = (90 + 300 000t) e^{−5000t} V** and i = (24 + 240 000t) e^{−5000t} mA.
5. **Textbook P8.49 + P8.50** (p. 314). Position a: v_C = 80·15/(9+15) = 50 V and i = 0. Position b: a 100 V step through 80 Ω and 5 mH. α = 8000, ω₀ = 10⁴, so underdamped with ω_d = 6000. **v_C = 100 − 50e^{−8000t} cos 6000t − 66.67e^{−8000t} sin 6000t V.** Then i = C dv_C/dt = **1.667 e^{−8000t} sin 6000t A.**
6. **★ Week 9 Tutorial Q2** (p4–6), RC with capacitors in series. Before: the 30 nF capacitor is at 120 V. At 0⁺: v_o = 120 V. Final: v_o = 30 V. C_eq = 30‖60 (series) = 20 nF, R_eq = 60k‖120k = 40 kΩ, τ = 0.8 ms. **v_o = 30 + 90e^{−1250t} V.** For v₁, the current is i = 2.25e^{−1250t} mA, and v₁ = (1/60 nF)∫i dt = **30 − 30e^{−1250t} V**.
7. **★ Week 10 Tutorial Q2** (p4–5), parallel RLC with two synchronised switches (mixed review).
   - Before: v_C = 150·3750/11 250 = 50 V; i_L = 100 mA (the source's whole current through the shorted L).
   - After: R_eq = 7.5k‖3750 = 2500 Ω, α = 800, ω₀ = 1000, so underdamped with ω_d = 600. I_f = 150/7.5k = 20 mA.
   - di_L/dt(0⁺) = v_C(0⁺)/L = 12.5 A/s, so B₁′ = 80 mA and B₂′ = 127.5 mA.
   - **i_L = 20 + 80e^{−800t} cos 600t + 127.5e^{−800t} sin 600t mA.**
8. **Textbook P8.41** (p. 313), reverse problem. From the roots −4000 and −16 000: α = 10 000 and ω₀² = 6.4×10⁷, so **L = 0.5 H** and **R = 10 kΩ**.
   - From W = ½CV₀²: V₀ = 24 V. Then i(0) = 0 and di/dt(0⁺) = 48 A/s.
   - **i = 4(e^{−4000t} − e^{−16 000t}) mA.** Its peak is at **t = ln 4/12 000 = 115.5 μs**, where **i_max = 1.890 mA**.
   - **v_L = −8e^{−4000t} + 32e^{−16 000t} V.**

**★ checklist:** Tutorial 9 Q1–Q3; Tutorial 10 Q1 (both R values) and Q2; Eren W9 p14, p16 and p19 examples.

---

## 3. Note 2: **Final · 2. Phasors and AC Circuit Analysis**

**Intro (2–3 sentences).** With sinusoidal sources, change every source to a phasor and every L and C to an impedance. Then solve the circuit with exactly the Midterm 1 methods you already know (dividers, node, mesh, Thévenin, superposition), and change the answer back to a cosine.

**"When you see → do" rows:** sine source → convert to cosine first; sum of sinusoids at the same ω → add the phasors; "impedance/admittance seen at a,b" → combine Z in series/parallel; "purely resistive" or "in phase" → set Im Z = 0 and solve for ω; one source, simple network → divider; 2+ nodes or meshes → node or mesh, as in Midterm 1; "Thévenin/Norton" → V_oc, then I_sc (or a test source if there's a dependent source); sources at different ω → superposition, add in the time domain; DC source mixed in → L short, C open for that part.

**Step names (bold in every circuit solution):**
**ω** (read it from the source) → **Phasors** (every source in cosine form, then to Vm∠φ) → **Impedances** (Z for each element at this ω) → **Solve** (choose the DC method you would use) → **Back to time** (Vm∠φ → Vm cos(ωt + φ)).

### Part A: Sinusoids and RMS

Goal: read and write a sinusoid, and compute rms values.

- v = V_m cos(ωt + φ); f = 1/T; ω = 2πf. φ > 0 shifts the wave left. Use degrees for φ only if ωt is also in degrees; the safe habit is to convert the angle to radians before evaluating.
- Rule: **a sine becomes a cosine by subtracting 90°**: sin x = cos(x − 90°). Always convert before taking the phasor.
- RMS rule: for a sinusoid, V_rms = V_m/√2. For any other waveform, compute V_rms = √((1/T)∫v² dt) over one period.
- Worked example: **★ Eren W10 p7**. Im = 20 A, T = 1 ms, i(0) = 10 A. f = 1000 Hz, ω = 6283 rad/s, cos φ = 0.5 gives φ = 60° (the lecture/textbook choice; mention that −60° would also satisfy the data), so **i = 20 cos(6283t + 60°) A**, I_rms = 14.14 A.
- Try it: **★ Eren W10 p8**. v = 300 cos(120πt + 30°). T = 16.67 ms, f = 60 Hz, v(2.778 ms) = 300 cos(60° + 30°) = **0 V**, V_rms = 212.1 V.
- Try it: **★ Eren W10 p9**, triangular wave. Set up the rms integral over one quarter-period, which is enough by symmetry. **I_rms = I_p/√3.**

### Part B: Complex-number toolkit (short)

Goal: do phasor arithmetic without mistakes.

- One small table: rectangular a + jb ↔ polar c∠θ, with c = √(a² + b²) and θ = tan⁻¹(b/a). **Watch the quadrant**: when a < 0, add 180°. 1/j = −j; j = 1∠90°; the conjugate flips the angle's sign.
- The one rule of thumb is a systematic choice, not a trick: **add and subtract in rectangular form, multiply and divide in polar form.**
- Worked example: **★ Bakhshai W9 p19**. 5∠36.9° − 5∠53.1° = (4 + j3) − (3 + j4) = 1 − j = √2∠−45°.
- One line on using the calculator's complex mode, if it has one.

### Part C: The phasor transform

Goal: convert between time functions and phasors.

- One-line rule (from ★ Eren W10 p12): in steady state, every voltage and current has the **same ω as the source**; only the amplitude and phase change. That is why the answer is always "V_m cos(ωt + φ)" with the source's ω. No transient derivation.
- Transform: **V** = V_m∠φ. Inverse: V_m∠φ → V_m cos(ωt + φ). Two sinusoids of the same ω add by adding their phasors (Bakhshai W9 p24).
- Worked example: **★ Eren W10 p17** (phasor transforms).
  - (a) 170∠−40° V.
  - (b) 10 sin(1000t + 20°) = 10 cos(1000t − 70°), so 10∠−70° A.
  - (c) 5∠36.87° + 10∠−53.13° = 10 − j5 = **11.18∠−26.57° A**.
  - (d) 300∠45° − 100∠−60° = 162.1 + j298.7 = **339.9∠61.51° mV**.
- Try it: **★ Eren W10 p18** (inverse transforms).
  - (a) 18.6 cos(ωt − 54°) V.
  - (b) 20∠45° − 50∠−30° = −29.16 + j39.14 = 48.81∠126.68°, so 48.81 cos(ωt + 126.68°) mA. This is the quadrant trap.
  - (c) 20 + j80 − 30∠15° = 72.79∠97.08°, so 72.79 cos(ωt + 97.08°) V.
- Try it, tiny: **★ Bakhshai W9 p22–23**. 12∠−45° and 18∠−85.8°. Back at 400 Hz (ω = 2513 rad/s): 10 cos(2513t + 20°) and 12 cos(2513t − 60°).

### Part D: Impedance of R, L and C

Goal: turn every element into an impedance and know who leads.

- Table: Z_R = R; Z_L = jωL; Z_C = 1/(jωC) = −j/(ωC). Reactance X = Im Z: ωL for L, −1/(ωC) for C. Admittance Y = 1/Z = G + jB. The passive sign convention still applies.
- **Lead/lag:** the angle of Z equals θ_v − θ_i. For L it is +90°, so v leads i. For C it is −90°, so i leads v. Introduce **ELI the ICE man** here as the memory aid.
- Worked example: **★ Eren W10 p24** (textbook P9.12 uses A instead of mA). A 20 mH inductor carries i = 10 cos(10 000t + 30°) mA. X_L = 200 Ω, Z = j200 Ω, **V** = j200 · 0.01∠30° = 2∠120° V, so **v = 2 cos(10 000t + 120°) V**.
- Try it: **★ Eren W10 p25** (P9.13). For 5 μF at 4000 rad/s: X_C = −50 Ω, Z = −j50 Ω, **I** = 30∠25°/(−j50) = 0.6∠115° A, so **i = 0.6 cos(4000t + 115°) A**.
- Try it: **★ Week 11 Tutorial Q1** (p1–2). ω = 314 159 rad/s; the current phase is +90°; X_C = −|V/I| = −15.92 Ω; C = 0.2 μF; Z = −j15.92 Ω.

### Part E: The AC recipe and series/parallel impedances

Goal: solve a whole circuit with the five steps.

- State the recipe (the step names above) as a numbered box. **This is the method for every problem in the rest of the note.**
- Series: Z adds. Parallel: 1/Z adds, or equivalently Y adds. Voltage and current dividers work as in DC.
- Worked example: **★ Eren W11 p5** (textbook Example 9.5). 90 Ω, 32 mH and 5 μF in series, with v_s = 750 cos(5000t + 30°). Z = 90 + j160 − j40 = 150∠53.13° Ω, **I** = 5∠−23.13° A, so **i = 5 cos(5000t − 23.13°) A**.
- Worked example: **★ Eren W11 p6**. i_s = 8 cos 200 000t A drives 10 Ω ‖ (6 Ω + j8 Ω) ‖ (−j5 Ω). Use admittances: Y = 0.1 + (0.06 − j0.08) + j0.2 = 0.16 + j0.12 S, so Z = 5∠−36.87° Ω. **V** = 40∠−36.87° V, **I₁** = 4∠−36.87° A, **I₂** = 4∠−90° A, **I₃** = 8∠53.13° A. Write each back in time form.
- Try it: **★ Week 11 Tutorial Q2** (p3–4). Y = 0.1 + j0.1 + 1/(8 + j6) = 0.18 + j0.04 S, so Z = 5.423∠−12.53° Ω and **V** ≈ 5000∠17.47° V (the sheet gives 4997.24 after rounding). The answer key prints −17.47°, but its own working gives **+17.47°**; see Errata.
- Try it: **★ Week 11 Tutorial Q3** (p5–6; textbook P9.30). Y_cd = 0.375 − j0.125 S, Z_cd = 2.4 + j0.8 Ω, Z_ab = 16 − j12 Ω, so **Y_ab = 40 + j30 mS = 50∠36.87° mS**.
- Worked example: **★ Week 11 Tutorial Q4** (p7–8). This is the "purely resistive" question type: **set Im Z = 0 and solve for ω**. Z_ab = jωL + R‖(1/jωC). Rationalise, then set the imaginary part to zero: ω² = (R²C − L)/(LR²C²), so **ω = 3×10⁵ rad/s**. At that ω, **Z_ab = 64 Ω** exactly. The sheet's 63.998∠−3.008° is rounding; see Errata.
- One line on Δ–Y: the same formulas as DC with Z in place of R (Eren W11 p7). Show the formula table only; it is low priority, with no lecture example.

### Part F: The Midterm 1 methods in phasor form

Goal: use source transformation, Thévenin/Norton, node, mesh and superposition with phasors. Use no headings: introduce each tool with a bold lead-in and frame it as "same as Midterm 1, but with Z".

- **F1. Source transformation and Thévenin/Norton.** V_s = Z_s I_s. Thévenin: **V_Th = V_oc**, then Z_Th by one of three methods (Bakhshai W9 p49–54):
  - Method 1, V_oc/I_sc: always works unless the circuit has only dependent sources.
  - Method 2, deactivate the sources and combine Z: only with no dependent sources.
  - Method 3, test source V_T/I_T: when there are dependent sources, or the circuit has only dependent sources.
  - The rule for choosing is the same as in DC (the student already knows it from Midterm 1).
  - Worked example: **★ Eren W11 p9** (textbook Example 9.11). Use repeated source transformations, then check the result with node analysis: **V₀ = 36.12 − j18.84 V = 40.74∠−27.55° V**.
  - Worked example: **★ Eren W11 p11** (textbook Example 9.12, dependent source 10V_x). V_oc by node analysis gives **V_Th = 784 − j288 V = 835.2∠−20.17° V**. I_sc = 8.431 + j0.392 A, so **Z_Th = V_oc/I_sc = 91.2 − j38.4 Ω**.
- **F2. Node voltage and mesh current.** The steps are the same as DC (Eren W11 p12; the Bakhshai W9 p65 and p72 special cases: a voltage source to the reference makes the node known, a supernode, a current source on an outer branch makes the mesh known, a supermesh).
  - Worked example: **★ Eren W11 p13** (textbook Example 9.13, Bakhshai W9 p66/71). **V₁** = 68.4 − j16.8 V, **V₂** = 68 − j26 V. **I_a** = 6.84 − j1.68 A, **I_b** = −1.44 − j11.92 A, **I_c** = 5.2 + j13.6 A (I_x = 3.76 + j1.68 A).
  - Worked example: **★ Eren W11 p14** (textbook Example 9.14, Bakhshai W9 p78). **I₁** = −26 − j52 A, **I₂** = −24 − j58 A, I_x = −2 + j6 A. **V₁** = 78 − j104 V, **V₂** = 72 + j104 V, **V₃** = 150 − j130 V.
  - Ask the writer to show how the dependent source enters the equations (substitute the control variable), as in Midterm 1.
- **F3. Superposition: same frequency vs different frequencies** (Eren W11 p15–16, Bakhshai W9 p55–62). With the same ω you may add phasors. With different ω you **must** convert each answer to the time domain and add there. A DC source is the ω = 0 case: L is a short and C is open.
  - Worked example: **★ Eren W11 p17 (a)** (Bakhshai W9 p58–60). For v_S1 = 2 cos t: Z_L = j4, Z_C = −j2, **V_C** = 2·(−j2)/(2 + j2) = 1.414∠−135° V. For v_S2 = √53 cos(2t + 45°): Z_L = j8, Z_C = −j1, **V_C** = 1∠−119.05° V. So **v_C = 1.414 cos(t − 135°) + cos(2t − 119.05°) V**.
  - Try it: **★ Eren W11 p17 (b)** (Bakhshai W9 p62). The 10 V DC source makes C open, so v_C(DC) = 10 V. **v_C = 10 + 1.414 cos(t − 135°) V.**

### Part G: Final practice (easy → medium, mixed)

Open with the recipe checklist (ω → Phasors → Impedances → Solve → Back to time).

1. **Textbook P9.11 (a),(b)** (printed p. 362–363). (a) 100∠45° + 500∠−60° = **483.9∠−48.48°**, so 483.9 cos(300t − 48.48°). (b) 250∠30° − 150∠50° = **120.5∠4.80°**, so 120.5 cos(377t + 4.80°). The sine term becomes ∠140° − 90°.
2. **Textbook P9.14** (p. 363). **V** = 150∠20°, **I** = 30∠(38° − 90°) = 30∠−52°. **Z = 5∠72° = 1.545 + j4.755 Ω.** The current lags by 72°; with T = 250 μs that is **50 μs**.
3. **Textbook P9.20** (p. 364). Z = 400 + j700 − j400 = 500∠36.87° Ω, **I** = 1∠23.13° A, so **i = cos(8000t + 23.13°) A**.
4. **Textbook P9.26** (p. 364). Z₁ = 240 − j80 Ω (this branch holds v_o); Z₂ = 80 + j240 Ω. By current division, **I₁** = 0.2·Z₂/(Z₁ + Z₂) = 0.1 + j0.1 A, so **v_o = 33.94 cos(5000t + 45°) V**.
5. **Textbook P9.29** (p. 365). Z_ab = 10 − j40 + (5 − j10)‖(10 + j30) + 20‖j20 = **30 − j40 = 50∠−53.13° Ω**. Read the figure's middle cross-connection carefully; it creates the two parallel pairs.
6. **Textbook P9.44** (p. 367), source transformations. The series source impedance is j40 − j22 = j18 Ω. **V_Th = 48 − j36 = 60∠−36.87° V** and **Z_Th = 24‖j18 = 8.64 + j11.52 Ω**.
7. **Textbook P9.54** (p. 368), node voltage. Two essential nodes; **V_o = 15 + j5 = 15.81∠18.43° V**.
8. **Textbook P9.49** (p. 367), Thévenin with a dependent source 10I_x.
   - V_1 = j28.28 V and the dependent-source node is at j14.14 V, so **V_Th = 10∠45° V**.
   - Z_Th by a test source: with the independent source off, I_x = 0, so the dependent source becomes a short. **Z_Th = 10‖(−j10) = 5 − j5 Ω.**
   - This shows why Method 3 is needed: you cannot just "deactivate" a dependent source.
9. **Textbook P9.64** (p. 369), mesh current. The 2 A source sits on an outer branch, so that mesh current is known (the special case).
   - **I_a = 30∠0° A, I_b = 30 − j20 A, I_c = 30 + j10 A, I_d = −j30 A.**
   - Check with node analysis: the middle node is at −j150 V.
10. **Textbook P9.67** (p. 370), sources at different frequencies, so superposition in the time domain is the required technique (part a). **v_o = 70.71 cos(200t + 90°) + 35.36 cos(100t + 180°) V.**

**★ checklist:** Eren W10 p7, p8, p9, p17, p18, p24, p25; Eren W11 p5, p6, p9, p11, p13, p14, p17; Tutorial 11 Q1–Q4; Bakhshai W9 p19, p22–23.

---

## 4. Note 3: **Final · 3. AC Power**

**Intro (2–3 sentences).** Every power question starts with Note 2's phasors and then uses one formula, S = **V I***. From S, read off P (watts) and Q (VAR), then the power factor. Loads given as "kW at pf lagging" are turned into S and added.

**"When you see → do" rows:** v(t) and i(t) given → phasors, S = ½**VI*** (peak); "V(rms)" anywhere → rms phasors, S = **VI*** with no ½; load as "P at pf lagging/leading" → S = P + jP·tanθ (+ lagging, − leading); several loads → add the S values; current from a load → **I** = (S/**V**)*; line loss → |I|²R_line; sending-end voltage → **V**_s = **V**_load + Z_line**I**; correct the pf to 1 → C = Q/(ωV_rms²) in parallel; max power, Z_L free → Z_L = Z_Th*, P = |V_Th,rms|²/(4R_Th); Z_L restricted → closest X_L, then closest R_L, then P = |I|²R_L; resistor only → P = V_rms²/R.

**Big trap callout (put it at the top):** phasors may be **peak** (V_m) or **rms** (V_m/√2). With peak phasors, S = ½**VI***. With rms phasors, S = **V**_rms**I**_rms*. Power-system problems that say "V(rms)" use rms. Always write down which kind you are using.

**Step names:**
- terminals → **Phasors** (decide rms or peak) → **S** (S = **V I***, with the ½ if peak) → **Read P and Q** → **Interpret** (absorb or deliver, pf, lead/lag).
- load problems → **List S** for each load → **Add** → **Current** (**I** = (S/**V**)*) → **Line** (S_line = |I|² Z_line) → **Source** (S_source = ΣS).

### Part A: Instantaneous, average and reactive power

Goal: get P and Q from v(t) and i(t) and say what they mean.

- p = vi = P + P cos 2ωt − Q sin 2ωt (Eren W12 p3–4; Bakhshai W10 p2–5).
  - P = (V_m I_m/2) cos(θ_v − θ_i) [W]; Q = (V_m I_m/2) sin(θ_v − θ_i) [VAR].
- Meaning, with the passive sign convention: P > 0 means the element absorbs average power. Q > 0 means it absorbs magnetizing VARs (inductive). Q < 0 means it delivers VARs (capacitive).
- Table for pure R, L and C: θ = 0, +90°, −90°; P = VI/2, 0, 0; Q = 0, +, −. Add one sentence each (Eren W12 p5–7).
- Worked example: **★ Eren W12 p11** (textbook Assessment Problem 10.1). v = 100 cos(ωt + 15°) and i = 4 sin(ωt − 15°) = 4 cos(ωt − 105°), so θ = 120°. **P = −100 W** (the network *delivers* average power) and **Q = +173.2 VAR** (it *absorbs* magnetizing VARs).

### Part B: RMS form and power factor

Goal: use rms values and read "pf 0.8 lagging".

- P = V_rms I_rms cos θ and Q = V_rms I_rms sin θ. For a resistor, P = V_rms²/R = I_rms²R.
- pf = cos(θ_v − θ_i) and rf = sin(θ_v − θ_i). **θ is also the angle of the load impedance Z** (Bakhshai W11 p4).
  - Lagging pf: current lags, θ > 0, inductive, Q > 0.
  - Leading pf: current leads, θ < 0, capacitive, Q < 0.
  - The rule to recover θ from pf is θ = ±cos⁻¹(pf), + for lagging (Bakhshai W11 p5).
- Worked example: **★ Eren W12 p14**. V_m = 625 V on 50 Ω gives P = V_m²/(2R) = **3906 W**. Check the other way: I_m = 12.5 A and P = I_m²R/2 = 3906 W.
- Try it: **★ Bakhshai W11 p14**. A 120 V, 100 W lamp: I_rms = 0.833 A, I_m = 1.18 A, R = 144 Ω.
- Try it: **★ Bakhshai W11 p15–16**. 88 kW at pf 0.707 lagging from 480 V, with a 0.08 Ω line. I_rms = P/(pf·V) = 259.3 A, so P_source = **93.38 kW**. At pf 0.9 it is 91.32 kW. Use this as the motivation for Part D.
- One line: energy in kWh = P (kW) × hours (Bakhshai W11 p7). Give no more than that.

### Part C: Complex power S and the power triangle

Goal: get P and Q in one step from phasors.

- S = P + jQ = **V**_rms**I**_rms* = ½**VI***; |S| = apparent power [VA]; S = |S|∠θ with the same θ as Z.
- Power triangle: P = |S| cos θ, Q = |S| sin θ. Knowing any two of (P, Q, |S|, θ) gives the other two.
- For a load Z = R + jX: S = |I_rms|²Z, so P = |I_rms|²R and Q = |I_rms|²X. Also S = |V_rms|²/Z*. Put in a warning line: P ≠ V²/R unless the load is purely resistive (Bakhshai W11 p25).
- Conservation: in any circuit ΣP = 0 and ΣQ = 0 (Bakhshai W11 p26). Use it as the check in every multi-element problem.
- Worked example: **★ Eren W12 p19**. Redo the Part A example with S = ½(100∠15°)(4∠−105°)* = 200∠120° = **−100 + j173.2 VA**. It gives the same answer in one line.
- Worked example: **★ Eren W12 p17** (textbook Example 10.5). The load is 240 V rms, 8 kW, pf 0.8 lagging.
  - |S| = 10 kVA and θ = +36.87°, so **S = 8 + j6 kVA**.
  - **I** = (S/**V**)* = 33.33 − j25 A.
  - **Z** = **V**/**I** = **4.608 + j3.456 Ω**.
- Worked example: **★ Eren W12 p21** (textbook Example 10.6, also P10.33(a)). The source is 250 V rms, the line 1 + j4 Ω, the load 39 + j26 Ω.
  - **I_L** = 250/(40 + j30) = 5∠−36.87° A, and **V_L** = 234.0 − j13.0 = 234.4∠−3.18° V.
  - S_load = 25(39 + j26) = **975 W + j650 VAR**.
  - S_line = 25(1 + j4) = **25 W + j100 VAR**.
  - S_source = **V I*** = **1000 W + j750 VAR**, which equals the sum (conservation check).

### Part D: Several loads and power-factor correction

Goal: combine loads, find line losses, and size the correction capacitor.

- Method (the load-problem step names): turn each load description into S.
  - "P at pf lagging": Q = P tan θ, positive.
  - "|S| at pf leading": P = |S|·pf, Q = −|S| sin θ.
  - Add the S values, then **I** = (S/**V**)*, then line loss = |I|²R_line.
- Correction capacitor, derived from Q_C = −ωC V_rms² (Bakhshai W10 p13): to cancel Q_load, set Q_C = −Q_load, so **C = Q_load/(ω V_rms²)**. Rule: the capacitor always goes **in parallel** with the load.
- Worked example: **★ Eren W12 p22** (textbook Example 10.7). The source is 250 V rms, the line 0.05 + j0.5 Ω. Load 1 is 8 kW at pf 0.8 leading; Load 2 is 20 kVA at pf 0.6 lagging.
  - S₁ = 8 − j6 kVA, S₂ = 12 + j16 kVA, so S = **20 + j10 kVA**, pf = **0.894 lagging** and |S| = 22.36 kVA.
  - **I** = 80 − j40 A, |I| = **89.44 A**, line loss = **400 W**.
  - (c) The capacitor needs Q_C = −10 kVAR, so C = 10 000/(2π·60·250²) = **424.4 μF**. Then |I| = **80 A**, loss = **320 W**, |S| = 20 kVA.
- Try it: **★ Bakhshai W11 p17**. 100 kW at pf 0.707 lagging, 480 V, 0.1 Ω line, raised to pf 0.94. P_source goes from 108.68 kW to 104.91 kW, a saving of **3.77 kW**.
- Tiny illustration: **★ Bakhshai W11 p27**. (1 + j) ‖ (−j2) = 2 Ω, which is purely resistive (pf = 1).

### Part E: Maximum power transfer

Goal: choose Z_L for maximum average power, with and without restrictions.

- Steps: **Thévenin** (from Note 2) → **Choose Z_L** → **Power**.
  - Unrestricted: **Z_L = Z_Th\***, and P_max = |V_Th,rms|²/(4R_Th) = V_m²/(8R_Th). Point out that this matches the peak-vs-rms trap.
  - Restricted (Bakhshai W11 p33, Eren W12 p24): first pick X_L as close as possible to −X_Th, then R_L as close as possible to √(R_Th² + (X_L + X_Th)²). Then compute **I** = V_Th/(Z_Th + Z_L) and P = |I|²R_L. **Do not use the P_max formula here.**
  - The special case "only R_L is adjustable" (X_L = 0) gives R_L = |Z_Th| from the same rule.
  - Angle-restricted (Bakhshai W11 p34): |Z_L| = |Z_Th| with θ_L fixed. Mention it briefly.
- No numeric lecture example exists, so the worked example is **Textbook P10.44** (printed p. 407). At ω = 10 krad/s: 6 H → j60 kΩ, 60 kΩ shunt, 2.5 nF → −j40 kΩ.
  - **Z_Th** = (j60k‖60k) − j40k = **30 − j10 kΩ**, so **Z_L = 30 + j10 kΩ**.
  - **V_Th** = 90·60k/(60k + j60k) = 63.64∠−45° V peak.
  - P_max = 63.64²/(8·30k) = **16.88 mW**. Skip part (c), which uses Appendix H.
- Try it: **Textbook P10.46** (p. 408), only R adjustable. **Z_Th** = (18 + j6)‖(−j24) + 8 + j15 = 24 + j7 Ω and **V_Th** = 594∠−45° V rms. R = |Z_Th| = **25 Ω**, P = **3600 W**.

### Part F: Final practice (easy → medium, mixed)

Open with both step lists (terminals and load problems) and the rms/peak warning.

1. **Textbook P10.17** (p. 403). 1350 Ω ‖ 405 mH at ω = 2500 (X_L = 1012.5 Ω), V_rms = 63.64 V. **P = 3 W, Q = 4 VAR, |S| = 5 VA, pf = 0.6 lagging.**
2. **Textbook P10.1 (a),(b)** (p. 402). The direction of power flow between networks A and B. (a) S = 500 − j866: P = 500 W flows A→B; Q = −866 VAR, so the VARs flow B→A. (b) S = −866 + j500: P flows B→A; the VARs flow A→B. (c) and (d) are optional: S = −866 − j500 (P and VARs both flow B→A) and −500 − j866 (both flow B→A).
3. **Textbook P10.13** (p. 403), rms of a non-sinusoid. Rising 0→30 A over 40 ms, falling to 0 over 10 ms, T = 50 ms. I_rms² = (1/50)(900·40/3 + 900·10/3) = 300, so **I_rms = 17.32 A**.
4. **Textbook P10.20** (p. 404), with a power-balance check. Z_p = (−j100)‖(80 + j60) = 100 − j50 Ω and **I** = 340/(150 − j50) = 2.15∠18.43° A.
   - S_source = **693.6 W − j231.2 VAR**: the source delivers average power and absorbs 231.2 magnetizing VAR.
   - S_50Ω = 231.2 W; S_cap = −j578 VAR; S_(80+j60) = 462.4 + j346.8.
   - The sums balance.
5. **Textbook P10.21** (p. 404). The total is 52.8 kW at pf 0.8 leading: S = 52.8 − j39.6 kVA. The known load is 40 kVA at 0.96 lagging: 38.4 + j11.2. The other load is S₂ = 14.4 − j50.8 kVA, so **pf₂ = 0.2727 leading**.
6. **Textbook P10.23** (p. 404). S = (9 + j12) + (4.8 − j3.6) = 13.8 + j8.4 kVA and **I** = 69 − j42 A. **V_s** = 200 + j1·**I** = 242 + j69 = **251.6∠15.91° V rms**.
7. **Textbook P10.32** (p. 405), feeder and correction capacitor. S = 24 + j7 kVA, **I** = 192 − j56 A.
   - (a) |V_s| = **129.1 V**. (b) Loss = **240 W**. (c) C = 7000/(2π·60·125²) = **1188 μF**.
   - (d) |V_s| = **126.5 V**. (e) Loss = **221.2 W**.
8. **Textbook P10.45** (p. 407), maximum power with a dependent source (V_σ/5, where V_σ is across j5 Ω, + at the bottom). Read the polarities from the figure.
   - V_oc by node analysis: **V_Th = j50 V** (rms). I_sc: with the output shorted, V_σ = 0, so the dependent source is off and I_sc = 11.54 + j7.69 A. **Z_Th = V_oc/I_sc = 2 + j3 Ω**, so Z_L = 2 − j3 Ω.
   - (a) **P_max = 50²/(4·2) = 312.5 W.**
   - (b) The 250 V source develops 3125 W and the dependent source *absorbs* 1031 W, so the load gets **10 %** of the power developed.
9. **Textbook P10.49** (p. 408), restricted load. V_rms = 150 V, ω = 2π/(200π μs) = 10⁴ rad/s. Z_Th = 300‖(−j100) = 30 − j90 Ω and **V_Th** = 47.43∠−71.57° V.
   - (a) With R_o = 10 Ω and L_o = 6 mH, **P = 9 W**.
   - (b) X_L can reach at most j80, the closest to +90, so L_o = 8 mH. Then √(30² + (−10)²) = 31.6 Ω, but R_o can reach at most 20 Ω, so **R_o = 20 Ω**.
   - (c) **P = 17.31 W**, which is greater than in (a).
   - (d) **P_max = 18.75 W**, (e) at R_o = 30 Ω and L_o = 9 mH, so (f) yes, (d) is larger than (c).

**★ checklist:** Eren W12 p11, p14, p17, p19, p21, p22; Bakhshai W11 p14, p15–16, p17, p27.

---

## 5. Errata and ambiguities (mention briefly where the problem appears)

- **Week 11 Tutorial Q2:** the answer key gives 4997.24∠−17.47°, but its own working gives **+17.47°**. With exact arithmetic the result is ≈ 5000∠17.47° V.
- **Week 11 Tutorial Q4:** 63.998∠−3.008° Ω is a rounding artefact. At ω = 3×10⁵ rad/s, Z_ab is **exactly 64 Ω** (purely resistive, which is the whole point).
- **Week 9 Tutorial Q1:** the handwritten "τ = R/L" should read τ = L/R, as the working itself uses.
- **Week 9 Tutorial Q3:** the handwritten v₀ = d i_L/dt is missing the factor L. The exact answer is −5.01 V; the sheet gives −5.003 V.
- **Eren W9 p15:** V₀ = −100 V. This is the same physical state as p14's +100 V, under the opposite reference polarity (textbook Fig. 8.3).
- **Eren W10 p5:** the phase angle is in degrees or radians, not "radians per second".
- **Bakhshai W9 p19:** both numbers are labelled n₂; the first is n₁.
- **Bakhshai W9 p78:** the first matrix has +j16 where the next lines (correctly) use −j16.
- **Bakhshai W11 p12:** in the formula Q = V_eff²/(2Z_m) sin θ_z the "2" is wrong; it should be Q = (V_eff²/Z_m) sin θ_z.
- **Eren W10 p7:** cos φ = 0.5 allows ±60°. The lecture and textbook take +60°.

## 6. Out of scope (do not write)

Transformers and the ideal transformer (9.10–9.11), phasor diagrams (9.12), op-amp circuits, integrating amplifiers (8.5), appliance tables, Appendix H design parts, Bakhshai's SWAT method, and Δ–Y beyond the formula table.
