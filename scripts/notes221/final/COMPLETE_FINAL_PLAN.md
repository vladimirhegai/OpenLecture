# ELEC 221 Final: the formula sheet and the one complete note

Plan written 2026-12-13 (Sunday) by Claude Code. The builder agent writes everything; this file decides **what** goes where.
Exam: **Tue 2026-12-15, 7–10 pm**. Open formula sheet: **one page, two-sided**, our own.

## 0. Scope, the student, and the two products

### 0.1 Exam scope (prof's OnQ post, Dec 11)

Textbook chapters **1–4, 6.1–6.3, 7.1–7.5, 8.1–8.4, 9.1–9.9, 9.12, 10** (no max power transfer *with load restrictions*).

That means, compared with the three existing Final notes:
- **In, and new to our notes:** 9.12 **phasor diagrams** (it was out before). Chapters 1–4 DC is back in.
- **Out:** restricted max power (10.6's "Z_L restricted", "only R_L adjustable", P10.46, P10.49); transformers (9.10–9.11);
  op-amps; 8.5; Appendix H parts; Bakhshai's SWAT method.

### 0.2 The student

- Good at nodal and mesh analysis. Needs drill on the **edge cases**: a current source in a mesh, supermesh, supernode,
  voltage source to ground, dependent sources inside node/mesh.
- Has forgotten Thévenin/Norton. Wants **one standard method** on the sheet (their own rule, below).
- **Weak at RL/RC and especially RLC** (did badly on Midterm 2). This gets the most examples.
- Has **not studied phasors/AC analysis or AC power yet.** Our verdict for them: neither is hard if DC is solid.
  AC analysis is "the DC methods with complex numbers"; the real danger is arithmetic (quadrants, sin→cos, the
  calculator). AC power is formula-driven; the traps are rms vs peak, the conjugate, and the sign of Q for lagging/leading.
- Learns as: **learn it quickly → examples of every situation and edge case → practice problems.** Voice: a smart
  student tutoring them, clean and plain (`student-explanations` skill; `src/open_lecture/skills/writing-style.md`).
- Plans to **learn during the exam** from the sheet. So the sheet is also teaching material: short recipes, "when you
  see X do Y" rows and worked examples, not just equations.

### 0.3 Two products, one system

| Product | What it is | Where it lives |
|---|---|---|
| **The sheet** | Side 1 = formulas + recipes + edge-case tables. Side 2 = the **Example bank**: short worked examples, one per exam situation, made up by us to cover every trick. | `frontend/src/components/CircuitsSheet.tsx` (rewrite), shown beside the note via `CIRCUIT_SHEET_NOTES` in `FormulaSheet.tsx` |
| **The note** | **"ELEC 221 Final · The Complete Guide"**: 3 sessions. Each topic = learn it quickly (pointing at sheet lines) → which sheet examples to walk through → ★ practice problems **straight from lectures, tutorials, problem sets, textbook, past midterm**, every solution starting from a sheet line or example. | New builder `scripts/notes221/final/complete.py`, published as a course note |

**Naming that ties them together** (use it everywhere, exactly):
- Side 1 sections are **§1 … §15** (e.g. "Sheet §9 RLC").
- Side 2 examples are **letter-number**: **A-1 … J-6** (letter = topic, see §2). No "I" group (looks like current).
- Every note solution opens with a **Sheet** line, for example: "**Sheet:** §4 Thévenin case 2, and it's Ex D-2 with a
  dependent *current* source instead of a voltage one."

### 0.4 The user's "superposition circuit" idea

They asked for one invented "super" element instead of learning capacitor and inductor separately. Build it as
**"The storer" card (§7)**: one recipe written once for a generic energy-storing element with a "continuous quantity"
x (x = i_L for an inductor, v_C for a capacitor), plus a swap table (L↔C, i↔v, short↔open, series↔parallel, R↔G,
τ = L/R ↔ RC, α = R/2L ↔ 1/2RC). Every RL/RC/RLC example on the sheet names which column it uses.
**Confirmed by the user (2026-12-13).** So the first-order examples are **twin examples**: E-3 and E-4 are each solved
once with x, then a "**Twin:**" line gives the other element's version (same circuit, L swapped for C, τ swapped,
answer in one line). One example teaches both RL and RC.

**Two more "learn once, get two" merges (same spirit, added 2026-12-13):**
- **RLC is NOT merged (user, 2026-12-13: "RLC I'm not that good").** Every F example is its own full worked example,
  every step written out. No twin shortcuts in §9 or group F.
- **AC = DC with Z, but every AC example stands on its own.** The user has never studied AC. So H-4, H-5 and H-6 reuse
  the **same circuits** as B-2, C-2 and D-2 (some resistors swapped for an L or C), but each is fully worked from
  scratch: **ω → Phasors** (show the cos→∠ conversion) **→ Impedances** (show jωL and −j/ωC with numbers) **→ Solve**
  (every complex step: rect for +/−, polar for ×/÷) **→ Back to time**. The "Same circuit as B-2" line is only a
  one-line pointer at the top, so the student can compare with a method they already know; nothing is skipped
  because of it. The G examples (sin→cos, phasors, impedance of one element) come first and teach the conversions.
No further merges: node↔mesh or Thévenin↔power duals would add confusion, not save time.

---

## 1. Side 1: formulas and recipes (§1–§15)

**Rules for Side 1**
- Online now, so **put everything**. Every row gets `core: true|false`; tomorrow the print view keeps core rows
  first (see §4). Examples (Side 2) should end up taking **more space than equations** when printed.
- A row = label + formula(s) + one plain note (a few words). A **recipe** = numbered steps with bold step names.
  An **edge-case table** = "when you see → do → example". Recipe step names must match the note's step names.
- Every formula row that an example uses shows the example IDs at the end ("→ F-3, F-5"), so the student can jump.
- Notation = course/textbook notation (it matches the Midterm 2 sheet): α, ω₀, ω_d, s₁,₂; A₁ A₂ / B₁ B₂ / D₁ D₂, primed
  for step responses; x_f; bold phasors **V**, **I**; Z = R + jX; Y = G + jB; S = P + jQ.

**§0 Router (top of Side 1, the most important box).** One table, ~30 rows: *"When the question says / shows… → go to
§ → closest example"*. Examples of rows (the agent completes it from §1–§15):
- "find the power of each element / is it absorbed or delivered" → §1 → A-1
- "a bridge, no two resistors in series or parallel" → §2 Δ↔Y → A-3
- "current source in a mesh window (outer wall)" → §3 mesh case 2 → C-2
- "current source on a wall shared by two meshes" → §3 supermesh → C-3
- "voltage source between two non-ground nodes" → §3 supernode → B-2
- "Thévenin / Norton / 'equivalent seen by'" → §4, pick the case by the sources → D-1/D-2/D-3
- "maximum power to R_L" → §4 → D-4
- "switch at t = 0 + one L or C" → §8 → E-1…E-5
- "two switches / switch at t = 10 ms" → §8 sequential → E-5
- "R, L, C after the switch" → §9: decide series or parallel first → F-1
- "find v_L / i_C / the maximum / when it peaks" → §9 derived quantities → F-6
- "roots given" / "R for critical damping" → §9 reverse → F-7
- "sin source" / "sum of sinusoids" → §10 → G-1
- "rms of a triangle/sawtooth" → §10 → G-2
- "purely resistive / in phase at what ω" → §11 Im Z = 0 → H-3
- "two sources at different ω" / "DC + AC" → §12 → H-7
- "phasor diagram" / "as R_x varies" → §13 → H-8
- "kW at pf 0.8 lagging" → §14 → J-2
- "line + load, sending-end voltage" → §14 → J-3
- "correct the pf / capacitor in parallel" → §14 → J-4
- "Z_L for maximum average power" → §15 → J-5

**§1 Basics and power.** Passive sign convention (current into + ⇒ p = vi absorbed; picture). Power balance
Σp_absorbed = 0 as the check. Ohm, KCL, KVL. Series/parallel R, R₁‖R₂, voltage and current dividers (the formulas
with which resistor goes on top). Wheatstone bridge balance R₁R₃ = R₂R_x. Meters (3.5): ammeter in series, ideally
0 Ω; voltmeter in parallel, ideally ∞ Ω; a real voltmeter loads the circuit (P4.73 style). Prefix rule: m·k = 1.

**§2 Δ ↔ Y.** Both formulas with a **picture** that names the resistors exactly like the textbook/midterm sheet (Fig.
3.29: Δ resistors R_a, R_b, R_c; Y arms R₁, R₂, R₃). The words: "Y arm = product of the two Δ resistors touching its
node ÷ sum of all three"; "Δ resistor = sum of pair products ÷ the opposite Y arm". Balanced: R_Y = R_Δ/3.
When to use: a bridge with no series or parallel pair. Same formulas with Z for AC (9.6).

**§3 Node and mesh, with the edge-case tables (the student's drill target).**
- Recipe NODE: pick ground (the node with most branches) → name nodes → KCL at each non-ground node, "currents
  leaving = 0", (V_here − V_there)/R → constraint equations for each dependent source → solve.
- Recipe MESH: one clockwise current per window → KVL per mesh, shared resistor gets (i₁ − i₂)R → constraints → solve.
- **Which method:** count equations. Node = (essential nodes − 1) − (voltage sources that fix a node). Mesh = windows −
  (current sources on outer walls). Pick the smaller; ties → whichever has the asked-for quantity.
- **Node edge-case table** (when you see → do → example):
  1. V source from a node to ground → that node voltage is known, no KCL there → B-1
  2. V source between two non-ground nodes → **supernode**: one KCL around both + V₁ − V₂ = V_s → B-2
  3. V source in series with R between nodes → current = (V_a − V_s − V_b)/R, just mind the sign → B-1
  4. Current source in series with a resistor → that resistor does **not** appear in KCL → B-4
  5. Dependent source → write it in terms of node voltages (control variable = a node difference / R), extra eq → B-3
- **Mesh edge-case table:**
  1. V source in a mesh → it just goes into KVL with the sign you meet it (− to + is a rise) → C-1
  2. I source on an **outer** wall → that mesh current is known (= ±I_s), no KVL for it → C-2
  3. I source on a **shared** wall → **supermesh**: one KVL around the big loop (skip the shared wall) + i₁ − i₂ = I_s → C-3
  4. Dependent V source → put it in KVL, then write its control in mesh currents → C-4
  5. Dependent I source → same as 2 or 3, with the constraint written in mesh currents → C-4
- Superposition (DC): one independent source on at a time; V source off = wire, I source off = open; **dependent sources
  stay on**; add the pieces (currents/voltages only, never powers).

**§4 Source transformation, Thévenin, Norton, max power.** The **user's own method** (memory, keep exactly):
- **Case 1, only independent sources:** turn them off (V → wire, I → open), combine resistors = R_Th. V_Th = v_oc.
- **Case 2, dependent + independent:** find V_oc (a–b open). Then short a–b, find I_sc flowing a → b through the short.
  R_Th = V_oc/I_sc. **Never a test source here.**
- **Case 3, only dependent:** V_oc = 0, so put a 1 A test source in at a, R_Th = V_test/1.
- Norton: I_N = I_sc (= V_Th/R_Th), R_N = R_Th. Source transformation V_s = I_s R (arrow points to the + end).
- Max power (DC): R_L = R_Th, p_max = V_Th²/(4R_Th). Efficiency = p_load/p_source (the source in the *original*
  circuit, not the Thévenin one).

**§5–§6 Inductor and capacitor.** v = L di/dt, i = C dv/dt; integral forms with the starting value; energy ½Li², ½Cv²;
power p = vi; series/parallel (L like R, C the other way); equivalent initial values when combining (series C: initial
voltages add; parallel L: initial currents add). DC: L = wire, C = open. Continuity: i_L and v_C never jump.
**Sign rule** (the student's main error source): if the reference current enters the + of the L or C, use +; if it
leaves, put a minus in front.

**§7 "The storer" card** (see §0.4). Two columns, L and C, one generic recipe in the middle with x. Rows: continuous
quantity, DC steady state, at 0⁺ acts like, energy, τ, which RLC to track, initial slope formula.

**§8 First order RL/RC recipe.** Step names (same as Final · 1, use them everywhere):
**Before** (t = 0⁻, DC: L wire, C open → i_L(0⁻), v_C(0⁻)) → **Shape** (τ = L/R_Th or R_Th C, R_Th seen by the L/C with
sources off, §4 rules for dependent sources) → **Final** (t → ∞ DC → x_f) → **Start** (x(0⁺) = x(0⁻) for i_L/v_C; for
anything else, solve the 0⁺ circuit with L as a current source / C as a voltage source) → **Constants** →
**Answer** x(t) = x_f + [x(t₀) − x_f] e^{−(t−t₀)/τ}.
Extras: time to reach a value t = τ ln[(x(0)−x_f)/(x−x_f)]; e^{−1} = 0.368, 5τ ≈ done; sequential switching (end of one
interval = start of the next, new τ each interval); energy dissipated % = 1 − e^{−2t/τ} for natural response;
non-continuous quantities (v_L, i_C, v_R) are found from i_L or v_C, or from the 0⁺ circuit, and *can* jump.

**§9 Second order RLC (the biggest section, the student's weak spot).**
- **Decide first: series or parallel?** Look at the circuit *after* the switch. Same current through R, L, C (one loop)
  → series. Same voltage across all three (three branches between two nodes) → parallel. If neither, Thévenin/Norton
  the rest of the circuit first (picture of each).
- Comparison table: shared quantity; what to track (parallel natural: v; parallel step: i_L, I_f = I; series natural:
  i; series step: v_C, V_f = V); α = 1/(2RC) vs α = R/(2L); ω₀ = 1/√(LC) both; bigger R = less damping (parallel) vs
  more damping (series); critical R: ½√(L/C) (parallel) vs 2√(L/C) (series).
- Roots s₁,₂ = −α ± √(α² − ω₀²); ω_d = √(ω₀² − α²).
- The three shapes with their **two constant equations** (x(0⁺) and x′(0⁺)), step versions with x_f and primed constants.
- **Initial slope recipe:** parallel → KCL at 0⁺ gives i_C(0⁺), dv/dt = i_C(0⁺)/C. Series → KVL at 0⁺ gives v_L(0⁺),
  di/dt = v_L(0⁺)/L (or dv_C/dt = i(0⁺)/C, sign rule!).
- Derived quantities: solve the continuous one first, then v_L = L di_L/dt, i_C = C dv_C/dt. Maximum: set derivative = 0,
  underdamped peak tan(ω_d t) = (something)/(something) → solve, take the first positive t.
- Reverse problems: roots → α = −(s₁+s₂)/2, ω₀² = s₁s₂; energy ½CV₀² → V₀.
- Step names (same as Final · 1): **Before → Shape → Final → Start → Constants → Answer**.

**§10 Sinusoids, rms, phasors, complex numbers.** v = V_m cos(ωt + φ), ω = 2πf, T = 1/f; sin x = cos(x − 90°),
−cos x = cos(x + 180°); V_rms = V_m/√2; non-sinusoid rms = √((1/T)∫v² dt) with the triangle result I_p/√3; phasor
V_m∠φ ↔ V_m cos(ωt + φ); rectangular ↔ polar with the **quadrant rule** (a < 0 → add 180°); j = 1∠90°, 1/j = −j,
conjugate flips the angle; "add in rectangular, multiply in polar". A short **calculator box**: how to enter ∠ and get
rect/polar on a typical scientific calculator's complex mode (keep generic; leave a blank line "my calculator:" for the
user), degrees mode, and "check one number by hand".

**§11 Impedance and admittance.** Z_R = R, Z_L = jωL, Z_C = −j/(ωC); X; Y = 1/Z = G + jB; series adds Z, parallel adds
Y; dividers with Z; angle of Z = θ_v − θ_i; ELI the ICE man; "purely resistive / in phase" → Im Z = 0, solve for ω;
Δ↔Y with Z (point to §2).

**§12 AC circuit analysis recipe.** Step names (same as Final · 2): **ω → Phasors → Impedances → Solve → Back to time**.
"Solve" = any of §3/§4 with Z. AC Thévenin uses the same 3 cases as §4 (V_oc/I_sc for mixed). Superposition: same ω →
may add phasors; different ω → **add in the time domain only**; DC source = ω = 0 (L wire, C open).

**§13 Phasor diagrams (9.12, new).** Recipe: pick a reference phasor at 0° (usually the shared current in series, the
shared voltage in parallel) → R's voltage in phase with its current, L's voltage +90°, C's voltage −90° → KVL/KCL =
tip-to-tail sum → read magnitude/angle off the triangle. "As R_x varies" questions: the tip moves on a circle/line; say
what happens to |V_o| and its angle. Agent: base this on the textbook 9.12 pages and P9.83–P9.85.

**§14 AC power.** Big trap box first: **peak phasors → S = ½ V I\*; rms phasors → S = V I\*** (power-system "V rms"
questions use rms). Then: P, Q from v(t), i(t); p(t) form; pure R/L/C table; pf = cos(θ_v − θ_i), lagging = inductive =
Q > 0, leading = capacitive = Q < 0; S = |I_rms|²Z = |V_rms|²/Z\*; P = |I_rms|²R (P ≠ V²/R unless purely resistive);
conservation ΣS = 0 as the check; load from "P at pf" (Q = ±P tan θ); from "|S| at pf"; I = (S/V)\*; line loss |I|²R_line;
sending end V_s = V_load + Z_line I; pf correction Q_C = P(tan θ_old − tan θ_new), C = Q_C/(ωV_rms²), capacitor in
parallel, P unchanged; energy kWh = kW × h. Step names (same as Final · 3): terminals **Phasors → S → Read P and Q →
Interpret**; loads **List S → Add → Current → Line → Source**.

**§15 AC max power.** Z_L = Z_Th\*, P_max = |V_Th,rms|²/(4R_Th) = |V_Th,peak|²/(8R_Th). Find Z_Th with §12 Thévenin.
(Restricted loads are not on the exam: leave them off.)

---

## 2. Side 2: the Example bank (A–J)

**Rules for every example**
- **Made up by us** (the user allowed it) so each one isolates one trick, with small clean numbers that are quick to
  re-do. Where a lecture/tutorial problem is the perfect example, a shrunk version with new numbers is fine.
- Shape (keep each to roughly 6–10 short lines): **ID + situation name** ("C-3 · Supermesh: current source on a shared
  wall") → tiny circuit (schematic) or one-line setup → steps using the **§ step names** in bold → boxed answer →
  **Trap** line (the one mistake this example exists to prevent).
- Each example cites the § lines it uses ("§3 mesh case 3"). No prose paragraphs.
- Every number is computed and asserted in Python by the builder (no hand arithmetic). RLC examples also checked
  against their ODE; AC examples checked with complex numbers in numpy/sympy; power examples checked by ΣS = 0.
- `core: true` on the ones that must survive printing (marked ★ below).

| ID | Situation (what it teaches) |
|---|---|
| **A-1** ★ | Power of every element + absorbed/delivered with the passive sign convention, balance check |
| A-2 | Series/parallel ladder → divider → walk back to one branch current |
| **A-3** ★ | Bridge with no series/parallel pair → Δ→Y → total R and one current |
| A-4 | Y→Δ (resistor across every pair of corners); balanced Δ/Y shortcut |
| A-5 | Wheatstone balance and a loading voltmeter (meter resistance changes the reading) |
| **B-1** ★ | Node: V source to ground (known node) + a V source in series with R |
| **B-2** ★ | Node: **supernode** (V source between two non-ground nodes) |
| **B-3** ★ | Node: dependent current source controlled by a branch current |
| B-4 | Node: current source in series with a resistor (the resistor drops out of KCL) |
| **C-1** ★ | Mesh: plain two-window mesh with two V sources, sign walking |
| **C-2** ★ | Mesh: current source on an outer wall (mesh known) |
| **C-3** ★ | Mesh: **supermesh** (current source on a shared wall) |
| **C-4** ★ | Mesh: dependent V source on the shared wall + dependent I source (constraint in mesh currents) |
| **D-1** ★ | Thévenin case 1 (independent only): sources off, combine; then a load |
| **D-2** ★ | Thévenin case 2 (mixed): V_oc, then I_sc a→b, R = V_oc/I_sc |
| **D-3** ★ | Thévenin case 3 (dependent only): 1 A test source |
| **D-4** ★ | Max power: R_L = R_Th, p_max, efficiency against the original source |
| D-5 | Norton by source transformations (a chain of swaps) + negative I_N |
| **D-6** ★ | Superposition, two sources, dependent source stays on |
| E-1 | L/C basics: given i_L(t) → v, p, w; given v_C → i; integral form with a starting value |
| E-2 | Series/parallel capacitors with initial voltages (trapped energy) |
| **E-3** ★ | RC step: switch closes, the full Before/Shape/Final/Start/Constants/Answer |
| **E-4** ★ | RL natural + a quantity that **jumps** at 0⁺ (v_o in the 0⁺ circuit) + energy % |
| **E-5** ★ | Sequential switching (two intervals, new τ each) |
| E-6 | R_Th with a dependent source for τ (§4 case 2 or 3 inside §8) |
| E-7 | Reverse first order: find τ or R from "reaches half in 2 ms" |
| **F-1** ★ | Recognise series vs parallel after the switch + classify damping for three R's |
| **F-2** ★ | Parallel natural, overdamped (track v, dv/dt from KCL at 0⁺) |
| **F-3** ★ | Parallel step, underdamped (track i_L, I_f = I) |
| **F-4** ★ | Series natural, underdamped (track i, di/dt from KVL at 0⁺, **sign rule**) |
| **F-5** ★ | Series step, critically damped (track v_C, V_f = V) |
| **F-6** ★ | Derived quantity + maximum (v_L from i_L, then d/dt = 0) |
| F-7 | Reverse: roots/energy given → R, L, V₀; critical-damping R |
| **F-8** ★ | Source changes value (V_f ≠ 0 *and* nonzero start) + the rest of the circuit reduced by Thévenin first |
| **G-1** ★ | sin→cos, sum of two sinusoids via phasors, quadrant trap |
| G-2 | rms of a triangle/sawtooth by the integral |
| **G-3** ★ | Element in AC: given i through L find v(t); from measured V, I find C |
| **H-1** ★ | Series RLC with a phasor source: Z, I, back to time |
| **H-2** ★ | Parallel branches with admittances, current divider |
| **H-3** ★ | "Purely resistive at what ω": Im Z = 0 |
| **H-4** ★ | AC node with a supernode or dependent source |
| H-5 | AC mesh with a current source on an outer wall |
| **H-6** ★ | AC Thévenin, case 2 (V_oc, I_sc), dependent source |
| **H-7** ★ | Superposition: two ω's + a DC source, add in time |
| **H-8** ★ | Phasor diagram: series RL (or RC) with V_R, V_L, V_s drawn tip-to-tail; "as R_x varies" in words |
| **J-1** ★ | P and Q from v(t), i(t) with a sine; delivered vs absorbed |
| **J-2** ★ | "8 kW at pf 0.8 lagging, 240 V rms" → S, I, Z |
| **J-3** ★ | Source + line + load: S_load, S_line, S_source, sending-end voltage, conservation |
| **J-4** ★ | Two loads (one leading, one lagging) + pf correction capacitor + new line loss |
| **J-5** ★ | Max power Z_L = Z_Th\*, with the peak-vs-rms trap (both versions of the answer) |
| J-6 | Power balance in a small circuit (every element's S, ΣS = 0) |

About 52 examples, ~37 core. RLC (F) has the most, as asked.

---

## 3. The note: "ELEC 221 Final · The Complete Guide"

### 3.1 Shape

- **Intro (no heading, 4–6 lines):** how to use it. "Open the sheet beside this note. Every topic goes: learn it
  quickly from the sheet lines → walk through the sheet examples → do the practice with the sheet open, like the
  exam. Every solution starts with a **Sheet:** line that tells you which § and example it copies."
- Then a **session plan table** (session · topics · minutes · when to stop).
- Headings: **H2 per session** (3) and **H3 per topic** (about 9). This note spans the whole course, so it needs this
  much structure to find things (the user asked to "super organize"), but nothing deeper: no H4, no "Part" letters.
- **Every topic block, same 3 stages, marked by bold lead-ins (not headings):**
  1. **Learn it quickly** — 4–10 lines of plain tutor talk: what the question looks like, the one move, pointing at the
     sheet lines ("Read §3's mesh table, rows 2 and 3, that's the whole trick."). No theory, no derivations.
  2. **Examples** — a small table: sheet example → the trick it shows → "when you'll see it". Then **one** full worked
     example in the note: a ★ lecture/tutorial problem solved with the step names (worked-example block).
  3. **Practice** — ★ source problems, exact wording, figure redrawn, collapsible full solution + one-line answer.
     Easy → medium; nothing harder than the tutorials.
- **Every solution:** **Sheet:** (§ + example, and what's different: "This is Ex C-3, but the shared source is
  dependent, so the constraint has i_x in it.") → **Approach** → **Working** with the bold step names, substitutions
  with units → **Final answer** (quote block) → **Takeaway** (the edge case it trained, one line).
- Rounding 4 sig figs, angles 2 decimals. LaTeX in answers in `$…$`; display math with `$$` on their own lines.
- Mark lecture/tutorial/problem-set/past-midterm problems ★ with the source in the title. Textbook by number + printed
  page (PDF page = printed + 26).

### 3.2 Session 1 · Sunday evening (short, ~2.5 h): DC edge cases + first order

Goal: wake up the DC methods, drill the edge cases, relearn Thévenin with the sheet's 3 cases, and redo RL/RC with the
snapshot recipe. Basics are strong, so learning is short and practice-heavy.

**Topic 1.1 · Using the sheet (10 min).** Walk through §0 Router with 3 sample questions: "which row would you go to?"

**Topic 1.2 · Node and mesh edge cases (45 min).** Sheet §3, examples B-1…B-4, C-1…C-4. Worked: **Tutorial 4 Problem 4**
(bridge fed by a current source). Practice (answers verified in the existing modules, reuse their numbers):
- ★ Textbook P4.27 (floating V source → supernode) — `scripts/practice221/b5_p4_27.py`
- ★ Assessment Problem 4.12 (current source between two windows → supermesh) — `b4_ap4_12.py`
- ★ Textbook P4.62 (two current sources at the ends → known meshes) — `b3_p4_62.py`
- ★ Textbook P4.47 (dependent source watching the shared branch) — `b6_p4_47.py`
- ★ Fall 2025 Midterm Q4 (dependent source, equations then solve) — `m4_mt25_q4.py`

**Topic 1.3 · Δ–Y, Thévenin/Norton, max power, superposition (45 min).** Sheet §2, §4, examples A-3, A-4, D-1…D-6.
Worked: **Fall 2025 Midterm Q1** (Thévenin + max power, `m1_mt25_q1.py`). Practice:
- ★ Textbook P3.58 (Δ→Y bridge) — `a3_p3_58.py`
- ★ Assessment Problem 4.20 (only dependent → test source) — `c9_ap4_20.py`
- ★ Textbook Assessment Problem 4.19 (mixed: V_oc, I_sc, dependent stays on) — `c14_tb_ap4_19.py`
- ★ Textbook P4.98 (superposition, dependent source stays on) — `d6_p4_98.py`
- ★ Textbook P4.91 (max power, current-controlled source) — `d5_p4_91.py`
Check every case-2 solution follows the user's V_oc/I_sc rule (no test source); some old modules may use another route:
re-solve those.

**Topic 1.4 · L, C and first-order RL/RC (60 min).** Sheet §5–§8, examples E-1…E-7. Worked: **★ Week 9 Tutorial Q1**
(answers in `FINAL_NOTES_PLAN.md` §2 Part A). Practice:
- ★ Week 9 Tutorial Q3 (sequential switching)
- ★ Week 9 Tutorial Q2 (RC, capacitors in series)
- Textbook end-of-chapter Ch 7: pick 2 that use a dependent source in R_Th and "time to reach a value"; verify with
  Python. Look in `textbook_problems` (chapter 7) and in `scripts/notes221/practice2.py` (P7.1, P7.35, P7.52, P7.77
  already verified).

### 3.3 Session 2 · Monday (longest, ~7 h): RLC, then all of AC

**Topic 2.1 · RLC (2 h, the most examples).** Sheet §7, §9, examples F-1…F-8. Two worked examples:
**★ Eren W9 p14–15** (series natural, sign rule) and **★ Week 10 Tutorial Q1** (v_L and its maximum). Practice, mixed
parallel and series (answers in `FINAL_NOTES_PLAN.md` §2 and `scripts/notes221/practice2.py`):
- ★ Eren W9 p19–20 (series step)
- ★ Week 10 Tutorial Q2 (parallel, two switches)
- Textbook P8.44, P8.53 (critical), P8.45 (overdamped series, two quantities), P8.42 (critical R), P8.49+P8.50,
  P8.41 (reverse + peak)
- Parallel RLC from Midterm 2 material: P8.5–8.7 or P8.27/P8.34 (verified in `practice2.py`), at least one parallel step.
Order them interleaved: series, parallel, series… never two of the same shape in a row.

**Topic 2.2 · Sinusoids, phasors, impedance (1 h).** Sheet §10–§11, G-1…G-3. Worked: **★ Eren W10 p17** (transforms).
Practice: ★ Eren W10 p7, p18, p24, p25; ★ Week 11 Tutorial Q1; Textbook P9.11, P9.14.

**Topic 2.3 · AC circuit analysis + phasor diagrams (2 h).** Sheet §12–§13, H-1…H-8. Worked: **★ Eren W11 p11**
(AC Thévenin with a dependent source). Practice: ★ Eren W11 p5, p6, p13, p14, p17; ★ Week 11 Tutorial Q2, Q3, Q4;
Textbook P9.26, P9.29, P9.49, P9.54, P9.64, P9.67; **phasor diagrams: P9.84, P9.85** (and P9.83 in words). The phasor
diagram problems are new: solve and check them in Python, draw the diagram as a figure.

**Topic 2.4 · AC power (1.5 h).** Sheet §14–§15, J-1…J-6. Worked: **★ Eren W12 p22** (two loads + pf correction).
Practice: ★ Eren W12 p11, p14, p17, p21; ★ Bakhshai W11 p15–16, p17; Textbook P10.17, P10.1, P10.13, P10.20, P10.21,
P10.23, P10.32, P10.44, P10.45. **Not** P10.46/P10.49 (restricted).

All answers for 2.2–2.4 are in `FINAL_NOTES_PLAN.md` §3–§4 (checked) except the 9.12 problems.

**End of Monday:** 20 min "sheet pass": the user marks what they actually used, the agent trims for print (§4).

### 3.4 Session 3 · Tuesday (medium, practice-heavy, stop at 5 pm)

**Mixed rounds (interleaved).** 3 rounds, each round one problem per topic (DC edge case · first order · RLC · AC
analysis · AC power), each round a bit harder. Only problems **not used** in Sessions 1–2. Pool: remaining
`scripts/practice221` modules (e.g. `c11_p4_77`, `c13_p4_67`, `d2_p4_94`, `q12_superposition`), **ELEC 221 Midterm 1
Fall 2026** (course source, the real exam: use all its questions), Ch 7/Ch 8 Assessment Problems, unused tutorial parts,
textbook problems near the used ones (agent picks, verifies).

**Mock final (2 h timed, sheet only).** 6–7 questions shaped like the real paper (one per big topic, RLC and AC weighted
most). Show the timer suggestion and "write the Sheet line first" habit.

**★ checklist** at the very end: table of every ★ problem in the note with source and session.

---

## 4. Printing (Monday night)

- Add a print stylesheet for the sheet: Letter, 2 pages exactly (Side 1, Side 2), small but readable (≥ 7 pt),
  multi-column, `core` rows/examples only, dark-mode off.
- A "Print view" toggle in the widget (core only vs everything) so the user can see the cut before printing.
- If core still overflows, the agent proposes cuts (equations first, never ★ examples) and asks the user.

## 5. Quality gates

- Every number in the sheet and the note comes from Python checks in the builder (`near()` from `lib221.py`;
  RLC answers satisfy their ODE; AC answers re-solved with complex arithmetic; power answers balance).
- Every figure is a schematic fence that passes `schematic_check`/topology parsing, question text before each figure.
- Screenshot the sheet (both sides, light + dark, phone width) and a few opened solutions; fix KaTeX errors and
  overflow (`scripts/notes221/shots.cjs`, memory "UI verification workflow").
- Voice check against `student-explanations` §7 on 5 random blocks.
- Rebuild the static notes site (`scripts/build_notes_site.py`) and redeploy to Vercel after publishing.

## 6. Errata to mention where the problem appears

Reuse `FINAL_NOTES_PLAN.md` §5 (Week 11 Tutorial Q2 sign, Q4 rounding, Week 9 Tutorial τ = L/R and missing L,
Eren W9 p15 polarity, Bakhshai W9 p19 label, W9 p78 sign, W11 p12 "2").
