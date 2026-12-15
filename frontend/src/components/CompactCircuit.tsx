import { memo, useMemo } from "react";

type Elem = {
  kind: string;
  x1: number;
  y1: number;
  x2: number;
  y2: number;
  label: string;
  v?: string;
  vRev?: string;
  i?: string;
  iRev?: string;
  state?: string;
  action?: string;
};

type Wire = { x1: number; y1: number; x2: number; y2: number };
type NodeLabel = { x: number; y: number; text: string; pos: string };
type Terminal = { x: number; y: number; text: string };
type Ground = { x: number; y: number };

function cleanTex(s: string): string {
  return s
    .replace(/\$/g, "")
    .replace(/\\,/g, " ")
    .replace(/\\mathrm\{([^}]+)\}/g, "$1")
    .replace(/\\Omega/g, "Ω")
    .replace(/\\mu/g, "µ")
    .replace(/\\angle/g, "∠")
    .replace(/\^\\circ/g, "°")
    .replace(/\\Delta/g, "Δ")
    .replace(/\\phi/g, "φ")
    .replace(/\\beta/g, "β")
    .replace(/\\alpha/g, "α")
    .replace(/\\omega/g, "ω")
    .replace(/\\parallel/g, "∥")
    .replace(/\\sigma/g, "σ")
    .replace(/\\theta/g, "θ")
    .replace(/\\(cos|sin)\b/g, "$1")
    .replace(/\\(?:mathbf|boldsymbol|mathit|textbf)\{([^}]+)\}/g, "$1")
    .replace(/\\text\{([^}]+)\}/g, "$1")
    .replace(/\\([{}])/g, "$1")
    .replace(/\\[ ;:!]/g, " ")
    .replace(/_\{([^}]+)\}/g, "\u0001$1\u0002")
    .replace(/_([A-Za-z0-9Ͱ-Ͽ])/g, "\u0001$1\u0002")
    .replace(/\s+/g, " ")
    .trim();
}

/** Label text with real subscripts: "R\u0001Th\u0002" draws R with a small, lowered "Th". */
function sub(text: string | undefined) {
  if (!text || !text.includes("\u0001")) return text;
  let lowered = false;
  return text.split(/(\u0001[^\u0002]*\u0002)/).map((part, k) => {
    if (part.startsWith("\u0001")) {
      lowered = true;
      return (
        <tspan key={k} dy="0.3em" fontSize="75%">
          {part.slice(1, -1)}
        </tspan>
      );
    }
    if (!part) return null;
    const back = lowered;
    lowered = false;
    return back ? (
      <tspan key={k} dy="-0.3em">
        {part}
      </tspan>
    ) : (
      part
    );
  });
}

function parseSchematic(source: string) {
  const elems: Elem[] = [];
  const wires: Wire[] = [];
  const labels: NodeLabel[] = [];
  const terminals: Terminal[] = [];
  const grounds: Ground[] = [];

  for (const raw of source.split("\n")) {
    const line = raw.trim();
    if (!line || line.startsWith("#")) continue;

    // wire x1,y1 -> x2,y2 (-> x3,y3 ...)
    if (line.startsWith("wire ")) {
      const pts = [...line.matchAll(/(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/g)].map((m) => [
        parseFloat(m[1]),
        parseFloat(m[2]),
      ]);
      for (let k = 0; k + 1 < pts.length; k++) {
        wires.push({ x1: pts[k][0], y1: pts[k][1], x2: pts[k + 1][0], y2: pts[k + 1][1] });
      }
      continue;
    }

    // ground x,y
    const gM = line.match(/^ground\s+(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/);
    if (gM) {
      grounds.push({ x: parseFloat(gM[1]), y: parseFloat(gM[2]) });
      continue;
    }

    // terminal x,y "a" right
    const tM = line.match(/^terminal\s+(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)(?:\s+"([^"]*)")?/);
    if (tM) {
      terminals.push({ x: parseFloat(tM[1]), y: parseFloat(tM[2]), text: cleanTex(tM[3] ?? "") });
      continue;
    }

    // label x,y "a" above
    const lM = line.match(/^label\s+(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)\s+"([^"]*)"(?:\s+(\w+))?/);
    if (lM) {
      labels.push({
        x: parseFloat(lM[1]),
        y: parseFloat(lM[2]),
        text: cleanTex(lM[3]),
        pos: lM[4] ?? "above",
      });
      continue;
    }

    // Component: ID x1,y1 -> x2,y2 "label" [v="..."] [i="..."] [i_rev="..."]
    const cM = line.match(
      /^([A-Za-z][A-Za-z0-9_]*)\s+(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)\s*->\s*(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)(.*)$/,
    );
    if (cM) {
      const [, id, sx1, sy1, sx2, sy2, rest] = cM;
      const kind = id[0].toUpperCase();
      const mainLabelM = rest.match(/^\s*"([^"]*)"/);
      const vM = rest.match(/\bv="([^"]*)"/);
      const vrM = rest.match(/\bv_rev="([^"]*)"/);
      const iM = rest.match(/\bi="([^"]*)"/);
      const irM = rest.match(/\bi_rev="([^"]*)"/);
      const stM = rest.match(/\bstate=(\w+)/);
      const acM = rest.match(/\baction=(\w+)/);
      elems.push({
        kind,
        x1: parseFloat(sx1),
        y1: parseFloat(sy1),
        x2: parseFloat(sx2),
        y2: parseFloat(sy2),
        label: cleanTex(mainLabelM?.[1] ?? ""),
        v: vM ? cleanTex(vM[1]) : undefined,
        vRev: vrM ? cleanTex(vrM[1]) : undefined,
        i: iM ? cleanTex(iM[1]) : undefined,
        iRev: irM ? cleanTex(irM[1]) : undefined,
        state: stM?.[1],
        action: acM?.[1],
      });
    }
  }
  return { elems, wires, labels, terminals, grounds };
}

/** Ultra-compact monochrome schematic for exam formula sheets:
 *  replaces bulky zigzag/coil/plate symbols with tight labeled boxes (e.g. [4 Ω], [L 20mH], [12V +/−]). */
export const CompactCircuit = memo(function CompactCircuit({ source }: { source: string }) {
  const parsed = useMemo(() => parseSchematic(source), [source]);

  const xs: number[] = [];
  const ys: number[] = [];
  for (const e of parsed.elems) {
    xs.push(e.x1, e.x2);
    ys.push(e.y1, e.y2);
  }
  for (const w of parsed.wires) {
    xs.push(w.x1, w.x2);
    ys.push(w.y1, w.y2);
  }
  for (const t of parsed.terminals) {
    xs.push(t.x);
    ys.push(t.y);
  }
  if (xs.length === 0) return null;

  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);

  // Tight grid scaling with crisp, readable text labels and safe padding so top/bottom/side annotations never clip
  const sx = 30;
  const sy = 23;
  const padX = 24;
  const padTop = 21;
  const padBot = 16 + (parsed.grounds.length ? 6 : 0);
  const mapX = (x: number) => (x - minX) * sx + padX;
  const mapY = (y: number) => (maxY - y) * sy + padTop;

  const width = Math.max(92, (maxX - minX) * sx + padX * 2);
  const height = Math.max(48, (maxY - minY) * sy + padTop + padBot);

  function dirArrow(x1: number, y1: number, x2: number, y2: number): string {
    const dx = x2 - x1;
    const dy = y2 - y1;
    if (Math.abs(dx) >= Math.abs(dy)) return dx >= 0 ? "→" : "←";
    return dy >= 0 ? "↑" : "↓";
  }

  return (
    <svg
      className="compact-circuit"
      viewBox={`0 0 ${width.toFixed(1)} ${height.toFixed(1)}`}
      width={width}
      height={height}
      role="img"
      aria-label="Compact circuit diagram"
    >
      {/* Wires */}
      {parsed.wires.map((w, idx) => (
        <line
          key={`w-${idx}`}
          x1={mapX(w.x1)}
          y1={mapY(w.y1)}
          x2={mapX(w.x2)}
          y2={mapY(w.y2)}
          stroke="#111"
          strokeWidth={0.9}
        />
      ))}

      {/* Components: wire behind + compact labeled box/badge in the middle */}
      {parsed.elems.map((e, idx) => {
        const px1 = mapX(e.x1);
        const py1 = mapY(e.y1);
        const px2 = mapX(e.x2);
        const py2 = mapY(e.y2);
        const mx = (px1 + px2) / 2;
        const my = (py1 + py2) / 2;
        const horiz = Math.abs(px2 - px1) >= Math.abs(py2 - py1);

        const isSourceV = e.kind === "V" || e.kind === "E";
        const isSourceI = e.kind === "I" || e.kind === "G" || e.kind === "F";
        const isDep = e.kind === "E" || e.kind === "G" || e.kind === "F";
        const isSwitch = e.kind === "S";

        // Prefix L or C explicitly if not obvious from unit
        let tag = e.label;
        if (e.kind === "L" && !/^L/i.test(tag)) tag = `L ${tag}`;
        if (e.kind === "C" && !/^C/i.test(tag)) tag = `C ${tag}`;
        if (isSourceI) tag = `${tag} ${dirArrow(e.x1, e.y1, e.x2, e.y2)}`;
        if (isSwitch) {
          const act = e.action === "open" ? "opens" : e.action === "close" ? "closes" : "";
          tag = tag ? `SW ${tag}${act ? ` ${act}` : ""}` : `SW${act ? ` ${act}` : ""}`;
        }

        const boxW = Math.max(24, tag.replace(/[\u0001\u0002]/g, "").length * 5.2 + 7);
        const boxH = 14.5;

        // Polarity markers for V/E sources: + near (x1,y1), - near (x2,y2)
        const ux = px2 - px1;
        const uy = py2 - py1;
        const len = Math.hypot(ux, uy) || 1;
        const nx = ux / len;
        const ny = uy / len;
        const vLabel = e.v ?? e.vRev;
        const vRev = !e.v && Boolean(e.vRev);
        const vTopPlus = e.y1 >= e.y2 ? !vRev : vRev;

        return (
          <g key={`e-${idx}`}>
            <line x1={px1} y1={py1} x2={px2} y2={py2} stroke="#111" strokeWidth={1.0} />
            <rect
              x={mx - boxW / 2}
              y={my - boxH / 2}
              width={boxW}
              height={boxH}
              rx={isSourceV || isSourceI ? 6 : 2}
              fill={isDep ? "#efefef" : isSwitch ? "#fafafa" : "#ffffff"}
              stroke="#111"
              strokeWidth={isDep ? 1.2 : 0.95}
              strokeDasharray={isSwitch ? "2.2 1.4" : undefined}
            />
            <text
              x={mx}
              y={my + 3.2}
              textAnchor="middle"
              fontSize={isSwitch ? 8.1 : 8.9}
              fontWeight={700}
              fill="#000"
              fontFamily="system-ui, -apple-system, sans-serif"
            >
              {sub(tag)}
            </text>
            {isSourceV && (
              <>
                <text
                  x={mx - nx * (horiz ? boxW / 2 + 5 : 6) + (horiz ? 0 : -7)}
                  y={my - ny * (horiz ? 0 : boxH / 2 + 4.5) + (horiz ? -7 : 3)}
                  textAnchor="middle"
                  fontSize={9}
                  fontWeight={800}
                  fill="#000"
                >
                  +
                </text>
                <text
                  x={mx + nx * (horiz ? boxW / 2 + 5 : 6) + (horiz ? 0 : -7)}
                  y={my + ny * (horiz ? 0 : boxH / 2 + 4.5) + (horiz ? -7 : 3)}
                  textAnchor="middle"
                  fontSize={9}
                  fontWeight={800}
                  fill="#000"
                >
                  −
                </text>
              </>
            )}
            {(e.i || e.iRev) && (
              <text
                x={horiz ? mx : mx + boxW / 2 + 2.5}
                y={horiz ? my - boxH / 2 - 3 : my + 3}
                textAnchor={horiz ? "middle" : "start"}
                fontSize={8.2}
                fontWeight={600}
                fontStyle="italic"
                fill="#111"
              >
                {sub(e.i ? `${e.i}${dirArrow(e.x1, e.y1, e.x2, e.y2)}` : `${e.iRev}${dirArrow(e.x2, e.y2, e.x1, e.y1)}`)}
              </text>
            )}
            {vLabel && (
              <>
                <text
                  x={horiz ? mx : mx - boxW / 2 - 2.5}
                  y={horiz ? my + boxH / 2 + 9 : my + 3}
                  textAnchor={horiz ? "middle" : "end"}
                  fontSize={8.2}
                  fontWeight={600}
                  fontStyle="italic"
                  fill="#111"
                >
                  {sub(vLabel)}
                </text>
                {!horiz && (
                  <>
                    <text
                      x={mx - boxW / 2 - 3.5}
                      y={my - boxH / 2 - 1.5}
                      textAnchor="end"
                      fontSize={8}
                      fontWeight={800}
                      fill="#111"
                    >
                      {vTopPlus ? "+" : "−"}
                    </text>
                    <text
                      x={mx - boxW / 2 - 3.5}
                      y={my + boxH / 2 + 7}
                      textAnchor="end"
                      fontSize={8}
                      fontWeight={800}
                      fill="#111"
                    >
                      {vTopPlus ? "−" : "+"}
                    </text>
                  </>
                )}
              </>
            )}
          </g>
        );
      })}

      {/* Node labels */}
      {parsed.labels.map((l, idx) => (
        <text
          key={`l-${idx}`}
          x={mapX(l.x) + (l.pos === "right" ? 5 : l.pos === "left" ? -5 : 0)}
          y={mapY(l.y) + (l.pos === "above" ? -4.5 : l.pos === "below" ? 10 : 3)}
          textAnchor={l.pos === "right" ? "start" : l.pos === "left" ? "end" : "middle"}
          fontSize={8.8}
          fontWeight={800}
          fill="#000"
        >
          {sub(l.text)}
        </text>
      ))}

      {/* Terminals */}
      {parsed.terminals.map((t, idx) => (
        <g key={`t-${idx}`}>
          <circle cx={mapX(t.x)} cy={mapY(t.y)} r={2.4} fill="#fff" stroke="#111" strokeWidth={1.1} />
          {t.text && (
            <text x={mapX(t.x) + 5.5} y={mapY(t.y) + 3} fontSize={8.8} fontWeight={800} fill="#000">
              {sub(t.text)}
            </text>
          )}
        </g>
      ))}

      {/* Grounds */}
      {parsed.grounds.map((g, idx) => {
        const gx = mapX(g.x);
        const gy = mapY(g.y);
        return (
          <g key={`g-${idx}`} stroke="#111" strokeWidth={0.9}>
            <line x1={gx} y1={gy} x2={gx} y2={gy + 4} />
            <line x1={gx - 4.5} y1={gy + 4} x2={gx + 4.5} y2={gy + 4} />
            <line x1={gx - 2.5} y1={gy + 6.5} x2={gx + 2.5} y2={gy + 6.5} />
          </g>
        );
      })}
    </svg>
  );
});
