"""Math Methods final, Day 2 (Dec 11): Euler + second-order Runge-Kutta, then a light Laplace/Linear review."""
from lib import *

TITLE = "Final 2 · Euler, Runge–Kutta + Light Review (Sat Dec 12, after Digital)"

B = []
A = B.append
E = B.extend

A(p("**Day 2 of 4.** The new material after Laplace and Linear: **Euler's method** and **second-order Runge–Kutta** "
    "(Week 12). It is mostly plug-and-chug with a table, so it is quick to learn. Then a short mixed review of "
    "yesterday. **About 2.5 hours.**"))
A(note("Nothing in Week 12 is on the formula sheet. **Memorize** the 4 boxed rules below. The **Formula sheet** button "
       "is still there for the review part.", "warning"))
A(tbl(["Section", "What you get asked", "Time"], [
    ["1. Euler's method", "Fill an Euler table for $y'=f(t,y)$", "20 min"],
    ["2. Euler for 2nd-order ODEs", "Split into $y'=u$, $u'=\\dots$, march both", "20 min"],
    ["3. Runge–Kutta 2 (RK2)", "Modified Euler, Midpoint, the $a,b,\\alpha,\\beta$ conditions", "35 min"],
    ["4. Accuracy", "What halving $\\Delta t$ does", "10 min"],
    ["5. Light review", "7 mixed Laplace + Linear questions", "60 min"],
]))

# ---------------------------------------------------------------- 1
A(h("1. Euler's method"))
A(p("Follow the tangent line for one small step, then repeat from where you land."))
A(note("**Memorize · Euler:** $\\quad t_{n+1}=t_n+\\Delta t,\\qquad y_{n+1}=y_n+\\Delta t\\,f(t_n,y_n)$", "tip"))
A(p("**Exam layout:** one row per step with columns $t$, $y$, $f(t,y)$, and the update $y+\\Delta t\\,f$. Keep 4–6 decimals."))
A(p("**Lecture Ex 12.1:** $y'=-2y$, $y(0)=1$, $\\Delta t=0.1$, find $y(0.4)$."))
A(tbl(["$t$", "$y$ (Euler)", "update $y+0.1(-2y)$", "exact $e^{-2t}$"], [
    ["0", "1", "0.8", "1"],
    ["0.1", "0.8", "0.64", "0.818731"],
    ["0.2", "0.64", "0.512", "0.670320"],
    ["0.3", "0.512", "0.4096", "0.548812"],
    ["0.4", "**0.4096**", "", "0.449329"],
]))
A(p("Euler is **below** the exact curve every row: the curve bends up (convex), so the tangent line always ends up under it. "
    "Concave curve → Euler overshoots."))
E(q(1, r"Use Euler with $\Delta t=0.1$ to estimate $y(0.3)$ for $y'=t+y$, $y(0)=1$. Exact: $y=2e^t-t-1$.",
    r"| $t$ | $y$ | $f=t+y$ | $y+0.1f$ |"
    "\n|---|---|---|---|\n"
    r"| 0 | 1 | 1 | 1.1 |"
    "\n"
    r"| 0.1 | 1.1 | 1.2 | 1.22 |"
    "\n"
    r"| 0.2 | 1.22 | 1.42 | 1.362 |"
    "\n\n"
    r"$y(0.3)\approx1.362$. Exact $2e^{0.3}-1.3=1.399718$. Euler is low (curve is convex)."))
E(q(2, r"Euler with $\Delta t=0.5$ for $y'=1-y$, $y(0)=0$. Estimate $y(1)$ and compare with $1-e^{-t}$.",
    r"$y_1=0+0.5(1-0)=0.5$, $y_2=0.5+0.5(1-0.5)=0.75$."
    "\n\n"
    r"Exact $1-e^{-1}=0.632121$. Euler is **high** here: $1-e^{-t}$ is concave."))

# ---------------------------------------------------------------- 2
A(h("2. Euler for second-order ODEs"))
A(p("Turn one 2nd-order ODE into two 1st-order ones (same move as Linear systems): $x=y$, $u=y'$."))
A(note("**Memorize · Euler, 2nd order:** for $y''=f(t,y,y')$ with $u=y'$:  \n"
       "$y_{n+1}=y_n+\\Delta t\\,u_n,\\qquad u_{n+1}=u_n+\\Delta t\\,f(t_n,y_n,u_n)$  \n"
       "Both updates use the **old** row only.", "tip"))
A(p("**Lecture (Table 12.2):** $y''+7y'+12y=6$, $y(0)=y'(0)=0$, $\\Delta t=0.1$. So $u'=6-7u-12y$."))
A(tbl(["$t$", "$y$", "$u$", "new $y=y+0.1u$", "new $u=u+0.1(6-7u-12y)$"], [
    ["0", "0", "0", "0", "0.6"],
    ["0.1", "0", "0.6", "0.06", "$0.6+0.1(6-4.2)=0.78$"],
    ["0.2", "0.06", "0.78", "0.138", "$0.78+0.1(6-5.46-0.72)=0.762$"],
    ["0.3", "0.138", "0.762", "…", "…"],
]))
A(note("Classic slip (the prof made it too): using the **new** $u$ in the $y$ update. Row $t=0.2$ needs $0.06+0.1(0.78)=0.138$, not $0.1(0.6)$.", "warning"))
E(q(3, r"Euler with $\Delta t=0.1$ for $y''+y=0$, $y(0)=1$, $y'(0)=0$. Fill rows up to $t=0.3$. Exact $y=\cos t$.",
    r"$u'=-y$. Updates: $y\leftarrow y+0.1u$, $u\leftarrow u-0.1y$."
    "\n\n"
    r"| $t$ | $y$ | $u$ |"
    "\n|---|---|---|\n"
    r"| 0 | 1 | 0 |"
    "\n"
    r"| 0.1 | 1 | −0.1 |"
    "\n"
    r"| 0.2 | 0.99 | −0.2 |"
    "\n"
    r"| 0.3 | 0.97 | −0.299 |"
    "\n\n"
    r"$y(0.3)\approx0.97$ vs $\cos0.3=0.955336$."))
E(q(4, r"Lecture setup: write $y''+7y'+12y=6$ as two first-order ODEs and give row $t=0.3\to0.4$ of the Euler table ($\Delta t=0.1$).",
    r"$y'=u$, $u'=6-7u-12y$. From $(y,u)=(0.138,\,0.762)$:"
    "\n\n"
    r"$y=0.138+0.1(0.762)=0.2142$, $u=0.762+0.1(6-5.334-1.656)=0.663$.", "★ lecture"))

# ---------------------------------------------------------------- 3
A(h("3. Second-order Runge–Kutta (RK2)"))
A(note("**Not on the exam:** the prof said Runge–Kutta (this section, plus the RK2 rows of section 4) won't be tested. Skip it. "
       "Euler is still on the exam.", "warning"))
A(p("Euler uses one slope (left end of the step). RK2 takes **two** slope samples and averages them. Much more accurate, same table idea."))
A(note("**Memorize · RK2 family:**  \n"
       "$k_1=\\Delta t\\,f(t_n,\\,y_n)$  \n"
       "$k_2=\\Delta t\\,f(t_n+\\alpha\\Delta t,\\;y_n+\\beta k_1)$  \n"
       "$y_{n+1}=y_n+a\\,k_1+b\\,k_2$  \n"
       "**Conditions** (second-order accurate): $\\;a+b=1,\\quad \\alpha b=\\tfrac12,\\quad \\beta b=\\tfrac12$", "tip"))
A(tbl(["Method", "$a$", "$b$", "$\\alpha$", "$\\beta$", "Update"], [
    ["**Modified Euler** (average of 2 slopes)", "$\\frac12$", "$\\frac12$", "1", "1", "$k_2=\\Delta t\\,f(t_n+\\Delta t,\\,y_n+k_1)$, $\\;y_{n+1}=y_n+\\frac12(k_1+k_2)$"],
    ["**Midpoint**", "0", "1", "$\\frac12$", "$\\frac12$", "$k_2=\\Delta t\\,f(t_n+\\frac{\\Delta t}2,\\,y_n+\\frac{k_1}2)$, $\\;y_{n+1}=y_n+k_2$"],
]))
A(p("**In words.** Modified Euler: take a full Euler step to predict, find the slope there, average it with the starting "
    "slope. Midpoint: take half an Euler step, use the slope at that midpoint for the whole step."))
A(p("**Worked:** $y'=-2y$, $y(0)=1$, $\\Delta t=0.1$, Modified Euler, one step."))
A(eq(r"k_1=0.1(-2\cdot1)=-0.2,\quad k_2=0.1\big(-2(1-0.2)\big)=-0.16,\quad y_1=1+\tfrac12(-0.2-0.16)=0.82"))
A(p("Exact $e^{-0.2}=0.818731$. Euler gave $0.8$. RK2 is far closer."))
A(p("**Table layout for RK2:** columns $t$, $y$, $k_1$, $k_2$, $y_{\\text{new}}$."))
A(p("**Systems** (2nd-order ODEs): $y$ and $u$ each get their own $k_1$ and $k_2$. Compute **both** $k_1$'s first, then both $k_2$'s."))
E(q(5, r"Modified Euler, $\Delta t=0.1$, for $y'=t+y$, $y(0)=1$. Find $y(0.3)$ and compare with Q1.",
    r"| $t$ | $y$ | $k_1=0.1(t+y)$ | $k_2=0.1\big((t+0.1)+(y+k_1)\big)$ | $y+\frac12(k_1+k_2)$ |"
    "\n|---|---|---|---|---|\n"
    r"| 0 | 1 | 0.1 | 0.12 | 1.11 |"
    "\n"
    r"| 0.1 | 1.11 | 0.121 | 0.1431 | 1.24205 |"
    "\n"
    r"| 0.2 | 1.24205 | 0.144205 | 0.1686255 | 1.398465 |"
    "\n\n"
    r"$y(0.3)\approx1.398465$. Exact $1.399718$. Error $0.0013$ vs Euler's $0.0377$."))
E(q(6, r"Same problem with the **Midpoint** method, first step only.",
    r"$k_1=0.1(0+1)=0.1$. Midpoint: $t=0.05$, $y=1.05$ → $k_2=0.1(0.05+1.05)=0.11$. $y_1=1+0.11=1.11$."
    "\n\n"
    r"(Same as Modified Euler here. For linear $f$ they often agree; for nonlinear $f$ they differ slightly.)"))
E(q(7, r"Modified Euler with $\Delta t=0.5$ for $y'=1-y$, $y(0)=0$: find $y(1)$. Compare with Q2.",
    r"Step 1: $k_1=0.5$, $k_2=0.5(1-0.5)=0.25$, $y_1=0.375$."
    "\n\n"
    r"Step 2: $k_1=0.5(0.625)=0.3125$, $k_2=0.5(1-0.6875)=0.15625$, $y_2=0.375+0.234375=0.609375$."
    "\n\n"
    r"Exact $0.632121$. Error $0.023$ (Euler: $0.118$)."))
E(q(8, r"An RK2 method has $b=\frac34$. Find $a$, $\alpha$, $\beta$ so it is second-order accurate.",
    r"$a=1-b=\frac14$. $\alpha=\beta=\dfrac{1/2}{b}=\dfrac23$."
    "\n\n"
    r"So $k_2=\Delta t\,f(t_n+\tfrac23\Delta t,\;y_n+\tfrac23k_1)$, $y_{n+1}=y_n+\tfrac14k_1+\tfrac34k_2$."))
E(q(9, r"Which method is $a=0$, $b=1$? Check it meets the three conditions.",
    r"Midpoint: $\alpha=\beta=\frac12$. $a+b=1$ ✓, $\alpha b=\frac12$ ✓, $\beta b=\frac12$ ✓."))
E(q(10, r"One Modified-Euler step ($\Delta t=0.1$) for $y''+y=0$, $y(0)=1$, $y'(0)=0$ (as a system $y'=u$, $u'=-y$).",
    r"$k_1$: $\;k_{1y}=0.1u=0$, $\;k_{1u}=0.1(-y)=-0.1$."
    "\n\n"
    r"Predicted point: $y=1$, $u=-0.1$. $k_2$: $\;k_{2y}=0.1(-0.1)=-0.01$, $\;k_{2u}=0.1(-1)=-0.1$."
    "\n\n"
    r"$y_1=1+\frac12(0-0.01)=0.995$, $u_1=0+\frac12(-0.1-0.1)=-0.1$. Exact $\cos0.1=0.995004$."))

# ---------------------------------------------------------------- 4
A(h("4. Accuracy: what halving $\\Delta t$ does"))
A(tbl(["Method", "Error at a fixed $t$", "Halve $\\Delta t$ →"], [
    ["Euler", "$\\propto\\Delta t$ (first order)", "error about **halves**"],
    ["RK2 (any member)", "$\\propto(\\Delta t)^2$ (second order)", "error about **quarters**"],
]))
A(p("Why “second order”: the conditions make RK2 match the Taylor series of the exact answer up to $(\\Delta t)^2$ "
    "(lecture derivation). You only need the conditions, not the derivation."))
E(q(11, r"For $y'=-2y$, $y(0)=1$ to $t=0.4$: Euler error is $0.0397$ with $\Delta t=0.1$. Predict it for $\Delta t=0.05$. Modified Euler error is $0.00279$ with $\Delta t=0.1$. Predict it for $\Delta t=0.05$.",
    r"Euler: about half, $\approx0.020$ (actual $0.0189$). Modified Euler: about a quarter, $\approx0.0007$ (actual $0.00065$)."))

# ---------------------------------------------------------------- 5
A(h("5. Light review: Laplace + Linear"))
A(p("One of each kind from yesterday. Try each before opening the answer. If one is shaky, reread that section of **Final 1**."))
E(q(12, r"Find $\mathcal L^{-1}\left\{\dfrac{s+1}{s^2+2s+10}\right\}$.",
    r"$(s+1)^2+9$ on the bottom, $(s+1)$ on top → $e^{-t}\cos3t$."))
E(q(13, r"Solve $y'+3y=6u(t-1)$, $y(0)=2$.",
    r"$(s+3)Y-2=\dfrac{6e^{-s}}{s}$ → $Y=\dfrac{2}{s+3}+e^{-s}\dfrac{6}{s(s+3)}$, and $\dfrac{6}{s(s+3)}=\dfrac2s-\dfrac2{s+3}$."
    "\n\n"
    r"$y=2e^{-3t}+2\big(1-e^{-3(t-1)}\big)u(t-1)$."))
E(q(14, r"Solve $y''+4y=2\delta(t-1)$, $y(0)=y'(0)=0$.",
    r"$Y=\dfrac{2e^{-s}}{s^2+4}$ → $y=\sin\big(2(t-1)\big)u(t-1)$."))
E(q(15, r"Use convolution: $\mathcal L^{-1}\left\{\dfrac{1}{s^2(s+2)}\right\}=t*e^{-2t}$.",
    r"$\displaystyle\int_0^t\tau e^{-2(t-\tau)}\,d\tau=\frac t2-\frac14+\frac14e^{-2t}$."))
E(q(16, r"Solve $\mathbf x'=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}\mathbf x$ and classify the origin.",
    r"tr $-4$, det $3$ → $\lambda^2+4\lambda+3=0$ → $\lambda=-1,-3$. $V=(b,\lambda-a)=(1,\lambda+2)$: $(1,1)$ and $(1,-1)$."
    "\n\n"
    r"$\mathbf x=c_1\begin{pmatrix}1\\1\end{pmatrix}e^{-t}+c_2\begin{pmatrix}1\\-1\end{pmatrix}e^{-3t}$. **Stable node**; paths hug $(1,1)$ near the origin."))
E(q(17, r"Solve $x'=x-y$, $y'=x+y$. Classify and give the turning direction.",
    r"$A=\begin{pmatrix}1&-1\\1&1\end{pmatrix}$, $\lambda=1\pm j$. For $\lambda=1+j$: $V=(b,\lambda-a)=(-1,\,j)\sim(1,-j)$."
    "\n\n"
    r"$(1,-j)(\cos t+j\sin t)$: real $(\cos t,\sin t)$, imaginary $(\sin t,-\cos t)$."
    "\n\n"
    r"$\mathbf x=e^{t}\left[c_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+c_2\begin{pmatrix}\sin t\\-\cos t\end{pmatrix}\right]$. **Unstable spiral**, counter-clockwise (first column $(1,1)$, second entry $>0$)."))
E(q(18, r"Variation of parameters: $y''+y=\csc t$ ($0<t<\pi$).",
    r"$y_1=\cos t$, $y_2=\sin t$, $W=1$. $u_1'=-\sin t\csc t=-1$ → $u_1=-t$. $u_2'=\cos t\csc t=\cot t$ → $u_2=\ln(\sin t)$."
    "\n\n"
    r"$y=c_1\cos t+c_2\sin t-t\cos t+\sin t\,\ln(\sin t)$."))

# ---------------------------------------------------------------- checklist
A(h("★ Before you stop today"))
A(ul([
    "I can fill an Euler table without looking (Q1).",
    "For a 2nd-order ODE I update $y$ and $u$ from the **old** row (Q3–Q4).",
    "I know the RK2 box by heart: $k_1$, $k_2$, $a+b=1$, $\\alpha b=\\beta b=\\frac12$ (Q8).",
    "I can run Modified Euler and Midpoint for 2–3 steps (Q5–Q7).",
    "Halve $\\Delta t$: Euler error halves, RK2 error quarters (Q11).",
    "Review questions Q12–Q18 all done.",
]))
A(p("**Next (Final 3):** every tutorial and practice-sheet problem, in course order."))

if __name__ == "__main__":
    publish("day2", TITLE, B)
