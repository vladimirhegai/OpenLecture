# Final Study Guide

# Start here · Learn, then practice

For each method, read one worked example and solve the practice directly below it. The professor’s tutorial problems are beside the methods they use. Try the original tutorial problem nearby on a blank page, then open **Show solution** to compare your steps.

Start with B if the early ODE methods feel rusty. Go to E, F, and G for the later material. Click **Formula sheet** in the toolbar to open the draggable Laplace sheet. After the lessons, use the final run to practice choosing the method, or go straight to the tutorial review at the end.

**Lessons** · [B Differential equations](#b) · [C Uniqueness](#c) · [D Circuits](#d) · [E Laplace transforms](#e) · [F Linear systems](#f) · [G Euler & RK2](#g)

**For a second pass** · [Complete tutorial review](#tutorials) · [Extra practice by topic](#extra-practice) · [All 30 assigned questions](#practice-bank) · [Final run](#final-run)

## B · Find the general solution

An ODE asks for a function $y(t)$. Read $y'$ as its slope and $y''$ as how fast the slope changes. The **general solution** contains all the curves that satisfy the equation on the interval you are working on.

**1. Name the equation.** The highest derivative gives the order. It's linear if $y$ and its derivatives each appear on their own to the first power. For a linear equation, move all terms involving $y$ or its derivatives to the left. A zero right side means **homogeneous**. If every coefficient on the left is a number, you have **constant coefficients**. If there is no explicit $t$, the equation is **autonomous**.

**2. Pick the method.** Start with the highest derivative.

| What you see | Example | Method |
|---|---|---|
| First order, a $t$-part times a $y$-part | $y'=2ty$ | [B1 · Separate](#b1) |
| First order, linear | $y'+y=t$ | [B2 · Integrating factor](#b2) |
| Written with $dt$ and $dy$, cross derivatives agree | $(t-y)\,dt-(t+y)\,dy=0$ | [B3 · Exact](#b3) |
| Written with $dt$ and $dy$, cross derivatives differ | $y\,dt+(3+3t-y)\,dy=0$ | [B4 · Try a multiplier](#b4) |
| Second order, constant coefficients, zero right side | $y''+3y'+2y=0$ | [B5 · Characteristic roots](#b5) |
| Second order, constant coefficients, simple forcing | $y''+y=6\cos^2t$ | [B6 · Guess the particular part](#b6) |
| Second order, homogeneous, one solution given | $y''-ty'+y=0$, $y_1=t$ | [B7 · Reduction of order](#b7) |

**3. Use the data.** Leave the constants in place when the question asks for a general solution. A first-order problem usually gives one value to fix $C$. A second-order problem usually gives two conditions to fix $c_1,c_2$.

An initial value problem gives data at one time, such as $y(0)$ and $y'(0)$. Endpoint data can give $y$ at two different times. Use the times and quantities actually given.

**4. Check.** Substitute $y$ and its derivatives into the ODE, then check every given value separately.

**Example: Worked example · What does it mean to solve an ODE?**

Find all functions satisfying $y'=6t$. Then choose the one with $y(0)=4$.

1. **Integrate.** We want a function whose slope is $6t$. Integration reverses differentiation.

   $$y=\int 6t\,dt=3t^2+C$$
2. **Use the data.** At $t=0$, only $C$ remains. The given value picks $C=4$.

   $$y(0)=C=4$$

**Answer:** The general solution is $y=3t^2+C$. The starting value gives $y=3t^2+4$.

#### Try it

**Problem: ★ Problem 6 · W2 · Name it, then route it · lecture Example 2.1 and others** (introductory)

For each equation, give its order, and say whether it is linear, homogeneous, constant-coefficient and autonomous. Then say which method (B1–B7) solves it.

(a) $t^3y^{\prime\prime}+e^ty^{\prime}+y=0$

(b) $\dfrac{dy}{dt}=\dfrac{y^2}{t^3}$

(c) $y^{\prime\prime}+2y^{\prime}+5y=10$

(d) $\dfrac{di}{dt}+5i=50$

(e) $(t-y)\,dt-(t+y)\,dy=0$

<details><summary>Solution</summary>

1. (a) Highest derivative is $y^{\prime\prime}$, so 2nd order. Every $y$ is to the power 1, so linear. Right side is $0$, so homogeneous. But $t^3$ and $e^t$ are in front, not numbers. That’s the “$t$ in front” case → [B7](#b7) (once they give you one solution).
2. (b) $y^2$ is not power 1, so nonlinear. But it splits: $\frac{1}{t^3}\cdot y^2$ is a $t$-part times a $y$-part → [B1](#b1).
3. (c) 2nd order, linear, numbers in front. Right side is $10$, not $0$ → [B6](#b6).
4. (d) 1st order, linear ($p=5$, $f=50$) → [B2](#b2). It has no $t$, so it’s also autonomous, and B1 works too: $\frac{di}{50-5i}=dt$.
5. (e) Solve for $y^{\prime}$: $y^{\prime}=\frac{t-y}{t+y}$. $y$ is in a denominator, so nonlinear, and it won’t split. Test $M=t-y$, $N=-(t+y)$: both partials are $-1$ → exact, [B3](#b3).

**Answer:** (a) B7. (b) B1. (c) B6. (d) B2 (or B1). (e) B3.

</details>

**Problem: Problem 7 · W2 · Check, then pick the member that fits** (introductory)

Which of $y=t^2$, $\;y=t^2+1$, $\;y=5t^2$ solve $ty^{\prime}-2y=0$? Which one also satisfies $y(1)=5$?

<details><summary>Solution</summary>

1. **Type:** checking solutions. Plug each one in and see if you get $0$.
2. $y=t^2$: $y^{\prime}=2t$.

   $$t(2t)-2t^2=0\ \checkmark$$
3. $y=t^2+1$: $y^{\prime}=2t$.

   $$t(2t)-2(t^2+1)=-2\neq0\ \times$$
4. $y=5t^2$: $y^{\prime}=10t$.

   $$t(10t)-2(5t^2)=0\ \checkmark$$
5. **Condition:** at $t=1$, $t^2=1$ and $5t^2=5$. Only $5t^2$ gives $5$.

**Answer:** $t^2$ and $5t^2$ are solutions (both are $Ct^2$); $t^2+1$ is not. Only $y=5t^2$ satisfies $y(1)=5$.

</details>

### B1 (Priority 3) · Separable equations

**Use this when** you can write $y'=f(t)h(y)$, with $f(t)$ containing only $t$ and $h(y)$ containing only $y$. Factor first if needed. Any first-order equation of the form $y'=h(y)$ has $f(t)=1$.

1. **Write** $\dfrac{1}{h(y)}\,dy=f(t)\,dt$.
2. **Integrate** both sides. One constant $C$ is enough.
3. **Solve for $y$** if convenient. An implicit equation can be a complete general solution. Check any constant solution lost when you divided by $h(y)$.
4. **Plug in** the given data. Use the starting point to choose the branch if there is a square root.

**Example: Separate, integrate, then choose the branch**

Solve $y'=-t/y$ with $y(1)=2$.

1. **Separate.** Multiply by $y$ and write the differentials.

   $$y\,dy=-t\,dt$$
2. **Integrate.** Move the two squared terms together and absorb the factor of two into $C$.

   $$\frac{y^2}{2}=-\frac{t^2}{2}+C_0\quad\Rightarrow\quad y^2+t^2=C$$
3. **Plug in.** At $t=1$, $y=2$ gives $C=5$. Take the positive square root to pass through $(1,2)$.

   $$y=\sqrt{5-t^2}$$
4. **Check the interval.** The original equation divides by $y$. Stop at the two points where the root reaches zero.

   $$-\sqrt5<t<\sqrt5$$

**Answer:** $y(t)=\sqrt{5-t^2}$ on $(-\sqrt5,\sqrt5)$.

#### Try it

**Problem: Separate an equation after factoring** (introductory)

Solve $y'=8ty+3y$ with $y(0)=2$.

<details><summary>Solution</summary>

1. **Factor.** Both terms share a $y$.

   $$y'=(8t+3)y$$
2. **Separate and integrate.** Divide by $y$ on the branch through $y=2$.

   $$\ln|y|=4t^2+3t+C_0$$
3. **Plug in.** Exponentiate and absorb the sign into $C$. At zero the exponential is one.

   $$y=Ce^{4t^2+3t},\quad C=2$$

**Answer:** $y=2e^{4t^2+3t}$.

</details>

### B2 (Priority 3) · Linear first order with an integrating factor

**Use this when** you can write $y'+p(t)y=f(t)$. If a coefficient multiplies $y'$, divide the entire equation by it first.

1. **Find the factor** $\mu=e^{\int p(t)\,dt}$. Skip $+C$ in this integral.
2. **Multiply** every term by $\mu$. The left side is exactly $(\mu y)'$ by the product rule.
3. **Integrate** $(\mu y)'=\mu f$, add $C$, and divide by $\mu$.
4. **Plug in** the given data.

**Example: Worked example · One product rule unlocks a linear equation**

Solve $y'+2y=4$, with $y(0)=1$.

1. **Find the factor.** The multiplier of $y$ is $2$, so the factor is $e^{2t}$.

   $$\mu=e^{\int 2\,dt}=e^{2t}$$
2. **Multiply.** You get exactly the two terms from differentiating $e^{2t}y$.

   $$(e^{2t}y)'=4e^{2t}$$
3. **Integrate and divide.** The antiderivative of $4e^{2t}$ is $2e^{2t}$.

   $$e^{2t}y=2e^{2t}+C\quad\Rightarrow\quad y=2+Ce^{-2t}$$
4. **Plug in $t=0$.** Then $1=2+C$, so $C=-1$.

   $$y=2-e^{-2t}$$

**Answer:** $y(t)=2-e^{-2t}$. It starts at $1$ and moves toward $2$.

#### Try it

**Problem: Normalize first, then use the product rule** (introductory)

Solve $2y'+4y=2e^t$ with $y(0)=0$.

<details><summary>Solution</summary>

1. **Normalize.** Divide all three terms by two.

   $$y'+2y=e^t$$
2. **Multiply.** Here $p=2$, so $\mu=e^{2t}$.

   $$(e^{2t}y)'=e^{3t}$$
3. **Integrate and divide.** The integral of $e^{3t}$ is $e^{3t}/3$.

   $$y=\tfrac13e^t+Ce^{-2t}$$
4. **Plug in.** At zero, $0=\tfrac13+C$.

   $$C=-\tfrac13$$

**Answer:** $y=(e^t-e^{-2t})/3$.

</details>

**Problem: ★ Pre-tutorial 3 · Three first-order equations** (intermediate)

Solve all three.

**(a)** $y'=-t/y$, with $y(1)=2$.

**(b)** $3t(y^2+1)\,dt+y(t^2+2)\,dy=0$.

**(c)** $y'=8ty+3y$.

<details><summary>Solution</summary>

1. **Part a · Separate and integrate.** Move $y$ to the left. One constant absorbs the factor of two.

   $$y\,dy=-t\,dt\quad\Rightarrow\quad y^2+t^2=C$$
2. **Part a · Use the point.** $4+1=5$ and $y>0$ at the point. On this branch, the ODE is defined while $y>0$.

   $$y=\sqrt{5-t^2},\quad -\sqrt5<t<\sqrt5$$
3. **Part b · Divide.** The factors $t^2+2$ and $y^2+1$ are strictly positive.

   $$\frac{3t}{t^2+2}\,dt+\frac{y}{y^2+1}\,dy=0$$
4. **Part b · Integrate.** Each numerator is a multiple of its denominator's derivative. Multiply by two and exponentiate.

   $$3\ln(t^2+2)+\ln(y^2+1)=C_0$$
5. **Part c · Factor and separate.** For $y\ne0$, divide by $y$ and integrate. The final family also includes $y=0$.

   $$\ln|y|=4t^2+3t+C_0$$
6. **Part c · Integrating factor route.** Move $(8t+3)y$ to the left. The derivative of $\mu y$ is zero, so $\mu y=C$.

   $$\mu=e^{-4t^2-3t}$$

**Answer:** (a) $y=\sqrt{5-t^2}$. (b) $(t^2+2)^3(y^2+1)=C$, $C>0$. (c) $y=Ce^{4t^2+3t}$.

</details>

**Problem: ★ Problem 12 · W3 · The lecture’s RL equation · lecture §1.1** (introductory)

Solve $\dfrac{di}{dt}+5i=50$, $\;i(0)=0$ (the series RL circuit of the Week 3 lecture, $i$ in amperes).

<details><summary>Solution</summary>

1. **Type:** linear → B2. Here the unknown is $i$ instead of $y$.
2. **Write:** $i^{\prime}$ is already alone.

   $$p=5,\qquad f=50$$
3. **Find $\mu$.**

   $$\mu=e^{5t}$$
4. **Multiply:** the left side becomes one derivative.

   $$(e^{5t}i)^{\prime}=50e^{5t}$$
5. **Integrate:** $\int50e^{5t}\,dt=10e^{5t}$.

   $$e^{5t}i=10e^{5t}+C$$
6. **Divide** by $e^{5t}$.

   $$i=10+Ce^{-5t}$$
7. **Plug in** $i(0)=0$.

   $$0=10+C\quad\Rightarrow\quad C=-10$$

**Answer:** $i(t)=10(1-e^{-5t})\,\mathrm{A}$. It climbs from 0 to 10 A. The shortcut gives the 10 straight away: $F/k=50/5$.

</details>

**Problem: Original tutorial · Choose between separation and an integrating factor** (intermediate)

Solve both IVPs. For each one, name the method before you start.

**(a)** $y'=(1+t)(y-2)$, with $y(0)=5$.

**(b)** $ty'+2y=t^3$, with $y(1)=3$ and $t>0$.

<details><summary>Solution</summary>

1. **Part a · separate.** The right side is a $t$-part times a $y$-part. The starting value puts you on the branch $y>2$.

   $$\frac{dy}{y-2}=(1+t)\,dt$$
2. **Part a · integrate and use the data.** Exponentiate after integration. At zero the exponential is one, so its multiplier is $3$.

   $$\ln|y-2|=t+t^2/2+C \quad\Rightarrow\quad y=2+3e^{t+t^2/2}$$
3. **Part b · normalize.** Divide the entire equation by $t$. The coefficient of $y$ after division is $2/t$.

   $$y'+\frac2t y=t^2,\qquad \mu=e^{2\ln t}=t^2$$
4. **Part b · multiply and integrate.** Recognize the product rule on the left. The right side is $t^4$.

   $$(t^2y)'=t^4\quad\Rightarrow\quad y=\frac{t^3}{5}+\frac{C}{t^2}$$
5. **Part b · use the data.** At $t=1$, $1/5+C=3$.

   $$C=\frac{14}{5}$$

**Answer:** (a) $y=2+3e^{t+t^2/2}$. (b) $y=t^3/5+14/(5t^2)$ on $t>0$.

</details>

### B3 (Priority 4) · Exact equations

**Use this when** the equation is in the form $M\,dt+N\,dy=0$ and $M_y=N_t$. A subscript means differentiate in that letter while treating the other letter as a constant.

1. **Write** $M$ and $N$ with their signs, then **test** $M_y=N_t$.
2. **Integrate $M$ in $t$** to begin $U=\int M\,dt+h(y)$. The $h(y)$ accounts for terms that disappear when you differentiate in $t$.
3. **Match $N$.** Differentiate $U$ in $y$ and set it equal to $N$. Solve for $h'(y)$ and integrate in $y$.
4. **Answer** $U(t,y)=C$. Its total change is $M\,dt+N\,dy=0$ along the solution. Use the given point to find $C$ if needed.

**Example: Worked example · Recover the missing part of the potential**

Solve $2ty\,dt+(t^2+3y^2)\,dy=0$.

1. **Test.** Both cross derivatives are $2t$.

   $$M_y=2t=N_t$$
2. **Integrate $M$ in $t$.** Any function of $y$ vanishes when you differentiate in $t$, so keep a placeholder $h(y)$.

   $$U=t^2y+h(y)$$
3. **Match $N$.** Differentiating $U$ in $y$ gives $t^2+h'(y)$. Thus $h'=3y^2$, so $h=y^3$.

   $$U_y=t^2+3y^2=N$$
4. **Set the height equal to a constant.** Along a solution, the total change in $U$ is zero.

   $$t^2y+y^3=C$$

**Answer:** $t^2y+y^3=C$. The answer is a curve described by a constant.

#### Try it

**Problem: ★ Problem 15 · W4 · Test, then solve · lecture exercise (a)** (introductory)

Test $3t\,dt+4y\,dy=0$ for exactness, and if so, solve.

<details><summary>Solution</summary>

1. **Type:** $M\,dt+N\,dy=0$ → test for B3.
2. **Write:** already in form.

   $$M=3t,\qquad N=4y$$
3. **Test:** $M$ has no $y$ and $N$ has no $t$, so both are $0$.

   $$M_y=0,\qquad N_t=0\quad\checkmark$$
4. **Integrate $M$ in $t$.**

   $$U=\tfrac32t^2+h(y)$$
5. **Match $N$:** $U_y=h^{\prime}(y)$ must equal $4y$.

   $$h^{\prime}=4y\quad\Rightarrow\quad h=2y^2$$
6. **Answer:** $U=C$. Multiply by $2$ ($2C$ is a new $C$).

   $$3t^2+4y^2=C$$

**Answer:** Exact. $3t^2+4y^2=C$: ellipses. (It’s also separable: $4y\,dy=-3t\,dt$.)

</details>

**Problem: ★ Problem 17 · W4 · The sign trap · lecture exercise (c)** (intermediate)

Solve $2ty\,y^{\prime}=t^2-y^2$.

<details><summary>Solution</summary>

1. **Type:** not separable, not linear ($y^2$) → write with $dt$, $dy$ and test for B3.
2. **Write:** $2ty\,dy=(t^2-y^2)\,dt$. Moving $2ty\,dy$ left makes it **negative**.

   $$\begin{gathered}(t^2-y^2)\,dt-2ty\,dy=0 \\ M=t^2-y^2,\qquad N=-2ty\end{gathered}$$
3. **Test.**

   $$M_y=-2y,\qquad N_t=-2y\quad\checkmark$$
4. **Integrate $M$ in $t$.**

   $$U=\tfrac13t^3-ty^2+h(y)$$
5. **Match $N$:** $U_y=-2ty+h^{\prime}$ must equal $-2ty$.

   $$h^{\prime}=0$$
6. **Answer:** $U=C$. Multiply by $3$ ($3C$ is a new $C$).

   $$t^3-3ty^2=C$$

**Answer:** $t^3-3ty^2=C$. Keep $+2ty\,dy$ (wrong sign) and the test gives $-2y\neq2y$.

</details>

### B4 (Priority 4) · Make an equation exact with a multiplier

**Use this when** $M_y\ne N_t$ and one of the ratios below reduces to a function of one variable.

**Only $t$ left:** $\dfrac{M_y-N_t}{N}=f(t)$ gives $\mu=e^{\int f(t)\,dt}$.

**Only $y$ left:** $\dfrac{N_t-M_y}{M}=h(y)$ gives $\mu=e^{\int h(y)\,dy}$.

**Multiply** both $M$ and $N$ by $\mu$. **Recheck** the cross derivatives, then use the B3 steps. Work on an interval where the calculation is defined, and test excluded values in the original equation separately.

**Example: Find a multiplier that depends only on y**

Solve $y\,dt+(3+3t-y)\,dy=0$ on a branch with $y\ne0$.

1. **Test.** The cross derivatives differ.

   $$M_y=1,\quad N_t=3$$
2. **Find the factor.** The $t$-ratio has both letters. The $y$-ratio simplifies to $2/y$.

   $$\frac{N_t-M_y}{M}=\frac2y,\quad \mu=e^{2\ln|y|}=y^2$$
3. **Multiply and recheck.** The new cross derivatives are both $3y^2$.

   $$y^3\,dt+y^2(3+3t-y)\,dy=0$$
4. **Integrate and match.** Start with $U=ty^3+h(y)$. Matching $U_y$ to the new $N$ gives $h'=3y^2-y^3$.

   $$h(y)=y^3-\frac{y^4}{4}$$

**Answer:** $ty^3+y^3-y^4/4=C$. The constant solution $y=0$ also satisfies the original equation.

#### Try it

**Problem: Find a multiplier that depends only on t** (introductory)

Solve $(t^2+y)\,dt-t\,dy=0$ for $t>0$.

<details><summary>Solution</summary>

1. **Test.** The partial derivatives are $M_y=1$ and $N_t=-1$.

   $$\frac{M_y-N_t}{N}=-\frac2t$$
2. **Multiply.** The factor is $t^{-2}$. The new cross derivatives are both $1/t^2$.

   $$\left(1+\frac{y}{t^2}\right)dt-\frac1t\,dy=0$$
3. **Integrate and match.** Start with $U=t-y/t+h(y)$. Its $y$ derivative must equal $-1/t$, so $h'=0$.

   $$U=t-\frac yt=C$$

**Answer:** $y=t^2-Ct$ for $t>0$.

</details>

**Problem: ★ Pre-tutorial 4 · Finish the exact equation from lecture** (intermediate)

Solve $y^3\,dt+y^2(3+3t-y)\,dy=0$. This is the equation after multiplication by $\mu=y^2$.

<details><summary>Solution</summary>

1. **Test.** Read $M=y^3$ and $N=y^2(3+3t-y)$.

   $$M_y=3y^2=N_t$$
2. **Integrate M in t.** Treat $y$ as a constant for this integral.

   $$U=ty^3+h(y)$$
3. **Match N.** Differentiate $U$ in $y$. The terms $3ty^2$ cancel.

   $$h'=3y^2-y^3\quad\Rightarrow\quad h=y^3-y^4/4$$
4. **Set U equal to C.** The equation describes a level curve. The horizontal solution $y=0$ satisfies the ODE as well.

**Answer:** $ty^3+y^3-y^4/4=C$.

</details>

**Problem: Original tutorial · Make an equation exact and use the starting point** (intermediate)

Find the implicit solution of $y\,dt+(2t+y)\,dy=0$ through $(t,y)=(0,3)$. Work on the branch near that point.

<details><summary>Solution</summary>

1. **Test.** With $M=y$ and $N=2t+y$, the cross derivatives are $M_y=1$ and $N_t=2$.
2. **Find the factor.** The ratio with only $y$ left is $(N_t-M_y)/M=1/y$. Near the starting point $y>0$.

   $$\mu=e^{\ln y}=y$$
3. **Multiply and check.** The cross derivatives of the new coefficients both equal $2y$.

   $$y^2\,dt+(2ty+y^2)\,dy=0$$
4. **Find the potential.** Integrate $y^2$ in $t$ to get $U=ty^2+h(y)$. Matching $U_y$ to $2ty+y^2$ gives $h'=y^2$.

   $$U=ty^2+\frac{y^3}{3}$$
5. **Use the point.** At $(0,3)$, the potential equals $27/3$.

   $$C=9$$

**Answer:** $ty^2+y^3/3=9$ on the local branch through $(0,3)$.

</details>

### B5 (Priority 1) · Second order, constant coefficients, right side zero

**Use this when** $ay''+by'+cy=0$ with numbers $a,b,c$. Start with $ar^2+br+c=0$. Trying $y=e^{rt}$ gives this quadratic because each derivative brings down another $r$.

**Two distinct real roots** $r_1,r_2$ give $c_1e^{r_1t}+c_2e^{r_2t}$. For $r=-1,-2$, use $e^{-t}$ and $e^{-2t}$.

**One repeated root** $r$ gives $(c_1+c_2t)e^{rt}$. For $(r+2)^2=0$, use $e^{-2t}$ and $te^{-2t}$.

**Complex roots** $\alpha\pm j\beta$ give $e^{\alpha t}(c_1\cos\beta t+c_2\sin\beta t)$. Here $j^2=-1$, so $r^2=-9$ gives $r=\pm3j$ and the modes are $\cos3t,\sin3t$. The real part controls growth or decay. The positive number $\beta$ is the frequency in radians per unit time.

**Use the data last.** If you are given $y'(0)$, differentiate the entire solution before setting $t=0$.

**Example: Worked example · Use two starting conditions**

Solve $y''+3y'+2y=0$, with $y(0)=3$ and $y'(0)=-4$.

1. **Find both roots.**

   $$r^2+3r+2=(r+1)(r+2)=0$$
2. **Build and differentiate.** We need both equations because the data include the slope.

   $$y=c_1e^{-t}+c_2e^{-2t},\quad y'=-c_1e^{-t}-2c_2e^{-2t}$$
3. **Plug in.** Subtract $c_1+c_2=3$ from $c_1+2c_2=4$. This gives $c_2=1$, then $c_1=2$.

   $$c_1+c_2=3,\quad c_1+2c_2=4$$

**Answer:** $y=2e^{-t}+e^{-2t}$.

#### Try it

**Problem: Problem 20 · W5 · A repeated root** (introductory)

Solve $4y^{\prime\prime}+4y^{\prime}+y=0$, $\;y(0)=4$, $y^{\prime}(0)=0$.

<details><summary>Solution</summary>

1. **Type:** second order, numbers in front, right side $0$ → B5.
2. **Write** the quadratic.

   $$4s^2+4s+1=0$$
3. **Solve:** $b^2-4ac=16-16=0$, so one root. The formula gives $s=\frac{-4}{8}$.

   $$s=-\tfrac12\ \text{(twice)}$$
4. **Pick:** repeated root → Case 2.

   $$y=(c_1+c_2t)\,e^{-t/2}$$
5. **Differentiate** with the product rule.

   $$y^{\prime}=c_2e^{-t/2}-\tfrac12(c_1+c_2t)\,e^{-t/2}$$
6. **Plug in** $t=0$.

   $$c_1=4,\qquad c_2-\tfrac12c_1=0$$
7. Put $c_1=4$ into the second equation.

   $$c_2=2$$

**Answer:** $y=(4+2t)\,e^{-t/2}$.

</details>

**Problem: Problem 21 · W5 · No damping term** (intermediate)

Solve $y^{\prime\prime}+9y=0$, $\;y(0)=2$, $y^{\prime}(0)=3$.

<details><summary>Solution</summary>

1. **Type:** second order, numbers in front, right side $0$ → B5.
2. **Write** the quadratic. No $y^{\prime}$, so no $s$ term.

   $$s^2+9=0$$
3. **Solve:** $s^2=-9$, and $\sqrt{-9}=j3$.

   $$s=\pm j3$$
4. **Pick:** Case 3 with $\sigma=0$, $\omega=3$. $e^{0t}=1$, so no exponential.

   $$y=c_1\cos3t+c_2\sin3t$$
5. **Differentiate.**

   $$y^{\prime}=-3c_1\sin3t+3c_2\cos3t$$
6. **Plug in** $t=0$: $\cos0=1$, $\sin0=0$.

   $$c_1=2,\qquad 3c_2=3\ \Rightarrow\ c_2=1$$

**Answer:** $y=2\cos3t+\sin3t$. Nothing shrinks it, so it swings forever: that’s the ideal LC circuit in [D2](#d).

</details>

### B6 (Priority 2) · Second order with forcing

**Use this when** $ay''+by'+cy=f(t)$ has constant coefficients and the question gives a simple forcing or asks for undetermined coefficients.

1. **Find $y_c$** by setting the right side to zero and solving as in B5.
2. **Guess $y_p$.** Use $A$ for a constant, or $B\cos\omega t+D\sin\omega t$ for a sine or cosine. Include both sine and cosine because a derivative can turn one into the other. If a trial duplicates a homogeneous mode, multiply that part by $t$, twice if needed for a double root.
3. **Substitute** the trial into the left side. Match the coefficient of each shape on both sides.
4. **Combine** $y=y_c+y_p$. **Plug in** any initial or endpoint values here, after adding the two parts.

**Example: Worked example · Pick the trial and match coefficients**

Find the general solution of $y''+y=3+3\cos2t$.

1. **Solve the zero-right-side part.** $r^2+1=0$, so the two modes are $\cos t$ and $\sin t$.

   $$y_c=c_1\cos t+c_2\sin t$$
2. **Choose a trial.** The constant contributes $A$, and twice differentiating the trigonometric terms multiplies each by $-4$.

   $$y_p=A+B\cos2t+D\sin2t$$
3. **Match one coefficient at a time.** $A=3$, $-3B=3$, and $-3D=0$.

   $$y_p''+y_p=A-3B\cos2t-3D\sin2t$$
4. **Check by substitution.**

   $$(3-\cos2t)''+3-\cos2t=3+3\cos2t$$

**Answer:** $y=3-\cos2t+c_1\cos t+c_2\sin t$. This equation comes back in the tutorials with different data.

#### Try it

**Problem: ★ Pre-tutorial 5 · Two endpoint conditions and a trig square** (intermediate)

Solve $y''+y=6\cos^2t$ with $y(0)=y(\pi/2)=0$. Use $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.

<details><summary>Solution</summary>

1. **Rewrite the right side.** Use the double-angle identity for the squared cosine.

   $$6\cos^2t=3+3\cos2t$$
2. **Find the particular part.** Substitute the given trial into $y_p''+y_p$ and match the constant, cosine and sine terms.

   $$A-3B\cos2t-3D\sin2t=3+3\cos2t$$
3. **Combine.** The match gives $A=3,\ B=-1,\ D=0$. Use the order of constants in the given $y_c$.

   $$y=3-\cos2t+c_1\sin t+c_2\cos t$$
4. **Use both endpoints.** At zero the cosine terms give $2+c_2$. At $\pi/2$, $\cos2t=-1$ and $\sin t=1$ give $4+c_1$.

   $$2+c_2=0,\qquad 4+c_1=0$$

**Answer:** $y=3-\cos2t-4\sin t-2\cos t$.

</details>

**Problem: Original tutorial · Fix a resonant trial and meet two endpoint values** (intermediate)

Solve $y''+4y=8\cos(2t)$ by undetermined coefficients, with $y(0)=1$ and $y(\pi/4)=0$.

<details><summary>Solution</summary>

1. **Find the homogeneous part.** The roots of $r^2+4=0$ are $\pm2j$.

   $$y_c=c_1\cos(2t)+c_2\sin(2t)$$
2. **Adjust the trial.** Both unmodified sine and cosine already solve the homogeneous equation. Multiply the trial by $t$.

   $$y_p=t[A\cos(2t)+B\sin(2t)]$$
3. **Match.** After applying the operator, the terms still multiplied by $t$ cancel. Match the sine and cosine coefficients.

   $$y_p''+4y_p=-4A\sin(2t)+4B\cos(2t)$$
4. **Use the endpoints.** $A=0$, $B=2$. At zero only $c_1$ remains. At $\pi/4$ the sine equals one, giving $c_2+\pi/2=0$.

   $$c_1=1,\qquad c_2=-\frac{\pi}{2}$$

**Answer:** $y(t)=\cos(2t)+(2t-\pi/2)\sin(2t)$.

</details>

### B7 (Priority 5) · Reduction of order

**Use this when** you are given one solution $y_1$ of a second-order homogeneous equation and asked for another.

1. **Write** $y=y_1v$ and use the product rule for $y'$ and $y''$.
2. **Substitute.** The terms multiplied by $v$ cancel because $y_1$ solves the original ODE.
3. **Set** $w=v'$. Solve the first-order equation for $w$, then integrate to find $v$.
4. **Build** $y_2=y_1v$. For one new mode, set the multiplier constant in $w$ to one and drop any additive constant in $v$. An additive constant just gives another copy of $y_1$.

**Example: Worked example · Make the second-order equation first-order**

Given that $y_1=t$ solves $ty''-y'= -y/t$ for $t>0$, find a second independent solution.

1. **Write $y=tv$.** Differentiate with the product rule.

   $$y'=v+tv',\quad y''=2v'+tv''$$
2. **Substitute.** The terms in $v$ cancel. Let $w=v'$ so you only have a first-order equation.

   $$t^2v''+tv'=0\quad\Rightarrow\quad w'=-w/t$$
3. **Integrate twice.** Pick $w=1/t$, then $v=\ln t$, and multiply by $t$.

   $$y_2=t\ln t$$

**Answer:** $y_2=t\ln t$. It is independent because $y_2/y_1=\ln t$ varies with $t$.

#### Try it

**Problem: Original · A known solution with a variable coefficient** (introductory)

For $ty''-y'=0$ on $t>0$, use the known solution $y_1=1$ to find a second solution.

<details><summary>Solution</summary>

1. **Substitute.** With $y_1=1$, the trial is $y=v$. Put $w=v'$.

   $$tw'-w=0$$
2. **Solve for w.** Choose a nonzero solution and separate on $t>0$.

   $$\frac{w'}w=\frac1t\quad\Rightarrow\quad w=t$$
3. **Integrate.** One integral is $t^2/2$. Rescale the resulting mode by two.

   $$y_2=t^2$$

**Answer:** $y_2=t^2$. The general solution is $c_1+c_2t^2$.

</details>

**Problem: Lecture · W6 · Recover a second solution** (intermediate)

For $y''-ty'+y=0$, start from $y_1=t$ and find a second solution on an interval away from $0$.

<details><summary>Solution</summary>

1. **Substitute.** With $y=tv$, differentiate using the product rule. The terms containing $v$ cancel.

   $$tv''+(2-t^2)v'=0$$
2. **Solve for the first derivative.** Write $w=v'$ and separate on an interval avoiding zero.

   $$\frac{w'}w=t-\frac2t\quad\Rightarrow\quad w=\frac{e^{t^2/2}}{t^2}$$
3. **Integrate and multiply.** Choose a base point $t_*$ on the same interval. A definite integral gives a complete second mode.

**Answer:** $y_2(t)=t\int_{t_*}^{t}e^{\xi^2/2}\xi^{-2}\,d\xi$.

</details>

## C · Decide where the solution is unique

An initial value problem asks which curve passes through a given starting point. **Existence** means a solution is guaranteed there. **Uniqueness** means only one is guaranteed.

For a first-order equation $y'=F(t,y)$, check that $F$ and its partial derivative in $y$ are continuous near the starting point. For example, $y'=-t/y$ has a guarantee near $(1,2)$, since $y$ stays away from zero in a small neighborhood.

For a linear ODE with data at $t_0$, divide by the coefficient of the highest derivative. Then find the largest open interval containing $t_0$ on which the coefficients and the right side are continuous.

**Example: Worked example · Find the guaranteed interval without solving**

For $(t-3)y''+y'=2t$ with data at $t=1$, find the guaranteed interval.

1. **Divide first.** The coefficients or the right side can fail where the denominator vanishes.

   $$y''+\frac{1}{t-3}y'=\frac{2t}{t-3}$$
2. **Stay with the initial time.** The break at $3$ divides the line in two. Since $1<3$, take the left interval.

   $$t_0=1\in(-\infty,3)$$

**Answer:** $(-\infty,3)$.

#### Try it

**Problem: Original · Interval instead of solving** (introductory)

Find the guaranteed interval for $(t-2)(t+1)y''+3y'+y=t$ with data given at $t=0$.

<details><summary>Solution</summary>

After division the coefficients can fail at $-1$ and $2$. The interval containing $0$ is $(-1,2)$.

**Answer:** 

</details>

**Problem: Problem 26 · W3 · Same equation, two starting points** (introductory)

For $\dfrac{dy}{dt}=\sqrt{y}$: (a) does the theorem guarantee a unique solution through $(1,4)$? (b) through $(1,0)$? For (b), check that $y=0$ and $y=\dfrac{(t-1)^2}{4}$ (for $t\ge1$) both pass through $(1,0)$ and solve the ODE.

<details><summary>Solution</summary>

1. **Type:** exactly one solution? First order → C1.
2. **Write.**

   $$F=\sqrt y$$
3. **Differentiate** in $y$.

   $$F_y=\dfrac{1}{2\sqrt y}$$
4. **Find where it breaks:** $F$ needs $y\ge0$, and $F_y$ blows up at $y=0$.

   $$y\le0$$
5. **Check the points:** (a) $(1,4)$ has $y_0=4>0$ → unique. (b) $(1,0)$ is on $y=0$ → no guarantee.
6. **Two solutions through $(1,0)$:** for $y=\frac{(t-1)^2}{4}$, $y^{\prime}=\frac{t-1}{2}=\sqrt y$ when $t\ge1$ ✓. For $y=0$: $0=\sqrt0$ ✓.

**Answer:** (a) Yes, exactly one solution through $(1,4)$. (b) No guarantee, and in fact at least two solutions pass through $(1,0)$.

</details>

## D · Circuits → ODE → solution

A capacitor stores energy in its **voltage** $v_C$. An inductor stores energy in its **current** $i_L$. Across an ordinary switch, those are the values to carry from just before ($0^-$) to just after ($0^+$).

For a single capacitor or inductor, the answer starts at its carried value $x_0$ and approaches a final value $x_f$. Write $x(t)=x_f+(x_0-x_f)e^{-t/\tau}$. The time constant is $\tau=RC$ for an RC circuit and $L/R$ for an RL circuit. Use the resistance seen by the storage element in the after-switch circuit.

**Example: Worked example · The before / after picture for an RC step**

An initially uncharged $1\,\mathrm{mF}$ capacitor charges from a $6\,\mathrm V$ source through $2\,\mathrm{k}\Omega$. Find $v_C(t)$ and the initial current through the resistor.

1. **Carry the voltage across.** Initially the capacitor voltage is zero.

   $$v_C(0^+)=v_C(0^-)=0$$
2. **Look far ahead.** When the voltage stops changing, the capacitor current is zero. The resistor drop is zero, so the capacitor ends at the source voltage.

   $$v_C(\infty)=6\,\mathrm V$$
3. **Find the time constant.** Multiply the resistance and capacitance, then put the starting and ending voltages into the exponential.

   $$\tau=(2000)(0.001)=2\,\mathrm s$$
4. **Check the current at the switch.** Initially the whole $6\,\mathrm V$ appears across the resistor.

   $$i_R(0^+)=\frac{6}{2000}\,\mathrm A=3\,\mathrm{mA}$$

**Answer:** $v_C=6(1-e^{-t/2})\,\mathrm V$ and $i_R(0^+)=3\,\mathrm{mA}$.

#### Try it

**Problem: ★ Pre-tutorial 2 · What jumps in an RC circuit?** (intermediate)

A switch connects a capacitor with $v_C(0^-)=0$ to a $2\,\mathrm A$ current source in parallel with a $1\,\mathrm{k}\Omega$ resistor. Find $i_C(0^-)$ and $i_C(0^+)$ in the passive direction. Which quantity jumps?

<details><summary>Solution</summary>

1. **Before.** The isolated capacitor has no current, so $i_C(0^-)=0$.
2. **Carry across.** The capacitor voltage stays at zero at the switch. The resistor has the same voltage.

   $$i_R(0^+)=\frac{v_C(0^+)}R=0$$
3. **Apply KCL.** The entire source current initially goes into the capacitor.

   $$i_C(0^+)=2-i_R(0^+)=2\,\mathrm A$$

**Answer:** $i_C(0^-)=0$, $i_C(0^+)=2\,\mathrm A$. The current jumps and the voltage stays continuous.

</details>

**Problem: ★ Pre-tutorial 1 · RL natural response and sketch** (intermediate)

The switch opens after a long time. The remaining RL loop has $L=8\,\mathrm{mH}$, $R=4\,\Omega$ and $i_L(0^+)=4\,\mathrm A$ in the decay-current direction. Find and sketch $i_L(t)$ for $t\ge0$.

<details><summary>Solution</summary>

1. **Carry across.** Inductor current stays continuous. Use the supplied starting value $4\,\mathrm A$.
2. **Write the after-switch equation.** The inductor discharges through the resistor, so the final current is zero.

   $$0.008i_L'+4i_L=0$$
3. **Find the time constant.** Use seconds with the coefficient $500$ in the exponential.

   $$\tau=\frac{L}{R}=0.002\,\mathrm s$$
4. **Sketch.** Start at $4$, mark $4/e$ at $2$ ms, and draw a smooth exponential towards zero.

**Answer:** $i_L(t)=4e^{-500t}\,\mathrm A$ for $t\ge0$.

</details>

**Problem: Original tutorial · Start a capacitor with a negative voltage** (intermediate)

A $0.5\,\mathrm F$ capacitor and a $4\,\Omega$ resistor share two terminals. An upward current source in parallel steps from $0$ to $3\,\mathrm A$ at $t=0$. The capacitor is prepared with $v_C(0^-)=-2\,\mathrm V$ just before the step. Take the top terminal as positive and the branch currents $i_R,i_C$ downward.

Find $i_C(0^+)$, the final voltage, and $v_C(t)$ for $t\ge0$.

<details><summary>Solution</summary>

1. **Carry the voltage.** Capacitor voltage is continuous. The negative resistor current means the actual current initially points up.

   $$v_C(0^+)=-2\,\mathrm V,\qquad i_R(0^+)=-2/4=-0.5\,\mathrm A$$
2. **Use KCL.** The two downward branch currents must add to the upward source current.

   $$i_C(0^+)=3-i_R(0^+)=3.5\,\mathrm A$$
3. **Find the final value and time constant.** In the final DC circuit the capacitor carries zero current. The resistor takes the full 3 A.

   $$v_C(\infty)=3(4)=12\,\mathrm V,\qquad \tau=4(0.5)=2\,\mathrm s$$
4. **Write and check.** The response rises from $-2$ to $12$ V. Its initial slope is $7$ V/s, and multiplying by $0.5$ F gives the starting current.

   $$v_C(t)=12-14e^{-t/2}$$

**Answer:** $i_C(0^+)=3.5\,\mathrm A$, $v_C(\infty)=12\,\mathrm V$, and $v_C(t)=12-14e^{-t/2}\,\mathrm V$.

</details>

### D2 · Two stored values in an RLC circuit

An **RLC** circuit has two stored values. Take those from the before circuit, then use the new circuit equation to turn the second stored value into the initial slope you need.

For a parallel RLC current-step circuit, Kirchhoff’s current law adds the three branch currents. With inductor current $i_L$ and branch voltage $v=Li_L'$, the capacitor current is $C v'=LCi_L''$. The resistor current is $v/R=(L/R)i_L'$. This gives $LCi_L''+(L/R)i_L'+i_L=I$.

**Example: Worked example · Find the two data for an RLC step**

A $2\,\mathrm A$ source is applied to a parallel RLC with $L=1\,\mathrm H$, $R=1\,\Omega$, $C=1\,\mathrm F$ and no initial energy. Set up the IVP and state its final value.

1. **Carry both values across.** Both the inductor current and capacitor voltage start at zero.

   $$i_L(0^+)=0,\quad v_C(0^+)=0$$
2. **Turn voltage into slope.** The inductor shares the capacitor voltage, and $v_C=Li_L'$.

   $$i_L'(0^+)=v_C(0^+)/L=0$$
3. **Find steady state.** With no changes in time, both derivative terms vanish.

   $$i_L(\infty)=2\,\mathrm A$$

**Answer:** $i_L''+i_L'+i_L=2$ with $i_L(0^+)=i_L'(0^+)=0$. The current approaches $2\,\mathrm A$.

#### Try it

**Problem: ★ Problem 33 · W5 · Parallel RLC step response · lecture Example 5.2** (introductory)

The initial energy stored in the circuit is zero. At $t=0$ a DC current source of $24\,\mathrm{mA}$ is switched on. $R=400\,\Omega$, $C=25\,\mathrm{nF}$, $L=25\,\mathrm{mH}$. Find $i_L(t)$, $t\ge0$.

```schematic
I1 0,0 -> 0,3 "$24\,\mathrm{mA}$"
S1 0,3 -> 3,3 "$t=0$" action=close
C1 3,3 -> 3,0 "$25\,\mathrm{nF}$" v="$v$" i="$i_C$"
wire 3,3 -> 6,3
L1 6,3 -> 6,0 "$25\,\mathrm{mH}$" i="$i_L$"
wire 6,3 -> 9,3
R1 9,3 -> 9,0 "$R$" i="$i_R$"
wire 9,0 -> 0,0
ground 0,0
```

<details><summary>Solution</summary>

1. **Type:** an $L$ and a $C$ → second order → D2. A source stays on → step response: $i_L=24+$ natural.
2. **Before:** zero energy, so nothing is stored.

   $$v(0)=0,\qquad i_L(0)=0$$
3. **Carry across** (slope): $L\frac{di_L}{dt}=v$, and $v(0)=0$.

   $$\dfrac{di_L}{dt}(0)=0$$
4. **After:** $\alpha$ and $\omega_0$.

   $$\begin{gathered}\alpha=\dfrac{1}{2RC}=\dfrac{1}{2(400)(25\times10^{-9})}=50\,000 \\ \omega_0=\dfrac{1}{\sqrt{LC}}=40\,000\end{gathered}$$
5. **Pick:** $\alpha>\omega_0$, overdamped (B5 Case 1). Roots:

   $$\begin{gathered}s=-50\,000\pm\sqrt{50\,000^2-40\,000^2}=-50\,000\pm30\,000 \\ s_1=-20\,000,\qquad s_2=-80\,000\end{gathered}$$
6. Write the whole answer (mA).

   $$i_L=24+A_1e^{-20\,000t}+A_2e^{-80\,000t}$$
7. **Plug in** $i_L(0)=0$.

   $$24+A_1+A_2=0$$
8. **Plug in** the slope: differentiate, then $t=0$.

   $$-20\,000A_1-80\,000A_2=0\quad\Rightarrow\quad A_1=-4A_2$$
9. Solve: $-4A_2+A_2=-24$.

   $$A_2=8,\qquad A_1=-32$$
10. **Check:** $t\to\infty$ gives $24\,\mathrm{mA}$ ✓ (all the source current through the wire-like $L$).

**Answer:** $i_L(t)=24-32e^{-20\,000t}+8e^{-80\,000t}\ \mathrm{mA}$, $t\ge0$.

</details>

## E · Laplace transforms (Foundations + Extra E–I)

> **Formula sheet & where to spend time:** Click **Formula sheet** in the toolbar to open the draggable Laplace table.
> - **Foundations (LA–LD):** Table both ways, $s$-shift & completing the square, partial fractions, IVPs.
> - **Extra (LE–LI):** Spend most time on **LE (Steps/delays)**, **LG (ODEs with switches & kicks)**, and **LI (Convolution)**; keep **LF (Impulses)** and **LH (Four rules & RLC)** quick using the sheet.

### Foundations · LA–LD

#### LA · Go both ways with the table

To transform, match each term in time to a row and keep its coefficient outside. To invert, split the numerator and adjust the constant on top to match a row.

| Time (for $t \ge 0$) | Transform $G(s)$ |
|---|---|
| $u(t),\; t,\; t^n$ | $\dfrac{1}{s},\; \dfrac{1}{s^2},\; \dfrac{n!}{s^{n+1}}$ |
| $e^{-\alpha t}u(t)$ | $\dfrac{1}{s+\alpha}$ |
| $\cos(\omega t)u(t)$ | $\dfrac{s}{s^2+\omega^2}$ |
| $\sin(\omega t)u(t)$ | $\dfrac{\omega}{s^2+\omega^2}$ |

**Example: Example L1 · Invert a mixed numerator**

Find $\mathcal{L}^{-1}\!\left\{\dfrac{3s+8}{s^2+16}\right\}$.

1. **Split the top.** The $s$ term gives cosine; the constant gives sine after matching $\omega = 4$ on top.

   $$\frac{3s+8}{s^2+16} = 3\frac{s}{s^2+4^2} + 2\frac{4}{s^2+4^2}$$
2. **Read the table.** Invert each piece.

   $$3\cos(4t) + 2\sin(4t)$$

**Answer:** $3\cos(4t) + 2\sin(4t)$ (for $t \ge 0$).

#### LB · Exponential shift in s & completing the square

$$
\mathcal{L}\{e^{at}f(t)\} = F(s-a), \qquad \mathcal{L}\{e^{-\alpha t}f(t)\} = F(s+\alpha)
$$

Multiplying by $e^{at}$ replaces **every** $s$ in $F(s)$ with $s-a$, including in the numerator. Going backward on an irreducible quadratic, complete the square first and rewrite the top in terms of $(s+\alpha)$.

**Example: Example L2 · Complete the square and match the shift**

Invert $\dfrac{2s+10}{s^2+4s+13}$.

1. **Complete the square.** Half of 4 is 2, and $13 - 2^2 = 9 = 3^2$.

   $$s^2+4s+13 = (s+2)^2 + 3^2$$
2. **Rewrite the top in $(s+2)$.** Pull $2(s+2)$ out of $2s+10$, leaving $+6 = 2\cdot 3$.

   $$\frac{2(s+2) + 2(3)}{(s+2)^2 + 3^2} = 2\frac{s+2}{(s+2)^2+3^2} + 2\frac{3}{(s+2)^2+3^2}$$
3. **Read the shift.** Replacing $s$ by $s+2$ multiplies by $e^{-2t}$.

   $$e^{-2t}\bigl(2\cos(3t) + 2\sin(3t)\bigr)$$

**Answer:** $e^{-2t}(2\cos(3t) + 2\sin(3t))$.

#### LC · Partial fractions

Always factor the denominator first. Use the cover-up shortcut for simple linear poles; clear denominators and match coefficients (or plug in test values) for repeated poles and irreducible quadratics.

| Factor in denominator | Terms to include |
|---|---|
| $s - a$ (simple linear) | $\dfrac{A}{s-a}$ |
| $(s - a)^2$ (repeated linear) | $\dfrac{A}{s-a} + \dfrac{B}{(s-a)^2}$ |
| Irreducible quadratic $s^2 + bs + c$ | $\dfrac{Bs + C}{s^2 + bs + c}$ |

**Example: Example L3 · Repeated pole partial fractions**

Split and invert $\dfrac{5}{s(s+1)^2}$.

1. **Write the template and clear denominators.** Keep both $(s+1)$ and $(s+1)^2$.

   $$5 = A(s+1)^2 + Bs(s+1) + Cs$$
2. **Solve for $A, B, C$.** Plug $s=0 \implies A=5$. Plug $s=-1 \implies C=-5$. Match $s^2$: $A+B=0 \implies B=-5$.

   $$\frac{5}{s} - \frac{5}{s+1} - \frac{5}{(s+1)^2}$$
3. **Invert term by term.** Recall $\mathcal{L}^{-1}\{1/(s+1)^2\} = te^{-t}$.

   $$5 - 5e^{-t} - 5te^{-t}$$

**Answer:** $5 - 5e^{-t} - 5te^{-t}$.

#### LD · Solve an ODE with initial values

$$
\mathcal{L}\{y'\} = sY - y(0^-), \qquad \mathcal{L}\{y''\} = s^2 Y - sy(0^-) - y'(0^-)
$$

Transform the whole ODE on line 1 and plug in $y(0^-), y'(0^-)$ immediately. Collect all $Y$ terms on the left, divide by the characteristic polynomial, then use partial fractions and the table to invert.

**Example: Example L4 · Second-order IVP from start to finish**

Solve $y'' + 3y' + 2y = 0$ with $y(0) = 1,\; y'(0) = 0$.

1. **Transform and plug in initial values.**

   $$(s^2 Y - s - 0) + 3(sY - 1) + 2Y = 0$$
2. **Solve for $Y(s)$.**

   $$Y(s) = \frac{s+3}{(s+1)(s+2)}$$
3. **Cover-up partial fractions.** At $s=-1$: $(-1+3)/1 = 2$. At $s=-2$: $(-2+3)/(-1) = -1$.

   $$Y(s) = \frac{2}{s+1} - \frac{1}{s+2} \implies y(t) = 2e^{-t} - e^{-2t}$$

**Answer:** $y(t) = 2e^{-t} - e^{-2t}$.

#### Practice · Laplace Foundations (LA–LD)

**Problem: Practice LA1 · Forward and backward table** (introductory)

(a) Transform $4t^2 - 3e^{-5t} + 2\cos(3t)$. (b) Invert $\dfrac{5s - 6}{s^2 + 9}$.

<details><summary>Solution</summary>

1. **(a) Transform term by term.** Use $2!/s^3$, $1/(s+5)$, and $s/(s^2+9)$.

   $$\frac{8}{s^3} - \frac{3}{s+5} + \frac{2s}{s^2+9}$$
2. **(b) Split the numerator.** Rewrite $-6$ as $-2\cdot 3$ to match $\omega = 3$.

   $$5\frac{s}{s^2+9} - 2\frac{3}{s^2+9} \implies 5\cos(3t) - 2\sin(3t)$$

**Answer:** (a) $8/s^3 - 3/(s+5) + 2s/(s^2+9)$; (b) $5\cos(3t) - 2\sin(3t)$.

</details>

**Problem: Practice LB1 · Complete the square & shift** (introductory)

(a) Transform $t^2 e^{3t}$. (b) Invert $\dfrac{s + 5}{s^2 + 6s + 13}$.

<details><summary>Solution</summary>

1. **(a) Shift $2!/s^3$ by $s \to s-3$.**

   $$\frac{2}{(s-3)^3}$$
2. **(b) Complete the square:** $(s+3)^2 + 2^2$. Rewrite $s+5 = (s+3) + 2$.

   $$\frac{s+3}{(s+3)^2+2^2} + \frac{2}{(s+3)^2+2^2} \implies e^{-3t}\bigl(\cos(2t) + \sin(2t)\bigr)$$

**Answer:** (a) $2/(s-3)^3$; (b) $e^{-3t}(\cos(2t)+\sin(2t))$.

</details>

**Problem: Practice LC1 · Linear factor + irreducible quadratic** (intermediate)

Invert $\dfrac{2s^2 + s + 4}{s(s^2 + 4)}$.

<details><summary>Solution</summary>

1. **Set up partial fractions and clear denominators.**

   $$2s^2 + s + 4 = A(s^2 + 4) + (Bs + C)s$$
2. **Match coefficients.** Plug $s=0 \implies 4A = 4 \implies A = 1$. Match $s^2$: $A+B = 2 \implies B = 1$. Match $s$: $C = 1$.

   $$\frac{1}{s} + \frac{s}{s^2+4} + \frac{1}{2}\frac{2}{s^2+4}$$
3. **Invert each term.**

   $$1 + \cos(2t) + \frac{1}{2}\sin(2t)$$

**Answer:** $1 + \cos(2t) + \frac{1}{2}\sin(2t)$.

</details>

**Problem: Practice LD1 · Forced second-order IVP** (intermediate)

Solve $y'' + 4y' + 4y = 4e^{-2t}$ with $y(0) = 1,\; y'(0) = 0$.

<details><summary>Solution</summary>

1. **Transform the ODE.**

   $$(s^2 Y - s) + 4(sY - 1) + 4Y = \frac{4}{s+2}$$
2. **Solve for $Y(s)$.** Note $s^2+4s+4 = (s+2)^2$.

   $$Y(s) = \frac{s+4}{(s+2)^2} + \frac{4}{(s+2)^3}$$
3. **Rewrite $s+4 = (s+2)+2$ and invert.** Recall $\mathcal{L}^{-1}\{2/(s+2)^3\} = t^2 e^{-2t}$.

   $$Y(s) = \frac{1}{s+2} + \frac{2}{(s+2)^2} + 2\frac{2}{(s+2)^3} \implies y(t) = (1 + 2t + 2t^2)e^{-2t}$$

**Answer:** $y(t) = (1 + 2t + 2t^2)e^{-2t}$.

</details>

### Extra · LE–LI

#### LE · Steps and delays (High priority)

$$
\mathcal{L}\{u(t-t_0)\} = \frac{e^{-st_0}}{s}, \qquad \mathcal{L}\{g(t-t_0)\,u(t-t_0)\} = e^{-st_0}G(s) \quad (t_0 > 0)
$$

The unit step $u(t-t_0)$ is 0 before $t_0$ and 1 after $t_0$. To turn a pulse **on** at $a$ and **off** at $b$, multiply by the window $u(t-a) - u(t-b)$.

**The golden delay rule (watch the shift):** To go **forward**, the function multiplying $u(t-t_0)$ **must be written in terms of $(t - t_0)$**, not plain $t$. If it says $t\,u(t-2)$, rewrite $t = (t-2) + 2$ first! Going **backward**, factor $e^{-st_0}$ out, invert the rest to get $g(t)$, then replace every $t$ by $(t-t_0)$ and multiply by $u(t-t_0)$.

**Straight-line graph shortcut:** Walk left to right. Every vertical **jump** of height $\Delta h$ at $t_0$ adds $\Delta h\,u(t-t_0)$; every **slope change** $\Delta m = m_{\text{new}} - m_{\text{old}}$ at $t_0$ adds $\Delta m\,(t-t_0)u(t-t_0)$.

**Example: Example L5 · Forward & backward with a delay**

(a) Transform $f(t) = t\,u(t-2)$. (b) Invert $G(s) = \dfrac{e^{-3s}}{(s+1)^2}$.

1. **(a) Rewrite $t$ in terms of $(t-2)$.**

   $$t\,u(t-2) = (t-2)u(t-2) + 2u(t-2)$$
2. **(a) Apply the delay rule to each piece.**

   $$\mathcal{L}\{f\} = e^{-2s}\left(\frac{1}{s^2} + \frac{2}{s}\right)$$
3. **(b) Ignore $e^{-3s}$ first.** $\mathcal{L}^{-1}\{1/(s+1)^2\} = te^{-t}$. Now shift $t \to t-3$ and attach $u(t-3)$.

   $$g(t) = (t-3)e^{-(t-3)}u(t-3)$$

**Answer:** (a) $e^{-2s}(1/s^2 + 2/s)$; (b) $(t-3)e^{-(t-3)}u(t-3)$.

#### LF · Impulses (Quick)

$$
\int_a^b f(t)\,\delta(t-t_0)\,dt = \begin{cases} f(t_0) & \text{if } a < t_0 < b \\ 0 & \text{otherwise} \end{cases}, \qquad \mathcal{L}\{\delta(t-t_0)\} = e^{-st_0}
$$

The unit impulse $\delta(t-t_0)$ is an infinitely sharp kick of area 1 at $t = t_0$. Inside an integral, it simply **picks out the value $f(t_0)$**—just check whether $t_0$ actually lies inside the integration interval!

**Example: Example L6 · Sifting property check**

Evaluate (a) $\int_0^5 (t^2 + 1)\delta(t-2)\,dt$ and (b) $\int_3^5 (t^2 + 1)\delta(t-2)\,dt$.

1. **(a)** $t_0 = 2$ is inside $(0, 5)$, so plug $t = 2$ into $t^2 + 1$.

   $$2^2 + 1 = 5$$
2. **(b)** $t_0 = 2$ is outside $(3, 5)$, so the impulse never fires in that interval.

   $$0$$

**Answer:** (a) $5$; (b) $0$.

#### LG · ODEs with switches and kicks (High priority)

Nothing new here—just combine **LD** (transform the ODE), **LE/LF** (transform the delayed step or impulse on the right side), and **delay-invert** at the end. Keep every $e^{-st_0}$ factored outside its partial-fraction piece so you don't accidentally mix delayed and undelayed terms.

**Example: Example L7 · Second-order ODE with a delayed kick**

Solve $y'' + 2y' + y = 3\delta(t-2)$ with $y(0^-) = 0,\; y'(0^-) = 0$.

1. **Transform both sides.** Zero initial values mean $(s^2+2s+1)Y = (s+1)^2 Y$.

   $$(s+1)^2 Y(s) = 3e^{-2s}$$
2. **Solve for $Y(s)$ keeping $e^{-2s}$ outside.**

   $$Y(s) = 3e^{-2s}\frac{1}{(s+1)^2}$$
3. **Invert $1/(s+1)^2 \to te^{-t}$, then delay by 2.**

   $$y(t) = 3(t-2)e^{-(t-2)}u(t-2)$$

**Answer:** $y(t) = 3(t-2)e^{-(t-2)}u(t-2)$.

#### LH · Four more rules and a circuit (Quick reference)

All four operational rules are printed right on your Formula sheet—just recognize which one fits:

| Rule | Formula (on sheet) | When to use it |
|---|---|---|
| **Derivative** | $\mathcal{L}\{g'(t)\} = sG(s) - g(0^-)$ | Find transform of a derivative without re-integrating |
| **Integral** | $\mathcal{L}\{\int_{0^-}^t g(\tau)\,d\tau\} = \dfrac{G(s)}{s}$ | Divide by $s$ in $s$-domain instead of integrating |
| **Multiply by $-t$** | $\mathcal{L}\{-t\,g(t)\} = \dfrac{d}{ds}G(s)$ | Extra factor of $t$ in time $\iff$ differentiate in $s$ |
| **Initial / Final value** | $g(0^+) = \lim_{s\to\infty}sG(s),\; g(\infty) = \lim_{s\to 0}sG(s)$ | Quick sanity check (Final Value needs all poles in LHP!) |

**Laplace on an RLC circuit:** Convert straight into the $s$-domain using impedance, then solve like a resistor circuit (voltage divider / KVL):

$$
Z_R = R, \qquad Z_L = sL, \qquad Z_C = \frac{1}{sC}
$$

For a series RLC circuit with zero initial energy driven by $V_{\text{in}}(s)$, the current is $I(s) = \dfrac{V_{\text{in}}(s)}{R + sL + 1/(sC)}$.

**Example: Example L8 · Multiply by t & Final Value check**

(a) Find $\mathcal{L}\{t\sin(3t)\}$. (b) Find $g(\infty)$ for $G(s) = \dfrac{4(s+2)}{s(s+1)(s+4)}$.

1. **(a) Use $-d/ds$ on $\mathcal{L}\{\sin(3t)\} = 3/(s^2+9)$.**

   $$\mathcal{L}\{t\sin(3t)\} = -\frac{d}{ds}\left(\frac{3}{s^2+9}\right) = \frac{6s}{(s^2+9)^2}$$
2. **(b) Check poles of $sG(s)$:** poles are at $s=-1, -4$ (strictly in LHP, so Final Value Theorem applies).

   $$g(\infty) = \lim_{s\to 0} sG(s) = \frac{4(2)}{(1)(4)} = 2$$

**Answer:** (a) $6s/(s^2+9)^2$; (b) $g(\infty) = 2$.

#### LI · Convolution (High priority)

$$
(f * g)(t) = \int_0^t f(\tau)\,g(t-\tau)\,d\tau, \qquad \mathcal{L}\{f * g\} = F(s)\,G(s)
$$

Multiplication in $s$ is **convolution** in time (never plain multiplication!). It shows up in three exam jobs:

1. **Invert a product $F(s)G(s)$:** invert each factor to $f(t), g(t)$, then compute $\int_0^t f(\tau)g(t-\tau)\,d\tau$ (put the simpler function in $t-\tau$).
2. **System output:** for a zero-initial-state system with transfer function $H(s)$ and impulse response $h(t) = \mathcal{L}^{-1}\{H(s)\}$, the output for any input $x(t)$ is $y(t) = (h * x)(t)$.
3. **Step-response trick (staircase inputs):** if $s_1(t) = \mathcal{L}^{-1}\{H(s)/s\}$ is the response to $u(t)$, then by linearity and delay, the response to $A\,u(t-a) + B\,u(t-b)$ is just $A\,s_1(t-a) + B\,s_1(t-b)$!

**Example: Example L9 · Invert a product by convolution**

Use convolution to find $\mathcal{L}^{-1}\!\left\{\dfrac{1}{s(s+2)}\right\}$.

1. **Identify the two factors.** $F(s) = 1/(s+2) \implies f(t) = e^{-2t}$ and $G(s) = 1/s \implies g(t) = 1$.

   $$(f*g)(t) = \int_0^t e^{-2\tau}\cdot 1\,d\tau$$
2. **Integrate from $0$ to $t$.**

   $$\left[-\frac{1}{2}e^{-2\tau}\right]_0^t = \frac{1}{2}\bigl(1 - e^{-2t}\bigr)$$

**Answer:** $\frac{1}{2}(1 - e^{-2t})u(t)$.

#### Practice · Laplace Extra (LE–LI)

**Problem: Practice LE1 · Piecewise window & delay invert** (introductory)

(a) Write $f(t) = 3$ for $1 \le t < 4$ (and $0$ elsewhere) using unit steps and transform it. (b) Invert $\dfrac{2s\,e^{-s}}{s^2 + 9}$.

<details><summary>Solution</summary>

1. **(a) Turn on at 1, off at 4.**

   $$f(t) = 3\bigl(u(t-1) - u(t-4)\bigr) \implies F(s) = \frac{3(e^{-s} - e^{-4s})}{s}$$
2. **(b) Invert $2s/(s^2+9) \to 2\cos(3t)$, then delay by 1.**

   $$2\cos\bigl(3(t-1)\bigr)\,u(t-1)$$

**Answer:** (a) $3(e^{-s}-e^{-4s})/s$; (b) $2\cos(3(t-1))u(t-1)$.

</details>

**Problem: Practice LG1 · ODE with a delayed step input** (intermediate)

Solve $y' + 3y = 6u(t-2)$ with $y(0^-) = 1$.

<details><summary>Solution</summary>

1. **Transform both sides.**

   $$(sY - 1) + 3Y = \frac{6e^{-2s}}{s} \implies Y(s) = \frac{1}{s+3} + e^{-2s}\frac{6}{s(s+3)}$$
2. **Partial fractions on $6/(s(s+3))$:** cover-up gives $2/s - 2/(s+3)$.

   $$Y(s) = \frac{1}{s+3} + e^{-2s}\left(\frac{2}{s} - \frac{2}{s+3}\right)$$
3. **Invert each piece (delay the second part by 2).**

   $$y(t) = e^{-3t} + 2\bigl(1 - e^{-3(t-2)}\bigr)u(t-2)$$

**Answer:** $y(t) = e^{-3t} + 2(1 - e^{-3(t-2)})u(t-2)$.

</details>

**Problem: Practice LH1 · Series RC circuit in Laplace** (intermediate)

A series RC circuit ($R = 2\,\Omega,\; C = 0.5\,\text{F}$, zero initial voltage) is driven by $v_{\text{in}}(t) = 4u(t)$. Find the capacitor voltage $v_C(t)$.

<details><summary>Solution</summary>

1. **Voltage divider in $s$-domain.** $Z_C = 1/(sC) = 2/s$.

   $$V_C(s) = \frac{2/s}{2 + 2/s}\cdot\frac{4}{s} = \frac{1}{s+1}\cdot\frac{4}{s}$$
2. **Partial fractions and invert.**

   $$V_C(s) = \frac{4}{s} - \frac{4}{s+1} \implies v_C(t) = 4(1 - e^{-t})u(t)$$

**Answer:** $v_C(t) = 4(1 - e^{-t})u(t)$.

</details>

**Problem: Practice LI1 · Convolution of two exponentials & step-response trick** (intermediate)

(a) Compute $(e^{-t} * e^{-3t})(t)$ for $t \ge 0$. (b) A system has step response $s_1(t) = (1 - e^{-2t})u(t)$. Write the output for a pulse input $x(t) = 5u(t) - 5u(t-1)$.

<details><summary>Solution</summary>

1. **(a) Plug into the convolution integral.** Pull $e^{-3t}$ outside since it does not depend on $\tau$.

   $$\int_0^t e^{-\tau} e^{-3(t-\tau)}\,d\tau = e^{-3t}\int_0^t e^{2\tau}\,d\tau = e^{-3t}\left[\frac{e^{2\tau}}{2}\right]_0^t = \frac{1}{2}(e^{-t} - e^{-3t})$$
2. **(b) Use linearity and delay directly on $s_1(t)$.** No integral needed!

   $$y(t) = 5(1 - e^{-2t})u(t) - 5\bigl(1 - e^{-2(t-1)}\bigr)u(t-1)$$

**Answer:** (a) $\frac{1}{2}(e^{-t}-e^{-3t})u(t)$; (b) $5(1-e^{-2t})u(t) - 5(1-e^{-2(t-1)})u(t-1)$.

</details>

### E4 · Find signal energy and average power

**Energy** adds up the squared height: $E=\int_{-\infty}^{\infty}|x(t)|^2\,dt$. For a flat piece, multiply its squared height by its duration. For a ramp, square the formula and integrate over its time interval.

**Average power** divides the energy inside a window by that window's length, then lets the window grow without bound:

$$P=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\,dt.$$

A finite-energy pulse has zero average power because the numerator stays bounded as the window grows.

**Example: Square the height before adding the areas**

A signal is $-2$ on $0\le t<3$, then $1$ on $3\le t<5$, and zero elsewhere. Find energy and average power.

1. **Square.** The negative part contributes positive energy. The squared heights are $4$ and $1$.
2. **Add areas.** The two pieces last three and two seconds.

   $$E=4(3)+1(2)=14$$
3. **Average.** For $T\ge5$ the entire signal lies inside the window.

   $$P=\lim_{T\to\infty}\frac{14}{2T}=0$$

**Answer:** $E=14$, $P=0$.

#### Try it

**Problem: ★ Pre-tutorial 8 · Energy, average power and the staircase convolution** (intermediate)

Let $v(t)=u(t)+u(t-2)-2u(t-5)$ and $h(t)=t[u(t)-u(t-2)]$.

**(a)** Find energy and average power of each signal. **(b)** Compute $v*h$. The tutorial hint is to differentiate $v$.

<details><summary>Solution</summary>

1. **Energy of v.** The staircase is $1$ for two seconds, then $2$ for three seconds.

   $$E_v=1^2(2)+2^2(3)=14$$
2. **Energy of h.** Only $0\le t<2$ contributes. Both energies are finite, so both average powers are zero.

   $$E_h=\int_0^2 t^2\,dt=\frac83$$
3. **Integrate h once.** This gives the response to a unit step. It stays constant after the ramp ends.

   $$G(t)=\begin{cases}0&t<0\\t^2/2&0\le t<2\\2&t\ge2\end{cases}$$
4. **Apply the staircase jumps.** The jumps of $v$ are $+1,+1,-2$ at $0,2,5$. In the tutorial hint, these are the three impulse weights of $v'$.

   $$(v*h)(t)=G(t)+G(t-2)-2G(t-5)$$
5. **Read the breakpoints.** Each delayed copy changes at its start and again two seconds later. Sort the times to read the pieces.

   $$0,\ 2,\ 4,\ 5,\ 7$$
6. **Write the pieces.** Outside $0\le t<7$ the output is zero. At each breakpoint, the neighboring expressions meet.

   $$(v*h)(t)=\begin{cases}t^2/2&0\le t<2\\2+(t-2)^2/2&2\le t<4\\4&4\le t<5\\4-(t-5)^2&5\le t<7\\0&\text{elsewhere}\end{cases}$$

**Answer:** $E_v=14,\ E_h=8/3,\ P_v=P_h=0$. The convolution is $G(t)+G(t-2)-2G(t-5)$.

</details>

**Problem: Original tutorial · Find the energy and output of a two-level pulse** (intermediate)

Let $x(t)=2u(t)-u(t-1)-u(t-4)$ and $h(t)=u(t)-u(t-2)$.

**(a)** Find the energy and average power of both signals.

**(b)** Find $y=x*h$. Give either a shifted-step-response formula and the breakpoints, or a piecewise formula. Explain why the output is zero for $t\ge6$.

<details><summary>Solution</summary>

1. **Read the heights.** $x$ is $2$ for one second, then $1$ for three seconds. The rectangular $h$ is $1$ for two seconds.

   $$E_x=2^2(1)+1^2(3)=7,\qquad E_h=1^2(2)=2$$
2. **Find average power.** Both energies are finite, so dividing the window energy by a window length that grows without bound gives zero.

   $$P_x=P_h=0$$
3. **Integrate h.** The step response starts at zero, rises with slope one up to time two, then stays at two. Write it with the ramp $r(t)=tu(t)$.

   $$g(t)=r(t)-r(t-2)$$
4. **Apply the three jumps of x.** Replace each step in the input with the corresponding delayed $g$ and keep its coefficient.

   $$y(t)=2g(t)-g(t-1)-g(t-4)$$
5. **Check the timing.** Each copy has a start and a saturation time, giving $0,1,2,3,4,6$. After six all three copies have value two and their weighted sum is $4-2-2=0$.

**Answer:** $E_x=7$, $E_h=2$, and both average powers are zero. $y=2g(t)-g(t-1)-g(t-4)$ changes pieces at $0,1,2,3,4,6$.

</details>

## F · Linear systems (Foundations + Extra E–F)

### Foundations · SA–SD

#### SA · Turn a scalar ODE into a state system

$$
\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t), \qquad \mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} y \\ y' \end{bmatrix}
$$

Divide the ODE by its leading coefficient first so $y''$ sits alone. Then $x_1' = x_2$ is always row 1, and solving for $y''$ gives row 2.

**Example: Example S1 · Build the matrix and input vector**

Rewrite $2y'' + 6y' + 4y = 8e^{-t}$ as $\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t)$.

1. **Normalize by dividing by 2.**

   $$y'' = -2y - 3y' + 4e^{-t}$$
2. **Set $x_1 = y,\; x_2 = y'$ and read off $A$ and $\mathbf{g}(t)$.**

   $$\begin{bmatrix} x_1' \\ x_2' \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ 4e^{-t} \end{bmatrix}$$

**Answer:** $A = \begin{bmatrix}0 & 1 \\ -2 & -3\end{bmatrix}$, $\mathbf{g}(t) = \begin{bmatrix}0 \\ 4e^{-t}\end{bmatrix}$.

#### SB · Eigenvalues and eigenvectors

$$
\det(A - \lambda I) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A = 0, \qquad (A - \lambda I)\mathbf{v} = \mathbf{0}
$$

For any $2\times 2$ matrix, the trace is the sum of the diagonal entries and $\det A = ad - bc$. Once you plug a root $\lambda$ into $A - \lambda I$, the two rows must be multiples of each other—read $\mathbf{v}$ off either nonzero row by swapping the two entries and flipping one sign.

**Example: Example S2 · Eigenpairs without guessing**

Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$.

1. **Characteristic equation.** $\operatorname{tr}A = 3$ and $\det A = 2 - 6 = -4$.

   $$\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1) = 0 \implies \lambda_1 = 4,\; \lambda_2 = -1$$
2. **For $\lambda_1 = 4$:** $A - 4I = \begin{bmatrix}-3 & 2 \ 3 & -2\end{bmatrix}$. Row 1 says $-3v_1 + 2v_2 = 0$.

   $$\mathbf{v}_1 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$$
3. **For $\lambda_2 = -1$:** $A + I = \begin{bmatrix}2 & 2 \ 3 & 3\end{bmatrix}$. Row 1 says $v_1 + v_2 = 0$.

   $$\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$

**Answer:** $\lambda_1 = 4,\; \mathbf{v}_1 = \binom{2}{3}$ and $\lambda_2 = -1,\; \mathbf{v}_2 = \binom{1}{-1}$.

#### SC · Solve a homogeneous IVP (two distinct real roots)

$$
\mathbf{x}(t) = c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2
$$

Plug in $t = 0$ to get $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{x}(0)$, and solve that $2\times 2$ linear system for $c_1, c_2$.

**Example: Example S3 · Fit the initial state**

Using Example S2 ($\lambda_1=4, \mathbf{v}_1=\binom{2}{3}$ and $\lambda_2=-1, \mathbf{v}_2=\binom{1}{-1}$), solve with $\mathbf{x}(0) = \binom{5}{0}$.

1. **Plug in $t = 0$.**

   $$2c_1 + c_2 = 5, \qquad 3c_1 - c_2 = 0$$
2. **Add the two equations:** $5c_1 = 5 \implies c_1 = 1$, then $c_2 = 3$.

   $$\mathbf{x}(t) = e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix} + 3e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$$

**Answer:** $\mathbf{x}(t) = e^{4t}\binom{2}{3} + 3e^{-t}\binom{1}{-1}$.

#### SD · Classify and sketch the phase portrait

| Eigenvalues | Portrait name | Stability & motion |
|---|---|---|
| Both real, $\lambda_1 < \lambda_2 < 0$ | **Stable node** (sink) | All arrows point **in**; curves enter tangent to the **slower** eigenvector (smaller $|\lambda|$) |
| Both real, $0 < \lambda_1 < \lambda_2$ | **Unstable node** (source) | All arrows point **out**; curves leave tangent to the **slower** eigenvector |
| Real, opposite signs $\lambda_1 < 0 < \lambda_2$ | **Saddle** (unstable) | Arrows point **in** along negative $\lambda$ line, **out** along positive $\lambda$ line |
| Complex $\alpha \pm j\beta$, $\alpha < 0$ | **Stable spiral** | Spirals **in**; test one point like $(1,0)$ to see CW vs CCW |
| Complex $\alpha \pm j\beta$, $\alpha > 0$ | **Unstable spiral** | Spirals **out**; test $(1,0)$ for CW vs CCW |
| Pure imaginary $\pm j\beta$ | **Center** (neutrally stable) | Closed ellipses; test $(1,0)$ for CW vs CCW |

**Rotation direction trick (never guess CW vs CCW):** plug $(1, 0)$ into $\mathbf{x}' = A\mathbf{x}$. That just gives the **first column of $A$**! If its bottom entry $a_{21} > 0$, the vector at $(1,0)$ points **up** → **counterclockwise (CCW)**. If $a_{21} < 0$, it points **down** → **clockwise (CW)**.

#### Practice · Linear Systems Foundations (SA–SD)

**Problem: Practice SA1 · Write the state system & read an ODE back** (introductory)

(a) Convert $y'' + 5y' + 6y = 0$ to $\mathbf{x}' = A\mathbf{x}$. (b) Find the eigenvalues, eigenvectors, and classify the phase portrait.

<details><summary>Solution</summary>

1. **(a) State matrix** with $x_1 = y,\; x_2 = y'$.

   $$A = \begin{bmatrix} 0 & 1 \\ -6 & -5 \end{bmatrix}$$
2. **(b) Eigenpairs.** $\lambda^2 + 5\lambda + 6 = (\lambda+2)(\lambda+3) = 0$.

   $$\lambda_1 = -2,\; \mathbf{v}_1 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}; \qquad \lambda_2 = -3,\; \mathbf{v}_2 = \begin{bmatrix} 1 \\ -3 \end{bmatrix}$$
3. **Classify:** both roots are negative real → **stable node** (sink). Trajectories approach the origin tangent to the slower line $\mathbf{v}_1 = \binom{1}{-2}$.

**Answer:** Stable node; $\lambda = -2, -3$ with $\mathbf{v}_1 = \binom{1}{-2}$, $\mathbf{v}_2 = \binom{1}{-3}$.

</details>

**Problem: Practice SD1 · Saddle arrows and IVP** (intermediate)

For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, find the eigenpairs, solve with $\mathbf{x}(0) = \binom{4}{2}$, and classify the portrait.

<details><summary>Solution</summary>

1. **Eigenvalues.** $\operatorname{tr}A = 4,\; \det A = 3 \implies \lambda^2 - 4\lambda + 3 = 0 \implies \lambda_1 = 3,\; \lambda_2 = 1$.

   $$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
2. **Fit $\mathbf{x}(0) = \binom{4}{2}$.** $c_1 + c_2 = 4$ and $c_1 - c_2 = 2 \implies c_1 = 3,\; c_2 = 1$.

   $$\mathbf{x}(t) = 3e^{3t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
3. **Classify:** both roots are positive real → **unstable node** (source); all arrows point out, leaving tangent to the slower eigenvector $\mathbf{v}_2 = \binom{1}{-1}$.

**Answer:** Unstable node; $\mathbf{x}(t) = 3e^{3t}\binom{1}{1} + e^t\binom{1}{-1}$.

</details>

### Extra · SE–SF

#### SE · Complex, repeated, and zero eigenvalues

**Complex roots ($\lambda = \alpha + j\beta$):** You only need **one** root and its eigenvector $\mathbf{v} = \mathbf{a} + j\mathbf{b}$. Expand $e^{(\alpha+j\beta)t}(\mathbf{a}+j\mathbf{b})$ and take its **real part** and **imaginary part** as your two real solutions:

$$
\mathbf{x}^{(1)}(t) = e^{\alpha t}\bigl(\mathbf{a}\cos(\beta t) - \mathbf{b}\sin(\beta t)\bigr), \qquad \mathbf{x}^{(2)}(t) = e^{\alpha t}\bigl(\mathbf{a}\sin(\beta t) + \mathbf{b}\cos(\beta t)\bigr)
$$

**Example: Example S4 · Real solution from a complex pair**

Find the real general solution and spiral direction for $\mathbf{x}' = \begin{bmatrix} -1 & -2 \\ 2 & -1 \end{bmatrix}\mathbf{x}$.

1. **Eigenvalues.** $\operatorname{tr}A = -2,\; \det A = 1 + 4 = 5$.

   $$\lambda^2 + 2\lambda + 5 = 0 \implies \lambda = -1 \pm 2j$$
2. **One eigenvector for $\lambda = -1 + 2j$:** $A - \lambda I = \begin{bmatrix}-2j & -2 \ 2 & -2j\end{bmatrix} \implies -2jv_1 - 2v_2 = 0 \implies v_2 = -jv_1$.

   $$\mathbf{v} = \begin{bmatrix} 1 \\ -j \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} + j\begin{bmatrix} 0 \\ -1 \end{bmatrix}$$
3. **Split real and imaginary parts** of $e^{-t}(\cos 2t + j\sin 2t)(\mathbf{a} + j\mathbf{b})$.

   $$\mathbf{x}(t) = c_1 e^{-t}\begin{bmatrix} \cos 2t \\ \sin 2t \end{bmatrix} + c_2 e^{-t}\begin{bmatrix} \sin 2t \\ -\cos 2t \end{bmatrix}$$
4. **Spiral direction:** $\alpha = -1 < 0$ (stable spiral). First column of $A$ has $a_{21} = +2 > 0$, so it spirals **counterclockwise (CCW)**.

**Answer:** Stable CCW spiral; $\mathbf{x}(t) = c_1 e^{-t}\binom{\cos 2t}{\sin 2t} + c_2 e^{-t}\binom{\sin 2t}{-\cos 2t}$.

**Repeated root ($\lambda_1 = \lambda_2 = \lambda$):** If $A - \lambda I = 0$, you get two normal eigenvectors. Otherwise you only get **one** eigenvector $\mathbf{v}$, so solve $(A - \lambda I)\mathbf{p} = \mathbf{v}$ for a **generalized eigenvector** $\mathbf{p}$:

$$
(A - \lambda I)\mathbf{p} = \mathbf{v}, \qquad \mathbf{x}(t) = c_1 e^{\lambda t}\mathbf{v} + c_2 e^{\lambda t}(t\mathbf{v} + \mathbf{p})
$$

**Example: Example S5 · Repeated root with one eigenvector**

Solve $\mathbf{x}' = \begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix}\mathbf{x}$.

1. **Eigenvalues.** $\operatorname{tr}A = -4,\; \det A = 4 \implies (\lambda+2)^2 = 0 \implies \lambda = -2$ (repeated).

   $$A + 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix} \implies \mathbf{v} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$
2. **Find $\mathbf{p}$ from $(A + 2I)\mathbf{p} = \mathbf{v}$.** Equation: $-p_1 + p_2 = 1$. Pick the simplest solution $p_1 = 0,\; p_2 = 1$.

   $$\mathbf{p} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$$
3. **Write the general solution.**

   $$\mathbf{x}(t) = c_1 e^{-2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2 e^{-2t}\left(t\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \end{bmatrix}\right)$$

**Answer:** $\mathbf{x}(t) = c_1 e^{-2t}\binom{1}{1} + c_2 e^{-2t}\bigl(t\binom{1}{1} + \binom{0}{1}\bigr)$.

**Zero eigenvalue & coupled derivatives:**

- **Zero eigenvalue ($\lambda = 0$):** nothing breaks! $e^{0\cdot t}\mathbf{v} = \mathbf{v}$ is just a constant mode along $\mathbf{v}$.
- **Coupled derivatives** (like $2x' + y' = \dots$ and $x' + y' = \dots$): solve the $2\times 2$ linear system for $x'$ and $y'$ **first** (multiply by $M^{-1}$) before computing any eigenvalues!

#### SF · Variation of parameters (for forced systems)

$$
\mathbf{x}(t) = \Phi(t)\mathbf{c} + \Phi(t)\int \Phi(t)^{-1}\mathbf{g}(t)\,dt
$$

Build the **fundamental matrix** $\Phi(t) = \bigl[\mathbf{x}^{(1)}(t)\;\; \mathbf{x}^{(2)}(t)\bigr]$ by putting your two homogeneous solutions side by side as columns. Keep the $2\times 2$ inverse formula right in front of you:

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

**Example: Example S6 · Variation of parameters step by step**

Find a particular solution $\mathbf{x}_p(t)$ for $\mathbf{x}' = \begin{bmatrix} 1 & 0 \\ 0 & -2 \end{bmatrix}\mathbf{x} + \begin{bmatrix} e^{t} \\ 6 \end{bmatrix}$.

1. **Build $\Phi(t)$ and $\Phi(t)^{-1}$.** Columns are $e^t\binom{1}{0}$ and $e^{-2t}\binom{0}{1}$.

   $$\Phi(t) = \begin{bmatrix} e^t & 0 \\ 0 & e^{-2t} \end{bmatrix}, \qquad \Phi(t)^{-1} = \begin{bmatrix} e^{-t} & 0 \\ 0 & e^{2t} \end{bmatrix}$$
2. **Multiply $\Phi(t)^{-1}\mathbf{g}(t)$ and integrate.**

   $$\int \begin{bmatrix} e^{-t}\cdot e^t \\ e^{2t}\cdot 6 \end{bmatrix}\,dt = \int \begin{bmatrix} 1 \\ 6e^{2t} \end{bmatrix}\,dt = \begin{bmatrix} t \\ 3e^{2t} \end{bmatrix}$$
3. **Multiply on the left by $\Phi(t)$.**

   $$\mathbf{x}_p(t) = \begin{bmatrix} e^t & 0 \\ 0 & e^{-2t} \end{bmatrix}\begin{bmatrix} t \\ 3e^{2t} \end{bmatrix} = \begin{bmatrix} te^t \\ 3 \end{bmatrix}$$

**Answer:** $\mathbf{x}_p(t) = \binom{te^t}{3}$.

#### Practice · Linear Systems Extra (SE–SF)

**Problem: Practice SE1 · Zero eigenvalue & coupled derivatives** (intermediate)

Solve $x' + y' = 2x + 2y$ and $y' = x + y$.

<details><summary>Solution</summary>

1. **Uncouple the derivatives first.** Subtract row 2 from row 1: $x' = x + y$, and $y' = x + y$.

   $$A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$$
2. **Eigenvalues.** $\operatorname{tr}A = 2,\; \det A = 0 \implies \lambda_1 = 2,\; \lambda_2 = 0$.

   $$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
3. **Write the general solution** ($e^{0t} = 1$).

   $$\mathbf{x}(t) = c_1 e^{2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2\begin{bmatrix} 1 \\ -1 \end{bmatrix}$$

**Answer:** $\mathbf{x}(t) = c_1 e^{2t}\binom{1}{1} + c_2\binom{1}{-1}$.

</details>

**Problem: Practice SE2 · Complex root IVP** (intermediate)

Solve $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}\mathbf{x}$ with $\mathbf{x}(0) = \binom{2}{0}$, and classify the portrait.

<details><summary>Solution</summary>

1. **Eigenvalues.** $\lambda^2 + 4 = 0 \implies \lambda = \pm 2j$ (pure imaginary → **center**).

   $$\lambda = 2j:\; \begin{bmatrix}-2j & 1 \\ -4 & -2j\end{bmatrix}\mathbf{v} = \mathbf{0} \implies \mathbf{v} = \begin{bmatrix} 1 \\ 2j \end{bmatrix}$$
2. **Split real and imaginary parts** of $(\cos 2t + j\sin 2t)\bigl(\binom{1}{0} + j\binom{0}{2}\bigr)$.

   $$\mathbf{x}(t) = c_1\begin{bmatrix} \cos 2t \\ -2\sin 2t \end{bmatrix} + c_2\begin{bmatrix} \sin 2t \\ 2\cos 2t \end{bmatrix}$$
3. **Fit $\mathbf{x}(0) = \binom{2}{0}$.** $c_1 = 2,\; 2c_2 = 0 \implies c_2 = 0$. Since $a_{21} = -4 < 0$, rotation is **clockwise (CW)**.

   $$\mathbf{x}(t) = \begin{bmatrix} 2\cos 2t \\ -4\sin 2t \end{bmatrix}$$

**Answer:** CW center; $\mathbf{x}(t) = \binom{2\cos 2t}{-4\sin 2t}$.

</details>

**Problem: Practice SF1 · Variation of parameters on a non-diagonal system** (advanced)

Find $\mathbf{x}_p(t)$ for $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}\mathbf{x} + \begin{bmatrix} 0 \\ 2e^{-t} \end{bmatrix}$.

<details><summary>Solution</summary>

1. **Homogeneous solutions.** $\lambda^2+3\lambda+2=0 \implies \lambda=-1,-2$ with $\mathbf{v}_1 = \binom{1}{-1},\; \mathbf{v}_2 = \binom{1}{-2}$.

   $$\Phi(t) = \begin{bmatrix} e^{-t} & e^{-2t} \\ -e^{-t} & -2e^{-2t} \end{bmatrix}, \qquad \det\Phi(t) = -e^{-3t}$$
2. **Invert $\Phi(t)$ and multiply by $\mathbf{g}(t) = \binom{0}{2e^{-t}}$.**

   $$\Phi(t)^{-1}\mathbf{g}(t) = -e^{3t}\begin{bmatrix} -2e^{-2t} & -e^{-2t} \\ e^{-t} & e^{-t} \end{bmatrix}\begin{bmatrix} 0 \\ 2e^{-t} \end{bmatrix} = \begin{bmatrix} 2 \\ -2e^t \end{bmatrix}$$
3. **Integrate and multiply by $\Phi(t)$.**

   $$\int \begin{bmatrix} 2 \\ -2e^t \end{bmatrix}\,dt = \begin{bmatrix} 2t \\ -2e^t \end{bmatrix} \implies \mathbf{x}_p(t) = \begin{bmatrix} (2t - 2)e^{-t} \\ (-2t + 4)e^{-t} \end{bmatrix}$$

**Answer:** $\mathbf{x}_p(t) = \binom{(2t-2)e^{-t}}{(-2t+4)e^{-t}}$ (or $\binom{2te^{-t}}{(-2t+2)e^{-t}}$ after absorbing a homogeneous term).

</details>

## G · Euler and second-order Runge–Kutta

### NA · Step size and the three update formulas

$$
h = \frac{t_{\text{end}} - t_0}{N}, \qquad k_1 = h\,f(t_n, y_n)
$$

To approximate $y' = f(t, y)$ over $N$ equal steps from $t_0$ to $t_{\text{end}}$, keep the **sign** of $h$ if you are stepping backward ($t_{\text{end}} < t_0$). The Week 12 lecture puts the full step size $h$ inside each $k$, so each $k$ is a proposed **change in $y$**.

| Method | Second slope $k_2$ | Update $y_{n+1}$ |
|---|---|---|
| **Forward Euler** | None (use $k_1$ once) | $y_n + k_1$ |
| **Modified Euler** (average slope / Heun) | $k_2 = h\,f(t_n + h,\; y_n + k_1)$ | $y_n + \dfrac{k_1 + k_2}{2}$ |
| **Midpoint** (RK2) | $k_2 = h\,f\!\left(t_n + \dfrac{h}{2},\; y_n + \dfrac{k_1}{2}\right)$ | $y_n + k_2$ |

**Intuition:** Forward Euler marches straight along the starting slope. Modified Euler takes a trial Euler step to the end, averages the start and end slopes, and steps again. Midpoint walks halfway, grabs the slope at the midpoint, and uses it across the whole step.

**Example: Example N1 · Compare all three methods in one step**

For $y' = t + y^2$ with $y(0) = 1$, estimate $y(0.2)$ using $h = 0.2$ with Euler, Modified Euler, and Midpoint.

1. **Compute $k_1$ once.** All three methods start with the same $k_1$.

   $$k_1 = 0.2(0 + 1^2) = 0.2$$
2. **Forward Euler.**

   $$y_1 = 1 + 0.2 = 1.2$$
3. **Modified Euler.** Evaluate at the Euler endpoint $(0.2, 1.2)$: $k_2 = 0.2(0.2 + 1.2^2) = 0.328$.

   $$y_1 = 1 + \frac{0.2 + 0.328}{2} = 1.264$$
4. **Midpoint.** Evaluate at the half-step $(0.1, 1.1)$: $k_2 = 0.2(0.1 + 1.1^2) = 0.262$.

   $$y_1 = 1 + 0.262 = 1.262$$

**Answer:** Euler: $1.2$; Modified Euler: $1.264$; Midpoint: $1.262$.

### NB · Why both are second-order & error scaling

> **General RK2 form (Week 12 lecture):** $k_2 = h\,f(t_n + \alpha h,\; y_n + \beta k_1)$ with $y_{n+1} = y_n + a k_1 + b k_2$.
> Matching the Taylor series through $h^2$ requires $a + b = 1$ and $\alpha b = \beta b = \frac{1}{2}$.
> - **Modified Euler:** $a = b = \frac{1}{2},\; \alpha = \beta = 1$.
> - **Midpoint:** $a = 0,\; b = 1,\; \alpha = \beta = \frac{1}{2}$.

| Method | Local error (1 step) | Global error (fixed $t_{\text{end}}$) | Effect of halving $|h|$ |
|---|---|---|---|
| Forward Euler | $O(|h|^2)$ | $O(|h|)$ | Global error drops by **2×** |
| Modified Euler & Midpoint | $O(|h|^3)$ | $O(|h|^2)$ | Global error drops by **4×** |

### NC · Stepping a 2nd-order ODE as a system

To run Euler on a second-order ODE like $y'' + 7y' + 12y = 6$, rewrite it as a first-order system with $v = y'$ first. **Crucial trap:** always compute **both** new values $(y_{n+1}, v_{n+1})$ from the **old** row $(y_n, v_n)$—never plug the newly updated $y_{n+1}$ into the $v_{n+1}$ formula!

**Example: Example N2 · Week 12 lecture: two Euler steps on a forced 2nd-order ODE**

Take two Euler steps with $h = 0.1$ for $y'' + 7y' + 12y = 6$, starting at $y(0) = 0,\; y'(0) = 0$.

1. **Write the two update equations** with $v = y'$ and $v' = 6 - 7v - 12y$.

   $$y_{n+1} = y_n + 0.1v_n, \qquad v_{n+1} = v_n + 0.1(6 - 7v_n - 12y_n)$$
2. **Step 1** from $(y_0, v_0) = (0, 0)$.

   $$y_1 = 0 + 0 = 0, \qquad v_1 = 0 + 0.1(6) = 0.6$$
3. **Step 2** from $(y_1, v_1) = (0, 0.6)$.

   $$y_2 = 0 + 0.1(0.6) = 0.06, \qquad v_2 = 0.6 + 0.1(6 - 4.2 - 0) = 0.78$$

**Answer:** $y(0.2) \approx 0.06$ and $y'(0.2) \approx 0.78$.

### Practice · Euler & RK2

**Problem: Practice N1 · Two steps of Euler & Modified Euler (including negative h)** (introductory)

For $y' = y - t$ with $y(2) = 3$, estimate $y(1.6)$ in two steps ($h = -0.2$) using (a) Forward Euler and (b) one step of Modified Euler to $t = 1.8$.

<details><summary>Solution</summary>

1. **(a) Step 1** ($t_0 = 2, y_0 = 3, h = -0.2$): $k_1 = -0.2(3 - 2) = -0.2$.

   $$y_1 = 3 - 0.2 = 2.8 \quad (\text{at } t_1 = 1.8)$$
2. **(a) Step 2** ($t_1 = 1.8, y_1 = 2.8$): $k_1 = -0.2(2.8 - 1.8) = -0.2$.

   $$y_2 = 2.8 - 0.2 = 2.6 \quad (\text{at } t_2 = 1.6)$$
3. **(b) Modified Euler to $t = 1.8$:** $k_1 = -0.2$, endpoint $(1.8, 2.8) \implies k_2 = -0.2(2.8 - 1.8) = -0.2$.

   $$y_1 = 3 + \frac{-0.2 + (-0.2)}{2} = 2.8$$

**Answer:** (a) $y(1.6) \approx 2.6$; (b) $y(1.8) \approx 2.8$.

</details>

**Problem: Practice N2 · Step a 2×2 system twice with Euler** (introductory)

Use Forward Euler with $h = 0.1$ for $x' = y,\; y' = -x$ starting from $(x_0, y_0) = (1, 0)$. Estimate $(x(0.2), y(0.2))$.

<details><summary>Solution</summary>

1. **Step 1** from $(1, 0)$: slope is $(0, -1)$.

   $$(x_1, y_1) = (1, 0) + 0.1(0, -1) = (1, -0.1)$$
2. **Step 2** from $(1, -0.1)$: slope is $(-0.1, -1)$.

   $$(x_2, y_2) = (1, -0.1) + 0.1(-0.1, -1) = (0.99, -0.2)$$

**Answer:** $(x(0.2), y(0.2)) \approx (0.99, -0.2)$.

</details>

**Problem: Practice N3 · Error scaling when halving h** (introductory)

At step size $h$, the global errors at $t = 1$ are $0.04$ for Forward Euler and $0.0016$ for Midpoint. Estimate both errors when the step size is cut to $h/2$.

<details><summary>Solution</summary>

1. **Euler is $O(|h|)$:** halving $h$ divides global error by $2$.

   $$0.04 / 2 = 0.02$$
2. **Midpoint is $O(|h|^2)$:** halving $h$ divides global error by $2^2 = 4$.

   $$0.0016 / 4 = 0.0004$$

**Answer:** $0.02$ for Euler and $0.0004$ for Midpoint.

</details>

## Extra practice · More questions by topic

Use these lecture questions, textbook problems, and extra drills once you’ve tried the practice beside the corresponding lesson.

### Practice B · Differential equations

**Problem: ★ Problem 6 · W2 · Name it, then route it · lecture Example 2.1 and others** (introductory)

For each equation, give its order, and say whether it is linear, homogeneous, constant-coefficient and autonomous. Then say which method (B1–B7) solves it.

(a) $t^3y^{\prime\prime}+e^ty^{\prime}+y=0$

(b) $\dfrac{dy}{dt}=\dfrac{y^2}{t^3}$

(c) $y^{\prime\prime}+2y^{\prime}+5y=10$

(d) $\dfrac{di}{dt}+5i=50$

(e) $(t-y)\,dt-(t+y)\,dy=0$

<details><summary>Solution</summary>

1. (a) Highest derivative is $y^{\prime\prime}$, so 2nd order. Every $y$ is to the power 1, so linear. Right side is $0$, so homogeneous. But $t^3$ and $e^t$ are in front, not numbers. That’s the “$t$ in front” case → [B7](#b7) (once they give you one solution).
2. (b) $y^2$ is not power 1, so nonlinear. But it splits: $\frac{1}{t^3}\cdot y^2$ is a $t$-part times a $y$-part → [B1](#b1).
3. (c) 2nd order, linear, numbers in front. Right side is $10$, not $0$ → [B6](#b6).
4. (d) 1st order, linear ($p=5$, $f=50$) → [B2](#b2). It has no $t$, so it’s also autonomous, and B1 works too: $\frac{di}{50-5i}=dt$.
5. (e) Solve for $y^{\prime}$: $y^{\prime}=\frac{t-y}{t+y}$. $y$ is in a denominator, so nonlinear, and it won’t split. Test $M=t-y$, $N=-(t+y)$: both partials are $-1$ → exact, [B3](#b3).

**Answer:** (a) B7. (b) B1. (c) B6. (d) B2 (or B1). (e) B3.

</details>

**Problem: Problem 7 · W2 · Check, then pick the member that fits** (introductory)

Which of $y=t^2$, $\;y=t^2+1$, $\;y=5t^2$ solve $ty^{\prime}-2y=0$? Which one also satisfies $y(1)=5$?

<details><summary>Solution</summary>

1. **Type:** checking solutions. Plug each one in and see if you get $0$.
2. $y=t^2$: $y^{\prime}=2t$.

   $$t(2t)-2t^2=0\ \checkmark$$
3. $y=t^2+1$: $y^{\prime}=2t$.

   $$t(2t)-2(t^2+1)=-2\neq0\ \times$$
4. $y=5t^2$: $y^{\prime}=10t$.

   $$t(10t)-2(5t^2)=0\ \checkmark$$
5. **Condition:** at $t=1$, $t^2=1$ and $5t^2=5$. Only $5t^2$ gives $5$.

**Answer:** $t^2$ and $5t^2$ are solutions (both are $Ct^2$); $t^2+1$ is not. Only $y=5t^2$ satisfies $y(1)=5$.

</details>

**Problem: ★ Problem 9 · W3 · A general solution with a power · lecture Example 3.2** (introductory)

Find the general solution of $\dfrac{dy}{dt}=\dfrac{y^2}{t^3}$.

<details><summary>Solution</summary>

1. **Type:** $\dfrac{y^2}{t^3}=\dfrac{1}{t^3}\cdot y^2$ → B1, with $f=t^{-3}$, $h=y^2$.
2. **Separate:** divide by $y^2$, multiply by $dt$.

   $$y^{-2}\,dy=t^{-3}\,dt$$
3. **Integrate** with the power rule ($n=-2$ on the left, $n=-3$ on the right).

   $$-y^{-1}=-\tfrac12t^{-2}+C$$
4. **Solve for $y$:** multiply by $-1$ (call $-C$ just $C$ again).

   $$\dfrac1y=\dfrac{1}{2t^2}+C=\dfrac{1+2Ct^2}{2t^2}$$
5. Flip both sides.

   $$y=\dfrac{2t^2}{1+2Ct^2}$$

**Answer:** $y=\dfrac{2t^2}{1+2Ct^2}$, plus $y=0$. We divided by $y^2$, which skips $y=0$ (see the warning).

</details>

**Problem: ★ Problem 11 · W3 · Collect before separating · lecture Example 3.4** (intermediate)

Solve $y\,dt+(t^3y^2+t^3)\,dy=0$.

<details><summary>Solution</summary>

1. **Type:** the $dy$ term has a common factor, $t^3y^2+t^3=t^3(y^2+1)$. Now each term is a $t$-part times a $y$-part → B1.
2. **Separate:** divide every term by $t^3y$.

   $$t^{-3}\,dt+\dfrac{y^2+1}{y}\,dy=0$$
3. Split the fraction so each part is easy: $\dfrac{y^2+1}{y}=y+\dfrac1y$.

   $$\int t^{-3}\,dt+\int\left(y+\dfrac1y\right)dy=C$$
4. **Integrate** each part.

   $$-\dfrac{1}{2t^2}+\dfrac{y^2}{2}+\ln|y|=C$$
5. Multiply by $2$ to clear the fractions ($2C$ is a new $C$).

   $$y^2+2\ln|y|-t^{-2}=C$$

**Answer:** $y^2+2\ln|y|-t^{-2}=C$, plus $y=0$, which we skipped by dividing by $y$.

</details>

**Problem: ★ Problem 12 · W3 · The lecture’s RL equation · lecture §1.1** (introductory)

Solve $\dfrac{di}{dt}+5i=50$, $\;i(0)=0$ (the series RL circuit of the Week 3 lecture, $i$ in amperes).

<details><summary>Solution</summary>

1. **Type:** linear → B2. Here the unknown is $i$ instead of $y$.
2. **Write:** $i^{\prime}$ is already alone.

   $$p=5,\qquad f=50$$
3. **Find $\mu$.**

   $$\mu=e^{5t}$$
4. **Multiply:** the left side becomes one derivative.

   $$(e^{5t}i)^{\prime}=50e^{5t}$$
5. **Integrate:** $\int50e^{5t}\,dt=10e^{5t}$.

   $$e^{5t}i=10e^{5t}+C$$
6. **Divide** by $e^{5t}$.

   $$i=10+Ce^{-5t}$$
7. **Plug in** $i(0)=0$.

   $$0=10+C\quad\Rightarrow\quad C=-10$$

**Answer:** $i(t)=10(1-e^{-5t})\,\mathrm{A}$. It climbs from 0 to 10 A. The shortcut gives the 10 straight away: $F/k=50/5$.

</details>

**Problem: Lecture · W3 Examples 3.1 and 3.3 · Normalize or separate** (intermediate)

**3.1** Solve $y'+10y/(2t+5)=10,\ y(0)=0$. **3.3** Solve $y'=t(3+y^2)/[y(1+t^2)],\ y(1)=3$.

<details><summary>Solution</summary>

**3.1** Use $\mu=(2t+5)^5$. Integrating $(\mu y)'=10(2t+5)^5$ gives $y=\frac56[(2t+5)-5^6/(2t+5)^5]$ for $t>-5/2$. **3.3** Integrate $y/(3+y^2)$ and $t/(1+t^2)$ to get $y^2+3=6(1+t^2)$. The positive root meets the data.

**Answer:** 

</details>

**Problem: ★ Problem 15 · W4 · Test, then solve · lecture exercise (a)** (introductory)

Test $3t\,dt+4y\,dy=0$ for exactness, and if so, solve.

<details><summary>Solution</summary>

1. **Type:** $M\,dt+N\,dy=0$ → test for B3.
2. **Write:** already in form.

   $$M=3t,\qquad N=4y$$
3. **Test:** $M$ has no $y$ and $N$ has no $t$, so both are $0$.

   $$M_y=0,\qquad N_t=0\quad\checkmark$$
4. **Integrate $M$ in $t$.**

   $$U=\tfrac32t^2+h(y)$$
5. **Match $N$:** $U_y=h^{\prime}(y)$ must equal $4y$.

   $$h^{\prime}=4y\quad\Rightarrow\quad h=2y^2$$
6. **Answer:** $U=C$. Multiply by $2$ ($2C$ is a new $C$).

   $$3t^2+4y^2=C$$

**Answer:** Exact. $3t^2+4y^2=C$: ellipses. (It’s also separable: $4y\,dy=-3t\,dt$.)

</details>

**Problem: ★ Problem 16 · W4 · Test before you integrate · lecture exercise (d)** (introductory)

Is $y^{\prime}=\dfrac{t}{t+y}$ exact?

<details><summary>Solution</summary>

1. **Write the equation.** Multiply the slope equation by $(t+y)\,dt$ and move the terms to the left.

   $$t\,dt-(t+y)\,dy=0$$
2. **Test.** $M=t$ has no $y$. The derivative of $N=-(t+y)$ in $t$ is $-1$.

   $$M_y=0\ne-1=N_t$$

**Answer:** The equation as written fails the exactness test.

</details>

**Problem: ★ Problem 17 · W4 · The sign trap · lecture exercise (c)** (intermediate)

Solve $2ty\,y^{\prime}=t^2-y^2$.

<details><summary>Solution</summary>

1. **Type:** not separable, not linear ($y^2$) → write with $dt$, $dy$ and test for B3.
2. **Write:** $2ty\,dy=(t^2-y^2)\,dt$. Moving $2ty\,dy$ left makes it **negative**.

   $$\begin{gathered}(t^2-y^2)\,dt-2ty\,dy=0 \\ M=t^2-y^2,\qquad N=-2ty\end{gathered}$$
3. **Test.**

   $$M_y=-2y,\qquad N_t=-2y\quad\checkmark$$
4. **Integrate $M$ in $t$.**

   $$U=\tfrac13t^3-ty^2+h(y)$$
5. **Match $N$:** $U_y=-2ty+h^{\prime}$ must equal $-2ty$.

   $$h^{\prime}=0$$
6. **Answer:** $U=C$. Multiply by $3$ ($3C$ is a new $C$).

   $$t^3-3ty^2=C$$

**Answer:** $t^3-3ty^2=C$. Keep $+2ty\,dy$ (wrong sign) and the test gives $-2y\neq2y$.

</details>

**Problem: Lecture · W4 Examples 4.1, 4.3 and 4.6 · Complete the exactness set** (intermediate)

**4.1** Solve $(2ty+3t^2)\,dt+t^2\,dy=0$. **4.3** Test and solve $y'=(t-y)/(t+y)$. **4.6** Find a $y$-only integrating factor for $y\,dt+(3+3t-y)\,dy=0$.

<details><summary>Solution</summary>

**4.1** $t^2y+t^3=C$. **4.3** Take $M=y-t,\ N=t+y$ so both cross derivatives are $1$. The potential is $ty-t^2/2+y^2/2=C$. **4.6** $(N_t-M_y)/M=2/y$. Take $\mu=y^2$ and finish the potential as in T4.

**Answer:** 

</details>

**Problem: Problem 19 · W5 · Two different real roots** (introductory)

Solve $y^{\prime\prime}+5y^{\prime}+6y=0$, $\;y(0)=2$, $y^{\prime}(0)=-5$.

<details><summary>Solution</summary>

1. **Type:** second order, numbers in front, right side $0$ → B5.
2. **Write** the quadratic.

   $$s^2+5s+6=0$$
3. **Solve:** two numbers that multiply to $6$ and add to $5$: $2$ and $3$.

   $$(s+2)(s+3)=0\quad\Rightarrow\quad s=-2,\,-3$$
4. **Pick:** two different real roots → Case 1.

   $$y=c_1e^{-2t}+c_2e^{-3t}$$
5. **Differentiate.**

   $$y^{\prime}=-2c_1e^{-2t}-3c_2e^{-3t}$$
6. **Plug in** $t=0$.

   $$c_1+c_2=2,\qquad -2c_1-3c_2=-5$$
7. Multiply the first equation by $2$ and add the second: $-c_2=-1$.

   $$c_2=1,\qquad c_1=1$$

**Answer:** $y=e^{-2t}+e^{-3t}$.

</details>

**Problem: Problem 20 · W5 · A repeated root** (introductory)

Solve $4y^{\prime\prime}+4y^{\prime}+y=0$, $\;y(0)=4$, $y^{\prime}(0)=0$.

<details><summary>Solution</summary>

1. **Type:** second order, numbers in front, right side $0$ → B5.
2. **Write** the quadratic.

   $$4s^2+4s+1=0$$
3. **Solve:** $b^2-4ac=16-16=0$, so one root. The formula gives $s=\frac{-4}{8}$.

   $$s=-\tfrac12\ \text{(twice)}$$
4. **Pick:** repeated root → Case 2.

   $$y=(c_1+c_2t)\,e^{-t/2}$$
5. **Differentiate** with the product rule.

   $$y^{\prime}=c_2e^{-t/2}-\tfrac12(c_1+c_2t)\,e^{-t/2}$$
6. **Plug in** $t=0$.

   $$c_1=4,\qquad c_2-\tfrac12c_1=0$$
7. Put $c_1=4$ into the second equation.

   $$c_2=2$$

**Answer:** $y=(4+2t)\,e^{-t/2}$.

</details>

**Problem: Problem 21 · W5 · No damping term** (intermediate)

Solve $y^{\prime\prime}+9y=0$, $\;y(0)=2$, $y^{\prime}(0)=3$.

<details><summary>Solution</summary>

1. **Type:** second order, numbers in front, right side $0$ → B5.
2. **Write** the quadratic. No $y^{\prime}$, so no $s$ term.

   $$s^2+9=0$$
3. **Solve:** $s^2=-9$, and $\sqrt{-9}=j3$.

   $$s=\pm j3$$
4. **Pick:** Case 3 with $\sigma=0$, $\omega=3$. $e^{0t}=1$, so no exponential.

   $$y=c_1\cos3t+c_2\sin3t$$
5. **Differentiate.**

   $$y^{\prime}=-3c_1\sin3t+3c_2\cos3t$$
6. **Plug in** $t=0$: $\cos0=1$, $\sin0=0$.

   $$c_1=2,\qquad 3c_2=3\ \Rightarrow\ c_2=1$$

**Answer:** $y=2\cos3t+\sin3t$. Nothing shrinks it, so it swings forever: that’s the ideal LC circuit in [D2](#d).

</details>

**Problem: Lecture · W6 · Recover a second solution** (intermediate)

For $y''-ty'+y=0$, start from $y_1=t$ and find a second solution on an interval away from $0$.

<details><summary>Solution</summary>

1. **Substitute.** With $y=tv$, differentiate using the product rule. The terms containing $v$ cancel.

   $$tv''+(2-t^2)v'=0$$
2. **Solve for the first derivative.** Write $w=v'$ and separate on an interval avoiding zero.

   $$\frac{w'}w=t-\frac2t\quad\Rightarrow\quad w=\frac{e^{t^2/2}}{t^2}$$
3. **Integrate and multiply.** Choose a base point $t_*$ on the same interval. A definite integral gives a complete second mode.

**Answer:** $y_2(t)=t\int_{t_*}^{t}e^{\xi^2/2}\xi^{-2}\,d\xi$.

</details>

### Practice C · Uniqueness

**Problem: Problem 26 · W3 · Same equation, two starting points** (introductory)

For $\dfrac{dy}{dt}=\sqrt{y}$: (a) does the theorem guarantee a unique solution through $(1,4)$? (b) through $(1,0)$? For (b), check that $y=0$ and $y=\dfrac{(t-1)^2}{4}$ (for $t\ge1$) both pass through $(1,0)$ and solve the ODE.

<details><summary>Solution</summary>

1. **Type:** exactly one solution? First order → C1.
2. **Write.**

   $$F=\sqrt y$$
3. **Differentiate** in $y$.

   $$F_y=\dfrac{1}{2\sqrt y}$$
4. **Find where it breaks:** $F$ needs $y\ge0$, and $F_y$ blows up at $y=0$.

   $$y\le0$$
5. **Check the points:** (a) $(1,4)$ has $y_0=4>0$ → unique. (b) $(1,0)$ is on $y=0$ → no guarantee.
6. **Two solutions through $(1,0)$:** for $y=\frac{(t-1)^2}{4}$, $y^{\prime}=\frac{t-1}{2}=\sqrt y$ when $t\ge1$ ✓. For $y=0$: $0=\sqrt0$ ✓.

**Answer:** (a) Yes, exactly one solution through $(1,4)$. (b) No guarantee, and in fact at least two solutions pass through $(1,0)$.

</details>

**Problem: Problem 28 · W5 · Find the interval; do not solve** (intermediate)

For $(t-1)\,y^{\prime\prime}+y^{\prime}+y=\ln t$, find the largest interval on which the theorem guarantees exactly one solution for (a) $t_0=2$, (b) $t_0=\tfrac12$.

<details><summary>Solution</summary>

1. **Type:** C2, Case 1.
2. **Write:** divide by $t-1$.

   $$p=\dfrac1{t-1},\quad q=\dfrac1{t-1},\quad f=\dfrac{\ln t}{t-1}$$
3. **Find where they break:** $\ln t$ needs $t>0$, the denominator needs $t\neq1$. Pieces: $(0,1)$ and $(1,\infty)$.
4. **Pick the piece:** $t_0=2$ is in $(1,\infty)$. $t_0=\tfrac12$ is in $(0,1)$.

**Answer:** (a) $(1,\infty)$. (b) $(0,1)$.

</details>

### Practice D · Circuits

**Problem: ★ Problem 32 · W2 · RC natural and step response · lecture §4 and §5** (introductory)

(a) **Natural response** (lecture §4). The switch has been at $a$ for a long time, so $C$ is charged by $V_s$ through $R_1$. At $t=0$ it moves to $b$, leaving $C$ alone with $R$. Find $v(t)$, $t\ge0$.

```schematic
V1 0,3 -> 0,0 "$V_s$"
R1 0,3 -> 3,3 "$R_1$"
S1 3,3 -> 6,3 "$t=0$" action=open
C1 6,3 -> 6,0 "$C$" v="$v$"
S2 6,3 -> 9,3 "$t=0$" action=close
R2 9,3 -> 9,0 "$R$"
wire 9,0 -> 0,0
label 3,3 "$a$" above
label 9,3 "$b$" above
ground 0,0
```

(b) **Step response** (lecture §5, the Pre-tutorial 2 circuit above). $I_s$, $R$ and $C$ end up in parallel, $v(0)=V_0$. Find $v(t)$, $t\ge0$.

(c) In (a), take $V_s=10\,\mathrm{V}$, $R=1\,\mathrm{k\Omega}$, $C=1\,\mu\mathrm{F}$. Find $\tau$ and $v(\tau)$.

<details><summary>Solution</summary>

1. **Type:** one $C$ → first order → D1. (a) has no source after the switch: natural. (b) keeps $I_s$: step.
2. (a) **Before:** long time, $C$ is a gap, so no current flows through $R_1$ and $C$ sits at the source voltage.

   $$v(0^-)=V_s=v(0^+)$$
3. (a) **After:** only $C$ and $R$ in a loop, no source, so $x_f=0$. $C$ sees just $R$.

   $$\tau=RC$$
4. (a) **Plug in.**

   $$v(t)=V_s\,e^{-t/RC}$$
5. (b) **After:** long time, $C$ is a gap, so all of $I_s$ goes through $R$.

   $$\begin{gathered}V_f=RI_s \\ \tau=RC\end{gathered}$$
6. (b) **Plug in** with $x_0=V_0$.

   $$v(t)=RI_s+(V_0-RI_s)\,e^{-t/RC}$$
7. (b) **Check** with KCL at the top node: $C\frac{dv}{dt}+\frac vR=I_s$ is the [B2](#b2) shape, and $t\to\infty$ gives $RI_s$ ✓.
8. (c) **Numbers:** $\tau=RC=10^3\times10^{-6}$. After one $\tau$, $e^{-1}\approx0.368$ of the start is left.

   $$\begin{gathered}\tau=1\,\mathrm{ms} \\ v(\tau)=10e^{-1}\approx3.68\,\mathrm{V}\end{gathered}$$

**Answer:** (a) $v=V_se^{-t/RC}$. (b) $v=RI_s+(V_0-RI_s)e^{-t/RC}$. (c) $\tau=1\,\mathrm{ms}$, $v(\tau)\approx3.68\,\mathrm{V}$ (37% of $V_s$).

</details>

**Problem: ★ Problem 33 · W5 · Parallel RLC step response · lecture Example 5.2** (introductory)

The initial energy stored in the circuit is zero. At $t=0$ a DC current source of $24\,\mathrm{mA}$ is switched on. $R=400\,\Omega$, $C=25\,\mathrm{nF}$, $L=25\,\mathrm{mH}$. Find $i_L(t)$, $t\ge0$.

```schematic
I1 0,0 -> 0,3 "$24\,\mathrm{mA}$"
S1 0,3 -> 3,3 "$t=0$" action=close
C1 3,3 -> 3,0 "$25\,\mathrm{nF}$" v="$v$" i="$i_C$"
wire 3,3 -> 6,3
L1 6,3 -> 6,0 "$25\,\mathrm{mH}$" i="$i_L$"
wire 6,3 -> 9,3
R1 9,3 -> 9,0 "$R$" i="$i_R$"
wire 9,0 -> 0,0
ground 0,0
```

<details><summary>Solution</summary>

1. **Type:** an $L$ and a $C$ → second order → D2. A source stays on → step response: $i_L=24+$ natural.
2. **Before:** zero energy, so nothing is stored.

   $$v(0)=0,\qquad i_L(0)=0$$
3. **Carry across** (slope): $L\frac{di_L}{dt}=v$, and $v(0)=0$.

   $$\dfrac{di_L}{dt}(0)=0$$
4. **After:** $\alpha$ and $\omega_0$.

   $$\begin{gathered}\alpha=\dfrac{1}{2RC}=\dfrac{1}{2(400)(25\times10^{-9})}=50\,000 \\ \omega_0=\dfrac{1}{\sqrt{LC}}=40\,000\end{gathered}$$
5. **Pick:** $\alpha>\omega_0$, overdamped (B5 Case 1). Roots:

   $$\begin{gathered}s=-50\,000\pm\sqrt{50\,000^2-40\,000^2}=-50\,000\pm30\,000 \\ s_1=-20\,000,\qquad s_2=-80\,000\end{gathered}$$
6. Write the whole answer (mA).

   $$i_L=24+A_1e^{-20\,000t}+A_2e^{-80\,000t}$$
7. **Plug in** $i_L(0)=0$.

   $$24+A_1+A_2=0$$
8. **Plug in** the slope: differentiate, then $t=0$.

   $$-20\,000A_1-80\,000A_2=0\quad\Rightarrow\quad A_1=-4A_2$$
9. Solve: $-4A_2+A_2=-24$.

   $$A_2=8,\qquad A_1=-32$$
10. **Check:** $t\to\infty$ gives $24\,\mathrm{mA}$ ✓ (all the source current through the wire-like $L$).

**Answer:** $i_L(t)=24-32e^{-20\,000t}+8e^{-80\,000t}\ \mathrm{mA}$, $t\ge0$.

</details>

**Problem: Problem 36 · W5 · Natural response: the slope comes from KCL · textbook P8.7** (intermediate)

$R=\tfrac{12500}{3}\,\Omega$, $L=250\,\mathrm{mH}$ and $C=10\,\mathrm{nF}$ are in parallel, with no source. At the start, $v(0)=90\,\mathrm{V}$ and $i_L(0)=-30\,\mathrm{mA}$ (arrows as drawn). Find $v(t)$ for $t\ge0$.

```schematic
C1 0,3 -> 0,0 "$10\,\mathrm{nF}$" v="$v$" i="$i_C$"
wire 0,3 -> 3,3
L1 3,3 -> 3,0 "$250\,\mathrm{mH}$" i="$i_L$"
wire 3,3 -> 6,3
R1 6,3 -> 6,0 "$\tfrac{12500}{3}\,\Omega$" i="$i_R$"
wire 6,0 -> 0,0
ground 0,0
```

<details><summary>Solution</summary>

1. **Type:** parallel RLC, no source: a natural response, final value $0$.
2. **Carry across** (slope): first the resistor current, $i_R=\dfrac{90}{12500/3}=21.6\,\mathrm{mA}$. KCL (all arrows down): $i_C=-(i_L+i_R)$.

   $$i_C(0^+)=-(-30+21.6)=8.4\,\mathrm{mA}$$
3. Divide by $C$ to get the slope.

   $$v'(0^+)=\dfrac{8.4\times10^{-3}}{10^{-8}}=8.4\times10^5\,\mathrm{V/s}$$
4. **After:** $\alpha=\dfrac{1}{2RC}=12\,000$ and $\omega_0=\dfrac{1}{\sqrt{LC}}=20\,000$. $\alpha<\omega_0$, so underdamped.

   $$\omega_d=\sqrt{20\,000^2-12\,000^2}=16\,000$$
5. **Pick:** the cosine coefficient is $v(0)=90$.

   $$v=e^{-12\,000t}(90\cos16\,000t+c_2\sin16\,000t)$$
6. **Plug in** the slope: $-\alpha(90)+\omega_dc_2=8.4\times10^5$.

   $$-12\,000(90)+16\,000c_2=840\,000\ \Rightarrow\ c_2=120$$

**Answer:** $v=e^{-12\,000t}(90\cos16\,000t+120\sin16\,000t)\,\mathrm{V}$, $t\ge0$.

</details>

**Problem: Lecture · W5 Example 5.1 · Parallel RLC with a current step** (intermediate)

For the parallel RLC current-step circuit, form the equation for inductor current and identify the steady value. [Open the original figure or full statement](/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/sources/dc7c006a-0b3f-410f-a29d-0e84578a8e50?page=4).

<details><summary>Solution</summary>

Use KCL, $I=i_L+v/R+C v'$, and $v=Li_L'$. Then $LCi_L''+(L/R)i_L'+i_L=I$. Start from $i_L(0^+)=i_L(0^-)$ and $i_L'(0^+)=v_C(0^-)/L$. The steady inductor current is $I$.

**Answer:** 

</details>

### Practice E · Laplace and convolution

**Problem: Lecture · W7 Example 7.1 · Scaled impulse** (intermediate)

Evaluate $\int_{-\infty}^{\infty}f(t)\delta(2t-a)\,dt$ for $f$ continuous at $a/2$.

<details><summary>Solution</summary>

Replace $\delta(2t-a)$ by $\frac12\delta(t-a/2)$. Sifting gives $\frac12 f(a/2)$.

**Answer:** 

</details>

**Problem: Lecture · W9 Examples 9.1–9.3 · Convert three waveforms to steps** (intermediate)

Write each signal using $u$: **9.1** the connected points $(0,0),(1,2),(3,-2),(4,0)$, zero outside. **9.2** the connected points $(0,0),(2,10),(6,10),(8,0)$, zero outside. **9.3** one cycle of $10\sin\pi t$ on $[0,2]$.

<details><summary>Solution</summary>

Let $r(t)=tu(t)$. Each coefficient below is a change in slope.
    
- **9.1** $2r(t)-4r(t-1)+4r(t-3)-2r(t-4)$.
- **9.2** $5[r(t)-r(t-2)-r(t-6)+r(t-8)]$.
- **9.3** $10\sin\pi t[u(t)-u(t-2)]$.

**Answer:** 

</details>

**Problem: Lecture · W9 Examples 9.4–9.6 · Operational transforms** (intermediate)

Transform **9.4** $t^2e^{-at}$, **9.5** $(e^{-at}\cosh\beta t)'$, and **9.6** $t\cos\omega t$.

<details><summary>Solution</summary>

**9.4** Frequency shift gives $2/(s+a)^3$.

**9.5** The starting value is $1$, so the derivative gives $s(s+a)/[(s+a)^2-\beta^2]-1$.

**9.6** Differentiate $s/(s^2+\omega^2)$ in $s$ and negate it to get $(s^2-\omega^2)/(s^2+\omega^2)^2$.

**Answer:** 

</details>

**Problem: Lecture · W8 Example 8.1 · Smooth forcing and a repeated pole** (intermediate)

Solve $2y''+3y'-2y=te^{-2t}$, with $y(0^-)=0$ and $y'(0^-)=-2$.

<details><summary>Solution</summary>

Use $Y=[1/(s+2)^2-4]/[(2s-1)(s+2)]$. Invert to $-\frac{96}{125}e^{t/2}+\frac{96}{125}e^{-2t}-\frac{2}{25}te^{-2t}-\frac1{10}t^2e^{-2t}$. Check $y'(0)=-2$.

**Answer:** 

</details>

**Problem: Lecture · W8 Examples 8.2–8.3 · Finite steps versus an impulse** (intermediate)

**8.2** Solve $y''+4y=f(t)$ from rest with $f=1$ on $(0,1)$, $-1$ on $(1,2)$ and zero after. **8.3** Solve $y''+4y=\delta(t-2\pi)$ with $y(0)=0$, $y'(0^-)=-2$.

<details><summary>Solution</summary>

**8.2** For $q(t)=\frac14(1-\cos2t)u(t)$, the answer is $q(t)-2q(t-1)+q(t-2)$.

**8.3** $Y=(-2+e^{-2\pi s})/(s^2+4)$. Then $y=-\sin(2t)+\frac12\sin[2(t-2\pi)]u(t-2\pi)$. Its slope jumps by $+1$.

**Answer:** 

</details>

**Problem: Lecture · W9 Examples 9.7 and 9.9 · Parallel LRC from KCL to inversion** (intermediate)

At $t=0$ a current source $i(t)=1.2\cos t\,u(t)$ A is connected across three parallel branches: $C=0.625\,\mathrm F$, $L=1.6\,\mathrm H$ and $R=1\,\Omega$. All stored energy is initially zero. With $v$ the voltage across the branches, set up $V(s)$ using KCL and find $v(t)$.

<details><summary>Solution</summary>

1. **Write KCL in s.** With zero initial energy, the branch currents are $CsV$, $V/(Ls)$ and $V/R$.

   $$V=\frac{I}{Cs+1/(Ls)+1/R},\qquad I=\frac{1.2s}{s^2+1}$$
2. **Substitute the values and split.** The two quadratic denominators differ by $1.6s$. Subtract the two fractions over a common denominator to check the split.

   $$V=\frac{1.2s}{s^2+1}-\frac{1.2s}{s^2+1.6s+1}$$
3. **Complete the square.** Write the second numerator using $s+0.8$. This separates the damped cosine and sine pairs.

   $$\frac{1.2s}{(s+0.8)^2+0.6^2}=\frac{1.2(s+0.8)-0.96}{(s+0.8)^2+0.6^2}$$
4. **Invert and check.** The two cosine contributions cancel at zero, consistent with initially zero capacitor voltage.

**Answer:** $v(t)=1.2\cos t-1.2e^{-0.8t}\cos(0.6t)+1.6e^{-0.8t}\sin(0.6t)$ for $t\ge0$.

</details>

**Problem: Lecture · W9 Example 9.8 · Invert three real poles** (intermediate)

Find $\mathcal L^{-1}\{2(s+6)/[(s+1)(s+2)(s+3)]\}$ by finding the three residues.

<details><summary>Solution</summary>

At each simple pole $p$, multiply by $s-p$ and evaluate at $s=p$. The three coefficients are $5,-8,3$. Thus $f(t)=(5e^{-t}-8e^{-2t}+3e^{-3t})u(t)$.

**Answer:** 

</details>

### Practice F · Systems and phase portraits

**Problem: Lecture · W9 Example 9.10 and W10 §2 · State variables and a complex pair** (intermediate)

Convert $y''+y'+y=0$ (W9) and $y''+y=0$ (W10) to first-order systems. Find their eigenvalues and give the real scalar solutions.

<details><summary>Solution</summary>

For the first, $x_2'=-x_1-x_2$ and $\lambda=(-1\pm j\sqrt3)/2$, so $y=e^{-t/2}(c_1\cos(\sqrt3t/2)+c_2\sin(\sqrt3t/2))$. For the second, $x_2'=-x_1$, $\lambda=\pm j$ and $y=c_1\cos t+c_2\sin t$. In both cases $x_1'=x_2$ and $X=(y,y')^T$.

**Answer:** 

</details>

**Problem: Lecture · W10 §§1 and 3 · Forced state model, then a damped oscillator** (intermediate)

Write the state system for $2y''+3y'-2y=te^{-2t}$ and solve its homogeneous part. Then find the homogeneous modes of $y''+2y'+2y=0$.

<details><summary>Solution</summary>

For the forced problem, $X'=\begin{pmatrix}0&1\\1&-3/2\end{pmatrix}X+(0,te^{-2t}/2)^T$. The eigenvalues are $1/2,-2$ with eigenvectors $(1,1/2)^T,(1,-2)^T$. For the full IVP, see W8 Example 8.1 above. For the damped oscillator, $\lambda=-1\pm j$ and $y=e^{-t}(c_1\cos t+c_2\sin t)$.

**Answer:** 

</details>

**Problem: Original · Test the saddle arrows** (introductory)

For $x'=2x$ and $y'=-3y$, classify the origin and give the arrow direction on each axis.

<details><summary>Solution</summary>

It is a saddle. On the $x$-axis the arrows point away from the origin. On the $y$-axis they point toward it.

**Answer:** 

</details>

**Problem: Lecture · W11 §1 · Read the phase-portrait examples** (intermediate)

Find the modes and sketch the portraits of the lecture matrices. **(a)** $A=\begin{pmatrix}-3&\sqrt2\\\sqrt2&-2\end{pmatrix}$. **(b)** $A=\begin{pmatrix}1&1\\4&1\end{pmatrix}$. **(c)** $A=\begin{pmatrix}-1/2&1\\-1&-1/2\end{pmatrix}$.

<details><summary>Solution</summary>

**(a)** $-4,-1$ with $v_1=(1,-\sqrt2/2)^T$ and $v_2=(1,\sqrt2)^T$. Both directions point in. The slow direction is $v_2$.

**(b)** $-1,3$ with $(1,-2)^T$ pointing in and $(1,2)^T$ pointing out. That is a saddle.

**(c)** $-1/2\pm j$ gives a spiral sink. At $(1,0)$ the vertical component is negative, so draw clockwise arrows.

**Answer:** 

</details>

**Problem: Lecture · W11 Example 11.1 and §2.3 · Variation of parameters in two bases** (intermediate)

Find a particular and a general solution for $y''+y=3+3\cos2t$. Then use variation of parameters to express a particular solution to $y''+4y'+4y=f(t)$.

<details><summary>Solution</summary>

For the oscillator choose $y_1=\cos t,\ y_2=\sin t$, $W=1$. Integrate $u_1'=-6\sin t\cos^2t$ and $u_2'=6\cos^3t$ to give $u_1=2\cos^3t,\ u_2=6\sin t-2\sin^3t$. Thus $y=3-\cos2t+c_1\cos t+c_2\sin t$.

For the repeated root use $y_1=e^{-2t},\ y_2=te^{-2t}$, $W=e^{-4t}$. Combining the two parameter integrals from $0$ to $t$ gives $y_p(t)=\int_0^t(t-\tau)e^{-2(t-\tau)}f(\tau)\,d\tau$.

**Answer:** 

</details>

## Practice bank · All 30 assigned practice-sheet problems

Each sheet has two warm-ups, two core questions, and two extensions. Do the first four on a weak topic before attempting the extension pair. The source line on each card identifies the original Nilsson or Spiegel textbook exercise and the course PDF citation opens the worksheet.

### Week 7 practice · Transform rules

**Problem: W7 Practice 1 · Impulse sifting over finite intervals** (introductory)

Evaluate the following integrals:

(a) $$I=\int_{-2}^{4}(t^3+4)\,[\delta(t)+4\delta(t-2)]\,dt.$$

(b) $$I=\int_{-3}^{4}t^2\,[\delta(t)+\delta(t+2.5)+\delta(t-5)]\,dt.$$

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.9, p. 478 (PDF p. 504).

<details><summary>Solution</summary>

**(a)** The impulses at $0$ and $2$ both lie inside: $4+4(8+4)=52$. **(b)** Only $0$ and $-2.5$ lie inside: $0+(-2.5)^2=25/4$.

**Answer:** 

</details>

**Problem: W7 Practice 2 · A delayed decaying exponential** (introductory)

Find the Laplace transform of
$$f(t)=-20e^{-5(t-2)}u(t-2).$$

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.20(a), p. 479 (PDF p. 505).

<details><summary>Solution</summary>

1. **Ignore the delay for one line.** Use the undelayed shape $-20e^{-5t}$.

   $$F_0(s)=\frac{-20}{s+5}$$
2. **Put the delay back.** The $t-2$ inside the exponential and the step both describe the same two-second delay.

   $$F(s)=e^{-2s}F_0(s)$$

**Answer:** $F(s)=-20e^{-2s}/(s+5)$.

</details>

**Problem: W7 Practice 3 · Differentiating a damped ramp** (intermediate)

(a) Use the first derivative (time) operational transform to find the Laplace transform of
$$\frac{d}{dt}(te^{-at}).$$

(b) Check your result in part (a) by first differentiating and then transforming the resulting expression.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.14, p. 478 (PDF p. 504).

<details><summary>Solution</summary>

**(a)** The damped ramp starts at zero, so the derivative gives $s/(s+a)^2$. **(b)** Direct differentiation gives $e^{-at}-ate^{-at}$ and its transform is $1/(s+a)-a/(s+a)^2$, the same result.

**Answer:** 

</details>

**Problem: W7 Practice 4 · Integrating a decaying exponential** (intermediate)

(a) Find
$$\mathcal{L}\left\{\int_{0^-}^{t}e^{-ax}\,dx\right\}.$$

(b) Check the results of (a) by first integrating and then transforming.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.17, p. 479 (PDF p. 505).

<details><summary>Solution</summary>

**(a)** Use integration to multiply $1/(s+a)$ by $1/s$. **(b)** Direct integration gives $(1-e^{-at})/a$ for $a\ne0$, with transform $[1/s-1/(s+a)]/a=1/[s(s+a)]$. At $a=0$ the result is $1/s^2$.

**Answer:** 

</details>

**Problem: W7 Practice 5 · Transform of a signal with three windows** (advanced)

Find the Laplace transform of
$$
\begin{aligned}
f(t)= &(8t-8)[u(t-1)-u(t-2)] \\
 & +(24-8t)[u(t-2)-u(t-4)] \\
 & +(8t-40)[u(t-4)-u(t-5)].
\end{aligned}
$$

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.20(b), p. 479 (PDF p. 505).

<details><summary>Solution</summary>

Use $r(t)=tu(t)$. The slope changes are $8,-16,16,-8$ at $1,2,4,5$, so $F(s)=[8e^{-s}-16e^{-2s}+16e^{-4s}-8e^{-5s}]/s^2$.

**Answer:** 

</details>

**Problem: W7 Practice 6 · Combining operational transforms and frequency shifts** (advanced)

Find the Laplace transform for (a) and (b).

(a) $$f(t)=\frac{d}{dt}(e^{-at}\sinh\beta t).$$

(b) $$f(t)=\int_{0^-}^{t}e^{-ax}\cos\omega x\,dx.$$

(c) Verify the results obtained in (a) and (b) by first carrying out the indicated mathematical operation and then finding the Laplace transform.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Ch. 12, Problem 12.23, p. 479 (PDF p. 505).

<details><summary>Solution</summary>

**(a)** The starting value is zero. Multiply the shifted $\sinh$ transform by $s$ to get $s\beta/[(s+a)^2-\beta^2]$.

**(b)** Multiply the shifted cosine transform by $1/s$ to get $(s+a)/[s((s+a)^2+\omega^2)]$.

**(c)** The derivative is $e^{-at}[\beta\cosh\beta t-a\sinh\beta t]$, which yields (a). For $a^2+\omega^2>0$, direct integration gives $[a+e^{-at}(-a\cos\omega t+\omega\sin\omega t)]/(a^2+\omega^2)$, whose transform reduces to (b). If $a=\omega=0$, the integral is $t$.

**Answer:** 

</details>

### Week 8 practice · Laplace IVPs

**Problem: W8 Practice 1 · Two distinct real poles** (introductory)

Use Laplace transforms.

Solve the initial value problem and check the solution:
$$
y''-4y'+3y=0,\qquad y(0)=3,\qquad y'(0)=5.
$$
Source: Murray R. Spiegel, *Applied Differential Equations*, Chapter 6, Section 3, A Exercise 5(a), p. 283 (PDF p. 303).

<details><summary>Solution</summary>

1. **Transform.** Use $y(0)=3$ and $y'(0)=5$ in the derivative formulas.

   $$(s^2Y-3s-5)-4(sY-3)+3Y=0$$
2. **Collect and split.** The numerator is $3s-7$. Evaluate it at the roots after clearing the denominator.

   $$Y=\frac{3s-7}{(s-1)(s-3)}=\frac2{s-1}+\frac1{s-3}$$
3. **Invert and check.** The exponentials grow here. Their value at zero is $2+1=3$ and the slope is $2+3=5$.

**Answer:** $y=2e^t+e^{3t}$.

</details>

**Problem: W8 Practice 2 · Exponential forcing** (introductory)

Use Laplace transforms.

Solve the initial value problem and check the solution:
$$
y''+9y=20e^{-t},\qquad y(0)=0,\qquad y'(0)=1.
$$
Source: Spiegel, *Applied Differential Equations*, Chapter 6, Section 3, A Exercise 5(c), p. 283 (PDF p. 303).

<details><summary>Solution</summary>

$Y=[20/(s+1)+1]/(s^2+9)$. Splitting gives $y=2e^{-t}-2\cos3t+\sin3t$. Substitution gives the exponential forcing and the initial slope is $-2+3=1$.

**Answer:** 

</details>

**Problem: W8 Practice 3 · Constant forcing with nonzero initial data** (intermediate)

Use Laplace transforms.

Solve the initial value problem and check the solution:
$$
y''+8y'+25y=100,\qquad y(0)=2,\qquad y'(0)=20.
$$
Source: Spiegel, *Applied Differential Equations*, Chapter 6, Section 3, A Exercise 5(e), p. 283 (PDF p. 303).

<details><summary>Solution</summary>

$Y=[100/s+2s+36]/[(s+4)^2+9]$. Invert to $y=4+e^{-4t}(-2\cos3t+4\sin3t)$. At zero, $y=2$ and $y'=8+12=20$.

**Answer:** 

</details>

**Problem: W8 Practice 4 · A delayed impulse and a repeated pole** (intermediate)

Use Laplace transforms.

Solve the initial value problem involving the Dirac delta function:
$$
y''+4y'+4y=6\delta(t-2),\qquad y(0)=0,\qquad y'(0)=0.
$$
Source: Spiegel, *Applied Differential Equations*, Chapter 6, Section 3, C Exercise 5(c), p. 284 (PDF p. 304).

<details><summary>Solution</summary>

1. **Transform.** The zero starting values contribute nothing. The delayed impulse contributes $6e^{-2s}$.

   $$(s+2)^2Y=6e^{-2s}$$
2. **Invert the shape.** First set aside the delay. The squared factor gives $6te^{-2t}$.

   $$\mathcal L^{-1}\!\left\{\frac6{(s+2)^2}\right\}=6te^{-2t}$$
3. **Shift and check.** Use $t-2$ everywhere in the shape and switch it on at two. The displacement is zero there and the slope jumps from zero to six.

**Answer:** $y=6(t-2)e^{-2(t-2)}u(t-2)$.

</details>

**Problem: W8 Practice 5 · Polynomial forcing and repeated-pole partial fractions** (advanced)

Use Laplace transforms.

Solve the initial value problem and check the solution:
$$
y''-2y'+y=12t,\qquad y(0)=4,\qquad y'(0)=1.
$$
Source: Spiegel, *Applied Differential Equations*, Chapter 6, Section 3, A Exercise 5(d), p. 283 (PDF p. 303).

<details><summary>Solution</summary>

$Y=[12/s^2+4s-7]/(s-1)^2$. Invert to $y=12t+24+(9t-20)e^t$. The initial slope is $12+9-20=1$.

**Answer:** 

</details>

**Problem: W8 Practice 6 · A damped oscillator driven by a finite pulse** (advanced)

Use Laplace transforms.

A mass $m$ attached to a vertical spring of constant $k$ has damping constant $\beta$. Its displacement $X(t)$ from equilibrium satisfies the given model:
$$
mX''+\beta X'+kX=F(t),\qquad X(0)=0,\qquad X'(0)=0,
$$
where
$$
F(t)=
\begin{cases}
F_0, & 0<t<T,\\
0, & t>T.
\end{cases}
$$
Find $X(t)$. The parameters are the mass, spring constant, damping constant, pulse magnitude, and pulse duration; no damping regime is prescribed.

Source: Spiegel, *Applied Differential Equations*, Chapter 6, Section 4, B Exercise 5(a), selecting the initial-value solution requested in the referenced B Exercise 1(a), p. 296 (PDF p. 316).

<details><summary>Solution</summary>

$X(s)=F_0(1-e^{-sT})/[s(ms^2+\beta s+k)]$. Let $g(t)$ be zero for $t<0$. For $t\ge0$ and distinct roots $r_1,r_2$ of $mr^2+\beta r+k=0$,
$$g(t)=\frac1k\left[1+\frac{r_2 e^{r_1t}-r_1 e^{r_2t}}{r_1-r_2}\right].$$
For a double root $r$, use $g(t)=[1-(1-rt)e^{rt}]/k$. The pulse response is $X(t)=F_0[g(t)-g(t-T)]$. The formula for distinct conjugate roots is real. At switch-off both displacement and velocity are continuous.

**Answer:** 

</details>

### Week 9 practice · Convolution and circuits

**Problem: W9 Practice 1 · An inverse transform by convolution** (introductory)

Use the convolution method to find
$$
\mathcal{L}^{-1}\left\{\frac{1}{s^2-4}\right\}.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 6, §3, A Exercises, 4(a), printed p. 283 (PDF p. 303).

<details><summary>Solution</summary>

Factor the denominator so you can convolve $e^{2t}u(t)$ with $e^{-2t}u(t)$. Integrate to get $(e^{2t}-e^{-2t})u(t)/4=\frac12\sinh(2t)u(t)$.

**Answer:** 

</details>

**Problem: W9 Practice 2 · An exponential impulse response** (introductory)

A circuit has voltage impulse response
$$
h(t)=
\begin{cases}
0, & t<0,\\
20e^{-2t}, & t\ge 0.
\end{cases}
$$
Use the convolution integral to find the output voltage when its input is $20u(t)\ \mathrm{V}$.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Chapter 13, Problem 13.69(a), printed p. 532 (PDF p. 558).

<details><summary>Solution</summary>

1. **Write the integral.** For $t\ge0$, both factors are active when $0\le\tau\le t$.

   $$y(t)=400\int_0^t e^{-2(t-\tau)}\,d\tau$$
2. **Integrate.** For a fixed $t$, use $z=t-\tau$ and reverse the limits.

   $$y(t)=400\int_0^t e^{-2z}\,dz=200(1-e^{-2t})$$
3. **Check.** The output starts at zero and tends to $200\,\mathrm V$.

**Answer:** $y(t)=200(1-e^{-2t})u(t)\,\mathrm V$.

</details>

**Problem: W9 Practice 3 · A product with squared factors** (intermediate)

Use the convolution method to find
$$
\mathcal{L}^{-1}\left\{\frac{1}{s^2(s+1)^2}\right\}.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 6, §3, A Exercises, 4(b), printed p. 283 (PDF p. 303).

<details><summary>Solution</summary>

Convolve $tu(t)$ and $te^{-t}u(t)$. Integrating $\int_0^t(t-\tau)\tau e^{-\tau}\,d\tau$ gives $t-2+(t+2)e^{-t}$ for $t\ge0$.

**Answer:** 

</details>

**Problem: W9 Practice 4 · Convolving rectangular pulses of different widths** (intermediate)

Let
$$
x(t)=5\left[u(t)-u(t-20)\right],\qquad
h(t)=4\left[u(t)-u(t-5)\right].
$$
Find
$$
y(t)=x(t)*h(t).
$$

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Chapter 13, Problem 13.61(b), using $x(t)$ from Fig. P13.61(a) and $h(t)$ from Fig. P13.61(b), printed p. 530 (PDF p. 556).

<details><summary>Solution</summary>

1. **Find the active intervals.** For $x(\tau)$, use $0\le\tau\le20$. For $h(t-\tau)$, use $t-5\le\tau\le t$.
2. **Multiply their heights.** The integrand equals $20$ on the overlap and zero elsewhere.

   $$y(t)=20\max\!\big(0,\min(20,t)-\max(0,t-5)\big)$$
3. **Read the overlap.** It grows from zero to five seconds, stays at five, then shrinks back to zero.

   $$y(t)=\begin{cases}20t&0\le t<5\\100&5\le t<20\\20(25-t)&20\le t<25\\0&\text{elsewhere}\end{cases}$$

**Answer:** The output rises to $100$ at $t=5$, stays at $100$ until $t=20$, then reaches zero at $t=25$.

</details>

**Problem: W9 Practice 5 · A voltage pulse applied to a series RLC circuit** (advanced)

A voltage source drives a series circuit with $R=4\,\Omega$, $L=400\,\mathrm{mH}$ and $C=100\,\mathrm{mF}$. The output $v_o$ is the capacitor voltage.

```schematic
V1 0,3 -> 0,0 "$v_i$"
R1 0,3 -> 3,3 "$4\,\Omega$"
L1 3,3 -> 6,3 "$400\,\mathrm{mH}$"
C1 6,3 -> 6,0 "$100\,\mathrm{mF}$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
```

The input to the circuit below is
$$
v_i(t)=10\left[u(t)-u(t-0.1)\right]\ \mathrm{V},
$$
where $t$ is in seconds. Use the zero-state response.

(a) Use the convolution integral to find $v_o(t)$.  
(b) Sketch $v_o(t)$ for $0\le t\le 1\ \mathrm{s}$.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Chapter 13, Problem 13.71(a)–(b) and Fig. P13.71, printed p. 532 (PDF p. 558).

<details><summary>Solution</summary>

1. **Find H.** The series impedance is $R+Ls+1/(Cs)$ and the output is across the capacitor. Use the voltage divider.

   $$H(s)=\frac{1}{LCs^2+RCs+1}=\frac{25}{(s+5)^2}$$
2. **Find the step response.** First invert to get $h(t)=25te^{-5t}u(t)$. Integrate it from $0$ to $t$.

   $$g(t)=[1-(1+5t)e^{-5t}]u(t)$$
3. **Use the input window.** At every time, the convolution integral includes the part from the step at zero and subtracts the part from the step at $0.1$.

   $$v_o(t)=10[g(t)-g(t-0.1)]$$
4. **Sketch.** The curve starts flat, continues rising after switch-off, and then decays. For its peak, set $h(t)=h(t-0.1)$ for $t>0.1$.

   $$t_{\rm peak}=\frac{0.1}{1-e^{-0.5}}\approx0.254\,\mathrm s$$

**Answer:** $v_o(t)=10[g(t)-g(t-0.1)]\,\mathrm V$ with $g(t)=[1-(1+5t)e^{-5t}]u(t)$.

</details>

**Problem: W9 Practice 6 · A bipolar current pulse in an RL network** (advanced)

The current source $i_g$ feeds a $20\,\Omega$ shunt resistor in parallel with a series branch of $5\,\Omega$ and $25\,\mathrm{mH}$. Take $i_o$ toward the inductor and $v_o$ positive at its upper terminal.

```schematic
I1 0,0 -> 0,3 "$i_g$"
wire 0,3 -> 3,3
R1 3,3 -> 3,0 "$20\,\Omega$"
R2 3,3 -> 6,3 "$5\,\Omega$" i="$i_o$"
L1 6,3 -> 6,0 "$25\,\mathrm{mH}$" v="$v_o$"
wire 6,0 -> 0,0
ground 0,0
```

The source current is
$$
i_g(t)=
\begin{cases}
0, & t<0,\\
10\ \mathrm{\mu A}, & 0\le t<1\ \mathrm{ms},\\
-5\ \mathrm{\mu A}, & 1\ \mathrm{ms}\le t<4\ \mathrm{ms},\\
0, & t\ge 4\ \mathrm{ms}.
\end{cases}
$$
Use the zero-state response. The indicated current $i_o$ flows through the $5\ \Omega$ resistor toward the inductor, and $v_o$ is the inductor voltage.

(a) Use the convolution integral to find $i_o(t)$.  
(b) Use the convolution integral to find $v_o(t)$.  
(c) Check that your expressions for $v_o$ and $i_o$ are consistent by evaluating both at $1\ \mathrm{ms}^{-}$, $1\ \mathrm{ms}^{+}$, $4\ \mathrm{ms}^{-}$ and $4\ \mathrm{ms}^{+}$.

Source: Nilsson & Riedel, *Electric Circuits*, 12th ed., Chapter 13, Problem 13.72(a)–(c) and Fig. P13.72, printed p. 532 (PDF p. 558).

<details><summary>Solution</summary>

1. **Reduce the circuit.** The Norton input becomes $20i_g$ in series with $20\,\Omega$. The total resistance is $25\,\Omega$ and the time constant is $1\,\mathrm{ms}$.

   $$\frac{I_o(s)}{I_g(s)}=\frac{20}{25+0.025s}$$
2. **Write the input as steps.** The source jumps by $+10$, then $-15$, then $+5$ in microamps. Let $E_a=e^{-1000(t-a)}u(t-a)$ and $G_a=u(t-a)-E_a$, with $a$ in seconds.
3. **Convolve for current.** The impulse response from source current to inductor current is $800e^{-1000t}u(t)$. Its integral gives $0.8G_0$, so each step adds a delayed copy.

   $$i_o=8G_0-12G_{0.001}+4G_{0.004}\quad(\mu\mathrm A)$$
4. **Find voltage.** Each $G_a$ starts at zero, so differentiating it gives $1000E_a$ with no impulse term. Equivalently, convolve the input steps with the voltage impulse response $20\delta(t)-20000e^{-1000t}u(t)$.

   $$v_o=0.025i_o'=200E_0-300E_{0.001}+100E_{0.004}\quad(\mu\mathrm V)$$
5. **Check at 1 ms.** The current on both sides is $8(1-e^{-1})$ µA. The voltage changes from $200e^{-1}$ to $200e^{-1}-300$ µV.
6. **Check at 4 ms.** The current on both sides is $8(1-e^{-4})-12(1-e^{-3})$ µA. The voltage changes from $200e^{-4}-300e^{-3}$ to that value plus $100$ µV.

**Answer:** The inductor current stays continuous at both switching times. Its voltage jumps by $-300$ µV at $1$ ms and $+100$ µV at $4$ ms.

</details>

### Week 10 practice · Linear systems

**Problem: W10 Practice 1 · Two decaying modes with initial values** (introductory)

Solve the following system using matrices and determine the solution satisfying the given initial conditions:

$$
\frac{dx}{dt}+5x-4y=0,\qquad
\frac{dy}{dt}-x+2y=0,\qquad
x(0)=3,\qquad y(0)=-2.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, A Exercise 1(a), printed p. 528 (PDF p. 548).

<details><summary>Solution</summary>

1. **Isolate the derivatives.** The two rows follow from $x'=-5x+4y$ and $y'=x-2y$.

   $$A=\begin{pmatrix}-5&4\\1&-2\end{pmatrix}$$
2. **Find eigenvalues.** The determinant is $(\lambda+5)(\lambda+2)-4$.

   $$(\lambda+6)(\lambda+1)=0$$
3. **Find the directions.** The second row gives $v_x=(2+\lambda)v_y$. Choose $v_y=1$.

   $$v_{-6}=\binom{-4}{1},\qquad v_{-1}=\binom{1}{1}$$
4. **Use the starting state.** At zero, solve the two equations for $(3,-2)^T$.

   $$-4c_1+c_2=3,\qquad c_1+c_2=-2$$
5. **Read both coordinates.** The equations give $c_1=c_2=-1$.

**Answer:** $x=4e^{-6t}-e^{-t}$ and $y=-e^{-6t}-e^{-t}$.

</details>

**Problem: W10 Practice 2 · One constant mode and one exponential mode** (introductory)

Solve the following system using matrices:

$$
\frac{dx}{dt}+3y-2x=0,\qquad
\frac{dy}{dt}-2x+3y=0.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, A Exercise 1(c), printed p. 528 (PDF p. 548).

<details><summary>Solution</summary>

$A=\begin{pmatrix}2&-3\\2&-3\end{pmatrix}$. The eigenvalues $0,-1$ give $X=c_1(3,2)^T+c_2e^{-t}(1,1)^T$.

**Answer:** 

</details>

**Problem: W10 Practice 3 · A complex pair with integer frequency** (intermediate)

Solve the following system using matrices:

$$
\frac{dx}{dt}+x-5y=0,\qquad
\frac{dy}{dt}+4x+5y=0.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, A Exercise 1(b), printed p. 528 (PDF p. 548).

<details><summary>Solution</summary>

1. **Build the matrix.** Move every term without a derivative to the right.

   $$A=\begin{pmatrix}-1&5\\-4&-5\end{pmatrix}$$
2. **Find the pair.** The characteristic polynomial is $\lambda^2+6\lambda+25$.

   $$\lambda=-3\pm4j$$
3. **Find one eigenvector.** For $\lambda=-3+4j$, the first row gives $5v_y=(-2+4j)v_x$. Pick $v_x=5$.

   $$v=\binom5{-2+4j}$$
4. **Build two real modes.** Multiply the vector by $e^{-3t}(\cos4t+j\sin4t)$ and read the real and imaginary parts.

   $$X_1=e^{-3t}\binom{5\cos4t}{-2\cos4t-4\sin4t}$$
5. **Write the second mode.** Use the imaginary coefficients for this one.

   $$X_2=e^{-3t}\binom{5\sin4t}{-2\sin4t+4\cos4t}$$

**Answer:** $X=c_1X_1+c_2X_2$.

</details>

**Problem: W10 Practice 4 · Coupled derivatives before the eigenvalue calculation** (intermediate)

Show how to solve the following system directly using matrices:

$$
2\frac{dx}{dt}+\frac{dy}{dt}-2x-7y=0,
$$

$$
3\frac{dx}{dt}+2\frac{dy}{dt}-2x-8y=0.
$$

Hint: Write the system in matrix form and use an exponential trial solution.

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, B Exercise 6(a), printed p. 529 (PDF p. 549); referenced system: Chapter 10, §9.1, Eq. (9), printed p. 493 (PDF p. 513).

<details><summary>Solution</summary>

Write $MX'=NX$ and multiply by $M^{-1}$. You get $A=\begin{pmatrix}2&6\\-2&-5\end{pmatrix}$ with eigenvalues $-2,-1$. Thus $X=c_1e^{-2t}(-3,2)^T+c_2e^{-t}(-2,1)^T$.

**Answer:** 

</details>

**Problem: W10 Practice 5 · Distinct irrational modes with initial values** (advanced)

Solve the following system using matrices and determine the solution satisfying the given initial conditions:

$$
\frac{dx}{dt}+3x-6y=0,\qquad
\frac{dy}{dt}=x-3y,\qquad
x(0)=0,\qquad y(0)=2.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, A Exercise 1(d), printed p. 528 (PDF p. 548).

<details><summary>Solution</summary>

$A=-3I+\begin{pmatrix}0&6\\1&0\end{pmatrix}$ has eigenvalues $-3\pm\sqrt6$. Combining modes to get $(0,2)^T$ gives $x=2\sqrt6\,e^{-3t}\sinh(\sqrt6 t)$ and $y=2e^{-3t}\cosh(\sqrt6 t)$.

**Answer:** 

</details>

**Problem: W10 Practice 6 · A complex pair hidden by large coefficients** (advanced)

Solve the following system using matrices:

$$
\frac{dx}{dt}=-12x-7y,\qquad
\frac{dy}{dt}=19x+11y.
$$

Source: Spiegel, *Applied Differential Equations*, Chapter 11, Sections 2–6, A Exercise 1(f), printed p. 528 (PDF p. 548).

<details><summary>Solution</summary>

With the given $A$, trace $=-1$ and determinant $=1$. Write $B=A+\tfrac12 I$ and $\omega=\sqrt3/2$. Then $X=e^{-t/2}[\cos(\omega t)I+\sin(\omega t)B/\omega]X_0$ for any starting vector $X_0$. The shifted matrix satisfies $B^2=-\omega^2 I$.

**Answer:** 

</details>

### Week 11 practice · Phase portraits and variation of parameters

**Problem: W11 Practice 1 · A second-order initial value problem** (introductory)

Find the solution satisfying the given conditions:

$$
y''-3y'+2y=0,\qquad y(0)=-1,\qquad y'(0)=0.
$$

Here primes denote differentiation with respect to $t$.

**Course follow-up:** Set $x_1=y$ and $x_2=y'$. Write the corresponding system $x'=Ax$, find its eigenvalues and eigenvectors, classify the origin, and sketch its phase portrait with arrows showing increasing time. Include the trajectory through the given initial state.

Source: Spiegel, *Applied Differential Equations*, Chapter 4, §3.1, A Exercise 2(b), printed p. 175 (PDF p. 195). The phase-plane follow-up is added for this course.

<details><summary>Solution</summary>

The modes are $e^t,e^{2t}$ and the IVP gives $y=-2e^t+e^{2t}$. For $X=(y,y')^T$, $A=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$ has $1,2$ with eigenvectors $(1,1)^T,(1,2)^T$. The origin is an unstable node. Draw arrows outward along both invariant lines. The given trajectory is $X=-2e^t(1,1)^T+e^{2t}(1,2)^T$. It leaves the origin along the negative $(1,1)$ direction as time runs from $-\infty$ and later bends toward $(1,2)$.

**Answer:** 

</details>

**Problem: W11 Practice 2 · Variation of parameters with exponential forcing** (introductory)

Use variation of parameters to find the general solution of

$$
y''-y=e^x,
$$

where primes denote differentiation with respect to $x$.

Source: Spiegel, *Applied Differential Equations*, Chapter 4, §4.5, A Exercise 4, printed p. 203 (PDF p. 223).

<details><summary>Solution</summary>

1. **Find the modes.** The equation is normalized and its homogeneous roots are $1,-1$.

   $$y_1=e^x,\qquad y_2=e^{-x}$$
2. **Compute W.** Use the derivatives $e^x$ and $-e^{-x}$.

   $$W=e^x(-e^{-x})-e^xe^{-x}=-2$$
3. **Find the slopes.** The forcing is $f=e^x$.

   $$u_1'=\tfrac12,\qquad u_2'=-\tfrac12e^{2x}$$
4. **Integrate and combine.** Take $u_1=x/2$, $u_2=-e^{2x}/4$. The second product is $-e^x/4$, which can be absorbed into $c_1e^x$.

   $$y_p=\tfrac12 xe^x-\tfrac14e^x$$
5. **Check.** For $xe^x/2$, the second derivative minus the original function is $e^x$.

**Answer:** $y=c_1e^x+c_2e^{-x}+\tfrac12xe^x$.

</details>

**Problem: W11 Practice 3 · A coupled homogeneous system** (intermediate)

Find the general solution of the system

$$
\frac{dx}{dt}=x+y,\qquad \frac{dy}{dt}=x-y.
$$

**Course follow-up:** Find the eigenvalues and eigenvectors, classify the origin, and sketch the phase portrait in the $(x,y)$ plane. Show the invariant lines and arrows indicating increasing time.

Source: Spiegel, *Applied Differential Equations*, Chapter 10, §3, A Exercise 1(c), printed p. 444 (PDF p. 464). The phase-plane follow-up is added for this course.

<details><summary>Solution</summary>

1. **Find the eigenvalues.** $A$ has rows $(1,1)$ and $(1,-1)$. The determinant of $A-\lambda I$ is $\lambda^2-2$.

   $$\lambda_\pm=\pm\sqrt2$$
2. **Find each direction.** The first row says $v_y=(\lambda-1)v_x$. Pick $v_x=1$.

   $$v_\pm=\binom{1}{\pm\sqrt2-1}$$
3. **Sketch the saddle.** Draw the two lines along $v_\pm$. The negative mode points in, the positive one points out. In the regions between them, draw curves bending toward the outgoing line in forward time.

**Answer:** $X=c_+e^{\sqrt2t}v_++c_-e^{-\sqrt2t}v_-$. The origin is a saddle.

</details>

**Problem: W11 Practice 4 · Variation of parameters with trigonometric forcing** (intermediate)

Use variation of parameters to find the general solution of

$$
y''+y=\sec x,
$$

where primes denote differentiation with respect to $x$. Work on an interval on which the forcing is continuous.

Source: Spiegel, *Applied Differential Equations*, Chapter 4, §4.5, A Exercise 2, printed p. 203 (PDF p. 223).

<details><summary>Solution</summary>

$y_1=\cos x,y_2=\sin x,W=1$. Integrate $u_1'=-\tan x$ and $u_2'=1$. Thus $y=c_1\cos x+c_2\sin x+\cos x\ln|\cos x|+x\sin x$ on any interval where $\cos x\ne0$.

**Answer:** 

</details>

**Problem: W11 Practice 5 · Coupled derivatives in a homogeneous system** (advanced)

Find the general solution of

$$
x'+x+2y'+3y=0,
$$

$$
x'-2x+5y'=0,
$$

where primes denote differentiation with respect to $t$.

**Course follow-up:** First write the system as $z'=Az$, with $z=(x,y)^T$. Find its eigenvalues, classify the origin, and sketch the phase portrait. State the direction of rotation and show arrows indicating increasing time.

Source: Spiegel, *Applied Differential Equations*, Chapter 10, §9, A Exercise 1(g), printed p. 499 (PDF p. 519). The phase-plane follow-up is added for this course.

<details><summary>Solution</summary>

Isolate the derivatives to get $A=\begin{pmatrix}-3&-5\\1&1\end{pmatrix}$ and $\lambda=-1\pm j$. With $B=A+I$, $X=e^{-t}(\cos t\,I+\sin t\,B)X_0$. It is a spiral sink. At $(1,0)$ the vertical component is $+1$, so the rotation is counterclockwise.

**Answer:** 

</details>

**Problem: W11 Practice 6 · Variation of parameters with two forcing terms** (advanced)

Use variation of parameters to find the general solution of

$$
y''+3y'+2y=3e^{-2x}+x,
$$

where primes denote differentiation with respect to $x$.

Source: Spiegel, *Applied Differential Equations*, Chapter 4, §4.5, A Exercise 5, printed p. 203 (PDF p. 223).

<details><summary>Solution</summary>

Choose $y_1=e^{-x},y_2=e^{-2x}$ so $W=-e^{-3x}$. With $f=3e^{-2x}+x$, $u_1'=e^xf$ and $u_2'=-e^{2x}f$. Integrate, combine $u_1y_1+u_2y_2$, and absorb homogeneous terms to get $y=c_1e^{-x}+c_2e^{-2x}-3xe^{-2x}+x/2-3/4$.

**Answer:** 

</details>

## Final run · Pick the method, then solve

For each problem, write the method and your first equation before doing the algebra. Work from a blank page, then open the solution to check your setup and final answer.

**Problem: Final run · An equation written with differentials** (intermediate)

Solve $y^3\,dt+y^2(3+3t-y)\,dy=0$. This is the equation after multiplication by $\mu=y^2$.

<details><summary>Solution</summary>

1. **Test.** Read $M=y^3$ and $N=y^2(3+3t-y)$.

   $$M_y=3y^2=N_t$$
2. **Integrate M in t.** Treat $y$ as a constant for this integral.

   $$U=ty^3+h(y)$$
3. **Match N.** Differentiate $U$ in $y$. The terms $3ty^2$ cancel.

   $$h'=3y^2-y^3\quad\Rightarrow\quad h=y^3-y^4/4$$
4. **Set U equal to C.** The equation describes a level curve. The horizontal solution $y=0$ satisfies the ODE as well.

**Answer:** $ty^3+y^3-y^4/4=C$.

</details>

**Problem: Final run · An equation with two endpoints** (intermediate)

Solve $y''+y=6\cos^2t$ with $y(0)=y(\pi/2)=0$. Use $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.

<details><summary>Solution</summary>

1. **Rewrite the right side.** Use the double-angle identity for the squared cosine.

   $$6\cos^2t=3+3\cos2t$$
2. **Find the particular part.** Substitute the given trial into $y_p''+y_p$ and match the constant, cosine and sine terms.

   $$A-3B\cos2t-3D\sin2t=3+3\cos2t$$
3. **Combine.** The match gives $A=3,\ B=-1,\ D=0$. Use the order of constants in the given $y_c$.

   $$y=3-\cos2t+c_1\sin t+c_2\cos t$$
4. **Use both endpoints.** At zero the cosine terms give $2+c_2$. At $\pi/2$, $\cos2t=-1$ and $\sin t=1$ give $4+c_1$.

   $$2+c_2=0,\qquad 4+c_1=0$$

**Answer:** $y=3-\cos2t-4\sin t-2\cos t$.

</details>

**Problem: Final run · A forced equation with starting values** (intermediate)

Use Laplace transforms to solve $y''+y=3\cos2t+3$, with $y(0)=0$ and $y'(0)=-4$.

<details><summary>Solution</summary>

1. **Transform.** Subtracting the initial slope $-4$ gives $+4$ on the left.

   $$(s^2Y+4)+Y=\frac{3s}{s^2+4}+\frac3s$$
2. **Collect and split.** Move the $4$ to the right and divide by $s^2+1$. Split the terms as in the displayed expression.

   $$Y=\frac3s-\frac{s}{s^2+4}-\frac{2s}{s^2+1}-\frac4{s^2+1}$$
3. **Invert.** The last term inverts to $-4\sin t$. The first three give a constant and two cosines.
4. **Check.** The value at zero is $3-1-2=0$. The sine term contributes the entire initial slope, $-4$.

**Answer:** $y=3-\cos2t-2\cos t-4\sin t$.

</details>

**Problem: Final run · A staircase and a ramp** (intermediate)

Let $v(t)=u(t)+u(t-2)-2u(t-5)$ and $h(t)=t[u(t)-u(t-2)]$.

**(a)** Find energy and average power of each signal. **(b)** Compute $v*h$. The tutorial hint is to differentiate $v$.

<details><summary>Solution</summary>

1. **Energy of v.** The staircase is $1$ for two seconds, then $2$ for three seconds.

   $$E_v=1^2(2)+2^2(3)=14$$
2. **Energy of h.** Only $0\le t<2$ contributes. Both energies are finite, so both average powers are zero.

   $$E_h=\int_0^2 t^2\,dt=\frac83$$
3. **Integrate h once.** This gives the response to a unit step. It stays constant after the ramp ends.

   $$G(t)=\begin{cases}0&t<0\\t^2/2&0\le t<2\\2&t\ge2\end{cases}$$
4. **Apply the staircase jumps.** The jumps of $v$ are $+1,+1,-2$ at $0,2,5$. In the tutorial hint, these are the three impulse weights of $v'$.

   $$(v*h)(t)=G(t)+G(t-2)-2G(t-5)$$
5. **Read the breakpoints.** Each delayed copy changes at its start and again two seconds later. Sort the times to read the pieces.

   $$0,\ 2,\ 4,\ 5,\ 7$$
6. **Write the pieces.** Outside $0\le t<7$ the output is zero. At each breakpoint, the neighboring expressions meet.

   $$(v*h)(t)=\begin{cases}t^2/2&0\le t<2\\2+(t-2)^2/2&2\le t<4\\4&4\le t<5\\4-(t-5)^2&5\le t<7\\0&\text{elsewhere}\end{cases}$$

**Answer:** $E_v=14,\ E_h=8/3,\ P_v=P_h=0$. The convolution is $G(t)+G(t-2)-2G(t-5)$.

</details>

**Problem: Final run · Sketch the motion in the phase plane** (intermediate)

Use $x_1=y,\ x_2=y'$ for $y''+y'+y=0$. Find $A$, its eigenvalues, and sketch the phase portrait.

<details><summary>Solution</summary>

1. **Build the matrix.** Use $x_1'=x_2$ and $x_2'=-x_1-x_2$.

   $$A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$$
2. **Find the pair.** Solve $\lambda^2+\lambda+1=0$. The real part is negative.

   $$\lambda=\frac{-1\pm j\sqrt3}{2}$$
3. **Test an arrow.** At the right-hand axis, the vertical rate is negative.

   $$A\binom{1}{0}=\binom{0}{-1}$$
4. **Sketch.** Draw curves circling the origin clockwise and getting closer each turn.

**Answer:** The origin is a clockwise spiral sink.

</details>

**Problem: Final run · Use changing multipliers** (introductory)

Use variation of parameters to find the general solution of

$$
y''-y=e^x,
$$

where primes denote differentiation with respect to $x$.

Source: Spiegel, *Applied Differential Equations*, Chapter 4, §4.5, A Exercise 4, printed p. 203 (PDF p. 223).

<details><summary>Solution</summary>

1. **Find the modes.** The equation is normalized and its homogeneous roots are $1,-1$.

   $$y_1=e^x,\qquad y_2=e^{-x}$$
2. **Compute W.** Use the derivatives $e^x$ and $-e^{-x}$.

   $$W=e^x(-e^{-x})-e^xe^{-x}=-2$$
3. **Find the slopes.** The forcing is $f=e^x$.

   $$u_1'=\tfrac12,\qquad u_2'=-\tfrac12e^{2x}$$
4. **Integrate and combine.** Take $u_1=x/2$, $u_2=-e^{2x}/4$. The second product is $-e^x/4$, which can be absorbed into $c_1e^x$.

   $$y_p=\tfrac12 xe^x-\tfrac14e^x$$
5. **Check.** For $xe^x/2$, the second derivative minus the original function is $e^x$.

**Answer:** $y=c_1e^x+c_2e^{-x}+\tfrac12xe^x$.

</details>

## Tutorials · Complete review set

Redo the professor’s ten tutorial problems from a blank page. They are grouped here in tutorial order for review. Open each solution after you write the setup and work through the problem.

### Tutorials T1–T2 · RC and RL switching

**Problem: ★ Pre-tutorial 1 · RL natural response and sketch** (intermediate)

The switch opens after a long time. The remaining RL loop has $L=8\,\mathrm{mH}$, $R=4\,\Omega$ and $i_L(0^+)=4\,\mathrm A$ in the decay-current direction. Find and sketch $i_L(t)$ for $t\ge0$.

<details><summary>Solution</summary>

1. **Carry across.** Inductor current stays continuous. Use the supplied starting value $4\,\mathrm A$.
2. **Write the after-switch equation.** The inductor discharges through the resistor, so the final current is zero.

   $$0.008i_L'+4i_L=0$$
3. **Find the time constant.** Use seconds with the coefficient $500$ in the exponential.

   $$\tau=\frac{L}{R}=0.002\,\mathrm s$$
4. **Sketch.** Start at $4$, mark $4/e$ at $2$ ms, and draw a smooth exponential towards zero.

**Answer:** $i_L(t)=4e^{-500t}\,\mathrm A$ for $t\ge0$.

</details>

**Problem: ★ Pre-tutorial 2 · What jumps in an RC circuit?** (intermediate)

A switch connects a capacitor with $v_C(0^-)=0$ to a $2\,\mathrm A$ current source in parallel with a $1\,\mathrm{k}\Omega$ resistor. Find $i_C(0^-)$ and $i_C(0^+)$ in the passive direction. Which quantity jumps?

<details><summary>Solution</summary>

1. **Before.** The isolated capacitor has no current, so $i_C(0^-)=0$.
2. **Carry across.** The capacitor voltage stays at zero at the switch. The resistor has the same voltage.

   $$i_R(0^+)=\frac{v_C(0^+)}R=0$$
3. **Apply KCL.** The entire source current initially goes into the capacitor.

   $$i_C(0^+)=2-i_R(0^+)=2\,\mathrm A$$

**Answer:** $i_C(0^-)=0$, $i_C(0^+)=2\,\mathrm A$. The current jumps and the voltage stays continuous.

</details>

### Tutorials T3–T4 · Separation and exactness

**Problem: ★ Pre-tutorial 3 · Three first-order equations** (intermediate)

Solve all three.

**(a)** $y'=-t/y$, with $y(1)=2$.

**(b)** $3t(y^2+1)\,dt+y(t^2+2)\,dy=0$.

**(c)** $y'=8ty+3y$.

<details><summary>Solution</summary>

1. **Part a · Separate and integrate.** Move $y$ to the left. One constant absorbs the factor of two.

   $$y\,dy=-t\,dt\quad\Rightarrow\quad y^2+t^2=C$$
2. **Part a · Use the point.** $4+1=5$ and $y>0$ at the point. On this branch, the ODE is defined while $y>0$.

   $$y=\sqrt{5-t^2},\quad -\sqrt5<t<\sqrt5$$
3. **Part b · Divide.** The factors $t^2+2$ and $y^2+1$ are strictly positive.

   $$\frac{3t}{t^2+2}\,dt+\frac{y}{y^2+1}\,dy=0$$
4. **Part b · Integrate.** Each numerator is a multiple of its denominator's derivative. Multiply by two and exponentiate.

   $$3\ln(t^2+2)+\ln(y^2+1)=C_0$$
5. **Part c · Factor and separate.** For $y\ne0$, divide by $y$ and integrate. The final family also includes $y=0$.

   $$\ln|y|=4t^2+3t+C_0$$
6. **Part c · Integrating factor route.** Move $(8t+3)y$ to the left. The derivative of $\mu y$ is zero, so $\mu y=C$.

   $$\mu=e^{-4t^2-3t}$$

**Answer:** (a) $y=\sqrt{5-t^2}$. (b) $(t^2+2)^3(y^2+1)=C$, $C>0$. (c) $y=Ce^{4t^2+3t}$.

</details>

**Problem: ★ Pre-tutorial 4 · Finish the exact equation from lecture** (intermediate)

Solve $y^3\,dt+y^2(3+3t-y)\,dy=0$. This is the equation after multiplication by $\mu=y^2$.

<details><summary>Solution</summary>

1. **Test.** Read $M=y^3$ and $N=y^2(3+3t-y)$.

   $$M_y=3y^2=N_t$$
2. **Integrate M in t.** Treat $y$ as a constant for this integral.

   $$U=ty^3+h(y)$$
3. **Match N.** Differentiate $U$ in $y$. The terms $3ty^2$ cancel.

   $$h'=3y^2-y^3\quad\Rightarrow\quad h=y^3-y^4/4$$
4. **Set U equal to C.** The equation describes a level curve. The horizontal solution $y=0$ satisfies the ODE as well.

**Answer:** $ty^3+y^3-y^4/4=C$.

</details>

### Tutorials T5–T7 · One ODE, different asks

**Problem: ★ Pre-tutorial 5 · Two endpoint conditions and a trig square** (intermediate)

Solve $y''+y=6\cos^2t$ with $y(0)=y(\pi/2)=0$. Use $y_c=c_1\sin t+c_2\cos t$ and $y_p=A+B\cos2t+D\sin2t$.

<details><summary>Solution</summary>

1. **Rewrite the right side.** Use the double-angle identity for the squared cosine.

   $$6\cos^2t=3+3\cos2t$$
2. **Find the particular part.** Substitute the given trial into $y_p''+y_p$ and match the constant, cosine and sine terms.

   $$A-3B\cos2t-3D\sin2t=3+3\cos2t$$
3. **Combine.** The match gives $A=3,\ B=-1,\ D=0$. Use the order of constants in the given $y_c$.

   $$y=3-\cos2t+c_1\sin t+c_2\cos t$$
4. **Use both endpoints.** At zero the cosine terms give $2+c_2$. At $\pi/2$, $\cos2t=-1$ and $\sin t=1$ give $4+c_1$.

   $$2+c_2=0,\qquad 4+c_1=0$$

**Answer:** $y=3-\cos2t-4\sin t-2\cos t$.

</details>

**Problem: ★ Pre-tutorial 6 · Find a particular solution with Laplace** (intermediate)

Use the Laplace transform to find a particular solution to $y''+y=3\cos2t+3$. No initial values are specified.

<details><summary>Solution</summary>

1. **Choose starting values.** The question wants one particular solution, so zero values make the algebra simpler.
2. **Transform.** The second derivative contributes $s^2Y$ and the constant contributes $3/s$.

   $$(s^2+1)Y=\frac{3s}{s^2+4}+\frac3s$$
3. **Split and invert.** Match constant and cosine transform pairs.

   $$Y=\frac3s-\frac{s}{s^2+4}-\frac{2s}{s^2+1}$$

**Answer:** $y_p=3-\cos2t-2\cos t$. Dropping $-2\cos t$ also gives a particular solution because $\cos t$ solves the homogeneous equation.

</details>

**Problem: ★ Pre-tutorial 7 · Same ODE, now with initial data** (intermediate)

Use Laplace transforms to solve $y''+y=3\cos2t+3$, with $y(0)=0$ and $y'(0)=-4$.

<details><summary>Solution</summary>

1. **Transform.** Subtracting the initial slope $-4$ gives $+4$ on the left.

   $$(s^2Y+4)+Y=\frac{3s}{s^2+4}+\frac3s$$
2. **Collect and split.** Move the $4$ to the right and divide by $s^2+1$. Split the terms as in the displayed expression.

   $$Y=\frac3s-\frac{s}{s^2+4}-\frac{2s}{s^2+1}-\frac4{s^2+1}$$
3. **Invert.** The last term inverts to $-4\sin t$. The first three give a constant and two cosines.
4. **Check.** The value at zero is $3-1-2=0$. The sine term contributes the entire initial slope, $-4$.

**Answer:** $y=3-\cos2t-2\cos t-4\sin t$.

</details>

### Tutorials T8 · Energy and convolution

**Problem: ★ Pre-tutorial 8 · Energy, average power and the staircase convolution** (intermediate)

Let $v(t)=u(t)+u(t-2)-2u(t-5)$ and $h(t)=t[u(t)-u(t-2)]$.

**(a)** Find energy and average power of each signal. **(b)** Compute $v*h$. The tutorial hint is to differentiate $v$.

<details><summary>Solution</summary>

1. **Energy of v.** The staircase is $1$ for two seconds, then $2$ for three seconds.

   $$E_v=1^2(2)+2^2(3)=14$$
2. **Energy of h.** Only $0\le t<2$ contributes. Both energies are finite, so both average powers are zero.

   $$E_h=\int_0^2 t^2\,dt=\frac83$$
3. **Integrate h once.** This gives the response to a unit step. It stays constant after the ramp ends.

   $$G(t)=\begin{cases}0&t<0\\t^2/2&0\le t<2\\2&t\ge2\end{cases}$$
4. **Apply the staircase jumps.** The jumps of $v$ are $+1,+1,-2$ at $0,2,5$. In the tutorial hint, these are the three impulse weights of $v'$.

   $$(v*h)(t)=G(t)+G(t-2)-2G(t-5)$$
5. **Read the breakpoints.** Each delayed copy changes at its start and again two seconds later. Sort the times to read the pieces.

   $$0,\ 2,\ 4,\ 5,\ 7$$
6. **Write the pieces.** Outside $0\le t<7$ the output is zero. At each breakpoint, the neighboring expressions meet.

   $$(v*h)(t)=\begin{cases}t^2/2&0\le t<2\\2+(t-2)^2/2&2\le t<4\\4&4\le t<5\\4-(t-5)^2&5\le t<7\\0&\text{elsewhere}\end{cases}$$

**Answer:** $E_v=14,\ E_h=8/3,\ P_v=P_h=0$. The convolution is $G(t)+G(t-2)-2G(t-5)$.

</details>

### Tutorials T9–T10 · Build the system and sketch it

**Problem: ★ Pre-tutorial 9 · State variables and two real modes** (intermediate)

For $y''+7y'+12y=0$, take $x_1=y$ and $x_2=y'$. Find $A$ in $X'=AX$ and solve the system.

<details><summary>Solution</summary>

1. **Build the matrix.** Read the two rows from $x_1'=x_2$ and $x_2'=-12x_1-7x_2$.

   $$A=\begin{pmatrix}0&1\\-12&-7\end{pmatrix}$$
2. **Find eigenvalues.** The determinant factors.

   $$\lambda^2+7\lambda+12=(\lambda+3)(\lambda+4)=0$$
3. **Find directions.** The first row of the eigenvector equation gives the second entry as $\lambda$ times the first.

   $$v_{-3}=\binom{1}{-3},\qquad v_{-4}=\binom{1}{-4}$$
4. **Assemble.** Multiply each vector by its exponential and a free constant. Both modes decay.

**Answer:** $X=c_1e^{-3t}(1,-3)^T+c_2e^{-4t}(1,-4)^T$.

</details>

**Problem: ★ Pre-tutorial 10 · Find the complex pair and sketch the spiral** (intermediate)

Use $x_1=y,\ x_2=y'$ for $y''+y'+y=0$. Find $A$, its eigenvalues, and sketch the phase portrait.

<details><summary>Solution</summary>

1. **Build the matrix.** Use $x_1'=x_2$ and $x_2'=-x_1-x_2$.

   $$A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$$
2. **Find the pair.** Solve $\lambda^2+\lambda+1=0$. The real part is negative.

   $$\lambda=\frac{-1\pm j\sqrt3}{2}$$
3. **Test an arrow.** At the right-hand axis, the vertical rate is negative.

   $$A\binom{1}{0}=\binom{0}{-1}$$
4. **Sketch.** Draw curves circling the origin clockwise and getting closer each turn.

**Answer:** The origin is a clockwise spiral sink.

</details>
