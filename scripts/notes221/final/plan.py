"""Exam-week plan, Thu Dec 10 night to Tue Dec 15, written everywhere the user looks:

- the app's Study plan page (one Markdown note shown in every course): days from Thu Dec 10 on are replaced
- the top of the ELEC 221 and ELEC 231 course maps (blocks starting with the 'Final exam plan' heading)
- the plan table in the ELEC 271 course map

Re-runnable. Run from the repo root: .venv/Scripts/python.exe scripts/notes221/final/plan.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "notes231" / "final"))
from lib import api, h, p, tbl, note  # noqa: E402

C221 = "4f61c7c9-90ce-4e64-8e1b-b7fb2f198e0b"
MAP221 = "fda9420d-2ee7-48ac-9d1d-f85c29d7db7a"
C231 = "206af2a6-c1f1-4700-ac44-5eba708c676b"
MAP231 = "fe339d5c-7f39-43ba-9800-4e6b684596c9"
C271 = "d0b18428-9c03-4bbf-87af-7a1169d667ab"
MAP271 = "7145f989-9157-4148-b309-71029d0b5768"
MARK = "Final exam plan"

D = {k: (C271, v) for k, v in {
    "04": "eb495e0b-1700-4b5f-8c8c-0bc5ed5654f2", "05": "94194019-710f-4708-a832-334dfe2a94ce",
    "06": "24cd951d-3484-4122-931d-a6e1bf806334", "07": "d89deb82-07b2-4f37-8601-a1ef1dca50e3",
    "PP": "1bef1529-04bb-4189-8068-64613b3390eb"}.items()}
M = {k: (C231, v) for k, v in {
    "F1": "a9a21190-4695-425a-8795-f06f4b4abda3", "F2": "b4142ffa-7c87-411b-9ee6-c177cee2f986",
    "F3": "2e8653e4-3d9e-4517-8551-b43916e58311", "F4": "9bf29baf-3b13-47ba-8c36-13dca5f91c15",
    "FP": "e0c26c03-972f-4006-a6ae-eec1c0166d0f"}.items()}
E = {k: (C221, v) for k, v in {
    "F1": "2279f3d6-eebb-4547-92b9-0d50c816ad5d", "F2": "9cd472ac-3b7f-48c8-88ea-8fe060e2beb0",
    "F3": "c1d30126-bab4-421d-aeee-a32a3a5c65f7", "SG": "fe21b4d2-da53-4e4c-a807-ae6c2b92bf28",
    "LC": "2ae55a00-a7d9-489d-943b-ab58ed5bf516", "PRLC": "27718ba2-258e-416a-b553-041c97f0ead7",
    "PQ": "1cea65d8-43fa-4ff4-8cf6-4bbc2fe73bb4", "PQ2": "3b092fdc-7ccd-4154-a1ba-66f4a3c89972",
    "W3": "290341c7-0912-433a-9885-eee77e12fb27", "W4": "97feb831-f3e8-453c-98bd-daeae3555e36",
    "W5": "2db93ea8-c0ea-4767-9c5c-9a59fb04907b", "MT1": "4463001f-6e90-4e75-9c5e-d1e0ef74faa5"}.items()}


def L(ref, text):
    course, doc = ref
    return f"[{text}](/courses/{course}/docs/{doc})"


# ---------- the one plan (Study plan page) ----------
PLAN = f"""### Thu Dec 10 · Tonight

- Finish **Digital** {L(D['04'], '04 · Implementation Technology')} (section 3). Then sleep. Nothing else tonight.

### Fri Dec 11 · No exam · Digital first, then Math

Each block finishes something, so the day never ends half-done.

**Morning · Digital (about 3.5 h)**

- {L(D['05'], '05 · K-maps and minimum-cost logic')} (about 2 h). The biggest exam question (POS with don't-cares): do every ★.
- {L(D['06'], '06 · Numbers and adders')} (about 1.5 h). Conversions plus the adder–subtractor C and V question.

**Afternoon · Digital (about 1.5 h)**

- {L(D['07'], '07 · Muxes, Shannon, decoders')}. Shannon expansion is worth 12 marks, so take it slow.

**Evening · Math (about 3 h)**

- {L(M['F1'], 'Math Final 1 · Laplace + Linear Speedrun')}. You know the basics: go fast early, slow down on the later parts.

**Burnout slot (optional, 20 min):** one circuits mini-review from the list at the bottom.

### Sat Dec 12 · Digital exam 2–5 pm

**Morning (until 12:30)**

- {L(D['PP'], 'Final Practice Problems (exam-style)')}: keep going round by round from where you stopped (each round is 30–40 min and mixes all six topics). All 36 are the prof's own problems.
- If time is left: the "last year's paper" list at the bottom of that note (Q14, Q3, Q12, Q29, Q1, Q4 + Q10), formula sheet only.
- Stop at 12:30, eat, go.
- Friday night, if you finish Math early: Rounds 1–2 of the practice note (about 35 min each).

**After the exam · Math (about 4 h)**

- {L(M['FP'], 'Math Final Practice')}, Parts 1–4 (about 3 h 20): Laplace, Linear, ODEs without Laplace, Euler. Short explanation, then the prof's problems with step-by-step solutions. Runge–Kutta isn't on the exam.
- Then Drill Round 1 if you still have energy. Final 1–4 are backup only (more problems of one kind), not required.

### Sun Dec 13 · Math exam 2–5 pm

**Morning (until 12:30)**

- {L(M['FP'], 'Math Final Practice')}: Drill Rounds 2–5 (about 35 min each), then its "Before the exam" list. Stop at 12:30.

**After the exam · Circuits warm-up (about 2.5 h, keep it easy)**

- DC review with the formula sheet's Side 1 open (about 1 h): one problem each from {L(E['W3'], 'nodal/mesh')}, {L(E['W4'], 'Thévenin')} and {L(E['W5'], 'max power/superposition')}. You know this; just get the steps back.
- {L(E['LC'], 'Midterm 2 · 1. Inductors and capacitors')} (about 45 min): v–i, energy, series/parallel, DC = short/open.
- Read the formula sheet once, both sides (15 min). Then sleep early.

### Mon Dec 14 · Circuits core day (the hard parts)

**Morning · transients, your weak spot (about 3.5 h)**

- {L(E['F1'], 'Final · 1. RL/RC Review and Series RLC')}: the six snapshot steps, then its Final practice.
- {L(E['PRLC'], 'Midterm 2 · 3. Parallel RLC')} (about 45 min): the same steps with α = 1/(2RC).

**Afternoon · phasors (about 2.5 h)**

- {L(E['F2'], 'Final · 2. Phasors and AC Circuit Analysis')} with Side 2 of the sheet open.

**Evening · AC power (about 2.5 h)**

- {L(E['F3'], 'Final · 3. AC Power')}. New to you, but it's formula plugging: P, Q, S, pf, then pf correction.

Stop by 11. Tuesday is for practice, not new material.

### Tue Dec 15 · Circuits exam 7–10 pm · Practice day

**Morning · transient drill (about 3 h)**

- {L(E['PQ'], 'Midterm 2 Practice Questions')} (RL/RC/RLC). Redo every one you get wrong right away.
- Then whatever is left in {L(E['PQ2'], 'Midterm 2 Practice Questions 2 (textbook)')}.

**Early afternoon · mixed practice (about 2 h)**

- {L(E['SG'], 'ELEC 221 Final Study Guide')} → *Mixed practice before the final*. All chapters, like the exam.
- If you have time, a quick redo of {L(E['MT1'], 'the Midterm 1 questions')}.

**Mid-afternoon · your own formula sheet (about 1 h)**

- Copy from the widget only what you actually used today onto your two-sided sheet.

**Until 5 pm**

- Only your wrong answers. Then stop, eat, rest, and leave for 7.

---

**Circuits burnout slots** (Fri or Sat, 20 min each, at most one a day, only when you're fried):

- **B1** · {L(E['W3'], 'Nodal + mesh')}: redo two practice problems.
- **B2** · {L(E['W4'], 'Thévenin/Norton')}: one problem, plus the dependent-source case in {L(E['W5'], 'Week 5')}.
- **B3** · Read the circuits formula sheet (button on any ELEC 221 note).

**If you fall behind:** drop the "if you have energy" extras first, never the next day's core."""


def update_study_plan():
    cur = api("study-plan")["text"]
    i = cur.find("### Thu Dec 10")
    head = cur[:i] if i >= 0 else cur.rstrip() + "\n\n"
    head = head.replace("**Exams** · Digital Systems Dec 12 · Math Methods Dec 13 · Electric Circuits Dec 15",
                        "**Exams** · Digital Systems Sat Dec 12, 2–5 · Math Methods Sun Dec 13, 2–5 · "
                        "Electric Circuits Tue Dec 15, 7–10")
    api("study-plan", {"text": head + PLAN + "\n"}, "PUT")
    print("updated Study plan")


# ---------- course maps ----------
def put_on_top(course, doc_id, blocks):
    path = f"courses/{course}/documents/{doc_id}"
    d = api(path)
    old, ops = d["blocks"], []
    if old and old[0]["type"] == "heading" and old[0]["text"].startswith(MARK):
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


SEE = "The full day-by-day plan for all three exams is on the **Study plan** page (left sidebar)."

circuits = [
    h(MARK + " · Circuits final Tue Dec 15, 7–10 pm"),
    p("**What's on it:** the whole course (textbook ch. 1–4 and 6–10). The three **Final** notes cover everything after "
      "Midterm 2. Also on the exam: **L/C basics** and **parallel RLC** (Midterm 2 notes 1 and 3) and the **DC** material. "
      "**Skip:** op-amps, transformers, phasor diagrams."),
    note("**Formula sheet:** every ELEC 221 note has a **Formula sheet** button (two sides, like your real sheet). "
         "Practise with it open, then copy what you used onto your own sheet Tuesday afternoon. " + SEE, "tip"),
    tbl(["When", "Do", "Time"], [
        ["Fri / Sat", "Optional 20-min burnout slots only (nodal/mesh, Thévenin, read the sheet)", "≤ 20 min/day"],
        ["Sun after 5 pm", "Warm-up: DC review (Week 3–5, one problem each) + **Midterm 2 · 1** L and C basics", "2.5 h"],
        ["Mon morning", "**Final · 1** RL/RC + series RLC, then **Midterm 2 · 3** parallel RLC", "3.5 h"],
        ["Mon afternoon", "**Final · 2** Phasors and AC analysis", "2.5 h"],
        ["Mon evening", "**Final · 3** AC Power", "2.5 h"],
        ["Tue morning", "**Midterm 2 Practice Questions**, then **Practice Questions 2 (textbook)**", "3 h"],
        ["Tue early afternoon", "**Final Study Guide** → Mixed practice; MT1 questions if time", "2 h"],
        ["Tue mid-afternoon", "Write your own two-sided formula sheet", "1 h"],
        ["Tue until 5 pm", "Wrong answers only. Stop at 5, exam at 7", "1 h"],
    ]),
]

math_plan = [
    h(MARK + " (Math Methods exam Sun Dec 13, 2–5 pm)"),
    tbl(["When", "Note", "Focus"], [
        ["Fri Dec 11 evening", "Final 1 · Laplace + Linear Speedrun", "fast early, slow on the later parts"],
        ["Sat Dec 12 after Digital", "**Final Practice**, Parts 1–4", "learn each topic by doing; Round 1 if energy"],
        ["Sun Dec 13 morning", "**Final Practice**, Drill Rounds 2–5 + Before the exam", "mixed rounds; stop by 12:30"],
        ["Only if wanted", "Final 1–4", "extra problems of one kind (Runge–Kutta is not on the exam)"],
    ]),
    p(SEE),
]


def update_digital_map():
    path = f"courses/{C271}/documents/{MAP271}"
    d = api(path)
    t = next(b for b in d["blocks"] if b["type"] == "table" and b.get("columns") == ["When", "Study", "Time"])
    base = f"http://127.0.0.1:8000/courses/{C271}/docs/"
    new = dict(t, rows=[
        ["**Thu Dec 10 (tonight)**", f"[04 · Implementation Technology (rest of Section 3)]({base}{D['04'][1]})", "≈1.5 h"],
        ["**Fri Dec 11 morning**", f"[05 · K-maps and minimum-cost logic (Section 4)]({base}{D['05'][1]})", "≈2 h"],
        ["**Fri Dec 11 morning**", f"[06 · Numbers and adders (Section 5)]({base}{D['06'][1]})", "≈1.5 h"],
        ["**Fri Dec 11 afternoon**", f"[07 · Muxes, Shannon, decoders (Section 6)]({base}{D['07'][1]})", "≈1.5 h"],
        ["**Sat Dec 12 morning**", f"[Final Practice Problems]({base}{D['PP'][1]}): round by round (6 mixed rounds of the "
         "prof's own problems, 30–40 min each), then last year's paper list at its bottom. Stop 12:30", "≈3 h"],
    ])
    api(path, {"expected_revision": d["revision"], "actor": "agent",
               "operations": [{"op": "replace", "block_id": t["id"], "block": new}]}, "PATCH")
    print("updated", d["title"])


if __name__ == "__main__":
    update_study_plan()
    put_on_top(C221, MAP221, circuits)
    put_on_top(C231, MAP231, math_plan)
    update_digital_map()
