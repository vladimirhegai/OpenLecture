"""Put the Dec 11-15 exam plan at the top of the ELEC 221 course map, and re-date the ELEC 231 plan table.

Re-runnable: it first removes the blocks it added before (they start with the 'Final exam plan' heading).
Run from the repo root: .venv/Scripts/python.exe scripts/notes221/final/plan.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "notes231" / "final"))
from lib import api, h, p, tbl, note, ul  # noqa: E402

C221 = "4f61c7c9-90ce-4e64-8e1b-b7fb2f198e0b"
MAP221 = "fda9420d-2ee7-48ac-9d1d-f85c29d7db7a"
C231 = "206af2a6-c1f1-4700-ac44-5eba708c676b"
MAP231 = "fe339d5c-7f39-43ba-9800-4e6b684596c9"
MARK = "Final exam plan"


def put_on_top(course, doc_id, blocks):
    path = f"courses/{course}/documents/{doc_id}"
    d = api(path)
    old, ops = d["blocks"], []
    if old and old[0]["type"] == "heading" and old[0]["text"].startswith(MARK):
        # our section runs until the next heading
        k = 1
        while k < len(old) and old[k]["type"] != "heading":
            k += 1
        ops += [{"op": "remove", "block_id": b["id"]} for b in old[:k]]
    after = None
    for b in blocks:
        ops.append({"op": "insert", "block": b, "after_id": after})
        after = b["id"]
    api(path, {"expected_revision": d["revision"], "actor": "agent", "operations": ops}, "PATCH")
    print("updated", d["title"])


circuits = [
    h(MARK + " · Circuits final Tue Dec 15, 7 pm"),
    p("**What's on it:** the whole course (textbook ch. 1–4 and 6–10). Your three **Final** notes cover everything after "
      "Midterm 2. Also on the exam but not in them: **inductor/capacitor basics** and **parallel RLC** (Midterm 2 notes 1 "
      "and 3), and all the **DC** material from Midterm 1. **Skip:** op-amps (ch. 5 isn't on the syllabus), transformers and "
      "phasor diagrams (never taught)."),
    note("**Formula sheet:** every ELEC 221 note now has a **Formula sheet** button (two sides, like your real sheet). "
         "Practise with it open, then copy the parts you actually used onto your own sheet Monday night.", "tip"),
    tbl(["When", "Do", "Time"], [
        ["Fri Dec 11", "Math + Digital day. Circuits: **one or two burnout slots** (list below) when you're fried", "≤ 45 min"],
        ["Sat Dec 12", "Digital exam 2–5, then math. Circuits: **one burnout slot** max", "≤ 25 min"],
        ["Sun Dec 13, after 5 pm", "**Final · 1** teaching part (RL/RC snapshots, series RLC) + skim **Midterm 2 · 3** (parallel RLC: same steps, different α)", "3 h"],
        ["Mon Dec 14, morning", "**Final · 1** Final practice, then **Midterm 2 Practice Questions** (RL/RC/RLC). Redo every one you get wrong", "3.5 h"],
        ["Mon, afternoon", "**Final · 2** Phasors and AC analysis (with the sheet's Side 2 open)", "2.5 h"],
        ["Mon, evening", "**Final · 3** AC Power. It's formula-driven: P, Q, S, pf, correction", "2.5 h"],
        ["Mon, night", "Write your own two-sided sheet from the widget", "45 min"],
        ["Tue Dec 15, morning", "**ELEC 221 Final Study Guide** → *Mixed practice before the final* (all chapters)", "2 h"],
        ["Tue, early afternoon", "**Midterm Questions** (MT1) quick redo + **Midterm 2 Practice Questions 2 (textbook)** leftovers", "2 h"],
        ["Tue, until 5 pm", "Only your wrong answers + final pass over your sheet. Stop at 5", "1.5 h"],
    ]),
    p("**Burnout slots (Fri/Sat).** Small, no new material. Pick any one when you're done with math or digital for a bit:"),
    ul([
        "**B1 · Nodal + mesh** (25 min): Week 3 note, redo 2 of its practice problems.",
        "**B2 · Thévenin / Norton** (25 min): Week 4 note, then the Thévenin part of Week 5 (dependent sources: test source).",
        "**B3 · Max power + superposition** (20 min): Week 5 note, one problem each.",
        "**B4 · L and C basics** (20 min): Midterm 2 · 1. $v=L\\,di/dt$, $i=C\\,dv/dt$, energy, series/parallel, DC = short/open.",
        "**B5 · Read the formula sheet** (15 min): open it on any ELEC 221 note, read Side 1 then Side 2 once.",
    ]),
]

math_plan = [
    h(MARK + " (Math Methods exam Sun Dec 13, 2–5 pm)"),
    tbl(["Day", "Note", "Focus"], [
        ["Fri Dec 11", "Final 1 · Laplace + Linear Speedrun", "everything fast; later parts in depth"],
        ["Fri Dec 11", "Final 2 · Euler, Runge–Kutta + Light Review", "Week 12 + 7 review questions"],
        ["Sat Dec 12 (after Digital)", "Final 3 · Tutorial + Practice-Sheet Problems", "★ problems first, rest if time"],
        ["Sun Dec 13 morning", "Final 4 · Exam-Day Drill", "mixed drill + last-hour sheet; stop by 12:30"],
    ]),
]

if __name__ == "__main__":
    put_on_top(C221, MAP221, circuits)
    put_on_top(C231, MAP231, math_plan)
