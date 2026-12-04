r"""Test 3 - Practice Sets: two exam-style sets covering Questions 1-3 (written 2026-11-19, the night before Test 3).

Set 1 (8 questions, do now) and Set 2 (6 questions, morning of the test). Extra weight on integration bounds,
conditional CDFs (lower bound = smallest value given the condition) and exponentials, which the user said they
struggle with. Every solution follows the user's order: formula -> variable -> bounds -> substitute -> integrate ->
answer with support -> why this method. Preferred methods: division formula for conditionals, general conditional
CDF first then 1-F for "greater than", E with the same bounds as the marginal, independence by f = fX fY.
"""
from lib226 import Doc, S

D = Doc('t3p', 'Test 3 - Practice Sets', ['joint_pmf', 'joint_pdf', 'marginal', 'independence', 'conditional_pmf',
                                          'conditional_pdf', 'conditional_cdf', 'conditional_expectation'])

D.P(r'**Two practice sets for Test 3.** Each set has every question type the test asks: Question 1 (marginals, independence), Question 2 (discrete conditionals, conditional expectation), Question 3 (continuous conditionals).')
D.L([r'**Set 1 · Do it now** (8 questions). Extra Question 3 practice: bounds and conditional CDFs.',
     r'**Set 2 · Morning of the test** (6 questions). A shorter run through everything.'])
D.CO('tip', r'''Every solution goes in the same order: **Formula** → **Integrate over** → **Bounds** → **Substitute** → **Integrate** → **Answer** (with where it is valid) → **Why this method**.''')

# =====================================================================================================
D.H('Before you start · Bounds in one place')
D.P(r'**Rule for any single integral:** freeze the other variable as a number, then list every inequality on the variable you integrate.')
D.L([r'**Lower bound** = the biggest of the lower limits.',
     r'**Upper bound** = the smallest of the upper limits.',
     r'If a limit contains the frozen variable (like $x$), that is fine: it is a number for now.'], ordered=True)
D.P(r'**Example:** the region $0<x<y<1$.')
D.T(['You integrate', 'Freeze', 'Inequalities', 'Bounds'],
    [[r'$y$ (for $f_X$)', r'$x$', r'$y>x$, $y<1$', r'$\int_x^1\,dy$'],
     [r'$x$ (for $f_Y$)', r'$y$', r'$x>0$, $x<y$', r'$\int_0^y\,dx$']])
D.REGION('Same region, two slices', '(x>0)*(y>x)*(y<1)', x=(-0.1, 1.15), y=(-0.1, 1.15),
         extra=['slider s 0.05 0.95 0.4 label="frozen value"', 'curve "x" from=0 to=1 color=0 dash label="$y=x$"',
                'segment "s" "s" "s" "1" color=2 label="freeze $x$: $y$ from $x$ to $1$"',
                'segment "0" "s" "s" "s" color=3 label="freeze $y$: $x$ from $0$ to $y$"'],
         intro=r'Why do $f_X$ and $f_Y$ have different bounds? Move the frozen value and watch both slices.')
D.P(r'**Which thing does the question want?**')
D.T(['The question says', 'You compute', 'Integrate over', 'Bounds'],
    [[r'$f_X(x)$, "marginal of $X$"', r'$\int f_{X,Y}\,dy$', r'$y$', r'all $y$ allowed at that $x$'],
     [r'$f_{Y|X}(y\mid x)$', r'$f_{X,Y}/f_X$', r'nothing', r'same $y$ range as $f_X$'],
     [r'$F_{Y|X}(y\mid x)$, $P(Y\le a\mid X=x)$', r'$\int f_{Y|X}(t\mid x)\,dt$', r'$t$ (stands in for $y$)', r'smallest $y$ allowed given $x$ → $y$'],
     [r'$P(Y>a\mid X=x)$', r'$1-F_{Y|X}(a\mid x)$', r'nothing new', r'—'],
     [r'$E[Y\mid X=x]$', r'$\int y\,f_{Y|X}\,dy$', r'$y$', r'same as $f_X$'],
     [r'$P(X<Y)$, no "given"', r'$\iint f_{X,Y}$', r'both', r'outer: full range; inner: edge → line']])
D.L([r'**PDF** = a height. You get a conditional PDF by dividing, no integral.',
     r'**CDF** = area up to a point. One case for each piece: $0$ below the support, the formula inside, $1$ above (if there is a top). An exponential has no top, so only two cases. A discrete CDF has one case per jump.',
     r'**"Given $X=x$"** means $x$ is a fixed number. Only $y$ moves.'])

# =====================================================================================================
# SET 1
# =====================================================================================================
D.H('Set 1 · Do it now')

# ---------------------------------------------------------------------------------- Question 1 type
D.H('Question 1 type · Marginals and independence', level=2)

D.Q('[10 marks] A table with $c$',
    r'$X\in\{1,2,3\}$ and $Y\in\{1,2\}$ have joint PMF $p_{X,Y}(x,y)=c\,(x+y)$. (a) Write the joint PMF table and find $c$. (2 marks) (b) Find $p_X(x)$ and $p_Y(y)$. (3 marks) (c) Are $X$ and $Y$ independent? (2 marks) (d) Find $F_X(2)$. (1 mark) (e) Find $P(X\ge2,\ Y=2)$. (2 marks)',
    [S(r'(a) **Table:** put each pair into $c(x+y)$.', r'\begin{array}{c|ccc}&x=1&x=2&x=3\\\hline y=1&2c&3c&4c\\ y=2&3c&4c&5c\end{array}'),
     S(r'**Formula:** all cells add to $1$.', r'2c+3c+4c+3c+4c+5c=21c=1\quad\Rightarrow\quad c=\frac1{21}'),
     S(r'(b) **Formula:** $p_X(x)=\sum_y p_{X,Y}(x,y)$. Sum over $y$ = add down each column.', (r'p_X(1)=\frac{2+3}{21}=\frac5{21}', r'p_X(2)=\frac{3+4}{21}=\frac7{21}=\frac13', r'p_X(3)=\frac{4+5}{21}=\frac9{21}=\frac37')),
     S(r'$p_Y(y)=\sum_x p_{X,Y}(x,y)$. Sum over $x$ = add across each row.', (r'p_Y(1)=\frac{2+3+4}{21}=\frac9{21}=\frac37', r'p_Y(2)=\frac{3+4+5}{21}=\frac{12}{21}=\frac47')),
     S(r'**Check:** each marginal adds to $1$.', r'\frac{5+7+9}{21}=1,\qquad\frac{9+12}{21}=1'),
     S(r'(c) **Test:** is $p_{X,Y}(x,y)=p_X(x)\,p_Y(y)$? Try the cell $(1,1)$.', (r'p_{X,Y}(1,1)=\frac2{21}\approx0.0952', r'p_X(1)\,p_Y(1)=\frac5{21}\cdot\frac37=\frac{15}{147}=\frac5{49}\approx0.1020')),
     S(r'Not equal → **dependent**. **Why:** independence needs equality in **every** cell, so one failing cell proves dependence.'),
     S(r'(d) **Formula:** $F_X(x)=\sum_{t\le x}p_X(t)$. Add $p_X$ for $t=1,2$.', r'F_X(2)=\frac5{21}+\frac7{21}=\frac{12}{21}=\frac47'),
     S(r'(e) A **joint** probability: add the joint cells where both hold, $x\ge2$ **and** $y=2$: cells $(2,2)$ and $(3,2)$.', r'P(X\ge2,\ Y=2)=\frac4{21}+\frac5{21}=\frac9{21}=\frac37'),
     S(r'**Why this method:** an "and" question about both variables uses the joint table directly, not the marginals.')],
    r'(a) $c=\tfrac1{21}$ (b) $p_X=\tfrac5{21},\tfrac13,\tfrac37$; $p_Y=\tfrac37,\tfrac47$ (c) dependent (d) $\tfrac47$ (e) $\tfrac37$')

D.Q('[10 marks] A square, then $P(X<Y)$',
    r'$f_{X,Y}(x,y)=c\,(x+2y)$ for $0<x<1,\ 0<y<1$, and $0$ otherwise. (a) Find $c$. (2 marks) (b) Find $f_X(x)$ and $f_Y(y)$. (3 marks) (c) Are $X$ and $Y$ independent? (2 marks) (d) Find $P(X<Y)$. (3 marks)',
    [S(r'(a) **Formula:** total probability is $1$. **Bounds:** a square, so both run $0$ to $1$ (plain numbers).', r'\int_0^1\!\!\int_0^1 c\,(x+2y)\,dx\,dy=1'),
     S(r'**Inner** (over $x$, $y$ frozen): $2y$ is a constant here.', r'\int_0^1(x+2y)\,dx=\Big[\frac{x^2}{2}+2xy\Big]_0^1=\Big(\frac12+2y\Big)-0=\frac12+2y'),
     S(r'**Outer** (over $y$).', (r'\int_0^1\Big(\frac12+2y\Big)dy=\Big[\frac y2+y^2\Big]_0^1=\frac12+1=\frac32', r'c\cdot\frac32=1\quad\Rightarrow\quad c=\frac23')),
     S(r'(b) **Formula:** $f_X(x)=\int f_{X,Y}\,dy$. **Integrate over** $y$; $x$ is a constant. **Bounds:** freeze $x$; $y$ runs $0$ to $1$.', (r'f_X(x)=\frac23\int_0^1(x+2y)\,dy=\frac23\Big[xy+y^2\Big]_0^1', r'=\frac23(x+1),\qquad0<x<1\ (0\text{ otherwise})')),
     S(r'$f_Y(y)=\int f_{X,Y}\,dx$. **Integrate over** $x$, bounds $0$ to $1$. The inner integral from (a) is reused.', r'f_Y(y)=\frac23\Big(\frac12+2y\Big)=\frac13+\frac43y=\frac{1+4y}{3},\qquad0<y<1'),
     S(r'(c) **Test:** $f_{X,Y}\overset?=f_Xf_Y$. Multiply the marginals.', r'f_X(x)f_Y(y)=\frac23(x+1)\cdot\frac{1+4y}3=\frac29(x+1)(1+4y)'),
     S(r'The product has an $xy$ term, $f_{X,Y}$ does not. Confirm with a point, $(\tfrac14,\tfrac14)$:', r'f_{X,Y}\big(\tfrac14,\tfrac14\big)=\frac23\cdot\frac34=\frac12\qquad f_X\big(\tfrac14\big)f_Y\big(\tfrac14\big)=\frac56\cdot\frac23=\frac59'),
     S(r'$\tfrac12\ne\tfrac59$ → **dependent**. **Careful:** at $x=\tfrac12$ (or $y=\tfrac12$) the two sides happen to match. One matching point proves nothing; one failing point proves dependence.'),
     S(r'(d) **Formula:** $P(X<Y)=\iint_{x<y}f_{X,Y}\,dx\,dy$: the part of the square above the line $y=x$.'),
     S(r'**Bounds:** outer $y$ from $0$ to $1$. Inner: freeze $y$; $x>0$ and $x<y$ → $x$ from $0$ to $y$.', r'P(X<Y)=\frac23\int_0^1\!\!\int_0^y(x+2y)\,dx\,dy'),
     S(r'**Inner.**', r'\int_0^y(x+2y)\,dx=\Big[\frac{x^2}2+2xy\Big]_0^y=\frac{y^2}2+2y^2=\frac52y^2'),
     S(r'**Outer.**', r'\frac23\int_0^1\frac52y^2\,dy=\frac23\cdot\frac52\cdot\Big[\frac{y^3}3\Big]_0^1=\frac53\cdot\frac13=\frac59'),
     S(r'**Why this method:** $P(X<Y)$ has no "given", so it is a joint probability: a double integral of $f_{X,Y}$ over the part of the support where $x<y$.')],
    r'(a) $c=\tfrac23$ (b) $f_X=\tfrac23(x+1)$, $f_Y=\tfrac{1+4y}3$, both on $(0,1)$ (c) dependent (d) $\tfrac59$')

D.Q('[10 marks] A triangle that goes to infinity',
    r'$f_{X,Y}(x,y)=c\,e^{-x-y}$ for $0<x<y$, and $0$ otherwise. (a) Find $c$. (3 marks) (b) Find $f_X(x)$ and $f_Y(y)$. (3 marks) (c) Are $X$ and $Y$ independent? (2 marks) (d) Find $P(Y<1)$. (2 marks)',
    [S(r'(a) **Formula:** total probability is $1$. **Bounds:** inner over $y$ with $x$ frozen: $y>x$, no upper limit → $x$ to $\infty$. Outer: $x$ from $0$ to $\infty$.', r'\int_0^\infty\!\!\int_x^\infty c\,e^{-x}e^{-y}\,dy\,dx=1'),
     S(r'**Inner:** $e^{-x}$ is a constant, pull it out. $\int e^{-y}dy=-e^{-y}$.', r'e^{-x}\Big[-e^{-y}\Big]_x^\infty=e^{-x}\big(0-(-e^{-x})\big)=e^{-x}e^{-x}=e^{-2x}'),
     S(r'**Outer.** $\int e^{-2x}dx=-\tfrac12e^{-2x}$.', (r'c\int_0^\infty e^{-2x}\,dx=c\Big[-\frac12e^{-2x}\Big]_0^\infty=c\Big(0+\frac12\Big)=\frac c2', r'\frac c2=1\quad\Rightarrow\quad c=2')),
     S(r'(b) **$f_X$:** integrate over $y$, bounds $x$ to $\infty$. Same inner integral as (a), times $c=2$.', r'f_X(x)=2\int_x^\infty e^{-x}e^{-y}\,dy=2e^{-2x},\qquad x>0'),
     S(r'**$f_Y$:** integrate over $x$. **Bounds:** freeze $y$; $x>0$ and $x<y$ → $0$ to $y$. Now $e^{-y}$ is the constant.', (r'f_Y(y)=2e^{-y}\int_0^ye^{-x}\,dx=2e^{-y}\Big[-e^{-x}\Big]_0^y=2e^{-y}\big(-e^{-y}+1\big)', r'=2e^{-y}-2e^{-2y},\qquad y>0')),
     S(r'(c) **Test** $f_{X,Y}\overset?=f_Xf_Y$ at a point **outside** the triangle but inside both marginals, e.g. $(x,y)=(2,1)$ (there $x>y$).', r'f_{X,Y}(2,1)=0\qquad f_X(2)\,f_Y(1)=2e^{-4}\cdot\big(2e^{-1}-2e^{-2}\big)>0'),
     S(r'$0\ne$ positive → **dependent**. **Why:** a support that is not a rectangle always fails at such a point.'),
     S(r'(d) **Formula:** $P(Y<1)=F_Y(1)=\int_{-\infty}^1f_Y(t)\,dt$. **Bounds:** $Y>0$, so $0$ to $1$.', (r'\int_0^1\big(2e^{-y}-2e^{-2y}\big)dy=\Big[-2e^{-y}+e^{-2y}\Big]_0^1', r'=\big(-2e^{-1}+e^{-2}\big)-\big(-2+1\big)=1-2e^{-1}+e^{-2}\approx0.400')),
     S(r'**Why this method:** $P(Y<1)$ is about $Y$ alone, so use the marginal $f_Y$ from (b) and a one-variable integral.')],
    r'(a) $c=2$ (b) $f_X=2e^{-2x}$ ($x>0$), $f_Y=2e^{-y}-2e^{-2y}$ ($y>0$) (c) dependent (d) $1-2e^{-1}+e^{-2}\approx0.400$')

# ---------------------------------------------------------------------------------- Question 2 type
D.H('Question 2 type · Discrete conditionals', level=2)

D.Q('[10 marks] A table, given a row',
    r'''The joint PMF of $X$ and $Y$ is:

| | $X=0$ | $X=1$ | $X=2$ |
|---|---|---|---|
| $Y=1$ | 0.10 | 0.20 | 0.10 |
| $Y=2$ | 0.05 | 0.15 | 0.20 |
| $Y=3$ | 0.05 | 0.05 | 0.10 |

(a) Find $p_{X|Y}(x\mid 2)$. (2 marks) (b) Find $F_{X|Y}(x\mid 2)$ and $P(X\le1\mid Y=2)$. (2 marks) (c) Find $E[X\mid Y=2]$. (2 marks) (d) Find $E[X\mid Y=1]$ and $E[X\mid Y=3]$. What does this say about independence? (2 marks) (e) Find $E[X]$ from the conditional means. (2 marks)''',
    [S(r'(a) **Formula:** $p_{X|Y}(x\mid y)=\dfrac{p_{X,Y}(x,y)}{p_Y(y)}$. First $p_Y(2)$ = the $Y=2$ row sum.', r'p_Y(2)=0.05+0.15+0.20=0.40'),
     S(r'**Divide** each cell of the row by $0.40$.', (r'p_{X|Y}(0\mid2)=\frac{0.05}{0.40}=\frac18', r'p_{X|Y}(1\mid2)=\frac{0.15}{0.40}=\frac38', r'p_{X|Y}(2\mid2)=\frac{0.20}{0.40}=\frac12')),
     S(r'**Check:** $\tfrac18+\tfrac38+\tfrac12=1$ ✓.'),
     S(r'(b) **Formula:** $F_{X|Y}(x\mid2)=\sum_{t\le x}p_{X|Y}(t\mid2)$. Running total; one case per jump, so **four** cases here.', r'F_{X|Y}(x\mid2)=\begin{cases}0,&x<0\\ \frac18,&0\le x<1\\ \frac12,&1\le x<2\\1,&x\ge2\end{cases}'),
     S(r'**Plug in** $x=1$.', r'P(X\le1\mid Y=2)=F_{X|Y}(1\mid2)=\frac12'),
     S(r'(c) **Formula:** $E[X\mid Y=2]=\sum_x x\,p_{X|Y}(x\mid2)$.', r'0\cdot\frac18+1\cdot\frac38+2\cdot\frac12=\frac38+1=\frac{11}8'),
     S(r'(d) Same two steps for the other rows. $p_Y(1)=0.40=\tfrac25$, $p_Y(3)=0.20=\tfrac15$.', (r'p_{X|Y}(\cdot\mid1)=\frac14,\ \frac12,\ \frac14', r'E[X\mid Y=1]=0\cdot\frac14+1\cdot\frac12+2\cdot\frac14=1', r'p_{X|Y}(\cdot\mid3)=\frac14,\ \frac14,\ \frac12', r'E[X\mid Y=3]=0\cdot\frac14+1\cdot\frac14+2\cdot\frac12=\frac54')),
     S(r'The conditional mean **changes with $y$** ($1$, $\tfrac{11}8$, $\tfrac54$) → **dependent**. **Why:** if they were independent, every $E[X\mid Y=y]$ would equal the same $E[X]$.'),
     S(r'(e) **Total expectation:** weight each conditional mean by $p_Y(y)$.', (r'E[X]=\sum_yE[X\mid Y=y]\,p_Y(y)', r'=1\cdot\frac25+\frac{11}8\cdot\frac25+\frac54\cdot\frac15', r'=\frac25+\frac{11}{20}+\frac14=\frac{8+11+5}{20}=\frac{24}{20}=\frac65')),
     S(r'**Check** with $p_X$ (column sums $\tfrac15,\ \tfrac25,\ \tfrac25$).', r'E[X]=0\cdot\frac15+1\cdot\frac25+2\cdot\frac25=\frac65\ \checkmark'),
     S(r'**Why this method:** "given $Y=2$" fixes one row; dividing by the row sum makes that row a full PMF, and the formula sheet sums do the rest.')],
    r'(a) $\tfrac18,\ \tfrac38,\ \tfrac12$ (b) $0,\ \tfrac18,\ \tfrac12,\ 1$; $\tfrac12$ (c) $\tfrac{11}8$ (d) $1$ and $\tfrac54$; dependent (e) $\tfrac65$')

D.Q('[10 marks] Two four-sided dice, the maximum',
    r'Roll a fair four-sided die (faces $1,2,3,4$) twice. Let $X$ = the first roll and $Y$ = the larger of the two rolls. (a) Find $p_{X,Y}(x,3)$ for every $x$, and $p_Y(3)$. (2 marks) (b) Find $p_{X|Y}(x\mid3)$. (2 marks) (c) Find $F_{X|Y}(x\mid3)$, then $P(X\le2\mid Y=3)$ and $P(X>1\mid Y=3)$. (2 marks) (d) Find $E[X\mid Y=3]$. (2 marks) (e) Find $\operatorname{Var}(X\mid Y=3)$. (2 marks)',
    [S(r'(a) **List the outcomes:** 16 equally likely pairs, $\tfrac1{16}$ each. $Y=3$ means the larger roll is $3$:', r'(1,3),\ (2,3),\ (3,1),\ (3,2),\ (3,3)'),
     S(r'**Sort them by the first roll $X$.**', (r'p_{X,Y}(1,3)=\frac1{16},\quad p_{X,Y}(2,3)=\frac1{16}', r'p_{X,Y}(3,3)=\frac3{16},\quad p_{X,Y}(4,3)=0', r'p_Y(3)=\frac{1+1+3+0}{16}=\frac5{16}')),
     S(r'(b) **Formula:** $p_{X|Y}(x\mid3)=\dfrac{p_{X,Y}(x,3)}{p_Y(3)}$. The $\tfrac1{16}$’s cancel.', (r'p_{X|Y}(1\mid3)=\frac15,\quad p_{X|Y}(2\mid3)=\frac15', r'p_{X|Y}(3\mid3)=\frac35,\quad p_{X|Y}(4\mid3)=0')),
     S(r'(c) **Formula:** running total of (b).', r'F_{X|Y}(x\mid3)=\begin{cases}0,&x<1\\ \frac15,&1\le x<2\\ \frac25,&2\le x<3\\1,&x\ge3\end{cases}'),
     S(r'**$\le$:** plug in. **$>$:** one minus the CDF.', (r'P(X\le2\mid Y=3)=F_{X|Y}(2\mid3)=\frac25', r'P(X>1\mid Y=3)=1-F_{X|Y}(1\mid3)=1-\frac15=\frac45')),
     S(r'(d) **Formula:** $E[X\mid Y=3]=\sum_x x\,p_{X|Y}(x\mid3)$.', r'1\cdot\frac15+2\cdot\frac15+3\cdot\frac35=\frac{1+2+9}5=\frac{12}5=2.4'),
     S(r'(e) **$E[g(X)\mid Y=3]$ with $g(x)=x^2$:** same sum, $x^2$ in front.', r'E[X^2\mid Y=3]=1\cdot\frac15+4\cdot\frac15+9\cdot\frac35=\frac{1+4+27}5=\frac{32}5'),
     S(r'**Subtract** the mean squared.', r'\operatorname{Var}(X\mid Y=3)=\frac{32}5-\Big(\frac{12}5\Big)^2=\frac{160}{25}-\frac{144}{25}=\frac{16}{25}=0.64'),
     S(r'**Why this method:** with an experiment, build only the joint cells you need (the $Y=3$ row) by listing outcomes, then use the same division and sums as with a table.')],
    r'(a) $\tfrac1{16},\tfrac1{16},\tfrac3{16},0$; $p_Y(3)=\tfrac5{16}$ (b) $\tfrac15,\tfrac15,\tfrac35,0$ (c) $\tfrac25$; $\tfrac45$ (d) $\tfrac{12}5$ (e) $\tfrac{16}{25}$')

# ---------------------------------------------------------------------------------- Question 3 type
D.H('Question 3 type · Continuous conditionals', level=2)

D.Q('[10 marks] Both directions on one triangle',
    r'$f_{X,Y}(x,y)=6x$ for $0<x<y<1$, and $0$ otherwise. (a) Find $f_Y(y)$ and $f_{X|Y}(x\mid y)$. (2 marks) (b) Find $F_{X|Y}(x\mid y)$ and $P(X>\tfrac14\mid Y=\tfrac12)$. (3 marks) (c) Find $E[X\mid Y=y]$. (2 marks) (d) Find $f_X(x)$, $f_{Y|X}(y\mid x)$ and $F_{Y|X}(y\mid x)$. (3 marks)',
    [S(r'(a) **Formula:** $f_Y(y)=\int f_{X,Y}\,dx$. **Integrate over** $x$; $y$ is a constant.'),
     S(r'**Bounds:** freeze $y$. Inequalities on $x$: $x>0$ and $x<y$ → $0$ to $y$.', r'f_Y(y)=\int_0^y6x\,dx=\Big[3x^2\Big]_0^y=3y^2,\qquad0<y<1'),
     S(r'**Divide** (formula sheet).', (r'f_{X|Y}(x\mid y)=\frac{f_{X,Y}(x,y)}{f_Y(y)}=\frac{6x}{3y^2}=\frac{2x}{y^2}', r'0<x<y\quad(0<y<1)')),
     S(r'(b) **Formula:** $F_{X|Y}(x\mid y)=\int_{\text{lowest}}^{x}f_{X|Y}(t\mid y)\,dt$. **Bounds:** given $Y=y$, the smallest $X$ can be is $0$; the top is the value tested, $x$.', r'\int_0^x\frac{2t}{y^2}\,dt=\frac1{y^2}\Big[t^2\Big]_0^x=\frac{x^2}{y^2}'),
     S(r'**All cases:** $0$ below the slice, $1$ past its top ($x=y$).', r'F_{X|Y}(x\mid y)=\begin{cases}0,&x<0\\ \dfrac{x^2}{y^2},&0\le x<y\\1,&x\ge y\end{cases}\qquad(0<y<1)'),
     S(r'**"$>$" → one minus the CDF.** Put $x=\tfrac14$, $y=\tfrac12$ ($\tfrac14<\tfrac12$, so the middle case).', (r'P\big(X>\tfrac14\mid Y=\tfrac12\big)=1-F_{X|Y}\big(\tfrac14\mid\tfrac12\big)', r'=1-\frac{1/16}{1/4}=1-\frac14=\frac34')),
     S(r'(c) **Formula:** $E[X\mid Y=y]=\int x\,f_{X|Y}(x\mid y)\,dx$. **Bounds:** same as $f_Y$, $0$ to $y$.', (r'E[X\mid Y=y]=\int_0^yx\cdot\frac{2x}{y^2}\,dx=\frac2{y^2}\Big[\frac{x^3}3\Big]_0^y', r'=\frac2{y^2}\cdot\frac{y^3}3=\frac{2y}3,\qquad0<y<1')),
     S(r'(d) **$f_X$:** integrate over $y$; $6x$ is a constant. **Bounds:** freeze $x$; $y>x$ and $y<1$ → $x$ to $1$.', r'f_X(x)=\int_x^16x\,dy=6x\Big[y\Big]_x^1=6x(1-x),\qquad0<x<1'),
     S(r'**Divide.**', r'f_{Y|X}(y\mid x)=\frac{6x}{6x(1-x)}=\frac1{1-x},\qquad x<y<1'),
     S(r'**CDF bounds:** given $X=x$, the smallest $Y$ can be is $x$, **not $0$**.', r'\int_x^y\frac1{1-x}\,dt=\frac{y-x}{1-x}'),
     S(r'**All cases.**', r'F_{Y|X}(y\mid x)=\begin{cases}0,&y<x\\ \dfrac{y-x}{1-x},&x\le y<1\\1,&y\ge1\end{cases}\qquad(0<x<1)'),
     S(r'**Why this method:** divide for the conditional PDF, then integrate it from the lowest allowed value to get the CDF. The lowest value comes from the slice, so it can contain the given variable.')],
    r'(a) $3y^2$; $\tfrac{2x}{y^2}$ on $(0,y)$ (b) $0,\ \tfrac{x^2}{y^2},\ 1$; $\tfrac34$ (c) $\tfrac{2y}3$ (d) $6x(1-x)$; $\tfrac1{1-x}$ on $(x,1)$; $0,\ \tfrac{y-x}{1-x},\ 1$')

D.Q('[10 marks] Exponentials with $x$ in the exponent',
    r'$f_{X,Y}(x,y)=x\,e^{-x(1+y)}$ for $x>0,\ y>0$, and $0$ otherwise. (a) Find $f_X(x)$. (2 marks) (b) Find $f_{Y|X}(y\mid x)$. (2 marks) (c) Find $F_{Y|X}(y\mid x)$. (2 marks) (d) Find $P(Y>1\mid X=2)$ and $P(Y\le\tfrac12\mid X=2)$. (2 marks) (e) Find $E[Y\mid X=x]$. Are $X$ and $Y$ independent? (2 marks)',
    [S(r'(a) **Formula:** $f_X(x)=\int f_{X,Y}\,dy$. **Integrate over** $y$; $x$ is a constant.'),
     S(r'**Split the exponent** so the constant part comes out.', r'x\,e^{-x(1+y)}=x\,e^{-x}\,e^{-xy}'),
     S(r'**Bounds:** freeze $x$; only $y>0$ → $0$ to $\infty$. $\int e^{-xy}dy=-\tfrac1xe^{-xy}$.', (r'f_X(x)=x\,e^{-x}\int_0^\infty e^{-xy}\,dy=x\,e^{-x}\Big[-\frac1xe^{-xy}\Big]_0^\infty=x\,e^{-x}\Big(0+\frac1x\Big)', r'=e^{-x},\qquad x>0')),
     S(r'(b) **Divide.** $e^{-x}$ cancels.', r'f_{Y|X}(y\mid x)=\frac{x\,e^{-x}e^{-xy}}{e^{-x}}=x\,e^{-xy},\qquad y>0\quad(x>0)'),
     S(r'(c) **Formula:** $F_{Y|X}(y\mid x)=\int_{\text{lowest}}^{y}f_{Y|X}(t\mid x)\,dt$. **Bounds:** lowest $Y$ is $0$; top is $y$.', r'\int_0^yx\,e^{-xt}\,dt=x\Big[-\frac1xe^{-xt}\Big]_0^y=-e^{-xy}-(-1)=1-e^{-xy}'),
     S(r'**Cases:** no top end (it goes to $\infty$), so only **two** cases.', r'F_{Y|X}(y\mid x)=\begin{cases}0,&y<0\\1-e^{-xy},&y\ge0\end{cases}'),
     S(r'(d) **Put $x=2$.** "$>$" → one minus; "$\le$" → plug in.', (r'P(Y>1\mid X=2)=1-F_{Y|X}(1\mid2)', r'=1-\big(1-e^{-2\cdot1}\big)=e^{-2}\approx0.135', r'P\big(Y\le\tfrac12\mid X=2\big)=F_{Y|X}\big(\tfrac12\mid2\big)', r'=1-e^{-2\cdot\frac12}=1-e^{-1}\approx0.632')),
     S(r'(e) **Formula:** $E[Y\mid X=x]=\int y\,f_{Y|X}(y\mid x)\,dy$. **Bounds:** same as $f_X$, $0$ to $\infty$.', r'E[Y\mid X=x]=\int_0^\infty y\,x\,e^{-xy}\,dy'),
     S(r'**By parts:** $u=y$, $dv=x\,e^{-xy}dy$, so $du=dy$, $v=-e^{-xy}$. The boundary term is $0$ at both ends.', r'\Big[-y\,e^{-xy}\Big]_0^\infty+\int_0^\infty e^{-xy}\,dy=0+\Big[-\frac1xe^{-xy}\Big]_0^\infty=\frac1x'),
     S(r'$E[Y\mid X=x]=\tfrac1x$ **changes with $x$** → **dependent**.'),
     S(r'**Why this method:** find the general CDF once, then every probability is a plug-in. Splitting $e^{-x(1+y)}$ into $e^{-x}e^{-xy}$ shows which part is constant.')],
    r'(a) $e^{-x}$, $x>0$ (b) $x\,e^{-xy}$, $y>0$ (c) $0$; $1-e^{-xy}$ for $y\ge0$ (d) $e^{-2}$; $1-e^{-1}$ (e) $\tfrac1x$; dependent')

D.Q('[10 marks] The CDF that starts at $y$',
    r'$f_{X,Y}(x,y)=8xy$ for $0<y<x<1$, and $0$ otherwise. (a) Find $f_Y(y)$ and $f_{X|Y}(x\mid y)$. (3 marks) (b) Find $F_{X|Y}(x\mid y)$. (3 marks) (c) Find $P(X<\tfrac34\mid Y=\tfrac12)$. (2 marks) (d) Find $E[X\mid Y=y]$. (2 marks)',
    [S(r'(a) **Formula:** $f_Y(y)=\int f_{X,Y}\,dx$. **Integrate over** $x$; $8y$ is a constant.'),
     S(r'**Bounds:** freeze $y$. Inequalities on $x$: $x>y$ and $x<1$ → $y$ to $1$.', (r'f_Y(y)=8y\int_y^1x\,dx=8y\Big[\frac{x^2}2\Big]_y^1', r'=8y\Big(\frac12-\frac{y^2}2\Big)=4y(1-y^2),\qquad0<y<1')),
     S(r'**Divide.** $4y$ cancels.', r'f_{X|Y}(x\mid y)=\frac{8xy}{4y(1-y^2)}=\frac{2x}{1-y^2},\qquad y<x<1'),
     S(r'(b) **Bounds:** given $Y=y$, the smallest $X$ can be is $y$ (from $x>y$), **not $0$**. Top = $x$.', r'\int_y^x\frac{2t}{1-y^2}\,dt=\frac1{1-y^2}\Big[t^2\Big]_y^x=\frac{x^2-y^2}{1-y^2}'),
     S(r'**All cases.**', r'F_{X|Y}(x\mid y)=\begin{cases}0,&x<y\\ \dfrac{x^2-y^2}{1-y^2},&y\le x<1\\1,&x\ge1\end{cases}\qquad(0<y<1)'),
     S(r'**Check:** at $x=y$ it gives $0$, at $x=1$ it gives $1$ ✓.'),
     S(r'(c) **"$<$" → plug in** $x=\tfrac34$, $y=\tfrac12$ (middle case).', r'F_{X|Y}\big(\tfrac34\mid\tfrac12\big)=\frac{\frac9{16}-\frac4{16}}{1-\frac14}=\frac{5/16}{3/4}=\frac5{16}\cdot\frac43=\frac5{12}'),
     S(r'(d) **Formula:** $E[X\mid Y=y]=\int x\,f_{X|Y}\,dx$. **Bounds:** same as $f_Y$, $y$ to $1$.', (r'E[X\mid Y=y]=\int_y^1x\cdot\frac{2x}{1-y^2}\,dx=\frac2{1-y^2}\Big[\frac{x^3}3\Big]_y^1', r'=\frac{2(1-y^3)}{3(1-y^2)},\qquad0<y<1')),
     S(r'**Why this method:** the conditional PDF lives on $y<x<1$, so every integral of it (CDF, mean) starts at $y$.')],
    r'(a) $4y(1-y^2)$; $\tfrac{2x}{1-y^2}$ on $(y,1)$ (b) $0,\ \tfrac{x^2-y^2}{1-y^2},\ 1$ (c) $\tfrac5{12}$ (d) $\tfrac{2(1-y^3)}{3(1-y^2)}$ (same as $\tfrac{2(1+y+y^2)}{3(1+y)}$)')

# =====================================================================================================
# SET 2
# =====================================================================================================
D.q = 0
D.H('Set 2 · Morning of the test')

D.H('Question 1 type', level=2)

D.Q('[10 marks] An independent table',
    r'''The joint PMF of $X$ and $Y$ is:

| | $X=0$ | $X=1$ | $X=2$ |
|---|---|---|---|
| $Y=0$ | 0.08 | 0.20 | 0.12 |
| $Y=1$ | 0.12 | 0.30 | 0.18 |

(a) Find $p_X(x)$ and $p_Y(y)$. (2 marks) (b) Are $X$ and $Y$ independent? (3 marks) (c) Find $P(X+Y=2)$. (2 marks) (d) Find $F_X(1)$ and the joint CDF value $F_{X,Y}(1,0)$. (3 marks)''',
    [S(r'(a) **Formula:** $p_X$ = column sums (sum over $y$), $p_Y$ = row sums (sum over $x$).', (r'p_X(0)=0.20=\frac15,\quad p_X(1)=0.50=\frac12,\quad p_X(2)=0.30=\frac3{10}', r'p_Y(0)=0.40=\frac25,\quad p_Y(1)=0.60=\frac35')),
     S(r'(b) **Test** $p_{X,Y}(x,y)\overset?=p_X(x)\,p_Y(y)$ in **every** cell.', (r'0.20(0.40)=0.08,\quad0.50(0.40)=0.20,\quad0.30(0.40)=0.12', r'0.20(0.60)=0.12,\quad0.50(0.60)=0.30,\quad0.30(0.60)=0.18')),
     S(r'All six match → **independent**. **Why:** to prove independence you must check every cell; to prove dependence one failing cell is enough.'),
     S(r'(c) **List the cells** with $x+y=2$: $(2,0)$ and $(1,1)$.', r'P(X+Y=2)=0.12+0.30=0.42=\frac{21}{50}'),
     S(r'(d) **Marginal CDF:** $F_X(1)=\sum_{t\le1}p_X(t)$.', r'F_X(1)=0.20+0.50=0.70=\frac7{10}'),
     S(r'**Joint CDF:** $F_{X,Y}(1,0)=P(X\le1,\ Y\le0)$ = add the cells with $x\le1$ **and** $y\le0$.', r'F_{X,Y}(1,0)=0.08+0.20=0.28=\frac7{25}'),
     S(r'**Check:** independent, so it should also equal $F_X(1)F_Y(0)=\tfrac7{10}\cdot\tfrac25=\tfrac7{25}$ ✓.'),
     S(r'**Why this method:** a marginal CDF uses one variable’s PMF; a joint CDF adds the joint cells in the lower-left corner.')],
    r'(a) $\tfrac15,\ \tfrac12,\ \tfrac3{10}$; $\tfrac25,\ \tfrac35$ (b) independent (c) $\tfrac{21}{50}$ (d) $\tfrac7{10}$; $\tfrac7{25}$')

D.Q('[10 marks] A rectangle, a joint CDF and $P(Y<X)$',
    r'$f_{X,Y}(x,y)=c\,xy$ for $0<x<1,\ 0<y<2$, and $0$ otherwise. (a) Find $c$. (2 marks) (b) Find $f_X(x)$ and $f_Y(y)$. (2 marks) (c) Are $X$ and $Y$ independent? (2 marks) (d) Find $F_{X,Y}(x,y)$ inside the rectangle, then $P(X\le\tfrac12,\ Y\le1)$. (2 marks) (e) Find $P(Y<X)$. (2 marks)',
    [S(r'(a) **Total = 1.** **Bounds:** $x$ from $0$ to $1$, $y$ from $0$ to $2$ (numbers: a rectangle).', (r'c\int_0^1\!\!\int_0^2xy\,dy\,dx=c\int_0^1x\Big[\frac{y^2}2\Big]_0^2dx=c\int_0^12x\,dx=c\Big[x^2\Big]_0^1=c', r'c=1')),
     S(r'(b) **$f_X$:** integrate over $y$, $0$ to $2$. **$f_Y$:** integrate over $x$, $0$ to $1$.', (r'f_X(x)=x\Big[\frac{y^2}2\Big]_0^2=2x,\qquad0<x<1', r'f_Y(y)=y\Big[\frac{x^2}2\Big]_0^1=\frac y2,\qquad0<y<2')),
     S(r'(c) **Test** $f_{X,Y}\overset?=f_Xf_Y$.', r'f_X(x)f_Y(y)=2x\cdot\frac y2=xy=f_{X,Y}(x,y)\quad\text{for every point}'),
     S(r'Equal everywhere (and the support is a rectangle) → **independent**.'),
     S(r'(d) **Joint CDF:** $F_{X,Y}(x,y)=P(X\le x,\ Y\le y)$. Integrate from the lowest values ($0$, $0$) up to $(x,y)$, with dummy letters $s,t$.', r'F_{X,Y}(x,y)=\int_0^x\!\!\int_0^y s\,t\,dt\,ds=\int_0^xs\,\frac{y^2}2\,ds=\frac{x^2}2\cdot\frac{y^2}2=\frac{x^2y^2}4'),
     S(r'**Plug in** $x=\tfrac12$, $y=1$.', r'F_{X,Y}\big(\tfrac12,1\big)=\frac{\frac14\cdot1}4=\frac1{16}'),
     S(r'(e) **Joint probability, no "given"** → double integral over the part where $y<x$. **Bounds:** outer $x$ from $0$ to $1$. Inner: freeze $x$; $y>0$ and $y<x$ → $0$ to $x$ (and $x\le1<2$, so the line stays inside the rectangle).', (r'P(Y<X)=\int_0^1\!\!\int_0^xxy\,dy\,dx=\int_0^1x\Big[\frac{y^2}2\Big]_0^x\,dx=\int_0^1\frac{x^3}2\,dx', r'=\frac12\Big[\frac{x^4}4\Big]_0^1=\frac18')),
     S(r'**Why this method:** on a rectangle with a product formula, $f_Xf_Y$ matches everywhere; the joint CDF and $P(Y<X)$ are both double integrals of $f_{X,Y}$, just over different regions.')],
    r'(a) $c=1$ (b) $2x$ on $(0,1)$; $\tfrac y2$ on $(0,2)$ (c) independent (d) $\tfrac{x^2y^2}4$; $\tfrac1{16}$ (e) $\tfrac18$')

D.H('Question 2 type', level=2)

D.Q('[10 marks] Given a column, plus total expectation',
    r'''The joint PMF of $X$ and $Y$ is:

| | $X=1$ | $X=2$ | $X=3$ |
|---|---|---|---|
| $Y=0$ | 0.10 | 0.05 | 0.15 |
| $Y=1$ | 0.10 | 0.20 | 0.10 |
| $Y=2$ | 0.05 | 0.15 | 0.10 |

(a) Find $p_{Y|X}(y\mid2)$. (2 marks) (b) Find $F_{Y|X}(y\mid2)$ and $P(Y\ge1\mid X=2)$. (2 marks) (c) Find $E[Y\mid X=2]$ and $\operatorname{Var}(Y\mid X=2)$. (3 marks) (d) Find $E[Y\mid X=1]$, $E[Y\mid X=3]$, then $E[Y]$ by total expectation. (3 marks)''',
    [S(r'(a) **Formula:** $p_{Y|X}(y\mid x)=\dfrac{p_{X,Y}(x,y)}{p_X(x)}$. "Given $X=2$" = the $X=2$ **column**.', r'p_X(2)=0.05+0.20+0.15=0.40'),
     S(r'**Divide** the column by $0.40$.', (r'p_{Y|X}(0\mid2)=\frac{0.05}{0.40}=\frac18', r'p_{Y|X}(1\mid2)=\frac{0.20}{0.40}=\frac12', r'p_{Y|X}(2\mid2)=\frac{0.15}{0.40}=\frac38')),
     S(r'(b) **Running total.**', r'F_{Y|X}(y\mid2)=\begin{cases}0,&y<0\\ \frac18,&0\le y<1\\ \frac58,&1\le y<2\\1,&y\ge2\end{cases}'),
     S(r'**$\ge$ in a discrete question:** $Y\ge1$ is the opposite of $Y\le0$, so subtract $F$ at $0$.', r'P(Y\ge1\mid X=2)=1-F_{Y|X}(0\mid2)=1-\frac18=\frac78'),
     S(r'(c) **Mean:** $\sum_y y\,p_{Y|X}(y\mid2)$.', r'E[Y\mid X=2]=0\cdot\frac18+1\cdot\frac12+2\cdot\frac38=\frac12+\frac34=\frac54'),
     S(r'**$g(y)=y^2$, then subtract the mean squared.**', (r'E[Y^2\mid X=2]=0+1\cdot\frac12+4\cdot\frac38=\frac12+\frac32=2', r'\operatorname{Var}(Y\mid X=2)=2-\Big(\frac54\Big)^2=\frac{32}{16}-\frac{25}{16}=\frac7{16}')),
     S(r'(d) **Other columns.** $p_X(1)=0.25=\tfrac14$, $p_X(3)=0.35=\tfrac7{20}$.', (r'p_{Y|X}(\cdot\mid1)=\frac25,\ \frac25,\ \frac15', r'E[Y\mid X=1]=0\cdot\frac25+1\cdot\frac25+2\cdot\frac15=\frac45', r'p_{Y|X}(\cdot\mid3)=\frac37,\ \frac27,\ \frac27', r'E[Y\mid X=3]=0+1\cdot\frac27+2\cdot\frac27=\frac67')),
     S(r'**Total expectation:** weight by $p_X(x)$ ($p_X(2)=\tfrac25$).', (r'E[Y]=\frac45\cdot\frac14+\frac54\cdot\frac25+\frac67\cdot\frac7{20}', r'=\frac15+\frac12+\frac3{10}=\frac{2+5+3}{10}=1')),
     S(r'**Check** with $p_Y$ (row sums $\tfrac3{10},\ \tfrac25,\ \tfrac3{10}$).', r'E[Y]=0\cdot\frac3{10}+1\cdot\frac25+2\cdot\frac3{10}=\frac25+\frac35=1\ \checkmark'),
     S(r'**Why this method:** given $X$ means divide a column (not a row); total expectation rebuilds $E[Y]$ from the conditional means.')],
    r'(a) $\tfrac18,\ \tfrac12,\ \tfrac38$ (b) $0,\ \tfrac18,\ \tfrac58,\ 1$; $\tfrac78$ (c) $\tfrac54$; $\tfrac7{16}$ (d) $\tfrac45$, $\tfrac67$; $E[Y]=1$')

D.Q('[10 marks] Two draws from an urn',
    r'An urn has 3 red and 2 blue balls. Draw two without replacement. Let $X=1$ if the first ball is red ($0$ if not), and $Y$ = the total number of red balls drawn. (a) Find the joint PMF table of $X$ and $Y$. (3 marks) (b) Find $p_{Y|X}(y\mid0)$ and $p_{Y|X}(y\mid1)$. (2 marks) (c) Find $E[Y\mid X=0]$ and $E[Y\mid X=1]$. Are $X$ and $Y$ independent? (3 marks) (d) Find $E[Y]$ by total expectation. (2 marks)',
    [S(r'(a) **Four possible orders.** Multiply the draw probabilities (one fewer ball after the first draw).', (r'BB:\ \frac25\cdot\frac14=\frac1{10}\quad(X=0,Y=0)', r'BR:\ \frac25\cdot\frac34=\frac3{10}\quad(X=0,Y=1)', r'RB:\ \frac35\cdot\frac12=\frac3{10}\quad(X=1,Y=1)', r'RR:\ \frac35\cdot\frac12=\frac3{10}\quad(X=1,Y=2)')),
     S(r'**Table** (every other cell is $0$). Total $=1$ ✓.', r'\begin{array}{c|ccc}&y=0&y=1&y=2\\\hline x=0&\frac1{10}&\frac3{10}&0\\ x=1&0&\frac3{10}&\frac3{10}\end{array}'),
     S(r'(b) **Divide** each row by $p_X(x)$: $p_X(0)=\tfrac25$, $p_X(1)=\tfrac35$.', (r'p_{Y|X}(0\mid0)=\frac{1/10}{2/5}=\frac14,\qquad p_{Y|X}(1\mid0)=\frac{3/10}{2/5}=\frac34', r'p_{Y|X}(1\mid1)=\frac{3/10}{3/5}=\frac12,\qquad p_{Y|X}(2\mid1)=\frac{3/10}{3/5}=\frac12')),
     S(r'(c) **Means.**', (r'E[Y\mid X=0]=0\cdot\frac14+1\cdot\frac34=\frac34', r'E[Y\mid X=1]=1\cdot\frac12+2\cdot\frac12=\frac32')),
     S(r'The mean **changes with $x$** → **dependent**. (Also $p_{X,Y}(0,2)=0$ but $p_X(0)p_Y(2)>0$.)'),
     S(r'(d) **Total expectation.**', r'E[Y]=\frac34\cdot\frac25+\frac32\cdot\frac35=\frac3{10}+\frac9{10}=\frac65'),
     S(r'**Check** with $p_Y$: $\tfrac1{10},\tfrac35,\tfrac3{10}$.', r'0\cdot\frac1{10}+1\cdot\frac35+2\cdot\frac3{10}=\frac35+\frac35=\frac65\ \checkmark'),
     S(r'**Why this method:** build the joint table from the experiment first; then it is the same division, sum and weighting as any table.')],
    r'(a) $\tfrac1{10},\tfrac3{10},0$ / $0,\tfrac3{10},\tfrac3{10}$ (b) $\tfrac14,\tfrac34$; $\tfrac12,\tfrac12$ (c) $\tfrac34$, $\tfrac32$; dependent (d) $\tfrac65$')

D.H('Question 3 type', level=2)

D.Q('[10 marks] Not flat, given $X$',
    r'$f_{X,Y}(x,y)=2(x+y)$ for $0<x<y<1$, and $0$ otherwise. (a) Find $f_X(x)$. (2 marks) (b) Find $f_{Y|X}(y\mid x)$. (2 marks) (c) Find $F_{Y|X}(y\mid x)$. (3 marks) (d) Find $P(Y>\tfrac34\mid X=\tfrac12)$. (1 mark) (e) Find $E[Y\mid X=\tfrac12]$. (2 marks)',
    [S(r'(a) **Formula:** $f_X(x)=\int f_{X,Y}\,dy$. **Integrate over** $y$; $x$ is a constant.'),
     S(r'**Bounds:** freeze $x$. $y>x$ and $y<1$ → $x$ to $1$.', (r'f_X(x)=\int_x^12(x+y)\,dy=\Big[2xy+y^2\Big]_x^1=(2x+1)-(2x^2+x^2)', r'=1+2x-3x^2,\qquad0<x<1')),
     S(r'(b) **Divide.**', r'f_{Y|X}(y\mid x)=\frac{2(x+y)}{1+2x-3x^2},\qquad x<y<1'),
     S(r'(c) **Bounds:** given $X=x$, the smallest $Y$ is $x$. Top = $y$. The bottom is a constant.', (r'\int_x^y\frac{2(x+t)}{1+2x-3x^2}\,dt=\frac{\big[2xt+t^2\big]_x^y}{1+2x-3x^2}', r'=\frac{(2xy+y^2)-(2x^2+x^2)}{1+2x-3x^2}=\frac{2xy+y^2-3x^2}{1+2x-3x^2}')),
     S(r'**All cases.** (Check: at $y=1$ the top equals the bottom, so $F=1$ ✓.)', r'F_{Y|X}(y\mid x)=\begin{cases}0,&y<x\\ \dfrac{2xy+y^2-3x^2}{1+2x-3x^2},&x\le y<1\\1,&y\ge1\end{cases}'),
     S(r'(d) **"$>$" → one minus.** Put $x=\tfrac12$, $y=\tfrac34$. Bottom: $1+1-\tfrac34=\tfrac54$. Top: $\tfrac34+\tfrac9{16}-\tfrac34=\tfrac9{16}$.', r'P\big(Y>\tfrac34\mid X=\tfrac12\big)=1-\frac{9/16}{5/4}=1-\frac9{20}=\frac{11}{20}'),
     S(r'(e) **Put $x=\tfrac12$ first:** $f_{Y|X}(y\mid\tfrac12)=\dfrac{2(\frac12+y)}{5/4}=\dfrac{4+8y}5$ on $\tfrac12<y<1$. **Bounds:** same as $f_X$ at $x=\tfrac12$.', (r'E\big[Y\mid X=\tfrac12\big]=\int_{1/2}^1y\cdot\frac{4+8y}5\,dy=\frac15\Big[2y^2+\frac83y^3\Big]_{1/2}^1', r'=\frac15\Big[\Big(2+\frac83\Big)-\Big(\frac12+\frac13\Big)\Big]=\frac15\Big(\frac{14}3-\frac56\Big)', r'=\frac15\Big(\frac{28}6-\frac56\Big)=\frac15\cdot\frac{23}6=\frac{23}{30}')),
     S(r'**Why this method:** with a number given ($X=\tfrac12$), substitute it into $f_{Y|X}$ before integrating; the integral is then in $y$ only.')],
    r'(a) $1+2x-3x^2$ (b) $\tfrac{2(x+y)}{1+2x-3x^2}$ on $(x,1)$ (c) $0,\ \tfrac{2xy+y^2-3x^2}{1+2x-3x^2},\ 1$ (d) $\tfrac{11}{20}$ (e) $\tfrac{23}{30}$')

D.Q('[10 marks] Exponential, with $y=x+1$',
    r'$f_{X,Y}(x,y)=4e^{-2y}$ for $0<x<y$, and $0$ otherwise. (a) Find $f_X(x)$ and $f_{Y|X}(y\mid x)$. (3 marks) (b) Find $F_{Y|X}(y\mid x)$ and $P(Y>x+1\mid X=x)$. (3 marks) (c) Find $E[Y\mid X=x]$. (2 marks) (d) Find $f_{X|Y}(x\mid y)$ and $E[X^2\mid Y=y]$. (2 marks)',
    [S(r'(a) **$f_X$:** integrate over $y$. **Bounds:** freeze $x$; $y>x$, no top → $x$ to $\infty$. $\int e^{-2y}dy=-\tfrac12e^{-2y}$.', (r'f_X(x)=4\int_x^\infty e^{-2y}\,dy=4\Big[-\frac12e^{-2y}\Big]_x^\infty', r'=4\Big(0+\frac12e^{-2x}\Big)=2e^{-2x},\qquad x>0')),
     S(r'**Divide.** Dividing exponentials subtracts the powers.', r'f_{Y|X}(y\mid x)=\frac{4e^{-2y}}{2e^{-2x}}=2e^{-2y+2x}=2e^{-2(y-x)},\qquad y>x'),
     S(r'(b) **Bounds:** given $X=x$, the smallest $Y$ is $x$. Top = $y$.', (r'\int_x^y2e^{-2(t-x)}\,dt=\Big[-e^{-2(t-x)}\Big]_x^y', r'=-e^{-2(y-x)}-\big(-e^{0}\big)=1-e^{-2(y-x)}')),
     S(r'**Cases** (no top, so two).', r'F_{Y|X}(y\mid x)=\begin{cases}0,&y<x\\1-e^{-2(y-x)},&y\ge x\end{cases}'),
     S(r'**"$>$" → one minus.** Substitute $y=x+1$: then $y-x=1$.', (r'P(Y>x+1\mid X=x)=1-F_{Y|X}(x+1\mid x)', r'=1-\big(1-e^{-2(x+1-x)}\big)=1-\big(1-e^{-2}\big)=e^{-2}\approx0.135')),
     S(r'(c) **Formula** $E[Y\mid X=x]=\int y\,f_{Y|X}\,dy$, bounds $x$ to $\infty$ (same as $f_X$). **By parts:** $u=y$, $dv=2e^{-2(y-x)}dy$, $v=-e^{-2(y-x)}$.', (r'\int_x^\infty2y\,e^{-2(y-x)}\,dy=\Big[-y\,e^{-2(y-x)}\Big]_x^\infty+\int_x^\infty e^{-2(y-x)}\,dy', r'=(0+x)+\Big[-\frac12e^{-2(y-x)}\Big]_x^\infty=x+\frac12')),
     S(r'(d) **$f_Y$:** integrate over $x$; freeze $y$: $0$ to $y$. Then **divide**.', (r'f_Y(y)=\int_0^y4e^{-2y}\,dx=4y\,e^{-2y},\qquad y>0', r'f_{X|Y}(x\mid y)=\frac{4e^{-2y}}{4y\,e^{-2y}}=\frac1y,\qquad0<x<y')),
     S(r'**$E[g(X)\mid Y=y]$ with $g(x)=x^2$**, bounds $0$ to $y$.', r'E[X^2\mid Y=y]=\int_0^yx^2\cdot\frac1y\,dx=\frac1y\Big[\frac{x^3}3\Big]_0^y=\frac{y^2}3'),
     S(r'**Why this method:** general CDF first, then substitute $y=x+1$; the $x$’s cancel inside $y-x$.')],
    r'(a) $2e^{-2x}$; $2e^{-2(y-x)}$ on $y>x$ (b) $0$; $1-e^{-2(y-x)}$ for $y\ge x$; $e^{-2}$ (c) $x+\tfrac12$ (d) $\tfrac1y$ on $(0,y)$; $\tfrac{y^2}3$')

D.H('Test 3 formula sheet')
D.SHEET3()


def verify():
    import sympy as sp
    x, y, t, s = sp.symbols('x y t s', positive=True)
    I, R, Z = sp.integrate, sp.Rational, lambda e: sp.simplify(e) == 0
    # S1-1
    c = R(1, 21)
    assert sum((a + b) for a in (1, 2, 3) for b in (1, 2)) == 21
    pX = {a: c * sum(a + b for b in (1, 2)) for a in (1, 2, 3)}; pY = {b: c * sum(a + b for a in (1, 2, 3)) for b in (1, 2)}
    assert pX == {1: R(5, 21), 2: R(7, 21), 3: R(9, 21)} and pY == {1: R(9, 21), 2: R(12, 21)}
    assert c * 2 != pX[1] * pY[1] and pX[1] * pY[1] == R(5, 49) and pX[1] + pX[2] == R(4, 7) and c * 9 == R(3, 7)
    # S1-2
    f = x + 2 * y
    assert I(f, (x, 0, 1), (y, 0, 1)) == R(3, 2)
    fx, fy = R(2, 3) * I(f, (y, 0, 1)), R(2, 3) * I(f, (x, 0, 1))
    assert Z(fx - R(2, 3) * (x + 1)) and Z(fy - (1 + 4 * y) / 3)
    assert R(2, 3) * f.subs({x: R(1, 4), y: R(1, 4)}) == R(1, 2) and (fx * fy).subs({x: R(1, 4), y: R(1, 4)}) == R(5, 9)
    assert Z(sp.factor(R(2, 3) * f - fx * fy) - sp.factor(R(2, 9) * (2 * x - 1) * (1 - 2 * y)))
    assert R(2, 3) * I(f, (x, 0, y), (y, 0, 1)) == R(5, 9)
    # S1-3
    g = sp.exp(-x - y)
    assert I(g, (y, x, sp.oo), (x, 0, sp.oo)) == R(1, 2)
    assert Z(2 * I(g, (y, x, sp.oo)) - 2 * sp.exp(-2 * x)) and Z(2 * I(g, (x, 0, y)) - (2 * sp.exp(-y) - 2 * sp.exp(-2 * y)))
    assert Z(I(2 * sp.exp(-y) - 2 * sp.exp(-2 * y), (y, 0, 1)) - (1 - 2 * sp.exp(-1) + sp.exp(-2)))
    # S1-4
    T = {1: [R(10, 100), R(20, 100), R(10, 100)], 2: [R(5, 100), R(15, 100), R(20, 100)], 3: [R(5, 100), R(5, 100), R(10, 100)]}
    E = {k: sum(i * v for i, v in enumerate(r)) / sum(r) for k, r in T.items()}
    assert E == {1: 1, 2: R(11, 8), 3: R(5, 4)} and [v / sum(T[2]) for v in T[2]] == [R(1, 8), R(3, 8), R(1, 2)]
    assert sum(E[k] * sum(T[k]) for k in T) == R(6, 5) == sum(i * sum(T[k][i] for k in T) for i in range(3))
    # S1-5
    pairs = [(a, b) for a in range(1, 5) for b in range(1, 5) if max(a, b) == 3]
    cnt = {a: sum(1 for p in pairs if p[0] == a) for a in range(1, 5)}
    assert cnt == {1: 1, 2: 1, 3: 3, 4: 0} and len(pairs) == 5
    m = sum(a * R(n, 5) for a, n in cnt.items()); m2 = sum(a * a * R(n, 5) for a, n in cnt.items())
    assert m == R(12, 5) and m2 == R(32, 5) and m2 - m ** 2 == R(16, 25)
    # S1-6
    assert I(6 * x, (x, 0, y), (y, 0, 1)) == 1 and I(6 * x, (x, 0, y)) == 3 * y ** 2
    assert Z(I(2 * t / y ** 2, (t, 0, x)) - x ** 2 / y ** 2) and 1 - (x ** 2 / y ** 2).subs({x: R(1, 4), y: R(1, 2)}) == R(3, 4)
    assert Z(I(x * 2 * x / y ** 2, (x, 0, y)) - 2 * y / 3) and Z(I(6 * x, (y, x, 1)) - 6 * x * (1 - x))
    assert Z(I(1 / (1 - x), (t, x, y)) - (y - x) / (1 - x))
    # S1-7
    h = x * sp.exp(-x * (1 + y))
    assert Z(I(h, (y, 0, sp.oo)) - sp.exp(-x)) and Z(I(x * sp.exp(-x * t), (t, 0, y)) - (1 - sp.exp(-x * y)))
    assert Z(I(y * x * sp.exp(-x * y), (y, 0, sp.oo)) - 1 / x)
    # S1-8
    assert I(8 * x * y, (x, y, 1), (y, 0, 1)) == 1 and Z(I(8 * x * y, (x, y, 1)) - 4 * y * (1 - y ** 2))
    Fc = I(2 * t / (1 - y ** 2), (t, y, x))
    assert Z(Fc - (x ** 2 - y ** 2) / (1 - y ** 2)) and Fc.subs({x: R(3, 4), y: R(1, 2)}) == R(5, 12)
    e8 = I(2 * x ** 2 / (1 - y ** 2), (x, y, 1))
    assert Z(e8 - 2 * (1 - y ** 3) / (3 * (1 - y ** 2))) and Z(e8 - 2 * (1 + y + y ** 2) / (3 * (1 + y)))
    # S2-1
    px, py = [R(2, 10), R(5, 10), R(3, 10)], [R(4, 10), R(6, 10)]
    tab = [[R(8, 100), R(20, 100), R(12, 100)], [R(12, 100), R(30, 100), R(18, 100)]]
    assert all(tab[j][i] == px[i] * py[j] for i in range(3) for j in range(2))
    assert tab[0][2] + tab[1][1] == R(42, 100) and tab[0][0] + tab[0][1] == R(28, 100) == (px[0] + px[1]) * py[0]
    # S2-2
    assert I(x * y, (y, 0, 2), (x, 0, 1)) == 1 and I(x * y, (y, 0, 2)) == 2 * x and I(x * y, (x, 0, 1)) == y / 2
    F2 = I(s * t, (t, 0, y), (s, 0, x))
    assert Z(F2 - x ** 2 * y ** 2 / 4) and F2.subs({x: R(1, 2), y: 1}) == R(1, 16) and I(x * y, (y, 0, x), (x, 0, 1)) == R(1, 8)
    # S2-3
    cols = {1: [R(10, 100), R(10, 100), R(5, 100)], 2: [R(5, 100), R(20, 100), R(15, 100)], 3: [R(15, 100), R(10, 100), R(10, 100)]}
    assert sum(sum(v) for v in cols.values()) == 1
    Ey = {k: sum(i * v for i, v in enumerate(r)) / sum(r) for k, r in cols.items()}
    assert Ey == {1: R(4, 5), 2: R(5, 4), 3: R(6, 7)} and [v / sum(cols[2]) for v in cols[2]] == [R(1, 8), R(1, 2), R(3, 8)]
    assert sum(i * i * v for i, v in enumerate(cols[2])) / sum(cols[2]) - Ey[2] ** 2 == R(7, 16)
    assert sum(Ey[k] * sum(cols[k]) for k in cols) == 1 == sum(i * sum(cols[k][i] for k in cols) for i in range(3))
    # S2-4
    J = {(0, 0): R(2, 5) * R(1, 4), (0, 1): R(2, 5) * R(3, 4), (1, 1): R(3, 5) * R(2, 4), (1, 2): R(3, 5) * R(2, 4)}
    assert sum(J.values()) == 1 and J[(0, 0)] == R(1, 10)
    e0 = sum(b * v for (a, b), v in J.items() if a == 0) / R(2, 5); e1 = sum(b * v for (a, b), v in J.items() if a == 1) / R(3, 5)
    assert e0 == R(3, 4) and e1 == R(3, 2) and e0 * R(2, 5) + e1 * R(3, 5) == R(6, 5)
    # S2-5
    assert I(2 * (x + y), (x, 0, y), (y, 0, 1)) == 1
    D5 = I(2 * (x + y), (y, x, 1))
    assert Z(D5 - (1 + 2 * x - 3 * x ** 2)) and Z(D5 - (1 - x) * (1 + 3 * x))
    F5 = I(2 * (x + t), (t, x, y)) / D5
    assert Z(F5 - (2 * x * y + y ** 2 - 3 * x ** 2) / D5) and 1 - F5.subs({x: R(1, 2), y: R(3, 4)}) == R(11, 20)
    assert I(y * 2 * (R(1, 2) + y) / D5.subs(x, R(1, 2)), (y, R(1, 2), 1)) == R(23, 30)
    # S2-6
    assert I(4 * sp.exp(-2 * y), (x, 0, y), (y, 0, sp.oo)) == 1 and Z(I(4 * sp.exp(-2 * y), (y, x, sp.oo)) - 2 * sp.exp(-2 * x))
    F6 = I(2 * sp.exp(-2 * (t - x)), (t, x, y))
    assert Z(F6 - (1 - sp.exp(-2 * (y - x)))) and Z(1 - F6.subs(y, x + 1) - sp.exp(-2))
    assert Z(I(2 * y * sp.exp(-2 * (y - x)), (y, x, sp.oo)) - (x + R(1, 2))) and Z(I(x ** 2 / y, (x, 0, y)) - y ** 2 / 3)
    print('t3p verify ok')


if __name__ == '__main__':
    verify()
    D.save()
