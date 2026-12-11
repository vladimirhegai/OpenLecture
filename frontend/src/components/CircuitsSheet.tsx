import { memo, useState } from "react";
import { Tex } from "./Markdown";

const math = String.raw;

// One row: a label, one or more formulas, and an optional short plain-text note.
type Row = { k: string; f: string[]; n?: string };
type Section = { id: string; title: string; rows: Row[] };
type Side = { id: string; label: string; sections: Section[] };

// ELEC 221 practice formula sheet (Nilsson & Riedel ch. 1-4, 6-10). Two sides, like the real two-sided sheet.
export const CIRCUIT_SIDES: Side[] = [
  {
    id: "dc",
    label: "Side 1 · DC + transients",
    sections: [
      {
        id: "basics", title: "Basics", rows: [
          { k: "Ohm, power", f: [math`v=iR`, math`p=vi=i^2R=\frac{v^2}{R}`], n: "Passive sign: current into + terminal → p > 0 absorbed" },
          { k: "Series / parallel R", f: [math`R_s=\sum R_k`, math`\frac1{R_p}=\sum\frac1{R_k}`, math`R_1\|R_2=\frac{R_1R_2}{R_1+R_2}`] },
          { k: "Voltage divider", f: [math`v_k=v_s\frac{R_k}{\sum R}`] },
          { k: "Current divider", f: [math`i_1=i_s\frac{R_2}{R_1+R_2}`, math`i_k=i_s\frac{G_k}{\sum G}`] },
          { k: "Δ → Y", f: [math`R_1=\frac{R_bR_c}{R_a+R_b+R_c}`], n: "Y arm = product of the two Δ resistors touching its node ÷ sum of all three" },
          { k: "Y → Δ", f: [math`R_a=\frac{R_1R_2+R_2R_3+R_3R_1}{R_1}`], n: "Δ resistor = sum of pair products ÷ the Y arm opposite it" },
        ],
      },
      {
        id: "methods", title: "Node, mesh, superposition", rows: [
          { k: "Node voltage", f: [math`\sum i_{\text{leaving}}=0`, math`\frac{v_a-v_b}{R}`], n: "N nodes → N−1 equations. V-source between nodes → supernode + constraint" },
          { k: "Mesh current", f: [math`\sum v_{\text{drops}}=0`, math`(i_1-i_2)R\ \text{on shared}`], n: "I-source in one mesh → that mesh current is known; shared → supermesh + constraint" },
          { k: "Dependent source", f: [], n: "Write its controlling v or i in terms of your unknowns; never turn it off" },
          { k: "Superposition", f: [math`x=\sum x_k`], n: "One independent source on at a time: V-source → short, I-source → open" },
        ],
      },
      {
        id: "thev", title: "Thévenin, Norton, max power", rows: [
          { k: "Equivalents", f: [math`V_{Th}=v_{oc}`, math`I_N=i_{sc}`, math`R_{Th}=\frac{v_{oc}}{i_{sc}}`] },
          { k: "R_Th shortcuts", f: [], n: "Only independent sources: turn them off, combine R. Only dependent: test source, R = v_T / i_T" },
          { k: "Source transform", f: [math`v_s=i_sR`], n: "V-source in series with R ⇄ I-source in parallel with the same R" },
          { k: "Max power (DC)", f: [math`R_L=R_{Th}`, math`p_{\max}=\frac{V_{Th}^2}{4R_{Th}}`] },
        ],
      },
      {
        id: "lc", title: "Inductor and capacitor", rows: [
          { k: "Inductor", f: [math`v=L\frac{di}{dt}`, math`i(t)=\frac1L\int_{t_0}^{t}v\,d\tau+i(t_0)`, math`w=\tfrac12Li^2`], n: "i_L can't jump · DC: short circuit" },
          { k: "Capacitor", f: [math`i=C\frac{dv}{dt}`, math`v(t)=\frac1C\int_{t_0}^{t}i\,d\tau+v(t_0)`, math`w=\tfrac12Cv^2`], n: "v_C can't jump · DC: open circuit" },
          { k: "Combining", f: [math`L_s=\sum L`, math`\frac1{L_p}=\sum\frac1L`, math`C_p=\sum C`, math`\frac1{C_s}=\sum\frac1C`], n: "L like R; C the opposite way" },
        ],
      },
      {
        id: "first", title: "First-order RL / RC", rows: [
          { k: "General response", f: [math`x(t)=x_f+\big[x(t_0^+)-x_f\big]e^{-(t-t_0)/\tau}`] },
          { k: "Time constant", f: [math`\tau=\frac{L}{R_{Th}}`, math`\tau=R_{Th}C`], n: "R_Th seen by the L or C, independent sources off" },
          { k: "Snapshot steps", f: [], n: "1) t<0 DC: find i_L(0⁻) / v_C(0⁻)  2) t=0⁺: same i_L, v_C  3) t→∞ DC: x_f  4) τ  5) plug in" },
          { k: "Other quantities", f: [math`v_L=L\frac{di_L}{dt}`, math`i_C=C\frac{dv_C}{dt}`], n: "Find i_L or v_C first, then everything else from it (these CAN jump)" },
          { k: "Time to reach x", f: [math`t=\tau\ln\frac{x(0^+)-x_f}{x-x_f}`] },
          { k: "Rules of thumb", f: [math`e^{-1}=0.368`, math`5\tau\approx\text{done}`], n: "Second switch: restart at t₀ using the value there" },
        ],
      },
      {
        id: "rlc", title: "Second-order RLC", rows: [
          { k: "Parallel RLC", f: [math`\alpha=\frac1{2RC}`, math`\omega_0=\frac1{\sqrt{LC}}`], n: "Solve for v (same across all three); step: final value is i_L" },
          { k: "Series RLC", f: [math`\alpha=\frac{R}{2L}`, math`\omega_0=\frac1{\sqrt{LC}}`], n: "Solve for i (same through all three); step: final value is v_C" },
          { k: "Roots", f: [math`s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}`, math`\omega_d=\sqrt{\omega_0^2-\alpha^2}`] },
          { k: "Overdamped α > ω₀", f: [math`x=x_f+A_1e^{s_1t}+A_2e^{s_2t}`, math`x(0)=x_f+A_1+A_2,\ x'(0)=s_1A_1+s_2A_2`] },
          { k: "Underdamped α < ω₀", f: [math`x=x_f+e^{-\alpha t}(B_1\cos\omega_dt+B_2\sin\omega_dt)`, math`B_1=x(0)-x_f,\ x'(0)=-\alpha B_1+\omega_dB_2`] },
          { k: "Critical α = ω₀", f: [math`x=x_f+(D_1t+D_2)e^{-\alpha t}`, math`D_2=x(0)-x_f,\ x'(0)=D_1-\alpha D_2`] },
          { k: "Initial slope", f: [math`\frac{dv_C}{dt}(0^+)=\frac{i_C(0^+)}{C}`, math`\frac{di_L}{dt}(0^+)=\frac{v_L(0^+)}{L}`], n: "Get i_C(0⁺) from KCL (parallel) or v_L(0⁺) from KVL (series) at t = 0⁺" },
        ],
      },
    ],
  },
  {
    id: "ac",
    label: "Side 2 · AC",
    sections: [
      {
        id: "sin", title: "Sinusoids and complex numbers", rows: [
          { k: "Sinusoid", f: [math`v=V_m\cos(\omega t+\phi)`, math`\omega=2\pi f`, math`T=\frac1f`] },
          { k: "Convert to cos", f: [math`\sin x=\cos(x-90^\circ)`, math`-\cos x=\cos(x+180^\circ)`] },
          { k: "RMS", f: [math`V_{\text{rms}}=\frac{V_m}{\sqrt2}`] },
          { k: "Polar ⇄ rect", f: [math`A\angle\theta=A\cos\theta+jA\sin\theta`, math`|z|=\sqrt{a^2+b^2}`, math`\theta=\tan^{-1}\frac ba\ (+180^\circ\text{ if }a<0)`] },
          { k: "Arithmetic", f: [math`j=1\angle90^\circ`, math`\frac1j=-j`, math`z^*=A\angle{-\theta}`], n: "Add in rectangular, multiply/divide in polar" },
          { k: "Phasor", f: [math`V_m\cos(\omega t+\phi)\ \leftrightarrow\ V_m\angle\phi`] },
        ],
      },
      {
        id: "z", title: "Impedance and admittance", rows: [
          { k: "Elements", f: [math`Z_R=R`, math`Z_L=j\omega L`, math`Z_C=\frac1{j\omega C}=\frac{-j}{\omega C}`] },
          { k: "Ohm's law (phasor)", f: [math`\mathbf V=Z\mathbf I`, math`Z=R+jX`], n: "X > 0 inductive, X < 0 capacitive" },
          { k: "Admittance", f: [math`Y=\frac1Z=G+jB`] },
          { k: "Combining", f: [math`Z_s=\sum Z`, math`Y_p=\sum Y`, math`Z_1\|Z_2=\frac{Z_1Z_2}{Z_1+Z_2}`] },
          { k: "Lead / lag", f: [], n: "ELI the ICE man: inductor V leads I by 90°, capacitor I leads V by 90°" },
        ],
      },
      {
        id: "acan", title: "AC circuit analysis", rows: [
          { k: "Recipe", f: [], n: "1) phasors + impedances  2) solve exactly like DC (divider, node, mesh, Thévenin)  3) back to cos(ωt + angle)" },
          { k: "Dividers", f: [math`\mathbf V_k=\mathbf V_s\frac{Z_k}{\sum Z}`, math`\mathbf I_1=\mathbf I_s\frac{Z_2}{Z_1+Z_2}`] },
          { k: "Thévenin", f: [math`\mathbf V_{Th}=\mathbf V_{oc}`, math`Z_{Th}=\frac{\mathbf V_{oc}}{\mathbf I_{sc}}`] },
          { k: "Two frequencies", f: [], n: "Superposition: solve each source at its own ω, add in the TIME domain only" },
        ],
      },
      {
        id: "pow", title: "AC power", rows: [
          { k: "Average (real)", f: [math`P=\tfrac12V_mI_m\cos(\theta_v-\theta_i)=V_{\text{rms}}I_{\text{rms}}\cos\theta`], n: "Watts (W)" },
          { k: "Reactive", f: [math`Q=V_{\text{rms}}I_{\text{rms}}\sin(\theta_v-\theta_i)`], n: "VAR · Q > 0 inductive, Q < 0 capacitive" },
          { k: "Complex, apparent", f: [math`S=\mathbf V_{\text{rms}}\mathbf I_{\text{rms}}^*=\tfrac12\mathbf V\mathbf I^*=P+jQ`, math`|S|=V_{\text{rms}}I_{\text{rms}}`], n: "|S| in VA" },
          { k: "From Z", f: [math`S=I_{\text{rms}}^2Z=\frac{V_{\text{rms}}^2}{Z^*}`, math`P=I_{\text{rms}}^2R`, math`Q=I_{\text{rms}}^2X`] },
          { k: "Power factor", f: [math`\text{pf}=\cos(\theta_v-\theta_i)=\frac{P}{|S|}`, math`\tan\theta=\frac QP`], n: "Lagging = current lags = inductive. Leading = capacitive" },
          { k: "Several loads", f: [math`S_{\text{tot}}=\sum S_k`, math`P_{\text{tot}}=\sum P_k`, math`Q_{\text{tot}}=\sum Q_k`] },
          { k: "Load from P and pf", f: [math`\theta=\cos^{-1}(\text{pf})`, math`Q=P\tan\theta`, math`I_{\text{rms}}=\frac{P}{V_{\text{rms}}\,\text{pf}}`] },
          { k: "Line loss", f: [math`P_{\text{loss}}=I_{\text{rms}}^2R_{\text{line}}`] },
        ],
      },
      {
        id: "pfc", title: "Power-factor correction", rows: [
          { k: "Capacitor needed", f: [math`Q_C=P(\tan\theta_{\text{old}}-\tan\theta_{\text{new}})`, math`C=\frac{Q_C}{\omega V_{\text{rms}}^2}`], n: "Parallel C changes Q only; P stays the same" },
        ],
      },
      {
        id: "acmax", title: "AC maximum power", rows: [
          { k: "Any Z_L", f: [math`Z_L=Z_{Th}^*`, math`P_{\max}=\frac{|\mathbf V_{Th}|^2}{8R_{Th}}=\frac{V_{Th,\text{rms}}^2}{4R_{Th}}`] },
          { k: "Only R_L", f: [math`R_L=|Z_{Th}|`] },
        ],
      },
    ],
  },
];

export const CircuitsSheet = memo(function CircuitsSheet() {
  const [sideId, setSideId] = useState(CIRCUIT_SIDES[0].id);
  const side = CIRCUIT_SIDES.find((s) => s.id === sideId) ?? CIRCUIT_SIDES[0];

  function jump(id: string) {
    document.getElementById(`cs-${id}`)?.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  return (
    <div className="circuits-sheet">
      <div className="circuits-sheet-tabs" role="tablist" aria-label="Formula sheet side">
        {CIRCUIT_SIDES.map((s) => (
          <button key={s.id} type="button" role="tab" aria-selected={s.id === side.id}
            className="circuits-sheet-tab" onClick={() => setSideId(s.id)}>
            {s.label}
          </button>
        ))}
      </div>
      <nav className="circuits-sheet-jump" aria-label="Sections">
        {side.sections.map((sec) => (
          <button key={sec.id} type="button" onClick={() => jump(sec.id)}>{sec.title}</button>
        ))}
      </nav>
      <div className="circuits-sheet-body" role="tabpanel" tabIndex={0}>
        {side.sections.map((sec) => (
          <section key={sec.id} id={`cs-${sec.id}`} className="circuits-sheet-section">
            <h3>{sec.title}</h3>
            <dl>
              {sec.rows.map((row) => (
                <div key={row.k} className="circuits-sheet-row">
                  <dt>{row.k}</dt>
                  <dd>
                    {row.f.map((latex) => <Tex key={latex} latex={math`\displaystyle ${latex}`} display={false} />)}
                    {row.n && <span className="circuits-sheet-note">{row.n}</span>}
                  </dd>
                </div>
              ))}
            </dl>
          </section>
        ))}
      </div>
    </div>
  );
});
