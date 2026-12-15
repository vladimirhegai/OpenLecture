import { ExternalLink, Printer } from "lucide-react";
import { memo, useState } from "react";
import ReactMarkdown, { type Components } from "react-markdown";
import rehypeKatex from "rehype-katex";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import { CompactCircuit } from "./CompactCircuit";
import { normalizeMath, Tex } from "./Markdown";
import {
  SHEET_SIDE1,
  SHEET_SIDE2,
  type SheetExItem,
  type SheetItem,
  type SheetSection,
} from "./circuitsSheetData";

type SideId = "side1" | "side2";

const sheetMdComponents: Components = {
  pre: ({ children, node }) => {
    const code = node?.children[0];
    const classes = code && "properties" in code ? code.properties?.className : undefined;
    const isSch = Array.isArray(classes) && classes.map(String).includes("language-schematic");
    if (isSch && code && "children" in code) {
      const text = code.children.map((c) => ("value" in c ? c.value : "")).join("");
      return <CompactCircuit source={text} />;
    }
    return <pre>{children}</pre>;
  },
  table: ({ children }) => (
    <div className="paper-table-wrap">
      <table>{children}</table>
    </div>
  ),
};

export const SheetMarkdown = memo(function SheetMarkdown({ text }: { text: string }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm, [remarkMath, { singleDollarTextMath: true }]]}
      rehypePlugins={[[rehypeKatex, { throwOnError: false, strict: "ignore" }]]}
      components={sheetMdComponents}
    >
      {normalizeMath(text)}
    </ReactMarkdown>
  );
});

export function filterSections(sections: SheetSection[], coreOnly: boolean): SheetSection[] {
  if (!coreOnly) return sections;
  return sections
    .filter((s) => s.core)
    .map((s) => ({ ...s, items: s.items.filter((it) => it.core) }))
    .filter((s) => s.items.length > 0);
}

function SheetItemView({ item }: { item: Exclude<SheetItem, SheetExItem> }) {
  if (item.kind === "md") {
    return (
      <div className="paper-md">
        <SheetMarkdown text={item.md} />
      </div>
    );
  }
  return (
    <div className="paper-row">
      <div className="paper-k">
        <SheetMarkdown text={item.k} />
      </div>
      <div className="paper-v">
        <span className="paper-formulas">
          {item.f.map((latex) => (
            <Tex key={latex} latex={latex} display={false} />
          ))}
        </span>
        {item.n && (
          <span className="paper-note">
            <SheetMarkdown text={item.n} />
          </span>
        )}
      </div>
    </div>
  );
}

/**
 * Each section renders as its recipe card (title + rules) followed by one card per worked example,
 * so a long section can flow across columns between cards instead of being forced into one column.
 */
export function SectionsContent({
  sections,
  wrapCard,
  columns,
}: {
  sections: SheetSection[];
  wrapCard?: (id: string, node: React.ReactNode) => React.ReactNode;
  /** Fixed layout: card ids per column ("s7" = recipe card, "7a" = example). Unlisted cards go in the last column. */
  columns?: string[][];
}) {
  const keyed: [string, React.ReactNode][] = [];
  const allCards = sections.flatMap((sec) => {
        const rules = sec.items.filter((it): it is Exclude<SheetItem, SheetExItem> => it.kind !== "ex");
        const examples = sec.items.filter((it): it is SheetExItem => it.kind === "ex");
        const recipe = (
          <section key={sec.id} id={`cs-${sec.id}`} className="paper-section">
            <h3>{sec.title}</h3>
            <div className="paper-items">
              {rules.map((item, idx) => (
                <SheetItemView key={idx} item={item} />
              ))}
            </div>
          </section>
        );
        const cards = [wrapCard ? wrapCard(`s-${sec.id}`, recipe) : recipe];
        keyed.push([sec.id, cards[0]]);
        for (const ex of examples) {
          const card = (
            <article key={ex.tag} id={`cs-ex-${ex.tag}`} className="paper-ex">
              <header className="paper-ex-head">
                <span className="paper-ex-id">Ex {ex.tag}</span>
                <strong className="paper-ex-title">{ex.title}</strong>
              </header>
              <div className="paper-ex-body">
                <SheetMarkdown text={ex.md} />
              </div>
            </article>
          );
          const node = wrapCard ? wrapCard(`ex-${ex.tag}`, card) : card;
          cards.push(node);
          keyed.push([ex.tag, node]);
        }
        return cards;
      });
  if (!columns) return <>{allCards}</>;
  const byId = new Map(keyed);
  const placed = new Set(columns.flat());
  const leftover = keyed.filter(([id]) => !placed.has(id)).map(([, n]) => n);
  return (
    <>
      {columns.map((ids, i) => (
        <div key={i} className="paper-col">
          {ids.map((id) => byId.get(id)).filter(Boolean)}
          {i === columns.length - 1 && leftover}
        </div>
      ))}
    </>
  );
}

export const CircuitsSheet = memo(function CircuitsSheet() {
  const [sideId, setSideId] = useState<SideId>("side1");
  const [coreOnly, setCoreOnly] = useState(true);

  const visible = filterSections(sideId === "side1" ? SHEET_SIDE1 : SHEET_SIDE2, coreOnly);

  function jumpTo(domId: string) {
    document.getElementById(domId)?.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  function openPaperTab() {
    window.open("/?sheet=circuits", "_blank", "noopener");
  }

  return (
    <div className="circuits-sheet paper-theme">
      <div className="circuits-sheet-bar">
        <div className="circuits-sheet-tabs" role="tablist" aria-label="Formula sheet side">
          <button
            type="button"
            role="tab"
            aria-selected={sideId === "side1"}
            className="circuits-sheet-tab"
            onClick={() => setSideId("side1")}
          >
            Side 1 · DC → RLC
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={sideId === "side2"}
            className="circuits-sheet-tab"
            onClick={() => setSideId("side2")}
          >
            Side 2 · AC
          </button>
        </div>
        <div className="circuits-sheet-tools">
          <button
            type="button"
            className={`circuits-sheet-pill${coreOnly ? " is-active" : ""}`}
            aria-pressed={coreOnly}
            onClick={() => setCoreOnly((v) => !v)}
            title="Toggle ★ core (printed) vs all rows"
          >
            {coreOnly ? "Core ★" : "All"}
          </button>
          <button
            type="button"
            className="circuits-sheet-pill"
            onClick={openPaperTab}
            title="Open full Letter paper sheet in a new tab (zoom, drag, print)"
          >
            <ExternalLink size={12} aria-hidden="true" /> Paper tab
          </button>
          <button
            type="button"
            className="circuits-sheet-pill"
            onClick={openPaperTab}
            title="Open paper view to print 2 Letter pages"
          >
            <Printer size={12} aria-hidden="true" />
          </button>
        </div>
      </div>

      <nav className="circuits-sheet-jump" aria-label="Sections">
        {visible.map((sec) => (
          <button key={sec.id} type="button" onClick={() => jumpTo(`cs-${sec.id}`)}>
            {sec.title.split(" ")[0]}
          </button>
        ))}
      </nav>

      <div className="circuits-sheet-body" role="tabpanel" tabIndex={0}>
        <SectionsContent sections={visible} />
      </div>
    </div>
  );
});
