"""ELEC 231 Math Methods: "Final Practice" -- learn by doing, for the final on Sun Dec 13 2026.

Shape (the user's own outline, Dec 12):
  1 Laplace   : quick foundations -> circuits (weak spot) -> steps, delays, impulses -> convolution
  2 Linear    : quick foundations -> complex / zero eigenvalues -> phase portraits -> variation of parameters
  3 ODE methods without Laplace (Weeks 3-6), which they haven't touched in weeks
  4 Euler from zero (Runge-Kutta is NOT on the exam, so it is left out)
  5 Drill     : 5 interleaved rounds, one question per area, never two of the same area in a row
Questions come from the lectures, pre-tutorials and weekly practice sheets (worded as in the source, marked ★);
new ones are marked "tutorial-style". One method per topic (METHODS table), reused in every solution.
Every answer is re-derived with sympy / numpy in check(); every circuit drawing is checked by the app.
Run from the repo root: .venv/Scripts/python.exe scripts/notes231/final/practice.py [--dry]
"""
import json
import math
import urllib.request
from textwrap import dedent

import numpy as np
import sympy as sp

from lib import BASE, ans, h, note, p, publish, tbl, ul

TITLE = "Final Practice"

B = []
A = B.append
n = 0
AREAS = []          # area of every drill question, to assert the interleaving
SCHEMATICS = []     # every drawing, checked by the app before publishing


def md(s):
    return dedent(s).strip()


def display_math(text):
    """remark-math only renders $$...$$ as a centred display equation when the $$ sit on their own lines,
    so split every one-line $$...$$ (also inside > quotes) into three lines with blank lines around."""
    out = []
    for line in text.split("\n"):
        quote = line.lstrip().startswith(">")
        st = line.lstrip()[1:].strip() if quote else line.strip()
        if st.startswith("$$") and st.endswith("$$") and len(st) > 4:
            pre = "> " if quote else ""
            if out and out[-1].strip() not in ("", ">"):
                out.append(pre.strip())
            out += [pre + "$$", pre + st[2:-2].strip(), pre + "$$", pre.strip()]
        else:
            out.append(line)
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out)


def Q(topic, src, prompt, answer, area=None):
    """One question: bold label + source, the prompt, then a closed Solution box."""
    global n
    n += 1
    A(p(f"**Q{n} · {topic}** *({src})*\n\n" + md(prompt)))
    A(ans(md(answer), "Solution"))
    if area:
        AREAS.append((n, area))


def sch(src):
    src = md(src)
    SCHEMATICS.append(src)
    return "```schematic\n" + src + "\n```"


def table(header, rows):
    out = "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n"
    return out + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in rows)


def fmt(x, d=6):
    s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ------------------------------------------------------------------ Euler tables (computed, never typed)
def euler1(f, x0, y0, h_, steps, fexpr):
    """Rows of the prof's Euler table for y'=f(x,y): x | y | f(x,y) | y + h f."""
    rows, x, y = [], x0, y0
    for _ in range(steps):
        s = f(x, y)
        rows.append([fmt(x, 4), fmt(y), fmt(s), fmt(y + h_ * s)])
        x, y = x + h_, y + h_ * s
    rows.append([fmt(x, 4), f"**{fmt(y)}**", "", ""])
    hs = f"({fmt(h_)})" if h_ < 0 else fmt(h_)
    return table(["$x$", "$y$", f"slope ${fexpr}$", f"new $y=y+{hs}\\cdot$slope"], rows), y


def euler2(g, x0, y0, u0, h_, steps, gexpr):
    """Rows for y''=g(x,y,u), u=y': x | y | u | new y = y + h u | new u = u + h g. Both from the old row."""
    rows, x, y, u = [], x0, y0, u0
    for _ in range(steps):
        s = g(x, y, u)
        rows.append([fmt(x, 4), fmt(y), fmt(u), fmt(y + h_ * u), fmt(u + h_ * s)])
        x, y, u = x + h_, y + h_ * u, u + h_ * s
    rows.append([fmt(x, 4), f"**{fmt(y)}**", fmt(u), "", ""])
    return table(["$x$", "$y$", "$u$", f"new $y=y+{fmt(h_)}u$", f"new $u=u+{fmt(h_)}({gexpr})$"], rows), y


# ------------------------------------------------------------------ phase portraits as ```graph fences
def _num(v):
    return f"({v:.5g})" if v < 0 else f"{v:.5g}"


def portrait(Amat, starts, title, lim=3.0, mark_first=False):
    """Interactive phase portrait of x'=Ax: eigenvector lines (real case), trajectories through `starts`, arrows."""
    Am = np.array(Amat, float)
    lam, vec = np.linalg.eig(Am)
    out = [f'title "{title}"', f"x {-lim} {lim} label=\"$x_1$\"", f"y {-lim} {lim} label=\"$x_2$\"", "equal"]
    real = abs(lam[0].imag) < 1e-12

    def expr(x0):
        if real:
            c = np.linalg.solve(vec.real, np.array(x0, float))
            parts = [[], []]
            for k in range(2):
                for i in range(2):
                    coef = c[k] * vec[i, k].real
                    if abs(coef) > 1e-9:
                        parts[i].append(f"{_num(coef)}*exp({_num(lam[k].real)}*s)")
            return [" + ".join(q) or "0" for q in parts]
        al, be = lam[0].real, abs(lam[0].imag)
        k = 0 if lam[0].imag > 0 else 1
        V = vec[:, k]
        R = np.array([[V[0].real, -V[0].imag], [V[1].real, -V[1].imag]])  # cos and sin coefficients of Re{V e^{jbs}}
        I = np.array([[V[0].imag, V[0].real], [V[1].imag, V[1].real]])
        c1, c2 = np.linalg.solve(np.column_stack([R[:, 0], I[:, 0]]), np.array(x0, float))
        out_ = []
        for i in range(2):
            cc = c1 * R[i, 0] + c2 * I[i, 0]
            ss = c1 * R[i, 1] + c2 * I[i, 1]
            out_.append(f"exp({_num(al)}*s)*({_num(cc)}*cos({be:.5g}*s) + {_num(ss)}*sin({be:.5g}*s))")
        return out_

    def point(x0, s):
        from scipy.linalg import expm  # noqa: local, only when building
        return expm(Am * s) @ np.array(x0, float)

    if real:
        for k in range(2):
            v = vec[:, k].real
            v = v / np.max(np.abs(v))
            out.append(f'segment "{-lim * v[0]:.4g}" "{-lim * v[1]:.4g}" "{lim * v[0]:.4g}" "{lim * v[1]:.4g}" '
                       f'color={k + 1} label="eigenvector line, $\\lambda={lam[k].real:.3g}$"')
    for j, x0 in enumerate(starts):
        ss = np.linspace(-4, 4 if real else 14, 1801)
        inside = [s for s in ss if np.all(np.abs(point(x0, s)) <= lim * 1.05)]
        s0, s1 = min(inside), max(inside)
        X, Y = expr(x0)
        hi = j == 0 and mark_first
        col = 4 if hi else 3
        lab = f' label="path through $({x0[0]:g},{x0[1]:g})$"' if hi else (f' label="{"other paths" if mark_first else "paths"}"' if j == int(mark_first) else "")
        out.append(f'param "{X}" "{Y}" {s0:.3f} {s1:.3f} color={col}' + lab)
        if hi:
            out.append(f'point "{x0[0]:g}" "{x0[1]:g}" color=4')
        cand = [s for s in inside if s >= 0] or inside   # put the arrow where the path is about mid-window
        sa = min(cand, key=lambda s: abs(np.linalg.norm(point(x0, s)) - 0.55 * lim))
        a, b = point(x0, sa), point(x0, sa + 0.02)
        d = (b - a) / max(np.linalg.norm(b - a), 1e-9) * 0.35
        out.append(f'arrow "{a[0] + d[0]:.4g}" "{a[1] + d[1]:.4g}" x0="{a[0]:.4g}" y0="{a[1]:.4g}" color={col}')
    return "```graph\n" + "\n".join(out) + "\n```"


# ================================================================== intro
A(p("**What this is:** the whole course, learned by doing problems. Most of them are the prof's own (★): pre-tutorials, "
    "weekly practice sheets and lecture examples, worded like the originals. He reuses these on exams, and the midterm "
    "had tutorial questions on it. The few I made up are marked *tutorial-style*."))
A(p("**How to use it:** read the short explanation, then try the question on paper before you open the solution. The "
    "solutions are written as if you've never seen the method, so if you're stuck, open it and follow along. "
    "Runge–Kutta isn't on the exam, so it's not in here."))
A(note("Click **Formula sheet** in the toolbar. It's the exact Laplace table you get in the exam, so keep it open "
       "and use it for every Laplace question.", "tip"))
A(tbl(["Part", "What you do", "Time"], [
    ["1 · Laplace", "Quick refresher, then circuits, steps/delays/impulses, convolution", "1:30"],
    ["2 · Linear systems", "Quick refresher, then complex eigenvalues, phase portraits, variation of parameters", "1:00"],
    ["3 · ODEs without Laplace", "Integrating factor, separable, exact, plug-in $y_p$", "0:30"],
    ["4 · Euler", "From zero", "0:20"],
    ["5 · Drill", "5 mixed rounds, every topic in every round", "3:00"],
]))
A(p("**One method per topic.** Every solution below uses one of these. If an exam question looks new, figure out which "
    "row it belongs to and do that."))
A(tbl(["Topic", "The method"], [
    ["Any ODE with starting values at $t=0$", "**Laplace:** transform → solve for $Y$ → partial fractions → read back from the sheet"],
    ["Circuits", "**One equation, then Laplace:** KVL (one loop) or KCL (one top node), then the Laplace method"],
    ["Steps, delays, impulses", "**Jumps + delay rule:** write the input from its jumps; invert without $e^{-as}$, then shift"],
    ["Convolution", "**Multiply in $s$**, or integrate $\\int_0^t f(\\tau)g(t-\\tau)\\,d\\tau$ when asked to"],
    ["Linear systems", "**tr/det → $\\lambda$ → $V=(b,\\ \\lambda-a)$ → add up the modes**"],
    ["Phase portrait", "**Signs of the eigenvalues** (table in Part 2)"],
    ["Variation of parameters", "**The $W$ formula:** $u_1'=-y_2F/W$, $u_2'=y_1F/W$"],
    ["First-order ODE", "**Integrating factor** if it's linear, otherwise **separate** (or the **exact** test)"],
    ["Euler", "**The step table:** new $y$ = old $y$ + $h\\cdot$slope"],
]))

# ================================================================== 1 LAPLACE
A(h("1 · Laplace"))
A(p("Laplace turns an ODE (calculus) into algebra. You solve for $Y(s)$ like any equation, then turn it back into $y(t)$ "
    "with the sheet. You know this part, so here's the quick version."))
A(p("**The method, every time:**"))
A(ul([
    "**Transform** every term with the sheet. The derivative rows bring in the starting values: "
    "$\\mathcal L\\{y'\\}=sY-y(0)$ and $\\mathcal L\\{y''\\}=s^2Y-sy(0)-y'(0)$.",
    "**Solve for $Y$.** Move everything without $Y$ to the right, then divide.",
    "**Partial fractions**, so each piece looks like one row of the sheet.",
    "**Read back** each piece from the sheet. Check $y(0)$ at the end.",
]))
A(tbl(["Bottom has…", "Write it as", "Find the top numbers by"], [
    ["$(s+a)$, no repeats", "$\\dfrac{K}{s+a}$", "**cover-up** (below)"],
    ["$(s+a)^2$", "$\\dfrac{K_1}{s+a}+\\dfrac{K_2}{(s+a)^2}$", "cover-up for $K_2$, then plug in one easy $s$ for $K_1$"],
    ["$s^2+bs+c$ that won't factor", "$\\dfrac{Bs+C}{s^2+bs+c}$", "matching powers of $s$, then **complete the square**"],
]))
A(p("**Cover-up:** to get the number over $(s+a)$, cover that factor with your finger and plug $s=-a$ into everything "
    "that's left. Example: $\\dfrac{s+3}{(s+1)(s+2)}$ over $(s+1)$: cover it, put $s=-1$: $\\dfrac{2}{1}=2$."))
A(note("**Memorize:** the sheet only has the *damped* sine and cosine. Put $\\alpha=0$ to get the plain ones: "
       "$\\cos\\omega t\\to\\dfrac{s}{s^2+\\omega^2}$ and $\\sin\\omega t\\to\\dfrac{\\omega}{s^2+\\omega^2}$. "
       "Sine needs $\\omega$ **on top**, so fix the top number first.", "reminder"))

Q("Laplace", "★ Week 8 Practice P1", r"""
Solve $y''-4y'+3y=0$, $y(0)=3$, $y'(0)=5$.
""", r"""
**Approach.** It's an ODE with starting values at $t=0$, so use the Laplace method.

**Transform.** Use the derivative rows with $y(0)=3$, $y'(0)=5$:
$$\big(s^2Y-3s-5\big)-4\big(sY-3\big)+3Y=0$$

**Solve for $Y$.** Group the $Y$ terms and move the rest over:
$$(s^2-4s+3)\,Y=3s+5-12=3s-7\quad\Rightarrow\quad Y=\frac{3s-7}{(s-1)(s-3)}$$

**Partial fractions.** Two different factors, so $Y=\dfrac{K_1}{s-1}+\dfrac{K_2}{s-3}$. Use cover-up:
- $K_1$: cover $(s-1)$, put $s=1$: $\dfrac{3-7}{1-3}=\dfrac{-4}{-2}=2$
- $K_2$: cover $(s-3)$, put $s=3$: $\dfrac{9-7}{3-1}=1$

**Read back.** $\dfrac{1}{s-a}$ is $e^{at}$ (the sheet's $e^{-\alpha t}$ row with $\alpha=-a$).

> **Final answer.** $y=2e^{t}+e^{3t}$

**Check.** $y(0)=2+1=3$ ✓ and $y'(0)=2+3=5$ ✓.
""")

Q("Laplace", "★ Week 8 Practice P2", r"""
Solve $y''+9y=20e^{-t}$, $y(0)=0$, $y'(0)=1$.
""", r"""
**Approach.** Laplace method. This time the bottom will have an $s^2+9$ that won't factor, so that piece gets a
$\dfrac{Bs+C}{s^2+9}$ top.

**Transform.** $s^2Y-0\cdot s-1+9Y=\dfrac{20}{s+1}$

**Solve for $Y$.** $(s^2+9)Y=\dfrac{20}{s+1}+1=\dfrac{s+21}{s+1}$, so
$$Y=\frac{s+21}{(s+1)(s^2+9)}=\frac{A}{s+1}+\frac{Bs+C}{s^2+9}$$

**Partial fractions.**
- $A$ by cover-up at $s=-1$: $\dfrac{20}{1+9}=2$.
- For $B$ and $C$, clear the bottom: $s+21=2(s^2+9)+(Bs+C)(s+1)$.
  - $s^2$ terms: $0=2+B$, so $B=-2$.
  - plain numbers (put $s=0$): $21=18+C$, so $C=3$.

$$Y=\frac{2}{s+1}-2\,\frac{s}{s^2+9}+\frac{3}{s^2+9}$$

**Read back.** $\dfrac{s}{s^2+9}$ is $\cos 3t$. $\dfrac{3}{s^2+9}$ already has the $\omega=3$ on top, so it's $\sin 3t$.

> **Final answer.** $y=2e^{-t}-2\cos 3t+\sin 3t$

**Check.** $y(0)=2-2=0$ ✓.
""")

# ------------------------------------------------------------------ circuits
A(p("**Circuits (the part to slow down on).** Every circuit question is the same three moves:"))
A(ul([
    "**Before the switch ($t<0$):** the circuit has sat there a long time, so nothing is changing. A capacitor acts like "
    "an **open** gap (no current), and an inductor acts like a plain **wire** (no voltage). Use that to find the "
    "starting values.",
    "**At the switch:** a capacitor's **voltage** and an inductor's **current** can't jump. So $v_C(0^+)=v_C(0^-)$ and "
    "$i_L(0^+)=i_L(0^-)$. Everything else (capacitor current, inductor voltage, resistor stuff) can jump.",
    "**After the switch ($t>0$):** write **one** equation. Elements in one loop → KVL (voltages around the loop add to "
    "the source). Elements side by side between two wires → KCL (currents leaving the top node add to the source "
    "current). Then it's an ODE, so use the Laplace method.",
]))
A(tbl(["Element", "Voltage–current rule", "In $s$ (with its starting value)"], [
    ["Resistor", "$v=Ri$", "$V=RI$"],
    ["Inductor", "$v=L\\dfrac{di}{dt}$", "$V=L\\big(sI-i(0)\\big)$"],
    ["Capacitor", "$i=C\\dfrac{dv}{dt}$", "$I=C\\big(sV-v(0)\\big)$"],
]))
A(p("**Pick the unknown that can't jump** ($v_C$ or $i_L$). You always know its starting value, which is exactly what the "
    "derivative row needs."))

Q("Circuit", "★ Week 3 lecture, the RL circuit", r"""
A $100\,\mathrm{V}$ source, a $10\,\Omega$ resistor and a $2\,\mathrm{H}$ inductor are in series. The switch closes at
$t=0$ and the inductor carries no current beforehand. Find $i(t)$ for $t\ge0$.

""" + sch(r"""
V1 0,3 -> 0,0 "$100\,\mathrm{V}$"
S1 0,3 -> 3,3 "$t=0$" action=close
R1 3,3 -> 6,3 "$10\,\Omega$"
L1 6,3 -> 6,0 "$2\,\mathrm{H}$" i="$i$"
wire 6,0 -> 0,0
ground 0,0
#~ flow
"""), r"""
**Approach.** One loop, so KVL. The unknown is the inductor current $i$, which starts at $i(0)=0$.

**KVL for $t>0$.** Going around the loop, the resistor and inductor voltages add up to the source:
$$L\frac{di}{dt}+Ri=100\quad\Rightarrow\quad 2\frac{di}{dt}+10i=100$$

**Transform** (the step source is $100u(t)$, so it becomes $\frac{100}{s}$):
$$2\big(sI-0\big)+10I=\frac{100}{s}\quad\Rightarrow\quad I=\frac{100}{s(2s+10)}=\frac{50}{s(s+5)}$$

**Partial fractions.** Cover-up: over $s$ put $s=0$: $\frac{50}{5}=10$. Over $(s+5)$ put $s=-5$: $\frac{50}{-5}=-10$.
$$I=\frac{10}{s}-\frac{10}{s+5}$$

> **Final answer.** $i(t)=10\big(1-e^{-5t}\big)\ \mathrm{A}$

**Check.** $i(0)=0$ ✓. After a long time the inductor is a wire, so $i=\frac{100}{10}=10$ A ✓.

**Takeaway.** Every first-order circuit ends up as **final value + (start − final)·$e^{-t/\tau}$**. Here start 0,
final 10, $\tau=L/R=0.2$ s. Use that shape as a check on your Laplace answer.
""")

Q("Circuit", "★ Pre-tutorial 1", r"""
The circuit below has been in place with the switch closed for a long time; the switch opens at $t=0$. For $t\ge0$
only the $L$–$R$ loop remains, with $i(0)=I_s$. If $L=8\,\mathrm{mH}$, $R=4\,\Omega$ and $I_s=4\,\mathrm{A}$, what is
the numerical expression for $i(t)$, $t\ge0$? Sketch $i(t)$, $t\ge0$.

""" + sch(r"""
I1 0,0 -> 0,3 "$I_s=4\,\mathrm{A}$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$R_0$"
S1 3,3 -> 6,3 "$t=0$" action=open
L1 6,3 -> 6,0 "$8\,\mathrm{mH}$" i="$i$"
wire 6,3 -> 9,3
R2 9,3 -> 9,0 "$4\,\Omega$" v="$v$"
wire 9,0 -> 0,0
label 3,3 "$a$" above
label 6,3 "$b$" above
ground 0,0
#~ value R1 10
"""), r"""
**Approach.** Find the start value from $t<0$, then write one KVL for the loop that's left.

**Before the switch.** Long time → the inductor is a wire. A wire in parallel with $R_0$ and $R$ takes all the current,
so the inductor carries the full $I_s$: $i(0^-)=4$ A. It can't jump, so $i(0)=4$ A (that's the given $i(0)=I_s$).

**After the switch.** Only $L$ and $R$ are left, in one loop with no source. KVL:
$$L\frac{di}{dt}+Ri=0\quad\Rightarrow\quad 0.008\frac{di}{dt}+4i=0$$

**Transform.** $0.008\,(sI-4)+4I=0$, so $I=\dfrac{0.032}{0.008s+4}=\dfrac{4}{s+500}$.

**Read back.** $\dfrac{4}{s+500}$ is $4e^{-500t}$.

> **Final answer.** $i(t)=4e^{-500t}\ \mathrm{A}$, $t\ge0$. The time constant is $\tau=\frac{L}{R}=2$ ms.

**Sketch.** Starts at 4 A, falls to $4e^{-1}\approx1.47$ A at $t=2$ ms, and is basically 0 after $5\tau=10$ ms.
""")

Q("Circuit", "★ Pre-tutorial 2", r"""
In the step-response circuit below, if $V_0=0$, $I_s=2\,\mathrm{A}$, $R=1\,\mathrm{k}\Omega$, what is the capacitor
current at $t=0^+$ (switch closed) versus at $t=0^-$ (switch open)? Is there a discontinuity in the capacitor current at
$t=0$, unlike the capacitor voltage?

""" + sch(r"""
I1 0,0 -> 0,3 "$I_s=2\,\mathrm{A}$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$1\,\mathrm{k\Omega}$"
S1 3,3 -> 6,3 "$t=0$" action=close
C1 6,3 -> 6,0 "$C$" v="$v$" i="$i_C$"
wire 6,0 -> 0,0
ground 0,0
#~ flow
"""), r"""
**Approach.** No ODE needed here, just the "what can't jump" rule.

**At $t=0^-$.** The switch is open, so the capacitor isn't connected to anything: $i_C(0^-)=0$.

**At $t=0^+$.** The capacitor voltage can't jump, so it's still $v=V_0=0$. The resistor sits across the same two wires,
so its current is $\frac{v}{R}=\frac{0}{1000}=0$. KCL at the top node: all 2 A from the source has to go somewhere,
and the resistor takes none of it, so it all goes into the capacitor: $i_C(0^+)=2$ A.

> **Final answer.** $i_C(0^-)=0$ and $i_C(0^+)=2$ A. Yes, the capacitor **current** jumps; its **voltage** doesn't.

**Takeaway.** Right after a switch, a capacitor with 0 V on it behaves like a wire (it can take any current while its
voltage is pinned).
""")

Q("Circuit", "★ Week 5 lecture, Example 5.2", r"""
The initial energy stored in the circuit below is zero. At $t=0$, a dc current source of $24\,\mathrm{mA}$ is applied to
the circuit. $R=400\,\Omega$. Find $i_L(t)$, $t\ge0$.

""" + sch(r"""
I1 0,0 -> 0,3 "$24\,\mathrm{mA}$"
S1 0,3 -> 3,3 "$t=0$" action=close
C1 3,3 -> 3,0 "$25\,\mathrm{nF}$" v="$v$"
wire 3,3 -> 9,3
L1 6,3 -> 6,0 "$25\,\mathrm{mH}$" i="$i_L$"
R1 9,3 -> 9,0 "$400\,\Omega$"
wire 9,0 -> 0,0
ground 0,0
"""), r"""
**Approach.** $R$, $L$ and $C$ sit side by side between the same two wires, so write KCL at the top node. The unknown
is $i_L$ (it can't jump). "Zero initial energy" means $v(0)=0$ and $i_L(0)=0$.

**KCL.** The currents leaving the top node add up to the source current:
$$i_C+i_L+i_R=I$$
All three share the voltage $v$, and $v=L\,i_L'$ (inductor rule). So
- $i_C=Cv'=LC\,i_L''$
- $i_R=\frac vR=\frac LR\,i_L'$

Plug in and divide by $LC$:
$$i_L''+\frac{1}{RC}\,i_L'+\frac{1}{LC}\,i_L=\frac{I}{LC}$$

**Numbers.** $\frac1{RC}=\frac{1}{400\cdot25\times10^{-9}}=10^5$ and $\frac1{LC}=\frac{1}{0.025\cdot25\times10^{-9}}=1.6\times10^9$.

**Starting values.** $i_L(0)=0$. And $i_L'(0)=\frac{v(0)}{L}=0$.

**Transform** (work in mA, so $I=24$):
$$(s^2+10^5s+1.6\times10^9)\,I_L=\frac{24\cdot1.6\times10^9}{s}$$
The quadratic factors: two numbers that add to $10^5$ and multiply to $1.6\times10^9$ are $2\times10^4$ and $8\times10^4$.
$$I_L=\frac{24\cdot1.6\times10^9}{s\,(s+20\,000)(s+80\,000)}$$

**Cover-up.**
- over $s$, put $s=0$: $\frac{24\cdot1.6\times10^9}{1.6\times10^9}=24$
- over $(s+20\,000)$, put $s=-20\,000$: $\frac{3.84\times10^{10}}{(-20\,000)(60\,000)}=-32$
- over $(s+80\,000)$, put $s=-80\,000$: $\frac{3.84\times10^{10}}{(-80\,000)(-60\,000)}=8$

> **Final answer.** $i_L(t)=\big(24-32e^{-20\,000t}+8e^{-80\,000t}\big)\ \mathrm{mA}$, $t\ge0$

**Check.** $i_L(0)=24-32+8=0$ ✓. Long time: the inductor is a wire and takes all 24 mA ✓.

**Takeaway.** The roots of $s^2+\frac1{RC}s+\frac1{LC}$ tell you the "damping": two different real roots =
**overdamped** (like here), one repeated root = **critically damped**, complex roots = **underdamped** (it rings).
""")

# ------------------------------------------------------------------ steps, delays, impulses
A(p("**Steps, delays and impulses.** These turn up as switched sources and sudden kicks."))
A(p("**Writing a piecewise input:** walk left to right, and every time the signal jumps add "
    "$(\\text{jump})\\cdot u(t-a)$. Up is $+$, down is $-$. Example: 2 V on for $0<t<3$, then off → $2u(t)-2u(t-3)$."))
A(p("**The delay rule** (sheet: “Time delay”) only works when everything is written in $(t-a)$:"))
A(tbl(["Direction", "Do this"], [
    ["Forward: $f(t)\\,u(t-a)$", "Rewrite $f$ in terms of $(t-a)$, e.g. $t=(t-a)+a$. Transform as if there were no delay, then multiply by $e^{-as}$."],
    ["Backward: $e^{-as}G(s)$", "Ignore $e^{-as}$ and invert $G$ to $g(t)$. Then replace every $t$ by $t-a$ and multiply by $u(t-a)$."],
]))
A(p("**Impulse $\\delta(t-a)$:** a kick at $t=a$. In $s$ it's $e^{-as}$ (sheet: “Unit impulse” plus the delay). Inside an "
    "integral it **picks out** the value at $a$: $\\int f(t)\\,\\delta(t-a)\\,dt=f(a)$ if $a$ is inside the limits, and 0 if not."))

Q("Steps · delays", "tutorial-style", r"""
(a) Find $\mathcal L\{t\,u(t-2)\}$.

(b) Find $\mathcal L^{-1}\left\{\dfrac{e^{-2s}}{s(s+1)}\right\}$.
""", r"""
**Approach.** The delay rule, forward in (a) and backward in (b).

**(a)** The $t$ isn't written in $(t-2)$ yet, so rewrite it: $t=(t-2)+2$.
$$t\,u(t-2)=(t-2)\,u(t-2)+2\,u(t-2)$$
Now each piece is "something in $(t-2)$" times $u(t-2)$. Transform $t$ and $2$ as usual ($\frac1{s^2}$ and $\frac2s$),
then multiply by $e^{-2s}$:
$$e^{-2s}\left(\frac1{s^2}+\frac2s\right)$$

**(b)** Ignore $e^{-2s}$ for now. Cover-up on $\dfrac1{s(s+1)}$ gives $\dfrac1s-\dfrac1{s+1}$, so $g(t)=1-e^{-t}$.
Now delay it: every $t$ becomes $t-2$, and multiply by $u(t-2)$.

> **Final answer.** (a) $\dfrac{(2s+1)\,e^{-2s}}{s^2}$  (b) $\big(1-e^{-(t-2)}\big)\,u(t-2)$

**Trap.** In (a), $\frac{e^{-2s}}{s^2}$ alone is wrong: that would be $(t-2)u(t-2)$, not $t\,u(t-2)$.
""")

Q("Impulse", "★ Week 8 Practice P4", r"""
Solve $y''+4y'+4y=6\delta(t-2)$, $y(0)=0$, $y'(0)=0$.
""", r"""
**Approach.** Laplace method. The impulse just becomes $6e^{-2s}$.

**Transform.** Both starting values are 0, so
$$(s^2+4s+4)\,Y=6e^{-2s}\quad\Rightarrow\quad Y=e^{-2s}\,\frac{6}{(s+2)^2}$$

**Invert without the $e^{-2s}$.** The sheet's “exponentially weighted power” row with $n=1$:
$\frac{1}{(s+2)^2}\to te^{-2t}$. So $g(t)=6te^{-2t}$.

**Delay by 2.** Replace every $t$ by $t-2$ and multiply by $u(t-2)$.

> **Final answer.** $y=6(t-2)\,e^{-2(t-2)}\,u(t-2)$

**Makes sense:** nothing happens until the kick at $t=2$. Then $y$ rises and dies away.
""")

# ------------------------------------------------------------------ convolution
A(p("**Convolution.** The sheet says $g*h\\leftrightarrow G(s)H(s)$, where"))
A(p("$$(g*h)(t)=\\int_0^t g(\\tau)\\,h(t-\\tau)\\,d\\tau$$"))
A(ul([
    "**“Use convolution to invert $F(s)G(s)$”:** invert each factor on its own, then do the integral.",
    "**“A system has impulse response $h(t)$, find the output for input $x(t)$”:** the output is $x*h$. Easiest: multiply "
    "the transforms and invert.",
    "**Two flat pulses:** the answer at time $t$ is (height × height) × (how much the pulses overlap). Slide one across "
    "the other and track the overlap.",
]))

Q("Convolution", "★ Week 9 Practice P1", r"""
Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s^2-4}\right\}$.
""", r"""
**Approach.** Split it into two factors you can invert, then do the convolution integral.

**Factors.** $s^2-4=(s-2)(s+2)$, so $\dfrac{1}{s^2-4}=\dfrac1{s-2}\cdot\dfrac1{s+2}$. Those are $e^{2t}$ and $e^{-2t}$.

**Integral.** Put $\tau$ in the first one and $t-\tau$ in the second:
$$\int_0^t e^{2\tau}e^{-2(t-\tau)}\,d\tau=e^{-2t}\int_0^t e^{4\tau}\,d\tau=e^{-2t}\cdot\frac{e^{4t}-1}{4}=\frac{e^{2t}-e^{-2t}}{4}$$

> **Final answer.** $\dfrac{e^{2t}-e^{-2t}}{4}=\dfrac{\sinh 2t}{2}$

**Check.** Partial fractions give $\frac14\left(\frac1{s-2}-\frac1{s+2}\right)$, the same thing ✓.
""")

Q("Convolution", "★ Week 9 Practice P4", r"""
$x(t)=5[u(t)-u(t-20)]$ and $h(t)=4[u(t)-u(t-5)]$. Find $y=x*h$.
""", r"""
**Approach.** Two flat pulses: $y(t)=5\cdot4\cdot(\text{overlap length})=20\cdot(\text{overlap})$.

**Slide.** In the integral, $x(\tau)$ sits on $[0,20]$. The flipped $h(t-\tau)$ sits on $[t-5,\ t]$: a 5-wide window whose
right edge is at $t$. Move $t$ from left to right:
- $t<0$: the window hasn't reached $x$ yet. Overlap 0.
- $0\le t\le5$: the window is entering. Overlap $=t$.
- $5\le t\le20$: the window is fully inside. Overlap $=5$.
- $20\le t\le25$: the window is leaving. Overlap $=25-t$.
- $t>25$: gone. Overlap 0.

> **Final answer.** $y=20t$ for $0\le t\le5$; $\ 100$ for $5\le t\le20$; $\ 20(25-t)$ for $20\le t\le25$; $\ 0$ otherwise. A trapezoid.
""")

# ================================================================== 2 LINEAR
A(h("2 · Linear systems"))
A(p("A linear system is two first-order ODEs tied together, $\\mathbf x'=A\\mathbf x$. Quick version of the basics:"))
A(ul([
    "**Get it into $\\mathbf x'=A\\mathbf x$.** Move everything except the derivative to the right side. A 2nd-order ODE "
    "becomes a system with $x_1=y$ and $x_2=y'$: then $x_1'=x_2$ and $x_2'=y''$.",
    "**Eigenvalues:** $\\lambda^2-(\\text{tr}A)\\lambda+\\det A=0$, where tr is $a+d$ (the diagonal added) and det is $ad-bc$.",
    "**Eigenvector shortcut:** if the top row of $A$ is $(a,\\ b)$, then $V=\\begin{pmatrix}b\\\\ \\lambda-a\\end{pmatrix}$. "
    "Scale it to nice numbers if you like.",
    "**Add up the modes:** $\\mathbf x=c_1V_1e^{\\lambda_1t}+c_2V_2e^{\\lambda_2t}$. Starting values: put $t=0$ and solve for $c_1,c_2$.",
]))

Q("Linear system", "★ Week 10 Practice P1", r"""
$x'+5x-4y=0$, $\ y'-x+2y=0$, $\ x(0)=3$, $y(0)=-2$.
""", r"""
**Approach.** Get it into $\mathbf x'=A\mathbf x$, then tr/det → $\lambda$ → $V$ → add the modes.

**Matrix.** Move things over: $x'=-5x+4y$ and $y'=x-2y$.
$$A=\begin{pmatrix}-5&4\\1&-2\end{pmatrix},\qquad \text{tr}=-7,\quad \det=10-4=6$$

**Eigenvalues.** $\lambda^2+7\lambda+6=0$, so $(\lambda+1)(\lambda+6)=0$: $\lambda=-1,\ -6$.

**Eigenvectors.** The top row is $(-5,\ 4)$, so $V=(4,\ \lambda+5)$.
- $\lambda=-1$: $(4,4)$, scale to $(1,1)$
- $\lambda=-6$: $(4,-1)$

**General solution.**
$$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}1\\1\end{pmatrix}e^{-t}+c_2\begin{pmatrix}4\\-1\end{pmatrix}e^{-6t}$$

**Starting values** at $t=0$: $c_1+4c_2=3$ and $c_1-c_2=-2$. Subtract: $5c_2=5$, so $c_2=1$ and $c_1=-1$.

> **Final answer.** $x=-e^{-t}+4e^{-6t}$, $\quad y=-e^{-t}-e^{-6t}$

**Check.** $x(0)=3$ ✓, $y(0)=-2$ ✓.
""")

A(p("**Complex eigenvalues** $\\lambda=\\alpha\\pm j\\beta$. You still want a *real* answer. Recipe:"))
A(ul([
    "Take **one** eigenvalue, $\\lambda=\\alpha+j\\beta$, and its $V$ (same shortcut).",
    "Multiply $V$ by $\\cos\\beta t+j\\sin\\beta t$ and split each entry into real and imaginary parts. "
    "Quick rule: $(p+jq)(\\cos+j\\sin)$ has real part $p\\cos-q\\sin$ and imaginary part $p\\sin+q\\cos$.",
    "Answer: $\\mathbf x=e^{\\alpha t}\\big[c_1(\\text{real parts})+c_2(\\text{imaginary parts})\\big]$.",
]))

Q("Linear system", "★ Week 10 Practice P3", r"""
Solve $x'+x-5y=0$, $\ y'+4x+5y=0$.
""", r"""
**Approach.** Same recipe, but the eigenvalues come out complex, so finish with the real/imaginary split.

**Matrix.** $x'=-x+5y$ and $y'=-4x-5y$:
$$A=\begin{pmatrix}-1&5\\-4&-5\end{pmatrix},\qquad\text{tr}=-6,\quad\det=5+20=25$$

**Eigenvalues.** $\lambda^2+6\lambda+25=0$, so $\lambda=\frac{-6\pm\sqrt{36-100}}{2}=-3\pm4j$.

**Eigenvector** for $\lambda=-3+4j$. The top row is $(-1,\ 5)$, so $V=(5,\ \lambda+1)=(5,\ -2+4j)$.

**Split.** Multiply each entry by $\cos4t+j\sin4t$:
- top: $5\cos4t+j\,5\sin4t$
- bottom ($p=-2$, $q=4$): real $-2\cos4t-4\sin4t$, imaginary $-2\sin4t+4\cos4t$

> **Final answer.**
> $$\begin{pmatrix}x\\y\end{pmatrix}=e^{-3t}\left[c_1\begin{pmatrix}5\cos4t\\-2\cos4t-4\sin4t\end{pmatrix}+c_2\begin{pmatrix}5\sin4t\\4\cos4t-2\sin4t\end{pmatrix}\right]$$

**Takeaway.** The real part of $\lambda$ ($-3$) goes in front as $e^{-3t}$; the imaginary part ($4$) goes inside cos and sin.
""")

A(p("**A zero eigenvalue** is nothing special: $e^{0t}=1$, so that mode is just a **constant** vector. "
    "(Repeated eigenvalues of a matrix weren't taught; a repeated root only shows up in variation of parameters below.)"))

A(p("**Phase portraits.** The picture of the paths $(x_1(t),x_2(t))$ for many starting points. Classify the origin from the eigenvalues:"))
A(tbl(["Eigenvalues", "Name", "What the picture looks like"], [
    ["real, both negative", "**stable node**", "everything flows in"],
    ["real, both positive", "**unstable node**", "everything flows out"],
    ["real, opposite signs", "**saddle**", "in along one line, out along the other"],
    ["complex, real part $<0$", "**stable spiral**", "spirals in"],
    ["complex, real part $>0$", "**unstable spiral**", "spirals out"],
    ["pure imaginary", "**center**", "closed loops"],
]))
A(p("**Shortcut without eigenvalues:** $\\det<0$ → saddle. $\\text{tr}^2<4\\det$ → spiral (stable if tr $<0$)."))
A(p("**How to sketch:**"))
A(ul([
    "**Real eigenvalues:** draw both eigenvector lines through the origin. Arrows point **in** on a line whose $\\lambda<0$ "
    "and **out** if $\\lambda>0$. Other paths curve between them. For a node they arrive (or leave) along the **slower** "
    "line, the one with the smaller $|\\lambda|$.",
    "**Spiral, which way?** Look at the first column of $A$ (that's where the point $(1,0)$ moves). If its second entry is "
    "**negative**, the point on the right moves down → **clockwise**. Positive → counter-clockwise.",
]))

Q("Phase portrait", "★ Pre-tutorial 10", r"""
For $y''+y'+y=0$ with $x_1=y$, $x_2=x_1'$: find $A$, the eigenvalues, and sketch the phase portrait.
""", r"""
**Approach.** Turn the ODE into a system, find the eigenvalues, classify with the table, then work out the turning direction.

**Matrix.** $x_1'=x_2$, and $x_2'=y''=-y-y'=-x_1-x_2$:
$$A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$$

**Eigenvalues.** tr $=-1$, det $=1$: $\lambda^2+\lambda+1=0$, so $\lambda=-\frac12\pm j\frac{\sqrt3}{2}$.

**Classify.** Complex with real part $-\frac12<0$ → **stable spiral**.

**Direction.** The first column of $A$ is $(0,-1)$. The second entry is negative, so at $(1,0)$ the path heads down →
**clockwise**.

> **Final answer.** $A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$, $\lambda=-\frac12\pm j\frac{\sqrt3}2$: a stable spiral, turning clockwise into the origin.

""" + portrait([[0, 1], [-1, -1]], [(2.5, 0), (-2.5, 0)], "Stable spiral: clockwise into the origin"))

Q("Phase portrait", "★ Week 11 Practice P3", r"""
$x'=x+y$, $\ y'=x-y$. Find the general solution, classify the origin and sketch the phase portrait.
""", r"""
**Approach.** tr/det → $\lambda$ → $V$, then use the eigenvector lines for the sketch.

**Matrix.** $A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, tr $=0$, det $=-1-1=-2$. Det is negative → **saddle** already.

**Eigenvalues.** $\lambda^2-2=0$, so $\lambda=\pm\sqrt2$.

**Eigenvectors.** The top row is $(1,\ 1)$, so $V=(1,\ \lambda-1)$:
- $\lambda=\sqrt2$: $(1,\ \sqrt2-1)\approx(1,\ 0.41)$, a shallow line. Arrows **out**.
- $\lambda=-\sqrt2$: $(1,\ -\sqrt2-1)\approx(1,\ -2.41)$, a steep line. Arrows **in**.

> **Final answer.**
> $$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}1\\\sqrt2-1\end{pmatrix}e^{\sqrt2t}+c_2\begin{pmatrix}1\\-\sqrt2-1\end{pmatrix}e^{-\sqrt2t}$$
> Saddle: paths come in along the steep line and leave along the shallow one.

""" + portrait([[1, 1], [1, -1]], [(-1.2, 2.8), (1.2, -2.8), (2.0, 2.8), (-2.0, -2.8)], "Saddle: in along the steep line, out along the shallow one"))

A(p("**Variation of parameters.** For $y''+by'+cy=F(t)$ when $F$ is something like $\\sec t$, $\\tan t$ or "
    "$\\frac{e^{-2t}}{t^2}$, or whenever the question says “variation of parameters”."))
A(p("First you need $y_1,y_2$ from the characteristic equation $r^2+br+c=0$:"))
A(tbl(["Roots", "$y_1$, $y_2$"], [
    ["two different real $r_1,r_2$", "$e^{r_1t}$, $e^{r_2t}$"],
    ["one repeated $r$", "$e^{rt}$, $te^{rt}$"],
    ["complex $\\alpha\\pm j\\beta$", "$e^{\\alpha t}\\cos\\beta t$, $e^{\\alpha t}\\sin\\beta t$"],
]))
A(p("Then the **memorize** part (with the $y''$ coefficient equal to 1):"))
A(p("$$W=y_1y_2'-y_1'y_2,\\qquad u_1'=-\\frac{y_2F}{W},\\qquad u_2'=\\frac{y_1F}{W},\\qquad y_p=u_1y_1+u_2y_2$$"))
A(p("Integrate $u_1'$ and $u_2'$ (no $+C$ needed), build $y_p$, and the answer is $y=c_1y_1+c_2y_2+y_p$."))

Q("Variation of parameters", "★ Week 11 Practice P2", r"""
Use variation of parameters to solve $y''-y=e^x$.
""", r"""
**Approach.** The $W$ formula. (Here the variable is $x$ instead of $t$. Nothing changes.)

**$y_1,y_2$.** $r^2-1=0$, so $r=\pm1$: $y_1=e^x$, $y_2=e^{-x}$.

**Wronskian.** $W=y_1y_2'-y_1'y_2=e^x(-e^{-x})-e^x\,e^{-x}=-1-1=-2$.

**$u$'s.** With $F=e^x$:
- $u_1'=-\dfrac{y_2F}{W}=-\dfrac{e^{-x}e^x}{-2}=\dfrac12$, so $u_1=\dfrac x2$
- $u_2'=\dfrac{y_1F}{W}=\dfrac{e^xe^x}{-2}=-\dfrac12e^{2x}$, so $u_2=-\dfrac14e^{2x}$

**Build $y_p$.** $u_1y_1+u_2y_2=\dfrac x2e^x-\dfrac14e^{2x}e^{-x}=\dfrac x2e^x-\dfrac14e^x$.
The $-\frac14e^x$ is just a multiple of $y_1$, so it gets absorbed into $c_1e^x$.

> **Final answer.** $y=c_1e^x+c_2e^{-x}+\dfrac12xe^x$

**Check.** $y_p=\frac12xe^x$ gives $y_p''=e^x+\frac12xe^x$, and $y_p''-y_p=e^x$ ✓.
""")

# ================================================================== 3 OTHER ODE METHODS
A(h("3 · ODEs without Laplace"))
A(p("Laplace needs constant coefficients and starting values at $t=0$. These Week 3–6 methods cover the rest. "
    "Look at the equation and pick the row:"))
A(tbl(["You see", "Do this"], [
    ["$y'+a(t)\\,y=f(t)$ (first order, $y$ only to the first power)", "**Integrating factor**"],
    ["$y'=(\\text{only }t)\\times(\\text{only }y)$", "**Separate**"],
    ["$M\\,dt+N\\,dy=0$", "**Exact test:** $M_y=N_t$?"],
    ["2nd order with the $y_p$ form given", "**Plug the form in** and match terms"],
]))
A(p("**Integrating factor.** Multiply $y'+a(t)y=f(t)$ by $\\mu=e^{\\int a\\,dt}$. The left side becomes one derivative, "
    "$(\\mu y)'$, so $\\mu y=\\int\\mu f\\,dt+C$. Then divide by $\\mu$."))

Q("First-order ODE", "★ Week 3 lecture, Example 3.1", r"""
Solve $\dfrac{dy}{dt}+\dfrac{10\,y}{2t+5}=10$, $\ y(0)=0$.
""", r"""
**Approach.** It's $y'+a(t)y=f(t)$ with $a=\frac{10}{2t+5}$ and $f=10$, so integrating factor.

**$\mu$.** $\int\frac{10}{2t+5}dt=5\ln(2t+5)$, so $\mu=e^{5\ln(2t+5)}=(2t+5)^5$.

**Multiply and integrate.** The left side becomes $\big(y\,(2t+5)^5\big)'$:
$$y\,(2t+5)^5=\int10\,(2t+5)^5\,dt=\frac{10}{2}\cdot\frac{(2t+5)^6}{6}+C=\frac56(2t+5)^6+C$$

**Starting value.** $t=0$, $y=0$: $0=\frac56\cdot5^6+C$, so $C=-\frac{5^7}{6}$.

> **Final answer.** $y=\dfrac56(2t+5)-\dfrac{5^7}{6\,(2t+5)^5}$
""")

A(p("**Separable.** Get every $y$ (with $dy$) on one side and every $t$ (with $dt$) on the other, integrate both sides, "
    "then use the starting value. Example: $y'=ty$ → $\\frac{dy}{y}=t\\,dt$ → $\\ln|y|=\\frac{t^2}2+C$."))

Q("First-order ODE", "★ Pre-tutorial 3", r"""
(a) $\dfrac{dy}{dt}=-\dfrac ty$, $\ y(1)=2$.

(b) $\dfrac{dy}{dt}=8ty+3y$.
""", r"""
**Approach.** Both are (only $t$) × (only $y$), so separate.

**(a)** Multiply across by $y\,dt$: $y\,dy=-t\,dt$. Integrate: $\frac{y^2}{2}=-\frac{t^2}{2}+C$, so $y^2=-t^2+K$.
At $t=1$, $y=2$: $4=-1+K$, so $K=5$. Take the positive root, since $y(1)=2>0$.

**(b)** Pull out the $y$: $y'=(8t+3)\,y$. Separate: $\frac{dy}{y}=(8t+3)\,dt$. Integrate: $\ln|y|=4t^2+3t+C$.

> **Final answer.** (a) $y=\sqrt{5-t^2}$  (b) $y=Ke^{4t^2+3t}$
""")

A(p("**Exact.** For $M\\,dt+N\\,dy=0$: if $\\frac{\\partial M}{\\partial y}=\\frac{\\partial N}{\\partial t}$, it's exact. "
    "Then find $F$ with $F=\\int M\\,dt+g(y)$, fix $g(y)$ by making $F_y=N$, and the answer is $F=C$."))

Q("First-order ODE", "★ Week 4 lecture, Example 4.1", r"""
Solve the exact equation $(2ty+3t^2)\,dt+t^2\,dy=0$.
""", r"""
**Approach.** Exact test, then build $F$.

**Test.** $M=2ty+3t^2$ and $N=t^2$. $M_y=2t$ and $N_t=2t$. Equal, so it's exact ✓.

**Build $F$.** Integrate $M$ in $t$ (treat $y$ like a number): $F=t^2y+t^3+g(y)$.

**Fix $g$.** $F_y=t^2+g'(y)$ has to equal $N=t^2$, so $g'=0$ and $g$ is just a constant.

> **Final answer.** $t^2y+t^3=C$ (so $y=\dfrac{C-t^3}{t^2}$)
""")

A(p("**Second order with a given $y_p$ form** (the method of undetermined coefficients). $y=y_c+y_p$: $y_c$ from the "
    "characteristic equation (table in Part 2), $y_p$ by plugging the given form in and matching the cos, sin and "
    "constant terms. Use the starting or boundary values **last**, on the full $y$."))

Q("Second-order ODE", "★ Pre-tutorial 5", r"""
Solve $y''+y=6\cos^2t$, $\ y(0)=0$, $\ y(\pi/2)=0$, using $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.
""", r"""
**Approach.** Plug $y_p$ in, match terms, then use the two values on $y=y_c+y_p$.

**Rewrite the right side** so it matches the form: $\cos^2t=\frac12(1+\cos2t)$, so $6\cos^2t=3+3\cos2t$.

**Plug in.** $y_p''=-4B\cos2t-4D\sin2t$, so
$$y_p''+y_p=A-3B\cos2t-3D\sin2t=3+3\cos2t$$
Match: constant $A=3$; cos: $-3B=3$ so $B=-1$; sin: $D=0$.

**Values.** $y=c_1\sin t+c_2\cos t+3-\cos2t$.
- $y(0)=c_2+3-1=0$, so $c_2=-2$
- $y(\pi/2)=c_1+0+3-\cos\pi=c_1+4=0$, so $c_1=-4$

> **Final answer.** $y=3-4\sin t-2\cos t-\cos2t$
""")

# ================================================================== 4 EULER
A(h("4 · Euler's method"))
A(p("Euler's method gives **numbers** instead of a formula, for any $y'=f(x,y)$ (even ones nothing else can solve)."))
A(p("**The idea:** you know where you are $(x,y)$ and the ODE tells you the slope there. Walk along that slope for one "
    "small step $h$. Now you're at a new point, so get the new slope and repeat."))
A(p("$$y_{\\text{new}}=y+h\\cdot f(x,y),\\qquad x_{\\text{new}}=x+h$$"))
A(p("**The table** (one row per step): $x$ | $y$ | slope $f(x,y)$ | new $y$. The new $y$ becomes the $y$ of the next row. "
    "Keep 6 decimals. $n$ equal steps from $a$ to $b$ means $h=\\frac{b-a}{n}$, and if you go backwards (to a smaller $x$), $h$ is negative."))
_t, _ = euler1(lambda x, y: -2 * y, 0, 1, 0.1, 4, "-2y")
A(p("**Lecture Example 12.1:** $y'=-2y$, $y(0)=1$, $\\Delta t=0.1$, find $y(0.4)$. (Here the variable is $t$, same thing.)\n\n" + _t))
A(p("So $y(0.4)\\approx0.4096$. The exact answer is $e^{-0.8}=0.449329$. Euler is a bit low here, because the curve bends "
    "up and the straight steps end up under it. Smaller $h$ → smaller error.\n\n" + "```graph\n" + "\n".join([
        'title "Euler follows the slope in straight steps"',
        'x 0 0.45 label="$t$"', 'y 0.35 1.05 label="$y$"',
        'curve "exp(-2*x)" color=1 label="exact $e^{-2t}$"',
        'segment "0" "1" "0.1" "0.8" color=2 label="Euler steps"',
        'segment "0.1" "0.8" "0.2" "0.64" color=2', 'segment "0.2" "0.64" "0.3" "0.512" color=2',
        'segment "0.3" "0.512" "0.4" "0.4096" color=2',
        'point "0" "1" color=2', 'point "0.1" "0.8" color=2', 'point "0.2" "0.64" color=2',
        'point "0.3" "0.512" color=2', 'point "0.4" "0.4096" color=2']) + "\n```"))
A(p("**Second-order ODEs.** Split into two first-order ones with $u=y'$: then $y'=u$ and $u'=y''=$ (solve the ODE for $y''$). "
    "Each step updates both, **using only the old row**:"))
A(p("$$y_{\\text{new}}=y+h\\,u,\\qquad u_{\\text{new}}=u+h\\cdot y''(x,y,u)$$"))
A(note("Classic slip (the prof made it in his own table): using the **new** $u$ to update $y$. Both updates use the row you're on.", "warning"))

_t, _y = euler1(lambda x, y: 2 * x + y, 0, 0, 0.1, 5, "2x+y")
E_P1 = _y
Q("Euler", "★ Week 12 Practice P1(a)", r"""
Use Euler's method to find $y(0.5)$ for $y'=2x+y$, $y(0)=0$, using $n=5$ equal steps. If possible, compare with the exact value.
""", r"""
**Approach.** The step table with $h=\frac{0.5-0}{5}=0.1$ and slope $f=2x+y$.

**Table.** Each new $y$ is $y+0.1\cdot$slope, and it becomes the next row's $y$:

""" + _t + r"""

**First row in words:** at $(0,0)$ the slope is $2(0)+0=0$, so $y$ stays $0$. Second row: at $(0.1,0)$ the slope is
$0.2$, so the new $y$ is $0+0.1(0.2)=0.02$.

> **Final answer.** $y(0.5)\approx0.221020$. The exact solution is $y=2e^x-2x-2$, so $y(0.5)=0.297443$. Euler is low.
""")

# ================================================================== 5 DRILL
A(h("5 · Drill"))
A(p("Now mix it all up. Each round has one question from every area, never two of the same kind in a row, and each round "
    "is a bit harder than the last. About **35 min per round**. Short on time? Do Rounds 1–3 first."))

# ------------------------------------------------------------------ Round 1
A(h("Round 1 · warm-up", 2))
Q("Laplace", "★ Pre-tutorial 7", r"""
Solve $y''+y=3\cos2t+3$, $y(0)=0$, $y'(0)=-4$.
""", r"""
**Approach.** Laplace method.

**Transform.** $s^2Y-0-(-4)+Y=\dfrac{3s}{s^2+4}+\dfrac3s$, so
$$(s^2+1)\,Y=\frac{3s}{s^2+4}+\frac3s-4$$

**Solve for $Y$** and split it into pieces:
$$Y=\frac{3s}{(s^2+1)(s^2+4)}+\frac{3}{s(s^2+1)}-\frac{4}{s^2+1}$$
- $\dfrac{3s}{(s^2+1)(s^2+4)}=\dfrac{s}{s^2+1}-\dfrac{s}{s^2+4}$ (check: tops give $s(s^2+4)-s(s^2+1)=3s$ ✓)
- $\dfrac{3}{s(s^2+1)}=\dfrac3s-\dfrac{3s}{s^2+1}$ (cover-up gives the 3; matching $s^2$ terms gives $-3s$)

Add them up: $Y=\dfrac3s-\dfrac{2s}{s^2+1}-\dfrac{s}{s^2+4}-\dfrac{4}{s^2+1}$.

> **Final answer.** $y=3-2\cos t-4\sin t-\cos2t$

**Check.** $y(0)=3-2-1=0$ ✓. $y'(0)=-4$ ✓.
""", "LAP")

Q("Circuit", "tutorial-style", r"""
A $10\,\mathrm V$ source is switched onto a series $RC$ circuit at $t=0$ ($R=1\,\Omega$, $C=1\,\mathrm F$). The capacitor
already holds $v_C(0)=2\,\mathrm V$. Find $v_C(t)$ with Laplace.

""" + sch(r"""
V1 0,3 -> 0,0 "$10\,\mathrm{V}$"
S1 0,3 -> 3,3 "$t=0$" action=close
R1 3,3 -> 6,3 "$1\,\Omega$"
C1 6,3 -> 6,0 "$1\,\mathrm{F}$" v="$v_C$"
wire 6,0 -> 0,0
ground 0,0
#~ flow
#~ init C1 2
"""), r"""
**Approach.** One loop → KVL. Unknown $v_C$ (can't jump, starts at 2 V).

**KVL.** The loop current is the capacitor current, $i=Cv_C'$. Resistor voltage plus capacitor voltage equals the source:
$$RC\,v_C'+v_C=10\quad\Rightarrow\quad v_C'+v_C=10$$

**Transform.** $(sV-2)+V=\dfrac{10}{s}$, so
$$V=\frac{10}{s(s+1)}+\frac{2}{s+1}=\frac{10}{s}-\frac{10}{s+1}+\frac{2}{s+1}=\frac{10}{s}-\frac{8}{s+1}$$

> **Final answer.** $v_C(t)=10-8e^{-t}\ \mathrm V$

**Check with the shape:** final 10, start 2, $\tau=RC=1$: $10+(2-10)e^{-t}$ ✓.
""", "CIR")

Q("Linear system", "★ Pre-tutorial 9", r"""
Write $y''+7y'+12y=0$ as $X'=AX$ with $x_1=y$, $x_2=x_1'$, and solve.
""", r"""
**Approach.** Build $A$ from $x_1=y$, $x_2=y'$, then tr/det → $\lambda$ → $V$.

**Matrix.** $x_1'=x_2$ and $x_2'=y''=-12y-7y'=-12x_1-7x_2$:
$$A=\begin{pmatrix}0&1\\-12&-7\end{pmatrix},\qquad\text{tr}=-7,\ \det=12$$

**Eigenvalues.** $\lambda^2+7\lambda+12=0$, so $\lambda=-3,\ -4$.

**Eigenvectors.** The top row is $(0,\ 1)$, so $V=(1,\ \lambda)$: $(1,-3)$ and $(1,-4)$. (For a converted ODE it's always
$(1,\lambda)$, because $x_2$ is the derivative of $x_1$.)

> **Final answer.** $X=c_1\begin{pmatrix}1\\-3\end{pmatrix}e^{-3t}+c_2\begin{pmatrix}1\\-4\end{pmatrix}e^{-4t}$
""", "LIN")

_t, _y = euler1(lambda x, y: 1 - y, 0, 0, 0.5, 2, "1-y")
E_R1 = _y
Q("Euler", "tutorial-style", r"""
Use Euler's method with $h=0.5$ to estimate $y(1)$ for $y'=1-y$, $y(0)=0$. Compare with the exact $y=1-e^{-x}$.
""", r"""
**Approach.** Step table, slope $f=1-y$, two steps.

""" + _t + r"""

> **Final answer.** $y(1)\approx0.75$. Exact: $1-e^{-1}=0.632121$.

**Why it's high this time:** this curve bends **down**, so the straight steps overshoot it. Big $h$ = big error.
""", "EUL")

Q("First-order ODE", "★ Pre-tutorial 3", r"""
Solve $3t(y^2+1)\,dt+y(t^2+2)\,dy=0$.
""", r"""
**Approach.** Every term is (only $t$) × (only $y$), so separate.

**Separate.** Divide everything by $(y^2+1)(t^2+2)$:
$$\frac{3t}{t^2+2}\,dt+\frac{y}{y^2+1}\,dy=0$$

**Integrate.** Each one is "derivative of the bottom over the bottom" (up to a number):
$$\frac32\ln(t^2+2)+\frac12\ln(y^2+1)=C$$

**Clean up.** Multiply by 2 and combine the logs: $\ln\big[(t^2+2)^3(y^2+1)\big]=2C$.

> **Final answer.** $(t^2+2)^3\,(y^2+1)=K$
""", "ODE")

Q("Impulse", "★ Week 7 Practice P1", r"""
Evaluate (a) $\displaystyle\int_{-2}^{4}(t^3+4)\,[\delta(t)+4\delta(t-2)]\,dt$ and (b) $\displaystyle\int_{-3}^{4}t^2\,[\delta(t)+\delta(t+2.5)+\delta(t-5)]\,dt$.
""", r"""
**Approach.** Each $\delta(t-a)$ picks out the value at $t=a$, but only if $a$ is inside the limits.

**(a)** Limits $-2$ to $4$.
- $\delta(t)$ at $t=0$ (inside): $0^3+4=4$
- $4\delta(t-2)$ at $t=2$ (inside): $4(8+4)=48$

**(b)** Limits $-3$ to $4$.
- $t=0$: $0^2=0$
- $t=-2.5$ (inside): $6.25$
- $t=5$ is **outside**, so it gives 0

> **Final answer.** (a) $52$  (b) $6.25$
""", "LAP")

# ------------------------------------------------------------------ Round 2
A(h("Round 2", 2))
Q("Linear system", "★ Week 10 Practice P2", r"""
Solve $x'+3y-2x=0$, $\ y'-2x+3y=0$.
""", r"""
**Approach.** tr/det → $\lambda$ → $V$. One eigenvalue will be 0.

**Matrix.** $x'=2x-3y$ and $y'=2x-3y$:
$$A=\begin{pmatrix}2&-3\\2&-3\end{pmatrix},\qquad\text{tr}=-1,\ \det=-6+6=0$$

**Eigenvalues.** $\lambda^2+\lambda=0$, so $\lambda=0,\ -1$.

**Eigenvectors.** The top row is $(2,\ -3)$, so $V=(-3,\ \lambda-2)$.
- $\lambda=0$: $(-3,-2)$, flip the sign: $(3,2)$
- $\lambda=-1$: $(-3,-3)$, scale: $(1,1)$

> **Final answer.** $\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}3\\2\end{pmatrix}+c_2\begin{pmatrix}1\\1\end{pmatrix}e^{-t}$

**Takeaway.** $\lambda=0$ gives $e^{0t}=1$: a constant piece.
""", "LIN")

Q("Circuit", "tutorial-style", r"""
A $12\,\mathrm V$ step source drives a series $RL$ circuit with $R=4\,\Omega$ and $L=2\,\mathrm H$. The inductor already
carries $i(0)=1\,\mathrm A$. Find $i(t)$ with Laplace.

""" + sch(r"""
V1 0,3 -> 0,0 "$12u(t)\,\mathrm{V}$"
R1 0,3 -> 3,3 "$4\,\Omega$"
L1 3,3 -> 3,0 "$2\,\mathrm{H}$" i="$i$"
wire 3,0 -> 0,0
ground 0,0
"""), r"""
**Approach.** One loop → KVL. Unknown $i$ (inductor current, starts at 1 A). This time the starting value isn't 0, so
the derivative row adds a term.

**KVL.** $L\,i'+Ri=12$, so $2i'+4i=12$.

**Transform.** $2\,(sI-1)+4I=\dfrac{12}{s}$. Move the $-2$ over: $(2s+4)\,I=\dfrac{12}{s}+2$, so
$$I=\frac{6}{s(s+2)}+\frac{1}{s+2}$$

**Partial fractions.** $\dfrac{6}{s(s+2)}=\dfrac3s-\dfrac{3}{s+2}$ (cover-up: $\frac62=3$ and $\frac{6}{-2}=-3$). So
$$I=\frac3s-\frac{3}{s+2}+\frac1{s+2}=\frac3s-\frac2{s+2}$$

> **Final answer.** $i(t)=3-2e^{-2t}\ \mathrm A$

**Check with the shape:** final $\frac{12}{4}=3$, start 1, $\tau=\frac LR=0.5$: $3+(1-3)e^{-2t}$ ✓.
""", "CIR")

Q("Steps · delays", "tutorial-style", r"""
Solve $y'+y=u(t)-u(t-1)$, $\ y(0)=0$ (a 1-second pulse).
""", r"""
**Approach.** Laplace method, then the delay rule backwards on the $e^{-s}$ piece.

**Transform.** $sY+Y=\dfrac1s-\dfrac{e^{-s}}{s}$, so
$$Y=\frac{1}{s(s+1)}\big(1-e^{-s}\big)$$

**Invert the common piece once.** $\dfrac1{s(s+1)}=\dfrac1s-\dfrac1{s+1}$, so $p(t)=1-e^{-t}$.

**Add the delayed copy.** The $e^{-s}$ part is $p$ delayed by 1: $p(t-1)\,u(t-1)$.

> **Final answer.** $y=\big(1-e^{-t}\big)u(t)-\big(1-e^{-(t-1)}\big)u(t-1)$

**What it means:** $y$ rises while the pulse is on, then decays to 0 after $t=1$.
""", "LAP")

_t, _y = euler1(lambda x, y: x * x - y, 1, 0, 0.1, 6, "x^2-y")
E_P2 = _y
Q("Euler", "★ Week 12 Practice P2(a)", r"""
Use Euler's method to find $y(1.6)$ for $y'=x^2-y$, $y(1)=0$, using $n=6$ equal steps. If possible, compare with the exact value.
""", r"""
**Approach.** Step table. $h=\frac{1.6-1}{6}=0.1$, slope $f=x^2-y$. Start at $x=1$, not 0.

""" + _t + r"""

> **Final answer.** $y(1.6)\approx0.781703$. Exact ($y=x^2-2x+2-e^{1-x}$): $0.811188$.
""", "EUL")

Q("First-order ODE", "★ Pre-tutorial 4", r"""
Solve $y^3\,dt+y^2(3+3t-y)\,dy=0$ (this is the lecture's equation, already multiplied by the integrating factor $y^2$).
""", r"""
**Approach.** It's in $M\,dt+N\,dy$ form, so do the exact test, then build $F$.

**Test.** $M=y^3$ and $N=3y^2+3ty^2-y^3$. $M_y=3y^2$ and $N_t=3y^2$. Equal ✓.

**Build $F$.** $F=\int y^3\,dt=ty^3+g(y)$.

**Fix $g$.** $F_y=3ty^2+g'(y)$ has to equal $N=3y^2+3ty^2-y^3$. The $3ty^2$ cancels, so $g'=3y^2-y^3$ and $g=y^3-\frac{y^4}{4}$.

> **Final answer.** $ty^3+y^3-\dfrac{y^4}{4}=C$
""", "ODE")

Q("Convolution", "★ Week 9 Practice P2", r"""
A system has impulse response $h(t)=20e^{-2t}$ for $t\ge0$. The input is $20u(t)$ V. Find the output.
""", r"""
**Approach.** Output $=x*h$. Multiply the transforms and invert.

**Multiply.** $X=\dfrac{20}{s}$ and $H=\dfrac{20}{s+2}$, so $Y=\dfrac{400}{s(s+2)}$.

**Cover-up.** $\dfrac{400}{2}=200$ over $s$, and $\dfrac{400}{-2}=-200$ over $(s+2)$.

> **Final answer.** $y(t)=200\big(1-e^{-2t}\big)$ V

**Same with the integral:** $\int_0^t 20\cdot20e^{-2\tau}\,d\tau=200(1-e^{-2t})$ ✓.
""", "LAP")

# ------------------------------------------------------------------ Round 3
A(h("Round 3", 2))
Q("Circuit", "★ Week 9 Practice P5", r"""
Series $RLC$: $R=4\,\Omega$, $L=400\,\mathrm{mH}$, $C=100\,\mathrm{mF}$, output $v_o$ across $C$, input
$v_i=10[u(t)-u(t-0.1)]$ V, zero initial state. Find $v_o(t)$.

""" + sch(r"""
V1 0,3 -> 0,0 "$v_i$"
R1 0,3 -> 3,3 "$4\,\Omega$"
L1 3,3 -> 6,3 "$400\,\mathrm{mH}$"
C1 6,3 -> 6,0 "$100\,\mathrm{mF}$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
"""), r"""
**Approach.** One loop → KVL with unknown $v_o$ (the capacitor voltage). Then Laplace, and the pulse is a step minus a
delayed step.

**KVL.** The loop current is $i=Cv_o'$. Resistor + inductor + capacitor $=v_i$:
$$RC\,v_o'+LC\,v_o''+v_o=v_i$$
Numbers: $RC=0.4$ and $LC=0.04$. Divide by $0.04$: $v_o''+10v_o'+25v_o=25\,v_i$.

**Transform** (zero state): $(s^2+10s+25)V_o=25V_i$, and $s^2+10s+25=(s+5)^2$.

**Step response first.** For $v_i=10u(t)$: $V_o=\dfrac{250}{s(s+5)^2}$.
Repeated factor, so $\dfrac{K_1}{s}+\dfrac{K_2}{s+5}+\dfrac{K_3}{(s+5)^2}$:
- $K_1$: cover $s$, put $s=0$: $\frac{250}{25}=10$
- $K_3$: cover $(s+5)^2$, put $s=-5$: $\frac{250}{-5}=-50$
- $K_2$: plug in $s=-4$: $\frac{250}{-4}=\frac{10}{-4}+K_2-50$, so $K_2=-10$

So the response to $10u(t)$ is $g(t)=10\big(1-e^{-5t}-5te^{-5t}\big)$.

**Pulse = step minus delayed step.**

> **Final answer.** $v_o(t)=g(t)\,u(t)-g(t-0.1)\,u(t-0.1)$ with $g(t)=10\big(1-e^{-5t}-5te^{-5t}\big)$ V.

**Feel for it:** $v_o(0.1)=0.902$ V, it peaks at about $1.82$ V near $t=0.25$ s, then decays back to 0.
""", "CIR")

Q("Impulse", "★ Week 8 lecture, Example 8.3", r"""
Solve $y''+4y=\delta(t-2\pi)$, $\ y(0)=0$, $y'(0)=-2$.
""", r"""
**Approach.** Laplace method. The kick becomes $e^{-2\pi s}$.

**Transform.** $s^2Y-0-(-2)+4Y=e^{-2\pi s}$, so
$$Y=-\frac{2}{s^2+4}+e^{-2\pi s}\,\frac{1}{s^2+4}$$

**Invert.** $\dfrac{2}{s^2+4}$ is $\sin2t$, and $\dfrac{1}{s^2+4}=\dfrac12\cdot\dfrac{2}{s^2+4}$ is $\frac12\sin2t$.
Delay that second one by $2\pi$: $\frac12\sin\big(2(t-2\pi)\big)u(t-2\pi)=\frac12\sin2t\,u(t-2\pi)$, since shifting
by a whole period changes nothing.

> **Final answer.** $y=-\sin2t+\tfrac12\sin2t\;u(t-2\pi)$

So $y=-\sin2t$ before $2\pi$ and $-\frac12\sin2t$ after: the kick halves the swing.
**Check:** $y'$ jumps by $+1$ at $2\pi$ (from $-2$ to $-1$), the size of the impulse ✓.
""", "LAP")

Q("Variation of parameters", "★ Week 11 Practice P4", r"""
Use variation of parameters to solve $y''+y=\sec x$.
""", r"""
**Approach.** The $W$ formula.

**$y_1,y_2$.** $r^2+1=0$, $r=\pm j$: $y_1=\cos x$, $y_2=\sin x$.

**Wronskian.** $W=\cos x\cos x-(-\sin x)\sin x=1$.

**$u$'s** with $F=\sec x=\frac1{\cos x}$:
- $u_1'=-\sin x\sec x=-\tan x$, so $u_1=\ln|\cos x|$
- $u_2'=\cos x\sec x=1$, so $u_2=x$

> **Final answer.** $y=c_1\cos x+c_2\sin x+\cos x\,\ln|\cos x|+x\sin x$
""", "LIN")

_t2, _y2 = euler2(lambda x, y, u: 6 - 7 * u - 12 * y, 0, 0, 0, 0.1, 3, "6-7u-12y")
E_L122 = _y2
Q("Euler", "★ Week 12 lecture, Table 12.2", r"""
Use Euler's method with $\Delta t=0.1$ for $y''+7y'+12y=6$, $y(0)=0$, $y'(0)=0$. Fill the table up to $t=0.3$.
""", r"""
**Approach.** Split it with $u=y'$: $y'=u$ and $u'=y''=6-7u-12y$. Then update both from the old row.

**Table.**

""" + _t2 + r"""

**Row $t=0.1$ in words:** $y=0$, $u=0.6$. New $y=0+0.1(0.6)=0.06$. New $u=0.6+0.1\big(6-7(0.6)-12(0)\big)=0.78$.

> **Final answer.** $y(0.3)\approx0.138$ (and $u=y'\approx0.762$). Exact: $0.138652$.
""", "EUL")

Q("Second-order ODE", "★ Week 6 tutorial problem", r"""
Solve $\ddot y+y=6\cos2t$, $\ y(0)=0$, $y(\pi/2)=0$, with $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.
""", r"""
**Approach.** Plug $y_p$ in, match, then the two values.

**Plug in.** $y_p''+y_p=A-3B\cos2t-3D\sin2t=6\cos2t$. Match: $A=0$, $B=-2$, $D=0$. So $y_p=-2\cos2t$.

**Values** on $y=c_1\sin t+c_2\cos t-2\cos2t$:
- $y(0)=c_2-2=0$, so $c_2=2$
- $y(\pi/2)=c_1-2\cos\pi=c_1+2=0$, so $c_1=-2$

> **Final answer.** $y=-2\sin t+2\cos t-2\cos2t$
""", "ODE")

Q("Convolution", "★ Pre-tutorial 8", r"""
Signals $v(t)=u(t)+u(t-2)-2u(t-5)$ and $h(t)=t[u(t)-u(t-2)]$.
(a) Find the energy and power of each. (b) Find $v*h$.
""", r"""
**Approach.** (a) Energy $=\int v^2\,dt$. (b) $v$ is built from steps, so use the **step trick**: find the response to
one unit step once, then add shifted copies, one per jump of $v$.

**(a)** $v=1$ on $(0,2)$, $2$ on $(2,5)$, then 0. $E_v=1^2\cdot2+2^2\cdot3=14$.
$h=t$ on $(0,2)$: $E_h=\int_0^2t^2\,dt=\frac83$. Both have finite energy, so both have **power 0**.

**(b) Step response of $h$:** $S(t)=\int_0^t h=\frac{t^2}{2}$ for $0\le t\le2$, and $2$ after that.
$v$ jumps $+1$ at 0, $+1$ at 2 and $-2$ at 5, so $y=S(t)+S(t-2)-2S(t-5)$. Piece by piece:
- $0\le t<2$: $\frac{t^2}2$
- $2\le t<4$: $2+\frac{(t-2)^2}2$
- $4\le t<5$: $2+2=4$
- $5\le t<7$: $4-(t-5)^2$
- $t\ge7$: $4-4=0$

> **Final answer.** (a) $E_v=14$, $E_h=\frac83$, both powers 0. (b) The pieces above (0 for $t<0$).
""", "LAP")

# ------------------------------------------------------------------ Round 4
A(h("Round 4", 2))
Q("Phase portrait", "★ Week 11 Practice P1", r"""
Solve $y''-3y'+2y=0$, $y(0)=-1$, $y'(0)=0$. Then write it as $\mathbf x'=A\mathbf x$: find the eigenvalues and
eigenvectors, classify the origin, and sketch the path through $(-1,0)$.
""", r"""
**Approach.** Turn it into a system and use tr/det → $\lambda$ → $V$ for both the solution and the sketch.

**Matrix.** $x_1=y$, $x_2=y'$: $A=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$, tr $=3$, det $=2$.

**Eigenvalues.** $\lambda^2-3\lambda+2=0$, so $\lambda=1,\ 2$. Both positive → **unstable node**.

**Eigenvectors** $(1,\lambda)$: $(1,1)$ for $\lambda=1$ and $(1,2)$ for $\lambda=2$.

**Starting values.** $\mathbf x=c_1(1,1)e^t+c_2(1,2)e^{2t}$. At $t=0$: $c_1+c_2=-1$ and $c_1+2c_2=0$, so $c_2=1$, $c_1=-2$.

> **Final answer.** $y=-2e^t+e^{2t}$. Unstable node: arrows **out** on both lines.

**Sketch.** Near the origin, paths leave along the **slow** line $(1,1)$ ($\lambda=1$). Far out, the fast $e^{2t}$ mode
wins, so they bend to run parallel to $(1,2)$. The path through $(-1,0)$ first heads down-left, then swings around and
heads out along $+(1,2)$.

""" + portrait([[0, 1], [-2, 3]], [(-1, 0), (0.3, -0.25), (-0.3, 0.25), (0.2, 0.7), (-0.2, -0.7), (0.15, 0.05), (-0.15, -0.05)],
               "Unstable node: out along both lines", mark_first=True), "LIN")

Q("Circuit", "★ Week 9 lecture, Examples 9.7 and 9.9", r"""
A parallel $LRC$ circuit with $R=1\,\Omega$, $L=1.6\,\mathrm H$, $C=0.625\,\mathrm F$ and no initial energy is driven by
the current source $i(t)=1.2\cos t$. Find $V(s)$, then $v(t)$.

""" + sch(r"""
I1 0,0 -> 0,3 "$1.2\cos t$"
wire 0,3 -> 9,3
R1 3,3 -> 3,0 "$1\,\Omega$"
L1 6,3 -> 6,0 "$1.6\,\mathrm{H}$"
C1 9,3 -> 9,0 "$0.625\,\mathrm{F}$" v="$v$"
wire 9,0 -> 0,0
ground 0,0
"""), r"""
**Approach.** Side by side → KCL at the top node, unknown $v$. Then Laplace. The bottom ends up with two quadratics,
so use $\frac{As+B}{\dots}+\frac{Cs+D}{\dots}$ and complete the square.

**KCL.** The three currents leaving the top node add to the source:
$$\frac vR+\frac1L\int_0^tv\,d\tau+C\frac{dv}{dt}=i(t)$$

**Transform** (the integral row on the sheet divides by $s$; no initial energy):
$$V\left(\frac1R+\frac1{Ls}+Cs\right)=\frac{1.2s}{s^2+1}$$
Multiply by $s$ and divide by $C=0.625$: $V\,(s^2+1.6s+1)=\dfrac{1.92\,s^2}{s^2+1}$, so
$$V(s)=\frac{1.92\,s^2}{(s^2+1)(s^2+1.6s+1)}=\frac{As+B}{s^2+1}+\frac{Cs+D}{s^2+1.6s+1}$$

**Match.** $1.92s^2=(As+B)(s^2+1.6s+1)+(Cs+D)(s^2+1)$:
- $s^3$: $A+C=0$
- $s^2$: $1.6A+B+D=1.92$
- $s^1$: $A+1.6B+C=0$, and since $A+C=0$, $B=0$
- $s^0$: $B+D=0$, so $D=0$

Then $1.6A=1.92$ gives $A=1.2$ and $C=-1.2$:
$$V=\frac{1.2s}{s^2+1}-\frac{1.2s}{s^2+1.6s+1}$$

**Complete the square.** $s^2+1.6s+1=(s+0.8)^2+0.6^2$. Make the top look like the sheet:
$1.2s=1.2(s+0.8)-0.96=1.2(s+0.8)-1.6(0.6)$. So
$$\frac{1.2s}{(s+0.8)^2+0.6^2}=1.2\,\frac{s+0.8}{(s+0.8)^2+0.6^2}-1.6\,\frac{0.6}{(s+0.8)^2+0.6^2}$$

> **Final answer.** $v(t)=1.2\cos t+e^{-0.8t}\big(1.6\sin0.6t-1.2\cos0.6t\big)$ V

The lecture writes the same thing as $1.2\cos t+2e^{-0.8t}\cos(0.6t-126.87^\circ)$.
**Check:** $v(0)=1.2-1.2=0$ ✓ (no initial energy). The $\cos t$ part stays forever; the $e^{-0.8t}$ part dies out.
""", "CIR")

Q("Steps · delays", "★ Week 8 lecture, Example 8.2", r"""
Solve $y''+4y=f(t)$, $y(0)=y'(0)=0$, where $f(t)=1$ for $0<t<1$, $-1$ for $1<t<2$, and $0$ after.
""", r"""
**Approach.** Write $f$ from its jumps, then Laplace. Invert the common piece once and add delayed copies.

**Jumps.** $+1$ at 0, $-2$ at 1 (from 1 down to $-1$), $+1$ at 2 (from $-1$ up to 0):
$$f=u(t)-2u(t-1)+u(t-2)$$

**Transform.** $(s^2+4)\,Y=\dfrac1s\big(1-2e^{-s}+e^{-2s}\big)$, so $Y=P(s)\big(1-2e^{-s}+e^{-2s}\big)$ with $P=\dfrac{1}{s(s^2+4)}$.

**Invert $P$.** $\dfrac{1}{s(s^2+4)}=\dfrac{1/4}{s}-\dfrac{(1/4)\,s}{s^2+4}$, so $p(t)=\frac14(1-\cos2t)$.

> **Final answer.** $y=\tfrac14(1-\cos2t)\,u(t)-\tfrac12\big(1-\cos2(t-1)\big)u(t-1)+\tfrac14\big(1-\cos2(t-2)\big)u(t-2)$
""", "LAP")

_t, _y = euler1(lambda x, y: (x - y) / (x + y), 3, 2, -0.4, 5, "\\frac{x-y}{x+y}")
E_P4 = _y
Q("Euler", "★ Week 12 Practice P4(a)", r"""
Use Euler's method to find $y(1)$ for $y'=\dfrac{x-y}{x+y}$, $y(3)=2$, using $n=5$ equal steps. If possible, compare with the exact value.
""", r"""
**Approach.** Step table, but going **backwards** from $x=3$ to $x=1$, so $h=\frac{1-3}{5}=-0.4$ (negative!).

""" + _t + r"""

**First row in words:** slope at $(3,2)$ is $\frac{3-2}{3+2}=0.2$. New $y=2+(-0.4)(0.2)=1.92$.

> **Final answer.** $y(1)\approx1.882374$. Exact (from $y^2+2xy-x^2=7$): $y(1)=2$.
""", "EUL")

Q("First-order ODE", "tutorial-style", r"""
Solve $y'+\dfrac2t\,y=t$, $\ y(1)=1$.
""", r"""
**Approach.** It's $y'+a(t)y=f(t)$ with $a=\frac2t$, so integrating factor.

**$\mu$.** $e^{\int\frac2t\,dt}=e^{2\ln t}=t^2$.

**Multiply.** $(t^2y)'=t^2\cdot t=t^3$, so $t^2y=\frac{t^4}{4}+C$.

**Starting value.** $t=1$, $y=1$: $1=\frac14+C$, so $C=\frac34$.

> **Final answer.** $y=\dfrac{t^2}{4}+\dfrac{3}{4t^2}$
""", "ODE")

Q("Laplace", "tutorial-style", r"""
$F(s)=\dfrac{2s+3}{s(s+1)}$. Find $f(0^+)$ and $f(\infty)$ without inverting.
""", r"""
**Approach.** The sheet's initial and final value theorems: $f(0^+)=\lim_{s\to\infty}sF(s)$ and
$f(\infty)=\lim_{s\to0}sF(s)$.

**Multiply by $s$.** $sF=\dfrac{2s+3}{s+1}$.
- $s\to\infty$: the top and bottom are both "about $s$", so it goes to $\frac{2s}{s}=2$.
- $s\to0$: $\frac{3}{1}=3$.

> **Final answer.** $f(0^+)=2$ and $f(\infty)=3$

**Check.** Cover-up gives $f=3-e^{-t}$: starts at 2, ends at 3 ✓.
**Careful:** the final value only works if $sF$ has no poles on or right of the imaginary axis (no $s^2+1$, no $s-2$).
""", "LAP")

# ------------------------------------------------------------------ Round 5
A(h("Round 5 · exam size", 2))
Q("Circuit", "★ Week 9 Practice P6", r"""
A current source $i_g$ has a $20\,\Omega$ resistor across it, then a $5\,\Omega$ resistor in series with a
$25\,\mathrm{mH}$ inductor. $i_g=10\,\mu\mathrm A$ for $0\le t<1$ ms, $-5\,\mu\mathrm A$ for $1\le t<4$ ms, and 0 after.
Find $i_o$ (through the $5\,\Omega$) and $v_o$ (across $L$). No initial energy.

""" + sch(r"""
I1 0,0 -> 0,3 "$i_g$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$20\,\Omega$"
R2 3,3 -> 6,3 "$5\,\Omega$" i="$i_o$"
L1 6,3 -> 6,0 "$25\,\mathrm{mH}$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
"""), r"""
**Approach.** Get one equation for $i_o$ (the inductor current), solve it for a unit step, then build the answer from
the jumps of $i_g$.

**The equation.** The $20\,\Omega$ and the $5\,\Omega+L$ branch share the same top voltage. KCL: the $20\,\Omega$ gets
$i_g-i_o$. So
$$20\,(i_g-i_o)=5\,i_o+0.025\,i_o'\quad\Rightarrow\quad i_o'+1000\,i_o=800\,i_g$$

**Unit-step response.** For $i_g=u(t)$: $I_o=\dfrac{800}{s(s+1000)}=\dfrac{0.8}{s}-\dfrac{0.8}{s+1000}$, so the response is $0.8\,r(t)$
with $r(t)=1-e^{-1000t}$.

**Jumps of $i_g$** (in µA): $+10$ at 0, $-15$ at 1 ms, $+5$ at 4 ms. Each jump adds a shifted copy:

> **Final answer.**
> $$i_o=8\,r(t)u(t)-12\,r(t-0.001)u(t-0.001)+4\,r(t-0.004)u(t-0.004)\ \mu\mathrm A$$
> $$v_o=L\,i_o'=200e^{-1000t}u(t)-300e^{-1000(t-0.001)}u(t-0.001)+100e^{-1000(t-0.004)}u(t-0.004)\ \mu\mathrm V$$

**Check.** $i_o$ never jumps (inductor current) ✓. $v_o$ does jump at 1 ms and 4 ms (inductor voltage can) ✓.
""", "CIR")

Q("Phase portrait", "★ Week 11 Practice P5", r"""
$x'+x+2y'+3y=0$, $\ x'-2x+5y'=0$. Write it as $\mathbf z'=A\mathbf z$, solve, classify the origin and give the turning direction.
""", r"""
**Approach.** Both equations have both derivatives, so first solve for $x'$ and $y'$ (like two equations in two unknowns).
Then the usual recipe, complex case.

**Solve for $x',y'$.** Put the derivatives on the left and the rest on the right, as matrices:
$$\begin{pmatrix}1&2\\1&5\end{pmatrix}\begin{pmatrix}x'\\y'\end{pmatrix}=\begin{pmatrix}-1&-3\\2&0\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}$$
The inverse of $\begin{pmatrix}1&2\\1&5\end{pmatrix}$ is $\frac13\begin{pmatrix}5&-2\\-1&1\end{pmatrix}$ (swap, flip signs, divide by det $=3$). Multiply:
$$A=\frac13\begin{pmatrix}5&-2\\-1&1\end{pmatrix}\begin{pmatrix}-1&-3\\2&0\end{pmatrix}=\begin{pmatrix}-3&-5\\1&1\end{pmatrix}$$

**Eigenvalues.** tr $=-2$, det $=-3+5=2$: $\lambda^2+2\lambda+2=0$, so $\lambda=-1\pm j$. → **stable spiral**.

**Direction.** First column $(-3,\ 1)$: the second entry is positive → **counter-clockwise**.

**Eigenvector** for $\lambda=-1+j$: top row $(-3,-5)$, so $V=(-5,\ \lambda+3)=(-5,\ 2+j)$. Times $\cos t+j\sin t$:
- top: real $-5\cos t$, imaginary $-5\sin t$
- bottom ($p=2$, $q=1$): real $2\cos t-\sin t$, imaginary $2\sin t+\cos t$

> **Final answer.**
> $$\mathbf z=e^{-t}\left[c_1\begin{pmatrix}-5\cos t\\2\cos t-\sin t\end{pmatrix}+c_2\begin{pmatrix}-5\sin t\\\cos t+2\sin t\end{pmatrix}\right]$$
> Stable spiral, counter-clockwise.

""" + portrait([[-3, -5], [1, 1]], [(2.8, 0), (-2.8, 0)], "Stable spiral: counter-clockwise into the origin"), "LIN")

Q("Laplace", "★ Week 8 Practice P5", r"""
Solve $y''-2y'+y=12t$, $\ y(0)=4$, $y'(0)=1$.
""", r"""
**Approach.** Laplace method. The bottom will have $s^2$ and $(s-1)^2$, both repeated.

**Transform.** $s^2Y-4s-1-2(sY-4)+Y=\dfrac{12}{s^2}$, so
$$(s-1)^2\,Y=\frac{12}{s^2}+4s-7\quad\Rightarrow\quad Y=\frac{12}{s^2(s-1)^2}+\frac{4s-7}{(s-1)^2}$$

**Second piece.** Write the top in $(s-1)$: $4s-7=4(s-1)-3$, so $\dfrac{4}{s-1}-\dfrac{3}{(s-1)^2}$.

**First piece.** $\dfrac{12}{s^2(s-1)^2}=\dfrac{a}{s}+\dfrac{b}{s^2}+\dfrac{c}{s-1}+\dfrac{d}{(s-1)^2}$.
- $b$: cover $s^2$, put $s=0$: $\frac{12}{1}=12$
- $d$: cover $(s-1)^2$, put $s=1$: $\frac{12}{1}=12$
- $a$ and $c$: the top has no $s^3$, so $a+c=0$, i.e. $c=-a$. Then plug in an easy value, $s=2$: the left side is
  $\frac{12}{4\cdot1}=3$, the right side is $\frac a2+\frac{12}{4}+c+12=-\frac a2+15$. So $a=24$ and $c=-24$.

**Add up.** $Y=\dfrac{24}{s}+\dfrac{12}{s^2}-\dfrac{20}{s-1}+\dfrac{9}{(s-1)^2}$.

> **Final answer.** $y=24+12t-20e^t+9te^t$

**Check.** $y(0)=24-20=4$ ✓, $y'(0)=12-20+9=1$ ✓.
""", "LAP")

_t2, _y2 = euler2(lambda x, y, v: x + y, 0, 0, 0, 0.2, 5, "x+y")
E_P6 = _y2
Q("Euler", "★ Week 12 Practice P6", r"""
A second-order initial value problem can be written as two first-order equations by setting $v=y'$. Devise an Euler
procedure that advances both $y$ and $v$ from $x$ to $x+h$. Apply it to $y''=x+y$, $y(0)=0$, $y'(0)=0$, to approximate
$y(1)$. State your chosen step size and compare with the exact solution.
""", r"""
**Approach.** Split with $v=y'$: $y'=v$ and $v'=x+y$. Update both from the old row. Choose $h=0.2$ (5 steps).

**Procedure.** $y_{\text{new}}=y+h\,v$ and $v_{\text{new}}=v+h\,(x+y)$.

""" + _t2.replace("$u$", "$v$").replace("u=u+", "v=v+").replace("+0.2u", "+0.2v") + r"""

> **Final answer.** With $h=0.2$: $y(1)\approx0.08032$. Exact: $y=\sinh x-x$, so $y(1)=0.175201$.

**Why so far off:** $y$ starts flat and only slowly picks up, and Euler always uses the slope from the start of the step,
so it lags. With $h=0.1$ it gives $0.1225$: closer, but Euler converges slowly.
""", "EUL")

Q("Second-order ODE", "tutorial-style (reduction of order)", r"""
$y_1=x$ solves $x^2y''-2xy'+2y=0$. Use reduction of order ($y=vx$) to find a second solution.
""", r"""
**Approach.** Reduction of order: put $y=v\,y_1$ into the ODE. Everything with plain $v$ cancels, leaving an equation in
$v'$ only.

**Derivatives.** $y=vx$, $y'=v'x+v$, $y''=v''x+2v'$.

**Plug in.**
$$x^2(v''x+2v')-2x(v'x+v)+2vx=x^3v''+2x^2v'-2x^2v'-2xv+2xv=x^3v''$$
So $x^3v''=0$, which means $v''=0$.

**Pick the simplest new one.** $v=x$ works, so $y_2=vx=x^2$.

> **Final answer.** $y_2=x^2$, and $y=c_1x+c_2x^2$.
""", "ODE")

Q("Variation of parameters", "★ Week 11 lecture (repeated root)", r"""
Use variation of parameters for $y''+4y'+4y=\dfrac{e^{-2t}}{t^2}$, $t>0$.
""", r"""
**Approach.** The $W$ formula, with a repeated root.

**$y_1,y_2$.** $r^2+4r+4=(r+2)^2$: repeated $r=-2$, so $y_1=e^{-2t}$, $y_2=te^{-2t}$.

**Wronskian.** $y_2'=e^{-2t}-2te^{-2t}$.
$W=e^{-2t}(e^{-2t}-2te^{-2t})-(-2e^{-2t})(te^{-2t})=e^{-4t}$.

**$u$'s** with $F=\frac{e^{-2t}}{t^2}$:
- $u_1'=-\dfrac{te^{-2t}\cdot e^{-2t}/t^2}{e^{-4t}}=-\dfrac1t$, so $u_1=-\ln t$
- $u_2'=\dfrac{e^{-2t}\cdot e^{-2t}/t^2}{e^{-4t}}=\dfrac1{t^2}$, so $u_2=-\dfrac1t$

**$y_p$.** $-e^{-2t}\ln t+\left(-\frac1t\right)te^{-2t}=-e^{-2t}\ln t-e^{-2t}$. The $-e^{-2t}$ joins $c_1e^{-2t}$.

> **Final answer.** $y=c_1e^{-2t}+c_2te^{-2t}-e^{-2t}\ln t$
""", "LIN")

Q("Convolution", "★ Week 9 Practice P3", r"""
Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s^2(s+1)^2}\right\}$.
""", r"""
**Approach.** Two factors: $\frac1{s^2}\to t$ and $\frac1{(s+1)^2}\to te^{-t}$. Convolve them.

**Integral.** Put the simple one ($t$) on the $t-\tau$ side:
$$\int_0^t(t-\tau)\,\tau e^{-\tau}\,d\tau=t\int_0^t\tau e^{-\tau}d\tau-\int_0^t\tau^2e^{-\tau}d\tau$$
By parts: $\int_0^t\tau e^{-\tau}d\tau=1-(t+1)e^{-t}$ and $\int_0^t\tau^2e^{-\tau}d\tau=2-(t^2+2t+2)e^{-t}$.

**Combine.** $t-t(t+1)e^{-t}-2+(t^2+2t+2)e^{-t}=t-2+(t+2)e^{-t}$.

> **Final answer.** $t-2+(t+2)e^{-t}$

**Check.** At $t=0$: $-2+2=0$ ✓ (a convolution always starts at 0).
""", "LAP")

# ================================================================== end
A(h("Before the exam"))
A(ul([
    "**Last 30 minutes:** redo one question of each kind without peeking: Q6 (circuit), Q7 (delay), Q10 (two pulses), "
    "Q12 (complex eigenvalues), Q15 (variation of parameters), Q20 (Euler).",
    "**Memorize** (not on the sheet): plain sin/cos; $V=(b,\\ \\lambda-a)$; the $W$ formula; Euler's update; "
    "“$v_C$ and $i_L$ can't jump, C = open and L = wire before the switch”.",
    "**If a question looks new**, it's still one of the methods in the table at the top. Name the row first, then do it.",
]))


# ================================================================== checks
def check():
    t, s, x = sp.symbols("t s x", positive=True)
    y = sp.Function("y")

    def ivp(lhs, rhs, ics, sol, var=t):
        assert sp.simplify(lhs(sol) - rhs) == 0, (lhs(sol), rhs)
        for (k, val) in ics:
            got = sol.subs(var, k) if not isinstance(val, tuple) else sp.diff(sol, var).subs(var, k)
            want = val if not isinstance(val, tuple) else val[0]
            assert sp.simplify(got - want) == 0, (sol, k, got, want)

    D = lambda f, k=1, v=t: sp.diff(f, v, k)  # noqa: E731
    E = sp.exp
    # Laplace foundations
    ivp(lambda f: D(f, 2) - 4 * D(f) + 3 * f, 0, [(0, 3), (0, (5,))], 2 * E(t) + E(3 * t))
    ivp(lambda f: D(f, 2) + 9 * f, 20 * E(-t), [(0, 0), (0, (1,))], 2 * E(-t) - 2 * sp.cos(3 * t) + sp.sin(3 * t))
    ivp(lambda f: D(f, 2) + f, 3 * sp.cos(2 * t) + 3, [(0, 0), (0, (-4,))],
        3 - 2 * sp.cos(t) - 4 * sp.sin(t) - sp.cos(2 * t))
    ivp(lambda f: D(f, 2) - 2 * D(f) + f, 12 * t, [(0, 4), (0, (1,))], 24 + 12 * t - 20 * E(t) + 9 * t * E(t))
    # circuits
    ivp(lambda f: 2 * D(f) + 10 * f, 100, [(0, 0)], 10 * (1 - E(-5 * t)))
    ivp(lambda f: sp.Rational(8, 1000) * D(f) + 4 * f, 0, [(0, 4)], 4 * E(-500 * t))
    iL = 24 - 32 * E(-20000 * t) + 8 * E(-80000 * t)
    ivp(lambda f: D(f, 2) + 10 ** 5 * D(f) + sp.Rational(16, 10) * 10 ** 9 * f, 24 * sp.Rational(16, 10) * 10 ** 9,
        [(0, 0), (0, (0,))], iL)
    assert abs(1 / (400 * 25e-9) - 1e5) < 1e-6 and abs(1 / (25e-3 * 25e-9) - 1.6e9) < 1
    ivp(lambda f: D(f) + f, 10, [(0, 2)], 10 - 8 * E(-t))
    ivp(lambda f: 2 * D(f) + 4 * f, 12, [(0, 1)], 3 - 2 * E(-2 * t))
    g = 10 * (1 - E(-5 * t) - 5 * t * E(-5 * t))
    ivp(lambda f: D(f, 2) + 10 * D(f) + 25 * f, 250, [(0, 0), (0, (0,))], g)
    vo = lambda tt: float(g.subs(t, tt)) - (float(g.subs(t, tt - 0.1)) if tt > 0.1 else 0)  # noqa: E731
    assert abs(vo(0.1) - 0.902) < 1e-3 and abs(max(vo(k / 1000) for k in range(1, 600)) - 1.82) < 0.01
    v = sp.Rational(6, 5) * sp.cos(t) + E(-sp.Rational(4, 5) * t) * (sp.Rational(8, 5) * sp.sin(sp.Rational(3, 5) * t)
                                                       - sp.Rational(6, 5) * sp.cos(sp.Rational(3, 5) * t))
    Vs = sp.Rational(192, 100) * s ** 2 / ((s ** 2 + 1) * (s ** 2 + sp.Rational(8, 5) * s + 1))
    assert sp.simplify(sp.laplace_transform(v, t, s, noconds=True) - Vs) == 0
    assert abs(2 * math.cos(math.radians(-126.87)) + 1.2) < 1e-3
    r = 0.8 * (1 - E(-1000 * t))
    ivp(lambda f: D(f) + 1000 * f, 800, [(0, 0)], r)
    # delays, impulses, convolution
    assert sp.simplify(sp.laplace_transform(t * sp.Heaviside(t - 2), t, s, noconds=True) - (2 * s + 1) * E(-2 * s) / s ** 2) == 0
    assert sp.simplify(sp.inverse_laplace_transform(E(-2 * s) / (s * (s + 1)), s, t)
                       - (1 - E(-(t - 2))) * sp.Heaviside(t - 2)) == 0
    assert sp.simplify(sp.inverse_laplace_transform(6 * E(-2 * s) / (s + 2) ** 2, s, t)
                       - 6 * (t - 2) * E(-2 * (t - 2)) * sp.Heaviside(t - 2)) == 0
    tau = sp.symbols("tau", positive=True)
    assert sp.simplify(sp.integrate(E(2 * tau) * E(-2 * (t - tau)), (tau, 0, t)) - sp.sinh(2 * t) / 2) == 0
    assert sp.simplify(sp.integrate((t - tau) * tau * E(-tau), (tau, 0, t)) - (t - 2 + (t + 2) * E(-t))) == 0
    w = sp.Symbol("w", real=True)
    assert sp.integrate((w ** 3 + 4) * (sp.DiracDelta(w) + 4 * sp.DiracDelta(w - 2)), (w, -2, 4)) == 52
    assert sp.integrate(w ** 2 * (sp.DiracDelta(w) + sp.DiracDelta(w + sp.Rational(5, 2))
                                  + sp.DiracDelta(w - 5)), (w, -3, 4)) == sp.Rational(25, 4)
    yy = -sp.sin(2 * t) + sp.sin(2 * t) / 2 * sp.Heaviside(t - 2 * sp.pi)
    Y = sp.laplace_transform(yy, t, s, noconds=True)
    assert sp.simplify(s ** 2 * Y + 2 + 4 * Y - E(-2 * sp.pi * s)) == 0
    p_ = (1 - sp.cos(2 * t)) / 4
    ivp(lambda f: D(f, 2) + 4 * f, 1, [(0, 0), (0, (0,))], p_)
    ivp(lambda f: D(f) + f, 1, [(0, 0)], 1 - E(-t))
    Fs = (2 * s + 3) / (s * (s + 1))
    assert sp.limit(s * Fs, s, sp.oo) == 2 and sp.limit(s * Fs, s, 0) == 3
    # pre-tutorial 8 pieces
    S = lambda a: sp.Piecewise((0, a < 0), (a ** 2 / 2, a < 2), (2, True))  # noqa: E731
    yv = lambda tt: S(tt) + S(tt - 2) - 2 * S(tt - 5)  # noqa: E731
    for tt, want in [(1, sp.Rational(1, 2)), (3, sp.Rational(5, 2)), (4.5, 4), (6, 3), (8, 0)]:
        assert abs(float(yv(sp.nsimplify(tt))) - float(want)) < 1e-9
    # linear systems
    M = sp.Matrix
    for Amat, sol in [
        (M([[-5, 4], [1, -2]]), M([-E(-t) + 4 * E(-6 * t), -E(-t) - E(-6 * t)])),
        (M([[2, -3], [2, -3]]), M([3, 2]) + M([1, 1]) * E(-t)),
        (M([[-1, 5], [-4, -5]]), E(-3 * t) * M([5 * sp.cos(4 * t), -2 * sp.cos(4 * t) - 4 * sp.sin(4 * t)])),
        (M([[-1, 5], [-4, -5]]), E(-3 * t) * M([5 * sp.sin(4 * t), 4 * sp.cos(4 * t) - 2 * sp.sin(4 * t)])),
        (M([[-3, -5], [1, 1]]), E(-t) * M([-5 * sp.cos(t), 2 * sp.cos(t) - sp.sin(t)])),
        (M([[-3, -5], [1, 1]]), E(-t) * M([-5 * sp.sin(t), sp.cos(t) + 2 * sp.sin(t)])),
        (M([[0, 1], [-2, 3]]), M([-2 * E(t) + E(2 * t), -2 * E(t) + 2 * E(2 * t)])),
        (M([[1, 1], [1, -1]]), M([1, sp.sqrt(2) - 1]) * E(sp.sqrt(2) * t)),
        (M([[0, 1], [-12, -7]]), M([1, -4]) * E(-4 * t)),
    ]:
        assert sp.simplify(sol.diff(t) - Amat * sol) == sp.zeros(2, 1), Amat
    assert M([[1, 2], [1, 5]]).inv() * M([[-1, -3], [2, 0]]) == M([[-3, -5], [1, 1]])
    # variation of parameters / second order
    assert sp.simplify(D(x * E(x) / 2, 2, x) - x * E(x) / 2 - E(x)) == 0
    yp = sp.cos(x) * sp.log(sp.cos(x)) + x * sp.sin(x)
    assert sp.simplify(D(yp, 2, x) + yp - 1 / sp.cos(x)) == 0
    yp = -E(-2 * t) * sp.log(t)
    assert sp.simplify(D(yp, 2) + 4 * D(yp) + 4 * yp - E(-2 * t) / t ** 2) == 0
    ivp(lambda f: D(f, 2) + f, 6 * sp.cos(t) ** 2, [(0, 0), (sp.pi / 2, 0)],
        3 - 4 * sp.sin(t) - 2 * sp.cos(t) - sp.cos(2 * t))
    ivp(lambda f: D(f, 2) + f, 6 * sp.cos(2 * t), [(0, 0), (sp.pi / 2, 0)],
        -2 * sp.sin(t) + 2 * sp.cos(t) - 2 * sp.cos(2 * t))
    assert sp.simplify(x ** 2 * D(x ** 2, 2, x) - 2 * x * D(x ** 2, 1, x) + 2 * x ** 2) == 0
    # first order
    ivp(lambda f: D(f) + 10 * f / (2 * t + 5), 10, [(0, 0)],
        sp.Rational(5, 6) * (2 * t + 5) - 5 ** 7 / (6 * (2 * t + 5) ** 5))
    ivp(lambda f: D(f) + 2 * f / t, t, [(1, 1)], t ** 2 / 4 + 3 / (4 * t ** 2))
    ivp(lambda f: D(f) + t / f, 0, [(1, 2)], sp.sqrt(5 - t ** 2))
    yy = sp.Symbol("yy")
    for Mf, Nf, F in [(2 * t * yy + 3 * t ** 2, t ** 2, t ** 2 * yy + t ** 3),
                      (yy ** 3, yy ** 2 * (3 + 3 * t - yy), t * yy ** 3 + yy ** 3 - yy ** 4 / 4)]:
        assert sp.simplify(sp.diff(F, t) - Mf) == 0 and sp.simplify(sp.diff(F, yy) - Nf) == 0
    F = (t ** 2 + 2) ** 3 * (yy ** 2 + 1)   # separable PT3(b): F_t / F_y proportional to M / N
    assert sp.simplify(sp.diff(F, t) * yy * (t ** 2 + 2) - sp.diff(F, yy) * 3 * t * (yy ** 2 + 1)) == 0
    # Euler values
    assert abs(E_P1 - 0.22102) < 1e-6 and abs(E_R1 - 0.75) < 1e-12 and abs(E_P2 - 0.781703) < 1e-6
    assert abs(E_L122 - 0.138) < 1e-9 and abs(E_P4 - 1.882374) < 1e-6 and abs(E_P6 - 0.08032) < 1e-9
    _, y01 = euler2(lambda x_, y_, v_: x_ + y_, 0, 0, 0, 0.1, 10, "x+y")
    assert abs(y01 - 0.1225) < 1e-4, y01
    # interleaving: no two drill questions of the same area in a row
    for (n1, a1), (n2, a2) in zip(AREAS, AREAS[1:]):
        assert a1 != a2, (n1, n2, a1)
    # every drawing parses and connects
    for src in SCHEMATICS:
        req = urllib.request.Request(BASE + "schematics/check", data=json.dumps({"source": src}).encode(),
                                     headers={"Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req))
        assert not r["errors"], (r["errors"], src)
    print("checks ok:", n, "questions,", len(SCHEMATICS), "circuits")


check()

for _b in B:
    if _b.get("text"):
        _b["text"] = display_math(_b["text"])

if __name__ == "__main__":
    publish("practice", TITLE, B)
