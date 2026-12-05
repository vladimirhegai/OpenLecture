# Linear Systems and Phase Portraits — Today and Later

[Open the interactive study note](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/7cfc9321-0dbd-440b-be55-89e8e373e4e2)

<a name="today"></a>

## Today · Foundations

In $y'=-2y$, one number tells you how fast $y$ changes. In $X'=AX$, two numbers describe the state and $A$ tells you how both change. On the final, the same matrix can lead to several different asks.

| If the question asks you to… | What to write on paper |
|---|---|
| Express an ODE as a first-order system | [A](#a) Write the state, its two derivatives, the matrix, and any input or initial data. |
| Find eigenvalues and eigenvectors | [B](#b) Write the characteristic equation, then solve one vector equation per root. |
| Find a general solution or solve an IVP | [C](#c) Write two independent modes. Use both entries of the start for an IVP. |
| Classify or sketch the origin | [D](#d) Find the eigenvalue type. Add the eigenvector arrows or show a test arrow for rotation. |
| Handle complex, repeated or zero roots | [E](#e) Pick the right second mode or identify the equilibrium line. |
| Find a particular solution by variation of parameters | [F](#f) Normalize, find the homogeneous modes and integrate the weights. |
| Approximate a value using a step size | [H](#h) Write the update for the named method and show the first step. |

Today, work through A–D and finish with the exit check. Aim to do one problem per section on paper, then use the extra problems where you get stuck. ★ marks a lecture or pre-tutorial problem. [Later](#later) has the remaining methods, the Weeks 9–12 checklist and a [timed final run](#i).

<a name="a"></a>

### A · Write the state and the matrix

The **state** $X=(x_1,x_2)^T$ is a column holding the two values at one instant. If the original unknown is $y$, take $x_1=y$ and $x_2=y'$. Knowing position and velocity lets you start the ODE.

$$y''+ay'+by=f(t)$$

$$X'=\begin{pmatrix}0&1\\-b&-a\end{pmatrix}X+\binom{0}{f(t)}$$

The first row says $x_1'=x_2$. The second row comes from isolating $y''$. Put the starting values for $y$ and $y'$ in the same order as the state.

**Example: Example 1 · ★ Week 10 lecture · Set up a forced equation**

Write $2y''+3y'-2y=te^{-2t}$ as $X'=AX+g(t)$, with starting values $y=0$ and $y'=-2$ at time zero.

1. **Isolate the highest derivative.** Divide every term by $2$.

   $$y''=y-\tfrac32 y'+\tfrac12 te^{-2t}$$
2. **Build the two rows.** $x_1'=x_2$. In $x_2'=y''$, the coefficients on $x_1,x_2$ are $1,-3/2$.

   $$A=\begin{pmatrix}0&1\\1&-3/2\end{pmatrix}$$
3. **Carry the input and starting point.** The input enters the second equation, where we isolated $y''$.

   $$g(t)=\binom{0}{te^{-2t}/2},\qquad X(0)=\binom{0}{-2}$$

**Answer:** $X'=AX+g(t)$ with the matrix, input and starting state above.

**Problem: Try it A · Move the terms before reading the rows** (introductory)

Write $x'+3x=2y$ and $y'-x=-4y+e^t$ as $X'=AX+g(t)$ with $X=(x,y)^T$. What part is homogeneous?

<details><summary>Solution</summary>

1. **Isolate both derivatives.** Keep the columns in $x,y$ order.

   $$\begin{gathered}x'=-3x+2y \\ y'=x-4y+e^t\end{gathered}$$
2. **Split the matrix and the input.** The homogeneous system keeps the terms that depend on the state.

**Answer:** $A=\begin{pmatrix}-3&2\\1&-4\end{pmatrix}$, $g(t)=\binom{0}{e^t}$. The homogeneous system is $X'=AX$.

</details>

**Problem: Extra A · Read the scalar ODE back from a system** (introductory)

You are given $X'=\begin{pmatrix}0&1\\-6&-5\end{pmatrix}X+\binom{0}{3\cos t}$ and $X(1)=(2,-3)^T$. Find the scalar IVP for $y=x_1$.

<details><summary>Solution</summary>

1. **Read the first row.** $x_1'=x_2$, so $x_2=y'$ and $x_2'=y''$.
2. **Read the second row.** Substitute $y$ and $y'$, then move them to the left. Both initial values are at time $1$.

**Answer:** $y''+5y'+6y=3\cos t$, with $y(1)=2$ and $y'(1)=-3$.

</details>

<a name="b"></a>

### B · Find eigenvalues and eigenvectors

Try starting on a line through the origin. If $Av=\lambda v$, then the velocity at any point on that line stays along the line. The nonzero vector $v$ gives the direction. The number $\lambda$ gives the growth or decay rate.

$$Av=\lambda v \quad\Rightarrow\quad X(t)=e^{\lambda t}v$$

Why the exponential works. Differentiating it multiplies it by $\lambda$, exactly what $A$ does to $v$. Each such solution is called a **mode**.

The second row comes from $x_2'=2x_1-x_2$.

$$
A=\begin{pmatrix}0&1\\2&-1\end{pmatrix}
$$

Subtract $\lambda$ from each diagonal entry. The determinant must vanish for a nonzero vector to solve $(A-\lambda I)v=0$.

$$
\det{(A-\lambda I)}=\lambda^2+\lambda-2
$$

Factor the quadratic to get the two rates.

$$
(\lambda-1)(\lambda+2)=0\quad\Rightarrow\quad{\lambda=1,-2}
$$

Use the first row of $(A-\lambda I)v=0$. Choose $v_1=1$ here, then the row says $v_2=\lambda$.

$$
{-\lambda v_1+v_2=0}
$$

Check the two vectors by multiplying each one by $A$.

$$
{v_+=\binom{1}{1},\quad v_-=\binom{1}{-2}}
$$

The scale of an eigenvector is free. If a row forces $v_1=0$, choose a nonzero value for the other entry and check both rows. For a $2\times2$ matrix, the two roots should add to the trace (sum of diagonal entries) and multiply to the determinant.

<details><summary>A 2×2 shortcut when you want the roots fast</summary>

For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, write $\lambda^2-(a+d)\lambda+(ad-bc)=0$. For example, $A=\begin{pmatrix}-4&2\\3&1\end{pmatrix}$ has trace $-3$ and determinant $-10$, so the polynomial is $\lambda^2+3\lambda-10=(\lambda+5)(\lambda-2)$. Plug a proposed direction into $Av=\lambda v$ to check both entries.

</details>

**Problem: Try it B · An eigenvector with first entry zero** (introductory)

Find both eigenvalues and one eigenvector for each of $A=\begin{pmatrix}-3&0\\2&-1\end{pmatrix}$.

<details><summary>Solution</summary>

1. **Find the rates.** In this triangular matrix the determinant is the product of the diagonal terms.

   $$(-3-\lambda)(-1-\lambda)=0$$
2. **Find the directions.** For $-3$, the second row gives $2v_1+2v_2=0$. For $-1$, the first row gives $-2v_1=0$.

   $$v_{-3}=\binom{1}{-1},\qquad v_{-1}=\binom{0}{1}$$

**Answer:** $\lambda=-3$ with direction $(1,-1)^T$ and $\lambda=-1$ with direction $(0,1)^T$.

</details>

<a name="c"></a>

### C · Solve a system with two real rates

Two distinct real eigenvalues give two independent directions. Add their modes, then split the starting state into those directions. At $t=0$ both exponentials are $1$.

$$\begin{gathered}X(t)=c_1e^{\lambda_1 t}v_1+c_2e^{\lambda_2 t}v_2, \\ X(0)=c_1v_1+c_2v_2\end{gathered}$$

> **Tip:** For a general solution, stop with two free constants. For an initial value problem (IVP), match both coordinates and substitute the constants back. If the question asks for the original scalar function, take the first component.

**Example: Example 2 · Use the starting point to mix the two modes**

Use Part B’s $A=\begin{pmatrix}0&1\\2&-1\end{pmatrix}$ to solve $X'=AX$ with $X(0)=(2,-1)^T$.

1. **Write the mix.** Keep each rate with its own vector.

   $$X=c_+e^t\binom{1}{1}+c_-e^{-2t}\binom{1}{-2}$$
2. **Match both entries at zero.** The first entry gives the sum. The second entry weights $c_-$ by $-2$.

   $$c_++c_-=2,\qquad c_+-2c_-=-1$$
3. **Solve and check.** Subtract the second equation from the first to find $c_-=1$, then $c_+=1$. The vectors add to $(2,-1)^T$ at $t=0$.

**Answer:** $\displaystyle X(t)=e^t\binom{1}{1}+e^{-2t}\binom{1}{-2}$

**Example: Example 3 · Start from an ODE and finish with y(t)**

Solve $y''+5y'+6y=0$ with $y(0)=1$ and $y'(0)=-4$ using a state system.

1. **Build the state.** The second row comes from $y''=-6y-5y'$.

   $$A=\begin{pmatrix}0&1\\-6&-5\end{pmatrix},\qquad X(0)=\binom{1}{-4}$$
2. **Find the rates and vectors.** $(\lambda+2)(\lambda+3)=0$. The first row gives $v_2=\lambda v_1$.

   $$v_{-2}=\binom{1}{-2},\qquad v_{-3}=\binom{1}{-3}$$
3. **Match the state at zero.** $c_1+c_2=1$ and $-2c_1-3c_2=-4$ give $c_1=-1$, $c_2=2$.
4. **Read the first entry.** At zero, $y=2-1=1$ and $y'=2-6=-4$.

**Answer:** y(t)=-e^{-2t}+2e^{-3t}

<details><summary>When the initial values are at t₀</summary>

Use $e^{\lambda(t-t_0)}v$ for each mode so both exponential factors are $1$ at $t=t_0$. For example, with $A=\operatorname{diag}(-1,-2)$ and $X(1)=(3,4)^T$, the solution is $(3e^{-(t-1)},\,4e^{-2(t-1)})^T$. The vector at $t=1$ immediately checks your constants.

</details>

**Problem: ★ Pre-tutorial 9 · State variables and two real modes** (introductory)

For $y''+7y'+12y=0$, use $x_1=y,\ x_2=y'$ to build $X'=AX$ and solve for the general $X(t)$.

<details><summary>Solution</summary>

1. **Write the matrix.** $x_1'=x_2$ and $x_2'=-12x_1-7x_2$.

   $$A=\begin{pmatrix}0&1\\-12&-7\end{pmatrix}$$
2. **Factor.** The first row of $(A-\lambda I)v=0$ gives $v_2=\lambda v_1$.

   $$\det(A-\lambda I)=(\lambda+3)(\lambda+4)$$
3. **Add the modes.** Both multipliers remain free. Read $y$ from the top entry.

**Answer:** $\displaystyle X(t)=c_1e^{-3t}\binom{1}{-3}+c_2e^{-4t}\binom{1}{-4}$

</details>

**Problem: W10 Practice 1 · Use initial values in a coupled system** (introductory)

Solve $x'+5x-4y=0$, $y'-x+2y=0$ from $(x(0),y(0))=(3,-2)$ using matrices. Spiegel, Applied Differential Equations, Ch. 11 §§2–6, A Exercise 1(a), printed p. 528.

<details><summary>Solution</summary>

1. **Build and factor.** The rows of $A$ are $(-5,4)$ and $(1,-2)$.

   $$\begin{gathered}\det(A-\lambda I)=\lambda^2+7\lambda+6 \\ =(\lambda+1)(\lambda+6)\end{gathered}$$
2. **Find the vectors.** Use $v_1=(2+\lambda)v_2$ from the second row.

   $$v_{-1}=\binom{1}{1},\qquad v_{-6}=\binom{-4}{1}$$
3. **Match the start.** $c_1-4c_2=3$ and $c_1+c_2=-2$, so $c_1=c_2=-1$.

**Answer:** $\displaystyle X(t)=-e^{-t}\binom{1}{1}-e^{-6t}\binom{-4}{1}$

</details>

<a name="d"></a>

### D · Sketch the phase portrait

Put $x_1$ on the horizontal axis and $x_2$ on the vertical axis. Each curve traces one moving state. An arrow at $X$ points in the direction of $AX$. For the homogeneous system, the origin stays put ($A0=0$).

| Eigenvalues | What to draw |
|---|---|
| Two distinct negative real rates | Stable node (sink). Both eigenvector lines point in. |
| Two distinct positive real rates | Unstable node (source). Both lines point out. |
| Real rates with opposite signs | Saddle. Negative line in, positive line out. |
| $\alpha\pm j\beta$, $\alpha<0$ or $\alpha>0$ | Spiral in or out, respectively. Test the right axis for rotation. |
| $\pm j\beta$ with $\beta\ne0$ | Center. Draw closed loops and mark rotation. |

For real modes, draw each eigenvector line through the origin. Mark arrows on both halves of each line. For a distinct-root sink, most curves come in tangent to the slower line. For a saddle, most curves turn toward the outgoing line as time increases.

**Example: Example 4 · Draw a stable node with two different decay rates**

Sketch the portrait of $X'=AX$ for Part C’s $A=\begin{pmatrix}0&1\\-6&-5\end{pmatrix}$. Include the trajectory through $(1,-4)$.

1. **Draw the two lines.** The vectors $(1,-2)^T$ and $(1,-3)^T$ give $x_2=-2x_1$ and $x_2=-3x_1$. Both rates are negative, so all four rays point inward.
2. **Start the given curve.** At $(1,-4)$, the velocity $A(1,-4)^T=(-4,14)^T$ points up and left.
3. **Show how the curve ends.** The $e^{-3t}$ term fades faster. The remaining coefficient of $(1,-2)^T$ is negative, so the given curve approaches along the upper-left ray of the slow line.

**Answer:** Stable node with inward arrows and slow line $x_2=-2x_1$.

**Which line does the trajectory turn toward?** Start at $t=0$ and move the slider to see the $e^t$ mode take over.

[Use the saddle slider in the interactive note](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/7cfc9321-0dbd-440b-be55-89e8e373e4e2#b724e082-20b8-580c-8204-028d2ed813e4).

**Example: Example 5 · ★ Week 11 lecture · A spiral’s direction**

Classify the origin for $x_1'=-x_1/2+x_2,\ x_2'=-x_1-x_2/2$, and mark the rotation.

1. **Find the pair.** $j$ is the imaginary unit, so $j^2=-1$. The real part $-1/2$ makes the orbit shrink.

   $$\begin{gathered}(\lambda+1/2)^2+1=0 \\ \lambda=-1/2\pm j\end{gathered}$$
2. **Test the right-hand axis.** At $(1,0)$ the vertical component is negative. Moving down from the right means clockwise.

   $$A\binom{1}{0}=\binom{-1/2}{-1}$$

**Answer:** A clockwise spiral sink.

**Problem: ★ Pre-tutorial 10 · Set up and sketch a spiral** (introductory)

Use $x_1=y,\ x_2=y'$ for $y''+y'+y=0$. Find the matrix, find the eigenvalues and sketch the phase portrait.

<details><summary>Solution</summary>

1. **Read the rows.** $x_1'=x_2$ and $x_2'=-x_1-x_2$.

   $$A=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$$
2. **Classify.** The characteristic polynomial is $\lambda^2+\lambda+1$. The real part is negative.

   $$\lambda=\frac{-1\pm j\sqrt{3}}2$$
3. **Test rotation.** $A(1,0)^T=(0,-1)^T$. Draw a clockwise curve winding inward.

**Answer:** A clockwise spiral sink.

</details>

**Problem: Extra D · Tell a center from a spiral** (introductory)

For $x'=3y$ and $y'=-3x$, classify the origin and sketch the trajectory through $(1,0)$.

<details><summary>Solution</summary>

1. **Find the pair.** The polynomial is $\lambda^2+9$ so the roots are $\pm3j$. Purely imaginary roots give a center.
2. **Read the arrow on the right.** At $(1,0)$ the velocity is $(0,-3)$, so the curve goes clockwise.
3. **Check the shape.** The derivative of $x^2+y^2$ is $2x(3y)+2y(-3x)=0$. The curve through $(1,0)$ is a unit circle.

**Answer:** A clockwise center. Draw the unit circle with a downward arrow on its right side.

</details>

**Problem: Exit check · Solve and sketch from scratch** (introductory)

Solve $x'=x+2y$, $y'=-y$ with $(x(0),y(0))=(1,1)$. Classify the origin and mark both eigenvector lines and arrows.

<details><summary>Solution</summary>

1. **Read the rates.** $A$ is triangular, with rates $1$ and $-1$.

   $$A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}$$
2. **Find the directions and the weights.** Use $v_+=(1,0)^T$ and $v_-=(-1,1)^T$. The second entry fixes $c_-=1$ and the first gives $c_+=2$.
3. **Draw the saddle.** On $y=0$, arrow away from the origin. On $y=-x$, arrow toward it. The path from $(1,1)$ initially goes down and right because its velocity is $(3,-1)$.

**Answer:** $X(t)=2e^t\binom{1}{0}+e^{-t}\binom{-1}{1}$. The origin is a saddle.

</details>

> **Tip:** **Stop for today** when you can complete the exit check and explain why Pre-tutorial 10 turns clockwise.

<a name="later"></a>

## Later · Remaining methods and Weeks 9–12

When you return, start with [E](#e) for the special eigenvalue cases, then [F](#f) for forcing. Use [G](#g) and [H](#h) to finish the course sheets, then take the [timed final run](#i).

<a name="e"></a>

### E · Complex, repeated and zero eigenvalues

<a name="e1"></a>

#### E1 · Build real solutions from complex roots

**Complex pair.** Find one eigenvector for $\lambda=\alpha+j\beta$ with $\beta>0$. Multiply it by $e^{\alpha t}(\cos\beta t+j\sin\beta t)$, then take the real and imaginary parts as two real columns. This works because $A$ is real, so each part alone solves $X'=AX$.

**Example: Example 6 · ★ Week 10 lecture · Turn a complex mode into two real ones**

Find the real modes of the state system for $y''+2y'+2y=0$.

1. **Find the pair.** With $X=(y,y')^T$, the first row gives $v_2=\lambda v_1$.

   $$\begin{gathered}\lambda=-1\pm j, \\ v=\binom{1}{-1+j}\quad(\lambda=-1+j)\end{gathered}$$
2. **Multiply and separate.** Use $e^{jt}=\cos t+j\sin t$. Read each part down the column.

   $$\begin{gathered}U=e^{-t}\binom{\cos t}{-\cos t-\sin t} \\ V=e^{-t}\binom{\sin t}{\cos t-\sin t}\end{gathered}$$

**Answer:** $X=c_1U+c_2V$. At zero the two real columns are $(1,-1)^T$ and $(0,1)^T$.

**Problem: W10 Practice 3 · Find the real modes and use a starting point** (introductory)

Solve $x'=-x+5y$ and $y'=-4x-5y$ using matrices. Then find the solution through $(0,2)$ and the direction of rotation. The starting point and sketch are added to the assigned exercise from Spiegel, Ch. 11 §§2–6, A Exercise 1(b).

<details><summary>Solution</summary>

1. **Find one eigenpair.** $\lambda^2+6\lambda+25=0$ gives $-3\pm4j$. Use the positive imaginary root. The first row gives $5v_2=(-2+4j)v_1$.

   $$\lambda=-3+4j,\qquad v=\binom{5}{-2+4j}$$
2. **Build two real columns.** Multiply $v$ by $e^{-3t}(\cos4t+j\sin4t)$ and separate the parts.

   $$\begin{gathered}U=e^{-3t}\binom{5\cos4t}{-2\cos4t-4\sin4t} \\ V=e^{-3t}\binom{5\sin4t}{-2\sin4t+4\cos4t}\end{gathered}$$
3. **Match the initial point and read the rotation.** $U(0)=(5,-2)^T$, $V(0)=(0,4)^T$, so $c_1=0,c_2=1/2$. The vertical entry of $A(1,0)^T$ is $-4$, so it turns clockwise.

**Answer:** $X=c_1U+c_2V$ in general. The requested trajectory is $X=V/2$, a clockwise spiral into the origin.

</details>

<a name="e2"></a>

#### E2 · Decide how many eigenvectors a repeated root gives

**Repeated real rate.** Find the eigenvectors before choosing a formula. If there are two independent ones, use $e^{\lambda t}$ times each. For example, $A=-2I$ has the two coordinate directions. If you find only one direction $v$, solve $(A-\lambda I)w=v$.

$$U=e^{\lambda t}v,\qquad V=e^{\lambda t}(tv+w)$$

The derivative of $tv+w$ supplies the extra $v$ that matches $(A-\lambda I)w$. With one eigenvector line and a nonzero real rate, draw a repeated-root node with generic curves tangent to that line near the origin.

**Problem: Original · Recover a missing mode and use the initial state** (introductory)

Solve $X'=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}X$ with $X(0)=(3,1)^T$.

<details><summary>Solution</summary>

1. **Find the eigenvector.** At $\lambda=-2$ the first row of $A+2I$ gives $v_2=0$. Choose $v=(1,0)^T$.
2. **Find the second vector.** $(A+2I)w=v$ gives $w_2=1$. Choose $w_1=0$.

   $$V=e^{-2t}\binom{t}{1}$$
3. **Use the initial point.** The columns at zero are the two coordinate vectors, so the weights are $3$ and $1$.

**Answer:** $\displaystyle X(t)=e^{-2t}\binom{3+t}{1}$

</details>

<a name="e3"></a>

#### E3 · Check zero roots and coupled derivatives

**Zero rate.** A zero mode stays constant because $e^{0t}=1$. Every vector in $\ker A$ (the set of $X$ with $AX=0$) is an equilibrium. With $A=\operatorname{diag}(0,-1)$, for example, each state approaches its own point on the horizontal axis.

**Problem: W10 Practice 2 · Find where a zero mode leaves the state** (introductory)

For $x'=2x-3y$ and $y'=2x-3y$, solve the general system using matrices. Then find where the added initial state $(0,1)$ goes as $t\to\infty$. Spiegel, Ch. 11 §§2–6, A Exercise 1(c).

<details><summary>Solution</summary>

1. **Read the rates.** The determinant of $A$ is zero and the trace is $-1$, so the rates are $0$ and $-1$.
2. **Read the directions.** For the zero rate solve $2x-3y=0$, giving $v_0=(3,2)^T$. For $-1$ use $v_{-1}=(1,1)^T$.
3. **Use the start.** $3c_0+c_1=0$ and $2c_0+c_1=1$ give $c_0=-1,c_1=3$. The decaying part goes to zero.

**Answer:** $X=c_0(3,2)^T+c_1e^{-t}(1,1)^T$. From $(0,1)$ the limit is $(-3,-2)^T$.

</details>

If both derivatives appear in each equation, isolate $x',y'$ before reading $A$. In matrix form you have $MX'=BX$. With invertible $M$, row-reduce $[M\mid B]$ to $[I\mid A]$.

**Example: Example 7 · W10 Practice 4 · Isolate coupled derivatives**

Solve $2x'+y'=2x+7y$ and $3x'+2y'=2x+8y$ using matrices.

1. **Isolate $x'$.** Double the first equation and subtract the second. Put $x'$ back into the first equation to get $y'$.

   $$x'=2x+6y,\qquad y'=-2x-5y$$
2. **Find the rates.** Read the matrix after isolating the derivatives. The trace is $-3$ and determinant is $2$.

   $$\lambda^2+3\lambda+2=(\lambda+1)(\lambda+2)$$
3. **Use the first row of each eigenvector equation.** For $-1$, $3v_1+6v_2=0$. For $-2$, $4v_1+6v_2=0$. Check both vectors using the second row.

**Answer:** $\displaystyle X=c_1 e^{-t}\binom{-2}{1}+c_2 e^{-2t}\binom{-3}{2}$

Try the same setup on W11 Practice 5 in [G](#g), then classify its eigenvalues and check the direction of rotation.

<a name="f"></a>

### F · Variation of parameters

With forcing, start by solving the zero-input equation. Its constants pick the starting mix. Varying those constants over time lets the mix respond to the input.

**Normalize first.** Divide through so the coefficient of $y''$ is $1$. Call the resulting right-hand side $f(t)$. Find two independent homogeneous solutions $y_1,y_2$ and work on an interval where the coefficients and forcing are continuous.

$$\begin{gathered}W=y_1y_2'-y_1'y_2, \\ u_1'=-\frac{y_2 f}{W},\quad u_2'=\frac{y_1 f}{W}\end{gathered}$$

The **Wronskian** $W$ is the determinant of the two solution columns $(y_1,y_1')^T$ and $(y_2,y_2')^T$. The formulas choose $u_1',u_2'$ so the added motion supplies the forcing. Integrate once each and use $y_p=u_1y_1+u_2y_2$. You can choose zero constants of integration because $c_1y_1+c_2y_2$ already supplies them.

| Question asks for… | Where to stop |
|---|---|
| A particular solution | Give one $y_p$ and check it against the forced ODE. |
| The general solution | Add $c_1y_1+c_2y_2$ to $y_p$. |
| The solution with initial values | Use both initial values on the full $y=y_h+y_p$. |

When initial values are given at $t_0$, you can integrate from $t_0$ to $t$. Both $u_i(t_0)$ then equal zero, and $y_p(t_0)=y_p'(t_0)=0$. The homogeneous part carries the starting values.

**Example: Example 8 · ★ Week 11 Example 11.1 · A forced oscillator**

Use variation of parameters on $y''+y=3+3\cos(2t)$.

1. **Find the columns.** Use $y_1=\cos t,\ y_2=\sin t$, so $W=1$. The forcing simplifies to $6\cos^2t$.
2. **Find the slopes.** The first gets the minus sign.

   $$u_1'=-6\sin t\cos^2t,\qquad u_2'=6\cos^3t$$
3. **Integrate.** Substitute $\cos t$ in the first. For the second, write $\cos^2t=1-\sin^2t$ and substitute $\sin t$.

   $$\begin{gathered}u_1=2\cos^3t \\ u_2=6\sin t-2\sin^3t\end{gathered}$$
4. **Combine and check.** $u_1\cos t+u_2\sin t=3-\cos(2t)$. Its second derivative contributes $4\cos(2t)$.

**Answer:** $\displaystyle y=c_1\cos t+c_2\sin t+3-\cos(2t)$

**Problem: Original · Normalize and handle a repeated root** (introductory)

Find the particular solution of $2y''+8y'+8y=4e^{-2t}$ with zero initial values. Use variation of parameters.

<details><summary>Solution</summary>

1. **Divide by two.** The repeated root is $-2$, so the modes are $e^{-2t}$ and $te^{-2t}$. Here $f=2e^{-2t}$.

   $$W=e^{-4t}$$
2. **Find the slopes and integrate.** Use zero constants.

   $$\begin{gathered}u_1'=-2t,\quad u_2'=2 \\ u_1=-t^2,\quad u_2=2t\end{gathered}$$
3. **Combine.** The result and its first derivative both vanish at zero. Substitution into the normalized ODE gives $2e^{-2t}$.

**Answer:** y_p=t^2e^{-2t}

</details>

**Problem: W11 Practice 4 · Handle a forcing you cannot match with a polynomial or sinusoid** (introductory)

Use variation of parameters to find the general solution of $y''+y=\sec x$ on $(-\pi/2,\pi/2)$. Then apply the added conditions $y(0)=1$, $y'(0)=-1$. Spiegel, Ch. 4 §4.5, A Exercise 2.

<details><summary>Solution</summary>

1. **Find the modes.** $y_1=\cos x$, $y_2=\sin x$, and $W=1$. The forcing is $1/\cos x$.
2. **Find and integrate the slopes.** The first slope simplifies to $-\tan x$ and the second to $1$.

   $$u_1=\ln(\cos x),\qquad u_2=x$$
3. **Build the particular solution and use the data.** The chosen $y_p=\cos x\ln(\cos x)+x\sin x$ has $y_p(0)=y_p'(0)=0$. The given values fix $c_1=1$ and $c_2=-1$.

**Answer:** $y=c_1\cos x+c_2\sin x+\cos x\ln(\cos x)+x\sin x$. For the added IVP, $c_1=1$ and $c_2=-1$.

</details>

<details><summary>The same idea in matrix notation</summary>

For $X'=AX+g(t)$, let $\Phi$ have independent homogeneous solutions as columns. Try $X=\Phi u$. The product rule gives $X'=A\Phi u+\Phi u'$, so $\Phi u'=g(t)$. Solve for the two entries of $u'$, then integrate. For $X=(y,y')^T$ the input is $(0,f)^T$, and $\det\Phi$ is the Wronskian above.

</details>

<details><summary>Lecture replay · A repeated root with an unspecified input</summary>

For $y''+4y'+4y=f(t)$ from Week 11, use $y_1=e^{-2t}$ and $y_2=te^{-2t}$. Then $W=e^{-4t}$, $u_1'=-te^{2t}f(t)$ and $u_2'=e^{2t}f(t)$. Integrating both from $0$ to $t$ and combining gives the zero-initial-data response

$$
y_p(t)=\int_0^t(t-s)e^{-2(t-s)}f(s)\,ds.
$$

If the problem gives you the impulse response $h(t)=te^{-2t}u(t)$ and asks for the output from rest, the same expression is the causal convolution $h*f$. If it specifies variation of parameters, show the two slopes first.

</details>

<a name="g"></a>

### G · Finish the course problems from Weeks 9–11

Work by skill. For each row, try the linked exercise in the Final Study Guide before opening its solution. A problem is done when you can explain the method and fix any mistake on a clean page.

| Order | Problems to complete | What to check |
|---|---|---|
| 1 · Real modes | [W10 #1–2](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#8af586e7-8147-4530-82d6-56eb01715c3e) | Match the initial state. Explain the constant mode in #2. |
| 2 · Complex modes | [W10 #3](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#adacbe57-840f-4956-9e5a-4e06f408711d) and [#6](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#d6642c34-8f10-4c5e-95c5-cf14a794f88d) | Keep the real and imaginary columns separate. |
| 3 · Set up harder systems | [W10 #4](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#20de329a-9f45-4514-be57-f20d5d411288) and [#5](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#33b0b00c-4908-4e54-841c-d21da45d9816) | Isolate the derivatives in #4. Use both initial values in #5. |
| 4 · Draw the motion | [W11 #1](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#707964f0-8bb8-426b-a0e8-9298fc86a39b), [#3](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#689ff892-439b-492b-a6fa-b59a3e313a62) and [#5](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#556b6c38-bebe-4a5a-b8f8-6efde5c10e76) | Draw the eigenvector lines or compute the test arrow. |
| 5 · Handle forcing | [W11 #2](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#87a4ac00-8c0d-4275-97da-0e45c28e9094), [#4](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#03064db5-3e55-4c96-ad37-6b3b6b9a02d7) and [#6](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#3afef84d-0c1b-4066-84c2-55f38fc3c9b5) | Check the normalized forcing and substitute the particular solution. |
| 6 · Return to convolution | [W9 #1–2](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#49cbf860-9df3-42f2-aad8-0ad5fef22bb3), [#3–4](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#1c2ad1bd-be38-441c-a160-015957914757), [#5](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#de60cabe-4a27-4ad4-a3c1-e4dc80e41e03) and [#6](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#6e9d6684-71dd-4aa4-93fb-0df6ae02f3e4) | Find the overlap or switching times. Check the initial and final behaviour. |

- **Lecture replay.** W9 Example 9.10 for the state setup, W10 pp. 2–3 for real modes, and W11 pp. 8–9 for variation of parameters and convolution applied to the same repeated-root ODE.
- **Pre-tutorials.** Finish [T8 (a) and (b)](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#6a16c7ea-79ce-46fb-bb40-28d44bc521c8) for signal energy, power and convolution. Redo T9 and T10 when you can work without the examples.
- **Worked solutions.** [Week 9](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#fea0babd-3ca4-5417-ae98-27361b278215) · [Week 10](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#5786c019-e0f4-5ce3-8a5d-5179b690f8fb) · [Week 11](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#c5cb5d94-05f8-5a81-92f1-d26a7be21548) · [Tutorials](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/f3002276-03ae-4e21-b73e-fc859664735c#30404fef-ce69-45cf-bcaa-952a97bc4dde).

<a name="h"></a>

### H · Week 12 · Euler and second-order Runge–Kutta

For $y'=f(t,y)$, take $N$ equal steps from $t_0$ to $t_{\rm end}$ using $h=(t_{\rm end}-t_0)/N$. Keep the sign of $h$ when stepping backwards. The practice sheet uses $x$ where we use $t$.

At each step, start with $k_1=hf(t_n,y_n)$. The Week 12 lecture puts the full step size $h$ inside each $k$, so each $k$ is a proposed change in $y$.

| Method | Where to sample again | Update |
|---|---|---|
| Forward Euler | Use the starting slope once. | $y_n+k_1$ |
| Modified Euler | Predict the endpoint and use $k_2=hf(t_n+h,y_n+k_1)$. | $y_n+(k_1+k_2)/2$ |
| Midpoint | Predict halfway and use $k_2=hf(t_n+h/2,y_n+k_1/2)$. | $y_n+k_2$ |

Modified Euler averages the starting and predicted endpoint slopes. Midpoint uses a slope from halfway and applies it over the full step. The practice sheet also calls these the **average-slope** and **midpoint** methods.

**Example: Example 9 · Compare three ways to take one step**

For $y'=t+y^2$ with $y(0)=1$, estimate $y(0.2)$ with each method. The first change is $k_1=0.2(0+1^2)=0.2$.

1. **Euler.** Take the full change from the starting slope.

   $$y_1=1+0.2=1.2$$
2. **Modified Euler.** From the Euler prediction $(0.2,1.2)$, get $k_2=0.2(0.2+1.2^2)=0.328$.

   $$y_1=1+(0.2+0.328)/2=1.264$$
3. **Midpoint.** From the half-step prediction $(0.1,1.1)$, get $k_2=0.2(0.1+1.1^2)=0.262$.

   $$y_1=1+0.262=1.262$$

**Answer:** Euler gives 1.2, modified Euler gives 1.264, and midpoint gives 1.262.

<details><summary>Why the lecture calls both methods second-order</summary>

The lecture writes $k_2=hf(t_n+\alpha h,y_n+\beta k_1)$ and the update as $y_n+ak_1+bk_2$. Matching the Taylor terms through $h^2$ gives $a+b=1$ and $\alpha b=\beta b=1/2$. Modified Euler uses $a=b=1/2,\ \alpha=\beta=1$. Midpoint uses $a=0,\ b=1,\ \alpha=\beta=1/2$.

</details>

| Method | Error in one step from the exact state | Global error at a fixed final time |
|---|---|---|
| Forward Euler | $O(\lvert h\rvert^2)$ | $O(\lvert h\rvert)$ |
| Modified Euler and midpoint | $O(\lvert h\rvert^3)$ | $O(\lvert h\rvert^2)$ |

For smooth problems with small enough steps, halving $|h|$ typically divides the global error by about $2$ for Euler and $4$ for the two second-order methods. Compare at the same final time.

**Example: Example 10 · ★ Week 12 lecture · Step both states of the forced ODE**

Take two Euler steps of $h=0.1$ for $y''+7y'+12y=6$, starting at $y(0)=y'(0)=0$. The homogeneous equation is the one from Pre-tutorial 9.

1. **Use the state.** Let $v=y'$. At the start of a step the slopes are $v_n$ and $6-7v_n-12y_n$.

   $$\begin{gathered}y_{n+1}=y_n+0.1v_n \\ v_{n+1}=v_n+0.1(6-7v_n-12y_n)\end{gathered}$$
2. **First step.** Both updates use the old row $(y_0,v_0)=(0,0)$.

   $$(y_1,v_1)=(0,0.6)$$
3. **Second step.** Now both updates use $(0,0.6)$. The exact $y(0.2)$ from the lecture is about $0.076370$.

   $$(y_2,v_2)=(0.06,0.78)$$

**Answer:** $y(0.2)\approx0.06$ and $y'(0.2)\approx0.78$ by Euler.

**Problem: Original · Euler · Step a system twice** (introductory)

Use Euler with $h=0.1$ for $x'=y$, $y'=-x$ starting from $(1,0)$. Estimate $X(0.2)$.

<details><summary>Solution</summary>

1. **Step from $(1,0)$.** The slope vector there is $(0,-1)$.

   $$X_1=\binom{1}{-0.1}$$
2. **Recompute both slopes.** At $X_1$ the slope is $(-0.1,-1)$. Update both entries from $X_1$.

   $$X_2=\binom{1}{-0.1}+0.1\binom{-0.1}{-1}$$

**Answer:** $\displaystyle X(0.2)\approx\binom{0.99}{-0.2}$

</details>

**Problem: Original · Error · Predict what halving the step buys you** (introductory)

The global errors at the same final time are $0.04$ for Euler and $0.0016$ for midpoint at step size $h$. If the leading error terms dominate, estimate each error at $h/2$.

<details><summary>Solution</summary>

1. **Scale at fixed final time.** Euler has one power of $h$. Midpoint has two.

   $$\begin{gathered}0.04/2=0.02 \\ 0.0016/2^2=0.0004\end{gathered}$$

**Answer:** $0.02$ for Euler and $0.0004$ for midpoint.

</details>

**Week 12 assigned problems.** Work from the Spiegel practice sheet. Keep full values between steps and round when reporting the endpoint.

| Read or solve | What to practise |
|---|---|
| Lecture pp. 1–5 | Replay Example 12.1 and the forced-system table. Recompute the next row from the preceding row. |
| Lecture pp. 6–7 | Compare the two choices for the second slope. |
| [W12 #1–2](#h1) | Euler and modified Euler with a fixed step count. |
| [W12 #3–4](#h1) | Compare five and ten steps. Use radians in #3 and a negative step in #4. |
| [W12 #5–6](#h1) | Compare all three methods in #5. Advance two states together in #6. |

<a name="h1"></a>

#### H1 · Week 12 assigned problems

From the Week 12 practice sheet, based on Spiegel, *Applied Differential Equations*, Chapter 9, §1, printed pp. 426–427. Compare your results with the answer checks below.

1. Use Euler and modified Euler for $y'=2x+y$ with $y(0)=0$. Take five equal steps to $x=0.5$.
2. Use Euler and modified Euler for $y'=x^2-y$ with $y(1)=0$. Take six equal steps to $x=1.6$.
3. Use Euler and modified Euler for $y'=\sin y$ with $y(0)=1$. Find $y(1)$ with five steps and again with ten.
4. Use Euler and modified Euler for $y'=(x-y)/(x+y)$ with $y(3)=2$. Step back to $x=1$ with five steps and again with ten.
5. Compare Euler, modified Euler and midpoint for $y'=x^2+y^2$ with $y(1)=2$. Estimate $y(0.5)$ using five steps and again using ten.
6. Turn $y''=x+y$ with $y(0)=y'(0)=0$ into a system. Choose a step size, use Euler to estimate $y(1)$ and compare with the exact value.

<details><summary>Week 12 answer check · #1–2</summary>

**#1.** With $h=0.1$, the first Euler row has $y_1=0$. Modified Euler predicts zero, then averages changes $0$ and $0.02$ to give $y_1=0.01$. At $0.5$, Euler gives $0.221020$ and modified Euler gives $0.294894$. The exact $y=2e^x-2x-2$ gives $0.297443$.

**#2.** Start at $x=1$ with $h=0.1$. The first Euler value is $0.1$. For modified Euler the second change is $0.1(1.1^2-0.1)=0.111$, giving $y_1=0.1055$. At $1.6$, Euler gives $0.781703$ and modified Euler gives $0.812968$. The exact $y=x^2-2x+2-e^{1-x}$ gives $0.811188$.

</details>

<details><summary>Week 12 answer check · #3–4</summary>

**#3.** Use $f=\sin y$ in radians. With five steps, Euler gives $1.944388$ and modified Euler $1.953061$. With ten, they give $1.951092$ and $1.955471$. Separating gives $\tan(y/2)=e^x\tan(1/2)$, so the exact endpoint is about $1.956295$.

**#4.** Step from $3$ to $1$ with $h=-0.4$ or $-0.2$. With five steps, Euler gives $1.882374$ and modified Euler $2.000409$. With ten, they give $1.938096$ and $2.000054$. The implicit solution is $2xy-x^2+y^2=7$ by exactness. The branch through $(3,2)$ gives $y(1)=2$.

</details>

<details><summary>Week 12 answer check · #5–6</summary>

**#5.** Use $h=-0.1$ or $-0.05$. With five steps, Euler, modified Euler and midpoint give $0.734216,\ 0.854442,\ 0.861414$. With ten they give $0.794784,\ 0.849547,\ 0.850924$. A high-accuracy numerical reference is $0.847957$.

**#6.** Use $v=y'$ and $v'=x+y$. For $h=0.1$, the first step gives $(y,v)=(0,0)$ at $x=0.1$. The second gives $(0,0.01)$ at $x=0.2$. After ten steps, $y(1)\approx0.122532$. The exact $y=\sinh x-x$ gives $0.175201$. With $h=0.05$, Euler gives $0.147406$.

</details>

<a name="i"></a>

### I · Timed final run

> **Tip:** Do Questions 1–5 in 45 minutes with the solutions closed. Add Question 6 for another 8 minutes if you want a Week 9 check. Work on paper and write down the first equation you need before calculating.

**Problem: Final run · Question 1** (introductory)

Solve $y''-y'-2y=0$, $y(0)=1$, $y'(0)=0$ using a matrix. Sketch the phase portrait with both invariant lines, arrows, and the trajectory through the starting point.

<details><summary>Solution</summary>

1. **Build the state.** $x_1=y,\ x_2=y'$. Read the second row from $y''=2y+y'$.

   $$A=\begin{pmatrix}0&1\\2&1\end{pmatrix}$$
2. **Find both modes.** $(\lambda-2)(\lambda+1)=0$ and $v_2=\lambda v_1$. On $x_2=2x_1$ arrows point out. On $x_2=-x_1$ they point in.
3. **Match the start.** $c_++c_-=1$ and $2c_+-c_-=0$ give $c_+=1/3,c_-=2/3$. At $(1,0)$ the initial arrow is $(0,2)$, so the curve goes up and bends toward the outgoing line.

**Answer:** $y=\tfrac13e^{2t}+\tfrac23e^{-t}$. The origin is a saddle.

</details>

**Problem: Final run · Question 2** (introductory)

For $x'=x-4y$, $y'=x+y$, find the trajectory through $(0,1)$. Give its phase portrait type and rotation.

<details><summary>Solution</summary>

1. **Find one eigenpair.** Solve $(1-\lambda)^2+4=0$. For $\lambda=1+2j$, take $v=(2,-j)^T$.
2. **Get real solutions.** The real part of $e^{(1+2j)t}v$ starts at $(2,0)$ and the imaginary part starts at $(0,-1)$. Take minus the imaginary part.
3. **Check the sketch.** The real part of the eigenvalue is positive and $A(1,0)^T=(1,1)^T$. The curve expands and goes up from the right-hand axis.

**Answer:** $X=e^t(-2\sin 2t,\ \cos 2t)^T$. The portrait is a counterclockwise spiral source.

</details>

**Problem: Final run · Question 3** (introductory)

Solve $x'=-x$, $y'=3x-y$ through $(1,2)$. Show how you get two independent modes.

<details><summary>Solution</summary>

1. **Find the root and direction.** The repeated root is $-1$. The eigenvector equation gives $v=(0,1)^T$.
2. **Build the missing mode.** Solve $(A+I)w=v$ to get $w=(1/3,0)^T$. The second mode is $e^{-t}(tv+w)$.
3. **Apply the data.** At zero the columns are $v$ and $w$, so the weights are $2$ and $3$.

**Answer:** $\displaystyle X(t)=e^{-t}\binom{1}{2+3t}$

</details>

**Problem: Final run · Question 4** (introductory)

Use variation of parameters to find one particular solution of $2y''-8y=2e^{2t}$.

<details><summary>Solution</summary>

1. **Divide by two.** $y_1=e^{2t}$, $y_2=e^{-2t}$, $W=-4$ and $f=e^{2t}$.
2. **Integrate the slopes.** $u_1'=1/4$ and $u_2'=-e^{4t}/4$. Choose $u_1=t/4$ and $u_2=-e^{4t}/16$.
3. **Combine.** The second product is $-e^{2t}/16$, a homogeneous term. The first product alone gives $y_p''-4y_p=e^{2t}$.

**Answer:** $\displaystyle y_p=\tfrac14 te^{2t}$

</details>

**Problem: Final run · Question 5** (introductory)

Use one midpoint step to estimate $y(0.8)$ for $y'=t^2-y$ with $y(1)=2$. Show the time, value and slope at the estimated midpoint.

<details><summary>Solution</summary>

1. **Use a negative step.** $h=-0.2$ and $k_1=(-0.2)(1-2)=0.2$.
2. **Sample halfway.** The estimated state is $(0.9,2.1)$ and its slope is $0.9^2-2.1=-1.29$.
3. **Take the full change.** $k_2=(-0.2)(-1.29)=0.258$. Add it to the starting value of $2$.

**Answer:** $y(0.8)\approx2.258$.

</details>

**Problem: Final run · Week 9 · Question 6** (introductory)

A system starts from rest with $h(t)=e^{-t}u(t)$. Find the output for $x(t)=u(t)-u(t-2)$. Give the response before and after the switch at $t=2$.

<details><summary>Solution</summary>

1. **Find the response to one step.** Integrate the impulse response from zero to $t$ to get $g(t)=(1-e^{-t})u(t)$.
2. **Shift and subtract.** The input turns off at time $2$, so the output is $g(t)-g(t-2)$.
3. **Check the switch.** At $t=2$ both formulas give $1-e^{-2}$ and the output decays afterward.

**Answer:** $y(t)=1-e^{-t}$ for $0\le t<2$ and $(1-e^{-2})e^{-(t-2)}$ for $t\ge2$. The output is zero before $t=0$.

</details>

After grading your work, redo the first missed step from memory. Use [B](#b) for roots, [C](#c) for initial values, [D](#d) for arrows, [E](#e) for the second mode, [F](#f) for forcing, or [H](#h) for the step updates.
