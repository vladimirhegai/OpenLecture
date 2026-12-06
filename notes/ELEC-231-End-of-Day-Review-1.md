# End of day review (1)

[Open the interactive review](https://openlecture-notes.vercel.app/courses/206af2a6-c1f1-4700-ac44-5eba708c676b/docs/77d4b2e9-9cf0-431d-854c-7f580645c4bf)

<a name="start-here"></a>

## Start here

Review a method and its worked example, then solve the matching practice problems on paper. Open the interactive review for the movable, resizable exam sheet. A Markdown copy of the sheet is below.

[Laplace notes](#laplace-notes) · [Laplace practice](#laplace-practice) · [Linear systems notes](#linear-systems-notes) · [Linear systems practice](#linear-systems-practice) · [Mixed check](#mixed-check)

<a name="laplace-notes"></a>

## Laplace notes

<a name="la"></a>

### LA · Go both ways with the table

To transform, match each term in time to a row. Keep its coefficient outside the transform. To invert, separate the terms in $s$ and adjust each numerator to match a row.

| Time | Transform |
|---|---|
| $1,\ t,\ t^2$ | $1/s,\ 1/s^2,\ 2/s^3$ |
| $e^{at}$ | $1/(s-a)$ |
| $\cos(\omega t)$ | $s/(s^2+\omega^2)$ |
| $\sin(\omega t)$ | $\omega/(s^2+\omega^2)$ |

**Example: Example 1 · Invert a mixed numerator**

Find $\mathcal L^{-1}\{(3s+8)/(s^2+16)\}$.

1. **Split the top.** Terms with $s$ give cosine. Constant terms give sine after matching the frequency on top.

   $$\frac{3s+8}{s^2+16}=3\frac{s}{s^2+16}+2\frac{4}{s^2+16}$$

**Answer:** $3\cos(4t)+2\sin(4t)$.

<a name="lb"></a>

### LB · Recognize an exponential shift

$$\mathcal L\{e^{at}f(t)\}=F(s-a)$$

Multiplying by $e^{at}$ changes the rate in the transform. Apply the shift to every $s$ in the original formula, including the numerator. To work backward, complete the square first.

**Example: Example 2 · Read the shift after completing the square**

Invert $(s+2)/(s^2+4s+13)$.

1. **Complete the square.** The denominator is $(s+2)^2+9$ and the top is already $s+2$. The cosine frequency is $3$ and $s+2$ means $a=-2$.

**Answer:** $e^{-2t}\cos(3t)$.

<a name="lc"></a>

### LC · Set up partial fractions

Factor the denominator before choosing numerators. Cover-up works for a simple linear pole. For a repeated pole or a quadratic, clear denominators and match coefficients.

| Factor in the denominator | Terms to include |
|---|---|
| $s-a$ | $A/(s-a)$ |
| $(s-a)^2$ | $A/(s-a)+B/(s-a)^2$ |
| An irreducible quadratic | $(Bs+C)/\text{quadratic}$ |

**Example: Example 3 · Keep both powers at a repeated pole**

Split $5/(s(s+1)^2)$ and invert.

1. **Clear the denominator.** Write $5=A(s+1)^2+Bs(s+1)+Cs$. Use $s=0$ for $A=5$, $s=-1$ for $C=-5$, and the $s^2$ term for $B=-5$.
2. **Invert.** The $1/(s+1)^2$ term gives $te^{-t}$.

**Answer:** $5-5e^{-t}-5te^{-t}$.

<a name="ld"></a>

### LD · Carry the initial values through the ODE

$$\mathcal L\{y'\}=sY-y(0)$$

$$\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)$$

Write the derivative transforms on the first line and substitute the starting values. Collect the $Y$ terms, divide, then put the result into table shapes. Check both starting values for a second-order equation.

**Example: Example 4 · Transform a second-order IVP from start to finish**

Solve $y''+y=2$ with $y(0)=0$, $y'(0)=1$.

1. **Transform and collect.** The derivative term is $s^2Y-1$, and the input becomes $2/s$.

   $$(s^2+1)Y=1+\frac2s$$
2. **Split and invert.** The forcing term splits into $2/s-2s/(s^2+1)$. The initial slope supplies the sine.

   $$Y=\frac2s-\frac{2s}{s^2+1}+\frac1{s^2+1}$$

**Answer:** $y=2-2\cos t+\sin t$.

<a name="laplace-practice"></a>

## Laplace practice

<a name="a"></a>

### A · Read the table in both directions

**Problem: Practice · A1 · Transform a sum** (introductory)

Find $\mathcal L\{2t^3-3\cos(4t)+5e^{-2t}\}$.

<details><summary>Solution</summary>

1. Use $3!=6$ for the power. The cosine has $s$ on top. The exponential shifts its pole to $-2$.

**Answer:** $12/s^4-3s/(s^2+16)+5/(s+2)$.

</details>

**Problem: Practice · A2 · Match the numerator** (introductory)

Invert $\dfrac{6}{s^3}+\dfrac{10-2s}{s^2+25}$.

<details><summary>Solution</summary>

1. $2/s^3$ gives $t^2$. Split the second fraction. Sine needs $5$ on top, and cosine needs $s$.

**Answer:** $3t^2+2\sin(5t)-2\cos(5t)$.

</details>

**Problem: Practice · A3 · Read the pole** (introductory)

Invert $\dfrac{4}{s-3}-\dfrac{2}{s+3}+\dfrac{7}{s}$.

<details><summary>Solution</summary>

1. Read $s-3$ as growth and $s+3$ as decay. The last term is a constant.

**Answer:** $4e^{3t}-2e^{-3t}+7$.

</details>

<a name="b"></a>

### B · Shift in s

**Problem: Practice · B1 · Transform a growing sinusoid** (introductory)

Find $\mathcal L\{3e^{2t}\sin(4t)\}$.

<details><summary>Solution</summary>

1. Start with $4/(s^2+16)$. Replace both occurrences of $s$ in the table pattern by $s-2$ and keep the factor $3$.

**Answer:** $12/((s-2)^2+16)$.

</details>

**Problem: Practice · B2 · Complete the square and invert** (introductory)

Invert $\dfrac{s+5}{s^2+6s+13}$.

<details><summary>Solution</summary>

1. The denominator is $(s+3)^2+4$. Write the numerator as $(s+3)+2$. The sine has frequency $2$.

**Answer:** $e^{-3t}(\cos(2t)+\sin(2t))$.

</details>

**Problem: Practice · B3 · Shift a power** (introductory)

Invert $\dfrac{18}{(s-1)^4}$.

<details><summary>Solution</summary>

1. $6/s^4$ gives $t^3$. Multiply by $3$ and read $s-1$ as the shift corresponding to $e^t$.

**Answer:** $3t^3e^t$.

</details>

<a name="c"></a>

### C · Partial fractions

**Problem: Practice · C1 · Two distinct poles** (introductory)

Invert $\dfrac{5s+7}{(s+1)(s+3)}$.

<details><summary>Solution</summary>

1. Cover up $s+1$ and evaluate at $-1$ to get $1$. Cover up $s+3$ and evaluate at $-3$ to get $4$.

**Answer:** $e^{-t}+4e^{-3t}$.

</details>

**Problem: Practice · C2 · Repeated pole** (introductory)

Invert $\dfrac{3s+8}{(s+2)^2}$.

<details><summary>Solution</summary>

1. Write $3s+8=3(s+2)+2$. The squared denominator gives a factor of $t$ in time.

**Answer:** $3e^{-2t}+2te^{-2t}$.

</details>

**Problem: Practice · C3 · Linear factor and irreducible quadratic** (introductory)

Invert $\dfrac{2s+7}{(s+1)(s^2+4)}$.

<details><summary>Solution</summary>

1. Use $A/(s+1)+(Bs+C)/(s^2+4)$. At $s=-1$, $A=1$.
2. Matching the $s^2$ and $s$ coefficients gives $B=-1$ and $C=3$. Divide the sine numerator by its frequency $2$.

**Answer:** $e^{-t}-\cos(2t)+\tfrac32\sin(2t)$.

</details>

<a name="d"></a>

### D · Solve the IVP with Laplace

**Problem: Practice · D1 · First order with an input** (introductory)

Solve $y'+3y=6$ with $y(0)=1$.

<details><summary>Solution</summary>

1. Transform to $(s+3)Y=1+6/s$.
2. Split $Y=2/s-1/(s+3)$. At $t=0$ the two terms give $2-1=1$.

**Answer:** $y=2-e^{-3t}$.

</details>

**Problem: Practice · D2 · Two starting values** (introductory)

Solve $y''+5y'+6y=0$ with $y(0)=2$ and $y'(0)=-1$.

<details><summary>Solution</summary>

1. The second derivative contributes $s^2Y-2s+1$ and the first derivative contributes $5(sY-2)$.
2. $Y=(2s+9)/((s+2)(s+3))=5/(s+2)-3/(s+3)$. Check $-10+9=-1$ for the initial slope.

**Answer:** $y=5e^{-2t}-3e^{-3t}$.

</details>

**Problem: Practice · D3 · Repeated denominator and forcing** (introductory)

Solve $y''+4y'+4y=4$ with $y(0)=0$ and $y'(0)=0$.

<details><summary>Solution</summary>

1. Transform to $(s+2)^2Y=4/s$.
2. Use $Y=1/s-1/(s+2)-2/(s+2)^2$. The last term cancels the initial slope of the middle term.

**Answer:** $y=1-e^{-2t}-2te^{-2t}$.

</details>

<a name="linear-systems-notes"></a>

## Linear systems notes

<a name="sa"></a>

### SA · Turn a scalar ODE into a state system

Set $x_1=y$ and $x_2=y'$. The first row is $x_1'=x_2$. Isolate $y''$ to get the second row. The two starting values go into $X$ in the same order.

**Example: Example 5 · Build the matrix and the input**

Convert $y''+3y'+2y=4t$ with $y(0)=2$, $y'(0)=-1$.

1. **Isolate $y''$.** Since $y''=-2y-3y'+4t$, the second row has entries $-2,-3$. The input $4t$ appears in the second derivative equation.

**Answer:** $X'=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}X+\binom{0}{4t}$, $X(0)=(2,-1)^T$.

<a name="sb"></a>

### SB · Find a rate and a direction for each root

Solve $\det(A-\lambda I)=0$. For each real root, plug it into $(A-\lambda I)v=0$ and solve for a nonzero vector. Check that $Av=\lambda v$. Each valid direction gives a solution $e^{\lambda t}v$.

**Example: Example 6 · Get eigenvectors without guessing**

Use the homogeneous matrix from SA.

1. **Find the rates.** The polynomial is $\lambda^2+3\lambda+2$, so the rates are $-1,-2$.
2. **Find the directions.** The first row is $-\lambda v_1+v_2=0$. Set $v_1=1$ here. The second row checks the same direction.

**Answer:** $v_{-1}=(1,-1)^T$ and $v_{-2}=(1,-2)^T$.

<a name="sc"></a>

### SC · Use the starting state to find the weights

For two distinct real roots, write one term per mode. With data at zero, both exponentials become $1$. Match the two coordinates and substitute the weights back into $X(t)$.

$$X(t)=c_1e^{\lambda_1t}v_1+c_2e^{\lambda_2t}v_2$$

**Example: Example 7 · Solve the homogeneous IVP**

Use the modes in SB to solve $X'=AX$ with $X(0)=(2,-1)^T$.

1. **Match both coordinates.** $c_1+c_2=2$ and $-c_1-2c_2=-1$ give $c_1=3,\ c_2=-1$.
2. **Read the state.** If asked for $y(t)$, take the top component and check that its derivative at zero is $-1$.

**Answer:** $X=3e^{-t}(1,-1)^T-e^{-2t}(1,-2)^T$.

<a name="sd"></a>

### SD · Sketch the motion and label the arrows

| Eigenvalues | What to draw |
|---|---|
| Two negative real roots | Stable node. Both eigenvector lines point in. |
| Two positive real roots | Unstable node. Both eigenvector lines point out. |
| Opposite real signs | Saddle. The negative line points in and the positive line points out. |
| Complex pair | Spiral in for negative real part, out for positive. Pure imaginary gives closed curves. |

Label the horizontal axis $x_1$ and the vertical axis $x_2$. For a spiral or center, compute $A(1,0)^T$. An up arrow on the right means counterclockwise. A down arrow means clockwise.

**Example: Example 8 · Turn the eigenpairs into a sketch**

Sketch the homogeneous portrait from SB and mark the curve through $(2,-1)$.

1. **Draw the lines.** Draw $x_2=-x_1$ and $x_2=-2x_1$, with inward arrows on both sides of the origin.
2. **Mark the starting motion.** $A(2,-1)^T=(-1,-1)^T$, so the initial arrow points down and left.
3. **Mark the approach.** The term $3e^{-t}(1,-1)^T$ in SC fades more slowly and sets the direction near zero.

**Answer:** Stable node. The marked curve approaches along the lower-right ray of $x_2=-x_1$.

<a name="linear-systems-practice"></a>

## Linear systems practice

<a name="a"></a>

### A · Write the state and the matrix

**Problem: Practice · A1 · Normalize first** (introductory)

Write $2y''+6y'-8y=4e^t$ as $X'=AX+g(t)$ with $y(0)=-1$, $y'(0)=2$.

<details><summary>Solution</summary>

1. Isolate $y''=4y-3y'+2e^t$. Put the forcing in the second row.

**Answer:** $A=\begin{pmatrix}0&1\\4&-3\end{pmatrix}$, $g=(0,2e^t)^T$, $X(0)=(-1,2)^T$.

</details>

**Problem: Practice · A2 · Read the ODE back** (introductory)

For $X'=\begin{pmatrix}0&1\\-5&2\end{pmatrix}X+(0,t)^T$ and $X(2)=(1,4)^T$, write the scalar IVP for $y=x_1$.

<details><summary>Solution</summary>

1. The first row gives $x_2=y'$. Replace $x_2'$ by $y''$ in the second row.

**Answer:** $y''-2y'+5y=t$, $y(2)=1$, $y'(2)=4$.

</details>

<a name="b"></a>

### B · Find eigenvalues and eigenvectors

**Problem: Practice · B1 · Coupled entries** (introductory)

Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$.

<details><summary>Solution</summary>

1. The trace is $7$ and the determinant is $10$, giving roots $5,2$.
2. The first row gives $v_2=(\lambda-4)v_1$. Set $v_1=1$ and check the second row.

**Answer:** $\lambda=5$ with $(1,1)^T$ and $\lambda=2$ with $(1,-2)^T$.

</details>

**Problem: Practice · B2 · A direction on a coordinate axis** (introductory)

Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}-2&3\\0&1\end{pmatrix}$.

<details><summary>Solution</summary>

1. The diagonal gives the eigenvalues. For $-2$ the lower row gives $v_2=0$. For $1$ the first row gives $v_2=v_1$.

**Answer:** $\lambda=-2$ with $(1,0)^T$ and $\lambda=1$ with $(1,1)^T$.

</details>

<a name="c"></a>

### C · Solve the system

**Problem: Practice · C1 · Fit two weights** (introductory)

Solve $x'=2x+y,\ y'=3y$ with $(x(0),y(0))=(4,1)$.

<details><summary>Solution</summary>

1. The triangular matrix gives $2$ with $(1,0)^T$ and $3$ with $(1,1)^T$.
2. The second component at zero fixes the $e^{3t}$ weight at $1$. The first fixes the remaining weight at $3$.

**Answer:** $X=3e^{2t}(1,0)^T+e^{3t}(1,1)^T$.

</details>

**Problem: Practice · C2 · Start on one eigenvector line** (introductory)

Solve $X'=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}X$ from $(3,-3)$.

<details><summary>Solution</summary>

1. The two modes have rates $-1$ and $-3$ with directions $(1,1)^T$ and $(1,-1)^T$.
2. The start is exactly $3(1,-1)^T$, so the weight of the slow mode is zero.

**Answer:** $X=3e^{-3t}(1,-1)^T$.

</details>

**Problem: Practice · C3 · Recover the original scalar function** (introductory)

Use a state matrix to solve $y''+4y'+3y=0$ with $y(0)=1$, $y'(0)=-2$.

<details><summary>Solution</summary>

1. The second row of $A$ is $(-3,-4)$, and the rates are $-1,-3$. Use vectors $(1,-1)^T$ and $(1,-3)^T$.
2. Match the starting values with $c_1+c_2=1$, $-c_1-3c_2=-2$. Both weights are $1/2$. Read the first entry.

**Answer:** $y=\tfrac12 e^{-t}+\tfrac12 e^{-3t}$.

</details>

<a name="d"></a>

### D · Classify and sketch

**Problem: Practice · D1 · Give both arrows for a saddle** (introductory)

Sketch $X'=\begin{pmatrix}2&0\\0&-1\end{pmatrix}X$. Show the trajectory through $(1,2)$.

<details><summary>Solution</summary>

1. The horizontal line points out and the vertical line points in. At $(1,2)$ the velocity is $(2,-2)$.
2. The trajectory is $(e^{2t},2e^{-t})^T$. It stays in the first quadrant, moving down and right.

**Answer:** Saddle. Draw the positive-time curve bending toward the horizontal axis.

</details>

**Problem: Practice · D2 · Classify a spiral and show rotation** (introductory)

Classify the origin and sketch arrows for $x'=-2x+3y,\ y'=-3x-2y$.

<details><summary>Solution</summary>

1. $(\lambda+2)^2+9=0$ gives $-2\pm3j$. The real part is negative.
2. From $(1,0)$ the arrow is $(-2,-3)$, so the curve goes down from the right axis.

**Answer:** Clockwise spiral sink.

</details>

**Problem: Practice · D3 · Find the slow approach** (introductory)

For $x'=-x,\ y'=-4y$, sketch the trajectory from $(1,1)$ and give its tangent direction near zero.

<details><summary>Solution</summary>

1. Both coordinate axes have inward arrows. The trajectory is $(e^{-t},e^{-4t})^T$, so $y=x^4$ for this start.
2. $e^{-t}$ decays more slowly. The curve becomes tangent to the horizontal axis.

**Answer:** Stable node. The marked curve approaches the origin from the first quadrant along the slow horizontal direction.

</details>

<a name="mixed-check"></a>

## Mixed check

Give yourself 20 minutes for the four questions. Decide the method before opening any solution.

**Problem: Practice · M1** (introductory)

Invert $\dfrac{4s+1}{s^2-2s+5}$.

<details><summary>Solution</summary>

1. Complete the square to get $(s-1)^2+4$. The top becomes $4(s-1)+5$. Use frequency $2$ and growth $e^t$.

**Answer:** $e^t(4\cos(2t)+\tfrac52\sin(2t))$.

</details>

**Problem: Practice · M2** (introductory)

Use Laplace to solve $y''+4y=8$ with $y(0)=1,\ y'(0)=-2$.

<details><summary>Solution</summary>

1. $(s^2+4)Y=s-2+8/s$.
2. Split $8/(s(s^2+4))=2/s-2s/(s^2+4)$. Combine the cosine terms before inverting.

**Answer:** $y=2-\cos(2t)-\sin(2t)$.

</details>

**Problem: Practice · M3** (introductory)

Find $X(t)$ for $x'=y,\ y'=2x+y$ from $(0,3)$, then sketch the two invariant lines and their arrows.

<details><summary>Solution</summary>

1. The characteristic equation is $(\lambda-2)(\lambda+1)=0$. Pick $(1,2)^T$ and $(1,-1)^T$.
2. The initial first entry makes the weights opposite. The second entry gives $2c_+-c_-=3$, so use $1,-1$.
3. The line $y=2x$ points out. The line $y=-x$ points in.

**Answer:** $X=e^{2t}(1,2)^T-e^{-t}(1,-1)^T$. The origin is a saddle.

</details>

**Problem: Practice · M4** (introductory)

For $x'=-2y,\ y'=2x$, sketch the trajectory through $(0,2)$ with a direction arrow.

<details><summary>Solution</summary>

1. The roots are $\pm2j$, giving a center. The arrow on the right is up, so rotation is counterclockwise.
2. $x^2+y^2$ stays constant because its derivative is $2x(-2y)+2y(2x)=0$.

**Answer:** Counterclockwise circle of radius 2. At the given start on the top of the circle, the arrow points left.

</details>

If you missed a question, redo one from the same group without looking. Then retry the missed question from a blank page.

<details><summary>Exam formula sheet</summary>

**Linearity**

$\displaystyle \alpha g(t)+\beta h(t) \xleftrightarrow{\mathcal{L}} \alpha G(s)+\beta H(s)$

**Time delay**

$\displaystyle g(t-t_0) \xleftrightarrow{\mathcal{L}} G(s)e^{-st_0}, t_0>0$

**Exponential shift**

$\displaystyle e^{s_0t}g(t) \xleftrightarrow{\mathcal{L}} G(s-s_0)$

**Convolution**

$\displaystyle g(t)*h(t) \xleftrightarrow{\mathcal{L}} G(s)H(s)$

**Final value theorem**

$\displaystyle \lim_{t\to\infty}g(t)=\lim_{s\to0}sG(s) \underline{\text{if both limits exist}}$

**Unit impulse**

$\displaystyle \delta(t) \xleftrightarrow{\mathcal{L}} 1, \text{All }s$

**Initial value theorem**

$\displaystyle g(0^+)=\lim_{s\to\infty}sG(s)$

**Multiplication by −t**

$\displaystyle -tg(t) \xleftrightarrow{\mathcal{L}} \frac{d}{ds}(G(s))$

**Unit step**

$\displaystyle u(t) \xleftrightarrow{\mathcal{L}} 1/s, \mathrm{Re}(s)>0$

**Time scaling**

$\displaystyle g(at) \xleftrightarrow{\mathcal{L}} (1/a)G(s/a), a>0$

**Reciprocal time scaling**

$\displaystyle (1/a)g(t/a) \xleftrightarrow{\mathcal{L}} G(as), a>0$

**First time derivative**

$\displaystyle \frac{d}{dt}(g(t)) \xleftrightarrow{\mathcal{L}} sG(s)-g(0^-)$

**Nth time derivative**

$\displaystyle \frac{d^N}{dt^N}(g(t))$

$\displaystyle \xleftrightarrow{\mathcal{L}} s^NG(s)$

$\displaystyle {}-\sum_{n=1}^N s^{N-n}\left[\frac{d^{n-1}}{dt^{n-1}}(g(t))\right]_{t=0^-}$

**Power of t**

$\displaystyle t^n u(t) \xleftrightarrow{\mathcal{L}} \frac{n!}{s^{n+1}}, \mathrm{Re}(s)>0$

**Exponentially weighted power**

$\displaystyle t^n e^{-\alpha t}u(t) \xleftrightarrow{\mathcal{L}} \frac{n!}{(s+\alpha)^{n+1}}, \mathrm{Re}(s)>-\alpha$

**Time integration**

$\displaystyle \int_{0^-}^{t}g(\tau)\,d\tau \xleftrightarrow{\mathcal{L}} G(s)/s$

**Damped sine**

$\displaystyle e^{-\alpha t}\sin(\omega_n t)u(t)$

$\displaystyle \xleftrightarrow{\mathcal{L}} \frac{\omega_n}{(s+\alpha)^2+\omega_n^2},$

$\displaystyle \mathrm{Re}(s)>-\alpha$

**Forward and inverse transforms**

$\displaystyle g(t)=\frac{1}{j2\pi}\int_{\sigma-j\infty}^{\sigma+j\infty}G(s)e^{st}\,ds$

$\displaystyle \xleftrightarrow{\mathcal{L}} G(s)=\int_{0^-}^{\infty}g(t)e^{-st}\,dt$

**Damped cosine**

$\displaystyle e^{-\alpha t}\cos(\omega_n t)u(t)$

$\displaystyle \xleftrightarrow{\mathcal{L}} \frac{s+\alpha}{(s+\alpha)^2+\omega_n^2},$

$\displaystyle \mathrm{Re}(s)>-\alpha$

</details>
