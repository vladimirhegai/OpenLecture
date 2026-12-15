"""Build the read-only notes deployment from the workspace's current notes."""

import hashlib
import json
import shutil
import sqlite3
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import UUID

from open_lecture import digital, schematic

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"
DEPLOY = ROOT / "dist" / "vercel-notes"
DATABASE = ROOT / ".openlecture" / "workspace.sqlite3"


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def export_notes(directory):
    directory.mkdir()
    with sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        db.execute("BEGIN")
        courses = [dict(row) for row in db.execute("SELECT id, code, title FROM courses ORDER BY code")]
        folders = {row["id"]: row for row in db.execute("SELECT id, title, parent_id FROM folders")}
        notes = []
        for row in db.execute(
            "SELECT id, course_id, title, folder_id, academic_week, payload FROM documents "
            "WHERE deleted = 0 ORDER BY academic_week IS NULL, academic_week, title COLLATE NOCASE"
        ):
            note = dict(row)
            note["id"] = str(UUID(note["id"]))
            blocks = json.loads(note.pop("payload"))["blocks"]
            folder_id = note.pop("folder_id")
            names = []
            while folder_id in folders:
                folder = folders[folder_id]
                names.append(folder["title"])
                folder_id = folder["parent_id"]
            note["folder"] = " / ".join(reversed(names))
            for block in blocks:
                block["citations"] = []
            write_json(directory / f"{note['id']}.json", [b for b in blocks if b["type"] != "artifact_reference"])
            notes.append(note)
    write_json(directory / "catalog.json", {"courses": courses, "notes": notes})
    return len(courses), len(notes)


def main():
    subprocess.run(
        ["node", "node_modules/vite/bin/vite.js", "build", "--config", "vite.notes.config.ts", "--mode", "notes"],
        cwd=FRONTEND,
        check=True,
    )
    assets = DEPLOY / "dist"
    course_count, note_count = export_notes(assets / "note-data")
    diagrams = assets / "note-diagrams"
    diagrams.mkdir()
    with TemporaryDirectory() as work:
        sources = Path(work) / "diagrams.json"
        subprocess.run(
            ["node", "scripts/collect-note-diagrams.mjs", str(assets / "note-data"), str(sources)],
            cwd=FRONTEND,
            check=True,
        )
        drawings = json.loads(sources.read_text(encoding="utf-8"))
    for kind, render in (("schematic", schematic.render_svg), ("digital", digital.render_svg)):
        for source in drawings[kind]:
            key = hashlib.sha256(source.encode()).hexdigest()
            (diagrams / f"{kind}-{key}.svg").write_text(render(source), encoding="utf-8")
    for config in (FRONTEND / "reader" / "deploy").iterdir():
        shutil.copyfile(config, DEPLOY / config.name)
    print(f"Built {note_count} notes across {course_count} courses with {sum(map(len, drawings.values()))} diagrams.")
    # Print-ready formula sheet PDFs (the sheet's "Save PDF" button links to them).
    try:
        import build_sheet_pdf

        build_sheet_pdf.main()
    except (Exception, SystemExit) as error:  # the notes still deploy; the PDF link will be missing
        print(f"WARNING: formula sheet PDF not built ({error}). The sheet's Save PDF button will 404.")


if __name__ == "__main__":
    main()
