import "katex/dist/katex.min.css";
import { BookOpen, Menu, Moon, PanelLeftClose, PanelLeftOpen, Search, Sun } from "lucide-react";
import { useEffect, useState, type MouseEvent } from "react";
import { createRoot } from "react-dom/client";
import type { Block } from "./api";
import { Blocks } from "./components/Blocks";
import { CircuitsPaperPage } from "./components/CircuitsPaperPage";
import { FormulaSheetButton, FormulaSheetPanel, formulaSheetFor } from "./components/FormulaSheet";
import { useStored, useTheme } from "./theme";
import "./styles.css";
import "./reader.css";

type Note = { id: string; course_id: string; title: string; folder: string; academic_week: number | null };
type Course = { id: string; code: string; title: string };
type Catalog = { courses: Course[]; notes: Note[] };

const courseUrl = (id: string) => `/courses/${id}`;
const noteUrl = (note: Note) => `${courseUrl(note.course_id)}/docs/${note.id}`;
const route = () => ({ path: location.pathname, heading: location.hash.slice(1) });

async function load<T>(path: string, signal: AbortSignal): Promise<T> {
  const response = await fetch(path, { signal });
  if (!response.ok) throw new Error("Could not load the notes. Try reloading this page.");
  return response.json();
}

function Reader() {
  const [location, setLocation] = useState(route);
  const [catalog, setCatalog] = useState<Catalog>();
  const [page, setPage] = useState<{ id: string; blocks: Block[] }>();
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [showNav, setShowNav] = useState(false);
  const [navHidden, setNavHidden] = useState(() => {
    try { return localStorage.getItem("reader-nav-hidden") === "1"; } catch { return false; }
  });

  function toggleNavHidden() {
    const next = !navHidden;
    setNavHidden(next);
    try { localStorage.setItem("reader-nav-hidden", next ? "1" : "0"); } catch { /* storage blocked */ }
  }
  const [sheetOpen, setSheetOpen] = useStored("ol-laplace-formula-sheet-open", false);
  const { dark, setPref } = useTheme();
  const course = catalog?.courses.find((item) => location.path.split("/")[2] === item.id);
  const note = catalog?.notes.find((item) => noteUrl(item) === location.path);
  const sheetKind = formulaSheetFor(note?.id);
  const hasFormulaSheet = sheetKind !== null;
  const matches = catalog?.notes.filter((item) => {
    const code = catalog.courses.find((entry) => entry.id === item.course_id)?.code ?? "";
    return `${item.title} ${item.folder} ${code}`.toLocaleLowerCase().includes(query.trim().toLocaleLowerCase());
  }) ?? [];

  useEffect(() => {
    const changed = () => setLocation(route());
    window.addEventListener("popstate", changed);
    window.addEventListener("hashchange", changed);
    return () => {
      window.removeEventListener("popstate", changed);
      window.removeEventListener("hashchange", changed);
    };
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    load<Catalog>("/note-data/catalog.json", controller.signal).then(setCatalog, (failure: Error) => {
      if (!controller.signal.aborted) setError(failure.message);
    });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    if (!note) return;
    const controller = new AbortController();
    setError("");
    load<Block[]>(`/note-data/${note.id}.json`, controller.signal).then(
      (blocks) => setPage({ id: note.id, blocks }),
      (failure: Error) => { if (!controller.signal.aborted) setError(failure.message); },
    );
    return () => controller.abort();
  }, [note]);

  useEffect(() => {
    if (!location.heading || page?.id !== note?.id) return;
    requestAnimationFrame(() => document.getElementById(`b-${location.heading}`)?.scrollIntoView());
  }, [location.heading, note, page]);

  function navigate(event: MouseEvent<HTMLAnchorElement>, url: string) {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    history.pushState(null, "", url);
    setLocation(route());
    setError("");
    setShowNav(false);
    window.scrollTo(0, 0);
  }

  return (
    <div className="reader">
      <header className="reader-top">
        <button className="icon-btn reader-menu" type="button" aria-label="Browse notes" aria-expanded={showNav} onClick={() => setShowNav(!showNav)}><Menu size={20} /></button>
        <button className="icon-btn reader-collapse" type="button" aria-label={navHidden ? "Show notes list" : "Hide notes list"} title={navHidden ? "Show notes list" : "Hide notes list"} aria-pressed={navHidden} onClick={toggleNavHidden}>{navHidden ? <PanelLeftOpen size={19} /> : <PanelLeftClose size={19} />}</button>
        <a className="reader-brand" href="/" onClick={(event) => navigate(event, "/")}><BookOpen size={20} /> Open Lecture <span>Notes</span></a>
        {hasFormulaSheet && <FormulaSheetButton open={sheetOpen} onToggle={() => setSheetOpen(!sheetOpen)} />}
        <button className="icon-btn" type="button" aria-label={dark ? "Use light theme" : "Use dark theme"} onClick={() => setPref(dark ? "light" : "dark")}>{dark ? <Sun size={19} /> : <Moon size={19} />}</button>
      </header>
      <div className={`reader-layout${navHidden ? " is-collapsed" : ""}`}>
        <nav className={`reader-nav${showNav ? " is-open" : ""}`} aria-label="Notes">
          <label className="reader-search">
            <Search size={17} />
            <input type="search" placeholder="Find a note" aria-label="Find a note" value={query} onChange={(event) => setQuery(event.target.value)} />
          </label>
          {catalog?.courses.map((item) => {
            const notes = matches.filter((entry) => entry.course_id === item.id);
            if (!notes.length) return null;
            return (
              <details className="reader-course" key={`${item.id}:${course?.id}:${Boolean(query)}`} open={Boolean(query) || item.id === course?.id || item.id === catalog.courses[0].id}>
                <summary><strong>{item.code}</strong><span>{item.title}</span></summary>
                {notes.map((entry) => (
                  <a key={entry.id} href={noteUrl(entry)} aria-current={note?.id === entry.id ? "page" : undefined} onClick={(event) => navigate(event, noteUrl(entry))}>{entry.title}</a>
                ))}
              </details>
            );
          })}
          {catalog && query.trim() && !matches.length && <p className="reader-muted">No notes match your search.</p>}
        </nav>
        {hasFormulaSheet && sheetOpen && <FormulaSheetPanel kind={sheetKind ?? "laplace"} onClose={() => setSheetOpen(false)} />}
        <main className="reader-main" id="main">
          {error ? <p role="alert">{error}</p> : !catalog ? <p role="status">Loading notes…</p> : note ? (
            <article className="reader-note">
              <a className="reader-back" href={courseUrl(note.course_id)} onClick={(event) => navigate(event, courseUrl(note.course_id))}>{course?.code}</a>
              <h1 className="doc-title">{note.title}</h1>
              {note.folder && <p className="reader-muted">{note.folder}</p>}
              {page?.id === note.id ? (
                <Blocks key={note.id} blocks={page.blocks} courseId={note.course_id} onCite={() => {}} flash={location.heading} />
              ) : <p role="status">Loading note…</p>}
            </article>
          ) : course ? (
            <section>
              <p className="reader-muted">{course.code}</p>
              <h1 className="doc-title">{course.title}</h1>
              <div className="reader-list">
                {matches.filter((entry) => entry.course_id === course.id).map((entry) => (
                  <a key={entry.id} href={noteUrl(entry)} onClick={(event) => navigate(event, noteUrl(entry))}>
                    <strong>{entry.title}</strong>{entry.folder && <span>{entry.folder}</span>}
                  </a>
                ))}
              </div>
            </section>
          ) : (
            <section>
              <h1 className="doc-title">Study notes</h1>
              <div className="reader-list">
                {catalog.courses.filter((item) => matches.some((entry) => entry.course_id === item.id)).map((item) => (
                  <a key={item.id} href={courseUrl(item.id)} onClick={(event) => navigate(event, courseUrl(item.id))}>
                    <strong>{item.code}</strong><span>{item.title}</span>
                    <small>{matches.filter((entry) => entry.course_id === item.id).length} notes</small>
                  </a>
                ))}
              </div>
            </section>
          )}
        </main>
      </div>
    </div>
  );
}

const isPaperSheet = new URLSearchParams(window.location.search).get("sheet") === "circuits";
createRoot(document.getElementById("root")!).render(isPaperSheet ? <CircuitsPaperPage /> : <Reader />);
