Build my ELEC 221 final-exam formula sheet and my one complete final note, exactly as planned in
`scripts/notes221/final/COMPLETE_FINAL_PLAN.md`. Read the whole plan first, then these, in this order:
- `.claude/skills/student-explanations/SKILL.md` and `src/open_lecture/skills/writing-style.md` (the voice for every line I read)
- `scripts/notes221/final/FINAL_NOTES_PLAN.md` (checked answers for RL/RC/RLC, phasors, AC power, plus errata)
- `frontend/src/components/CircuitsSheet.tsx` and `FormulaSheet.tsx` (the current sheet you are rewriting)
- `scripts/practice221/README.md` and the modules the plan names (verified DC answers and MY Thévenin/Norton rule)
- a builder to copy the style of: `scripts/notes231/final/practice.py` (blocks, `display_math()`), `scripts/notes221/lib221.py` (`sch()`, `near()`)

Exam is Tue Dec 15, 7 pm. I study it in 3 sessions: tonight (short), Monday (long), Tuesday (practice). Build in that
order and publish after each session's part is checked, so I can start before you finish:
1. Sheet Side 1 §0–§9 + examples A–F, and note Session 1 → publish, tell me.
2. Sheet §10–§15 + examples G–J, and note Session 2 → publish, tell me.
3. Note Session 3 (mixed rounds + mock), print view → publish, tell me.

What matters most to me:
- The sheet is my exam weapon. Side 1 = every formula, recipe and edge-case table, with the §0 Router on top. Side 2 =
  the Example bank (A-1 … J-6), made-up examples, one per exam situation, each with a Trap line. Examples must end up
  bigger than the equations. Extend the component so examples render as Markdown (math + schematic fences); add the
  `core` flag and a print view (core only, 2 Letter pages).
- The note uses the sheet directly: every solution opens with a **Sheet:** line ("§3 mesh case 3, it's Ex C-3 but the
  shared source is dependent…"). Topic blocks go Learn it quickly → Examples → Practice. Practice is straight from
  lectures, tutorials, problem sets, the past midterms and the textbook, exact wording, ★ with the source.
- Lots of RLC, each example fully worked on its own (no twin shortcuts; I'm weak at RLC). RL/RC use the "storer"
  twin idea (plan §0.4). I've never studied AC, so every AC example is worked from scratch even when it reuses a DC
  circuit. My Thévenin rule: independent only → sources off; mixed → V_oc then I_sc, R = V_oc/I_sc, never a test
  source; dependent only → 1 A test source.
- Scope = the prof's post in plan §0.1: phasor diagrams (9.12) are IN, restricted max power is OUT.
- Every number computed and asserted in Python (RLC vs its ODE, AC with complex numbers, power balances). Never
  change a plan answer silently; tell me.
- Plain student-to-student voice, no theory, no derivations, no telegraph shorthand.

Check your own work like I would: screenshot the sheet (both sides, light and dark, phone width) and a few opened
solutions, fix KaTeX errors and overflow, then rebuild `scripts/build_notes_site.py` and redeploy to Vercel.

When done with each stage, reply with: the note link, what you published, any answer that differs from the plan, and
anything you cut or couldn't verify.
