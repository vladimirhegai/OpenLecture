import { Download, Move, Printer, RotateCcw, ZoomIn, ZoomOut } from "lucide-react";
import { useEffect, useLayoutEffect, useRef, useState, type PointerEvent } from "react";
import { filterSections, SectionsContent } from "./CircuitsSheet";
import {
  SHEET_COLUMNS1,
  SHEET_COLUMNS2,
  SHEET_COLUMNS3,
  SHEET_COLUMNS4,
  SHEET_SIDE1,
  SHEET_SIDE2,
  SHEET_SIDE3,
  SHEET_SIDE4,
} from "./circuitsSheetData";

type Offset = { x: number; y: number };
type Offsets = Record<string, Offset>;

const STORAGE_KEY = "ol-circuits-paper-offsets-v2";

function loadOffsets(): Offsets {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? JSON.parse(raw) : {};
  } catch {
    return {};
  }
}

export function CircuitsPaperPage() {
  const [coreOnly, setCoreOnly] = useState(true);
  const [zoom, setZoom] = useState(1.15);
  const [moveMode, setMoveMode] = useState(false);
  const [offsets, setOffsets] = useState<Offsets>(loadOffsets);
  const [fill1, setFill1] = useState<number | null>(null);
  const [fill2, setFill2] = useState<number | null>(null);

  const page1InnerRef = useRef<HTMLDivElement>(null);
  const page2InnerRef = useRef<HTMLDivElement>(null);
  const content1Ref = useRef<HTMLDivElement>(null);
  const content2Ref = useRef<HTMLDivElement>(null);

  const dragRef = useRef<{
    id: string;
    pointerId: number;
    startX: number;
    startY: number;
    orig: Offset;
  } | null>(null);

  const side1 = filterSections(SHEET_SIDE1, coreOnly);
  const side2 = filterSections(SHEET_SIDE2, coreOnly);
  const side3 = filterSections(SHEET_SIDE3, coreOnly);
  const side4 = filterSections(SHEET_SIDE4, coreOnly);

  useEffect(() => {
    document.title = "ELEC 221 Final Formula Sheet · Letter Paper";
    document.documentElement.removeAttribute("data-theme");
  }, []);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(offsets));
    } catch {
      // ignore
    }
  }, [offsets]);

  // Measure actual area fill % inside the 8.5x11 printable area (excluding 0.35in margins)
  useLayoutEffect(() => {
    function measure(inner: HTMLDivElement | null, content: HTMLDivElement | null, setter: (v: number) => void) {
      if (!inner || !content) return;
      const boxH = inner.clientHeight;
      const boxW = inner.clientWidth;
      if (boxH <= 0 || boxW <= 0) return;
      // If multi-column content overflows horizontally (extra columns beyond page width),
      // scrollWidth > clientWidth means > 100% fill!
      const hRatio = content.scrollHeight / boxH;
      const wRatio = content.scrollWidth / boxW;
      if (wRatio > 1.02) {
        setter(Math.round(wRatio * 100));
      } else {
        // Estimate fill by measuring bounding boxes of all cards inside content
        const cards = [...content.querySelectorAll<HTMLElement>(".paper-section, .paper-ex")];
        const innerRect = inner.getBoundingClientRect();
        const scale = innerRect.width / boxW || 1;
        let usedArea = 0;
        for (const c of cards) {
          // A recipe card split across columns has one rect per column piece.
          for (const r of c.getClientRects()) usedArea += (r.width / scale) * (r.height / scale);
        }
        const pct = Math.round((usedArea / (boxW * boxH)) * 100);
        setter(Math.max(pct, Math.round(hRatio * 100 * 0.5)));
      }
    }
    const id = requestAnimationFrame(() => {
      measure(page1InnerRef.current, content1Ref.current, setFill1);
      measure(page2InnerRef.current, content2Ref.current, setFill2);
    });
    return () => cancelAnimationFrame(id);
  }, [coreOnly, side1.length, side2.length]);

  function onWheel(e: React.WheelEvent) {
    if (!e.ctrlKey && !e.metaKey) return;
    e.preventDefault();
    setZoom((z) => Math.max(0.6, Math.min(2.4, +(z + (e.deltaY < 0 ? 0.1 : -0.1)).toFixed(2))));
  }

  function startDrag(e: PointerEvent<HTMLDivElement>, id: string) {
    if (!moveMode || e.button !== 0) return;
    e.preventDefault();
    e.currentTarget.setPointerCapture(e.pointerId);
    dragRef.current = {
      id,
      pointerId: e.pointerId,
      startX: e.clientX,
      startY: e.clientY,
      orig: offsets[id] ?? { x: 0, y: 0 },
    };
  }

  function onDragMove(e: PointerEvent<HTMLDivElement>) {
    const d = dragRef.current;
    if (!d || d.pointerId !== e.pointerId) return;
    const dx = Math.round((e.clientX - d.startX) / zoom);
    const dy = Math.round((e.clientY - d.startY) / zoom);
    setOffsets((prev) => ({ ...prev, [d.id]: { x: d.orig.x + dx, y: d.orig.y + dy } }));
  }

  function endDrag(e: PointerEvent<HTMLDivElement>) {
    if (dragRef.current?.pointerId === e.pointerId) {
      dragRef.current = null;
    }
  }

  function wrapCard(id: string, node: React.ReactNode) {
    const off = offsets[id];
    const hasOff = off && (off.x !== 0 || off.y !== 0);
    return (
      <div
        key={id}
        className={`paper-draggable${id.startsWith("s-") ? " is-flow" : ""}${moveMode ? " is-movable" : ""}`}
        style={hasOff ? { transform: `translate(${off.x}px, ${off.y}px)` } : undefined}
        onPointerDown={(e) => startDrag(e, id)}
        onPointerMove={onDragMove}
        onPointerUp={endDrag}
        onPointerCancel={endDrag}
      >
        {node}
      </div>
    );
  }

  return (
    <div className="paper-desk" onWheel={onWheel}>
      <header className="paper-toolbar">
        <div className="paper-toolbar-left">
          <strong>ELEC 221 Final Formula Sheet</strong>
          <span className="paper-meta">US Letter (8.5″ × 11″) · 0.25″ printer margin · Monochrome</span>
        </div>
        <div className="paper-toolbar-mid">
          <span className={`paper-fill${fill1 && fill1 > 100 ? " is-over" : ""}`}>
            Side 1: {fill1 ?? "…"}%
          </span>
          <span className={`paper-fill${fill2 && fill2 > 100 ? " is-over" : ""}`}>
            Side 2: {fill2 ?? "…"}%
          </span>
        </div>
        <div className="paper-toolbar-right">
          <button
            type="button"
            className={`paper-btn${coreOnly ? " is-active" : ""}`}
            onClick={() => setCoreOnly((v) => !v)}
          >
            {coreOnly ? "Core ★ only" : "All items"}
          </button>
          <button
            type="button"
            className={`paper-btn${moveMode ? " is-active" : ""}`}
            onClick={() => setMoveMode((v) => !v)}
            title="Drag any card to nudge its position on the page"
          >
            <Move size={13} /> {moveMode ? "Moving ON" : "Move cards"}
          </button>
          {Object.keys(offsets).length > 0 && (
            <button type="button" className="paper-btn" onClick={() => setOffsets({})} title="Reset card positions">
              <RotateCcw size={13} /> Reset
            </button>
          )}
          <div className="paper-zoom-grp">
            <button
              type="button"
              className="paper-btn"
              onClick={() => setZoom((z) => Math.max(0.6, +(z - 0.15).toFixed(2)))}
              aria-label="Zoom out"
            >
              <ZoomOut size={13} />
            </button>
            <span className="paper-zoom-val">{Math.round(zoom * 100)}%</span>
            <button
              type="button"
              className="paper-btn"
              onClick={() => setZoom((z) => Math.min(2.4, +(z + 0.15).toFixed(2)))}
              aria-label="Zoom in"
            >
              <ZoomIn size={13} />
            </button>
          </div>
          <button type="button" className="paper-btn" onClick={() => window.print()}>
            <Printer size={13} /> Print 4 pages
          </button>
          <a
            className="paper-btn is-primary"
            href="/ELEC221-formula-sheet-2up.pdf"
            download="ELEC221-formula-sheet-2up.pdf"
            title="One sheet of paper: pages 1-2 on the front, 3-4 on the back, two-sided (flip on short edge)"
          >
            <Download size={13} /> Save PDF (2 per side, 2-sided)
          </a>
        </div>
      </header>

      <main className="paper-stage">
        <div className="paper-zoom-wrap" style={{ zoom }}>
          {/* SIDE 1 */}
          <div className="paper-sheet" data-side="1">
            <div className="paper-printable" ref={page1InnerRef}>
              <div className="paper-page-hdr">
                <span>ELEC 221 FINAL · SIDE 1: DC → RLC</span>
                <span>Δ–Y · NODE/MESH · THÉVENIN · L &amp; C · RL/RC · RLC</span>
              </div>
              <div className="paper-cols side1-cols is-fixed" ref={content1Ref}>
                <SectionsContent sections={side1} wrapCard={wrapCard} columns={SHEET_COLUMNS1} />
              </div>
            </div>
          </div>

          {/* SIDE 2 */}
          <div className="paper-sheet" data-side="2">
            <div className="paper-printable" ref={page2InnerRef}>
              <div className="paper-page-hdr">
                <span>ELEC 221 FINAL · SIDE 2: AC</span>
                <span>PHASORS · IMPEDANCE · AC ANALYSIS · POWER</span>
              </div>
              <div className="paper-cols side2-cols is-fixed" ref={content2Ref}>
                <SectionsContent sections={side2} wrapCard={wrapCard} columns={SHEET_COLUMNS2} />
              </div>
            </div>
          </div>

          {/* PAGES 3-4: worked textbook examples */}
          {[
            { n: 3, sections: side3, columns: SHEET_COLUMNS3, title: "WORKED TEXTBOOK EXAMPLES · DC", tags: "SOURCE TRANSFORMS · NODAL · MESH · THÉVENIN & NORTON" },
            { n: 4, sections: side4, columns: SHEET_COLUMNS4, title: "WORKED TEXTBOOK EXAMPLES · TRANSIENTS & AC", tags: "RL/RC · RLC · AC ANALYSIS · AC POWER" },
          ].map((pg) => (
            <div className="paper-sheet" data-side={pg.n} key={pg.n}>
              <div className="paper-printable">
                <div className="paper-page-hdr">
                  <span>ELEC 221 FINAL · PAGE {pg.n}: {pg.title}</span>
                  <span>{pg.tags}</span>
                </div>
                <div className={`paper-cols side${pg.n}-cols worked-cols is-fixed`}>
                  <SectionsContent sections={pg.sections} wrapCard={wrapCard} columns={pg.columns} />
                </div>
              </div>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
