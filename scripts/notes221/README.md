# ELEC 221 Midterm 2 notes (Ch 6, 7, 8)

Three Open Lecture notes in the ELEC 221 course, one per chapter, written 2026-11-13 for Midterm 2 (Nov 20). No phasors (Ch 9) yet.

Scope (prof's announcement, 2026-11-13): textbook 6.1-6.3, 7.1-7.5, 8.1-8.3 = parallel RLC only (series RLC removed
2026-11-14). Formula sheet (received 2026-11-18): notes use its notation (Ch 7: x_f, x(t_0), t_0; Ch 8: X_f + primed
A'/B'/D'); practice.py shows it as callouts above the RL/RC and RLC questions.

| Note | Builder | Doc id file | Covers |
|---|---|---|---|
| Midterm 2 · 1. Inductors and Capacitors | `ch6.py` | `out/doc_ch6.txt` | v-i, power/energy/max energy, DC rules, series/parallel with starting values, trapped energy |
| Midterm 2 · 2. RL and RC Circuits | `ch7.py` | `out/doc_ch7.txt` | start value, tau, natural response + energy %, step response (six steps), Thevenin/dependent sources, sequential switching |
| Midterm 2 · 3. Parallel RLC Circuits | `ch8.py` | `out/doc_ch8.txt` | which damping, parallel natural, parallel step |
| Midterm 2 Practice Questions | `practice.py` | `out/doc_practice.txt` | 12 questions, 4 per note (Q1-4 / 5-8 / 9-12), each answer ends with "Review: note X, section" |
| Midterm 2 Practice Questions 2 (textbook) | `practice2.py` | `out/doc_practice2.txt` | 8 Nilsson end-of-chapter problems (P6.2, 7.1, 7.35, 7.52, 7.77, 8.5-8.7, 8.27, 8.34); every step starts from the formula-sheet line; cites the textbook page; `separate_copy` (same topics as practice) |

**2026-11-20 (exam day): `ch6/7/8.py` now build short exam versions** (about 1/3 the length: what the exam asks ->
one section per question type with a formula-sheet recipe, one worked example and traps -> cheat card; no Try-its).
The long versions are kept as `ch6_full.py`, `ch7_full.py`, `ch8_full.py` (Doc keys `*_full`, never published;
to restore, copy one back over its short builder and run with `--publish`).

Long-version layout: what it is -> formula -> worked example -> Try it; ends with a "Formula summary" section.

Style: gradual Parts (memory `notes-gradual-parts`): plain-words intro → overview table → Parts → each topic is
question → rule (display equation) → short example → one "why" line → Try it; ~4 practice questions at the end.
★ = lecture (Eren W7–W9, Bakhshai W7), tutorial (Tutorial 6, Week 8 Tutorial) or Assessment Problem.
Step words: Ch 7 **Before, Jump, After, τ, Plug in, Other**; Ch 8 **Shape, Start, Constants, Plug in**.

`lib221.py` = the lib226 helpers plus `sch()` (schematic fence, parsed with `open_lecture.schematic.topology` at save
time) and `near()` (every number in a builder is computed and asserted). `ch8.py` also checks each response against
its ODE (`ode_ok`). Citations: `out/citations.json` (page → chunk) for the week 6–9 sources.

```powershell
cd scripts/notes221
../../.venv/Scripts/python.exe -W error::SyntaxWarning ch7.py --publish   # checks + build + replace the note
node shots.cjs (Get-Content out/doc_ch7.txt) out/shots_ch7                # KaTeX/overflow/tool errors + slices
```

Source notes: the Ch 7/8 Assessment Problem sheets are solutions only (another edition's numbering). Problems whose
circuit can't be rebuilt from the sheet (AP 7.1, 7.2, 7.4, 7.7) are left out; AP 8.7–8.9 are stated with their given
final values. The AP 8.3(c) line on the sheet has both signs flipped (gives i_L(0) = −8 mA); the note says so.
Write builders with the Write/Edit tools: the Bash tool collapses `\\`.
