import { FileText, Grip, X } from "lucide-react";
import { memo, useRef, useState, type KeyboardEvent, type PointerEvent } from "react";
import { useStored } from "../theme";
import { Tex } from "./Markdown";
import { CircuitsSheet } from "./CircuitsSheet";

const FORMULA_SHEET_NOTES = new Set([
  "1e13b9a3-b8a2-43a7-bcb3-6d372b1f5249", // Laplace Transforms: Learn It in One Day
  "77d4b2e9-9cf0-431d-854c-7f580645c4bf", // End of day review (1)
  "f3002276-03ae-4e21-b73e-fc859664735c", // Final Study Guide
  "a9a21190-4695-425a-8795-f06f4b4abda3", // Final 1 · Laplace + Linear Speedrun
  "b4142ffa-7c87-411b-9ee6-c177cee2f986", // Final 2 · Euler, Runge–Kutta + Light Review
  "2e8653e4-3d9e-4517-8551-b43916e58311", // Final 3 · Tutorial + Practice-Sheet Problems
  "9bf29baf-3b13-47ba-8c36-13dca5f91c15", // Final 4 · Exam-Day Drill
  "e0c26c03-972f-4006-a6ae-eec1c0166d0f", // Final Practice
]);

// ELEC 221 notes get the circuits practice sheet instead of the Laplace table.
const CIRCUIT_SHEET_NOTES = new Set([
  "78ed8524-4fdd-4e81-ba65-a9c4a5f0482a", // ELEC 221 Final · The Complete Guide
  "2279f3d6-eebb-4547-92b9-0d50c816ad5d", // Final · 1. RL/RC Review and Series RLC Circuits
  "9cd472ac-3b7f-48c8-88ea-8fe060e2beb0", // Final · 2. Phasors and AC Circuit Analysis
  "c1d30126-bab4-421d-aeee-a32a3a5c65f7", // Final · 3. AC Power
  "fe21b4d2-da53-4e4c-a807-ae6c2b92bf28", // ELEC 221 Final Study Guide
  "2ae55a00-a7d9-489d-943b-ab58ed5bf516", // Midterm 2 · 1. Inductors and Capacitors
  "a452bb6a-a616-4582-a8f0-0ba9b36e8a9d", // Midterm 2 · 2. RL and RC Circuits
  "27718ba2-258e-416a-b553-041c97f0ead7", // Midterm 2 · 3. Parallel RLC Circuits
  "1cea65d8-43fa-4ff4-8cf6-4bbc2fe73bb4", // Midterm 2 Practice Questions
  "3b092fdc-7ccd-4154-a1ba-66f4a3c89972", // Midterm 2 Practice Questions 2 (textbook)
  "9b25cc14-ad3c-4306-886a-81065aafc951", // Practice Problems (midterm 1)
  "4463001f-6e90-4e75-9c5e-d1e0ef74faa5", // Midterm Questions (midterm 1)
]);

export type SheetKind = "laplace" | "circuits";

export function formulaSheetFor(noteId: string | undefined): SheetKind | null {
  if (noteId === undefined) return null;
  if (FORMULA_SHEET_NOTES.has(noteId)) return "laplace";
  if (CIRCUIT_SHEET_NOTES.has(noteId)) return "circuits";
  return null;
}

export function supportsFormulaSheet(noteId: string | undefined) {
  return formulaSheetFor(noteId) !== null;
}
const PANEL_ID = "exam-formula-sheet";
const math = String.raw;
const transform = math`\xleftrightarrow{\mathcal{L}}`;

// Each entry is one box on the professor's sheet. Entries can wrap between fragments.
const FORMULAS = [
  ["Linearity", math`\alpha g(t)+\beta h(t)`, math`${transform} \alpha G(s)+\beta H(s)`],
  ["Time delay", math`g(t-t_0)`, math`${transform} G(s)e^{-st_0},`, math`t_0>0`],
  ["Exponential shift", math`e^{s_0t}g(t)`, math`${transform} G(s-s_0)`],
  ["Convolution", math`g(t)*h(t)`, math`${transform} G(s)H(s)`],
  ["Final value theorem", math`\lim_{t\to\infty}g(t)=\lim_{s\to0}sG(s)`, math`\underline{\text{if both limits exist}}`],
  ["Unit impulse", math`\delta(t)`, math`${transform} 1,`, math`\text{All }s`],
  ["Initial value theorem", math`g(0^+)=\lim_{s\to\infty}sG(s)`],
  ["Multiplication by −t", math`-tg(t)`, math`${transform} \frac{d}{ds}(G(s))`],
  ["Unit step", math`u(t)`, math`${transform} 1/s,`, math`\mathrm{Re}(s)>0`],
  ["Time scaling", math`g(at)`, math`${transform} (1/a)G(s/a),`, math`a>0`],
  ["Reciprocal time scaling", math`(1/a)g(t/a)`, math`${transform} G(as),`, math`a>0`],
  ["First time derivative", math`\frac{d}{dt}(g(t))`, math`${transform} sG(s)-g(0^-)`],
  ["Nth time derivative",
    math`\frac{d^N}{dt^N}(g(t))`,
    math`${transform} s^NG(s)`,
    math`{}-\sum_{n=1}^N s^{N-n}\left[\frac{d^{n-1}}{dt^{n-1}}(g(t))\right]_{t=0^-}`,
  ],
  ["Power of t", math`t^n u(t)`, math`${transform} \frac{n!}{s^{n+1}},`, math`\mathrm{Re}(s)>0`],
  ["Exponentially weighted power", math`t^n e^{-\alpha t}u(t)`, math`${transform} \frac{n!}{(s+\alpha)^{n+1}},`, math`\mathrm{Re}(s)>-\alpha`],
  ["Time integration", math`\int_{0^-}^{t}g(\tau)\,d\tau`, math`${transform} G(s)/s`],
  ["Damped sine",
    math`e^{-\alpha t}\sin(\omega_n t)u(t)`,
    math`${transform} \frac{\omega_n}{(s+\alpha)^2+\omega_n^2},`,
    math`\mathrm{Re}(s)>-\alpha`,
  ],
  ["Forward and inverse transforms",
    math`g(t)=\frac{1}{j2\pi}\int_{\sigma-j\infty}^{\sigma+j\infty}G(s)e^{st}\,ds`,
    math`${transform} G(s)=\int_{0^-}^{\infty}g(t)e^{-st}\,dt`,
  ],
  ["Damped cosine",
    math`e^{-\alpha t}\cos(\omega_n t)u(t)`,
    math`${transform} \frac{s+\alpha}{(s+\alpha)^2+\omega_n^2},`,
    math`\mathrm{Re}(s)>-\alpha`,
  ],
];

type Frame = Pick<DOMRectReadOnly, "x" | "y" | "width" | "height">;
type Mode = "move" | "resize-start" | "resize-end";
type Gesture = {
  mode: Mode;
  pointerId: number;
  x: number;
  y: number;
  start: Frame;
  current?: Frame;
};

const ARROW_KEYS: Record<string, [number, number]> = {
  ArrowLeft: [-16, 0], ArrowRight: [16, 0], ArrowUp: [0, -16], ArrowDown: [0, 16],
};

function clamp(value: number, min: number, max: number) {
  return Math.max(min, Math.min(value, max));
}

function adjustFrame(frame: Frame, mode: Mode, dx: number, dy: number): Frame {
  const { x, y, width, height } = frame;
  const { clientWidth, clientHeight } = document.documentElement;
  if (mode === "move") {
    return { x: clamp(x + dx, 0, clientWidth - width), y: clamp(y + dy, 0, clientHeight - height), width, height };
  }

  const minWidth = Math.min(280, width);
  const minHeight = Math.min(160, height);
  if (mode === "resize-start") {
    const left = clamp(x + dx, 0, x + width - minWidth);
    const top = clamp(y + dy, 0, y + height - minHeight);
    return { x: left, y: top, width: x + width - left, height: y + height - top };
  }

  return { x, y, width: clamp(width + dx, minWidth, clientWidth - x), height: clamp(height + dy, minHeight, clientHeight - y) };
}

const FormulaList = memo(function FormulaList() {
  return (
    <ul className="formula-sheet-list" role="list" aria-label="Laplace transform pairs" tabIndex={0}>
      {FORMULAS.map(([name, ...fragments]) => (
        <li key={name}>
          <strong className="formula-sheet-name">{name}</strong>
          {fragments.map((latex) => <Tex key={latex} latex={math`\displaystyle ${latex}`} display={false} />)}
        </li>
      ))}
    </ul>
  );
});

export function FormulaSheetButton({ open, onToggle }: { open: boolean; onToggle: () => void }) {
  return (
    <button
      className="btn formula-sheet-toggle"
      type="button"
      aria-expanded={open}
      aria-controls={open ? PANEL_ID : undefined}
      onClick={onToggle}
    >
      <FileText size={16} aria-hidden="true" /> Formula sheet
    </button>
  );
}

export function FormulaSheetPanel({ onClose, kind = "laplace" }: { onClose: () => void; kind?: SheetKind }) {
  const panel = useRef<HTMLElement>(null);
  const gesture = useRef<Gesture | null>(null);
  const [saved, setSaved] = useStored<Frame | null>(kind === "circuits" ? "ol-circuits-formula-sheet-bounds" : "ol-laplace-formula-sheet-bounds", null);
  const [preview, setPreview] = useState<Frame | null>(null);
  const frame = preview ?? saved;

  function begin(event: PointerEvent<HTMLButtonElement>, mode: Mode) {
    if (event.button !== 0 || gesture.current || !panel.current) return;
    event.currentTarget.setPointerCapture(event.pointerId);
    gesture.current = {
      mode, pointerId: event.pointerId, x: event.clientX, y: event.clientY,
      start: panel.current.getBoundingClientRect(),
    };
  }

  function update(event: PointerEvent<HTMLElement>) {
    const active = gesture.current;
    if (!active || active.pointerId !== event.pointerId) return;
    active.current = adjustFrame(active.start, active.mode, event.clientX - active.x, event.clientY - active.y);
    setPreview(active.current);
  }

  function finish(event: PointerEvent<HTMLElement>) {
    const active = gesture.current;
    if (!active || active.pointerId !== event.pointerId) return;
    gesture.current = null;
    if (active.current) setSaved(active.current);
    setPreview(null);
  }

  function adjustWithKeyboard(event: KeyboardEvent<HTMLButtonElement>, mode: Mode) {
    const delta = ARROW_KEYS[event.key];
    if (!delta || !panel.current) return;
    event.preventDefault();
    setSaved(adjustFrame(panel.current.getBoundingClientRect(), mode, ...delta));
  }

  return (
    <aside
      ref={panel}
      className={kind === "circuits" ? "formula-sheet-panel is-circuits" : "formula-sheet-panel"}
      id={PANEL_ID}
      aria-labelledby="exam-formula-sheet-title"
      style={frame ? {
        left: `clamp(0px, ${frame.x}px, calc(100% - ${frame.width}px))`,
        top: `clamp(0px, ${frame.y}px, calc(100dvh - ${frame.height}px))`,
        right: "auto",
        bottom: "auto",
        width: frame.width,
        height: frame.height,
        maxHeight: "100dvh",
      } : undefined}
      onPointerMove={update}
      onLostPointerCapture={finish}
    >
      <button
        className="formula-sheet-resize at-start"
        type="button"
        aria-label="Resize formula sheet from top left"
        title="Drag the corner to resize"
        onPointerDown={(event) => begin(event, "resize-start")}
        onKeyDown={(event) => adjustWithKeyboard(event, "resize-start")}
      />
      <header className="formula-sheet-header">
        <button
          className="formula-sheet-move"
          type="button"
          aria-label="Move formula sheet"
          title="Drag to move the formula sheet"
          onPointerDown={(event) => begin(event, "move")}
          onKeyDown={(event) => adjustWithKeyboard(event, "move")}
        >
          <Grip size={16} aria-hidden="true" />
          <strong id="exam-formula-sheet-title">{kind === "circuits" ? "Circuits formula sheet" : "Exam formula sheet"}</strong>
        </button>
        <button className="icon-btn" type="button" aria-label="Close formula sheet" onClick={onClose}>
          <X size={17} aria-hidden="true" />
        </button>
      </header>
      {kind === "circuits" ? <CircuitsSheet /> : <FormulaList />}
      <button
        className="formula-sheet-resize at-end"
        type="button"
        aria-label="Resize formula sheet from bottom right"
        title="Drag the corner to resize"
        onPointerDown={(event) => begin(event, "resize-end")}
        onKeyDown={(event) => adjustWithKeyboard(event, "resize-end")}
      />
    </aside>
  );
}
