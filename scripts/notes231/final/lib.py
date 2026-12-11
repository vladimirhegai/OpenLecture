"""Helpers for the ELEC 231 final-exam notes (Dec 2026, Math Methods days 1-4).

Each buildNN.py builds a full block list in the style of notes 01-03
(numbered short sections, rule tables, **Qn** prompts with collapsed answers)
and replaces the whole document in the running app.
Run from the repo root: .venv/Scripts/python.exe scripts/notes231/final/day1.py [--dry]
"""
import json
import sys
import urllib.error
import urllib.request
from uuid import uuid4

C = "206af2a6-c1f1-4700-ac44-5eba708c676b"
BASE = "http://127.0.0.1:8000/api/v1/"
DRY = "--dry" in sys.argv


def api(path, data=None, method=None):
    req = urllib.request.Request(
        BASE + path,
        data=None if data is None else json.dumps(data).encode(),
        headers={"Content-Type": "application/json"},
        method=method or ("POST" if data is not None else "GET"),
    )
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method or 'GET'} {path}: {e.code} {e.read().decode()[:3000]}")


def _b(t, **f):
    return {"type": t, "id": str(uuid4()), "citations": [], **f}


def h(text, level=1):
    return _b("heading", text=text, level=level)


def p(text):
    return _b("paragraph", text=text)


def eq(latex):
    return _b("equation", latex=latex, display=True)


def ul(items):
    return _b("list", items=items, ordered=False)


def ol(items):
    return _b("list", items=items, ordered=True)


def tbl(cols, rows):
    return _b("table", columns=cols, rows=[[str(c) for c in r] for r in rows])


def note(text, tone="info"):
    return _b("callout", text=text, tone=tone)


def ans(text, title="Answer"):
    return _b("solution", title=title, text=text, collapsed=True)


def fig(obj, caption=""):
    src = json.dumps(obj, separators=(",", ":"))
    return "```digital\n" + src + "\n```" + (f"\n\n*{caption}*" if caption else "")


def figp(obj, caption=""):
    return p(fig(obj, caption))


def q(n, prompt, answer, tag="", title="Answer"):
    """A numbered question paragraph followed by its collapsed answer."""
    label = f"**Q{n}{' (' + tag + ')' if tag else ''}.** "
    return [p(label + prompt), ans(answer, title)]


def check_figures(blocks):
    import re
    for b in blocks:
        for field in ("text",):
            for m in re.finditer(r"```digital\n(.*?)\n```", b.get(field, "") or "", re.S):
                r = api("digital/check", {"source": m.group(1)})
                ok = r.get("ok", r.get("valid", True))
                if not ok:
                    raise SystemExit(f"figure invalid: {r}\n{m.group(1)[:300]}")


def replace_doc(doc_id, title, blocks):
    path = f"courses/{C}/documents/{doc_id}"
    d = api(path)
    ops = [{"op": "remove", "block_id": b["id"]} for b in d["blocks"]]
    after = None
    for b in blocks:
        ops.append({"op": "insert", "block": b, "after_id": after})
        after = b["id"]
    if DRY:
        sys.path.insert(0, "src")
        from open_lecture.schemas import DocumentEdit
        for k in range(0, len(ops), 100):
            DocumentEdit(expected_revision=d["revision"], title=title, operations=ops[k:k + 100], actor="agent")
        check_figures(blocks)
        print(title, "dry ok:", len(blocks), "blocks")
        return
    check_figures(blocks)
    rev = d["revision"]
    for k in range(0, len(ops), 100):
        body = {"expected_revision": rev, "operations": ops[k:k + 100], "actor": "agent"}
        if k == 0:
            body["title"] = title
        r = api(path, body, "PATCH")
        rev = r.get("revision") or r.get("document", {}).get("revision") or api(path)["revision"]
    print(title, "->", len(blocks), "blocks, rev", rev)


IDS = __import__("pathlib").Path(__file__).with_name("doc_ids.json")


def publish(key, title, blocks):
    """Create the document on first run (id kept in doc_ids.json), then replace it on later runs."""
    ids = json.loads(IDS.read_text()) if IDS.exists() else {}
    if key not in ids:
        if DRY:
            sys.path.insert(0, "src")
            from open_lecture.schemas import DocumentCreate
            DocumentCreate(title=title, blocks=blocks, actor="agent")
            check_figures(blocks)
            print(title, "dry ok (new):", len(blocks), "blocks")
            return
        r = api(f"courses/{C}/documents", {"title": title, "document_type": "study_notes", "blocks": [], "actor": "agent"})
        doc = r.get("document", r)
        ids[key] = doc.get("document_id") or doc.get("id")
        IDS.write_text(json.dumps(ids, indent=2))
        print("created", key, ids[key])
    replace_doc(ids[key], title, blocks)


def sheet(lines):
    """Callout naming the formula-sheet boxes a section uses."""
    return note("**Formula sheet:** " + lines, "reminder")
