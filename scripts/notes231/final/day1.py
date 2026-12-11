"""Math Methods final, Day 1 (Dec 10): Laplace + Linear speedrun. Quick early parts, deeper later parts."""
from lib import *

TITLE = "Final 1 · Laplace + Linear Speedrun (Fri Dec 11)"

B = []
A = B.append
E = B.extend

A(p("**Day 1 of 4.** A fast run through all of Laplace and Linear systems. The early parts (table, partial fractions, "
    "IVPs) are quick reminders. The later parts you said you forgot (steps, impulses, circuits, convolution, "
    "complex eigenvalues, phase portraits, variation of parameters) get a proper explanation. **About 3.5 hours.**"))
A(note("Click **Formula sheet** in the toolbar: it is the exact Laplace table you get in the exam. Keep it open while you "
       "work. Everything in this note uses only that sheet plus a few rules to memorize (marked **Memorize**).", "tip"))
A(tbl(["Section", "What you get asked", "Time"], [
    ["1. Table both ways", "Transform / invert with the sheet", "10 min"],
    ["2. Partial fractions", "Distinct, repeated, complex poles", "20 min"],
    ["3. IVPs with Laplace", "Solve $y''+\\dots$ with initial values", "20 min"],
    ["4. Steps and delays ★", "Piecewise inputs, the $t-a$ shift both ways", "25 min"],
    ["5. Impulses ★", "Sifting integrals, $\\delta$ forcing an ODE", "15 min"],
    ["6. Circuits in $s$ ★", "KCL/KVL → $V(s)$ → $v(t)$", "25 min"],
    ["7. Convolution ★", "$\\mathcal L\\{f*g\\}=FG$, flip-and-slide, impulse response", "30 min"],
    ["8. Initial / final value", "Two limits", "5 min"],
    ["9. ODE → $\\mathbf x'=A\\mathbf x$", "State variables, eigenvalues, eigenvectors", "20 min"],
    ["10. Complex eigenvalues ★", "Real solution from Re and Im", "20 min"],
    ["11. Phase portraits ★", "Classify + sketch", "20 min"],
    ["12. Variation of parameters ★", "$u_1', u_2'$ with the Wronskian", "25 min"],
    ["13. Impulse response route", "$h(t)$ then convolve", "10 min"],
]))

# ---------------------------------------------------------------- 1
A(h("1. Table both ways (quick)"))
A(p("**Transform:** match each term to a sheet row, keep the constant in front. **Invert:** split the top so each piece "
    "looks exactly like a row (fix the number on top, e.g. $\\sin$ needs $\\omega$ on top)."))
A(tbl(["Time", "$s$-domain", "Where"], [
    ["$u(t)$, $t^n$", "$\\dfrac1s$, $\\dfrac{n!}{s^{n+1}}$", "sheet"],
    ["$e^{-\\alpha t}$, $t^ne^{-\\alpha t}$", "$\\dfrac1{s+\\alpha}$, $\\dfrac{n!}{(s+\\alpha)^{n+1}}$", "sheet"],
    ["$\\cos\\omega t$, $\\sin\\omega t$", "$\\dfrac{s}{s^2+\\omega^2}$, $\\dfrac{\\omega}{s^2+\\omega^2}$", "**Memorize** (sheet only has the damped ones: put $\\alpha=0$)"],
    ["$e^{-\\alpha t}\\cos\\omega t$, $e^{-\\alpha t}\\sin\\omega t$", "$\\dfrac{s+\\alpha}{(s+\\alpha)^2+\\omega^2}$, $\\dfrac{\\omega}{(s+\\alpha)^2+\\omega^2}$", "sheet"],
]))
E(q(1, r"Find $\mathcal L\{3e^{-2t}-4\cos 5t+t^3\}$.",
    r"$\dfrac{3}{s+2}-\dfrac{4s}{s^2+25}+\dfrac{6}{s^4}$  (the $t^3$ row gives $3!/s^4$)."))
E(q(2, r"Find $\mathcal L^{-1}\left\{\dfrac{2s-6}{s^2+9}\right\}$.",
    r"Split: $2\dfrac{s}{s^2+9}-2\dfrac{3}{s^2+9}$ → $2\cos 3t-2\sin 3t$."))
E(q(3, r"Find $\mathcal L^{-1}\left\{\dfrac{s+5}{s^2+4s+13}\right\}$.",
    r"Complete the square: $s^2+4s+13=(s+2)^2+9$. Rewrite the top as $(s+2)+3$:"
    "\n\n"
    r"$$\frac{s+2}{(s+2)^2+3^2}+\frac{3}{(s+2)^2+3^2}\;\to\; e^{-2t}(\cos 3t+\sin 3t).$$"))

# ---------------------------------------------------------------- 2
A(h("2. Partial fractions (quick)"))
A(tbl(["Denominator has…", "Write", "Get the constants by"], [
    ["distinct $(s+a)$", "$\\dfrac{K}{s+a}$", "**cover-up**: cover $(s+a)$, put $s=-a$"],
    ["repeated $(s+a)^2$", "$\\dfrac{K_1}{s+a}+\\dfrac{K_2}{(s+a)^2}$", "cover-up gives the top power; plug one easy $s$ (like $s=0$) for the rest"],
    ["complex $s^2+bs+c$", "$\\dfrac{Bs+C}{s^2+bs+c}$", "match coefficients, then **complete the square** and use the damped rows"],
]))
A(note("Top degree must be **less** than bottom degree first. If not, divide.", "warning"))
E(q(4, r"Lecture Ex 9.8: invert $F(s)=\dfrac{2s+12}{(s+1)(s^2+5s+6)}$.",
    r"Factor: $\dfrac{2(s+6)}{(s+1)(s+2)(s+3)}$. Cover-up: $K_1=\frac{2(5)}{(1)(2)}=5$, $K_2=\frac{2(4)}{(-1)(1)}=-8$, $K_3=\frac{2(3)}{(-2)(-1)}=3$."
    "\n\n"
    r"$f(t)=5e^{-t}-8e^{-2t}+3e^{-3t}$.", "★ lecture"))
E(q(5, r"Invert $\dfrac{1}{s^2(s+1)}$ and $\dfrac{s+3}{(s+1)^2}$.",
    r"- $\dfrac1{s^2(s+1)}=\dfrac{1}{s^2}-\dfrac1s+\dfrac1{s+1}$ → $t-1+e^{-t}$."
    "\n"
    r"- $\dfrac{s+3}{(s+1)^2}=\dfrac{(s+1)+2}{(s+1)^2}=\dfrac1{s+1}+\dfrac{2}{(s+1)^2}$ → $e^{-t}+2te^{-t}$."))

# ---------------------------------------------------------------- 3
A(h("3. IVPs with Laplace (quick)"))
A(sheet(r"“First/Nth time derivative”: $\mathcal L\{y'\}=sY-y(0)$, $\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)$."))
A(ol(["Transform every term (initial values go in now).", "Solve for $Y(s)$.", "Partial fractions → invert.",
      "Check $y(0)$ and $y'(0)$."]))
E(q(6, r"Solve $y''+3y'+2y=4$, $y(0)=0$, $y'(0)=0$.",
    r"$(s^2+3s+2)Y=\dfrac4s$ → $Y=\dfrac{4}{s(s+1)(s+2)}=\dfrac2s-\dfrac{4}{s+1}+\dfrac{2}{s+2}$."
    "\n\n"
    r"$y=2-4e^{-t}+2e^{-2t}$. Check: $y(0)=0$ ✓, $y'(0)=4-4=0$ ✓."))
E(q(7, r"Solve $y''+2y'+5y=0$, $y(0)=1$, $y'(0)=1$.",
    r"$s^2Y-s-1+2(sY-1)+5Y=0$ → $Y=\dfrac{s+3}{s^2+2s+5}=\dfrac{(s+1)+2}{(s+1)^2+2^2}$."
    "\n\n"
    r"$y=e^{-t}(\cos 2t+\sin 2t)$."))

# ---------------------------------------------------------------- 4
A(h("4. Steps and delays (in depth)"))
A(p("**Writing a piecewise input with steps.** Walk left to right. At every time the signal **jumps**, add "
    "$(\\text{jump size})\\cdot u(t-a)$. Up is $+$, down is $-$."))
A(p("Lecture Ex 8.2: $f=1$ on $(0,1)$, $-1$ on $(1,2)$, $0$ after. Jumps: $+1$ at 0, $-2$ at 1, $+1$ at 2, so "
    "$f=u(t)-2u(t-1)+u(t-2)$. Check each interval: $1$, $1-2=-1$, $1-2+1=0$ ✓."))
A(p("If a piece is **not constant** (like a ramp), use windows: $g(t)\\,[u(t-a)-u(t-b)]$ means “$g$ switched on between $a$ and $b$”."))
A(sheet(r"“Time delay”: $g(t-t_0)u(t-t_0)\leftrightarrow G(s)e^{-st_0}$."))
A(p("**The one rule.** The delay rule only works when **everything** is written in $(t-a)$. So:"))
A(tbl(["Direction", "Do this"], [
    ["Forward: $f(t)u(t-a)$", "Rewrite $f(t)$ in terms of $(t-a)$, e.g. $t=(t-a)+a$. Then transform as if undelayed and multiply by $e^{-as}$."],
    ["Inverse: $e^{-as}G(s)$", "Invert $G(s)$ to $g(t)$ **first** (ignore the exponential). Then replace **every** $t$ with $t-a$ and multiply by $u(t-a)$."],
]))
A(note("**Trap:** $\\mathcal L\\{t\\,u(t-2)\\}$ is **not** $e^{-2s}/s^2$. Write $t=(t-2)+2$ first.", "warning"))
E(q(8, r"A 2 V source is on for $0<t<3$ and off after. Write it with steps and transform it.",
    r"$v=2u(t)-2u(t-3)$ → $V(s)=\dfrac{2}{s}\left(1-e^{-3s}\right)$."))
E(q(9, r"Find $\mathcal L\{t\,u(t-2)\}$.",
    r"$t\,u(t-2)=\big[(t-2)+2\big]u(t-2)$ → $e^{-2s}\left(\dfrac1{s^2}+\dfrac2s\right)=\dfrac{(2s+1)e^{-2s}}{s^2}$."))
E(q(10, r"Find $\mathcal L^{-1}\left\{\dfrac{e^{-2s}}{s(s+1)}\right\}$.",
    r"Ignore $e^{-2s}$: $\dfrac1{s(s+1)}=\dfrac1s-\dfrac1{s+1}$ → $g(t)=1-e^{-t}$."
    "\n\n"
    r"Delay by 2: $\big(1-e^{-(t-2)}\big)u(t-2)$."))
E(q(11, r"Solve $y'+y=u(t)-u(t-1)$, $y(0)=0$ (a 1-second pulse).",
    r"$(s+1)Y=\dfrac1s(1-e^{-s})$, so $Y=P(s)(1-e^{-s})$ with $P=\dfrac1{s(s+1)}$ → $p(t)=1-e^{-t}$."
    "\n\n"
    r"$y=\big(1-e^{-t}\big)u(t)-\big(1-e^{-(t-1)}\big)u(t-1)$. (Same trick as lecture Ex 8.2: find the response $p$ once, then add delayed copies.)"))

# ---------------------------------------------------------------- 5
A(h("5. Impulses (in depth)"))
A(p("**Sifting:** $\\displaystyle\\int_a^b f(t)\\,\\delta(t-t_0)\\,dt=f(t_0)$ if $t_0$ is **inside** $(a,b)$, and $0$ if it is outside. "
    "That is the whole rule."))
A(sheet(r"“Unit impulse”: $\delta(t)\leftrightarrow 1$. With the delay rule: $\delta(t-a)\leftrightarrow e^{-as}$."))
A(p("**$\\delta$ in an ODE:** transform it to $e^{-as}$ and solve as usual. The answer is **continuous** at $t=a$ but $y'$ "
    "**jumps** by the impulse's strength (that is the check)."))
E(q(12, r"Evaluate $\displaystyle\int_0^5(t^2+1)\,\delta(t-3)\,dt$ and $\displaystyle\int_0^5(t^2+1)\,\delta(t-7)\,dt$.",
    r"$t=3$ is inside: $3^2+1=10$. $t=7$ is outside: $0$."))
E(q(13, r"Solve $y'+2y=\delta(t-1)$, $y(0)=0$.",
    r"$(s+2)Y=e^{-s}$ → $Y=\dfrac{e^{-s}}{s+2}$ → $y=e^{-2(t-1)}u(t-1)$. (Zero until the kick, then decays.)"))
E(q(14, r"Solve $y''+y=\delta(t-\pi)$, $y(0)=0$, $y'(0)=1$. What happens after $t=\pi$?",
    r"$(s^2+1)Y-1=e^{-\pi s}$ → $Y=\dfrac1{s^2+1}+\dfrac{e^{-\pi s}}{s^2+1}$."
    "\n\n"
    r"$y=\sin t+\sin(t-\pi)u(t-\pi)=\sin t-\sin t\,u(t-\pi)$. So $y=\sin t$ before $\pi$ and $y=0$ after: the kick exactly cancels the motion."
    "\n\n"
    r"Check: $y'(\pi^-)=\cos\pi=-1$, $y'(\pi^+)=0$, jump $=+1$ ✓."))

# ---------------------------------------------------------------- 6
A(h("6. Circuits in the $s$-domain (in depth)"))
A(p("**Recipe.** Write KCL (parallel) or KVL (series) in time, transform each element, solve for the unknown, invert."))
A(tbl(["Element", "Time law", "Transformed (zero initial energy)"], [
    ["Resistor", "$v=Ri$", "$V=RI$"],
    ["Inductor", "$v=L\\dfrac{di}{dt}$, or $i=\\dfrac1L\\int_0^t v\\,d\\tau$", "$V=LsI$, or $I=\\dfrac{V}{Ls}$"],
    ["Capacitor", "$i=C\\dfrac{dv}{dt}$", "$I=CsV$"],
]))
A(p("With initial energy, the derivative rule adds the extra term: $C\\,(sV-v(0^-))$, $L\\,(sI-i(0^-))$."))
A(p("**Lecture Ex 9.7 (parallel $RLC$, current source).** KCL at the top node:"))
A(eq(r"i(t)=\frac{v}{R}+\frac1L\int_0^t v\,d\tau+C\frac{dv}{dt}\;\Longrightarrow\; I(s)=V(s)\left(\frac1R+\frac1{Ls}+Cs\right)"))
A(p("Then $V(s)=\\dfrac{I(s)}{\\frac1R+\\frac1{Ls}+Cs}$. Multiply top and bottom by $s$ to clear the $\\frac1{Ls}$."))
A(p("**Complex poles in the answer.** Two ways, both fine: (1) **complete the square** and use the damped rows of the "
    "sheet (usually faster); (2) the lecture's pair formula:"))
A(eq(r"\frac{K}{s+\alpha-j\beta}+\frac{K^*}{s+\alpha+j\beta}\;\to\;2|K|e^{-\alpha t}\cos(\beta t+\theta),\qquad K=|K|\angle\theta"))
E(q(15, r"Series $RL$: $R=2\,\Omega$, $L=1$ H, a 10 V step at $t=0$, $i(0)=0$. Find $i(t)$.",
    r"KVL: $L\dfrac{di}{dt}+Ri=10u(t)$ → $(s+2)I=\dfrac{10}{s}$ → $I=\dfrac{10}{s(s+2)}=\dfrac5s-\dfrac5{s+2}$."
    "\n\n"
    r"$i(t)=5\left(1-e^{-2t}\right)$ A."))
E(q(16, r"Parallel $RLC$: $R=1\,\Omega$, $L=0.4$ H, $C=0.5$ F, fed by a 1 A step current source at $t=0$, no initial energy. Find $v(t)$.",
    r"$\dfrac1s=V\left(1+\dfrac{1}{0.4s}+0.5s\right)$. Multiply by $s$: $1=V(0.5s^2+s+2.5)$."
    "\n\n"
    r"$V=\dfrac{2}{s^2+2s+5}=\dfrac{2}{(s+1)^2+2^2}$ → $v(t)=e^{-t}\sin 2t$ V."))
E(q(17, r"Lecture Ex 9.7 setup: $R=1\,\Omega$, $L=1.6$ H, $C=0.625$ F, $i(t)=1.2\cos t$. Find $V(s)$ (don't invert).",
    r"$I=\dfrac{1.2s}{s^2+1}$. $V=\dfrac{1.2s}{s^2+1}\cdot\dfrac{s}{Cs^2+s/R+1/L}=\dfrac{1.92s^2}{(s^2+1)(s^2+1.6s+1)}$ (divide by $C=0.625$)."
    "\n\n"
    r"(Lecture answer after inverting: $v=1.2\cos t+2e^{-0.8t}\cos(0.6t-126.87^\circ)$: steady part + dying transient. Full inversion is in Final 4.)", "★ lecture"))

# ---------------------------------------------------------------- 7
A(h("7. Convolution (in depth)"))
A(sheet(r"“Convolution”: $g(t)*h(t)\leftrightarrow G(s)H(s)$."))
A(eq(r"(x*h)(t)=\int_0^t x(\tau)\,h(t-\tau)\,d\tau\qquad\text{(causal signals)}"))
A(p("**Three uses on the exam:**"))
A(tbl(["You see", "Do"], [
    ["“Use convolution to find $\\mathcal L^{-1}\\{F G\\}$”", "Invert each factor, then integrate $\\int_0^t f(\\tau)g(t-\\tau)d\\tau$."],
    ["“Impulse response $h(t)$, input $x(t)$, find the output”", "Output $=x*h$. With steps, often easier: multiply transforms and invert."],
    ["Two pulses $x*h$", "**Flip and slide:** keep $x(\\tau)$, flip $h$ to $h(t-\\tau)$, slide it right by $t$. Find where they overlap in each time range and integrate the product."],
]))
A(p("**Derivative trick (Pre-tutorial 8 hint).** If $x(t)$ is built from steps, $x'(t)$ is just impulses. "
    "Then $x*h=$ sum of delayed copies of the **step response** $\\int_0^t h\\,d\\tau$, each weighted by the jump."))
A(p("**Impulse response.** $h(t)$ = output when the input is $\\delta(t)$ with zero initial state. For an ODE: "
    "$H(s)=\\dfrac{1}{\\text{characteristic polynomial}}$ and $h=\\mathcal L^{-1}\\{H\\}$. Any input: $y=x*h$."))
E(q(18, r"Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s(s+1)}\right\}$.",
    r"$\dfrac1s\to1$, $\dfrac1{s+1}\to e^{-t}$. So $\displaystyle\int_0^t 1\cdot e^{-\tau}\,d\tau=1-e^{-t}$."))
E(q(19, r"A system has $h(t)=3e^{-t}u(t)$. Find the output for input $x(t)=2u(t)$.",
    r"$\displaystyle y=\int_0^t 2\cdot3e^{-\tau}d\tau=6\left(1-e^{-t}\right)$. (Or: $\dfrac2s\cdot\dfrac3{s+1}$.)"))
E(q(20, r"$x(t)=u(t)-u(t-2)$ and $h(t)=u(t)-u(t-2)$ (two equal 2-s pulses of height 1). Find $x*h$.",
    r"Slide $h(t-\tau)$, which sits on $[t-2,\,t]$, across $x$ on $[0,2]$. The answer is the overlap length:"
    "\n\n"
    r"- $t<0$: $0$"
    "\n"
    r"- $0\le t\le2$: overlap $[0,t]$ → $t$"
    "\n"
    r"- $2\le t\le4$: overlap $[t-2,2]$ → $4-t$"
    "\n"
    r"- $t>4$: $0$"
    "\n\n"
    r"A triangle of height 2 at $t=2$."))
E(q(21, r"$h(t)=e^{-t}u(t)$ and $x(t)=u(t)-u(t-1)$. Find $y=x*h$ with the derivative trick.",
    r"Step response: $s(t)=\int_0^t e^{-\tau}d\tau=1-e^{-t}$. $x$ jumps $+1$ at 0 and $-1$ at 1, so"
    "\n\n"
    r"$y=\big(1-e^{-t}\big)u(t)-\big(1-e^{-(t-1)}\big)u(t-1)$. (Same as Q11: that ODE has $h=e^{-t}$.)"))

# ---------------------------------------------------------------- 8
A(h("8. Initial and final value (quick)"))
A(sheet(r"$f(0^+)=\lim_{s\to\infty}sF(s)$ and $f(\infty)=\lim_{s\to0}sF(s)$ “if both limits exist”."))
A(note("Final value only works if every pole of $sF(s)$ is in the left half-plane. Poles like $s^2+1$ (oscillates) or "
       "$s-2$ (blows up) mean **no final value**.", "warning"))
E(q(22, r"$F(s)=\dfrac{2s+3}{s(s+1)}$. Find $f(0^+)$ and $f(\infty)$ without inverting.",
    r"$sF=\dfrac{2s+3}{s+1}$. $s\to\infty$: $2$. $s\to0$: $3$. (Check: $f=3-e^{-t}$.)"))

# ---------------------------------------------------------------- 9
A(h("9. Second-order ODE → $\\mathbf x'=A\\mathbf x$"))
A(p("**State variables:** $x_1=y$, $x_2=y'$. Then $x_1'=x_2$ and $x_2'=y''$ (solve the ODE for $y''$)."))
A(eq(r"y''+by'+cy=0\;\Longrightarrow\;\begin{pmatrix}x_1\\x_2\end{pmatrix}'=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}"))
A(ol([
    "**Eigenvalues:** $\\det(A-\\lambda I)=0$. For $2\\times2$: $\\lambda^2-(\\text{tr}A)\\lambda+\\det A=0$.",
    "**Eigenvector** for each $\\lambda$: use the first row of $(A-\\lambda I)V=0$. **Memorize:** if the first row is $(a-\\lambda,\\;b)$, then $V=\\begin{pmatrix}b\\\\ \\lambda-a\\end{pmatrix}$ works.",
    "**General solution:** $\\mathbf x=c_1V_1e^{\\lambda_1t}+c_2V_2e^{\\lambda_2t}$.",
    "**Initial values:** put $t=0$ and solve two equations for $c_1,c_2$.",
]))
A(p("For a converted ODE ($x_1=y$) the eigenvector is always $(1,\\lambda)$: the second entry is the derivative of the first."))
A(p("**Textbook form.** If you get $\\frac{dx}{dt}+5x-4y=0$, move everything except the derivative to the right: $x'=-5x+4y$. "
    "If **two** derivatives sit in one equation, solve the pair for $x'$ and $y'$ first (like solving 2 linear equations)."))
E(q(23, r"Write $y''+5y'+6y=0$ as $\mathbf x'=A\mathbf x$, find eigenvalues and eigenvectors, then the solution with $y(0)=1$, $y'(0)=0$.",
    r"$A=\begin{pmatrix}0&1\\-6&-5\end{pmatrix}$, $\lambda^2+5\lambda+6=0$ → $\lambda=-2,-3$. Eigenvectors $(1,\lambda)$: $(1,-2)$ and $(1,-3)$."
    "\n\n"
    r"$t=0$: $c_1+c_2=1$, $-2c_1-3c_2=0$ → $c_1=3$, $c_2=-2$."
    "\n\n"
    r"$y=x_1=3e^{-2t}-2e^{-3t}$, $y'=x_2=-6e^{-2t}+6e^{-3t}$."))
E(q(24, r"Solve $x'=x+2y$, $y'=2x+y$.",
    r"$A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$: $\text{tr}=2$, $\det=-3$ → $\lambda^2-2\lambda-3=0$ → $\lambda=3,-1$."
    "\n\n"
    r"Using $V=(b,\lambda-a)=(2,\lambda-1)$: $\lambda=3$: $(2,2)\sim(1,1)$; $\lambda=-1$: $(2,-2)\sim(1,-1)$."
    "\n\n"
    r"$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}1\\1\end{pmatrix}e^{3t}+c_2\begin{pmatrix}1\\-1\end{pmatrix}e^{-t}$."))

# ---------------------------------------------------------------- 10
A(h("10. Complex eigenvalues (in depth)"))
A(p("When $\\lambda=\\alpha\\pm j\\beta$, take **one** eigenvalue $\\lambda=\\alpha+j\\beta$ and its eigenvector $V$. Then"))
A(eq(r"\mathbf x(t)=c_1\,\mathrm{Re}\{Ve^{\lambda t}\}+c_2\,\mathrm{Im}\{Ve^{\lambda t}\},\qquad e^{\lambda t}=e^{\alpha t}(\cos\beta t+j\sin\beta t)"))
A(ol([
    "Find $V$ for $\\lambda=\\alpha+j\\beta$ (same row trick as before).",
    "Pull out $e^{\\alpha t}$. Multiply each entry of $V$ by $(\\cos\\beta t+j\\sin\\beta t)$ and expand.",
    "Real parts → first vector. Imaginary parts → second vector.",
]))
A(p("**Lecture example $y''+2y'+2y=0$:** $\\lambda=-1+j$, $V=(1,\\,-1+j)$."))
A(eq(r"\begin{pmatrix}1\\-1+j\end{pmatrix}(\cos t+j\sin t)=\begin{pmatrix}\cos t\\-\cos t-\sin t\end{pmatrix}+j\begin{pmatrix}\sin t\\\cos t-\sin t\end{pmatrix}"))
A(eq(r"\mathbf x=c_1e^{-t}\begin{pmatrix}\cos t\\-\cos t-\sin t\end{pmatrix}+c_2e^{-t}\begin{pmatrix}\sin t\\\cos t-\sin t\end{pmatrix}"))
A(note("**Expanding trick:** $(p+jq)(\\cos+j\\sin)$ has real part $p\\cos-q\\sin$ and imaginary part $p\\sin+q\\cos$.", "tip"))
E(q(25, r"Solve $y''+2y'+5y=0$ as a system. Give the real general solution for $\mathbf x$.",
    r"$A=\begin{pmatrix}0&1\\-5&-2\end{pmatrix}$, $\lambda^2+2\lambda+5=0$ → $\lambda=-1\pm2j$. Take $\lambda=-1+2j$, $V=(1,\,-1+2j)$."
    "\n\n"
    r"Entry 2 times $(\cos2t+j\sin2t)$: real $-\cos2t-2\sin2t$, imaginary $-\sin2t+2\cos2t$."
    "\n\n"
    r"$\mathbf x=c_1e^{-t}\begin{pmatrix}\cos2t\\-\cos2t-2\sin2t\end{pmatrix}+c_2e^{-t}\begin{pmatrix}\sin2t\\2\cos2t-\sin2t\end{pmatrix}$."))
E(q(26, r"Lecture $y''+y=0$: $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Find the real solution.",
    r"$\lambda=\pm j$, $V=(1,j)$. $Ve^{jt}=(\cos t+j\sin t,\; j\cos t-\sin t)$."
    "\n\n"
    r"$\mathbf x=c_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+c_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}$, so $y=c_1\cos t+c_2\sin t$.", "★ lecture"))

# ---------------------------------------------------------------- 11
A(h("11. Phase portraits (in depth)"))
A(tbl(["Eigenvalues", "Fixed point", "Fast test with tr, det"], [
    ["real, both $-$", "**stable node**", "$\\det>0$, $\\text{tr}<0$, $\\text{tr}^2>4\\det$"],
    ["real, both $+$", "**unstable node**", "$\\det>0$, $\\text{tr}>0$, $\\text{tr}^2>4\\det$"],
    ["real, opposite signs", "**saddle**", "$\\det<0$ (that's all)"],
    ["complex, Re $<0$", "**stable spiral**", "$\\text{tr}^2<4\\det$, $\\text{tr}<0$"],
    ["complex, Re $>0$", "**unstable spiral**", "$\\text{tr}^2<4\\det$, $\\text{tr}>0$"],
    ["pure imaginary", "center (closed loops)", "$\\text{tr}=0$, $\\det>0$"],
]))
A(p("**How to sketch (real eigenvalues):**"))
A(ol([
    "Draw both eigenvector lines through the origin. These are straight-line paths.",
    "Arrows on each line: **in** if its $\\lambda<0$, **out** if $\\lambda>0$.",
    "Other paths curve between them. Node: near the origin they become tangent to the **slow** line (smaller $|\\lambda|$). "
    "Saddle: come in along the stable line, leave along the unstable line.",
]))
A(p("**Spirals:** inward if Re $<0$. Direction of turning: compute $A\\begin{pmatrix}1\\\\0\\end{pmatrix}$ (first column of $A$). "
    "If its second entry is **negative**, the point on the positive $x_1$ axis moves down → **clockwise**. Positive → counter-clockwise."))
A(note("Paths **never cross** (existence and uniqueness). The origin is the fixed point: start there, stay there.", "reminder"))
E(q(27, r"Classify the origin for each $A$: (a) $\begin{pmatrix}-3&\sqrt2\\\sqrt2&-2\end{pmatrix}$ (b) $\begin{pmatrix}1&1\\4&1\end{pmatrix}$ (c) $\begin{pmatrix}-\frac12&1\\-1&-\frac12\end{pmatrix}$ (d) $\begin{pmatrix}1&-2\\2&1\end{pmatrix}$.",
    r"(a) tr $-5$, det $4$, $25>16$ → $\lambda=-1,-4$: **stable node** (lecture)."
    "\n\n"
    r"(b) det $=1-4=-3<0$ → $\lambda=3,-1$: **saddle** (lecture)."
    "\n\n"
    r"(c) tr $-1$, det $\frac54$, $1<5$ → $\lambda=-\frac12\pm j$: **stable spiral** (lecture). First column $(-\frac12,-1)$: second entry negative → clockwise."
    "\n\n"
    r"(d) tr $2$, det $5$ → $\lambda=1\pm2j$: **unstable spiral**, counter-clockwise (first column $(1,2)$).", "★ lecture"))
E(q(28, r"Lecture stable node: $\lambda_1=-4$, $V_1=(1,-\sqrt2/2)$; $\lambda_2=-1$, $V_2=(1,\sqrt2)$. Which line do paths hug as they reach the origin?",
    r"The **slow** one, $V_2=(1,\sqrt2)$ ($e^{-t}$ dies slower than $e^{-4t}$, so it is what's left near the end)."))

# ---------------------------------------------------------------- 12
A(h("12. Variation of parameters (in depth)"))
A(p("Use it when undetermined coefficients can't guess the form ($\\sec t$, $\\tan t$, $e^{t}/t$, …) or when the question says so."))
A(ol([
    "Solve the homogeneous equation: $y_c=c_1y_1+c_2y_2$.",
    "Wronskian: $W=y_1y_2'-y_1'y_2$.",
    "**Memorize** (with $a_2$ = coefficient of $y''$):",
]))
A(eq(r"u_1'=-\frac{y_2\,F(t)}{a_2W},\qquad u_2'=\frac{y_1\,F(t)}{a_2W}"))
A(ol(["Integrate (drop the $+K$).", "$y_p=u_1y_1+u_2y_2$, and $y=y_c+y_p$."]))
A(note("Where it comes from: the two conditions $u_1'y_1+u_2'y_2=0$ and $u_1'y_1'+u_2'y_2'=F/a_2$ (lecture). "
       "If you forget the formula, solve those two equations.", "tip"))
A(p("**Lecture Ex 11.1:** $y''+y=3+3\\cos2t$. $y_1=\\cos t$, $y_2=\\sin t$, $W=1$. "
    "$u_1'=-\\sin t\\,(6\\cos^2t)$ → $u_1=2\\cos^3t$; $u_2'=\\cos t\\,(6\\cos^2t)$ → $u_2=6\\sin t-2\\sin^3t$. "
    "Simplify: $y_p=3-\\cos2t$."))
E(q(29, r"Use variation of parameters: $y''-3y'+2y=e^{3t}$.",
    r"$y_1=e^t$, $y_2=e^{2t}$, $W=e^t\cdot2e^{2t}-e^t\cdot e^{2t}=e^{3t}$."
    "\n\n"
    r"$u_1'=-\dfrac{e^{2t}e^{3t}}{e^{3t}}=-e^{2t}$ → $u_1=-\tfrac12e^{2t}$. $u_2'=\dfrac{e^te^{3t}}{e^{3t}}=e^{t}$ → $u_2=e^{t}$."
    "\n\n"
    r"$y_p=-\tfrac12e^{3t}+e^{3t}=\tfrac12e^{3t}$. $y=c_1e^t+c_2e^{2t}+\tfrac12e^{3t}$."))
E(q(30, r"Lecture repeated root: $y''+4y'+4y=\dfrac{e^{-2t}}{t^2}$ ($t>0$).",
    r"$y_1=e^{-2t}$, $y_2=te^{-2t}$, $W=e^{-4t}$. So $u_2'=\dfrac{y_1F}{W}=e^{2t}F=\dfrac1{t^2}$ and $u_1'=-te^{2t}F=-\dfrac1t$."
    "\n\n"
    r"$u_2=-\dfrac1t$, $u_1=-\ln t$. $y_p=-e^{-2t}\ln t-e^{-2t}$; the $-e^{-2t}$ joins $y_c$."
    "\n\n"
    r"$y=c_1e^{-2t}+c_2te^{-2t}-e^{-2t}\ln t$."))

# ---------------------------------------------------------------- 13
A(h("13. The impulse-response route"))
A(p("Lecture alternative to variation of parameters: (1) find $h(t)$, the response to $\\delta(t)$ from rest; (2) "
    "$y_p=\\int_0^t h(\\tau)f(t-\\tau)\\,d\\tau$. With Laplace, $h=\\mathcal L^{-1}\\left\\{\\frac{1}{\\text{char. poly}}\\right\\}$. "
    "Lecture: $y''+4y'+4y$ gives $H=\\frac1{(s+2)^2}$, so $h=te^{-2t}$."))
E(q(31, r"For $y''+3y'+2y=f(t)$: find $h(t)$, then the zero-state response to $f=u(t)$.",
    r"$H=\dfrac1{(s+1)(s+2)}=\dfrac1{s+1}-\dfrac1{s+2}$ → $h=e^{-t}-e^{-2t}$."
    "\n\n"
    r"$y=\int_0^t h\,d\tau=\tfrac12-e^{-t}+\tfrac12e^{-2t}$."))

# ---------------------------------------------------------------- checklist
A(h("★ Before you stop today"))
A(ul([
    "I can invert anything with a quadratic bottom by completing the square (Q3, Q7).",
    "I rewrite into $(t-a)$ **before** using the delay rule (Q9) and delay **every** $t$ when inverting (Q10).",
    "I can write a piecewise input from its jumps (Q8, Q11).",
    "I know $\\delta$ means: $e^{-as}$ in $s$, a jump in $y'$ (Q13–Q14).",
    "I can write KCL/KVL in $s$ for $R$, $L$, $C$ (Q15–Q17).",
    "I can flip-and-slide two pulses (Q20) and use the step-response trick (Q21).",
    "I get eigenvectors in one line with $V=(b,\\lambda-a)$ (Q23–Q24).",
    "I can turn a complex eigenvalue into Re/Im vectors (Q25).",
    "I can classify with tr/det and tell spiral direction (Q27).",
    "I know $u_1'=-y_2F/(a_2W)$, $u_2'=y_1F/(a_2W)$ (Q29–Q30).",
]))
A(p("**Next (Final 2, Saturday after Digital):** Euler and second-order Runge–Kutta, plus a short mixed review of today."))

if __name__ == "__main__":
    publish("day1", TITLE, B)
