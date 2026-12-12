# Prompt: ELEC 231 Final Practice Problems note

Paste everything below the line into a new Claude Code session in `C:\dev\Coding\OpenLecture`.

---

Build me an **ELEC 231 Math Methods "Final Practice Problems (exam-style)"** note in Open Lecture. It's for my final on
**Sun Dec 13, 2–5 pm**. I'll do it Sat evening after my Digital exam and Sun morning, so it has to fit in about 5–6 hours.

## Copy what worked for ELEC 271

Build it the same way as the ELEC 271 practice note:
- **Builder:** `scripts/notes271/final/build_practice.py`, with figure helpers in `figs.py`.
- **Memory:** practice-interleaved-one-method.

Write a builder at `scripts/notes231/final/practice.py`. Publish it with `lib.py`'s `publish()` and add its id to
`doc_ids.json`.

**Writing style:** use the `student-explanations` skill (one student explaining to another). Every solution goes
**Approach** (which method, and why it fits) → **Working** → **Final answer** (quote block) → optional **Sanity check** or
**Takeaway**. Keep solutions short, but never skip a step I'd get stuck on. I'm still learning this, so teach the procedure,
not just the answer.

## Where the questions come from

**Copy questions word for word** from the course:
- the lectures (W01–W12)
- the pre-tutorials (T01–T10, plus the T06 tutorial problem)
- the weekly practice sheets (W07–W12)
- the Laplace reference
- the Nilsson textbook

Use each source's page notes, check the original page for every figure, and cite where each question comes from. The prof
reuses his lecture and tutorial problems, so those come first (mark them ★).

**You may write new questions** that sound like the tutorials. Mark them *tutorial-style* so I know they're new. Keep them at
tutorial level, never harder.

## What to cover (most practice goes to my weak spots)

| Area | Weight | What I need |
|---|---|---|
| **Circuits** | heaviest | s-domain circuits, switched RL/RC/RLC solved with Laplace, initial-condition sources, transfer functions |
| **Laplace, later parts** | heavy | E · Steps and delays, F · Impulses, G · ODEs with switches and kicks, H · Four more rules and a circuit, I · Convolution |
| **Linear systems, later parts** | heavy | E · Complex, repeated and zero eigenvalues, F · Variation of parameters, G · the Weeks 9–11 course problems |
| **ODEs you can't do with Laplace or linear methods** | medium | the earlier-course methods for nonlinear or variable-coefficient ODEs. Check which types the lectures and tutorials actually taught, and pick the exam-likely ones |
| **Euler's method (Week 12)** | medium | I've **never studied it**, so teach it from zero first (see below) |
| Foundations (early Laplace and linear) | light | I'm good at these. At most one warm-up each, in the first round |

**Runge–Kutta is NOT on the exam.** Leave it out completely.

**Euler from zero:** right before the first Euler question, add a short, plain explanation:
- what the method does (follow the slope for one small step, then repeat),
- the one formula,
- the table layout the prof uses,
- one tiny worked example.

After that, give Euler questions in at least three rounds, from a single step up to a second-order ODE split into two
first-order ones.

## Shape of the note

- **Intro:** a short "how to use this" paragraph and a round table.
- **Methods table:** one simple method per topic, each a few words in the table, explained below it. Every solution reuses
  its topic's method. Examples:
  - Laplace: transform → solve for $Y$ → partial fractions → shift back.
  - Circuit: redraw it in the s-domain with initial-condition sources, then do nodal or mesh.
  - Eigenvalues: $\det(A-\lambda I)=0$, then sort the case (real, complex or repeated).
  - Variation of parameters: the Wronskian formula.
  - Euler: the step table.
- **Rounds:** 5–6 interleaved rounds of about 6 questions. Each round has one question from each area, never two of the same
  kind in a row, and gets a little harder each time. Each round takes about 30–40 minutes. Round 1 is the easiest version of
  each area.
- **Last section:** a "Before the exam" list. Add a replay of a past exam if one exists among the sources.
- **Diagrams:**
  - Draw every circuit, plus its s-domain version, as a checked ```schematic.
  - Draw a phase portrait or sketch wherever the question asks for one.
  - Give every Euler question a filled table.
  - No decorative figures.
- **Formula sheet:** the exam's formula sheet is the Laplace table. Add the new note's id to `FORMULA_SHEET_NOTES` in
  `frontend/src/components/FormulaSheet.tsx`, then run `npm run build` in `frontend`.

## Check everything

- Re-derive every answer with the math tools or sympy, and check every circuit with `circuit_simulate` where it applies. Put
  these checks in the builder as assertions, like `check()` in the ELEC 271 builder.
- Open the note in the app (http://127.0.0.1:8000) and screenshot a few solutions: a circuit question, an Euler table, and a
  phase portrait. Check that they render and read well.
- **Finish up:**
  - Add this note to the plan with `scripts/notes221/final/plan.py`.
  - In the "Final 2" note, mark the RK2 sections "not on the exam".
  - Rebuild the notes site with `scripts/build_notes_site.py` and redeploy to Vercel.
