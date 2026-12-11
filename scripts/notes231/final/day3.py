"""Math Methods final, Day 3 (Dec 12, after Digital): every pre-tutorial + every weekly practice-sheet problem, in course order."""
from lib import *

TITLE = "Final 3 · Tutorial + Practice-Sheet Problems, Start to End (Sat Dec 12, after Digital)"

B = []
A = B.append
E = B.extend


def remind(text):
    A(note("**Reminder:** " + text, "reminder"))


def table(header, rows):
    out = "| " + " | ".join(header) + " |\n|" + "---|" * len(header) + "\n"
    return out + "\n".join("| " + " | ".join(r) + " |" for r in rows)


A(p("**Day 3 of 4.** The prof's own problems, straight from the source, in course order: every **pre-tutorial** "
    "(T1–T10, plus the Week 6 tutorial problem) and every problem on the **weekly practice sheets** (Weeks 7–12). "
    "Last midterm, half the questions came from exactly these. Do each one on paper **before** opening the answer. "
    "**About 5 hours**, with breaks."))
A(note("Use the **Formula sheet** button for every Laplace question: it is the exam's sheet. Each block starts with a "
       "one-line reminder of the method; if it doesn't ring a bell, reread that section of **Final 1** or **Final 2**.", "tip"))
A(tbl(["Block", "Problems", "Time"], [
    ["1. Weeks 1–6 (circuits, first-order, exact, undetermined coeff.)", "T1–T5, Week 6 tutorial", "40 min"],
    ["2. Week 7: transforms", "Pre-tutorial 6 + Practice 7, P1–P6", "45 min"],
    ["3. Week 8: IVPs", "Pre-tutorial 7 + Practice 8, P1–P6", "50 min"],
    ["4. Week 9: convolution + circuits", "Pre-tutorial 8 + Practice 9, P1–P6", "60 min"],
    ["5. Week 10: linear systems", "Pre-tutorial 9 + Practice 10, P1–P6", "45 min"],
    ["6. Week 11: phase portraits + variation of parameters", "Pre-tutorial 10 + Practice 11, P1–P6", "50 min"],
    ["7. Week 12: Euler + RK2", "Practice 12, P1–P6", "40 min"],
]))
A(note("Short on time? Do the ★ ones first. Skip the n = 10 runs in block 7 (same method, just longer).", "warning"))

n = 0


def Q(prompt, answer, tag, star=False):
    global n
    n += 1
    E(q(n, prompt, answer, ("★ " if star else "") + tag))


# ================================================================ 1
A(h("1. Weeks 1–6: circuits, first-order ODEs, exact, undetermined coefficients"))
remind(r"first-order circuit: $x(t)=x_f+(x_0-x_f)e^{-t/\tau}$, $\tau=L/R$ or $RC$. Inductor current and capacitor voltage can't jump.")
Q(r"Switch was closed a long time and opens at $t=0$, leaving $L=8$ mH in a loop with $R=4\,\Omega$; $i(0)=I_s=4$ A. Find $i(t)$ for $t\ge0$ and sketch it.",
  r"$\tau=L/R=0.008/4=2$ ms. $i(t)=4e^{-t/0.002}=4e^{-500t}$ A."
  "\n\n"
  r"Sketch: starts at 4 A, falls to $4e^{-1}\approx1.47$ A at $t=2$ ms, basically 0 after $5\tau=10$ ms.", "Pre-tutorial 1", True)
Q(r"$I_s=2$ A, $R=1$ k$\Omega$ in parallel; a switch connects $C$ at $t=0$ with $V_0=0$. Find the capacitor current at $t=0^-$ and $t=0^+$. Is it discontinuous?",
  r"$t=0^-$: switch open, nothing flows into $C$: $i_C=0$."
  "\n\n"
  r"$t=0^+$: $v_C=0$ still (can't jump), so the resistor carries $v/R=0$ and **all 2 A** goes into $C$: $i_C(0^+)=2$ A."
  "\n\n"
  r"Yes: capacitor **current** can jump; capacitor **voltage** can't.", "Pre-tutorial 2", True)
remind("separable: move all $y$ to one side, all $t$ to the other, integrate both, then use the initial value.")
Q(r"(a) $\dfrac{dy}{dt}=-\dfrac ty$, $y(1)=2$. (b) $3t(y^2+1)\,dt+y(t^2+2)\,dy=0$. (c) $\dfrac{dy}{dt}=8ty+3y$.",
  r"(a) $y\,dy=-t\,dt$ → $y^2=-t^2+C$; $4=-1+C$ → $y=\sqrt{5-t^2}$."
  "\n\n"
  r"(b) Divide by $(y^2+1)(t^2+2)$: $\dfrac{3t}{t^2+2}dt+\dfrac{y}{y^2+1}dy=0$ → $\tfrac32\ln(t^2+2)+\tfrac12\ln(y^2+1)=C$ → $(t^2+2)^3(y^2+1)=K$."
  "\n\n"
  r"(c) $\dfrac{dy}{y}=(8t+3)\,dt$ → $y=Ce^{4t^2+3t}$.", "Pre-tutorial 3", True)
remind(r"exact: $M\,dt+N\,dy=0$ is exact if $M_y=N_t$. Then $F=\int M\,dt+g(y)$, fix $g$ with $F_y=N$, answer $F=C$.")
Q(r"Solve $y^3\,dt+y^2(3+3t-y)\,dy=0$ (lecture Eq. 13, already multiplied by $\mu=y^2$).",
  r"$M=y^3$, $N=3y^2+3ty^2-y^3$. $M_y=3y^2=N_t$ ✓ exact."
  "\n\n"
  r"$F=\int y^3dt=ty^3+g(y)$. $F_y=3ty^2+g'=3y^2+3ty^2-y^3$ → $g'=3y^2-y^3$ → $g=y^3-\tfrac{y^4}4$."
  "\n\n"
  r"$ty^3+y^3-\dfrac{y^4}{4}=C$.", "Pre-tutorial 4", True)
remind(r"undetermined coefficients: plug the given $y_p$ form in, match $\cos$, $\sin$ and constant terms. Use $\cos^2t=\tfrac12(1+\cos2t)$. Then $y=y_c+y_p$ and apply the conditions.")
Q(r"$y''+y=6\cos^2t$, $y(0)=0$, $y(\pi/2)=0$, with $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.",
  r"$6\cos^2t=3+3\cos2t$. Plug in: $A+(-4B+B)\cos2t+(-3D)\sin2t=3+3\cos2t$ → $A=3$, $B=-1$, $D=0$."
  "\n\n"
  r"$y(0)=c_2+3-1=0$ → $c_2=-2$. $y(\pi/2)=c_1+3-\cos\pi=c_1+4=0$ → $c_1=-4$."
  "\n\n"
  r"$y=3-4\sin t-2\cos t-\cos2t$.", "Pre-tutorial 5", True)
Q(r"$\ddot y+y=6\cos2t$, $y(0)=0$, $y(\pi/2)=0$, same $y_c$ and $y_p$ forms.",
  r"$-3B\cos2t-3D\sin2t+A=6\cos2t$ → $A=0$, $B=-2$, $D=0$."
  "\n\n"
  r"$y(0)=c_2-2=0$ → $c_2=2$. $y(\pi/2)=c_1-2\cos\pi=c_1+2=0$ → $c_1=-2$."
  "\n\n"
  r"$y=-2\sin t+2\cos t-2\cos2t$.", "Week 6 tutorial problem", True)

# ================================================================ 2
A(h("2. Week 7: transforms"))
remind("transform each term with the sheet; rewrite into $(t-a)$ before the delay rule; sifting picks $f(t_0)$ only if $t_0$ is inside the limits.")
Q(r"Use the Laplace transform to find a particular solution of $y''+y=3\cos2t+3$.",
  r"Take zero initial values: $(s^2+1)Y=\dfrac{3s}{s^2+4}+\dfrac3s$."
  "\n\n"
  r"Partial fractions give $Y=\dfrac3s-\dfrac{2s}{s^2+1}-\dfrac{s}{s^2+4}$ → $y=3-2\cos t-\cos2t$."
  "\n\n"
  r"(The forced part is $3-\cos2t$; the $-2\cos t$ is a homogeneous piece, so either counts as a particular solution.)", "Pre-tutorial 6", True)
Q(r"(a) $\displaystyle\int_{-2}^{4}(t^3+4)[\delta(t)+4\delta(t-2)]\,dt$. (b) $\displaystyle\int_{-3}^{4}t^2[\delta(t)+\delta(t+2.5)+\delta(t-5)]\,dt$.",
  r"(a) $t=0$: $4$. $t=2$: $4(8+4)=48$. Total $52$."
  "\n\n"
  r"(b) $t=0$: $0$. $t=-2.5$: $6.25$. $t=5$ is outside: $0$. Total $6.25$.", "Practice 7 P1", True)
Q(r"Find $\mathcal L\{-20e^{-5(t-2)}u(t-2)\}$.",
  r"Already in $(t-2)$ form: $-\dfrac{20e^{-2s}}{s+5}$.", "Practice 7 P2", True)
Q(r"(a) Use the derivative rule to find $\mathcal L\left\{\frac{d}{dt}(te^{-at})\right\}$. (b) Check by differentiating first.",
  r"(a) $\mathcal L\{te^{-at}\}=\dfrac1{(s+a)^2}$, and $te^{-at}=0$ at $t=0$, so $s\cdot\dfrac1{(s+a)^2}=\dfrac{s}{(s+a)^2}$."
  "\n\n"
  r"(b) $\frac{d}{dt}(te^{-at})=e^{-at}-ate^{-at}$ → $\dfrac1{s+a}-\dfrac{a}{(s+a)^2}=\dfrac{s}{(s+a)^2}$ ✓.", "Practice 7 P3")
Q(r"(a) Find $\mathcal L\left\{\int_{0^-}^t e^{-ax}dx\right\}$. (b) Check by integrating first.",
  r"(a) Time integration row: $\dfrac1s\cdot\dfrac1{s+a}=\dfrac1{s(s+a)}$."
  "\n\n"
  r"(b) $\int_0^te^{-ax}dx=\dfrac{1-e^{-at}}a$ → $\dfrac1a\left(\dfrac1s-\dfrac1{s+a}\right)=\dfrac1{s(s+a)}$ ✓.", "Practice 7 P4")
Q(r"Find $\mathcal L\{f\}$ for $f=(8t-8)[u(t-1)-u(t-2)]+(24-8t)[u(t-2)-u(t-4)]+(8t-40)[u(t-4)-u(t-5)]$.",
  r"**Fast way: slope changes.** $f$ is a continuous zig-zag: slope $+8$ from 1, $-8$ from 2, $+8$ from 4, $0$ after 5. "
  r"Each slope change $m$ at $t=a$ adds $m(t-a)u(t-a)$:"
  "\n\n"
  r"$f=8(t-1)u(t-1)-16(t-2)u(t-2)+16(t-4)u(t-4)-8(t-5)u(t-5)$"
  "\n\n"
  r"$F(s)=\dfrac{8}{s^2}\left(e^{-s}-2e^{-2s}+2e^{-4s}-e^{-5s}\right)$.", "Practice 7 P5", True)
Q(r"(a) $\mathcal L\left\{\frac d{dt}(e^{-at}\sinh\beta t)\right\}$. (b) $\mathcal L\left\{\int_{0^-}^te^{-ax}\cos\omega x\,dx\right\}$.",
  r"(a) $\sinh\beta t\to\dfrac{\beta}{s^2-\beta^2}$; shift: $\dfrac{\beta}{(s+a)^2-\beta^2}$. Value at 0 is 0, so times $s$: $\dfrac{\beta s}{(s+a)^2-\beta^2}$."
  "\n\n"
  r"(b) Damped cosine row, then divide by $s$: $\dfrac{s+a}{s\left[(s+a)^2+\omega^2\right]}$.", "Practice 7 P6")

# ================================================================ 3
A(h("3. Week 8: IVPs with Laplace"))
remind(r"$\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)$. Solve for $Y$, partial fractions, invert, check $y(0)$, $y'(0)$.")
Q(r"Solve $y''+y=3\cos2t+3$, $y(0)=0$, $y'(0)=-4$.",
  r"$(s^2+1)Y+4=\dfrac{3s}{s^2+4}+\dfrac3s$ → $Y=\dfrac3s-\dfrac{2s}{s^2+1}-\dfrac{s}{s^2+4}-\dfrac{4}{s^2+1}$."
  "\n\n"
  r"$y=3-2\cos t-4\sin t-\cos2t$. Check: $y(0)=3-2-1=0$ ✓, $y'(0)=-4$ ✓.", "Pre-tutorial 7", True)
Q(r"$y''-4y'+3y=0$, $y(0)=3$, $y'(0)=5$.",
  r"$s^2Y-3s-5-4(sY-3)+3Y=0$ → $Y=\dfrac{3s-7}{(s-1)(s-3)}=\dfrac{2}{s-1}+\dfrac{1}{s-3}$."
  "\n\n"
  r"$y=2e^t+e^{3t}$.", "Practice 8 P1", True)
Q(r"$y''+9y=20e^{-t}$, $y(0)=0$, $y'(0)=1$.",
  r"$(s^2+9)Y-1=\dfrac{20}{s+1}$ → $Y=\dfrac{s+21}{(s+1)(s^2+9)}=\dfrac{2}{s+1}+\dfrac{-2s+3}{s^2+9}$."
  "\n\n"
  r"$y=2e^{-t}-2\cos3t+\sin3t$.", "Practice 8 P2", True)
Q(r"$y''+8y'+25y=100$, $y(0)=2$, $y'(0)=20$.",
  r"$(s^2+8s+25)Y-2s-20-16=\dfrac{100}{s}$ → $Y=\dfrac{2s^2+36s+100}{s(s^2+8s+25)}$."
  "\n\n"
  r"Cover-up at $s=0$: $\dfrac{100}{25}=4$. What's left: $\dfrac{-2s+4}{(s+4)^2+9}=-2\dfrac{s+4}{(s+4)^2+9}+\dfrac{12}{(s+4)^2+9}$."
  "\n\n"
  r"$y=4+e^{-4t}\left(4\sin3t-2\cos3t\right)$. Check: $y(0)=4-2=2$ ✓.", "Practice 8 P3", True)
Q(r"$y''+4y'+4y=6\delta(t-2)$, $y(0)=y'(0)=0$.",
  r"$Y=\dfrac{6e^{-2s}}{(s+2)^2}$ → $y=6(t-2)e^{-2(t-2)}u(t-2)$.", "Practice 8 P4", True)
Q(r"$y''-2y'+y=12t$, $y(0)=4$, $y'(0)=1$.",
  r"$(s-1)^2Y-4s-1+8=\dfrac{12}{s^2}$ → $Y=\dfrac{4s-7}{(s-1)^2}+\dfrac{12}{s^2(s-1)^2}$."
  "\n\n"
  r"$\dfrac{12}{s^2(s-1)^2}=\dfrac{12}{s^2}+\dfrac{24}{s}-\dfrac{24}{s-1}+\dfrac{12}{(s-1)^2}$ and $\dfrac{4s-7}{(s-1)^2}=\dfrac4{s-1}-\dfrac3{(s-1)^2}$."
  "\n\n"
  r"$y=12t+24-20e^t+9te^t$.", "Practice 8 P5")
Q(r"$mX''+\beta X'+kX=F(t)$, $X(0)=X'(0)=0$, with $F=F_0$ for $0<t<T$ and 0 after. Find $X(t)$.",
  r"$F=F_0[u(t)-u(t-T)]$ → $X(s)=F_0\dfrac{1-e^{-sT}}{s(ms^2+\beta s+k)}$."
  "\n\n"
  r"Let $g(t)=\mathcal L^{-1}\left\{\dfrac{k}{s(ms^2+\beta s+k)}\right\}$: the unit-step response, rising from 0 to 1. Then"
  "\n\n"
  r"$X(t)=\dfrac{F_0}{k}\Big[g(t)-g(t-T)u(t-T)\Big]$."
  "\n\n"
  r"Underdamped ($\beta^2<4mk$), with $p=\frac{\beta}{2m}$, $\omega=\sqrt{\frac km-p^2}$: $\;g(t)=1-e^{-pt}\left(\cos\omega t+\frac p\omega\sin\omega t\right)$.", "Practice 8 P6")

# ================================================================ 4
A(h("4. Week 9: convolution and circuits"))
remind(r"$\mathcal L\{f*g\}=FG$. $(x*h)(t)=\int_0^tx(\tau)h(t-\tau)d\tau$. Steps in the input → use the step response and add delayed copies.")
Q(r"Signals $v=u(t)+u(t-2)-2u(t-5)$ and $h=t[u(t)-u(t-2)]$. (a) Energy and power of each. (b) $v*h$.",
  r"(a) $v=1$ on $(0,2)$, $2$ on $(2,5)$, 0 after: $E_v=1^2(2)+2^2(3)=14$. $h=t$ on $(0,2)$: $E_h=\int_0^2t^2dt=\tfrac83$. Both have finite energy, so **power $=0$**."
  "\n\n"
  r"(b) Step response of $h$: $S(t)=\int_0^th=\tfrac{t^2}2$ for $0\le t\le2$, $=2$ for $t\ge2$. Jumps of $v$: $+1$ at 0, $+1$ at 2, $-2$ at 5, so $y=S(t)+S(t-2)-2S(t-5)$:"
  "\n\n"
  r"- $0\le t<2$: $\tfrac{t^2}2$"
  "\n"
  r"- $2\le t<4$: $2+\tfrac{(t-2)^2}2$"
  "\n"
  r"- $4\le t<5$: $4$"
  "\n"
  r"- $5\le t<7$: $4-(t-5)^2$"
  "\n"
  r"- $t\ge7$ (and $t<0$): $0$", "Pre-tutorial 8", True)
Q(r"Use convolution to find $\mathcal L^{-1}\left\{\dfrac1{s^2-4}\right\}$.",
  r"$\dfrac1{s-2}\cdot\dfrac1{s+2}$ → $e^{2t}*e^{-2t}=\displaystyle\int_0^te^{2\tau}e^{-2(t-\tau)}d\tau=e^{-2t}\frac{e^{4t}-1}{4}=\frac{\sinh2t}2$.", "Practice 9 P1", True)
Q(r"$h(t)=20e^{-2t}$ for $t\ge0$. Input $20u(t)$ V. Find the output.",
  r"$\displaystyle\int_0^t20\cdot20e^{-2\tau}d\tau=200\left(1-e^{-2t}\right)$ V.", "Practice 9 P2", True)
Q(r"Use convolution to find $\mathcal L^{-1}\left\{\dfrac1{s^2(s+1)^2}\right\}$.",
  r"$t*te^{-t}=\displaystyle\int_0^t(t-\tau)\,\tau e^{-\tau}d\tau=t-2+(t+2)e^{-t}$.", "Practice 9 P3")
Q(r"$x=5[u(t)-u(t-20)]$, $h=4[u(t)-u(t-5)]$. Find $y=x*h$.",
  r"Heights multiply ($20$) times the overlap length:"
  "\n\n"
  r"- $0\le t\le5$: $20t$"
  "\n"
  r"- $5\le t\le20$: $100$"
  "\n"
  r"- $20\le t\le25$: $20(25-t)$"
  "\n"
  r"- otherwise $0$ (a trapezoid).", "Practice 9 P4", True)
Q(r"Series $RLC$: $R=4\,\Omega$, $L=400$ mH, $C=100$ mF, $v_o$ across $C$, input $v_i=10[u(t)-u(t-0.1)]$ V, zero state. Find $v_o(t)$.",
  r"$H(s)=\dfrac{1/LC}{s^2+\frac RLs+\frac1{LC}}=\dfrac{25}{s^2+10s+25}=\dfrac{25}{(s+5)^2}$ → $h=25te^{-5t}$."
  "\n\n"
  r"Response to $10u(t)$: $\;s_{10}(t)=10\left(1-e^{-5t}-5te^{-5t}\right)$."
  "\n\n"
  r"$v_o=s_{10}(t)u(t)-s_{10}(t-0.1)u(t-0.1)$. Values: $v_o(0.1)=0.902$, $v_o(0.2)=1.740$, $v_o(0.5)=1.187$, $v_o(1)=0.207$ V. Rises to a peak near $t\approx0.2$ s, then decays.", "Practice 9 P5")
Q(r"Current source $i_g$ with $20\,\Omega$ in parallel, then $5\,\Omega$ in series to a $25$ mH inductor. $i_g=10\,\mu$A on $[0,1)$ ms, $-5\,\mu$A on $[1,4)$ ms, 0 after. Find $i_o$ (through the $5\,\Omega$) and $v_o$ (across $L$).",
  r"Current divider: $I_o=I_g\dfrac{20}{25+0.025s}=I_g\dfrac{800}{s+1000}$. Step response per amp: $0.8(1-e^{-1000t})$."
  "\n\n"
  r"Jumps of $i_g$: $+10$, $-15$ at 1 ms, $+5$ at 4 ms ($\mu$A). With $r(t)=1-e^{-1000t}$:"
  "\n\n"
  r"$i_o=8r(t)u(t)-12r(t-0.001)u(t-0.001)+4r(t-0.004)u(t-0.004)\;\mu$A"
  "\n\n"
  r"$v_o=L\dfrac{di_o}{dt}=200e^{-1000t}u(t)-300e^{-1000(t-0.001)}u(t-0.001)+100e^{-1000(t-0.004)}u(t-0.004)\;\mu$V"
  "\n\n"
  r"Check: $i_o$ is continuous ($5.06\,\mu$A at 1 ms, $-3.55\,\mu$A at 4 ms). $v_o$ jumps: $73.6\to-226.4\,\mu$V at 1 ms, $-11.3\to88.7\,\mu$V at 4 ms (inductor voltage can jump).", "Practice 9 P6")

# ================================================================ 5
A(h("5. Week 10: linear systems"))
remind(r"write as $\mathbf x'=A\mathbf x$; $\lambda^2-(\text{tr})\lambda+\det=0$; eigenvector $V=(b,\lambda-a)$ from row 1; $\mathbf x=c_1V_1e^{\lambda_1t}+c_2V_2e^{\lambda_2t}$.")
Q(r"Write $y''+7y'+12y=0$ as $X'=AX$ with $x_1=y$, $x_2=x_1'$, and solve.",
  r"$A=\begin{pmatrix}0&1\\-12&-7\end{pmatrix}$. $\lambda^2+7\lambda+12=0$ → $\lambda=-3,-4$. $V=(1,\lambda)$."
  "\n\n"
  r"$X=c_1\begin{pmatrix}1\\-3\end{pmatrix}e^{-3t}+c_2\begin{pmatrix}1\\-4\end{pmatrix}e^{-4t}$.", "Pre-tutorial 9", True)
Q(r"$x'+5x-4y=0$, $y'-x+2y=0$, $x(0)=3$, $y(0)=-2$.",
  r"$A=\begin{pmatrix}-5&4\\1&-2\end{pmatrix}$, tr $-7$, det $6$ → $\lambda=-1,-6$. $V=(4,\lambda+5)$: $(1,1)$ and $(4,-1)$."
  "\n\n"
  r"$c_1+4c_2=3$, $c_1-c_2=-2$ → $c_2=1$, $c_1=-1$."
  "\n\n"
  r"$x=-e^{-t}+4e^{-6t}$, $y=-e^{-t}-e^{-6t}$.", "Practice 10 P1", True)
Q(r"$x'+3y-2x=0$, $y'-2x+3y=0$.",
  r"$A=\begin{pmatrix}2&-3\\2&-3\end{pmatrix}$, tr $-1$, det $0$ → $\lambda=0,-1$. $\lambda=0$: $(3,2)$; $\lambda=-1$: $(1,1)$."
  "\n\n"
  r"$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}3\\2\end{pmatrix}+c_2\begin{pmatrix}1\\1\end{pmatrix}e^{-t}$ (the $\lambda=0$ mode is a constant).", "Practice 10 P2", True)
Q(r"$x'+x-5y=0$, $y'+4x+5y=0$.",
  r"$A=\begin{pmatrix}-1&5\\-4&-5\end{pmatrix}$, tr $-6$, det $25$ → $\lambda=-3\pm4j$. For $-3+4j$: $V=(5,\,-2+4j)$."
  "\n\n"
  r"$\begin{pmatrix}x\\y\end{pmatrix}=e^{-3t}\left[c_1\begin{pmatrix}5\cos4t\\-2\cos4t-4\sin4t\end{pmatrix}+c_2\begin{pmatrix}5\sin4t\\4\cos4t-2\sin4t\end{pmatrix}\right]$.", "Practice 10 P3", True)
Q(r"$2x'+y'-2x-7y=0$, $3x'+2y'-2x-8y=0$.",
  r"Solve the pair for $x',y'$: $\begin{pmatrix}2&1\\3&2\end{pmatrix}\begin{pmatrix}x'\\y'\end{pmatrix}=\begin{pmatrix}2&7\\2&8\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}$, inverse of the left matrix is $\begin{pmatrix}2&-1\\-3&2\end{pmatrix}$."
  "\n\n"
  r"$A=\begin{pmatrix}2&6\\-2&-5\end{pmatrix}$, tr $-3$, det $2$ → $\lambda=-1,-2$. $V=(6,\lambda-2)$: $(2,-1)$ and $(3,-2)$."
  "\n\n"
  r"$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}2\\-1\end{pmatrix}e^{-t}+c_2\begin{pmatrix}3\\-2\end{pmatrix}e^{-2t}$.", "Practice 10 P4")
Q(r"$x'+3x-6y=0$, $y'=x-3y$, $x(0)=0$, $y(0)=2$.",
  r"$A=\begin{pmatrix}-3&6\\1&-3\end{pmatrix}$, tr $-6$, det $3$ → $\lambda=-3\pm\sqrt6$. $V=(6,\lambda+3)\sim(\sqrt6,\pm1)$."
  "\n\n"
  r"Use $(\sqrt6,1)$ and $(-\sqrt6,1)$: $\sqrt6(c_1-c_2)=0$, $c_1+c_2=2$ → $c_1=c_2=1$."
  "\n\n"
  r"$x=\sqrt6\left(e^{(-3+\sqrt6)t}-e^{(-3-\sqrt6)t}\right)$, $y=e^{(-3+\sqrt6)t}+e^{(-3-\sqrt6)t}$.", "Practice 10 P5")
Q(r"$x'=-12x-7y$, $y'=19x+11y$.",
  r"tr $-1$, det $-132+133=1$ → $\lambda=-\frac12\pm j\frac{\sqrt3}2$. For the $+$ one: $V=(-7,\lambda+12)$, doubled: $(-14,\;23+j\sqrt3)$. With $\beta=\frac{\sqrt3}2$:"
  "\n\n"
  r"$\begin{pmatrix}x\\y\end{pmatrix}=e^{-t/2}\left[c_1\begin{pmatrix}-14\cos\beta t\\23\cos\beta t-\sqrt3\sin\beta t\end{pmatrix}+c_2\begin{pmatrix}-14\sin\beta t\\23\sin\beta t+\sqrt3\cos\beta t\end{pmatrix}\right]$.", "Practice 10 P6")

# ================================================================ 6
A(h("6. Week 11: phase portraits and variation of parameters"))
remind(r"classify by eigenvalues (or tr/det). Spiral direction: second entry of $A$'s first column $<0$ → clockwise. Variation of parameters: $u_1'=-\frac{y_2F}{a_2W}$, $u_2'=\frac{y_1F}{a_2W}$.")
Q(r"$y''+y'+y=0$ with $x_1=y$, $x_2=x_1'$. Find $A$, the eigenvalues, and sketch the phase portrait.",
  r"$A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$, $\lambda^2+\lambda+1=0$ → $\lambda=-\frac12\pm j\frac{\sqrt3}2$."
  "\n\n"
  r"**Stable spiral** (Re $<0$). First column $(0,-1)$: second entry negative → **clockwise**, spiralling into the origin."
  "\n\n"
  r"Real solution ($\beta=\frac{\sqrt3}2$): $\mathbf x=e^{-t/2}\left[c_1\begin{pmatrix}\cos\beta t\\-\frac12\cos\beta t-\beta\sin\beta t\end{pmatrix}+c_2\begin{pmatrix}\sin\beta t\\-\frac12\sin\beta t+\beta\cos\beta t\end{pmatrix}\right]$.", "Pre-tutorial 10", True)
Q(r"$y''-3y'+2y=0$, $y(0)=-1$, $y'(0)=0$. Then as $\mathbf x'=A\mathbf x$: eigenvalues, eigenvectors, classify, sketch through $(-1,0)$.",
  r"Roots $1,2$: $y=c_1e^t+c_2e^{2t}$; $c_1+c_2=-1$, $c_1+2c_2=0$ → $y=-2e^t+e^{2t}$."
  "\n\n"
  r"$A=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$, $\lambda=1$: $(1,1)$; $\lambda=2$: $(1,2)$. **Unstable node**: arrows out on both lines."
  "\n\n"
  r"Paths leave the origin tangent to the slow line $(1,1)$ and bend toward the fast direction $(1,2)$ far out. From $(-1,0)$: $\mathbf x=-2(1,1)e^t+(1,2)e^{2t}$, heads down-left first then swings up and out along $+(1,2)$ as $e^{2t}$ wins.", "Practice 11 P1", True)
Q(r"Variation of parameters: $y''-y=e^x$.",
  r"$y_1=e^x$, $y_2=e^{-x}$, $W=e^x(-e^{-x})-e^xe^{-x}=-2$."
  "\n\n"
  r"$u_1'=-\dfrac{e^{-x}e^x}{-2}=\tfrac12$ → $u_1=\tfrac x2$. $u_2'=\dfrac{e^xe^x}{-2}$ → $u_2=-\tfrac14e^{2x}$."
  "\n\n"
  r"$y_p=\tfrac x2e^x-\tfrac14e^x$ (last bit joins $y_c$). $y=c_1e^x+c_2e^{-x}+\tfrac12xe^x$.", "Practice 11 P2", True)
Q(r"$x'=x+y$, $y'=x-y$: general solution, classify, sketch.",
  r"tr $0$, det $-2$ → $\lambda=\pm\sqrt2$: **saddle**. $V=(1,\lambda-1)$: $(1,\sqrt2-1)$ for $\sqrt2$ (out), $(1,-\sqrt2-1)$ for $-\sqrt2$ (in)."
  "\n\n"
  r"$\begin{pmatrix}x\\y\end{pmatrix}=c_1\begin{pmatrix}1\\\sqrt2-1\end{pmatrix}e^{\sqrt2t}+c_2\begin{pmatrix}1\\-\sqrt2-1\end{pmatrix}e^{-\sqrt2t}$. Paths come in along the steep line, leave along the shallow one.", "Practice 11 P3", True)
Q(r"Variation of parameters: $y''+y=\sec x$.",
  r"$y_1=\cos x$, $y_2=\sin x$, $W=1$. $u_1'=-\sin x\sec x=-\tan x$ → $u_1=\ln|\cos x|$. $u_2'=\cos x\sec x=1$ → $u_2=x$."
  "\n\n"
  r"$y=c_1\cos x+c_2\sin x+\cos x\ln|\cos x|+x\sin x$.", "Practice 11 P4", True)
Q(r"$x'+x+2y'+3y=0$, $x'-2x+5y'=0$. Write as $\mathbf z'=A\mathbf z$, solve, classify, give the rotation.",
  r"$\begin{pmatrix}1&2\\1&5\end{pmatrix}\mathbf z'=\begin{pmatrix}-1&-3\\2&0\end{pmatrix}\mathbf z$ → $A=\frac13\begin{pmatrix}5&-2\\-1&1\end{pmatrix}\begin{pmatrix}-1&-3\\2&0\end{pmatrix}=\begin{pmatrix}-3&-5\\1&1\end{pmatrix}$."
  "\n\n"
  r"tr $-2$, det $2$ → $\lambda=-1\pm j$: **stable spiral**, first column $(-3,1)$ → **counter-clockwise**."
  "\n\n"
  r"$V=(-5,\,2+j)$: $\mathbf z=e^{-t}\left[c_1\begin{pmatrix}-5\cos t\\2\cos t-\sin t\end{pmatrix}+c_2\begin{pmatrix}-5\sin t\\\cos t+2\sin t\end{pmatrix}\right]$.", "Practice 11 P5")
Q(r"Variation of parameters: $y''+3y'+2y=3e^{-2x}+x$.",
  r"$y_1=e^{-x}$, $y_2=e^{-2x}$, $W=-e^{-3x}$. $u_1'=e^{x}F$, $u_2'=-e^{2x}F$ with $F=3e^{-2x}+x$."
  "\n\n"
  r"$u_1=-3e^{-x}+(x-1)e^x$, $u_2=-3x-\left(\tfrac x2-\tfrac14\right)e^{2x}$."
  "\n\n"
  r"$y_p=-3xe^{-2x}+\tfrac x2-\tfrac34$ (after moving $e^{-2x}$ terms into $y_c$). $y=c_1e^{-x}+c_2e^{-2x}-3xe^{-2x}+\tfrac x2-\tfrac34$.", "Practice 11 P6")

# ================================================================ 7
A(h("7. Week 12: Euler and RK2"))
remind(r"Euler $y\leftarrow y+hf$. Modified Euler $k_1=hf(x,y)$, $k_2=hf(x+h,y+k_1)$, $y\leftarrow y+\frac{k_1+k_2}2$. Midpoint $k_2=hf(x+\frac h2,y+\frac{k_1}2)$, $y\leftarrow y+k_2$. Going backwards means $h<0$.")
Q(r"$y'=2x+y$, $y(0)=0$, $n=5$ steps to $y(0.5)$: (a) Euler (b) modified Euler. Exact: $y=2e^x-2x-2$.",
  table(["$x$", "Euler $y$", "mod. Euler $y$"], [
      ["0", "0", "0"], ["0.1", "0", "0.01"], ["0.2", "0.02", "0.04205"], ["0.3", "0.062", "0.098465"],
      ["0.4", "0.1282", "0.181804"], ["0.5", "**0.221020**", "**0.294894**"]])
  + "\n\n" + r"Exact $y(0.5)=2e^{0.5}-3=0.297443$. Mod. Euler first step: $k_1=0$, $k_2=0.1(0.2+0)=0.02$, $y=0.01$.", "Practice 12 P1", True)
Q(r"$y'=x^2-y$, $y(1)=0$, $n=6$ to $y(1.6)$: (a) Euler (b) modified Euler. Exact: $y=x^2-2x+2-e^{1-x}$.",
  table(["$x$", "Euler $y$", "mod. Euler $y$"], [
      ["1.0", "0", "0"], ["1.1", "0.1", "0.1055"], ["1.2", "0.211", "0.221928"], ["1.3", "0.3339", "0.350144"],
      ["1.4", "0.46951", "0.490931"], ["1.5", "0.618559", "0.644992"], ["1.6", "**0.781703**", "**0.812968**"]])
  + "\n\n" + r"Exact $0.811188$.", "Practice 12 P2", True)
Q(r"$y'=\sin y$, $y(0)=1$: $y(1)$ with $n=5$ and $n=10$, Euler and modified Euler. Exact: $\tan\frac y2=e^x\tan\frac12$.",
  table(["", "Euler", "mod. Euler"], [["$n=5$ ($h=0.2$)", "1.944388", "1.953061"], ["$n=10$ ($h=0.1$)", "1.951092", "1.955471"]])
  + "\n\n" + r"Exact $1.956295$. Euler's error roughly halves with $n$ doubled; modified Euler's roughly quarters.", "Practice 12 P3")
Q(r"$y'=\dfrac{x-y}{x+y}$, $y(3)=2$, find $y(1)$ (step **backwards**, $h=-0.4$ for $n=5$, $h=-0.2$ for $n=10$). Exact: $y^2+2xy-x^2=7$.",
  table(["", "Euler", "mod. Euler"], [["$n=5$", "1.882374", "2.000409"], ["$n=10$", "1.938096", "2.000054"]])
  + "\n\n" + r"Exact $y(1)=2$. First Euler step: $f(3,2)=\frac15$, $y=2+(-0.4)(0.2)=1.92$.", "Practice 12 P4")
Q(r"Midpoint method for $y'=x^2+y^2$, $y(1)=2$, to $y(0.5)$ with $n=5$ and $n=10$. Compare with Euler and modified Euler.",
  table(["", "Euler", "mod. Euler", "Midpoint"], [["$n=5$ ($h=-0.1$)", "0.734216", "0.854442", "0.861414"],
                                             ["$n=10$ ($h=-0.05$)", "0.794784", "0.849547", "0.850924"]])
  + "\n\n" + r"Reference (very fine steps): $0.847957$. No closed form here. First midpoint step: $k_1=-0.1(1+4)=-0.5$; midpoint $(0.95,\,1.75)$: $k_2=-0.1(0.9025+3.0625)=-0.3965$; $y=1.6035$.", "Practice 12 P5")
Q(r"Devise Euler for $y''=x+y$ ($v=y'$), $y(0)=y'(0)=0$, and approximate $y(1)$. Exact: $y=\sinh x-x$.",
  r"$y\leftarrow y+hv$, $v\leftarrow v+h(x+y)$, both from the old row."
  "\n\n"
  + table(["$x$", "$y$", "$v$"], [["0", "0", "0"], ["0.2", "0", "0"], ["0.4", "0", "0.04"], ["0.6", "0.008", "0.12"],
                                 ["0.8", "0.032", "0.2416"], ["1.0", "**0.08032**", "0.408"]])
  + "\n\n" + r"With $h=0.2$: $y(1)\approx0.0803$. With $h=0.1$: $0.1225$. Exact $\sinh1-1=0.175201$: Euler is slow to converge here.", "Practice 12 P6")

# ================================================================ checklist
A(h("★ End of day"))
A(ul([
    "All ★ problems done without peeking? Circle the ones you missed and redo **only those** tomorrow morning.",
    "Most-missed types to recheck: complex partial fractions (P8-2, P8-3), convolution intervals (PT8, P9-4), eigenvector signs (P10-1), variation of parameters integrals (P11-2, P11-4).",
    "**Sunday morning (Final 4):** mixed drill with textbook and new problems.",
]))

if __name__ == "__main__":
    publish("day3", TITLE, B)
