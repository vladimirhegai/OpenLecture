"""Build and publish the overhauled ELEC 231 Final Study Guide.

Styled after End of day review (1):
- Draggable Formula sheet button enabled in the toolbar
- Equations up front, 2-sentence crystal-clear explanations, 1 worked example per method
- Each major area has Foundations -> Foundations Practice -> Extra Topics -> Extra Practice
- Covers:
    1. Laplace Transforms: Foundations (A-D) + Extra (E-I: Steps/delays, Impulses, ODEs w/ switches & kicks, Four more rules & circuits, Convolution)
    2. Linear Systems: Foundations (A-D) + Extra (E-F: Complex/repeated/zero eigenvalues, Variation of parameters)
    3. Numerical Methods: Euler & Second-Order Runge-Kutta (Forward Euler, Modified Euler, Midpoint, systems, error scaling)

Run:
    .\\.venv\\Scripts\\python.exe scripts/notes231/final_study_guide.py
"""

from __future__ import annotations

import uuid
from pathlib import Path

from open_lecture.config import Settings
from open_lecture.schemas import DocumentEdit
from open_lecture.workspace import Workspace

COURSE_ID = "206af2a6-c1f1-4700-ac44-5eba708c676b"
FINAL_GUIDE_ID = "f3002276-03ae-4e21-b73e-fc859664735c"


def S(explanation: str, latex: str = "") -> dict:
    return {"explanation": explanation, "latex": latex}


class Builder:
    def __init__(self, prefix: str = "sec") -> None:
        self.prefix = prefix
        self.blocks: list[dict] = []

    def _add(self, kind: str, **kw) -> None:
        idx = len(self.blocks)
        bid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"elec231/final-guide-v3/{self.prefix}/{idx}"))
        self.blocks.append({"type": kind, "id": bid, "citations": [], **kw})

    def H1(self, text: str) -> None:
        self._add("heading", level=1, text=text)

    def H2(self, text: str) -> None:
        self._add("heading", level=2, text=text)

    def H3(self, text: str) -> None:
        self._add("heading", level=3, text=text)

    def H4(self, text: str) -> None:
        self._add("heading", level=4, text=text)

    def P(self, text: str) -> None:
        self._add("paragraph", text=text.strip())

    def E(self, latex: str) -> None:
        self._add("equation", latex=latex.strip(), display=True)

    def CALL(self, text: str, tone: str = "info") -> None:
        self._add("callout", text=text.strip(), tone=tone)

    def UL(self, items: list[str]) -> None:
        self._add("list", items=items, ordered=False)

    def OL(self, items: list[str]) -> None:
        self._add("list", items=items, ordered=True)

    def T(self, columns: list[str], rows: list[list[str]]) -> None:
        self._add("table", columns=columns, rows=[[str(c) for c in r] for r in rows])

    def EX(self, title: str, prompt: str, steps: list[dict], answer: str) -> None:
        self._add("worked_example", title=title, prompt=prompt.strip(), steps=steps, answer=answer.strip())

    def PR(
        self,
        title: str,
        prompt: str,
        steps: list[dict],
        answer: str,
        difficulty: str = "intermediate",
    ) -> None:
        self._add(
            "practice_problem",
            title=title,
            prompt=prompt.strip(),
            steps=steps,
            answer=answer.strip(),
            difficulty=difficulty,
            origin="original",
        )


def build_laplace() -> list[dict]:
    b = Builder("laplace")
    b.H2("E · Laplace transforms (Foundations + Extra E–I)")

    b.CALL(
        "**Formula sheet & where to spend time:** Click **Formula sheet** in the toolbar to open the draggable Laplace table.\n"
        "- **Foundations (LA–LD):** Table both ways, $s$-shift & completing the square, partial fractions, IVPs.\n"
        "- **Extra (LE–LI):** Spend most time on **LE (Steps/delays)**, **LG (ODEs with switches & kicks)**, and **LI (Convolution)**; keep **LF (Impulses)** and **LH (Four rules & RLC)** quick using the sheet.",
        tone="tip",
    )

    b.H3("Foundations · LA–LD")

    b.H4("LA · Go both ways with the table")

    b.P(
        "To transform, match each term in time to a row and keep its coefficient outside. "
        "To invert, split the numerator and adjust the constant on top to match a row."
    )

    b.T(
        ["Time (for $t \\ge 0$)", "Transform $G(s)$"],
        [
            ["$u(t),\\; t,\\; t^n$", "$\\dfrac{1}{s},\\; \\dfrac{1}{s^2},\\; \\dfrac{n!}{s^{n+1}}$"],
            ["$e^{-\\alpha t}u(t)$", "$\\dfrac{1}{s+\\alpha}$"],
            ["$\\cos(\\omega t)u(t)$", "$\\dfrac{s}{s^2+\\omega^2}$"],
            ["$\\sin(\\omega t)u(t)$", "$\\dfrac{\\omega}{s^2+\\omega^2}$"],
        ],
    )

    b.EX(
        "Example L1 · Invert a mixed numerator",
        r"Find $\mathcal{L}^{-1}\!\left\{\dfrac{3s+8}{s^2+16}\right\}$.",
        [
            S("**Split the top.** The $s$ term gives cosine; the constant gives sine after matching $\\omega = 4$ on top.", r"\frac{3s+8}{s^2+16} = 3\frac{s}{s^2+4^2} + 2\frac{4}{s^2+4^2}"),
            S("**Read the table.** Invert each piece.", r"3\cos(4t) + 2\sin(4t)"),
        ],
        r"$3\cos(4t) + 2\sin(4t)$ (for $t \ge 0$).",
    )

    b.H4("LB · Exponential shift in s & completing the square")

    b.E(r"\mathcal{L}\{e^{at}f(t)\} = F(s-a), \qquad \mathcal{L}\{e^{-\alpha t}f(t)\} = F(s+\alpha)")

    b.P(
        "Multiplying by $e^{at}$ replaces **every** $s$ in $F(s)$ with $s-a$, including in the numerator. "
        "Going backward on an irreducible quadratic, complete the square first and rewrite the top in terms of $(s+\\alpha)$."
    )

    b.EX(
        "Example L2 · Complete the square and match the shift",
        r"Invert $\dfrac{2s+10}{s^2+4s+13}$.",
        [
            S("**Complete the square.** Half of 4 is 2, and $13 - 2^2 = 9 = 3^2$.", r"s^2+4s+13 = (s+2)^2 + 3^2"),
            S("**Rewrite the top in $(s+2)$.** Pull $2(s+2)$ out of $2s+10$, leaving $+6 = 2\\cdot 3$.", r"\frac{2(s+2) + 2(3)}{(s+2)^2 + 3^2} = 2\frac{s+2}{(s+2)^2+3^2} + 2\frac{3}{(s+2)^2+3^2}"),
            S("**Read the shift.** Replacing $s$ by $s+2$ multiplies by $e^{-2t}$.", r"e^{-2t}\bigl(2\cos(3t) + 2\sin(3t)\bigr)"),
        ],
        r"$e^{-2t}(2\cos(3t) + 2\sin(3t))$.",
    )

    b.H4("LC · Partial fractions")

    b.P(
        "Always factor the denominator first. Use the cover-up shortcut for simple linear poles; clear denominators and match coefficients (or plug in test values) for repeated poles and irreducible quadratics."
    )

    b.T(
        ["Factor in denominator", "Terms to include"],
        [
            ["$s - a$ (simple linear)", "$\\dfrac{A}{s-a}$"],
            ["$(s - a)^2$ (repeated linear)", "$\\dfrac{A}{s-a} + \\dfrac{B}{(s-a)^2}$"],
            ["Irreducible quadratic $s^2 + bs + c$", "$\\dfrac{Bs + C}{s^2 + bs + c}$"],
        ],
    )

    b.EX(
        "Example L3 · Repeated pole partial fractions",
        r"Split and invert $\dfrac{5}{s(s+1)^2}$.",
        [
            S("**Write the template and clear denominators.** Keep both $(s+1)$ and $(s+1)^2$.", r"5 = A(s+1)^2 + Bs(s+1) + Cs"),
            S("**Solve for $A, B, C$.** Plug $s=0 \\implies A=5$. Plug $s=-1 \\implies C=-5$. Match $s^2$: $A+B=0 \\implies B=-5$.", r"\frac{5}{s} - \frac{5}{s+1} - \frac{5}{(s+1)^2}"),
            S("**Invert term by term.** Recall $\\mathcal{L}^{-1}\\{1/(s+1)^2\\} = te^{-t}$.", r"5 - 5e^{-t} - 5te^{-t}"),
        ],
        r"$5 - 5e^{-t} - 5te^{-t}$.",
    )

    b.H4("LD · Solve an ODE with initial values")

    b.E(r"\mathcal{L}\{y'\} = sY - y(0^-), \qquad \mathcal{L}\{y''\} = s^2 Y - sy(0^-) - y'(0^-)")

    b.P(
        "Transform the whole ODE on line 1 and plug in $y(0^-), y'(0^-)$ immediately. "
        "Collect all $Y$ terms on the left, divide by the characteristic polynomial, then use partial fractions and the table to invert."
    )

    b.EX(
        "Example L4 · Second-order IVP from start to finish",
        r"Solve $y'' + 3y' + 2y = 0$ with $y(0) = 1,\; y'(0) = 0$.",
        [
            S("**Transform and plug in initial values.**", r"(s^2 Y - s - 0) + 3(sY - 1) + 2Y = 0"),
            S("**Solve for $Y(s)$.**", r"Y(s) = \frac{s+3}{(s+1)(s+2)}"),
            S("**Cover-up partial fractions.** At $s=-1$: $(-1+3)/1 = 2$. At $s=-2$: $(-2+3)/(-1) = -1$.", r"Y(s) = \frac{2}{s+1} - \frac{1}{s+2} \implies y(t) = 2e^{-t} - e^{-2t}"),
        ],
        r"$y(t) = 2e^{-t} - e^{-2t}$.",
    )

    # =========================================================================
    # LAPLACE FOUNDATIONS PRACTICE
    # =========================================================================
    b.H4("Practice · Laplace Foundations (LA–LD)")

    b.PR(
        "Practice LA1 · Forward and backward table",
        r"(a) Transform $4t^2 - 3e^{-5t} + 2\cos(3t)$. (b) Invert $\dfrac{5s - 6}{s^2 + 9}$.",
        [
            S("**(a) Transform term by term.** Use $2!/s^3$, $1/(s+5)$, and $s/(s^2+9)$.", r"\frac{8}{s^3} - \frac{3}{s+5} + \frac{2s}{s^2+9}"),
            S("**(b) Split the numerator.** Rewrite $-6$ as $-2\\cdot 3$ to match $\\omega = 3$.", r"5\frac{s}{s^2+9} - 2\frac{3}{s^2+9} \implies 5\cos(3t) - 2\sin(3t)"),
        ],
        r"(a) $8/s^3 - 3/(s+5) + 2s/(s^2+9)$; (b) $5\cos(3t) - 2\sin(3t)$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice LB1 · Complete the square & shift",
        r"(a) Transform $t^2 e^{3t}$. (b) Invert $\dfrac{s + 5}{s^2 + 6s + 13}$.",
        [
            S("**(a) Shift $2!/s^3$ by $s \\to s-3$.**", r"\frac{2}{(s-3)^3}"),
            S("**(b) Complete the square:** $(s+3)^2 + 2^2$. Rewrite $s+5 = (s+3) + 2$.", r"\frac{s+3}{(s+3)^2+2^2} + \frac{2}{(s+3)^2+2^2} \implies e^{-3t}\bigl(\cos(2t) + \sin(2t)\bigr)"),
        ],
        r"(a) $2/(s-3)^3$; (b) $e^{-3t}(\cos(2t)+\sin(2t))$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice LC1 · Linear factor + irreducible quadratic",
        r"Invert $\dfrac{2s^2 + s + 4}{s(s^2 + 4)}$.",
        [
            S("**Set up partial fractions and clear denominators.**", r"2s^2 + s + 4 = A(s^2 + 4) + (Bs + C)s"),
            S("**Match coefficients.** Plug $s=0 \\implies 4A = 4 \\implies A = 1$. Match $s^2$: $A+B = 2 \\implies B = 1$. Match $s$: $C = 1$.", r"\frac{1}{s} + \frac{s}{s^2+4} + \frac{1}{2}\frac{2}{s^2+4}"),
            S("**Invert each term.**", r"1 + \cos(2t) + \frac{1}{2}\sin(2t)"),
        ],
        r"$1 + \cos(2t) + \frac{1}{2}\sin(2t)$.",
        difficulty="intermediate",
    )

    b.PR(
        "Practice LD1 · Forced second-order IVP",
        r"Solve $y'' + 4y' + 4y = 4e^{-2t}$ with $y(0) = 1,\; y'(0) = 0$.",
        [
            S("**Transform the ODE.**", r"(s^2 Y - s) + 4(sY - 1) + 4Y = \frac{4}{s+2}"),
            S("**Solve for $Y(s)$.** Note $s^2+4s+4 = (s+2)^2$.", r"Y(s) = \frac{s+4}{(s+2)^2} + \frac{4}{(s+2)^3}"),
            S("**Rewrite $s+4 = (s+2)+2$ and invert.** Recall $\\mathcal{L}^{-1}\\{2/(s+2)^3\\} = t^2 e^{-2t}$.", r"Y(s) = \frac{1}{s+2} + \frac{2}{(s+2)^2} + 2\frac{2}{(s+2)^3} \implies y(t) = (1 + 2t + 2t^2)e^{-2t}"),
        ],
        r"$y(t) = (1 + 2t + 2t^2)e^{-2t}$.",
        difficulty="intermediate",
    )

    # =========================================================================
    # PART 1B · LAPLACE EXTRA (E-I)
    # =========================================================================
    b.H3("Extra · LE–LI")

    b.H4("LE · Steps and delays (High priority)")

    b.E(r"\mathcal{L}\{u(t-t_0)\} = \frac{e^{-st_0}}{s}, \qquad \mathcal{L}\{g(t-t_0)\,u(t-t_0)\} = e^{-st_0}G(s) \quad (t_0 > 0)")

    b.P(
        "The unit step $u(t-t_0)$ is 0 before $t_0$ and 1 after $t_0$. "
        "To turn a pulse **on** at $a$ and **off** at $b$, multiply by the window $u(t-a) - u(t-b)$."
    )

    b.P(
        "**The golden delay rule (watch the shift):** To go **forward**, the function multiplying $u(t-t_0)$ **must be written in terms of $(t - t_0)$**, not plain $t$. "
        "If it says $t\\,u(t-2)$, rewrite $t = (t-2) + 2$ first! Going **backward**, factor $e^{-st_0}$ out, invert the rest to get $g(t)$, then replace every $t$ by $(t-t_0)$ and multiply by $u(t-t_0)$."
    )
    b.P(
        "**Straight-line graph shortcut:** Walk left to right. Every vertical **jump** of height $\\Delta h$ at $t_0$ adds $\\Delta h\\,u(t-t_0)$; "
        "every **slope change** $\\Delta m = m_{\\text{new}} - m_{\\text{old}}$ at $t_0$ adds $\\Delta m\\,(t-t_0)u(t-t_0)$."
    )

    b.EX(
        "Example L5 · Forward & backward with a delay",
        r"(a) Transform $f(t) = t\,u(t-2)$. (b) Invert $G(s) = \dfrac{e^{-3s}}{(s+1)^2}$.",
        [
            S("**(a) Rewrite $t$ in terms of $(t-2)$.**", r"t\,u(t-2) = (t-2)u(t-2) + 2u(t-2)"),
            S("**(a) Apply the delay rule to each piece.**", r"\mathcal{L}\{f\} = e^{-2s}\left(\frac{1}{s^2} + \frac{2}{s}\right)"),
            S("**(b) Ignore $e^{-3s}$ first.** $\\mathcal{L}^{-1}\\{1/(s+1)^2\\} = te^{-t}$. Now shift $t \\to t-3$ and attach $u(t-3)$.", r"g(t) = (t-3)e^{-(t-3)}u(t-3)"),
        ],
        r"(a) $e^{-2s}(1/s^2 + 2/s)$; (b) $(t-3)e^{-(t-3)}u(t-3)$.",
    )

    b.H4("LF · Impulses (Quick)")

    b.E(r"\int_a^b f(t)\,\delta(t-t_0)\,dt = \begin{cases} f(t_0) & \text{if } a < t_0 < b \\ 0 & \text{otherwise} \end{cases}, \qquad \mathcal{L}\{\delta(t-t_0)\} = e^{-st_0}")

    b.P(
        "The unit impulse $\\delta(t-t_0)$ is an infinitely sharp kick of area 1 at $t = t_0$. "
        "Inside an integral, it simply **picks out the value $f(t_0)$**—just check whether $t_0$ actually lies inside the integration interval!"
    )

    b.EX(
        "Example L6 · Sifting property check",
        r"Evaluate (a) $\int_0^5 (t^2 + 1)\delta(t-2)\,dt$ and (b) $\int_3^5 (t^2 + 1)\delta(t-2)\,dt$.",
        [
            S("**(a)** $t_0 = 2$ is inside $(0, 5)$, so plug $t = 2$ into $t^2 + 1$.", r"2^2 + 1 = 5"),
            S("**(b)** $t_0 = 2$ is outside $(3, 5)$, so the impulse never fires in that interval.", r"0"),
        ],
        r"(a) $5$; (b) $0$.",
    )

    b.H4("LG · ODEs with switches and kicks (High priority)")

    b.P(
        "Nothing new here—just combine **LD** (transform the ODE), **LE/LF** (transform the delayed step or impulse on the right side), and **delay-invert** at the end. "
        "Keep every $e^{-st_0}$ factored outside its partial-fraction piece so you don't accidentally mix delayed and undelayed terms."
    )

    b.EX(
        "Example L7 · Second-order ODE with a delayed kick",
        r"Solve $y'' + 2y' + y = 3\delta(t-2)$ with $y(0^-) = 0,\; y'(0^-) = 0$.",
        [
            S("**Transform both sides.** Zero initial values mean $(s^2+2s+1)Y = (s+1)^2 Y$.", r"(s+1)^2 Y(s) = 3e^{-2s}"),
            S("**Solve for $Y(s)$ keeping $e^{-2s}$ outside.**", r"Y(s) = 3e^{-2s}\frac{1}{(s+1)^2}"),
            S("**Invert $1/(s+1)^2 \\to te^{-t}$, then delay by 2.**", r"y(t) = 3(t-2)e^{-(t-2)}u(t-2)"),
        ],
        r"$y(t) = 3(t-2)e^{-(t-2)}u(t-2)$.",
    )

    b.H4("LH · Four more rules and a circuit (Quick reference)")

    b.P("All four operational rules are printed right on your Formula sheet—just recognize which one fits:")

    b.T(
        ["Rule", "Formula (on sheet)", "When to use it"],
        [
            ["**Derivative**", "$\\mathcal{L}\\{g'(t)\\} = sG(s) - g(0^-)$", "Find transform of a derivative without re-integrating"],
            ["**Integral**", "$\\mathcal{L}\\{\\int_{0^-}^t g(\\tau)\\,d\\tau\\} = \\dfrac{G(s)}{s}$", "Divide by $s$ in $s$-domain instead of integrating"],
            ["**Multiply by $-t$**", "$\\mathcal{L}\\{-t\\,g(t)\\} = \\dfrac{d}{ds}G(s)$", "Extra factor of $t$ in time $\\iff$ differentiate in $s$"],
            ["**Initial / Final value**", "$g(0^+) = \\lim_{s\\to\\infty}sG(s),\\; g(\\infty) = \\lim_{s\\to 0}sG(s)$", "Quick sanity check (Final Value needs all poles in LHP!)"],
        ],
    )

    b.P("**Laplace on an RLC circuit:** Convert straight into the $s$-domain using impedance, then solve like a resistor circuit (voltage divider / KVL):")
    b.E(r"Z_R = R, \qquad Z_L = sL, \qquad Z_C = \frac{1}{sC}")
    b.P("For a series RLC circuit with zero initial energy driven by $V_{\\text{in}}(s)$, the current is $I(s) = \\dfrac{V_{\\text{in}}(s)}{R + sL + 1/(sC)}$.")

    b.EX(
        "Example L8 · Multiply by t & Final Value check",
        r"(a) Find $\mathcal{L}\{t\sin(3t)\}$. (b) Find $g(\infty)$ for $G(s) = \dfrac{4(s+2)}{s(s+1)(s+4)}$.",
        [
            S("**(a) Use $-d/ds$ on $\\mathcal{L}\\{\\sin(3t)\\} = 3/(s^2+9)$.**", r"\mathcal{L}\{t\sin(3t)\} = -\frac{d}{ds}\left(\frac{3}{s^2+9}\right) = \frac{6s}{(s^2+9)^2}"),
            S("**(b) Check poles of $sG(s)$:** poles are at $s=-1, -4$ (strictly in LHP, so Final Value Theorem applies).", r"g(\infty) = \lim_{s\to 0} sG(s) = \frac{4(2)}{(1)(4)} = 2"),
        ],
        r"(a) $6s/(s^2+9)^2$; (b) $g(\infty) = 2$.",
    )

    b.H4("LI · Convolution (High priority)")

    b.E(r"(f * g)(t) = \int_0^t f(\tau)\,g(t-\tau)\,d\tau, \qquad \mathcal{L}\{f * g\} = F(s)\,G(s)")

    b.P(
        "Multiplication in $s$ is **convolution** in time (never plain multiplication!). "
        "It shows up in three exam jobs:"
    )

    b.OL([
        "**Invert a product $F(s)G(s)$:** invert each factor to $f(t), g(t)$, then compute $\\int_0^t f(\\tau)g(t-\\tau)\\,d\\tau$ (put the simpler function in $t-\\tau$).",
        "**System output:** for a zero-initial-state system with transfer function $H(s)$ and impulse response $h(t) = \\mathcal{L}^{-1}\\{H(s)\\}$, the output for any input $x(t)$ is $y(t) = (h * x)(t)$.",
        "**Step-response trick (staircase inputs):** if $s_1(t) = \\mathcal{L}^{-1}\\{H(s)/s\\}$ is the response to $u(t)$, then by linearity and delay, the response to $A\\,u(t-a) + B\\,u(t-b)$ is just $A\\,s_1(t-a) + B\\,s_1(t-b)$!",
    ])

    b.EX(
        "Example L9 · Invert a product by convolution",
        r"Use convolution to find $\mathcal{L}^{-1}\!\left\{\dfrac{1}{s(s+2)}\right\}$.",
        [
            S("**Identify the two factors.** $F(s) = 1/(s+2) \\implies f(t) = e^{-2t}$ and $G(s) = 1/s \\implies g(t) = 1$.", r"(f*g)(t) = \int_0^t e^{-2\tau}\cdot 1\,d\tau"),
            S("**Integrate from $0$ to $t$.**", r"\left[-\frac{1}{2}e^{-2\tau}\right]_0^t = \frac{1}{2}\bigl(1 - e^{-2t}\bigr)"),
        ],
        r"$\frac{1}{2}(1 - e^{-2t})u(t)$.",
    )

    # =========================================================================
    # LAPLACE EXTRA PRACTICE (E-I)
    # =========================================================================
    b.H4("Practice · Laplace Extra (LE–LI)")

    b.PR(
        "Practice LE1 · Piecewise window & delay invert",
        r"(a) Write $f(t) = 3$ for $1 \le t < 4$ (and $0$ elsewhere) using unit steps and transform it. (b) Invert $\dfrac{2s\,e^{-s}}{s^2 + 9}$.",
        [
            S("**(a) Turn on at 1, off at 4.**", r"f(t) = 3\bigl(u(t-1) - u(t-4)\bigr) \implies F(s) = \frac{3(e^{-s} - e^{-4s})}{s}"),
            S("**(b) Invert $2s/(s^2+9) \\to 2\\cos(3t)$, then delay by 1.**", r"2\cos\bigl(3(t-1)\bigr)\,u(t-1)"),
        ],
        r"(a) $3(e^{-s}-e^{-4s})/s$; (b) $2\cos(3(t-1))u(t-1)$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice LG1 · ODE with a delayed step input",
        r"Solve $y' + 3y = 6u(t-2)$ with $y(0^-) = 1$.",
        [
            S("**Transform both sides.**", r"(sY - 1) + 3Y = \frac{6e^{-2s}}{s} \implies Y(s) = \frac{1}{s+3} + e^{-2s}\frac{6}{s(s+3)}"),
            S("**Partial fractions on $6/(s(s+3))$:** cover-up gives $2/s - 2/(s+3)$.", r"Y(s) = \frac{1}{s+3} + e^{-2s}\left(\frac{2}{s} - \frac{2}{s+3}\right)"),
            S("**Invert each piece (delay the second part by 2).**", r"y(t) = e^{-3t} + 2\bigl(1 - e^{-3(t-2)}\bigr)u(t-2)"),
        ],
        r"$y(t) = e^{-3t} + 2(1 - e^{-3(t-2)})u(t-2)$.",
        difficulty="intermediate",
    )

    b.PR(
        "Practice LH1 · Series RC circuit in Laplace",
        r"A series RC circuit ($R = 2\,\Omega,\; C = 0.5\,\text{F}$, zero initial voltage) is driven by $v_{\text{in}}(t) = 4u(t)$. Find the capacitor voltage $v_C(t)$.",
        [
            S("**Voltage divider in $s$-domain.** $Z_C = 1/(sC) = 2/s$.", r"V_C(s) = \frac{2/s}{2 + 2/s}\cdot\frac{4}{s} = \frac{1}{s+1}\cdot\frac{4}{s}"),
            S("**Partial fractions and invert.**", r"V_C(s) = \frac{4}{s} - \frac{4}{s+1} \implies v_C(t) = 4(1 - e^{-t})u(t)"),
        ],
        r"$v_C(t) = 4(1 - e^{-t})u(t)$.",
        difficulty="intermediate",
    )

    b.PR(
        "Practice LI1 · Convolution of two exponentials & step-response trick",
        r"(a) Compute $(e^{-t} * e^{-3t})(t)$ for $t \ge 0$. (b) A system has step response $s_1(t) = (1 - e^{-2t})u(t)$. Write the output for a pulse input $x(t) = 5u(t) - 5u(t-1)$.",
        [
            S("**(a) Plug into the convolution integral.** Pull $e^{-3t}$ outside since it does not depend on $\\tau$.", r"\int_0^t e^{-\tau} e^{-3(t-\tau)}\,d\tau = e^{-3t}\int_0^t e^{2\tau}\,d\tau = e^{-3t}\left[\frac{e^{2\tau}}{2}\right]_0^t = \frac{1}{2}(e^{-t} - e^{-3t})"),
            S("**(b) Use linearity and delay directly on $s_1(t)$.** No integral needed!", r"y(t) = 5(1 - e^{-2t})u(t) - 5\bigl(1 - e^{-2(t-1)}\bigr)u(t-1)"),
        ],
        r"(a) $\frac{1}{2}(e^{-t}-e^{-3t})u(t)$; (b) $5(1-e^{-2t})u(t) - 5(1-e^{-2(t-1)})u(t-1)$.",
        difficulty="intermediate",
    )

    return b.blocks


def build_linear() -> list[dict]:
    b = Builder("linear")
    b.H2("F · Linear systems (Foundations + Extra E–F)")

    b.H3("Foundations · SA–SD")

    b.H4("SA · Turn a scalar ODE into a state system")

    b.E(r"\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t), \qquad \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} y \\ y' \end{bmatrix}")

    b.P(
        "Divide the ODE by its leading coefficient first so $y''$ sits alone. "
        "Then $x_1' = x_2$ is always row 1, and solving for $y''$ gives row 2."
    )

    b.EX(
        "Example S1 · Build the matrix and input vector",
        r"Rewrite $2y'' + 6y' + 4y = 8e^{-t}$ as $\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t)$.",
        [
            S("**Normalize by dividing by 2.**", r"y'' = -2y - 3y' + 4e^{-t}"),
            S("**Set $x_1 = y,\\; x_2 = y'$ and read off $A$ and $\\mathbf{g}(t)$.**", r"\begin{bmatrix} x_1' \\ x_2' \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ 4e^{-t} \end{bmatrix}"),
        ],
        r"$A = \begin{bmatrix}0 & 1 \\ -2 & -3\end{bmatrix}$, $\mathbf{g}(t) = \begin{bmatrix}0 \\ 4e^{-t}\end{bmatrix}$.",
    )

    b.H4("SB · Eigenvalues and eigenvectors")

    b.E(r"\det(A - \lambda I) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A = 0, \qquad (A - \lambda I)\mathbf{v} = \mathbf{0}")

    b.P(
        "For any $2\\times 2$ matrix, the trace is the sum of the diagonal entries and $\\det A = ad - bc$. "
        "Once you plug a root $\\lambda$ into $A - \\lambda I$, the two rows must be multiples of each other—read $\\mathbf{v}$ off either nonzero row by swapping the two entries and flipping one sign."
    )

    b.EX(
        "Example S2 · Eigenpairs without guessing",
        r"Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$.",
        [
            S("**Characteristic equation.** $\\operatorname{tr}A = 3$ and $\\det A = 2 - 6 = -4$.", r"\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1) = 0 \implies \lambda_1 = 4,\; \lambda_2 = -1"),
            S("**For $\\lambda_1 = 4$:** $A - 4I = \\begin{bmatrix}-3 & 2 \\ 3 & -2\\end{bmatrix}$. Row 1 says $-3v_1 + 2v_2 = 0$.", r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}"),
            S("**For $\\lambda_2 = -1$:** $A + I = \\begin{bmatrix}2 & 2 \\ 3 & 3\\end{bmatrix}$. Row 1 says $v_1 + v_2 = 0$.", r"\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
        ],
        r"$\lambda_1 = 4,\; \mathbf{v}_1 = \binom{2}{3}$ and $\lambda_2 = -1,\; \mathbf{v}_2 = \binom{1}{-1}$.",
    )

    b.H4("SC · Solve a homogeneous IVP (two distinct real roots)")

    b.E(r"\mathbf{x}(t) = c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2")

    b.P(
        "Plug in $t = 0$ to get $c_1\\mathbf{v}_1 + c_2\\mathbf{v}_2 = \\mathbf{x}(0)$, and solve that $2\\times 2$ linear system for $c_1, c_2$."
    )

    b.EX(
        "Example S3 · Fit the initial state",
        r"Using Example S2 ($\lambda_1=4, \mathbf{v}_1=\binom{2}{3}$ and $\lambda_2=-1, \mathbf{v}_2=\binom{1}{-1}$), solve with $\mathbf{x}(0) = \binom{5}{0}$.",
        [
            S("**Plug in $t = 0$.**", r"2c_1 + c_2 = 5, \qquad 3c_1 - c_2 = 0"),
            S("**Add the two equations:** $5c_1 = 5 \\implies c_1 = 1$, then $c_2 = 3$.", r"\mathbf{x}(t) = e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix} + 3e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
        ],
        r"$\mathbf{x}(t) = e^{4t}\binom{2}{3} + 3e^{-t}\binom{1}{-1}$.",
    )

    b.H4("SD · Classify and sketch the phase portrait")

    b.T(
        ["Eigenvalues", "Portrait name", "Stability & motion"],
        [
            ["Both real, $\\lambda_1 < \\lambda_2 < 0$", "**Stable node** (sink)", "All arrows point **in**; curves enter tangent to the **slower** eigenvector (smaller $|\\lambda|$)"],
            ["Both real, $0 < \\lambda_1 < \\lambda_2$", "**Unstable node** (source)", "All arrows point **out**; curves leave tangent to the **slower** eigenvector"],
            ["Real, opposite signs $\\lambda_1 < 0 < \\lambda_2$", "**Saddle** (unstable)", "Arrows point **in** along negative $\\lambda$ line, **out** along positive $\\lambda$ line"],
            ["Complex $\\alpha \\pm j\\beta$, $\\alpha < 0$", "**Stable spiral**", "Spirals **in**; test one point like $(1,0)$ to see CW vs CCW"],
            ["Complex $\\alpha \\pm j\\beta$, $\\alpha > 0$", "**Unstable spiral**", "Spirals **out**; test $(1,0)$ for CW vs CCW"],
            ["Pure imaginary $\\pm j\\beta$", "**Center** (neutrally stable)", "Closed ellipses; test $(1,0)$ for CW vs CCW"],
        ],
    )

    b.P(
        "**Rotation direction trick (never guess CW vs CCW):** plug $(1, 0)$ into $\\mathbf{x}' = A\\mathbf{x}$. "
        "That just gives the **first column of $A$**! If its bottom entry $a_{21} > 0$, the vector at $(1,0)$ points **up** → **counterclockwise (CCW)**. If $a_{21} < 0$, it points **down** → **clockwise (CW)**."
    )

    # =========================================================================
    # LINEAR SYSTEMS FOUNDATIONS PRACTICE
    # =========================================================================
    b.H4("Practice · Linear Systems Foundations (SA–SD)")

    b.PR(
        "Practice SA1 · Write the state system & read an ODE back",
        r"(a) Convert $y'' + 5y' + 6y = 0$ to $\mathbf{x}' = A\mathbf{x}$. (b) Find the eigenvalues, eigenvectors, and classify the phase portrait.",
        [
            S("**(a) State matrix** with $x_1 = y,\\; x_2 = y'$.", r"A = \begin{bmatrix} 0 & 1 \\ -6 & -5 \end{bmatrix}"),
            S("**(b) Eigenpairs.** $\\lambda^2 + 5\\lambda + 6 = (\\lambda+2)(\\lambda+3) = 0$.", r"\lambda_1 = -2,\; \mathbf{v}_1 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}; \qquad \lambda_2 = -3,\; \mathbf{v}_2 = \begin{bmatrix} 1 \\ -3 \end{bmatrix}"),
            S("**Classify:** both roots are negative real → **stable node** (sink). Trajectories approach the origin tangent to the slower line $\\mathbf{v}_1 = \\binom{1}{-2}$."),
        ],
        r"Stable node; $\lambda = -2, -3$ with $\mathbf{v}_1 = \binom{1}{-2}$, $\mathbf{v}_2 = \binom{1}{-3}$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice SD1 · Saddle arrows and IVP",
        r"For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, find the eigenpairs, solve with $\mathbf{x}(0) = \binom{4}{2}$, and classify the portrait.",
        [
            S("**Eigenvalues.** $\\operatorname{tr}A = 4,\\; \\det A = 3 \\implies \\lambda^2 - 4\\lambda + 3 = 0 \\implies \\lambda_1 = 3,\\; \\lambda_2 = 1$.", r"\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
            S("**Fit $\\mathbf{x}(0) = \\binom{4}{2}$.** $c_1 + c_2 = 4$ and $c_1 - c_2 = 2 \\implies c_1 = 3,\\; c_2 = 1$.", r"\mathbf{x}(t) = 3e^{3t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
            S("**Classify:** both roots are positive real → **unstable node** (source); all arrows point out, leaving tangent to the slower eigenvector $\\mathbf{v}_2 = \\binom{1}{-1}$."),
        ],
        r"Unstable node; $\mathbf{x}(t) = 3e^{3t}\binom{1}{1} + e^t\binom{1}{-1}$.",
        difficulty="intermediate",
    )

    # =========================================================================
    # PART 2B · LINEAR SYSTEMS EXTRA (E-F)
    # =========================================================================
    b.H3("Extra · SE–SF")

    b.H4("SE · Complex, repeated, and zero eigenvalues")

    b.P(
        "**Complex roots ($\\lambda = \\alpha + j\\beta$):** You only need **one** root and its eigenvector $\\mathbf{v} = \\mathbf{a} + j\\mathbf{b}$. "
        "Expand $e^{(\\alpha+j\\beta)t}(\\mathbf{a}+j\\mathbf{b})$ and take its **real part** and **imaginary part** as your two real solutions:"
    )
    b.E(r"\mathbf{x}^{(1)}(t) = e^{\alpha t}\bigl(\mathbf{a}\cos(\beta t) - \mathbf{b}\sin(\beta t)\bigr), \qquad \mathbf{x}^{(2)}(t) = e^{\alpha t}\bigl(\mathbf{a}\sin(\beta t) + \mathbf{b}\cos(\beta t)\bigr)")

    b.EX(
        "Example S4 · Real solution from a complex pair",
        r"Find the real general solution and spiral direction for $\mathbf{x}' = \begin{bmatrix} -1 & -2 \\ 2 & -1 \end{bmatrix}\mathbf{x}$.",
        [
            S("**Eigenvalues.** $\\operatorname{tr}A = -2,\\; \\det A = 1 + 4 = 5$.", r"\lambda^2 + 2\lambda + 5 = 0 \implies \lambda = -1 \pm 2j"),
            S("**One eigenvector for $\\lambda = -1 + 2j$:** $A - \\lambda I = \\begin{bmatrix}-2j & -2 \\ 2 & -2j\\end{bmatrix} \\implies -2jv_1 - 2v_2 = 0 \\implies v_2 = -jv_1$.", r"\mathbf{v} = \begin{bmatrix} 1 \\ -j \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} + j\begin{bmatrix} 0 \\ -1 \end{bmatrix}"),
            S("**Split real and imaginary parts** of $e^{-t}(\\cos 2t + j\\sin 2t)(\\mathbf{a} + j\\mathbf{b})$.", r"\mathbf{x}(t) = c_1 e^{-t}\begin{bmatrix} \cos 2t \\ \sin 2t \end{bmatrix} + c_2 e^{-t}\begin{bmatrix} \sin 2t \\ -\cos 2t \end{bmatrix}"),
            S("**Spiral direction:** $\\alpha = -1 < 0$ (stable spiral). First column of $A$ has $a_{21} = +2 > 0$, so it spirals **counterclockwise (CCW)**."),
        ],
        r"Stable CCW spiral; $\mathbf{x}(t) = c_1 e^{-t}\binom{\cos 2t}{\sin 2t} + c_2 e^{-t}\binom{\sin 2t}{-\cos 2t}$.",
    )

    b.P(
        "**Repeated root ($\\lambda_1 = \\lambda_2 = \\lambda$):** If $A - \\lambda I = 0$, you get two normal eigenvectors. "
        "Otherwise you only get **one** eigenvector $\\mathbf{v}$, so solve $(A - \\lambda I)\\mathbf{p} = \\mathbf{v}$ for a **generalized eigenvector** $\\mathbf{p}$:"
    )
    b.E(r"(A - \lambda I)\mathbf{p} = \mathbf{v}, \qquad \mathbf{x}(t) = c_1 e^{\lambda t}\mathbf{v} + c_2 e^{\lambda t}(t\mathbf{v} + \mathbf{p})")

    b.EX(
        "Example S5 · Repeated root with one eigenvector",
        r"Solve $\mathbf{x}' = \begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix}\mathbf{x}$.",
        [
            S("**Eigenvalues.** $\\operatorname{tr}A = -4,\\; \\det A = 4 \\implies (\\lambda+2)^2 = 0 \\implies \\lambda = -2$ (repeated).", r"A + 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix} \implies \mathbf{v} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}"),
            S("**Find $\\mathbf{p}$ from $(A + 2I)\\mathbf{p} = \\mathbf{v}$.** Equation: $-p_1 + p_2 = 1$. Pick the simplest solution $p_1 = 0,\\; p_2 = 1$.", r"\mathbf{p} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}"),
            S("**Write the general solution.**", r"\mathbf{x}(t) = c_1 e^{-2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2 e^{-2t}\left(t\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \end{bmatrix}\right)"),
        ],
        r"$\mathbf{x}(t) = c_1 e^{-2t}\binom{1}{1} + c_2 e^{-2t}\bigl(t\binom{1}{1} + \binom{0}{1}\bigr)$.",
    )

    b.P("**Zero eigenvalue & coupled derivatives:**")
    b.UL([
        "**Zero eigenvalue ($\\lambda = 0$):** nothing breaks! $e^{0\\cdot t}\\mathbf{v} = \\mathbf{v}$ is just a constant mode along $\\mathbf{v}$.",
        "**Coupled derivatives** (like $2x' + y' = \\dots$ and $x' + y' = \\dots$): solve the $2\\times 2$ linear system for $x'$ and $y'$ **first** (multiply by $M^{-1}$) before computing any eigenvalues!",
    ])

    b.H4("SF · Variation of parameters (for forced systems)")

    b.E(r"\mathbf{x}(t) = \Phi(t)\mathbf{c} + \Phi(t)\int \Phi(t)^{-1}\mathbf{g}(t)\,dt")

    b.P(
        "Build the **fundamental matrix** $\\Phi(t) = \\bigl[\\mathbf{x}^{(1)}(t)\\;\\; \\mathbf{x}^{(2)}(t)\\bigr]$ by putting your two homogeneous solutions side by side as columns. "
        "Keep the $2\\times 2$ inverse formula right in front of you:"
    )

    b.E(r"\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}")

    b.EX(
        "Example S6 · Variation of parameters step by step",
        r"Find a particular solution $\mathbf{x}_p(t)$ for $\mathbf{x}' = \begin{bmatrix} 1 & 0 \\ 0 & -2 \end{bmatrix}\mathbf{x} + \begin{bmatrix} e^{t} \\ 6 \end{bmatrix}$.",
        [
            S("**Build $\\Phi(t)$ and $\\Phi(t)^{-1}$.** Columns are $e^t\\binom{1}{0}$ and $e^{-2t}\\binom{0}{1}$.", r"\Phi(t) = \begin{bmatrix} e^t & 0 \\ 0 & e^{-2t} \end{bmatrix}, \qquad \Phi(t)^{-1} = \begin{bmatrix} e^{-t} & 0 \\ 0 & e^{2t} \end{bmatrix}"),
            S("**Multiply $\\Phi(t)^{-1}\\mathbf{g}(t)$ and integrate.**", r"\int \begin{bmatrix} e^{-t}\cdot e^t \\ e^{2t}\cdot 6 \end{bmatrix}\,dt = \int \begin{bmatrix} 1 \\ 6e^{2t} \end{bmatrix}\,dt = \begin{bmatrix} t \\ 3e^{2t} \end{bmatrix}"),
            S("**Multiply on the left by $\\Phi(t)$.**", r"\mathbf{x}_p(t) = \begin{bmatrix} e^t & 0 \\ 0 & e^{-2t} \end{bmatrix}\begin{bmatrix} t \\ 3e^{2t} \end{bmatrix} = \begin{bmatrix} te^t \\ 3 \end{bmatrix}"),
        ],
        r"$\mathbf{x}_p(t) = \binom{te^t}{3}$.",
    )

    # =========================================================================
    # LINEAR SYSTEMS EXTRA PRACTICE (E-F)
    # =========================================================================
    b.H4("Practice · Linear Systems Extra (SE–SF)")

    b.PR(
        "Practice SE1 · Zero eigenvalue & coupled derivatives",
        r"Solve $x' + y' = 2x + 2y$ and $y' = x + y$.",
        [
            S("**Uncouple the derivatives first.** Subtract row 2 from row 1: $x' = x + y$, and $y' = x + y$.", r"A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}"),
            S("**Eigenvalues.** $\\operatorname{tr}A = 2,\\; \\det A = 0 \\implies \\lambda_1 = 2,\\; \\lambda_2 = 0$.", r"\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
            S("**Write the general solution** ($e^{0t} = 1$).", r"\mathbf{x}(t) = c_1 e^{2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2\begin{bmatrix} 1 \\ -1 \end{bmatrix}"),
        ],
        r"$\mathbf{x}(t) = c_1 e^{2t}\binom{1}{1} + c_2\binom{1}{-1}$.",
        difficulty="intermediate",
    )

    b.PR(
        "Practice SE2 · Complex root IVP",
        r"Solve $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}\mathbf{x}$ with $\mathbf{x}(0) = \binom{2}{0}$, and classify the portrait.",
        [
            S("**Eigenvalues.** $\\lambda^2 + 4 = 0 \\implies \\lambda = \\pm 2j$ (pure imaginary → **center**).", r"\lambda = 2j:\; \begin{bmatrix}-2j & 1 \\ -4 & -2j\end{bmatrix}\mathbf{v} = \mathbf{0} \implies \mathbf{v} = \begin{bmatrix} 1 \\ 2j \end{bmatrix}"),
            S("**Split real and imaginary parts** of $(\\cos 2t + j\\sin 2t)\\bigl(\\binom{1}{0} + j\\binom{0}{2}\\bigr)$.", r"\mathbf{x}(t) = c_1\begin{bmatrix} \cos 2t \\ -2\sin 2t \end{bmatrix} + c_2\begin{bmatrix} \sin 2t \\ 2\cos 2t \end{bmatrix}"),
            S("**Fit $\\mathbf{x}(0) = \\binom{2}{0}$.** $c_1 = 2,\\; 2c_2 = 0 \\implies c_2 = 0$. Since $a_{21} = -4 < 0$, rotation is **clockwise (CW)**.", r"\mathbf{x}(t) = \begin{bmatrix} 2\cos 2t \\ -4\sin 2t \end{bmatrix}"),
        ],
        r"CW center; $\mathbf{x}(t) = \binom{2\cos 2t}{-4\sin 2t}$.",
        difficulty="intermediate",
    )

    b.PR(
        "Practice SF1 · Variation of parameters on a non-diagonal system",
        r"Find $\mathbf{x}_p(t)$ for $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}\mathbf{x} + \begin{bmatrix} 0 \\ 2e^{-t} \end{bmatrix}$.",
        [
            S("**Homogeneous solutions.** $\\lambda^2+3\\lambda+2=0 \\implies \\lambda=-1,-2$ with $\\mathbf{v}_1 = \\binom{1}{-1},\\; \\mathbf{v}_2 = \\binom{1}{-2}$.", r"\Phi(t) = \begin{bmatrix} e^{-t} & e^{-2t} \\ -e^{-t} & -2e^{-2t} \end{bmatrix}, \qquad \det\Phi(t) = -e^{-3t}"),
            S("**Invert $\\Phi(t)$ and multiply by $\\mathbf{g}(t) = \\binom{0}{2e^{-t}}$.**", r"\Phi(t)^{-1}\mathbf{g}(t) = -e^{3t}\begin{bmatrix} -2e^{-2t} & -e^{-2t} \\ e^{-t} & e^{-t} \end{bmatrix}\begin{bmatrix} 0 \\ 2e^{-t} \end{bmatrix} = \begin{bmatrix} 2 \\ -2e^t \end{bmatrix}"),
            S("**Integrate and multiply by $\\Phi(t)$.**", r"\int \begin{bmatrix} 2 \\ -2e^t \end{bmatrix}\,dt = \begin{bmatrix} 2t \\ -2e^t \end{bmatrix} \implies \mathbf{x}_p(t) = \begin{bmatrix} (2t - 2)e^{-t} \\ (-2t + 4)e^{-t} \end{bmatrix}"),
        ],
        r"$\mathbf{x}_p(t) = \binom{(2t-2)e^{-t}}{(-2t+4)e^{-t}}$ (or $\binom{2te^{-t}}{(-2t+2)e^{-t}}$ after absorbing a homogeneous term).",
        difficulty="advanced",
    )

    return b.blocks


def build_euler() -> list[dict]:
    b = Builder("euler")
    b.H2("G · Euler and second-order Runge–Kutta")

    b.H3("NA · Step size and the three update formulas")

    b.E(r"h = \frac{t_{\text{end}} - t_0}{N}, \qquad k_1 = h\,f(t_n, y_n)")

    b.P(
        "To approximate $y' = f(t, y)$ over $N$ equal steps from $t_0$ to $t_{\\text{end}}$, keep the **sign** of $h$ if you are stepping backward ($t_{\\text{end}} < t_0$). "
        "The Week 12 lecture puts the full step size $h$ inside each $k$, so each $k$ is a proposed **change in $y$**."
    )

    b.T(
        ["Method", "Second slope $k_2$", "Update $y_{n+1}$"],
        [
            ["**Forward Euler**", "None (use $k_1$ once)", "$y_n + k_1$"],
            ["**Modified Euler** (average slope / Heun)", "$k_2 = h\\,f(t_n + h,\\; y_n + k_1)$", "$y_n + \\dfrac{k_1 + k_2}{2}$"],
            ["**Midpoint** (RK2)", "$k_2 = h\\,f\\!\\left(t_n + \\dfrac{h}{2},\\; y_n + \\dfrac{k_1}{2}\\right)$", "$y_n + k_2$"],
        ],
    )

    b.P(
        "**Intuition:** Forward Euler marches straight along the starting slope. "
        "Modified Euler takes a trial Euler step to the end, averages the start and end slopes, and steps again. "
        "Midpoint walks halfway, grabs the slope at the midpoint, and uses it across the whole step."
    )

    b.EX(
        "Example N1 · Compare all three methods in one step",
        r"For $y' = t + y^2$ with $y(0) = 1$, estimate $y(0.2)$ using $h = 0.2$ with Euler, Modified Euler, and Midpoint.",
        [
            S("**Compute $k_1$ once.** All three methods start with the same $k_1$.", r"k_1 = 0.2(0 + 1^2) = 0.2"),
            S("**Forward Euler.**", r"y_1 = 1 + 0.2 = 1.2"),
            S("**Modified Euler.** Evaluate at the Euler endpoint $(0.2, 1.2)$: $k_2 = 0.2(0.2 + 1.2^2) = 0.328$.", r"y_1 = 1 + \frac{0.2 + 0.328}{2} = 1.264"),
            S("**Midpoint.** Evaluate at the half-step $(0.1, 1.1)$: $k_2 = 0.2(0.1 + 1.1^2) = 0.262$.", r"y_1 = 1 + 0.262 = 1.262"),
        ],
        r"Euler: $1.2$; Modified Euler: $1.264$; Midpoint: $1.262$.",
    )

    b.H3("NB · Why both are second-order & error scaling")

    b.CALL(
        "**General RK2 form (Week 12 lecture):** $k_2 = h\\,f(t_n + \\alpha h,\\; y_n + \\beta k_1)$ with $y_{n+1} = y_n + a k_1 + b k_2$.\n"
        "Matching the Taylor series through $h^2$ requires $a + b = 1$ and $\\alpha b = \\beta b = \\frac{1}{2}$.\n"
        "- **Modified Euler:** $a = b = \\frac{1}{2},\\; \\alpha = \\beta = 1$.\n"
        "- **Midpoint:** $a = 0,\\; b = 1,\\; \\alpha = \\beta = \\frac{1}{2}$.",
        tone="info",
    )

    b.T(
        ["Method", "Local error (1 step)", "Global error (fixed $t_{\\text{end}}$)", "Effect of halving $|h|$"],
        [
            ["Forward Euler", "$O(|h|^2)$", "$O(|h|)$", "Global error drops by **2×**"],
            ["Modified Euler & Midpoint", "$O(|h|^3)$", "$O(|h|^2)$", "Global error drops by **4×**"],
        ],
    )

    b.H3("NC · Stepping a 2nd-order ODE as a system")

    b.P(
        "To run Euler on a second-order ODE like $y'' + 7y' + 12y = 6$, rewrite it as a first-order system with $v = y'$ first. "
        "**Crucial trap:** always compute **both** new values $(y_{n+1}, v_{n+1})$ from the **old** row $(y_n, v_n)$—never plug the newly updated $y_{n+1}$ into the $v_{n+1}$ formula!"
    )

    b.EX(
        "Example N2 · Week 12 lecture: two Euler steps on a forced 2nd-order ODE",
        r"Take two Euler steps with $h = 0.1$ for $y'' + 7y' + 12y = 6$, starting at $y(0) = 0,\; y'(0) = 0$.",
        [
            S("**Write the two update equations** with $v = y'$ and $v' = 6 - 7v - 12y$.", r"y_{n+1} = y_n + 0.1v_n, \qquad v_{n+1} = v_n + 0.1(6 - 7v_n - 12y_n)"),
            S("**Step 1** from $(y_0, v_0) = (0, 0)$.", r"y_1 = 0 + 0 = 0, \qquad v_1 = 0 + 0.1(6) = 0.6"),
            S("**Step 2** from $(y_1, v_1) = (0, 0.6)$.", r"y_2 = 0 + 0.1(0.6) = 0.06, \qquad v_2 = 0.6 + 0.1(6 - 4.2 - 0) = 0.78"),
        ],
        r"$y(0.2) \approx 0.06$ and $y'(0.2) \approx 0.78$.",
    )

    # =========================================================================
    # EULER & RK2 PRACTICE
    # =========================================================================
    b.H3("Practice · Euler & RK2")

    b.PR(
        "Practice N1 · Two steps of Euler & Modified Euler (including negative h)",
        r"For $y' = y - t$ with $y(2) = 3$, estimate $y(1.6)$ in two steps ($h = -0.2$) using (a) Forward Euler and (b) one step of Modified Euler to $t = 1.8$.",
        [
            S("**(a) Step 1** ($t_0 = 2, y_0 = 3, h = -0.2$): $k_1 = -0.2(3 - 2) = -0.2$.", r"y_1 = 3 - 0.2 = 2.8 \quad (\text{at } t_1 = 1.8)"),
            S("**(a) Step 2** ($t_1 = 1.8, y_1 = 2.8$): $k_1 = -0.2(2.8 - 1.8) = -0.2$.", r"y_2 = 2.8 - 0.2 = 2.6 \quad (\text{at } t_2 = 1.6)"),
            S("**(b) Modified Euler to $t = 1.8$:** $k_1 = -0.2$, endpoint $(1.8, 2.8) \\implies k_2 = -0.2(2.8 - 1.8) = -0.2$.", r"y_1 = 3 + \frac{-0.2 + (-0.2)}{2} = 2.8"),
        ],
        r"(a) $y(1.6) \approx 2.6$; (b) $y(1.8) \approx 2.8$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice N2 · Step a 2×2 system twice with Euler",
        r"Use Forward Euler with $h = 0.1$ for $x' = y,\; y' = -x$ starting from $(x_0, y_0) = (1, 0)$. Estimate $(x(0.2), y(0.2))$.",
        [
            S("**Step 1** from $(1, 0)$: slope is $(0, -1)$.", r"(x_1, y_1) = (1, 0) + 0.1(0, -1) = (1, -0.1)"),
            S("**Step 2** from $(1, -0.1)$: slope is $(-0.1, -1)$.", r"(x_2, y_2) = (1, -0.1) + 0.1(-0.1, -1) = (0.99, -0.2)"),
        ],
        r"$(x(0.2), y(0.2)) \approx (0.99, -0.2)$.",
        difficulty="introductory",
    )

    b.PR(
        "Practice N3 · Error scaling when halving h",
        r"At step size $h$, the global errors at $t = 1$ are $0.04$ for Forward Euler and $0.0016$ for Midpoint. Estimate both errors when the step size is cut to $h/2$.",
        [
            S("**Euler is $O(|h|)$:** halving $h$ divides global error by $2$.", r"0.04 / 2 = 0.02"),
            S("**Midpoint is $O(|h|^2)$:** halving $h$ divides global error by $2^2 = 4$.", r"0.0016 / 4 = 0.0004"),
        ],
        r"$0.02$ for Euler and $0.0004$ for Midpoint.",
        difficulty="introductory",
    )

    return b.blocks


def _steps_md(items: list[dict]) -> str:
    return "\n".join(
        f"{i}. {s['explanation']}" + (f"\n\n   $${s['latex']}$$" if s.get("latex") else "")
        for i, s in enumerate(items, 1)
    )


def _block_md(b: dict) -> str:
    t = b["type"]
    if t == "heading":
        return "#" * b["level"] + " " + b["text"]
    if t == "paragraph":
        return b["text"]
    if t == "callout":
        return "> " + b["text"].replace("\n", "\n> ")
    if t == "equation":
        return f"$$\n{b['latex']}\n$$"
    if t == "list":
        return "\n".join((f"{i}. " if b["ordered"] else "- ") + x for i, x in enumerate(b["items"], 1))
    if t == "table":
        head = "| " + " | ".join(b["columns"]) + " |\n|" + "---|" * len(b["columns"])
        return head + "\n" + "\n".join("| " + " | ".join(c.replace("\n", " ") for c in r) + " |" for r in b["rows"])
    if t == "worked_example":
        return f"**Example: {b['title']}**\n\n{b['prompt']}\n\n{_steps_md(b['steps'])}\n\n**Answer:** {b['answer']}"
    if t == "practice_problem":
        body = _steps_md(b["steps"]) if b.get("steps") else b.get("solution", "")
        return (
            f"**Problem: {b.get('title', '')}** ({b['difficulty']})\n\n"
            f"{b['prompt']}\n\n<details><summary>Solution</summary>\n\n{body}\n\n"
            f"**Answer:** {b.get('answer', '')}\n\n</details>"
        )
    return ""


def publish() -> None:
    import json
    import sqlite3

    # Load original rev 10 so B (ODEs), C (Uniqueness), D (Circuits), E4 (Signal energy/power),
    # Extra practice, Practice bank (30 problems), Final run, and Tutorials T1-T10 are 100% preserved!
    with sqlite3.connect(".openlecture/workspace.sqlite3") as conn:
        row = conn.execute(
            "SELECT payload FROM document_revisions WHERE document_id=? AND revision=10",
            (FINAL_GUIDE_ID,),
        ).fetchone()
    rev10 = json.loads(row[0])["blocks"]

    start_blocks = [dict(x) for x in rev10[0:5]]
    start_blocks[2] = dict(start_blocks[2])
    start_blocks[2]["text"] = (
        "Start with B if the early ODE methods feel rusty. Go to E, F, and G for the later material. "
        "Click **Formula sheet** in the toolbar to open the draggable Laplace sheet. "
        "After the lessons, use the final run to practice choosing the method, or go straight to the tutorial review at the end."
    )
    start_blocks[3] = dict(start_blocks[3])
    start_blocks[3]["text"] = (
        "**Lessons** · [B Differential equations](#b) · [C Uniqueness](#c) · [D Circuits](#d) · "
        "[E Laplace transforms](#e) · [F Linear systems](#f) · [G Euler & RK2](#g)"
    )

    bcd_blocks = rev10[5:76]          # B (ODEs B1-B7), C (Uniqueness), D (Circuits)
    e4_energy = rev10[109:115]        # E4 · Find signal energy and average power
    tail_blocks = rev10[147:249]      # Extra practice, Practice bank (30), Final run, Tutorials T1-T10

    blocks = (
        start_blocks
        + bcd_blocks
        + build_laplace()
        + e4_energy
        + build_linear()
        + build_euler()
        + tail_blocks
    )
    print(f"Assembled {len(blocks)} blocks (preserved {len(bcd_blocks) + len(e4_energy) + len(tail_blocks)} blocks from rev 10).")

    ws = Workspace(Settings(agent_runner=False))
    try:
        doc = ws.read_document(COURSE_ID, FINAL_GUIDE_ID)
        old_ids = [blk["id"] for blk in doc["blocks"]]
        ops = [{"op": "remove", "block_id": bid} for bid in old_ids]
        prev_id = None
        for blk in blocks:
            op: dict = {"op": "insert", "block": blk}
            if prev_id is not None:
                op["after_id"] = prev_id
            ops.append(op)
            prev_id = blk["id"]

        rev = doc["revision"]
        for i in range(0, len(ops), 90):
            chunk = ops[i : i + 90]
            edit = DocumentEdit(expected_revision=rev, actor="agent", operations=chunk)
            doc = ws.edit_document(COURSE_ID, FINAL_GUIDE_ID, edit)
            rev = doc["revision"]
        print(f"Updated '{doc['title']}' to revision {doc['revision']} ({len(doc['blocks'])} blocks).")

        md = f"# {doc['title']}\n\n" + "\n\n".join(filter(None, (_block_md(b) for b in doc["blocks"]))) + "\n"
        out = Path("notes/Final-Study-Guide.md")
        out.write_text(md, encoding="utf-8", newline="\n")
        print(f"Exported {out} ({len(md.splitlines())} lines).")
    finally:
        ws.close()


if __name__ == "__main__":
    publish()
