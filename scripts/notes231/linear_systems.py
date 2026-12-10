"""Build the ELEC 231 linear systems study note. Pass --publish to save it in OpenLecture."""

import sqlite3
from contextlib import closing
from pathlib import Path

from lib231 import COURSE, Doc, S


D = Doc("systems", "Linear Systems and Phase Portraits — Today and Later",
        ["linear_systems", "phase_portraits", "variation_of_parameters", "numerical_methods"])
GUIDE = f"/courses/{COURSE}/docs/f3002276-03ae-4e21-b73e-fc859664735c"
SOURCES = f"/courses/{COURSE}/sources"
WORKSPACE = Path(__file__).resolve().parents[2] / ".openlecture" / "workspace.sqlite3"

SOURCE_IDS = {
    "W9": "9d9ef846-9e89-4a8b-92c6-346be22065cc",
    "W10": "c1073cb7-9c86-4eed-8573-a33962a97873",
    "W11": "65bb6ea1-befd-4da6-907f-2169227a4bad",
    "W12": "fb14ce0a-0dba-4df2-9c5c-912df4acea96",
    "P9": "d83498ae-8bed-4609-afee-0451cc578faf",
    "P10": "95e6b15e-2d89-45e8-8287-f23c33c837b3",
    "P11": "d893a475-855d-4bcd-8fa5-79ebf471cb8c",
    "P12": "a59f0fe3-2b6c-4d6c-9071-574eeecbcc39",
    "T8": "d5348bae-9195-4934-b1a9-f6a1bfa43f4c",
    "T9": "0895bc9e-21e1-40c7-b35e-e825f82711f0",
    "T10": "cd11ff4a-1230-41ec-80db-5f09ae09599f",
}


def citations(tag, *pages):
    with closing(sqlite3.connect(WORKSPACE.as_uri() + "?mode=ro", uri=True)) as db:
        result = []
        for page in pages:
            version, chunk_id = db.execute(
                """SELECT c.version, c.id FROM chunks c JOIN sources s
                   ON s.id = c.source_id AND s.current_version = c.version
                   WHERE c.source_id = ? AND c.page = ?
                   ORDER BY (c.method = 'pymupdf') DESC, length(c.text) DESC, c.id LIMIT 1""",
                (SOURCE_IDS[tag], page),
            ).fetchone()
            result.append(dict(source_id=SOURCE_IDS[tag], version=version, chunk_id=chunk_id))
        return result


def source_link(tag, label, page=1):
    return f"[{label}]({SOURCES}/{SOURCE_IDS[tag]}?page={page})"


D.H("Today · Foundations")
D.P(r"In $y'=-2y$, one number tells you how fast $y$ changes. In $X'=AX$, two numbers describe "
    r"the state and $A$ tells you how both change. On the final, the same matrix can lead to several different asks.")
D.T(["If the question asks you to…", "What to write on paper"], [
    ["Express an ODE as a first-order system", "[A](#a) Write the state, its two derivatives, the matrix, and any input or initial data."],
    ["Find eigenvalues and eigenvectors", "[B](#b) Write the characteristic equation, then solve one vector equation per root."],
    ["Find a general solution or solve an IVP", "[C](#c) Write two independent modes. Use both entries of the start for an IVP."],
    ["Classify or sketch the origin", "[D](#d) Find the eigenvalue type. Add the eigenvector arrows or show a test arrow for rotation."],
    ["Handle complex, repeated or zero roots", "[E](#e) Pick the right second mode or identify the equilibrium line."],
    ["Find a particular solution by variation of parameters", "[F](#f) Normalize, find the homogeneous modes and integrate the weights."],
    ["Approximate a value using a step size", "[H](#h) Write the update for the named method and show the first step."],
])
D.P("Today, work through A–D and finish with the exit check. Aim to do one problem per section on paper, "
    "then use the extra problems where you get stuck. ★ marks a lecture or pre-tutorial problem. "
    "[Later](#later) has the remaining methods, the Weeks 9–12 checklist and a [timed final run](#i).")

D.H("A · Write the state and the matrix", level=2)
D.P(r"The **state** $X=(x_1,x_2)^T$ is a column holding the two values at one instant. "
    r"If the original unknown is $y$, take $x_1=y$ and $x_2=y'$. Knowing position and velocity lets you start the ODE.")
D.EQ(r"y''+ay'+by=f(t)")
D.EQ(r"X'=\begin{pmatrix}0&1\\-b&-a\end{pmatrix}X+\binom{0}{f(t)}")
D.P(r"The first row says $x_1'=x_2$. The second row comes from isolating $y''$. "
    r"Put the starting values for $y$ and $y'$ in the same order as the state.")
D.EX("★ Week 10 lecture · Set up a forced equation",
     r"Write $2y''+3y'-2y=te^{-2t}$ as $X'=AX+g(t)$, with starting values $y=0$ and $y'=-2$ at time zero.",
     [S(r"**Isolate the highest derivative.** Divide every term by $2$.",
        r"y''=y-\tfrac32 y'+\tfrac12 te^{-2t}"),
      S(r"**Build the two rows.** $x_1'=x_2$. In $x_2'=y''$, the coefficients on $x_1,x_2$ are $1,-3/2$.",
        r"A=\begin{pmatrix}0&1\\1&-3/2\end{pmatrix}"),
      S(r"**Carry the input and starting point.** The input enters the second equation, where we isolated $y''$.",
        r"g(t)=\binom{0}{te^{-2t}/2},\qquad X(0)=\binom{0}{-2}")],
     r"$X'=AX+g(t)$ with the matrix, input and starting state above.", citations("W10", 1))
D.PR("Move the terms before reading the rows",
     r"Write $x'+3x=2y$ and $y'-x=-4y+e^t$ as $X'=AX+g(t)$ with $X=(x,y)^T$. "
     r"What part is homogeneous?",
     [S(r"**Isolate both derivatives.** Keep the columns in $x,y$ order.", (r"x'=-3x+2y", r"y'=x-4y+e^t")),
      S(r"**Split the matrix and the input.** The homogeneous system keeps the terms that depend on the state.", "")],
     r"$A=\begin{pmatrix}-3&2\\1&-4\end{pmatrix}$, $g(t)=\binom{0}{e^t}$. The homogeneous system is $X'=AX$.",
     label="Try it A")
D.PR("Read the scalar ODE back from a system",
     r"You are given $X'=\begin{pmatrix}0&1\\-6&-5\end{pmatrix}X+\binom{0}{3\cos t}$ "
     r"and $X(1)=(2,-3)^T$. Find the scalar IVP for $y=x_1$.",
     [S(r"**Read the first row.** $x_1'=x_2$, so $x_2=y'$ and $x_2'=y''$."),
      S(r"**Read the second row.** Substitute $y$ and $y'$, then move them to the left. Both initial values are at time $1$.")],
     r"$y''+5y'+6y=3\cos t$, with $y(1)=2$ and $y'(1)=-3$.", label="Extra A")

D.H("B · Find eigenvalues and eigenvectors", level=2)
D.P(r"Try starting on a line through the origin. If $Av=\lambda v$, then the velocity at any point on "
    r"that line stays along the line. The nonzero vector $v$ gives the direction. The number $\lambda$ gives "
    r"the growth or decay rate.")
D.EQ(r"Av=\lambda v \quad\Rightarrow\quad X(t)=e^{\lambda t}v")
D.P(r"Why the exponential works. Differentiating it multiplies it by $\lambda$, exactly what $A$ does to $v$. "
    r"Each such solution is called a **mode**.")
D.STEPS("Find the two modes", [
    (r"A=\begin{pmatrix}0&1\\2&-1\end{pmatrix}",
     r"The second row comes from $x_2'=2x_1-x_2$."),
    (r"\det\hl{(A-\lambda I)}=\lambda^2+\lambda-2",
     r"Subtract $\lambda$ from each diagonal entry. The determinant must vanish for a nonzero vector to solve $(A-\lambda I)v=0$."),
    (r"(\lambda-1)(\lambda+2)=0\quad\Rightarrow\quad\hl{\lambda=1,-2}",
     r"Factor the quadratic to get the two rates."),
    (r"\hl{-\lambda v_1+v_2=0}",
     r"Use the first row of $(A-\lambda I)v=0$. Choose $v_1=1$ here, then the row says $v_2=\lambda$."),
    (r"\hl{v_+=\binom{1}{1},\quad v_-=\binom{1}{-2}}",
     r"Check the two vectors by multiplying each one by $A$."),
])
D.P(r"The scale of an eigenvector is free. If a row forces $v_1=0$, choose a nonzero value for the other "
    r"entry and check both rows. For a $2\times2$ matrix, the two roots should add to the trace (sum of diagonal "
    r"entries) and multiply to the determinant.")
D.BOX("A 2×2 shortcut when you want the roots fast",
      r"For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, write "
      r"$\lambda^2-(a+d)\lambda+(ad-bc)=0$. "
      r"For example, $A=\begin{pmatrix}-4&2\\3&1\end{pmatrix}$ has trace $-3$ and determinant $-10$, "
      r"so the polynomial is $\lambda^2+3\lambda-10=(\lambda+5)(\lambda-2)$. "
      r"Plug a proposed direction into $Av=\lambda v$ to check both entries.")
D.PR("An eigenvector with first entry zero",
     r"Find both eigenvalues and one eigenvector for each of $A=\begin{pmatrix}-3&0\\2&-1\end{pmatrix}$.",
     [S(r"**Find the rates.** In this triangular matrix the determinant is the product of the diagonal terms.",
        r"(-3-\lambda)(-1-\lambda)=0"),
      S(r"**Find the directions.** For $-3$, the second row gives $2v_1+2v_2=0$. For $-1$, the first row gives $-2v_1=0$.",
        r"v_{-3}=\binom{1}{-1},\qquad v_{-1}=\binom{0}{1}")],
     r"$\lambda=-3$ with direction $(1,-1)^T$ and $\lambda=-1$ with direction $(0,1)^T$.", label="Try it B")

D.H("C · Solve a system with two real rates", level=2)
D.P(r"Two distinct real eigenvalues give two independent directions. Add their modes, then split the starting "
    r"state into those directions. At $t=0$ both exponentials are $1$.")
D.EQ(r"X(t)=c_1e^{\lambda_1 t}v_1+c_2e^{\lambda_2 t}v_2,\qquad X(0)=c_1v_1+c_2v_2")
D.CO("tip", "For a general solution, stop with two free constants. For an initial value problem (IVP), "
     "match both coordinates and substitute the constants back. If the question asks for the original scalar function, take the first component.")
D.EX("Use the starting point to mix the two modes",
     r"Use Part B’s $A=\begin{pmatrix}0&1\\2&-1\end{pmatrix}$ to solve $X'=AX$ with $X(0)=(2,-1)^T$.",
     [S(r"**Write the mix.** Keep each rate with its own vector.", r"X=c_+e^t\binom{1}{1}+c_-e^{-2t}\binom{1}{-2}"),
      S(r"**Match both entries at zero.** The first entry gives the sum. The second entry weights $c_-$ by $-2$.",
        r"c_++c_-=2,\qquad c_+-2c_-=-1"),
      S(r"**Solve and check.** Subtract the second equation from the first to find $c_-=1$, then $c_+=1$. "
        r"The vectors add to $(2,-1)^T$ at $t=0$.")],
     r"X(t)=e^t\binom{1}{1}+e^{-2t}\binom{1}{-2}")
D.EX("Start from an ODE and finish with y(t)",
     r"Solve $y''+5y'+6y=0$ with $y(0)=1$ and $y'(0)=-4$ using a state system.",
     [S(r"**Build the state.** The second row comes from $y''=-6y-5y'$.",
        r"A=\begin{pmatrix}0&1\\-6&-5\end{pmatrix},\qquad X(0)=\binom{1}{-4}"),
      S(r"**Find the rates and vectors.** $(\lambda+2)(\lambda+3)=0$. The first row gives $v_2=\lambda v_1$.",
        r"v_{-2}=\binom{1}{-2},\qquad v_{-3}=\binom{1}{-3}"),
      S(r"**Match the state at zero.** $c_1+c_2=1$ and $-2c_1-3c_2=-4$ give $c_1=-1$, $c_2=2$."),
      S(r"**Read the first entry.** At zero, $y=2-1=1$ and $y'=2-6=-4$.")],
     r"y(t)=-e^{-2t}+2e^{-3t}")
D.BOX("When the initial values are at t₀",
      r"Use $e^{\lambda(t-t_0)}v$ for each mode so both exponential factors are $1$ at $t=t_0$. "
      r"For example, with $A=\operatorname{diag}(-1,-2)$ and $X(1)=(3,4)^T$, "
      r"the solution is $(3e^{-(t-1)},\,4e^{-2(t-1)})^T$. The vector at $t=1$ immediately checks your constants.")
D.PR("State variables and two real modes",
     r"For $y''+7y'+12y=0$, use $x_1=y,\ x_2=y'$ to build $X'=AX$ and solve for the general $X(t)$.",
     [S(r"**Write the matrix.** $x_1'=x_2$ and $x_2'=-12x_1-7x_2$.",
        r"A=\begin{pmatrix}0&1\\-12&-7\end{pmatrix}"),
      S(r"**Factor.** The first row of $(A-\lambda I)v=0$ gives $v_2=\lambda v_1$.",
        r"\det(A-\lambda I)=(\lambda+3)(\lambda+4)"),
      S(r"**Add the modes.** Both multipliers remain free. Read $y$ from the top entry.")],
     r"X(t)=c_1e^{-3t}\binom{1}{-3}+c_2e^{-4t}\binom{1}{-4}",
     cites=citations("T9", 1), label="★ Pre-tutorial 9")
D.PR("Use initial values in a coupled system",
     r"Solve $x'+5x-4y=0$, $y'-x+2y=0$ from $(x(0),y(0))=(3,-2)$ using matrices. "
     r"Spiegel, Applied Differential Equations, Ch. 11 §§2–6, A Exercise 1(a), printed p. 528.",
     [S(r"**Build and factor.** The rows of $A$ are $(-5,4)$ and $(1,-2)$.",
        (r"\det(A-\lambda I)=\lambda^2+7\lambda+6", r"=(\lambda+1)(\lambda+6)")),
      S(r"**Find the vectors.** Use $v_1=(2+\lambda)v_2$ from the second row.",
        r"v_{-1}=\binom{1}{1},\qquad v_{-6}=\binom{-4}{1}"),
      S(r"**Match the start.** $c_1-4c_2=3$ and $c_1+c_2=-2$, so $c_1=c_2=-1$.")],
     r"X(t)=-e^{-t}\binom{1}{1}-e^{-6t}\binom{-4}{1}",
     cites=citations("P10", 1), label="W10 Practice 1")

D.H("D · Sketch the phase portrait", level=2)
D.P(r"Put $x_1$ on the horizontal axis and $x_2$ on the vertical axis. Each curve traces one moving state. "
    r"An arrow at $X$ points in the direction of $AX$. For the homogeneous system, the origin stays put ($A0=0$).")
D.T(["Eigenvalues", "What to draw"], [
    ["Two distinct negative real rates", "Stable node (sink). Both eigenvector lines point in."],
    ["Two distinct positive real rates", "Unstable node (source). Both lines point out."],
    ["Real rates with opposite signs", "Saddle. Negative line in, positive line out."],
    [r"$\alpha\pm j\beta$, $\alpha<0$ or $\alpha>0$", "Spiral in or out, respectively. Test the right axis for rotation."],
    [r"$\pm j\beta$ with $\beta\ne0$", "Center. Draw closed loops and mark rotation."],
], citations("W11", 2, 4, 5))
D.P(r"For real modes, draw each eigenvector line through the origin. Mark arrows on both halves of each line. "
    r"For a distinct-root sink, most curves come in tangent to the slower line. For a saddle, most curves turn "
    r"toward the outgoing line as time increases.")
D.EX("Draw a stable node with two different decay rates",
     r"Sketch the portrait of $X'=AX$ for Part C’s $A=\begin{pmatrix}0&1\\-6&-5\end{pmatrix}$. "
     r"Include the trajectory through $(1,-4)$.",
     [S(r"**Draw the two lines.** The vectors $(1,-2)^T$ and $(1,-3)^T$ give $x_2=-2x_1$ and $x_2=-3x_1$. "
        r"Both rates are negative, so all four rays point inward."),
      S(r"**Start the given curve.** At $(1,-4)$, the velocity $A(1,-4)^T=(-4,14)^T$ points up and left."),
      S(r"**Show how the curve ends.** The $e^{-3t}$ term fades faster. The remaining coefficient of $(1,-2)^T$ "
        r"is negative, so the given curve approaches along the upper-left ray of the slow line.")],
     r"Stable node with inward arrows and slow line $x_2=-2x_1$.")
D.GRAPH(r'''
title "The same saddle you solved in Part C"
x -2.8 2.8 label="$x_1$"
y -2.8 2.8 label="$x_2$"
equal
slider T -0.24 0.9 0 step=0.02 label="$t$" animate
curve "x" color=1 label="outgoing line"
curve "-2*x" color=3 label="incoming line"
param "exp(s)+exp(-2*s)" "exp(s)-2*exp(-2*s)" -0.52 0.96 color=2 label="trajectory"
let P "exp(T)+exp(-2*T)"
let Q "exp(T)-2*exp(-2*T)"
point "P" "Q" color=2
arrow "P+0.12*Q" "Q+0.12*(2*P-Q)" x0="P" y0="Q" color=2
arrow "1.15" "1.15" x0="0.7" y0="0.7" color=1
arrow "-1.15" "-1.15" x0="-0.7" y0="-0.7" color=1
arrow "0.55" "-1.1" x0="0.85" y0="-1.7" color=3
arrow "-0.55" "1.1" x0="-0.85" y0="1.7" color=3
''', r"**Which line does the trajectory turn toward?** Start at $t=0$ and move the slider to see the $e^t$ mode take over.")
D.EX("★ Week 11 lecture · A spiral’s direction",
     r"Classify the origin for $x_1'=-x_1/2+x_2,\ x_2'=-x_1-x_2/2$, and mark the rotation.",
     [S(r"**Find the pair.** $j$ is the imaginary unit, so $j^2=-1$. The real part $-1/2$ makes the orbit shrink.",
        (r"(\lambda+1/2)^2+1=0", r"\lambda=-1/2\pm j")),
      S(r"**Test the right-hand axis.** At $(1,0)$ the vertical component is negative. Moving down from the right means clockwise.",
        r"A\binom{1}{0}=\binom{-1/2}{-1}")],
     "A clockwise spiral sink.", citations("W11", 4, 5))
D.PR("Set up and sketch a spiral",
     r"Use $x_1=y,\ x_2=y'$ for $y''+y'+y=0$. Find the matrix, find the eigenvalues and sketch the phase portrait.",
     [S(r"**Read the rows.** $x_1'=x_2$ and $x_2'=-x_1-x_2$.", r"A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}"),
      S(r"**Classify.** The characteristic polynomial is $\lambda^2+\lambda+1$. The real part is negative.",
        r"\lambda=\frac{-1\pm j\sqrt{3}}2"),
      S(r"**Test rotation.** $A(1,0)^T=(0,-1)^T$. Draw a clockwise curve winding inward.")],
     "A clockwise spiral sink.", cites=citations("T10", 1), label="★ Pre-tutorial 10")
D.PR("Tell a center from a spiral",
     r"For $x'=3y$ and $y'=-3x$, classify the origin and sketch the trajectory through $(1,0)$.",
     [S(r"**Find the pair.** The polynomial is $\lambda^2+9$ so the roots are $\pm3j$. Purely imaginary roots give a center."),
      S(r"**Read the arrow on the right.** At $(1,0)$ the velocity is $(0,-3)$, so the curve goes clockwise."),
      S(r"**Check the shape.** The derivative of $x^2+y^2$ is $2x(3y)+2y(-3x)=0$. The curve through $(1,0)$ is a unit circle.")],
     "A clockwise center. Draw the unit circle with a downward arrow on its right side.", label="Extra D")
D.PR("Solve and sketch from scratch",
     r"Solve $x'=x+2y$, $y'=-y$ with $(x(0),y(0))=(1,1)$. Classify the origin and mark both eigenvector lines and arrows.",
     [S(r"**Read the rates.** $A$ is triangular, with rates $1$ and $-1$.", r"A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}"),
      S(r"**Find the directions and the weights.** Use $v_+=(1,0)^T$ and $v_-=(-1,1)^T$. "
        r"The second entry fixes $c_-=1$ and the first gives $c_+=2$."),
      S(r"**Draw the saddle.** On $y=0$, arrow away from the origin. On $y=-x$, arrow toward it. The path from "
        r"$(1,1)$ initially goes down and right because its velocity is $(3,-1)$.")],
     r"$X(t)=2e^t\binom{1}{0}+e^{-t}\binom{-1}{1}$. The origin is a saddle.", label="Exit check")
D.CO("tip", r"**Stop for today** when you can complete the exit check and explain why Pre-tutorial 10 turns clockwise.")

D.H("Later · Remaining methods and Weeks 9–12")
D.P("When you return, start with [E](#e) for the special eigenvalue cases, then [F](#f) for forcing. "
    "Use [G](#g) and [H](#h) to finish the course sheets, then take the [timed final run](#i).")

D.H("E · Complex, repeated and zero eigenvalues", level=2)
D.H("E1 · Build real solutions from complex roots", level=3)
D.P(r"**Complex pair.** Find one eigenvector for $\lambda=\alpha+j\beta$ with $\beta>0$. "
    r"Multiply it by $e^{\alpha t}(\cos\beta t+j\sin\beta t)$, then take the real and imaginary parts "
    r"as two real columns. This works because $A$ is real, so each part alone solves $X'=AX$.")
D.EX("★ Week 10 lecture · Turn a complex mode into two real ones",
     r"Find the real modes of the state system for $y''+2y'+2y=0$.",
     [S(r"**Find the pair.** With $X=(y,y')^T$, the first row gives $v_2=\lambda v_1$.",
        r"\lambda=-1\pm j,\qquad v=\binom{1}{-1+j}\quad(\lambda=-1+j)"),
      S(r"**Multiply and separate.** Use $e^{jt}=\cos t+j\sin t$. Read each part down the column.",
        (r"U=e^{-t}\binom{\cos t}{-\cos t-\sin t}",
         r"V=e^{-t}\binom{\sin t}{\cos t-\sin t}"))],
     r"$X=c_1U+c_2V$. At zero the two real columns are $(1,-1)^T$ and $(0,1)^T$.",
     citations("W10", 5, 6))
D.PR("Find the real modes and use a starting point",
     r"Solve $x'=-x+5y$ and $y'=-4x-5y$ using matrices. Then find the solution through $(0,2)$ "
     r"and the direction of rotation. The starting point and sketch are added to the assigned exercise "
     r"from Spiegel, Ch. 11 §§2–6, A Exercise 1(b).",
     [S(r"**Find one eigenpair.** $\lambda^2+6\lambda+25=0$ gives $-3\pm4j$. Use the positive imaginary root. "
        r"The first row gives $5v_2=(-2+4j)v_1$.",
        r"\lambda=-3+4j,\qquad v=\binom{5}{-2+4j}"),
      S(r"**Build two real columns.** Multiply $v$ by $e^{-3t}(\cos4t+j\sin4t)$ and separate the parts.",
        (r"U=e^{-3t}\binom{5\cos4t}{-2\cos4t-4\sin4t}",
         r"V=e^{-3t}\binom{5\sin4t}{-2\sin4t+4\cos4t}")),
      S(r"**Match the initial point and read the rotation.** $U(0)=(5,-2)^T$, $V(0)=(0,4)^T$, so "
        r"$c_1=0,c_2=1/2$. The vertical entry of $A(1,0)^T$ is $-4$, so it turns clockwise.")],
     r"$X=c_1U+c_2V$ in general. The requested trajectory is $X=V/2$, a clockwise spiral into the origin.",
     cites=citations("P10", 2), label="W10 Practice 3")
D.H("E2 · Decide how many eigenvectors a repeated root gives", level=3)
D.P(r"**Repeated real rate.** Find the eigenvectors before choosing a formula. If there are two independent "
    r"ones, use $e^{\lambda t}$ times each. For example, $A=-2I$ has the two coordinate directions. "
    r"If you find only one direction $v$, solve $(A-\lambda I)w=v$.")
D.EQ(r"U=e^{\lambda t}v,\qquad V=e^{\lambda t}(tv+w)")
D.P(r"The derivative of $tv+w$ supplies the extra $v$ that matches $(A-\lambda I)w$. "
    r"With one eigenvector line and a nonzero real rate, draw a repeated-root node with generic curves "
    r"tangent to that line near the origin.")
D.PR("Recover a missing mode and use the initial state",
     r"Solve $X'=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}X$ with $X(0)=(3,1)^T$.",
     [S(r"**Find the eigenvector.** At $\lambda=-2$ the first row of $A+2I$ gives $v_2=0$. Choose $v=(1,0)^T$."),
      S(r"**Find the second vector.** $(A+2I)w=v$ gives $w_2=1$. Choose $w_1=0$.",
        r"V=e^{-2t}\binom{t}{1}"),
      S(r"**Use the initial point.** The columns at zero are the two coordinate vectors, so the weights are $3$ and $1$.")],
     r"X(t)=e^{-2t}\binom{3+t}{1}", label="Original")
D.H("E3 · Check zero roots and coupled derivatives", level=3)
D.P(r"**Zero rate.** A zero mode stays constant because $e^{0t}=1$. Every vector in $\ker A$ "
    r"(the set of $X$ with $AX=0$) is an equilibrium. With $A=\operatorname{diag}(0,-1)$, "
    r"for example, each state approaches its own point on the horizontal axis.")
D.PR("Find where a zero mode leaves the state",
     r"For $x'=2x-3y$ and $y'=2x-3y$, solve the general system using matrices. Then find where the "
     r"added initial state $(0,1)$ goes as $t\to\infty$. Spiegel, Ch. 11 §§2–6, A Exercise 1(c).",
     [S(r"**Read the rates.** The determinant of $A$ is zero and the trace is $-1$, so the rates are $0$ and $-1$."),
      S(r"**Read the directions.** For the zero rate solve $2x-3y=0$, giving $v_0=(3,2)^T$. "
        r"For $-1$ use $v_{-1}=(1,1)^T$."),
      S(r"**Use the start.** $3c_0+c_1=0$ and $2c_0+c_1=1$ give $c_0=-1,c_1=3$. The decaying part goes to zero.")],
     r"$X=c_0(3,2)^T+c_1e^{-t}(1,1)^T$. From $(0,1)$ the limit is $(-3,-2)^T$.",
     cites=citations("P10", 1), label="W10 Practice 2")
D.P(r"If both derivatives appear in each equation, isolate $x',y'$ before reading $A$. In matrix form you "
    r"have $MX'=BX$. With invertible $M$, row-reduce $[M\mid B]$ to $[I\mid A]$.")
D.EX("W10 Practice 4 · Isolate coupled derivatives",
     r"Solve $2x'+y'=2x+7y$ and $3x'+2y'=2x+8y$ using matrices.",
     [S(r"**Isolate $x'$.** Double the first equation and subtract the second. Put $x'$ back into the first equation to get $y'$.",
        r"x'=2x+6y,\qquad y'=-2x-5y"),
      S(r"**Find the rates.** Read the matrix after isolating the derivatives. The trace is $-3$ and determinant is $2$.",
        r"\lambda^2+3\lambda+2=(\lambda+1)(\lambda+2)"),
      S(r"**Use the first row of each eigenvector equation.** For $-1$, $3v_1+6v_2=0$. "
        r"For $-2$, $4v_1+6v_2=0$. Check both vectors using the second row.")],
     r"X=c_1 e^{-t}\binom{-2}{1}+c_2 e^{-2t}\binom{-3}{2}", citations("P10", 2))
D.P(r"Try the same setup on W11 Practice 5 in [G](#g), then classify its eigenvalues and check the direction of rotation.")

D.H("F · Variation of parameters", level=2)
D.P(r"With forcing, start by solving the zero-input equation. Its constants pick the starting mix. "
    r"Varying those constants over time lets the mix respond to the input.")
D.P(r"**Normalize first.** Divide through so the coefficient of $y''$ is $1$. Call the resulting right-hand "
    r"side $f(t)$. Find two independent homogeneous solutions $y_1,y_2$ and work on an interval where the coefficients and forcing are continuous.")
D.EQ(r"W=y_1y_2'-y_1'y_2,\qquad u_1'=-\frac{y_2 f}{W},\quad u_2'=\frac{y_1 f}{W}")
D.P(r"The **Wronskian** $W$ is the determinant of the two solution columns $(y_1,y_1')^T$ and $(y_2,y_2')^T$. "
    r"The formulas choose $u_1',u_2'$ so the added motion supplies the forcing. Integrate once each and use "
    r"$y_p=u_1y_1+u_2y_2$. You can choose zero constants of integration because $c_1y_1+c_2y_2$ already supplies them.",
    citations("W11", 6))
D.T(["Question asks for…", "Where to stop"], [
    ["A particular solution", r"Give one $y_p$ and check it against the forced ODE."],
    ["The general solution", r"Add $c_1y_1+c_2y_2$ to $y_p$."],
    ["The solution with initial values", r"Use both initial values on the full $y=y_h+y_p$."],
])
D.P(r"When initial values are given at $t_0$, you can integrate from $t_0$ to $t$. Both $u_i(t_0)$ then "
    r"equal zero, and $y_p(t_0)=y_p'(t_0)=0$. The homogeneous part carries the starting values.")
D.EX("★ Week 11 Example 11.1 · A forced oscillator",
     r"Use variation of parameters on $y''+y=3+3\cos(2t)$.",
     [S(r"**Find the columns.** Use $y_1=\cos t,\ y_2=\sin t$, so $W=1$. The forcing simplifies to $6\cos^2t$."),
      S(r"**Find the slopes.** The first gets the minus sign.",
        r"u_1'=-6\sin t\cos^2t,\qquad u_2'=6\cos^3t"),
      S(r"**Integrate.** Substitute $\cos t$ in the first. For the second, write $\cos^2t=1-\sin^2t$ and substitute $\sin t$.",
        (r"u_1=2\cos^3t", r"u_2=6\sin t-2\sin^3t")),
      S(r"**Combine and check.** $u_1\cos t+u_2\sin t=3-\cos(2t)$. Its second derivative contributes $4\cos(2t)$.")],
     r"y=c_1\cos t+c_2\sin t+3-\cos(2t)", citations("W11", 7))
D.PR("Normalize and handle a repeated root",
     r"Find the particular solution of $2y''+8y'+8y=4e^{-2t}$ with zero initial values. Use variation of parameters.",
     [S(r"**Divide by two.** The repeated root is $-2$, so the modes are $e^{-2t}$ and $te^{-2t}$. "
        r"Here $f=2e^{-2t}$.", r"W=e^{-4t}"),
      S(r"**Find the slopes and integrate.** Use zero constants.",
        (r"u_1'=-2t,\quad u_2'=2", r"u_1=-t^2,\quad u_2=2t")),
      S(r"**Combine.** The result and its first derivative both vanish at zero. Substitution into the normalized ODE gives $2e^{-2t}$.")],
     r"y_p=t^2e^{-2t}", label="Original")
D.PR("Handle a forcing you cannot match with a polynomial or sinusoid",
     r"Use variation of parameters to find the general solution of $y''+y=\sec x$ on "
     r"$(-\pi/2,\pi/2)$. Then apply the added conditions $y(0)=1$, $y'(0)=-1$. "
     r"Spiegel, Ch. 4 §4.5, A Exercise 2.",
     [S(r"**Find the modes.** $y_1=\cos x$, $y_2=\sin x$, and $W=1$. The forcing is $1/\cos x$."),
      S(r"**Find and integrate the slopes.** The first slope simplifies to $-\tan x$ and the second to $1$.",
        r"u_1=\ln(\cos x),\qquad u_2=x"),
      S(r"**Build the particular solution and use the data.** The chosen $y_p=\cos x\ln(\cos x)+x\sin x$ "
        r"has $y_p(0)=y_p'(0)=0$. The given values fix $c_1=1$ and $c_2=-1$.")],
     r"$y=c_1\cos x+c_2\sin x+\cos x\ln(\cos x)+x\sin x$. For the added IVP, $c_1=1$ and $c_2=-1$.",
     cites=citations("P11", 2), label="W11 Practice 4")
D.BOX("The same idea in matrix notation", r"For $X'=AX+g(t)$, let $\Phi$ have independent homogeneous "
      r"solutions as columns. Try $X=\Phi u$. The product rule gives "
      r"$X'=A\Phi u+\Phi u'$, so $\Phi u'=g(t)$. Solve for the two entries of $u'$, then integrate. "
      r"For $X=(y,y')^T$ the input is $(0,f)^T$, and $\det\Phi$ is the Wronskian above.")
D.BOX("Lecture replay · A repeated root with an unspecified input",
      r"For $y''+4y'+4y=f(t)$ from Week 11, use $y_1=e^{-2t}$ and $y_2=te^{-2t}$. "
      r"Then $W=e^{-4t}$, $u_1'=-te^{2t}f(t)$ and $u_2'=e^{2t}f(t)$. Integrating both from $0$ to $t$ "
      r"and combining gives the zero-initial-data response "
      "\n\n" r"$$" "\n" r"y_p(t)=\int_0^t(t-s)e^{-2(t-s)}f(s)\,ds." "\n" r"$$" "\n\n"
      r"If the problem gives you the impulse response $h(t)=te^{-2t}u(t)$ and asks for the output from rest, "
      r"the same expression is the causal convolution $h*f$. If it specifies variation of parameters, show the two slopes first.")

D.H("G · Finish the course problems from Weeks 9–11", level=2)
D.P("Work by skill. For each row, try the source sheet first and open the matching part of the Final Study Guide after you’ve attempted it. "
    "A problem is done when you can explain the method and fix any mistake on a clean page.")
D.T(["Order", "Problems to complete", "What to check"], [
    ["1 · Real modes", source_link("P10", "W10 #1–2"), "Match the initial state. Explain the constant mode in #2."],
    ["2 · Complex modes", source_link("P10", "W10 #3", 2) + " and " + source_link("P10", "#6", 3),
     "Keep the real and imaginary columns separate."],
    ["3 · Set up harder systems", source_link("P10", "W10 #4", 2) + " and " + source_link("P10", "#5", 3),
     "Isolate the derivatives in #4. Use both initial values in #5."],
    ["4 · Draw the motion", source_link("P11", "W11 #1") + ", " + source_link("P11", "#3", 2) + " and " + source_link("P11", "#5", 3),
     "Draw the eigenvector lines or compute the test arrow."],
    ["5 · Handle forcing", source_link("P11", "W11 #2") + ", " + source_link("P11", "#4", 2) + " and " + source_link("P11", "#6", 3),
     "Check the normalized forcing and substitute the particular solution."],
    ["6 · Return to convolution", source_link("P9", "W9 #1–2") + ", " + source_link("P9", "#3–4", 2) + ", "
     + source_link("P9", "#5", 3) + " and " + source_link("P9", "#6", 4),
     "Find the overlap or switching times. Check the initial and final behaviour."],
])
D.L([
    f"**Lecture replay.** {source_link('W9', 'W9 Example 9.10', 14)} for the state setup, "
    f"{source_link('W10', 'W10 pp. 2–3', 2)} for real modes, and {source_link('W11', 'W11 pp. 8–9', 8)} "
    "for variation of parameters and convolution applied to the same repeated-root ODE.",
    f"**Pre-tutorials.** Finish {source_link('T8', 'T8 (a) and (b)')} for signal energy, power and convolution. "
    "Redo T9 and T10 when you can work without the examples.",
    f"**Worked solutions.** [Week 9]({GUIDE}#week-9-practice) · [Week 10]({GUIDE}#week-10-practice) · "
    f"[Week 11]({GUIDE}#week-11-practice) · [Tutorials]({GUIDE}#tutorials).",
])

D.H("H · Week 12 · Euler and second-order Runge–Kutta", level=2)
D.P(r"For $y'=f(t,y)$, take $N$ equal steps from $t_0$ to $t_{\rm end}$ using "
    r"$h=(t_{\rm end}-t_0)/N$. Keep the sign of $h$ when stepping backwards. "
    r"The practice sheet uses $x$ where we use $t$.")
D.P(r"At each step, start with $k_1=hf(t_n,y_n)$. The Week 12 lecture puts the full step size $h$ "
    r"inside each $k$, so each $k$ is a proposed change in $y$.", citations("W12", 6, 7))
D.T(["Method", "Where to sample again", "Update"], [
    ["Forward Euler", "Use the starting slope once.", r"$y_n+k_1$"],
    ["Modified Euler", r"Predict the endpoint and use $k_2=hf(t_n+h,y_n+k_1)$.", r"$y_n+(k_1+k_2)/2$"],
    ["Midpoint", r"Predict halfway and use $k_2=hf(t_n+h/2,y_n+k_1/2)$.", r"$y_n+k_2$"],
])
D.P(r"Modified Euler averages the starting and predicted endpoint slopes. Midpoint uses a slope from halfway "
    r"and applies it over the full step. The practice sheet also calls these the **average-slope** and **midpoint** methods.")
D.EX("Compare three ways to take one step",
     r"For $y'=t+y^2$ with $y(0)=1$, estimate $y(0.2)$ with each method. The first change is $k_1=0.2(0+1^2)=0.2$.",
     [S(r"**Euler.** Take the full change from the starting slope.", r"y_1=1+0.2=1.2"),
      S(r"**Modified Euler.** From the Euler prediction $(0.2,1.2)$, get $k_2=0.2(0.2+1.2^2)=0.328$.",
        r"y_1=1+(0.2+0.328)/2=1.264"),
      S(r"**Midpoint.** From the half-step prediction $(0.1,1.1)$, get $k_2=0.2(0.1+1.1^2)=0.262$.",
        r"y_1=1+0.262=1.262")],
     "Euler gives 1.2, modified Euler gives 1.264, and midpoint gives 1.262.")
D.BOX("Why the lecture calls both methods second-order",
      r"The lecture writes $k_2=hf(t_n+\alpha h,y_n+\beta k_1)$ and the update as $y_n+ak_1+bk_2$. "
      r"Matching the Taylor terms through $h^2$ gives $a+b=1$ and $\alpha b=\beta b=1/2$. "
      r"Modified Euler uses $a=b=1/2,\ \alpha=\beta=1$. Midpoint uses $a=0,\ b=1,\ \alpha=\beta=1/2$.")
D.T(["Method", "Error in one step from the exact state", "Global error at a fixed final time"], [
    ["Forward Euler", r"$O(|h|^2)$", r"$O(|h|)$"],
    ["Modified Euler and midpoint", r"$O(|h|^3)$", r"$O(|h|^2)$"],
])
D.P(r"For smooth problems with small enough steps, halving $|h|$ typically divides the global error by "
    r"about $2$ for Euler and $4$ for the two second-order methods. Compare at the same final time.")
D.EX("★ Week 12 lecture · Step both states of the forced ODE",
     r"Take two Euler steps of $h=0.1$ for $y''+7y'+12y=6$, starting at $y(0)=y'(0)=0$. "
     r"The homogeneous equation is the one from Pre-tutorial 9.",
     [S(r"**Use the state.** Let $v=y'$. At the start of a step the slopes are $v_n$ and $6-7v_n-12y_n$.",
        (r"y_{n+1}=y_n+0.1v_n", r"v_{n+1}=v_n+0.1(6-7v_n-12y_n)")),
      S(r"**First step.** Both updates use the old row $(y_0,v_0)=(0,0)$.", r"(y_1,v_1)=(0,0.6)"),
      S(r"**Second step.** Now both updates use $(0,0.6)$. The exact $y(0.2)$ from the lecture is about $0.076370$.",
        r"(y_2,v_2)=(0.06,0.78)")],
     r"$y(0.2)\approx0.06$ and $y'(0.2)\approx0.78$ by Euler.", citations("W12", 3, 4, 5))
D.PR("Step a system twice",
     r"Use Euler with $h=0.1$ for $x'=y$, $y'=-x$ starting from $(1,0)$. Estimate $X(0.2)$.",
     [S(r"**Step from $(1,0)$.** The slope vector there is $(0,-1)$.", r"X_1=\binom{1}{-0.1}"),
      S(r"**Recompute both slopes.** At $X_1$ the slope is $(-0.1,-1)$. Update both entries from $X_1$.",
        r"X_2=\binom{1}{-0.1}+0.1\binom{-0.1}{-1}")],
     r"X(0.2)\approx\binom{0.99}{-0.2}", label="Original · Euler")
D.PR("Predict what halving the step buys you",
     r"The global errors at the same final time are $0.04$ for Euler and $0.0016$ for midpoint at step size $h$. "
     r"If the leading error terms dominate, estimate each error at $h/2$.",
     [S(r"**Scale at fixed final time.** Euler has one power of $h$. Midpoint has two.",
        (r"0.04/2=0.02", r"0.0016/2^2=0.0004"))],
     r"$0.02$ for Euler and $0.0004$ for midpoint.", label="Original · Error")

D.P("**Week 12 assigned problems.** Work from the Spiegel practice sheet. "
    "Keep full values between steps and round when reporting the endpoint.")
D.T(["Read or solve", "What to practise"], [
    [source_link("W12", "Lecture pp. 1–5"), "Replay Example 12.1 and the forced-system table. Recompute the next row from the preceding row."],
    [source_link("W12", "Lecture pp. 6–7", 6), "Compare the two choices for the second slope."],
    [source_link("P12", "W12 #1–2"), "Euler and modified Euler with a fixed step count."],
    [source_link("P12", "W12 #3–4", 2), "Compare five and ten steps. Use radians in #3 and a negative step in #4."],
    [source_link("P12", "W12 #5–6", 3), "Compare all three methods in #5. Advance two states together in #6."],
])
D.BOX("Week 12 answer check · #1–2",
      r"**#1.** With $h=0.1$, the first Euler row has $y_1=0$. Modified Euler predicts zero, "
      r"then averages changes $0$ and $0.02$ to give $y_1=0.01$. At $0.5$, Euler gives $0.221020$ "
      r"and modified Euler gives $0.294894$. The exact $y=2e^x-2x-2$ gives $0.297443$."
      "\n\n"
      r"**#2.** Start at $x=1$ with $h=0.1$. The first Euler value is $0.1$. For modified Euler the second "
      r"change is $0.1(1.1^2-0.1)=0.111$, giving $y_1=0.1055$. At $1.6$, Euler gives $0.781703$ "
      r"and modified Euler gives $0.812968$. The exact $y=x^2-2x+2-e^{1-x}$ gives $0.811188$.")
D.BOX("Week 12 answer check · #3–4",
      r"**#3.** Use $f=\sin y$ in radians. With five steps, Euler gives $1.944388$ and modified Euler $1.953061$. "
      r"With ten, they give $1.951092$ and $1.955471$. Separating gives "
      r"$\tan(y/2)=e^x\tan(1/2)$, so the exact endpoint is about $1.956295$."
      "\n\n"
      r"**#4.** Step from $3$ to $1$ with $h=-0.4$ or $-0.2$. With five steps, Euler gives $1.882374$ and "
      r"modified Euler $2.000409$. With ten, they give $1.938096$ and $2.000054$. The implicit solution "
      r"is $2xy-x^2+y^2=7$ by exactness. The branch through $(3,2)$ gives $y(1)=2$.")
D.BOX("Week 12 answer check · #5–6",
      r"**#5.** Use $h=-0.1$ or $-0.05$. With five steps, Euler, modified Euler and midpoint give "
      r"$0.734216,\ 0.854442,\ 0.861414$. With ten they give $0.794784,\ 0.849547,\ 0.850924$. "
      r"A high-accuracy numerical reference is $0.847957$."
      "\n\n"
      r"**#6.** Use $v=y'$ and $v'=x+y$. For $h=0.1$, the first step gives $(y,v)=(0,0)$ at $x=0.1$. "
      r"The second gives $(0,0.01)$ at $x=0.2$. After ten steps, $y(1)\approx0.122532$. "
      r"The exact $y=\sinh x-x$ gives $0.175201$. With $h=0.05$, Euler gives $0.147406$.")
D.H("I · Timed final run", level=2)
D.CO("tip", "Do Questions 1–5 in 45 minutes with the solutions closed. Add Question 6 for another 8 minutes "
     "if you want a Week 9 check. Work on paper and write down the first equation you need before calculating.")
D.PR("Question 1",
     r"Solve $y''-y'-2y=0$, $y(0)=1$, $y'(0)=0$ using a matrix. Sketch the phase portrait with both invariant "
     r"lines, arrows, and the trajectory through the starting point.",
     [S(r"**Build the state.** $x_1=y,\ x_2=y'$. Read the second row from $y''=2y+y'$.",
        r"A=\begin{pmatrix}0&1\\2&1\end{pmatrix}"),
      S(r"**Find both modes.** $(\lambda-2)(\lambda+1)=0$ and $v_2=\lambda v_1$. "
        r"On $x_2=2x_1$ arrows point out. On $x_2=-x_1$ they point in."),
      S(r"**Match the start.** $c_++c_-=1$ and $2c_+-c_-=0$ give $c_+=1/3,c_-=2/3$. "
        r"At $(1,0)$ the initial arrow is $(0,2)$, so the curve goes up and bends toward the outgoing line.")],
     r"$y=\tfrac13e^{2t}+\tfrac23e^{-t}$. The origin is a saddle.", label="Final run")
D.PR("Question 2",
     r"For $x'=x-4y$, $y'=x+y$, find the trajectory through $(0,1)$. Give its phase portrait type and rotation.",
     [S(r"**Find one eigenpair.** Solve $(1-\lambda)^2+4=0$. For $\lambda=1+2j$, take $v=(2,-j)^T$."),
      S(r"**Get real solutions.** The real part of $e^{(1+2j)t}v$ starts at $(2,0)$ and the imaginary part starts at $(0,-1)$. "
        r"Take minus the imaginary part."),
      S(r"**Check the sketch.** The real part of the eigenvalue is positive and $A(1,0)^T=(1,1)^T$. "
        r"The curve expands and goes up from the right-hand axis.")],
     r"$X=e^t(-2\sin 2t,\ \cos 2t)^T$. The portrait is a counterclockwise spiral source.", label="Final run")
D.PR("Question 3",
     r"Solve $x'=-x$, $y'=3x-y$ through $(1,2)$. Show how you get two independent modes.",
     [S(r"**Find the root and direction.** The repeated root is $-1$. The eigenvector equation gives $v=(0,1)^T$."),
      S(r"**Build the missing mode.** Solve $(A+I)w=v$ to get $w=(1/3,0)^T$. "
        r"The second mode is $e^{-t}(tv+w)$."),
      S(r"**Apply the data.** At zero the columns are $v$ and $w$, so the weights are $2$ and $3$.")],
     r"X(t)=e^{-t}\binom{1}{2+3t}", label="Final run")
D.PR("Question 4",
     r"Use variation of parameters to find one particular solution of $2y''-8y=2e^{2t}$.",
     [S(r"**Divide by two.** $y_1=e^{2t}$, $y_2=e^{-2t}$, $W=-4$ and $f=e^{2t}$."),
      S(r"**Integrate the slopes.** $u_1'=1/4$ and $u_2'=-e^{4t}/4$. Choose $u_1=t/4$ and $u_2=-e^{4t}/16$."),
      S(r"**Combine.** The second product is $-e^{2t}/16$, a homogeneous term. "
        r"The first product alone gives $y_p''-4y_p=e^{2t}$.")],
     r"y_p=\tfrac14 te^{2t}", label="Final run")
D.PR("Question 5",
     r"Use one midpoint step to estimate $y(0.8)$ for $y'=t^2-y$ with $y(1)=2$. Show the time, "
     r"value and slope at the estimated midpoint.",
     [S(r"**Use a negative step.** $h=-0.2$ and $k_1=(-0.2)(1-2)=0.2$."),
      S(r"**Sample halfway.** The estimated state is $(0.9,2.1)$ and its slope is $0.9^2-2.1=-1.29$."),
      S(r"**Take the full change.** $k_2=(-0.2)(-1.29)=0.258$. Add it to the starting value of $2$.")],
     r"$y(0.8)\approx2.258$.", label="Final run")
D.PR("Question 6",
     r"A system starts from rest with $h(t)=e^{-t}u(t)$. Find the output for $x(t)=u(t)-u(t-2)$. "
     r"Give the response before and after the switch at $t=2$.",
     [S(r"**Find the response to one step.** Integrate the impulse response from zero to $t$ to get "
        r"$g(t)=(1-e^{-t})u(t)$."),
      S(r"**Shift and subtract.** The input turns off at time $2$, so the output is $g(t)-g(t-2)$."),
      S(r"**Check the switch.** At $t=2$ both formulas give $1-e^{-2}$ and the output decays afterward.")],
     r"$y(t)=1-e^{-t}$ for $0\le t<2$ and $(1-e^{-2})e^{-(t-2)}$ for $t\ge2$. The output is zero before $t=0$.",
     label="Final run · Week 9")
D.P("After grading your work, redo the first missed step from memory. Use [B](#b) for roots, [C](#c) for "
    "initial values, [D](#d) for arrows, [E](#e) for the second mode, [F](#f) for forcing, or [H](#h) for the step updates.")

for block in D.B:
    answer = block.get("answer", "")
    if answer and "$" not in answer and ("\\" in answer or answer.startswith("X(t)=")):
        block["answer"] = "$\\displaystyle " + answer + "$"

if __name__ == "__main__":
    D.save()
