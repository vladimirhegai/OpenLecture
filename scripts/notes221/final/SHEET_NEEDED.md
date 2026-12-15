# ELEC 221 Final Formula Sheet — Evidence-Based Audit (`SHEET_NEEDED.md`)

Built **after** solving all 61 real lecture, tutorial, past midterm (Fall 2025 + Fall 2026 MT1), and textbook problems in Parts 1, 2, and 3. Every line below earned its spot from real course problems — and anything that didn't earn its spot is flagged to cut so ALL of DC + RL/RC + RLC + Phasors + AC Analysis + 9.12 Phasor Diagrams + AC Power fits cleanly on **2 US Letter pages**.

---

## 1. What EVERY real course problem actually needed (Side 1 · Formulas & Recipes)

### DC (Ch 1–4) — ~20% of Page 1 (keep tight; you already know basics!)
- **§1 Basics:** Passive sign convention ($p=vi$ absorbed if $i$ enters $+$, $\sum p = 0$); voltage divider (own $R$ on top) & current divider (other $R$ on top); $\mathrm{m}\cdot\mathrm{k} = 1$. *(Used in: MT1 Q1, Q3, P4.47, P4.62, Tut 4 P4)*
- **§2 Δ↔Y:** Diagram with $R_a, R_b, R_c$ and $R_1, R_2, R_3$ + both formulas + balanced $R_Y = R_\Delta/3$. *(Used in: **MT1 Fall 2026 Q3**, P3.58 — prof literally puts Δ↔Y on exams!)*
- **§3 Node & Mesh Edge Cases (the 4 traps only, drop plain definitions!):**
  - Node: V source to ground = known node; floating V source = **supernode** ($V_+-V_-=V_s$); **resistor in series with a current source drops out of KCL and $R_{Th}$** *(tested directly on MT1 Fall 2026 Q2!)*.
  - Mesh: outer I source = known mesh; shared I source = **supermesh** ($I_{\text{with}}-I_{\text{against}}=I_s$); dependent source = write control variable in mesh/node unknowns. *(Used in: P4.27, AP 4.12, P4.47, MT25 Q4, MT25 Q1)*
  - Superposition: V off = wire, I off = open, **dependent sources stay ON**. *(Used in: P4.98)*
- **§4 Thévenin / Norton / Max Power (your exact 3-case rule):**
  - Case 1 (only indep): sources off, combine $R$. *(MT25 Q1, MT1 Fall 2026 Q2)*
  - Case 2 (dep + indep): $V_{oc}$ then $I_{sc}$ ($a\to b$), $R_{Th} = V_{oc}/I_{sc}$, **never a test source**. *(AP 4.20, AP 4.19, P4.91, Eren W11 p11, P9.49, P10.45)*
  - Case 3 (only dep): $V_{oc}=0$, $1\,\mathrm{A}$ test source, $R_{Th}=V_{\text{test}}/1$. *(P4.80, Tut 9 Q1)*
  - Max power (DC): $R_L = R_{Th}$, $p_{\max} = V_{Th}^2/(4R_{Th})$, efficiency uses ORIGINAL source. *(MT25 Q1, MT1 Q2, P4.91)*

### Transients: L/C, First-Order RL/RC, Second-Order RLC (Ch 6–8) — ~35% of Page 1 (your weak spot!)
- **§5–§7 "The Storer" card (L ↔ C swap + Sign Rule):**
  - $i_L, v_C$ continuous; DC: $L$ wire, $C$ open; at $0^+$: $L$ = current source $i_L(0^-)$, $C$ = voltage source $v_C(0^-)$; $v=L\,di/dt$, $i=C\,dv/dt$, $w=\frac{1}{2}Li^2 / \frac{1}{2}Cv^2$; **Sign rule**: $i$ leaves $+$ plate $\implies$ minus sign! *(Used in: Eren W9 p14–15, P8.42)*
  - Series $C$ combines like parallel $R$ (initial voltages add); parallel $L$ combines like parallel $R$. *(Tut 9 Q2)*
- **§8 First-Order RL/RC:**
  - $x(t) = x_f + [x(t_0) - x_f]e^{-(t-t_0)/\tau}$, $\tau = L/R_{Th}$ or $R_{Th}C$.
  - 6 steps: **Before → Shape → Final → Start → Constants → Answer**.
  - Time to reach $x$: $t = t_0 + \tau\ln\frac{x(t_0)-x_f}{x-x_f}$; energy dissipated % (natural): $1 - e^{-2t/\tau}$; sequential switching: hand off value + recompute $\tau$. *(Tut 9 Q1–Q3, Tut 8 Q1, P7.1, P7.35, P7.52, P7.77)*
- **§9 Second-Order RLC (the #1 most-used table in Parts 2–3!):**
  - Parallel ($\alpha = \frac{1}{2RC}$, track $v$ natural / $i_L$ step, $i_C(0^+)$ from KCL) vs Series ($\alpha = \frac{R}{2L}$, track $i$ natural / $v_C$ step, $v_L(0^+)$ from KVL); $\omega_0 = \frac{1}{\sqrt{LC}}$.
  - Critical $R$: $\frac{1}{2}\sqrt{L/C}$ (parallel) vs $2\sqrt{L/C}$ (series). Bigger $R$ = less damping (parallel) vs more damping (series).
  - Roots $s_{1,2} = -\alpha \pm \sqrt{\alpha^2-\omega_0^2}$, $\omega_d = \sqrt{\omega_0^2-\alpha^2}$.
  - All 3 shapes + **both constant equations** ($x(0^+)$ and $x'(0^+)$) with primes for step.
  - Derived quantities + peak: solve continuous $i_L / v_C$ first, differentiate, set derivative $= 0$ → $\tan(\omega_d t) = \omega_d/\alpha$ (**RADIANS!**). *(Tut 10 Q1, P8.41, P8.45, P8.50)*
  - Reverse from roots: $\alpha = -(s_1+s_2)/2$, $\omega_0^2 = s_1 s_2$, $W_0 = \frac{1}{2}CV_0^2$. *(P8.41)*

### AC: Phasors, Impedances, AC Analysis, 9.12 Phasor Diagrams, AC Power (Ch 9–10) — ~45% of Page 1 (all new!)
- **§10 Sinusoids, RMS & Complex Numbers:**
  - $\sin x = \cos(x - 90^\circ)$, $-\cos x = \cos(x + 180^\circ)$; $\omega = 2\pi f$, $T = 1/f$; lag time $= \frac{\Delta\theta}{360^\circ}T$.
  - $V_{\text{rms}} = V_m/\sqrt{2}$; non-sinusoid $\sqrt{\frac{1}{T}\int v^2 dt}$; **any triangle/sawtooth $0\to I_p \to 0$ has $I_{\text{rms}} = I_p/\sqrt{3}$** *(Eren W10 p9, P10.13)*.
  - Rect $\leftrightarrow$ Polar: **QUADRANT TRAP — if $a < 0$, add $180^\circ$ to $\tan^{-1}(b/a)$!** *(Eren W10 p18)*
  - Add/subtract in rect, multiply/divide in polar; $j = 1\angle 90^\circ$, $1/j = -j$, conjugate flips angle.
- **§11 Impedance & Admittance:**
  - $Z_R = R$, $Z_L = j\omega L$, $Z_C = \frac{-j}{\omega C}$; $Y = 1/Z = G + jB$ (use $Y$ for 3+ parallel branches: Eren W11 p6, Tut 11 Q2–Q3).
  - **ELI the ICE man** ($L$: $V$ leads $I$ $+90^\circ$; $C$: $I$ leads $V$ $+90^\circ$).
  - **"Purely resistive / in phase at what $\omega$":** rationalise $Z$, set $\operatorname{Im} Z = 0$, solve for $\omega$ *(Tut 11 Q4)*.
- **§12 AC Circuit Analysis:**
  - 5 steps: **$\omega$ → Phasors → Impedances → Solve (DC methods with $Z$) → Back to time**.
  - **Two different frequencies (or AC + DC):** recompute $Z_L, Z_C$ at each $\omega$ (DC: $L$ wire, $C$ open) and **add in the time domain only!** *(Eren W11 p17, P9.67)*
- **§13 Phasor Diagrams (9.12 — IN scope!):**
  - Pick reference at $0^\circ$ (shared $\mathbf{I}$ in series, shared $\mathbf{V}_L$ in parallel); $R$ in phase, $L$ $+90^\circ$, $C$ $-90^\circ$; KVL/KCL = tip-to-tail sum.
  - Bridge phase-shifter ($R_x$ varies $0\to\infty$): $90^\circ$ corner traces semicircle $\implies |\mathbf{V}_o|$ constant, phase sweeps $180^\circ$ *(P9.83)*.
  - Line + inductive load + parallel $C$: $\mathbf{I}_C$ cancels $\mathbf{I}_L$, shrinks $|\mathbf{I}|$, rotates line drop $\mathbf{V}_l$ upward, shrinks $|\mathbf{V}_s|$ *(P9.84, P9.85)*.
- **§14 AC Power (BIGGEST TRAP IN CH 10):**
  - **PEAK phasors:** $S = \frac{1}{2}\mathbf{V}\mathbf{I}^*$. **RMS phasors:** $S = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$ (NO $\frac{1}{2}$!).
  - $S = P + jQ = |I_{\text{rms}}|^2 Z = |V_{\text{rms}}|^2 / Z^*$; $P = |I_{\text{rms}}|^2 R$ *(never $V^2/R$ unless purely resistive!)*.
  - $\text{pf} = \cos(\theta_v - \theta_i) = P/|S|$; **lagging = inductive = $Q > 0$**; **leading = capacitive = $Q < 0$**.
  - From "$P$ at pf": $Q = \pm P\tan(\cos^{-1}\text{pf})$. From "$|S|$ at pf": $P = |S|\,\text{pf}$, $Q = \pm|S|\sin\theta$.
  - Multi-load recipe: **List $S_k$ → Add $S$ → $\mathbf{I} = (S/\mathbf{V})^*$ → Line ($S_{\text{line}} = |I|^2 Z_{\text{line}}$, $\mathbf{V}_s = \mathbf{V}_L + Z_{\text{line}}\mathbf{I}$) → Check $\sum S = 0$**.
  - PF correction (parallel $C$, $P$ unchanged): $Q_C = P(\tan\theta_{\text{old}} - \tan\theta_{\text{new}})$, $C = \frac{Q_C}{\omega V_{\text{rms}}^2}$. *(Eren W12 p22, P10.32)*
- **§15 AC Max Power (unrestricted ONLY):**
  - $Z_L = Z_{Th}^*$; $P_{\max} = \frac{|\mathbf{V}_{Th,\text{rms}}|^2}{4R_{Th}} = \frac{|\mathbf{V}_{Th,\text{peak}}|^2}{8R_{Th}}$. *(P10.44, P10.45)*

---

## 2. What to CUT from the printed 2-page Letter sheet (so EVERYTHING fits at 100% cleanly!)

Right now (with §0–§9 only), Side 1 is at **70%** and Side 2 is at **83%**. To fit §10–§15 on Side 1 AND AC examples G–J on Side 2:
1. **Cut §0 Router from 32 rows down to ~14 ultra-compact 1-line routes** (only non-obvious triggers: Δ↔Y, supernode/supermesh, Thévenin 3 cases, sequential, RLC series/parallel, Im Z = 0, two ω's, 9.12 diagram, peak vs rms S, pf correction, AC max power). That alone frees **~25% of Side 1**!
2. **Tighten DC on Side 1 (§1–§3):** you already know Ohm/KCL/KVL/series-parallel — compress §1 and §3 recipes to 2-line reminders and keep only the edge-case traps. Frees another **~12% of Side 1** → total **~67% free for §10–§15** (plenty of room!).
3. **Rebalance Side 2 Example Bank (~22–24 core examples total across the WHOLE course, in 4 columns or tight 3 columns):**
   - **DC (keep 5 killers, cut basics):** A-3 (Δ→Y), B-2 (supernode), C-3 (supermesh), D-2 (Thévenin Case 2 $V_{oc}/I_{sc}$), D-3 (Case 3 $1\,\mathrm{A}$ test). *(Cut A-1, B-1, B-3, C-1, C-2, C-4, D-1, D-4, D-6 from print core — keep them in "All items"!)*
   - **RL/RC (keep 3):** E-3 (RC/RL step twin), E-4 (jumping $v_o$ + energy %), E-5 (sequential).
   - **RLC (keep 6 — your weak spot!):** F-2 (parallel natural over), F-3 (parallel step under), F-4 (series natural under + sign rule), F-5 (series step critical), F-6 (derived $v_L$ + peak in radians), F-8 (Thévenin + nonzero start step).
   - **AC & Power (add 9 new killers!):** G-1 (sin→cos + quadrant trap), H-1 (series RLC AC), H-2 (parallel $Y$), H-3 ($\operatorname{Im} Z = 0$), H-6 (AC Thévenin Case 2), H-7 (two $\omega$'s + DC), H-8 (9.12 phasor diagram), J-1/J-2 (peak $S = \frac{1}{2}VI^*$ & rms load $S, I, Z$), J-4 (two loads + pf correction $C$), J-5 (AC max power $Z_L = Z_{Th}^*$, peak vs rms).
   - **Total on printed Side 2: 23–24 surgical exam examples covering 100% of the final!**
