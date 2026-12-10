"""ELEC 231: the dedicated Laplace note ("Laplace Transforms: Learn It in One Day").

Built for a student with no Laplace background who wants all of it in one day before the final (2026-12-04).
Order = learning order: big idea -> table -> shift in s -> partial fractions -> ODEs -> steps/delays -> impulses
-> switched ODEs -> extra rules -> convolution -> final run. Every part opens with its kind
(Understand / Look up / Drill) and a time box. Star = the prof's own lecture example or pre-tutorial.
Every answer was checked with sympy (see the verify() at the bottom).

    python laplace.py             # writes out/wlaplace.json
    python laplace.py --publish   # creates or replaces the note in the course
"""
from lib231 import Doc, S

BS = chr(92)
NL = BS * 2  # a LaTeX line break (kept out of the source so no tool can collapse it)


def cases(*rows):
    return BS + 'begin{cases}' + (' ' + NL + ' ').join(rows) + BS + 'end{cases}'


D = Doc('laplace', 'Laplace Transforms: Learn It in One Day',
        ['laplace_transform', 'laplace_ivp', 'convolution'])
STAR = '★ '


def kind(text):
    D.CO('tip', text)


# =====================================================================================================================
D.H('Start here')
D.P('Laplace is a **translator**. It turns a calculus problem into an algebra problem. '
    'You solve the algebra, then translate back.')
D.EX('The whole idea in three lines',
     r'Solve $y^\prime+2y=0$ with $y(0)=3$.',
     [S(r'**Translate.** $y$ becomes $Y$, and $y^\prime$ becomes $sY-3$. The $3$ is the starting value.', r'sY-3+2Y=0'),
      S('**Solve the algebra.** No calculus, just move terms.', r'Y=\frac{3}{s+2}'),
      S(r'**Translate back.** The table (Part A) says $\frac{1}{s+2}$ comes from $e^{-2t}$.', r'y=3e^{-2t}')],
     r'y=3e^{-2t}')
D.P('Every Laplace ODE question works like this. The note teaches the three skills it needs: '
    'the **table** (translating), **partial fractions** (getting $Y$ into table shapes), and **switches** (steps and kicks).')

D.H('Understand, look up, drill, or skip', level=2)
D.P('Use the **Formula sheet** button to keep your professor’s exam sheet beside the note. '
    'For each practice problem, find the row you need there before opening the solution.')
D.T(['Kind', 'What', 'How to study it'], [
    ['**Understand**', r'The big idea above. A step $u(t-a)$ is a switch. $e^{-as}$ means "starts $a$ seconds late". $\delta$ is a kick.',
     'Read once, follow the examples'],
    ['**Look up**', 'Transform pairs and rules (Parts A, B, D, E, H).',
     'Find the row and write in the parameters from the problem'],
    ['**Drill**', 'Partial fractions, completing the square, writing inputs with steps, the 5-step ODE recipe.',
     'Do the Try-its until you stop peeking'],
    ['**Skip**', r'Deriving pairs from the integral, the inverse integral, time scaling, proofs, the polar $2\lvert K\rvert$ method.',
     'Never needed to solve a question'],
])

D.H('Plan for today', level=2)
D.T(['Part', 'You learn', 'Kind', 'Time'], [
    ['[A](#a)', 'Match the formula sheet', 'Look up + drill', '40 min'],
    ['[B](#b)', r'Multiply by $e^{-at}$ = shift $s$', 'Look up + drill', '25 min'],
    ['[C](#c)', 'Partial fractions', 'Drill', '50 min'],
    ['[D](#d)', 'Solve an ODE (main exam question)', 'Drill', '60 min'],
    ['[E](#e)', 'Steps and delays', 'Understand + drill', '45 min'],
    ['[F](#f)', 'Impulses', 'Understand', '15 min'],
    ['[G](#g)', 'ODEs with switches and kicks', 'Drill', '45 min'],
    ['[H](#h)', 'Four more rules + a circuit', 'Look up + drill', '30 min'],
    ['[I](#i)', 'Convolution', 'Understand + drill', '45 min'],
    ['[J](#j)', 'Final run (exam conditions)', 'Practice', '60 min'],
])
D.CO('info', '**★ = your prof’s own problem** (lecture example or pre-tutorial). He reuses these. Do every ★ one. '
     'Practice-sheet problems are labelled "W8 Practice 3" and so on.')

# =====================================================================================================================
D.H('A · The table')
kind('**Look up, then drill** · 40 min. Use the exam sheet for the exercises. The table below shows the forms you’ll use most.')
D.P(r'The sheet uses $g(t)$ and $G(s)$ where this note uses $f(t)$ and $F(s)$. '
    r'Read a row left to right to **transform** (time → $s$) and right to left to **invert** ($s$ → time). '
    r'The $u(t)$ in the sheet’s basic pairs marks the signal as starting at $t=0$.')
D.T(['Time $f(t)$', 'Laplace $F(s)$'], [
    ['$1$ (or $u(t)$)', r'$\dfrac1s$'],
    ['$t$', r'$\dfrac1{s^2}$'],
    ['$t^n$', r'$\dfrac{n!}{s^{n+1}}$'],
    ['$e^{-at}$', r'$\dfrac1{s+a}$'],
    [r'$\cos\omega t$', r'$\dfrac{s}{s^2+\omega^2}$'],
    [r'$\sin\omega t$', r'$\dfrac{\omega}{s^2+\omega^2}$'],
    [r'$\cosh\beta t$', r'$\dfrac{s}{s^2-\beta^2}$'],
    [r'$\sinh\beta t$', r'$\dfrac{\beta}{s^2-\beta^2}$'],
    [r'$\delta(t)$', '$1$'],
], cites=D.cite('W7', 6))
D.P('**How to get the familiar pairs from the exam sheet**')
D.L([r'**Sin and cos.** In the damped sine and cosine rows, set $\alpha=0$ and use the problem’s frequency for $\omega_n$.',
     r'**Sinh and cosh.** Combine the exponential pairs for $e^{\beta t}$ and $e^{-\beta t}$. Take half their difference for $\sinh\beta t$ and half their sum for $\cosh\beta t$.',
     r'**Exponentials.** Set $n=0$ in the $t^n e^{-\alpha t}u(t)$ row. For $e^{3t}$, use $\alpha=-3$ to get $1/(s-3)$.',
     r'**Powers of $t$.** Use the $t^n u(t)$ row with $n=1$ for $t$, $n=2$ for $t^2$, and so on.'])
D.P('**Linearity:** numbers come along, and sums split into pieces.')
D.EQ(r'\mathcal L\{3f+5g\}=3F(s)+5G(s)')
D.EX('Transform a sum, piece by piece',
     r'Find $\mathcal L\{5-3e^{2t}+4\sin3t\}$.',
     [S('**Split** into pieces and keep each number.', r'5\,\mathcal L\{1\}-3\,\mathcal L\{e^{2t}\}+4\,\mathcal L\{\sin3t\}'),
      S(r'**Use the table** on each piece. Here $e^{2t}$ means $a=-2$, and $\omega=3$.', r'\frac5s-\frac{3}{s-2}+4\cdot\frac{3}{s^2+9}')],
     r'F(s)=\frac5s-\frac{3}{s-2}+\frac{12}{s^2+9}')

D.H('A · Going backward: fix the number on top', level=2)
D.P('To invert, make each piece look **exactly** like a table row. Usually only the number on top is off. '
    'Multiply and divide to fix it.')
D.EQ(r'\frac{6}{s^2+9}=2\cdot\frac{3}{s^2+9}\ \to\ 2\sin3t')
D.EX('Invert piece by piece',
     r'Find $\mathcal L^{-1}\left\{\dfrac4{s^3}+\dfrac6{s^2+9}-\dfrac{2s}{s^2+9}+\dfrac5{s+1}\right\}$.',
     [S(r'$\frac4{s^3}$: the table has $\frac{2}{s^3}\to t^2$, and $4$ is twice $2$.', r'\frac4{s^3}=2\cdot\frac2{s^3}\to2t^2'),
      S(r'$\frac6{s^2+9}$: $\omega=3$, and sin needs a $3$ on top.', r'2\cdot\frac3{s^2+9}\to2\sin3t'),
      S(r'$\frac{-2s}{s^2+9}$: an $s$ on top means cos.', r'-2\cdot\frac{s}{s^2+9}\to-2\cos3t'),
      S(r'$\frac5{s+1}$: this is $e^{-t}$.', r'5\cdot\frac1{s+1}\to5e^{-t}')],
     r'2t^2+2\sin3t-2\cos3t+5e^{-t}')
D.CO('warning', r'**Split a mixed top first.** $\dfrac{3s+8}{s^2+4}=3\cdot\dfrac{s}{s^2+4}+4\cdot\dfrac{2}{s^2+4}$. '
     r'The $s$ part is cos, the number part is sin.')
D.WHY('Where does the table come from?',
      r'Every row comes from one integral, $F(s)=\int_0^\infty f(t)e^{-st}\,dt$. '
      r'For $f=1$ it gives $\int_0^\infty e^{-st}\,dt=\frac1s$. You never do these integrals on the exam: use the table.')

D.H('A · Practice', level=2)
D.PR(r'Transform $3t^2-4\cos5t$', r'Find $\mathcal L\{3t^2-4\cos5t\}$.',
     [S(r'$t^2\to\frac{2}{s^3}$, so $3t^2\to\frac{6}{s^3}$.', r'\frac{6}{s^3}'),
      S(r'$\cos5t\to\frac{s}{s^2+25}$.', r'-\frac{4s}{s^2+25}')],
     r'\frac{6}{s^3}-\frac{4s}{s^2+25}')
D.PR(r'Transform $7-e^{-4t}+2\sinh3t$', r'Find $\mathcal L\{7-e^{-4t}+2\sinh3t\}$.',
     [S(r'$7\to\frac7s$ and $e^{-4t}\to\frac1{s+4}$.', r'\frac7s-\frac1{s+4}'),
      S(r'$\sinh3t\to\frac{3}{s^2-9}$, times $2$.', r'\frac{6}{s^2-9}')],
     r'\frac7s-\frac1{s+4}+\frac{6}{s^2-9}')
D.PR(r'Invert $\frac{10}{s^2+25}$', r'Find $\mathcal L^{-1}\left\{\dfrac{10}{s^2+25}\right\}$.',
     [S(r'$\omega=5$, so sin needs a $5$ on top. $10=2\cdot5$.', r'2\cdot\frac5{s^2+25}\to2\sin5t')],
     r'2\sin5t')
D.PR(r'Invert $\frac{3s+8}{s^2+4}$', r'Find $\mathcal L^{-1}\left\{\dfrac{3s+8}{s^2+4}\right\}$.',
     [S('**Split** the top into an $s$ part and a number part.', r'3\cdot\frac{s}{s^2+4}+4\cdot\frac{2}{s^2+4}'),
      S('**Read off:** cos from the $s$ part, sin from the number part.', r'3\cos2t+4\sin2t')],
     r'3\cos2t+4\sin2t')
D.PR(r'Invert three pieces', r'Find $\mathcal L^{-1}\left\{\dfrac6{s^4}+\dfrac1{s-5}+\dfrac2{s^2}\right\}$.',
     [S(r'$\frac{6}{s^4}=\frac{3!}{s^4}\to t^3$.', r't^3'),
      S(r'$\frac1{s-5}\to e^{5t}$ and $\frac2{s^2}\to2t$.', r'e^{5t}+2t')],
     r't^3+e^{5t}+2t')
D.PR('Invert a hyperbolic pair', r'Find $\mathcal L^{-1}\left\{\dfrac{s+8}{s^2-16}\right\}$.',
     [S(r'**Split.** A minus in the bottom means cosh and sinh, with $\beta=4$.', r'\frac{s}{s^2-16}+2\cdot\frac{4}{s^2-16}'),
      S('**Read off.**', r'\cosh4t+2\sinh4t')],
     r'\cosh4t+2\sinh4t', diff='intermediate')

# =====================================================================================================================
D.H('B · Shift in s: multiplying by an exponential')
kind('**Find the shift row, then drill** · 25 min.')
D.P(r'In the sheet’s $e^{s_0t}g(t)$ row, set $s_0=-a$. Multiplying by $e^{-at}$ replaces every $s$ by $s+a$.')
D.EQ(r'e^{-at}f(t)\ \longleftrightarrow\ F(s+a)', cites=D.cite('W7', 5))
D.P(r'**Short example:** $\cos3t\to\dfrac{s}{s^2+9}$, so')
D.EQ(r'e^{-2t}\cos3t\ \to\ \frac{s+2}{(s+2)^2+9}')
D.P('It also gives the two pairs you need for repeated factors:')
D.EQ(r'te^{-at}\to\frac1{(s+a)^2}')
D.EQ(r't^ne^{-at}\to\frac{n!}{(s+a)^{n+1}}')
D.EX(STAR + r'Lecture Example 9.4 · $\mathcal L\{t^2e^{-at}\}$', r'Find $\mathcal L\{t^2e^{-at}\}$.',
     [S('**Start** from the table without the exponential.', r't^2\to\frac{2}{s^3}'),
      S(r'**Shift:** replace $s$ by $s+a$.', r't^2e^{-at}\to\frac{2}{(s+a)^3}')],
     r'\frac{2}{(s+a)^3}', cites=D.cite('W9', 6))

D.H('B · Backward: complete the square', level=2)
D.P(r'If the bottom is a quadratic that won’t factor, like $s^2+4s+13$, complete the square. It becomes a shifted cos and sin.')
D.L([r'**Square:** half the middle number goes in the bracket. $s^2+4s+13=(s+2)^2+9$.',
     r'**Rewrite the top** using the same bracket. $2s+7=2(s+2)+3$.',
     r'**Read off:** $(s+a)$ on top gives $e^{-at}\cos$, a number on top gives $e^{-at}\sin$.'], ordered=True)
D.EX(r'Invert $\frac{2s+7}{s^2+4s+13}$', r'Find $\mathcal L^{-1}\left\{\dfrac{2s+7}{s^2+4s+13}\right\}$.',
     [S(r'**Square** the bottom. Half of $4$ is $2$, and $13-2^2=9$.', r's^2+4s+13=(s+2)^2+9'),
      S(r'**Rewrite the top** with $s+2$.', r'2s+7=2(s+2)+3'),
      S(r'**Split** into a cos piece and a sin piece. sin needs $\omega=3$ on top: it’s there.',
        r'2\cdot\frac{s+2}{(s+2)^2+9}+\frac{3}{(s+2)^2+9}'),
      S(r'**Read off** with $a=2$, $\omega=3$.', r'2e^{-2t}\cos3t+e^{-2t}\sin3t')],
     r'2e^{-2t}\cos3t+e^{-2t}\sin3t')

D.H('B · Practice', level=2)
D.PR(r'Transform $e^{-t}\sin4t$', r'Find $\mathcal L\{e^{-t}\sin4t\}$.',
     [S(r'$\sin4t\to\frac{4}{s^2+16}$.', r'\frac{4}{s^2+16}'),
      S(r'**Shift** $s\to s+1$.', r'\frac{4}{(s+1)^2+16}')],
     r'\frac{4}{(s+1)^2+16}')
D.PR(r'Transform $t^3e^{2t}$', r'Find $\mathcal L\{t^3e^{2t}\}$.',
     [S(r'$t^3\to\frac{6}{s^4}$.', r'\frac6{s^4}'),
      S(r'$e^{2t}$ means $a=-2$: **shift** $s\to s-2$.', r'\frac{6}{(s-2)^4}')],
     r'\frac{6}{(s-2)^4}')
D.PR(r'Invert $\frac{3}{(s+2)^2}$', r'Find $\mathcal L^{-1}\left\{\dfrac{3}{(s+2)^2}\right\}$.',
     [S(r'$\frac1{(s+2)^2}\to te^{-2t}$.', r'3te^{-2t}')],
     r'3te^{-2t}')
D.PR(r'Invert $\frac{s+3}{s^2+6s+13}$', r'Find $\mathcal L^{-1}\left\{\dfrac{s+3}{s^2+6s+13}\right\}$.',
     [S(r'**Square:** half of $6$ is $3$, and $13-9=4$.', r's^2+6s+13=(s+3)^2+4'),
      S(r'**Read off.** The top is already $s+3$.', r'e^{-3t}\cos2t')],
     r'e^{-3t}\cos2t')
D.PR(r'Invert $\frac{s+5}{s^2+2s+10}$', r'Find $\mathcal L^{-1}\left\{\dfrac{s+5}{s^2+2s+10}\right\}$.',
     [S('**Square** the bottom.', r's^2+2s+10=(s+1)^2+9'),
      S(r'**Rewrite the top:** $s+5=(s+1)+4$. sin needs a $3$, so write $4=\frac43\cdot3$.',
        r'\frac{s+1}{(s+1)^2+9}+\frac43\cdot\frac{3}{(s+1)^2+9}'),
      S('**Read off.**', r'e^{-t}\cos3t+\tfrac43e^{-t}\sin3t')],
     r'e^{-t}\cos3t+\tfrac43e^{-t}\sin3t', diff='intermediate')
D.PR(STAR + r'From Lecture Example 9.5 · Transform $e^{-at}\cosh\beta t$', r'Find $\mathcal L\{e^{-at}\cosh\beta t\}$.',
     [S(r'$\cosh\beta t\to\frac{s}{s^2-\beta^2}$.', r'\frac{s}{s^2-\beta^2}'),
      S(r'**Shift** $s\to s+a$ everywhere, top included.', r'\frac{s+a}{(s+a)^2-\beta^2}')],
     r'\frac{s+a}{(s+a)^2-\beta^2}', cites=D.cite('W9', 7))

# =====================================================================================================================
D.H('C · Partial fractions')
kind('**Drill** · 50 min. Most marks are won or lost here. It’s pure algebra: practise until it’s automatic.')
D.P(r'After you solve for $Y$, you get one big fraction. Partial fractions break it into small table-shaped pieces.')
D.EQ(r'\frac{s+7}{(s-1)(s+3)}=\frac{2}{s-1}-\frac{1}{s+3}')
D.P('**Which pieces to write** depends on the factors in the bottom:')
D.T(['Factor in the bottom', 'Pieces you write', 'They invert to'], [
    ['$(s+a)$', r'$\dfrac{A}{s+a}$', '$e^{-at}$'],
    ['$(s+a)^2$', r'$\dfrac{A}{s+a}+\dfrac{B}{(s+a)^2}$', r'$e^{-at}$ and $te^{-at}$'],
    ['$s^2+bs+c$ that won’t factor', r'$\dfrac{Bs+C}{s^2+bs+c}$', r'$e^{-at}\cos$ and $e^{-at}\sin$ (Part B)'],
])

D.H('C1 · Different linear factors: cover-up', level=2)
D.P(r'For the number over $(s+a)$: **cover** that factor, then plug $s=-a$ into what’s left.')
D.EX(r'Cover-up on $\frac{s+7}{(s-1)(s+3)}$', r'Invert $\dfrac{s+7}{(s-1)(s+3)}$.',
     [S('**Write** the pieces.', r'\frac{s+7}{(s-1)(s+3)}=\frac{A}{s-1}+\frac{B}{s+3}'),
      S(r'**A:** cover $(s-1)$, plug $s=1$.', r'A=\frac{1+7}{1+3}=2'),
      S(r'**B:** cover $(s+3)$, plug $s=-3$.', r'B=\frac{-3+7}{-3-1}=-1'),
      S('**Invert** each piece.', r'2e^{t}-e^{-3t}')],
     r'2e^{t}-e^{-3t}')
D.EX(STAR + 'Lecture Example 9.8 · Three real poles', r'Invert $F(s)=\dfrac{2s+12}{(s+1)(s^2+5s+6)}$.',
     [S('**Factor** the quadratic first.', r's^2+5s+6=(s+2)(s+3)'),
      S(r'**Cover-up** at $s=-1$.', r'K_1=\frac{2(-1)+12}{(1)(2)}=5'),
      S(r'**Cover-up** at $s=-2$.', r'K_2=\frac{2(-2)+12}{(-1)(1)}=-8'),
      S(r'**Cover-up** at $s=-3$.', r'K_3=\frac{2(-3)+12}{(-2)(-1)}=3'),
      S('**Invert.**', r'5e^{-t}-8e^{-2t}+3e^{-3t}')],
     r'f(t)=5e^{-t}-8e^{-2t}+3e^{-3t}', cites=D.cite('W9', 8, 9))

D.H('C2 · A repeated factor', level=2)
D.P('A squared factor needs **both** powers. Cover-up finds the top power. '
    r'Find the rest by matching the highest power of $s$, or by plugging in an easy $s$.')
D.EX(r'Repeated factor: $\frac{4}{s^2(s+2)}$', r'Invert $\dfrac{4}{s^2(s+2)}$.',
     [S(r'**Write** all pieces. $s^2$ is the factor $s$ twice.', r'\frac{4}{s^2(s+2)}=\frac As+\frac B{s^2}+\frac C{s+2}'),
      S(r'**B:** cover $s^2$, plug $s=0$.', r'B=\frac{4}{0+2}=2'),
      S(r'**C:** cover $(s+2)$, plug $s=-2$.', r'C=\frac{4}{(-2)^2}=1'),
      S(r'**A:** multiply out, $4=As(s+2)+B(s+2)+Cs^2$. The left has no $s^2$, so the $s^2$ terms cancel.', r'0=A+C\ \Rightarrow\ A=-1'),
      S(r'**Invert.** $\frac1{s^2}\to t$.', r'-1+2t+e^{-2t}')],
     r'-1+2t+e^{-2t}')
D.CO('tip', r'**Shortcut when the top is simple:** rewrite the top around the factor. '
     r'$\dfrac{2s+3}{(s+1)^2}=\dfrac{2(s+1)+1}{(s+1)^2}=\dfrac2{s+1}+\dfrac1{(s+1)^2}\to2e^{-t}+te^{-t}$.')

D.H('C3 · A quadratic that won’t factor', level=2)
D.P(r'Give the quadratic the piece $\frac{Bs+C}{\text{quadratic}}$. Find linear pieces by cover-up, then match powers of $s$.')
D.EX(STAR + r'From Lecture Example 8.2 · $\frac{1}{s(s^2+4)}$', r'Invert $P(s)=\dfrac{1}{s(s^2+4)}$.',
     [S('**Write** the pieces.', r'\frac{1}{s(s^2+4)}=\frac As+\frac{Bs+C}{s^2+4}'),
      S(r'**A:** cover $s$, plug $s=0$.', r'A=\frac14'),
      S('**Multiply out** by the bottom.', r'1=A(s^2+4)+(Bs+C)s'),
      S(r'**Match powers.** $s^2$: $0=A+B$. $s^1$: $0=C$.', r'B=-\tfrac14,\quad C=0'),
      S('**Invert.**', r'p(t)=\tfrac14-\tfrac14\cos2t')],
     r'\tfrac14-\tfrac14\cos2t', cites=D.cite('W8', 5))

D.H('C · Practice', level=2)
D.PR(r'Invert $\frac{5s-1}{(s+1)(s-2)}$', r'Find $\mathcal L^{-1}\left\{\dfrac{5s-1}{(s+1)(s-2)}\right\}$.',
     [S(r'**Cover-up** at $s=-1$: $\frac{-6}{-3}=2$. At $s=2$: $\frac{9}{3}=3$.', r'\frac2{s+1}+\frac3{s-2}'),
      S('**Invert.**', r'2e^{-t}+3e^{2t}')],
     r'2e^{-t}+3e^{2t}')
D.PR(r'Invert $\frac{1}{s(s+1)(s+2)}$', r'Find $\mathcal L^{-1}\left\{\dfrac{1}{s(s+1)(s+2)}\right\}$.',
     [S(r'**Cover-up:** $s=0$ gives $\frac1{2}$, $s=-1$ gives $\frac1{(-1)(1)}=-1$, $s=-2$ gives $\frac1{(-2)(-1)}=\frac12$.',
        r'\frac{1/2}{s}-\frac1{s+1}+\frac{1/2}{s+2}'),
      S('**Invert.**', r'\tfrac12-e^{-t}+\tfrac12e^{-2t}')],
     r'\tfrac12-e^{-t}+\tfrac12e^{-2t}')
D.PR(r'Invert $\frac{s+3}{(s+1)^2}$', r'Find $\mathcal L^{-1}\left\{\dfrac{s+3}{(s+1)^2}\right\}$.',
     [S(r'**Rewrite the top:** $s+3=(s+1)+2$.', r'\frac1{s+1}+\frac2{(s+1)^2}'),
      S('**Invert.**', r'e^{-t}+2te^{-t}')],
     r'e^{-t}+2te^{-t}')
D.PR(r'Invert $\frac{s+1}{s^2(s+2)}$', r'Find $\mathcal L^{-1}\left\{\dfrac{s+1}{s^2(s+2)}\right\}$.',
     [S('**Write** the pieces.', r'\frac As+\frac B{s^2}+\frac C{s+2}'),
      S(r'**Cover-up:** $s=0$ gives $B=\frac12$. $s=-2$ gives $C=\frac{-1}{4}$.', r'B=\tfrac12,\quad C=-\tfrac14'),
      S(r'**Match $s^2$:** the top has no $s^2$, so $A+C=0$.', r'A=\tfrac14'),
      S('**Invert.**', r'\tfrac14+\tfrac12t-\tfrac14e^{-2t}')],
     r'\tfrac14+\tfrac12t-\tfrac14e^{-2t}', diff='intermediate')
D.PR(r'Invert $\frac{8}{s(s^2+4)}$', r'Find $\mathcal L^{-1}\left\{\dfrac{8}{s(s^2+4)}\right\}$.',
     [S(r'It’s $8$ times the C3 example.', r'8\cdot\left(\frac{1/4}{s}-\frac{1}{4}\cdot\frac{s}{s^2+4}\right)'),
      S('**Invert.**', r'2-2\cos2t')],
     r'2-2\cos2t')
D.PR(r'Invert $\frac{10}{(s+1)(s^2+2s+5)}$', r'Find $\mathcal L^{-1}\left\{\dfrac{10}{(s+1)(s^2+2s+5)}\right\}$.',
     [S(r'**A:** cover $(s+1)$, plug $s=-1$: $\frac{10}{1-2+5}=\frac52$.', r'\frac{A}{s+1}+\frac{Bs+C}{s^2+2s+5},\quad A=\tfrac52'),
      S(r'**Multiply out:** $10=A(s^2+2s+5)+(Bs+C)(s+1)$. Match $s^2$: $0=A+B$. Plug $s=0$: $10=5A+C$.',
        r'B=-\tfrac52,\quad C=-\tfrac52'),
      S(r'**Square** the bottom: $(s+1)^2+4$. The top is $-\frac52(s+1)$.', r'\frac{5/2}{s+1}-\frac52\cdot\frac{s+1}{(s+1)^2+4}'),
      S('**Invert.**', r'\tfrac52e^{-t}-\tfrac52e^{-t}\cos2t')],
     r'\tfrac52e^{-t}-\tfrac52e^{-t}\cos2t', diff='intermediate')

# =====================================================================================================================
D.H('D · Solve an ODE with Laplace')
kind('**Drill** · 60 min. This is the main exam question. The recipe never changes.')
D.P(r'**The one new rule:** a derivative becomes $s$ times $Y$, minus the starting values.')
D.EQ(r'\mathcal L\{y^\prime\}=sY-y(0)', cites=D.cite('W7', 4, 5))
D.EQ(r'\mathcal L\{y^{\prime\prime}\}=s^2Y-s\,y(0)-y^\prime(0)')
D.P(r'Use $N=2$ in the sheet’s general derivative row. The powers of $s$ go down ($s^2$, $s$, $1$) as the derivative order increases ($Y$, $y(0)$, $y^\prime(0)$). '
    r'Plug the problem’s initial values into the terms evaluated at $0^-$.')
D.WHY('Why does a derivative turn into sY?',
      r'Integrate $\int_0^\infty y^\prime e^{-st}\,dt$ by parts. You get $-y(0)+s\int_0^\infty ye^{-st}\,dt=sY-y(0)$. '
      r'That’s where the starting value comes from. Not needed on the exam.')
D.H('D · The recipe', level=2)
D.L([r'**Transform** every term. Plug in the starting values right away.',
     r'**Solve for Y.** Group the $Y$ terms on the left, move everything else right.',
     r'**Split** with partial fractions (Part C).',
     r'**Invert** each piece with the table (Parts A and B).',
     r'**Check** $y(0)$ and $y^\prime(0)$ in your answer.'], ordered=True, cites=D.cite('W8', 1))
D.EX(r'First order: $y^\prime+3y=6$, $y(0)=1$', r'Solve $y^\prime+3y=6$ with $y(0)=1$.',
     [S(r'**Transform.** The constant $6$ becomes $\frac6s$.', r'sY-1+3Y=\frac6s'),
      S('**Solve for Y.**', (r'(s+3)Y=1+\frac6s=\frac{s+6}{s}', r'Y=\frac{s+6}{s(s+3)}')),
      S(r'**Split** by cover-up: $s=0$ gives $\frac63=2$, $s=-3$ gives $\frac{3}{-3}=-1$.', r'Y=\frac2s-\frac1{s+3}'),
      S('**Invert.**', r'y=2-e^{-3t}'),
      S(r'**Check:** $y(0)=2-1=1$ ✓')],
     r'y=2-e^{-3t}')
D.EX(r'Second order: $y^{\prime\prime}+3y^\prime+2y=0$', r'Solve $y^{\prime\prime}+3y^\prime+2y=0$ with $y(0)=3$, $y^\prime(0)=-4$.',
     [S(r'**Transform.** Watch the sign: $-y^\prime(0)=-(-4)=+4$.', r'(s^2Y-3s+4)+3(sY-3)+2Y=0'),
      S(r'**Solve for Y.** The $Y$ terms give $(s^2+3s+2)Y$. Move $-3s+4-9$ to the right.', r'Y=\frac{3s+5}{(s+1)(s+2)}'),
      S(r'**Split** by cover-up: $s=-1$ gives $\frac21=2$, $s=-2$ gives $\frac{-1}{-1}=1$.', r'Y=\frac2{s+1}+\frac1{s+2}'),
      S('**Invert.**', r'y=2e^{-t}+e^{-2t}'),
      S(r'**Check:** $y(0)=2+1=3$ ✓ and $y^\prime(0)=-2-2=-4$ ✓')],
     r'y=2e^{-t}+e^{-2t}')
D.CO('warning', r'**The most common mistake:** losing a starting value or its sign. '
     r'Write $s^2Y-s\,y(0)-y^\prime(0)$ with the numbers plugged in **before** anything else.')
D.EX(STAR + r'Pre-tutorial 7 · $y^{\prime\prime}+y=3\cos2t+3$', r'Solve $y^{\prime\prime}+y=3\cos2t+3$ with $y(0)=0$, $y^\prime(0)=-4$.',
     [S(r'**Transform.** $y(0)=0$ and $-y^\prime(0)=+4$. The right side uses the cos and constant rows.',
        r's^2Y+4+Y=\frac{3s}{s^2+4}+\frac3s'),
      S(r'**Solve for Y.** Move the $4$ right and divide by $s^2+1$.',
        r'Y=\frac{3s}{(s^2+1)(s^2+4)}+\frac{3}{s(s^2+1)}-\frac{4}{s^2+1}'),
      S(r'**Split** the first piece. Cover-up works with $s^2$ as one letter: $\frac{3}{(s^2+1)(s^2+4)}=\frac1{s^2+1}-\frac1{s^2+4}$. Then multiply by $s$.',
        r'\frac{3s}{(s^2+1)(s^2+4)}=\frac{s}{s^2+1}-\frac{s}{s^2+4}'),
      S('**Split** the second piece, like C3.', r'\frac{3}{s(s^2+1)}=\frac3s-\frac{3s}{s^2+1}'),
      S('**Collect** the pieces.', r'Y=\frac3s-\frac{2s}{s^2+1}-\frac{s}{s^2+4}-\frac{4}{s^2+1}'),
      S('**Invert.**', r'y=3-2\cos t-\cos2t-4\sin t'),
      S(r'**Check:** $y(0)=3-2-1=0$ ✓. Only $-4\sin t$ has a slope at $0$: $y^\prime(0)=-4$ ✓')],
     r'y=3-2\cos t-\cos2t-4\sin t', cites=D.cite('T7', 1))

D.H('D · Practice', level=2)
D.PR(r'First order: $y^\prime-2y=4$', r'Solve $y^\prime-2y=4$ with $y(0)=0$.',
     [S('**Transform.**', r'sY-0-2Y=\frac4s'),
      S('**Solve for Y.**', r'Y=\frac{4}{s(s-2)}'),
      S(r'**Split:** $s=0$ gives $\frac{4}{-2}=-2$, $s=2$ gives $\frac42=2$.', r'Y=-\frac2s+\frac2{s-2}'),
      S('**Invert.**', r'y=2e^{2t}-2'),
      S(r'**Check:** $y(0)=2-2=0$ ✓')],
     r'y=2e^{2t}-2')
D.PR(r'First order: $y^\prime+y=2$', r'Solve $y^\prime+y=2$ with $y(0)=5$.',
     [S('**Transform.**', r'sY-5+Y=\frac2s'),
      S('**Solve for Y.**', r'Y=\frac{5s+2}{s(s+1)}'),
      S(r'**Split:** $s=0$ gives $2$, $s=-1$ gives $\frac{-3}{-1}=3$.', r'Y=\frac2s+\frac3{s+1}'),
      S('**Invert.**', r'y=2+3e^{-t}'),
      S(r'**Check:** $y(0)=5$ ✓')],
     r'y=2+3e^{-t}')
D.PR('W8 Practice 1 · Two real roots', r'Solve $y^{\prime\prime}-4y^\prime+3y=0$ with $y(0)=3$, $y^\prime(0)=5$.',
     [S('**Transform.**', r'(s^2Y-3s-5)-4(sY-3)+3Y=0'),
      S(r'**Solve for Y.** $(s^2-4s+3)Y=3s+5-12$.', r'Y=\frac{3s-7}{(s-1)(s-3)}'),
      S(r'**Split:** $s=1$ gives $\frac{-4}{-2}=2$, $s=3$ gives $\frac22=1$.', r'Y=\frac2{s-1}+\frac1{s-3}'),
      S('**Invert.**', r'y=2e^t+e^{3t}'),
      S(r'**Check:** $y(0)=3$ ✓, $y^\prime(0)=2+3=5$ ✓')],
     r'y=2e^t+e^{3t}', cites=D.cite('P8', 1))
D.PR(r'Second order: $y^{\prime\prime}+5y^\prime+6y=0$', r'Solve $y^{\prime\prime}+5y^\prime+6y=0$ with $y(0)=1$, $y^\prime(0)=0$.',
     [S('**Transform.**', r'(s^2Y-s-0)+5(sY-1)+6Y=0'),
      S('**Solve for Y.**', r'Y=\frac{s+5}{(s+2)(s+3)}'),
      S(r'**Split:** $s=-2$ gives $\frac31=3$, $s=-3$ gives $\frac2{-1}=-2$.', r'Y=\frac3{s+2}-\frac2{s+3}'),
      S('**Invert.**', r'y=3e^{-2t}-2e^{-3t}'),
      S(r'**Check:** $y(0)=1$ ✓, $y^\prime(0)=-6+6=0$ ✓')],
     r'y=3e^{-2t}-2e^{-3t}')
D.PR(r'Complex roots: $y^{\prime\prime}+2y^\prime+5y=0$', r'Solve $y^{\prime\prime}+2y^\prime+5y=0$ with $y(0)=1$, $y^\prime(0)=1$.',
     [S('**Transform.**', r'(s^2Y-s-1)+2(sY-1)+5Y=0'),
      S('**Solve for Y.**', r'Y=\frac{s+3}{s^2+2s+5}'),
      S(r'**Complete the square:** $(s+1)^2+4$. Rewrite the top: $s+3=(s+1)+2$.', r'\frac{s+1}{(s+1)^2+4}+\frac{2}{(s+1)^2+4}'),
      S('**Invert.**', r'y=e^{-t}\cos2t+e^{-t}\sin2t'),
      S(r'**Check:** $y(0)=1$ ✓, $y^\prime(0)=-1+2=1$ ✓')],
     r'y=e^{-t}\cos2t+e^{-t}\sin2t', diff='intermediate')
D.PR(STAR + 'Pre-tutorial 6 · A particular solution with Laplace',
     r'Use the Laplace transform to find a particular solution to $y^{\prime\prime}+y=3\cos2t+3$. No starting values are given.',
     [S(r'**Pick starting values.** Any particular solution is fine, so choose $y(0)=y^\prime(0)=0$: the algebra is shortest.', ''),
      S('**Transform.**', r'(s^2+1)Y=\frac{3s}{s^2+4}+\frac3s'),
      S('**Split** with the same two pieces as Pre-tutorial 7 (above).', r'Y=\frac{s}{s^2+1}-\frac{s}{s^2+4}+\frac3s-\frac{3s}{s^2+1}'),
      S('**Collect and invert.**', r'y_p=3-2\cos t-\cos2t')],
     r'y_p=3-2\cos t-\cos2t', cites=D.cite('PT6', 1))
D.PR('W8 Practice 2 · Exponential right side', r'Solve $y^{\prime\prime}+9y=20e^{-t}$ with $y(0)=0$, $y^\prime(0)=1$.',
     [S('**Transform.**', r's^2Y-1+9Y=\frac{20}{s+1}'),
      S('**Solve for Y.**', r'Y=\frac{1}{s^2+9}+\frac{20}{(s+1)(s^2+9)}'),
      S(r'**Split** the second piece: $A=\frac{20}{10}=2$. Match $s^2$: $0=A+B$, so $B=-2$. Plug $s=0$: $20=9A+C$, so $C=2$.',
        r'\frac{2}{s+1}+\frac{-2s+2}{s^2+9}'),
      S(r'**Collect:** $\frac{1}{s^2+9}+\frac{2}{s^2+9}=\frac{3}{s^2+9}$.', r'Y=\frac2{s+1}-\frac{2s}{s^2+9}+\frac{3}{s^2+9}'),
      S('**Invert.**', r'y=2e^{-t}-2\cos3t+\sin3t'),
      S(r'**Check:** $y(0)=2-2=0$ ✓, $y^\prime(0)=-2+3=1$ ✓')],
     r'y=2e^{-t}-2\cos3t+\sin3t', diff='intermediate', cites=D.cite('P8', 1))
D.PR('W8 Practice 3 · Constant right side', r'Solve $y^{\prime\prime}+8y^\prime+25y=100$ with $y(0)=2$, $y^\prime(0)=20$.',
     [S('**Transform.**', r'(s^2Y-2s-20)+8(sY-2)+25Y=\frac{100}s'),
      S(r'**Solve for Y.** $(s^2+8s+25)Y=2s+36+\frac{100}{s}$.', r'Y=\frac{2s^2+36s+100}{s(s^2+8s+25)}'),
      S(r'**Split:** $A=\frac{100}{25}=4$. Match $s^2$: $2=A+B$, so $B=-2$. Match $s$: $36=8A+C$, so $C=4$.',
        r'Y=\frac4s+\frac{-2s+4}{s^2+8s+25}'),
      S(r'**Square:** $(s+4)^2+9$. Top: $-2s+4=-2(s+4)+12$, and $12=4\cdot3$.',
        r'\frac4s-2\cdot\frac{s+4}{(s+4)^2+9}+4\cdot\frac{3}{(s+4)^2+9}'),
      S('**Invert.**', r'y=4-2e^{-4t}\cos3t+4e^{-4t}\sin3t'),
      S(r'**Check:** $y(0)=4-2=2$ ✓, $y^\prime(0)=8+12=20$ ✓')],
     r'y=4-2e^{-4t}\cos3t+4e^{-4t}\sin3t', diff='intermediate', cites=D.cite('P8', 2))
D.PR(r'W8 Practice 5 · A $t$ on the right', r'Solve $y^{\prime\prime}-2y^\prime+y=12t$ with $y(0)=4$, $y^\prime(0)=1$.',
     [S('**Transform.**', r'(s^2Y-4s-1)-2(sY-4)+Y=\frac{12}{s^2}'),
      S(r'**Solve for Y.** $(s-1)^2Y=4s-7+\frac{12}{s^2}$.', r'Y=\frac{4s^3-7s^2+12}{s^2(s-1)^2}'),
      S('**Write** the pieces: two repeated factors.', r'\frac As+\frac B{s^2}+\frac C{s-1}+\frac D{(s-1)^2}'),
      S(r'**Cover-up:** $s=0$ gives $B=12$. $s=1$ gives $D=4-7+12=9$.', r'B=12,\quad D=9'),
      S(r'**Match $s^3$:** $4=A+C$. **Plug $s=2$:** $\frac{16}{4}=\frac A2+3+C+9$, so $\frac A2+C=-8$.', r'A=24,\quad C=-20'),
      S('**Invert.**', r'y=24+12t-20e^t+9te^t'),
      S(r'**Check:** $y(0)=24-20=4$ ✓, $y^\prime(0)=12-20+9=1$ ✓')],
     r'y=24+12t-20e^t+9te^t', diff='intermediate', cites=D.cite('P8', 3))
D.PR(STAR + r'Lecture Example 8.1 · A cubed factor (hardest one)',
     r'Solve $2y^{\prime\prime}+3y^\prime-2y=te^{-2t}$ with $y(0)=0$, $y^\prime(0)=-2$.',
     [S(r'**Transform.** $te^{-2t}\to\frac1{(s+2)^2}$.', r'2(s^2Y+2)+3sY-2Y=\frac{1}{(s+2)^2}'),
      S(r'**Solve for Y.** $2s^2+3s-2=(2s-1)(s+2)$.', r'Y=\frac{1-4(s+2)^2}{(2s-1)(s+2)^3}'),
      S('**Write** all pieces.', r'\frac{A}{2s-1}+\frac{B}{s+2}+\frac{C}{(s+2)^2}+\frac{D}{(s+2)^3}'),
      S(r'**Cover-up** $D$ at $s=-2$: top $=1$, $(2s-1)=-5$.', r'D=-\tfrac15'),
      S(r'**Cover-up** $A$ at $s=\frac12$: top $=1-25=-24$, $(s+2)^3=\frac{125}8$.', r'A=-\tfrac{192}{125}'),
      S(r'**Match $s^3$:** the top has no $s^3$, so $A+2B=0$.', r'B=\tfrac{96}{125}'),
      S(r'**Plug $s=0$** into the multiplied-out form: the top is $1-16=-15$, so $-15=8A-4B-2C-D$. Put in $A$, $B$, $D$.', r'C=-\tfrac2{25}'),
      S(r'**Invert.** $\frac{1}{2s-1}=\frac12\cdot\frac1{s-1/2}$ and $\frac{1}{(s+2)^3}\to\frac12t^2e^{-2t}$.',
        r'y=-\tfrac{96}{125}e^{t/2}+\tfrac{96}{125}e^{-2t}-\tfrac{2}{25}te^{-2t}-\tfrac1{10}t^2e^{-2t}'),
      S(r'**Check:** $y(0)=0$ ✓')],
     r'y=-\tfrac{96}{125}e^{t/2}+\tfrac{96}{125}e^{-2t}-\tfrac{2}{25}te^{-2t}-\tfrac1{10}t^2e^{-2t}',
     diff='intermediate', cites=D.cite('W8', 1, 2, 3))

# =====================================================================================================================
D.H('E · Steps and delays')
kind('**Understand the picture, then drill** · 45 min.')
D.P(r'**The step** $u(t-a)$ is a switch: $0$ before $t=a$, $1$ after.')
D.EQ('u(t-a)=' + cases(r'0, & t<a', r'1, & t>a'), cites=D.cite('W9', 1, 2))
D.P(r'**A window** switches on at $a$ and off at $b$: $u(t-a)-u(t-b)$.')

D.H('E1 · Write a piecewise input with steps', level=2)
D.P(r'**Jumps method (flat pieces):** start at $0$ and walk left to right. At each jump, add (size of jump)$\cdot u(t-\text{where})$.')
D.EX(STAR + 'The input of Lecture Example 8.2',
     r'Write $f(t)=1$ for $0<t<1$, $-1$ for $1<t<2$, $0$ for $t>2$ with steps.',
     [S(r'**Jumps:** up $1$ at $t=0$, down $2$ at $t=1$, up $1$ at $t=2$.', r'f(t)=u(t)-2u(t-1)+u(t-2)'),
      S(r'**Check** each interval: $1$, then $1-2=-1$, then $1-2+1=0$ ✓')],
     r'f(t)=u(t)-2u(t-1)+u(t-2)', cites=D.cite('W8', 4))
D.P(r'**Windows method (any pieces):** multiply each formula by its window, then add. '
    r'$f=t$ on $(0,2)$ and $2$ after is $t\,[u(t)-u(t-2)]+2\,u(t-2)$.')

D.H('E2 · The delay rule', level=2)
D.P(r'Find the $g(t-t_0)$ row and set $t_0=a$. A causal copy delayed by $a$ gets a factor $e^{-as}$. The step $u(t-a)$ makes that delayed start explicit.')
D.EQ(r'f(t-a)\,u(t-a)\ \longleftrightarrow\ e^{-as}F(s)', cites=D.cite('W9', 4))
D.GRAPH('''
title "Slide the delay $a$"
x -0.5 8 label="$t$" height=240
y -0.2 1.2
slider a 0 4 2 step=0.5 label="$a$"
curve "exp(-x)*step(x)" color=0 dash label="$e^{-t}u(t)$"
curve "step(x-a)*exp(-(x-a))" color=1 label="$e^{-(t-a)}u(t-a)$"
caption "Same shape, started $a$ seconds later. In $s$, that is just a factor $e^{-as}$."
''')
D.P(r'**The catch:** every $t$ inside must appear as $(t-a)$, with the same $a$ as the step.')
D.L([r'$4u(t-3)\to\dfrac{4e^{-3s}}{s}$. A constant has no $t$ to fix.',
     r'$(t-2)\,u(t-2)\to\dfrac{e^{-2s}}{s^2}$. Already in the right form.',
     r'$t\,u(t-2)$: rewrite $t=(t-2)+2$ first, giving $e^{-2s}\left(\dfrac1{s^2}+\dfrac2s\right)$.'])
D.CO('tip', r'**Shortcut for $g(t)\,u(t-a)$:** replace $t$ by $t+a$ in $g$, transform, then multiply by $e^{-as}$. '
     r'For $t\,u(t-2)$: $g(t+2)=t+2\to\frac1{s^2}+\frac2s$, times $e^{-2s}$.')
D.EX('W7 Practice 2 · A delayed exponential', r'Find $\mathcal L\{-20e^{-5(t-2)}u(t-2)\}$.',
     [S(r'**Check the form.** Every $t$ is already $(t-2)$, matching $u(t-2)$.', ''),
      S('**Transform the shape** without the delay.', r'-20e^{-5t}\to\frac{-20}{s+5}'),
      S(r'**Add the delay** factor $e^{-2s}$.', r'F(s)=\frac{-20e^{-2s}}{s+5}')],
     r'F(s)=-\frac{20e^{-2s}}{s+5}', cites=D.cite('P7', 1))
D.P(r'**Backward:** an $e^{-as}$ in $Y$ means: invert without it, then replace $t$ by $t-a$ and multiply by $u(t-a)$.')
D.EX(r'Invert $\frac{3e^{-2s}}{(s+4)^2}$', r'Find $\mathcal L^{-1}\left\{\dfrac{3e^{-2s}}{(s+4)^2}\right\}$.',
     [S(r'**Ignore** $e^{-2s}$ and invert.', r'\frac{3}{(s+4)^2}\to3te^{-4t}'),
      S(r'**Delay by 2:** every $t\to t-2$, times $u(t-2)$.', r'3(t-2)e^{-4(t-2)}u(t-2)')],
     r'3(t-2)e^{-4(t-2)}u(t-2)')

D.H('E3 · Shortcut for straight-line graphs: jumps and corners', level=2)
D.P('For a graph made of flat and sloped straight pieces, read two things off the graph:')
D.L([r'**Jump** of size $K$ at $t=a$ gives $\dfrac{K e^{-as}}{s}$.',
     r'**Corner** where the slope changes by $m$ at $t=a$ gives $\dfrac{m e^{-as}}{s^2}$.'])
D.P(r'A jump is a step ($\frac1s$). A corner starts a ramp ($\frac1{s^2}$).')
D.EX(STAR + 'Lecture Example 9.2 · Trapezoid',
     r'$f$ rises from $0$ to $10$ on $0<t<2$, stays at $10$ until $t=6$, then falls to $0$ at $t=8$. Find $F(s)$.',
     [S(r'**Slopes** of the pieces: $5$, then $0$, then $-5$, then $0$.', ''),
      S(r'**Corners:** the slope changes by $+5$ at $0$, $-5$ at $2$, $-5$ at $6$, $+5$ at $8$. No jumps.',
        r'f=5t\,u(t)-5(t-2)u(t-2)-5(t-6)u(t-6)+5(t-8)u(t-8)'),
      S(r'**Transform** each corner with $\frac{me^{-as}}{s^2}$.', r'F(s)=\frac{5}{s^2}\left(1-e^{-2s}-e^{-6s}+e^{-8s}\right)')],
     r'F(s)=\frac{5}{s^2}\left(1-e^{-2s}-e^{-6s}+e^{-8s}\right)', cites=D.cite('W9', 5))

D.H('E · Practice', level=2)
D.PR('A flat pulse', r'$f(t)=3$ for $0<t<2$ and $0$ after. Write it with steps and find $F(s)$.',
     [S(r'**Jumps:** up $3$ at $0$, down $3$ at $2$.', r'f=3u(t)-3u(t-2)'),
      S('**Transform.**', r'F(s)=\frac{3\left(1-e^{-2s}\right)}{s}')],
     r'F(s)=\frac{3(1-e^{-2s})}{s}')
D.PR('A switch versus a pulse', r'Find the transforms of $4u(t-3)$ and of a pulse of height $4$ from $t=3$ to $t=5$.',
     [S(r'**Switch:** $\frac4s$, delayed by $3$.', r'\frac{4e^{-3s}}s'),
      S(r'**Pulse:** $4[u(t-3)-u(t-5)]$.', r'\frac{4\left(e^{-3s}-e^{-5s}\right)}{s}')],
     r'\frac{4e^{-3s}}s,\quad \frac{4(e^{-3s}-e^{-5s})}{s}')
D.PR(r'Transform $t\,u(t-1)$', r'Find $\mathcal L\{t\,u(t-1)\}$.',
     [S(r'**Rewrite** $t=(t-1)+1$.', r'(t-1)u(t-1)+u(t-1)'),
      S('**Transform** each with the delay rule.', r'e^{-s}\left(\frac1{s^2}+\frac1s\right)')],
     r'e^{-s}\left(\frac1{s^2}+\frac1s\right)')
D.PR(r'Invert $\frac{e^{-3s}}{s+1}$', r'Find $\mathcal L^{-1}\left\{\dfrac{e^{-3s}}{s+1}\right\}$.',
     [S(r'**Ignore** $e^{-3s}$: $\frac{1}{s+1}\to e^{-t}$.', r'e^{-t}'),
      S('**Delay by 3.**', r'e^{-(t-3)}u(t-3)')],
     r'e^{-(t-3)}u(t-3)')
D.PR(r'Invert $\frac{1-e^{-2s}}{s^2}$', r'Find $\mathcal L^{-1}\left\{\dfrac{1-e^{-2s}}{s^2}\right\}$ and describe the graph.',
     [S(r'$\frac1{s^2}\to t$. The second piece is the same ramp, delayed by 2.', r't\,u(t)-(t-2)u(t-2)'),
      S(r'**Graph:** a ramp up to $2$ at $t=2$, then flat at $2$ (the second ramp cancels the slope).', '')],
     r't\,u(t)-(t-2)u(t-2)')
D.PR(STAR + 'Lecture Example 9.1 · Triangle wave',
     r'$f$ rises from $(0,0)$ to $(1,2)$, falls through $(2,0)$ to $(3,-2)$, then rises to $(4,0)$, and is $0$ after. Find $F(s)$.',
     [S(r'**Slopes:** $2$ on $(0,1)$, $-2$ on $(1,3)$, $2$ on $(3,4)$, $0$ after.', ''),
      S(r'**Corners:** $+2$ at $0$, $-4$ at $1$, $+4$ at $3$, $-2$ at $4$.',
        r'f=2t\,u(t)-4(t-1)u(t-1)+4(t-3)u(t-3)-2(t-4)u(t-4)'),
      S('**Transform.**', r'F(s)=\frac{2-4e^{-s}+4e^{-3s}-2e^{-4s}}{s^2}')],
     r'F(s)=\frac{2-4e^{-s}+4e^{-3s}-2e^{-4s}}{s^2}', diff='intermediate', cites=D.cite('W9', 5))
D.PR(STAR + 'Lecture Example 9.3 · One cycle of a sine',
     r'Find the transform of $f(t)=10\sin\pi t\,[u(t)-u(t-2)]$.',
     [S(r'**Make the second piece delayed.** $\sin(\pi(t-2))=\sin(\pi t-2\pi)=\sin\pi t$.',
        r'f=10\sin(\pi t)\,u(t)-10\sin\big(\pi(t-2)\big)u(t-2)'),
      S(r'**Transform:** $\sin\pi t\to\frac{\pi}{s^2+\pi^2}$, then delay the second.', r'F(s)=\frac{10\pi\left(1-e^{-2s}\right)}{s^2+\pi^2}')],
     r'F(s)=\frac{10\pi(1-e^{-2s})}{s^2+\pi^2}', diff='intermediate', cites=D.cite('W9', 6))
D.PR('W7 Practice 5 · Three windows',
     r'Find $\mathcal L\{f\}$ for $f(t)=(8t-8)[u(t-1)-u(t-2)]+(24-8t)[u(t-2)-u(t-4)]+(8t-40)[u(t-4)-u(t-5)]$.',
     [S(r'**Picture it.** $0\to8$ on $(1,2)$, $8\to-8$ on $(2,4)$, $-8\to0$ on $(4,5)$. No jumps.', ''),
      S(r'**Slopes:** $8$, $-8$, $8$, then $0$. **Corners:** $+8$ at $1$, $-16$ at $2$, $+16$ at $4$, $-8$ at $5$.', ''),
      S('**Transform** each corner.', r'F(s)=\frac{8e^{-s}-16e^{-2s}+16e^{-4s}-8e^{-5s}}{s^2}')],
     r'F(s)=\frac{8\left(e^{-s}-2e^{-2s}+2e^{-4s}-e^{-5s}\right)}{s^2}', diff='intermediate', cites=D.cite('P7', 3))

# =====================================================================================================================
D.H('F · Impulses')
kind('**Understand** · 15 min. Three facts, nothing else.')
D.P(r'$\delta(t-a)$ is a **kick** at $t=a$: zero everywhere else, with area $1$. Think of a hammer hit.')
D.P(r'**Fact 1, sifting.** Inside an integral, $\delta(t-a)$ picks out $f(a)$ if $a$ is inside the limits. Practise this rule from memory for integrals with impulses.')
D.EQ(r'\int_{-\infty}^{\infty}f(t)\,\delta(t-a)\,dt=f(a)', cites=D.cite('W7', 2))
D.P(r'**Fact 2, transform.** Start with the sheet’s $\delta(t)\leftrightarrow 1$ pair and apply the delay row.')
D.EQ(r'\delta(t-a)\ \longleftrightarrow\ e^{-as}', cites=D.cite('W7', 3))
D.P(r'**Fact 3:** the kick is the step’s slope, $\delta(t)=\frac{d}{dt}u(t)$. Part I uses this.')
D.EX('W7 Practice 1(a) · Sift two kicks', r'Evaluate $I=\displaystyle\int_{-2}^{4}(t^3+4)\,[\delta(t)+4\delta(t-2)]\,dt$.',
     [S(r'**Which kicks are inside** $[-2,4]$? Both, at $t=0$ and $t=2$.', ''),
      S(r'**Sift:** plug each kick’s time into $t^3+4$.', r'(0+4)+4(8+4)'),
      S('**Add.**', r'4+48=52')],
     r'I=52', cites=D.cite('P7', 1))

D.H('F · Practice', level=2)
D.PR('W7 Practice 1(b) · One kick is outside', r'Evaluate $I=\displaystyle\int_{-3}^{4}t^2\,[\delta(t)+\delta(t+2.5)+\delta(t-5)]\,dt$.',
     [S(r'**Kick times:** $0$, $-2.5$, $5$. Only $0$ and $-2.5$ are inside $[-3,4]$.', ''),
      S(r'**Sift** into $t^2$.', r'0^2+(-2.5)^2=6.25')],
     r'I=6.25', cites=D.cite('P7', 1))
D.PR(STAR + r'Lecture Example 7.1 · A kick with $2t$ inside',
     r'If $f$ is continuous at $t=a/2$, find $\displaystyle\int_{-\infty}^{\infty}f(t)\,\delta(2t-a)\,dt$.',
     [S(r'**Substitute** $r=2t$, so $dt=\frac12dr$.', r'\frac12\int_{-\infty}^{\infty}f\!\left(\frac r2\right)\delta(r-a)\,dr'),
      S(r'**Sift** at $r=a$.', r'\frac12f\!\left(\frac a2\right)')],
     r'\tfrac12f(a/2)', diff='intermediate', cites=D.cite('W7', 2))
D.PR('Kick versus switch', r'Find $\mathcal L\{4\delta(t-3)\}$ and $\mathcal L\{4u(t-3)\}$.',
     [S(r'**Kick:** $4e^{-3s}$. **Switch:** $\frac{4e^{-3s}}{s}$. The switch has an extra $\frac1s$.', r'4e^{-3s},\quad\frac{4e^{-3s}}{s}')],
     r'4e^{-3s},\quad\frac{4e^{-3s}}{s}')

# =====================================================================================================================
D.H('G · ODEs with switches and kicks')
kind(r'**Drill** · 45 min. Same recipe as Part D. New: keep each $e^{-as}$ with its piece and delay that piece at the end.')
D.L([r'**Transform.** A step $u(t-a)$ gives $\frac{e^{-as}}{s}$. A kick $\delta(t-a)$ gives $e^{-as}$.',
     r'**Solve for Y.** Pull out the common fraction, like $Y=P(s)\,(1-2e^{-s}+e^{-2s})$.',
     r'**Split** $P(s)$ only. Ignore the exponentials here.',
     r'**Invert** $P$ to get $p(t)$. Each $e^{-as}$ adds a delayed copy $p(t-a)\,u(t-a)$.',
     r'**Check:** a step keeps $y$ and $y^\prime$ smooth. A kick of size $J$ in $y^{\prime\prime}+\dots$ makes $y^\prime$ jump by $J$.'],
    ordered=True, cites=D.cite('W8', 1))
D.EX(STAR + 'Lecture Example 8.2 · A switched input',
     r'Solve $y^{\prime\prime}+4y=f(t)$, $f=u(t)-2u(t-1)+u(t-2)$, with $y(0)=y^\prime(0)=0$.',
     [S(r'**Transform.** Zero starting values. Each step gives $\frac{e^{-as}}s$.', r'(s^2+4)Y=\frac1s-\frac{2e^{-s}}s+\frac{e^{-2s}}s'),
      S(r'**Solve for Y** and pull out the common piece $P(s)$.', (r'Y=P(s)\left(1-2e^{-s}+e^{-2s}\right)', r'P(s)=\frac{1}{s(s^2+4)}')),
      S(r'**Split** $P$ (done in C3).', r'P(s)=\frac14\cdot\frac1s-\frac14\cdot\frac{s}{s^2+4}'),
      S(r'**Invert** $P$.', r'p(t)=\tfrac14\left(1-\cos2t\right)'),
      S(r'**Delay** one copy of $p$ per exponential.', r'y=p(t)u(t)-2p(t-1)u(t-1)+p(t-2)u(t-2)')],
     r'y=\tfrac14(1-\cos2t)u(t)-\tfrac12\big(1-\cos2(t-1)\big)u(t-1)+\tfrac14\big(1-\cos2(t-2)\big)u(t-2)',
     cites=D.cite('W8', 4, 5))
D.EX(STAR + 'Lecture Example 8.3 · A kick', r'Solve $y^{\prime\prime}+4y=\delta(t-2\pi)$ with $y(0)=0$, $y^\prime(0)=-2$.',
     [S(r'**Transform.** $-y^\prime(0)=+2$, and the kick gives $e^{-2\pi s}$.', r's^2Y+2+4Y=e^{-2\pi s}'),
      S('**Solve for Y.**', r'Y=-\frac{2}{s^2+4}+\frac{e^{-2\pi s}}{s^2+4}'),
      S(r'**Invert.** $\frac{1}{s^2+4}=\frac12\cdot\frac{2}{s^2+4}\to\frac12\sin2t$. Delay the second piece by $2\pi$.',
        r'y=-\sin2t+\tfrac12\sin\big(2(t-2\pi)\big)u(t-2\pi)'),
      S(r'**Simplify:** $\sin(2t-4\pi)=\sin2t$.', r'y=-\sin2t+\tfrac12\sin2t\;u(t-2\pi)'),
      S(r'**Check the kick:** the new piece starts with slope $\frac12\cdot2=1$, so $y^\prime$ jumps by $1$ ✓')],
     r'y=-\sin2t+\tfrac12\sin2t\,u(t-2\pi)', cites=D.cite('W8', 5, 6))
D.CO('warning', r'**Don’t drop the $\frac12$.** $\frac{1}{s^2+4}$ is $\frac12\sin2t$, not $\sin2t$. Always fix the number on top (Part A).')

D.H('G · Practice', level=2)
D.PR('A kick, zero start', r'Solve $y^{\prime\prime}+4y=6\delta(t-3)$ with $y(0)=y^\prime(0)=0$. How much does $y^\prime$ jump?',
     [S('**Transform.**', r'(s^2+4)Y=6e^{-3s}'),
      S(r'**Invert** without the delay: $\frac{6}{s^2+4}=3\cdot\frac{2}{s^2+4}\to3\sin2t$.', r'3\sin2t'),
      S('**Delay by 3.**', r'y=3\sin\big(2(t-3)\big)u(t-3)'),
      S(r'**Jump:** the slope at the start is $3\cdot2=6$, the kick’s size ✓')],
     r'y=3\sin\big(2(t-3)\big)u(t-3),\ \text{jump }6')
D.PR('W8 Practice 4 · A kick and a repeated root', r'Solve $y^{\prime\prime}+4y^\prime+4y=6\delta(t-2)$ with $y(0)=y^\prime(0)=0$.',
     [S('**Transform.**', r'(s+2)^2Y=6e^{-2s}'),
      S(r'**Invert** without the delay.', r'\frac{6}{(s+2)^2}\to6te^{-2t}'),
      S('**Delay by 2.**', r'y=6(t-2)e^{-2(t-2)}u(t-2)')],
     r'y=6(t-2)e^{-2(t-2)}u(t-2)', cites=D.cite('P8', 2))
D.PR('Switch on, then off', r'Solve $y^\prime+2y=6[u(t-1)-u(t-3)]$ with $y(0)=1$.',
     [S('**Transform.**', r'sY-1+2Y=\frac{6}{s}\left(e^{-s}-e^{-3s}\right)'),
      S('**Solve for Y.**', r'Y=\frac1{s+2}+\frac{6}{s(s+2)}\left(e^{-s}-e^{-3s}\right)'),
      S(r'**Split** the common piece: $\frac{6}{s(s+2)}=\frac3s-\frac3{s+2}$.', r'g(t)=3\left(1-e^{-2t}\right)'),
      S('**Invert and delay.**', r'y=e^{-2t}+g(t-1)u(t-1)-g(t-3)u(t-3)')],
     r'y=e^{-2t}+3\big(1-e^{-2(t-1)}\big)u(t-1)-3\big(1-e^{-2(t-3)}\big)u(t-3)', diff='intermediate')
D.PR('Like W8 Practice 6 · A pulse on a spring',
     r'Solve $X^{\prime\prime}+3X^\prime+2X=F(t)$, where $F=2$ for $0<t<1$ and $0$ after, with $X(0)=X^\prime(0)=0$. '
     r'(The practice sheet uses letters $m,\beta,k,F_0,T$. The steps are the same.)',
     [S(r'**Write** $F$ with steps.', r'F=2u(t)-2u(t-1)'),
      S('**Transform and solve.**', r'X(s)=\frac{2}{s(s+1)(s+2)}\left(1-e^{-s}\right)'),
      S(r'**Split:** $s=0$ gives $1$, $s=-1$ gives $-2$, $s=-2$ gives $1$.', r'g(t)=1-2e^{-t}+e^{-2t}'),
      S('**Invert and delay.**', r'X=g(t)-g(t-1)u(t-1)')],
     r'X=\left(1-2e^{-t}+e^{-2t}\right)-\left(1-2e^{-(t-1)}+e^{-2(t-1)}\right)u(t-1)', diff='intermediate', cites=D.cite('P8', 3))

# =====================================================================================================================
D.H('H · Four more rules and a circuit')
kind('**Look up, then drill** · 30 min. Find each rule on the exam sheet and apply it in the practice problems.')
D.T(['Rule', 'Time', 'Laplace'], [
    ['Derivative', r'$f^\prime(t)$', r'$sF(s)-f(0)$'],
    ['Integral', r'$\int_0^t f(x)\,dx$', r'$\dfrac{F(s)}{s}$'],
    ['Times $t$', r'$t\,f(t)$', r'$-\dfrac{dF}{ds}$'],
    ['Final value', r'$\lim_{t\to\infty}f(t)$', r'$\lim_{s\to0}sF(s)$'],
], cites=D.cite('W7', 4, 5))

D.H('H1 · Derivative of a known function', level=2)
D.EX('W7 Practice 3 · Differentiate a damped ramp', r'Find $\mathcal L\left\{\dfrac{d}{dt}\left(te^{-at}\right)\right\}$.',
     [S(r'**Transform** $f=te^{-at}$, and note $f(0)=0$.', r'F=\frac1{(s+a)^2}'),
      S(r'**Derivative rule:** $sF-f(0)$.', r'\frac{s}{(s+a)^2}'),
      S(r'**Check** by differentiating first: $e^{-at}-ate^{-at}\to\frac1{s+a}-\frac a{(s+a)^2}=\frac{s}{(s+a)^2}$ ✓')],
     r'\frac{s}{(s+a)^2}', cites=D.cite('P7', 2))
D.H('H2 · Integral from 0 to t', level=2)
D.EX('W7 Practice 4 · Integrate an exponential', r'Find $\mathcal L\left\{\displaystyle\int_{0}^{t}e^{-ax}\,dx\right\}$.',
     [S(r'**Transform** the inside: $e^{-at}\to\frac1{s+a}$.', ''),
      S(r'**Divide by $s$.**', r'\frac{1}{s(s+a)}'),
      S(r'**Check:** the integral is $\frac{1-e^{-at}}a\to\frac1a\left(\frac1s-\frac1{s+a}\right)=\frac1{s(s+a)}$ ✓')],
     r'\frac1{s(s+a)}', cites=D.cite('P7', 2))
D.H('H3 · Multiply by t', level=2)
D.EX(STAR + r'Lecture Example 9.6 · $\mathcal L\{t\cos\omega t\}$', r'Find $\mathcal L\{t\cos\omega t\}$.',
     [S(r'**Start** with $\cos\omega t\to\frac{s}{s^2+\omega^2}$.', ''),
      S(r'**Times $t$** means minus the $s$-derivative. Use the quotient rule.', r'-\frac{(s^2+\omega^2)-s(2s)}{(s^2+\omega^2)^2}'),
      S('**Simplify.**', r'\frac{s^2-\omega^2}{(s^2+\omega^2)^2}')],
     r'\frac{s^2-\omega^2}{(s^2+\omega^2)^2}', cites=D.cite('W9', 7))
D.H('H4 · Final value (skim)', level=2)
D.P(r'Where does $f$ end up? Use $\lim_{s\to0}sF(s)$, but only if $f$ settles (every pole of $sF$ has a negative real part).')
D.P(r'**Short example:** $F=\frac{2}{s(s+2)}$ gives $sF=\frac{2}{s+2}\to1$. Indeed $f=1-e^{-2t}\to1$.')

D.H('H5 · Laplace on a circuit', level=2)
D.EX(STAR + 'Lecture Example 9.7 · Parallel RLC',
     r'A source $i(t)=1.2\cos t$ A drives $R=1\ \Omega$, $L=1.6$ H and $C=0.625$ F in parallel from $t=0$, with no stored energy. Find $v(t)$.',
     [S('**KCL** at the top node: source current = resistor + inductor + capacitor.', r'i=\frac vR+\frac1L\int_0^t v\,d\tau+C\,v^\prime'),
      S(r'**Transform.** The integral gives $\frac{V}{s}$, and $v(0)=0$.', r'I(s)=V\left(\frac1R+\frac1{Ls}+Cs\right)'),
      S(r'**Solve for V.** $I=\frac{1.2s}{s^2+1}$. Multiply top and bottom by $\frac sC$.', r'V=\frac{1.92s^2}{(s^2+1)(s^2+1.6s+1)}'),
      S(r'**Split.** Try $\frac{As}{s^2+1}+\frac{Ds}{s^2+1.6s+1}$. The $s^3$ terms need $D=-A$. Then the $s^2$ terms give $1.6A=1.92$, so $A=1.2$.',
        r'V=\frac{1.2s}{s^2+1}-\frac{1.2s}{s^2+1.6s+1}'),
      S(r'**Square:** $(s+0.8)^2+0.6^2$. Top: $1.2s=1.2(s+0.8)-0.96$, and $0.96=1.6\cdot0.6$.',
        r'-1.2\cdot\frac{s+0.8}{(s+0.8)^2+0.36}+1.6\cdot\frac{0.6}{(s+0.8)^2+0.36}'),
      S('**Invert.**', r'v=1.2\cos t-1.2e^{-0.8t}\cos0.6t+1.6e^{-0.8t}\sin0.6t'),
      S(r'**Check:** $v(0)=1.2-1.2=0$ ✓ (no stored energy)')],
     r'v=1.2\cos t+e^{-0.8t}\left(1.6\sin0.6t-1.2\cos0.6t\right)', cites=D.cite('W9', 7, 8, 11))
D.CO('info', r'The prof wrote this as $1.2\cos t+2e^{-0.8t}\cos(0.6t-126.87^\circ)$. Same answer: '
     r'$2\cos(\theta-126.87^\circ)=-1.2\cos\theta+1.6\sin\theta$. Completing the square avoids the complex numbers.')

D.H('H · Practice', level=2)
D.PR('W7 Practice 6(a) · Derivative plus a shift', r'Find $\mathcal L\left\{\dfrac{d}{dt}\left(e^{-at}\sinh\beta t\right)\right\}$.',
     [S(r'**Transform** $f=e^{-at}\sinh\beta t$ with the shift rule. $f(0)=0$.', r'F=\frac{\beta}{(s+a)^2-\beta^2}'),
      S(r'**Derivative rule:** $sF-0$.', r'\frac{\beta s}{(s+a)^2-\beta^2}')],
     r'\frac{\beta s}{(s+a)^2-\beta^2}', diff='intermediate', cites=D.cite('P7', 3))
D.PR('W7 Practice 6(b) · Integral plus a shift', r'Find $\mathcal L\left\{\displaystyle\int_{0}^{t}e^{-ax}\cos\omega x\,dx\right\}$.',
     [S(r'**Transform** the inside with the shift rule.', r'\frac{s+a}{(s+a)^2+\omega^2}'),
      S(r'**Divide by $s$.**', r'\frac{s+a}{s\left[(s+a)^2+\omega^2\right]}')],
     r'\frac{s+a}{s[(s+a)^2+\omega^2]}', diff='intermediate', cites=D.cite('P7', 3))
D.PR(STAR + r'Lecture Example 9.5 · Derivative of $e^{-at}\cosh\beta t$', r'Find $\mathcal L\left\{\dfrac{d}{dt}\left[e^{-at}\cosh\beta t\right]\right\}$.',
     [S(r'**Transform** $f$ (Part B practice). Here $f(0)=1$.', r'F=\frac{s+a}{(s+a)^2-\beta^2}'),
      S(r'**Derivative rule:** $sF-1$.', r'\frac{s(s+a)}{(s+a)^2-\beta^2}-1'),
      S('**Common denominator.**', r'\frac{\beta^2-a(s+a)}{(s+a)^2-\beta^2}')],
     r'\frac{\beta^2-a(s+a)}{(s+a)^2-\beta^2}', diff='intermediate', cites=D.cite('W9', 7))
D.PR(r'Transform $t\sin2t$', r'Find $\mathcal L\{t\sin2t\}$.',
     [S(r'$\sin2t\to\frac{2}{s^2+4}$. Times $t$: minus the derivative.', r'-\frac{d}{ds}\frac{2}{s^2+4}=\frac{4s}{(s^2+4)^2}')],
     r'\frac{4s}{(s^2+4)^2}')

# =====================================================================================================================
D.H('I · Convolution')
kind('**Understand the idea, drill two question types** · 45 min.')
D.P('**Convolution** mixes two functions into a new one:')
D.EQ(r'(f*g)(t)=\int_0^t f(\tau)\,g(t-\tau)\,d\tau', cites=D.cite('W8', 6))
D.P('**The key fact:** in $s$, convolution is just multiplication.')
D.EQ(r'\mathcal L\{f*g\}=F(s)\,G(s)', cites=D.cite('W9', 12))
D.P('It shows up in two kinds of questions:')
D.L([r'**Invert a product "by convolution":** split $F(s)G(s)$, invert each, then do the integral.',
     r'**A system’s output:** given the **impulse response** $h(t)$ (output after one unit kick) and an input $x(t)$, '
     r'the output is $y=x*h$, so $Y=X(s)H(s)$. $H(s)$ is called the **transfer function**.'])
D.WHY('Why does Y = XH?',
      r'An input is a long row of tiny kicks. The kick at time $\tau$ makes a copy of $h$ that starts at $\tau$ and is scaled by $x(\tau)$. '
      r'Adding all the copies is the convolution integral. In $s$, each delay is a factor $e^{-s\tau}$, and the sum becomes $X(s)H(s)$.')

D.H('I1 · Invert a product by convolution', level=2)
D.EX('W9 Practice 1 · Invert by convolution', r'Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s^2-4}\right\}$.',
     [S('**Split** into two simple factors.', r'\frac{1}{s^2-4}=\frac{1}{s-2}\cdot\frac{1}{s+2}'),
      S('**Invert** each.', r'f=e^{2t},\quad g=e^{-2t}'),
      S(r'**Convolve:** $\tau$ goes in $f$, $t-\tau$ goes in $g$.', r'\int_0^t e^{2\tau}e^{-2(t-\tau)}\,d\tau=e^{-2t}\int_0^t e^{4\tau}\,d\tau'),
      S('**Integrate.**', r'e^{-2t}\cdot\frac{e^{4t}-1}{4}=\frac{e^{2t}-e^{-2t}}{4}'),
      S(r'**Check** with the table: $\frac1{s^2-4}=\frac12\cdot\frac2{s^2-4}\to\frac12\sinh2t$ ✓')],
     r'\tfrac12\sinh2t', cites=D.cite('P9', 1))

D.H('I2 · Output of a system', level=2)
D.P(r'**Fastest route:** multiply $X(s)H(s)$, split, invert. Write the integral only if the question asks for it.')
D.EX('W9 Practice 2 · Exponential impulse response', r'A circuit has $h(t)=20e^{-2t}$ for $t\ge0$. Find the output when the input is $20u(t)$ V.',
     [S('**Transform both.**', r'X=\frac{20}{s},\quad H=\frac{20}{s+2}'),
      S('**Multiply.**', r'Y=\frac{400}{s(s+2)}'),
      S(r'**Split:** $s=0$ gives $200$, $s=-2$ gives $-200$.', r'Y=\frac{200}s-\frac{200}{s+2}'),
      S('**Invert.**', r'y=200\left(1-e^{-2t}\right)'),
      S(r'**Same with the integral:** $\int_0^t 20\cdot20e^{-2(t-\tau)}\,d\tau=200(1-e^{-2t})$ ✓')],
     r'y=200\left(1-e^{-2t}\right)\ \text{V}', cites=D.cite('P9', 1))

D.H('I3 · Inputs made of steps: the step-response trick', level=2)
D.P(r'If the input is built from steps, don’t slide graphs past each other. Use the **step response** $p(t)$: the output when the input is $u(t)$.')
D.EQ(r'p(t)=\int_0^t h(\lambda)\,d\lambda', cites=D.cite('W9', 13))
D.P(r'Then each step $K\,u(t-a)$ in the input gives $K\,p(t-a)$ in the output.')
D.EX(STAR + 'Pre-tutorial 8(b) · Staircase through a ramp',
     r'Find $y=v*h$ for $v(t)=u(t)+u(t-2)-2u(t-5)$ and $h(t)=t\,[u(t)-u(t-2)]$.',
     [S(r'**Read the steps** in $v$: $+1$ at $0$, $+1$ at $2$, $-2$ at $5$.', ''),
      S(r'**Step response:** integrate $h$. It grows like $\frac{t^2}2$ until $t=2$, then stays at $2$.',
        'p(t)=' + cases(r'0, & t<0', r't^2/2, & 0\le t<2', r'2, & t\ge2')),
      S('**Add delayed copies**, one per step.', r'y=p(t)+p(t-2)-2p(t-5)'),
      S(r'**Evaluate** on each interval. A copy switches on at $2$ and at $5$, and each copy flattens $2$ s after it starts.',
        'y=' + cases(r'0, & t<0', r't^2/2, & 0\le t<2', r'2+(t-2)^2/2, & 2\le t<4', r'4, & 4\le t<5',
                     r'4-(t-5)^2, & 5\le t<7', r'0, & t\ge7'))],
     r'y=p(t)+p(t-2)-2p(t-5)\ \text{(six pieces above)}', cites=D.cite('T8', 1) + D.cite('W9', 13, 14))
D.GRAPH('''
title "Pre-tutorial 8: input $v$ and output $y=v*h$"
x -1 9 label="$t$" height=260
y -0.5 4.5
curve "step(x)+step(x-2)-2*step(x-5)" color=0 dash label="input $v(t)$"
curve "if(x<0,0,if(x<2,x^2/2,if(x<4,2+(x-2)^2/2,if(x<5,4,if(x<7,4-(x-5)^2,0)))))" color=1 label="output $y(t)$"
caption "The output rises while the input is on, levels off at 4, and falls back to 0 two seconds after the input switches off."
''')

D.H('I · Practice', level=2)
D.PR(r'Invert $\frac{1}{s(s+1)}$ by convolution', r'Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s(s+1)}\right\}$.',
     [S(r'**Split:** $\frac1s\to1$ and $\frac1{s+1}\to e^{-t}$.', ''),
      S('**Convolve.**', r'\int_0^t 1\cdot e^{-(t-\tau)}\,d\tau=1-e^{-t}')],
     r'1-e^{-t}')
D.PR('W9 Practice 3 · Two squared factors', r'Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s^2(s+1)^2}\right\}$.',
     [S(r'**Split:** $\frac1{s^2}\to t$ and $\frac1{(s+1)^2}\to te^{-t}$.', r'\int_0^t (t-\tau)\,\tau e^{-\tau}\,d\tau'),
      S(r'**Expand** and use $\int_0^t\tau e^{-\tau}d\tau=1-(t+1)e^{-t}$ and $\int_0^t\tau^2e^{-\tau}d\tau=2-(t^2+2t+2)e^{-t}$.',
        r't\left[1-(t+1)e^{-t}\right]-\left[2-(t^2+2t+2)e^{-t}\right]'),
      S('**Simplify.**', r't-2+te^{-t}+2e^{-t}'),
      S(r'**Check** with partial fractions: $-\frac2s+\frac1{s^2}+\frac2{s+1}+\frac1{(s+1)^2}$ gives the same ✓')],
     r't-2+(t+2)e^{-t}', diff='intermediate', cites=D.cite('P9', 2))
D.PR('W9 Practice 4 · Two rectangular pulses', r'Find $y=x*h$ for $x=5[u(t)-u(t-20)]$ and $h=4[u(t)-u(t-5)]$.',
     [S('**Multiply** in $s$.', r'Y=\frac{5(1-e^{-20s})}{s}\cdot\frac{4(1-e^{-5s})}{s}=\frac{20}{s^2}\left(1-e^{-5s}-e^{-20s}+e^{-25s}\right)'),
      S(r'**Invert:** each $\frac{e^{-as}}{s^2}$ is a ramp starting at $a$.', r'y=20\left[t\,u(t)-(t-5)u(t-5)-(t-20)u(t-20)+(t-25)u(t-25)\right]'),
      S('**Read the pieces.**', 'y=' + cases(r'20t, & 0\le t<5', r'100, & 5\le t<20', r'500-20t, & 20\le t<25', r'0, & t\ge25'))],
     r'y=20t\ (0\le t<5),\ 100\ (5\le t<20),\ 500-20t\ (20\le t<25),\ 0\ \text{after}', diff='intermediate', cites=D.cite('P9', 2))
D.PR('W9 Practice 5 · A pulse into a series RLC',
     r'A series circuit: source $v_i$, $4\ \Omega$, $400$ mH, then $100$ mF to ground. The output $v_o$ is across the capacitor. '
     r'Find $v_o$ for $v_i=10[u(t)-u(t-0.1)]$ V, starting with no stored energy.',
     [S(r'**Transfer function** by voltage division: $v_o$ is the capacitor’s share.', r'H(s)=\frac{1/(Cs)}{R+Ls+1/(Cs)}=\frac{1}{LCs^2+RCs+1}=\frac{25}{(s+5)^2}'),
      S(r'**Step response:** invert $\frac{H}{s}=\frac{25}{s(s+5)^2}$. Cover-up gives $1$ and $-5$, and matching $s^2$ gives $-1$.',
        r'\frac1s-\frac1{s+5}-\frac5{(s+5)^2}\to g(t)=1-e^{-5t}-5te^{-5t}'),
      S('**Two steps in the input**, so two copies.', r'v_o=10\left[g(t)-g(t-0.1)\,u(t-0.1)\right]')],
     r'v_o=10\left[g(t)-g(t-0.1)u(t-0.1)\right],\ g=1-e^{-5t}-5te^{-5t}', diff='intermediate', cites=D.cite('P9', 3))
D.PR('A pulse through an exponential', r'Find the output for $h(t)=e^{-t}u(t)$ and $x(t)=u(t)-u(t-2)$.',
     [S(r'**Step response:** $p=\int_0^t e^{-\lambda}d\lambda=1-e^{-t}$.', ''),
      S('**One copy per step.**', r'y=p(t)u(t)-p(t-2)u(t-2)')],
     r'y=\left(1-e^{-t}\right)u(t)-\left(1-e^{-(t-2)}\right)u(t-2)')

# =====================================================================================================================
D.H('J · Final run')
D.CO('info', '**Exam conditions.** Use your Casio 991, scratch paper, and only the professor’s **Formula sheet** for reference. '
     'Keep the solutions and the review card below closed until the timer ends.')
D.P('Set a 60-minute timer and start at Final 1.')
D.BOX('Review the question types after the timed run', '\n'.join([
    '- **Transform.** Look up the pair and apply the rule ([A](#a), [B](#b), [E](#e), [H](#h)).',
    '- **Invert.** Use partial fractions and match each term to a pair ([C](#c)).',
    '- **Solve an ODE.** Use the 5-step recipe ([D](#d)).',
    '- **Switch or kick.** Use the ODE recipe and delay each affected piece ([G](#g)).',
    r'- **Convolution.** Use $Y=XH$ or the integral ([I](#i)).',
    '- **Sifting.** Plug in the impulse times inside the integration limits ([F](#f)).',
]))
J = lambda title, prompt, steps, answer, diff='intermediate': D.PR(title, prompt, steps, answer, diff=diff,
                                                                    label=f'Final {getattr(D, "jn", 0) + 1}') or setattr(D, 'jn', getattr(D, 'jn', 0) + 1)
J('Transforms', 'Find:\n\n' + r'**(a)** $\mathcal L\{3e^{-2t}\cos4t+t^2\}$' + '\n\n' + r'**(b)** $\mathcal L\{(t-1)u(t-1)\}$' + '\n\n' + r'**(c)** $\mathcal L\{\delta(t-4)\}$',
  [S(r'**(a)** Use the sheet’s damped cosine row with $\alpha=2$, $\omega_n=4$, then the power row with $n=2$.', r'\frac{3(s+2)}{(s+2)^2+16}+\frac{2}{s^3}'),
   S(r'**(b)** Use the power row with $n=1$, then the delay row with $t_0=1$.', r'\frac{e^{-s}}{s^2}'),
   S(r'**(c)** Use $\delta(t)\leftrightarrow 1$ and the delay row with $t_0=4$.', r'e^{-4s}')],
  r'\text{(a) }\frac{3(s+2)}{(s+2)^2+16}+\frac2{s^3}\quad\text{(b) }\frac{e^{-s}}{s^2}\quad\text{(c) }e^{-4s}', diff='introductory')
J('Inverses', 'Invert:\n\n' + r'**(a)** $\dfrac{s+9}{(s+1)(s+3)}$' + '\n\n' + r'**(b)** $\dfrac{3s+1}{s^2+2s+5}$' + '\n\n' + r'**(c)** $\dfrac{e^{-2s}}{s(s+1)}$',
  [S(r'**(a)** Cover-up: $s=-1$ gives $\frac82=4$, $s=-3$ gives $\frac6{-2}=-3$.', r'4e^{-t}-3e^{-3t}'),
   S(r'**(b)** The bottom is $(s+1)^2+4$. The top is $3(s+1)-2$, and sin needs a $2$ on top, so its coefficient is $-1$.', r'3e^{-t}\cos2t-e^{-t}\sin2t'),
   S(r'**(c)** $\frac1{s(s+1)}=\frac1s-\frac1{s+1}\to1-e^{-t}$, then delay by $2$.', r'\left(1-e^{-(t-2)}\right)u(t-2)')],
  r'\text{(a) }4e^{-t}-3e^{-3t}\quad\text{(b) }3e^{-t}\cos2t-e^{-t}\sin2t\quad\text{(c) }\big(1-e^{-(t-2)}\big)u(t-2)')
J('A repeated root', r'Solve $y^{\prime\prime}+6y^\prime+9y=0$ with $y(0)=2$, $y^\prime(0)=-1$.',
  [S('**Transform.**', r'(s^2Y-2s+1)+6(sY-2)+9Y=0'),
   S('**Solve for Y.**', r'Y=\frac{2s+11}{(s+3)^2}'),
   S(r'**Rewrite the top:** $2s+11=2(s+3)+5$.', r'\frac{2}{s+3}+\frac{5}{(s+3)^2}'),
   S(r'**Invert and check.** $y(0)=2$ ✓, $y^\prime(0)=-6+5=-1$ ✓', r'y=2e^{-3t}+5te^{-3t}')],
  r'y=2e^{-3t}+5te^{-3t}')
J('A constant input', r'Solve $y^{\prime\prime}+y=2$ with $y(0)=0$, $y^\prime(0)=1$.',
  [S('**Transform.**', r's^2Y-1+Y=\frac2s'),
   S('**Solve for Y.**', r'Y=\frac{2}{s(s^2+1)}+\frac1{s^2+1}'),
   S(r'**Split:** $\frac{2}{s(s^2+1)}=\frac2s-\frac{2s}{s^2+1}$.', r'Y=\frac2s-\frac{2s}{s^2+1}+\frac1{s^2+1}'),
   S(r'**Invert.** Check: $y(0)=0$ ✓, $y^\prime(0)=1$ ✓', r'y=2-2\cos t+\sin t')],
  r'y=2-2\cos t+\sin t')
J('A delayed switch', r'Solve $y^{\prime\prime}+3y^\prime+2y=2u(t-1)$ with $y(0)=y^\prime(0)=0$.',
  [S('**Transform.**', r'(s^2+3s+2)Y=\frac{2e^{-s}}{s}'),
   S(r'**Split** $P=\frac{2}{s(s+1)(s+2)}$: $s=0$ gives $1$, $s=-1$ gives $-2$, $s=-2$ gives $1$.', r'p(t)=1-2e^{-t}+e^{-2t}'),
   S('**Delay by 1.**', r'y=\left(1-2e^{-(t-1)}+e^{-2(t-1)}\right)u(t-1)')],
  r'y=\left(1-2e^{-(t-1)}+e^{-2(t-1)}\right)u(t-1)')
J('A kick with a starting value', r'Solve $y^{\prime\prime}+9y=3\delta(t-1)$ with $y(0)=1$, $y^\prime(0)=0$.',
  [S('**Transform.**', r's^2Y-s+9Y=3e^{-s}'),
   S('**Solve for Y.**', r'Y=\frac{s}{s^2+9}+\frac{3e^{-s}}{s^2+9}'),
   S(r'**Invert.** $\frac{3}{s^2+9}\to\sin3t$, delayed by $1$.', r'y=\cos3t+\sin\big(3(t-1)\big)u(t-1)'),
   S(r'**Check:** $y^\prime$ jumps by $3$ at $t=1$, the kick’s size ✓')],
  r'y=\cos3t+\sin\big(3(t-1)\big)u(t-1)')
J('First order with a kick', r'Solve $y^\prime+y=\delta(t-2)$ with $y(0)=0$.',
  [S('**Transform and solve.**', r'Y=\frac{e^{-2s}}{s+1}'),
   S('**Invert and delay.**', r'y=e^{-(t-2)}u(t-2)')],
  r'y=e^{-(t-2)}u(t-2)', diff='introductory')
J('System output', r'A system has $h(t)=2e^{-3t}u(t)$. Find the output for the input $u(t)$:' + '\n\n' + r'**(a)** with Laplace' + '\n\n' + r'**(b)** with the convolution integral',
  [S(r'**(a)** $Y=\frac1s\cdot\frac2{s+3}$. Cover-up: $\frac23$ and $-\frac23$.', r'y=\tfrac23\left(1-e^{-3t}\right)'),
   S(r'**(b)** $\int_0^t 2e^{-3(t-\tau)}\,d\tau=\frac23\left(1-e^{-3t}\right)$ ✓', '')],
  r'y=\tfrac23\left(1-e^{-3t}\right)')
J('Invert by convolution', r'Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s(s^2+1)}\right\}$.',
  [S(r'**Split:** $\frac1s\to1$ and $\frac1{s^2+1}\to\sin t$.', ''),
   S('**Convolve.**', r'\int_0^t\sin(t-\tau)\,d\tau=\big[\cos(t-\tau)\big]_0^t=1-\cos t')],
  r'1-\cos t')
J('Sifting', r'Evaluate $\displaystyle\int_0^3 e^{t}\,[\delta(t-1)+2\delta(t-4)]\,dt$.',
  [S(r'Only $t=1$ is inside $[0,3]$.', r'e^1=e')],
  r'e', diff='introductory')
J('Ramp that levels off', r'$f(t)=t$ for $0<t<2$ and $f(t)=2$ after. Write $f$ with steps and find $F(s)$.',
  [S(r'**Corners:** slope $+1$ at $0$, slope change $-1$ at $2$. No jumps.', r'f=t\,u(t)-(t-2)u(t-2)'),
   S('**Transform.**', r'F(s)=\frac{1-e^{-2s}}{s^2}')],
  r'F(s)=\frac{1-e^{-2s}}{s^2}')

# =====================================================================================================================
D.H('K · Quick review after practice')
D.P('Use these tables to review the simplified pairs and rules after the timed run. Use the professor’s sheet during the run.')
D.T(['Time', 'Laplace', 'Time', 'Laplace'], [
    [r'$1$', r'$\dfrac1s$', r'$\cos\omega t$', r'$\dfrac{s}{s^2+\omega^2}$'],
    [r'$t^n$', r'$\dfrac{n!}{s^{n+1}}$', r'$\sin\omega t$', r'$\dfrac{\omega}{s^2+\omega^2}$'],
    [r'$e^{-at}$', r'$\dfrac1{s+a}$', r'$\cosh\beta t$', r'$\dfrac{s}{s^2-\beta^2}$'],
    [r'$\delta(t-a)$', r'$e^{-as}$', r'$\sinh\beta t$', r'$\dfrac{\beta}{s^2-\beta^2}$'],
])
D.T(['Rule', 'Time', 'Laplace'], [
    ['Shift in $s$', r'$e^{-at}f(t)$', r'$F(s+a)$'],
    ['Delay', r'$f(t-a)\,u(t-a)$', r'$e^{-as}F(s)$'],
    ['First derivative', r'$y^\prime$', r'$sY-y(0)$'],
    ['Second derivative', r'$y^{\prime\prime}$', r'$s^2Y-s\,y(0)-y^\prime(0)$'],
    ['Integral', r'$\int_0^t f$', r'$F/s$'],
    ['Times $t$', r'$t\,f(t)$', r'$-F^\prime(s)$'],
    ['Convolution', r'$f*g$', r'$F(s)\,G(s)$'],
    ['Sifting', r'$\int f(t)\,\delta(t-a)\,dt$', r'$f(a)$'],
])

D.H('★ Checklist: every prof problem in this note', level=2)
D.L(['Pre-tutorial 6 and 7, $y^{\\prime\\prime}+y=3\\cos2t+3$ ([D](#d))',
     'Pre-tutorial 8(b), staircase convolution ([I3](#i3))',
     'Lecture Examples 8.1 (cubed factor), 8.2 (switched input), 8.3 (kick) ([D](#d), [G](#g))',
     'Lecture Examples 9.1 to 9.3, piecewise transforms ([E](#e))',
     'Lecture Examples 9.4 to 9.6, shift and times-$t$ rules ([B](#b), [H](#h))',
     'Lecture Example 9.7, parallel RLC with Laplace ([H5](#h5))',
     'Lecture Example 9.8, three real poles ([C1](#c1))',
     'Lecture Example 7.1, a kick with $2t$ inside ([F](#f))'])
D.CO('info', 'Not in this note: signal energy and power (Pre-tutorial 8(a)). It isn’t Laplace; it’s in the Final Study Guide, section E4.')

for b in D.B:  # answers are Markdown: show a bare LaTeX answer as one display-style formula
    if b.get('answer') and '$' not in b['answer']:
        b['answer'] = '$\\displaystyle ' + b['answer'] + '$'
D.save()
