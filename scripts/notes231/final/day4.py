"""Math Methods final, Day 4 (Dec 13): mixed drill -- lecture examples, textbook-style and own problems, with reminders."""
from lib import *

TITLE = "Final 4 · Exam-Day Drill (Sun Dec 13 morning)"

B = []
A = B.append
E = B.extend
n = 0


def Q(prompt, answer, tag=""):
    global n
    n += 1
    E(q(n, prompt, answer, tag))


def remind(text):
    A(note("**Reminder:** " + text, "reminder"))


A(p("**Day 4 of 4.** Drill, not reading. Each block opens with a 1–2 line reminder, then exam-style problems: the prof's "
    "**lecture examples** (★, he reuses them), textbook-style problems and new ones in the same shape. Weighted toward "
    "what you said matters most: **circuits**, the trickier **ODE methods**, **Laplace**, **Linear**, and **Euler/RK2**. "
    "**About 3 hours.** Time yourself: ~8 min per problem."))
A(note("**Formula sheet** button = your exam sheet. Use it for every Laplace problem, exactly as in the exam.", "tip"))
A(tbl(["Block", "Problems", "Time"], [
    ["1. Circuits (time domain)", "Q1–Q3", "20 min"],
    ["2. Tricky ODE methods", "Q4–Q9", "40 min"],
    ["3. Laplace (incl. lecture examples)", "Q10–Q17", "60 min"],
    ["4. Linear systems", "Q18–Q21", "30 min"],
    ["5. Euler / RK2", "Q22–Q24", "20 min"],
    ["6. Last-hour sheet", "the rules to memorize", "10 min"],
]))

# ================================================================ 1
A(h("1. Circuits (time domain)"))
remind(r"first order: $x=x_f+(x_0-x_f)e^{-t/\tau}$, $\tau=RC$ or $L/R$. Parallel $RLC$: $s^2+\frac{1}{RC}s+\frac1{LC}=0$, $\alpha=\frac1{2RC}$, $\omega_0=\frac1{\sqrt{LC}}$: $\alpha>\omega_0$ over, $=$ critical, $<$ under.")
Q(r"A $50\,\mu$F capacitor charged to 10 V discharges through $2$ k$\Omega$ from $t=0$. Find $v(t)$ and the time it reaches 1 V.",
  r"$\tau=RC=0.1$ s, $v=10e^{-10t}$ V. $1=10e^{-10t}$ → $t=\frac{\ln10}{10}=0.230$ s.")
Q(r"Series $RL$: 12 V source switched in at $t=0$, $R=4\,\Omega$, $L=2$ H, $i(0)=1$ A. Find $i(t)$.",
  r"$i_f=12/4=3$ A, $\tau=L/R=0.5$ s. $i=3+(1-3)e^{-2t}=3-2e^{-2t}$ A.")
Q(r"Parallel $RLC$: $R=200\,\Omega$, $L=50$ mH, $C=0.2\,\mu$F. Find the roots and the damping type.",
  r"$\alpha=\frac{1}{2RC}=12500$, $\omega_0^2=\frac1{LC}=10^8$ → $\omega_0=10^4$. $\alpha>\omega_0$: **overdamped**."
  "\n\n"
  r"$s=-12500\pm\sqrt{12500^2-10^8}=-12500\pm7500$ → $-5000$, $-20000$. So $v=A_1e^{-5000t}+A_2e^{-20000t}$.")

# ================================================================ 2
A(h("2. Tricky ODE methods"))
remind(r"linear first order $y'+P(t)y=Q$: multiply by $\mu=e^{\int P}$, then $(\mu y)'=\mu Q$. Not exact? try $\mu(x)=e^{\int (M_y-N_x)/N\,dx}$. Undetermined coefficients: if your guess solves the homogeneous equation, multiply it by $t$.")
Q(r"Solve $y'+\dfrac2ty=t$, $y(1)=1$.",
  r"$\mu=e^{\int2/t}=t^2$: $(t^2y)'=t^3$ → $t^2y=\frac{t^4}4+C$. $y(1)=1$ → $C=\frac34$."
  "\n\n"
  r"$y=\dfrac{t^2}4+\dfrac{3}{4t^2}$.")
Q(r"Solve $(2xy+3)\,dx+(x^2+4y)\,dy=0$.",
  r"$M_y=2x=N_x$ ✓ exact. $F=\int M\,dx=x^2y+3x+g(y)$; $F_y=x^2+g'=x^2+4y$ → $g=2y^2$."
  "\n\n"
  r"$x^2y+3x+2y^2=C$.")
Q(r"$(3xy+y^2)\,dx+(x^2+xy)\,dy=0$. Show it is not exact, find an integrating factor $\mu(x)$, and solve.",
  r"$M_y=3x+2y$, $N_x=2x+y$: not exact. $\dfrac{M_y-N_x}{N}=\dfrac{x+y}{x(x+y)}=\dfrac1x$ → $\mu=x$."
  "\n\n"
  r"Now $M=3x^2y+xy^2$, $N=x^3+x^2y$ (exact). $F=x^3y+\tfrac12x^2y^2=C$.")
Q(r"Reduction of order: $y_1=x$ solves $x^2y''-2xy'+2y=0$. Find $y_2$.",
  r"Try $y=vx$: $y'=v'x+v$, $y''=v''x+2v'$. Plug in:"
  "\n\n"
  r"$x^2(v''x+2v')-2x(v'x+v)+2vx=x^3v''=0$ (everything else cancels)."
  "\n\n"
  r"So $v''=0$ → $v=x$ (drop constants) → $y_2=x\cdot x=x^2$. $\;y=c_1x+c_2x^2$.")
Q(r"$y''+4y=8\sin2t$. Find $y_p$.",
  r"$\sin2t$ already solves $y''+4y=0$ (roots $\pm2j$), so guess $y_p=t(A\cos2t+B\sin2t)$."
  "\n\n"
  r"Plugging in gives $-4A\sin2t+4B\cos2t=8\sin2t$ → $A=-2$, $B=0$. $y_p=-2t\cos2t$.")
Q(r"$y''-y'-2y=4t$. Find the general solution.",
  r"Roots $2,-1$. Guess $y_p=at+b$: $-a-2(at+b)=4t$ → $a=-2$, $b=1$."
  "\n\n"
  r"$y=c_1e^{2t}+c_2e^{-t}-2t+1$.")

# ================================================================ 3
A(h("3. Laplace"))
remind(r"quadratic bottom → complete the square; repeated root → one term per power; $e^{-as}$ → invert first, then replace $t$ by $t-a$ and multiply by $u(t-a)$.")
Q(r"Find $f(t)$ for $F(s)=\dfrac{6(s+2)}{(s+1)(s+3)(s+4)}$.",
  r"Cover-up: $K_{-1}=\frac{6(1)}{(2)(3)}=1$, $K_{-3}=\frac{6(-1)}{(-2)(1)}=3$, $K_{-4}=\frac{6(-2)}{(-3)(-1)}=-4$."
  "\n\n"
  r"$f=e^{-t}+3e^{-3t}-4e^{-4t}$.")
Q(r"Find $f(t)$ for $F(s)=\dfrac{10}{s(s^2+2s+5)}$.",
  r"$\dfrac{10}{s(s^2+2s+5)}=\dfrac2s+\dfrac{-2s-4}{s^2+2s+5}=\dfrac2s-2\dfrac{s+1}{(s+1)^2+4}-\dfrac{2}{(s+1)^2+4}$."
  "\n\n"
  r"$f=2-e^{-t}\left(2\cos2t+\sin2t\right)$.")
Q(r"Series $RC$: $R=1\,\Omega$, $C=1$ F, source $10u(t)$ V, $v_C(0)=2$ V. Find $v_C$ with Laplace.",
  r"KVL: $RC\,v_C'+v_C=10$ → $sV-2+V=\dfrac{10}s$ → $V=\dfrac{10}{s(s+1)}+\dfrac2{s+1}=\dfrac{10}s-\dfrac8{s+1}$."
  "\n\n"
  r"$v_C=10-8e^{-t}$ V.")
Q(r"Lecture Ex 8.2: $y''+4y=f(t)$, $f=1$ on $(0,1)$, $-1$ on $(1,2)$, 0 after; $y(0)=y'(0)=0$.",
  r"$f=u(t)-2u(t-1)+u(t-2)$, so $Y=P(s)(1-2e^{-s}+e^{-2s})$ with $P=\dfrac1{s(s^2+4)}=\dfrac14\cdot\dfrac1s-\dfrac14\cdot\dfrac{s}{s^2+4}$ → $p=\tfrac14(1-\cos2t)$."
  "\n\n"
  r"$y=\tfrac14(1-\cos2t)u(t)-\tfrac12\big(1-\cos2(t-1)\big)u(t-1)+\tfrac14\big(1-\cos2(t-2)\big)u(t-2)$.", "★ lecture")
Q(r"Lecture Ex 8.3: $y''+4y=\delta(t-2\pi)$, $y(0)=0$, $y'(0)=-2$.",
  r"$(s^2+4)Y+2=e^{-2\pi s}$ → $Y=-\dfrac{2}{s^2+4}+\dfrac{e^{-2\pi s}}{s^2+4}$."
  "\n\n"
  r"$y=-\sin2t+\tfrac12\sin2(t-2\pi)\,u(t-2\pi)=-\sin2t+\tfrac12\sin2t\,u(t-2\pi)$. Check: $y'$ jumps by $+1$ at $2\pi$ ✓.", "★ lecture")
Q(r"Lecture Ex 8.1: $2y''+3y'-2y=te^{-2t}$, $y(0)=0$, $y'(0)=-2$.",
  r"$(2s^2+3s-2)Y+4=\dfrac{1}{(s+2)^2}$ → $Y=\dfrac{1-4(s+2)^2}{(2s-1)(s+2)^3}$."
  "\n\n"
  r"$=\dfrac{A}{2s-1}+\dfrac{B}{s+2}+\dfrac{C}{(s+2)^2}+\dfrac{D}{(s+2)^3}$ with $A=-\frac{192}{125}$, $B=\frac{96}{125}$, $C=-\frac2{25}$, $D=-\frac15$."
  "\n\n"
  r"$y=-\frac{96}{125}e^{t/2}+\frac{96}{125}e^{-2t}-\frac{2}{25}te^{-2t}-\frac1{10}t^2e^{-2t}$. (Note $\frac{1}{2s-1}=\frac12\cdot\frac1{s-1/2}$.)", "★ lecture")
Q(r"Lecture Ex 9.9: invert $V(s)=\dfrac{1.92s^2}{(s^2+1)(s^2+1.6s+1)}$ (the parallel $RLC$ driven by $1.2\cos t$).",
  r"Poles $\pm j$ and $-0.8\pm0.6j$. Residues: $K_1=0.6$ at $s=-j$ (so $0.6$ at $+j$ too), $K_3=1\angle-126.87^\circ$ at $s=-0.8+0.6j$."
  "\n\n"
  r"Pair formula $2|K|e^{-\alpha t}\cos(\beta t+\theta)$: $\;v=1.2\cos t+2e^{-0.8t}\cos(0.6t-126.87^\circ)$."
  "\n\n"
  r"Check $v(0)=1.2+2\cos(-126.87^\circ)=1.2-1.2=0$ ✓ (no initial energy).", "★ lecture")
Q(r"Lecture alternative: for $y''+4y'+4y=f(t)$, $h=te^{-2t}$. Find the zero-state response to $f=u(t)$.",
  r"$\displaystyle\int_0^t\tau e^{-2\tau}d\tau=\frac14-e^{-2t}\left(\frac t2+\frac14\right)$.", "★ lecture")

# ================================================================ 4
A(h("4. Linear systems"))
remind(r"$V=(b,\lambda-a)$; complex $\lambda$: Re and Im of $Ve^{\lambda t}$; $\det<0$ saddle, $\text{tr}^2<4\det$ spiral.")
Q(r"Lecture Week 10: $2y''+3y'-2y=0$ as $\mathbf x'=A\mathbf x$. Find $A$, eigenvalues, eigenvectors, general solution.",
  r"$y''=y-\tfrac32y'$ → $A=\begin{pmatrix}0&1\\1&-\frac32\end{pmatrix}$. $2\lambda^2+3\lambda-2=0$ → $\lambda=\frac12,-2$."
  "\n\n"
  r"$V=(1,\lambda)$: $(1,\frac12)\sim(2,1)$ and $(1,-2)$. $\;\mathbf x=c_1\begin{pmatrix}2\\1\end{pmatrix}e^{t/2}+c_2\begin{pmatrix}1\\-2\end{pmatrix}e^{-2t}$ (a saddle).", "★ lecture")
Q(r"Classify: (a) $\begin{pmatrix}3&0\\0&-2\end{pmatrix}$ (b) $\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}$ (c) $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ (d) $\begin{pmatrix}0&2\\-2&0\end{pmatrix}$.",
  r"(a) $3,-2$: saddle. (b) $-1\pm2j$: stable spiral, counter-clockwise (first column $(-1,1)$). (c) $1,3$: unstable node. (d) $\pm2j$: center (closed loops, clockwise).")
Q(r"Variation of parameters: $y''+y=\tan t$.",
  r"$y_1=\cos t$, $y_2=\sin t$, $W=1$. $u_1'=-\sin t\tan t=\cos t-\sec t$ → $u_1=\sin t-\ln|\sec t+\tan t|$. $u_2'=\cos t\tan t=\sin t$ → $u_2=-\cos t$."
  "\n\n"
  r"$y_p=\sin t\cos t-\cos t\ln|\sec t+\tan t|-\sin t\cos t=-\cos t\ln|\sec t+\tan t|$.")
Q(r"Solve $\mathbf x'=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}\mathbf x$ (real form).",
  r"$\lambda=-1+2j$: $V=(b,\lambda-a)=(-4,\,2j)\sim(2,-j)$."
  "\n\n"
  r"$(2,-j)(\cos2t+j\sin2t)$: real $(2\cos2t,\ \sin2t)$, imaginary $(2\sin2t,\ -\cos2t)$."
  "\n\n"
  r"$\mathbf x=e^{-t}\left[c_1\begin{pmatrix}2\cos2t\\\sin2t\end{pmatrix}+c_2\begin{pmatrix}2\sin2t\\-\cos2t\end{pmatrix}\right]$.")

# ================================================================ 5
A(h("5. Euler / RK2"))
remind(r"RK2: $k_1=hf(t_n,y_n)$, $k_2=hf(t_n+\alpha h,\,y_n+\beta k_1)$, $y_{n+1}=y_n+ak_1+bk_2$; $a+b=1$, $\alpha b=\beta b=\frac12$.")
Q(r"$y'=y-t$, $y(0)=2$, $h=0.1$: two steps of Euler, then of modified Euler. Exact $y=e^t+t+1$.",
  r"Euler: $2+0.1(2)=2.2$, then $2.2+0.1(2.1)=2.41$."
  "\n\n"
  r"Mod. Euler step 1: $k_1=0.2$, $k_2=0.1(2.2-0.1)=0.21$ → $2.205$. Step 2: $k_1=0.2105$, $k_2=0.1(2.4155-0.2)=0.22155$ → $2.421025$."
  "\n\n"
  r"Exact $y(0.2)=2.421403$.")
Q(r"Is $a=\frac13$, $b=\frac23$, $\alpha=\beta=\frac34$ a second-order RK method?",
  r"$a+b=1$ ✓, $\alpha b=\frac34\cdot\frac23=\frac12$ ✓, $\beta b=\frac12$ ✓. **Yes.**")
Q(r"Write $y''+2y'+y=0$, $y(0)=1$, $y'(0)=0$ as an Euler scheme and do one step with $h=0.1$.",
  r"$u=y'$: $y\leftarrow y+hu$, $u\leftarrow u+h(-2u-y)$."
  "\n\n"
  r"$y_1=1+0.1(0)=1$, $u_1=0+0.1(-0-1)=-0.1$.")

# ================================================================ 6
A(h("6. Last-hour sheet (not on the formula sheet)"))
A(tbl(["Topic", "Memorize"], [
    ["sin / cos", "$\\cos\\omega t\\to\\frac{s}{s^2+\\omega^2}$, $\\sin\\omega t\\to\\frac{\\omega}{s^2+\\omega^2}$"],
    ["Delay rule use", "rewrite in $(t-a)$ first; inverse: invert, then $t\\to t-a$, times $u(t-a)$"],
    ["Sifting", "$\\int f\\delta(t-t_0)=f(t_0)$ if $t_0$ inside the limits"],
    ["Elements in $s$", "$R$, $Ls$, $\\frac1{Cs}$; KCL $I=V(\\frac1R+\\frac1{Ls}+Cs)$"],
    ["Complex pair", "$2|K|e^{-\\alpha t}\\cos(\\beta t+\\theta)$, or complete the square"],
    ["Eigenvalues", "$\\lambda^2-\\text{tr}\\,\\lambda+\\det=0$; eigenvector $(b,\\lambda-a)$"],
    ["Complex $\\lambda$", "$c_1\\mathrm{Re}\\{Ve^{\\lambda t}\\}+c_2\\mathrm{Im}\\{Ve^{\\lambda t}\\}$"],
    ["Classify", "$\\det<0$ saddle; $\\text{tr}^2<4\\det$ spiral; sign of tr = stable/unstable"],
    ["Variation of parameters", "$u_1'=-\\frac{y_2F}{a_2W}$, $u_2'=\\frac{y_1F}{a_2W}$, $W=y_1y_2'-y_1'y_2$"],
    ["Euler", "$y\\leftarrow y+hf$; 2nd order: $y\\leftarrow y+hu$, $u\\leftarrow u+hf$ (old row)"],
    ["RK2", "$a+b=1$, $\\alpha b=\\beta b=\\frac12$; mod. Euler $(\\frac12,\\frac12,1,1)$; midpoint $(0,1,\\frac12,\\frac12)$"],
    ["Errors", "halve $h$: Euler error ÷2, RK2 error ÷4"],
]))

if __name__ == "__main__":
    publish("day4", TITLE, B)
