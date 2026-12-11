# 05 · K-maps and Minimum-Cost Logic — Final (Section 4)

A K-map helps you answer one question: **which input bits can I ignore?** Start with two rows that give the same output. By the end you’ll use that same idea to solve Fall 2025 Q1.

## 1. See one bit disappear

Suppose the output is 1 for these two input rows.

| Cell | $x_1$ | $x_2$ | $x_3$ | Output |
|---|---:|---:|---:|---:|
| $m_1$ | 0 | 0 | 1 | 1 |
| $m_5$ | 1 | 0 | 1 | 1 |

$x_1$ flips and the output stays 1. So for this pair you only need to check **$x_2=0$ and $x_3=1$**.

The bar in $\bar x_2$ checks for a 0. The plain $x_3$ checks for a 1. Put them next to each other to say that both must hold.

$$
\underbrace{\bar x_2 x_3}_{\text{1 at both rows}}
$$

**Your turn.** Compare $m_2=010$ and $m_3=011$. If both outputs are 1, which bit can you ignore? Write the term for the pair.

<details><summary>Check your answer</summary>

$x_3$ changes. $x_1$ stays 0 and $x_2$ stays 1, so the term is $\bar x_1x_2$.

</details>

## 2. Put those rows on an exam map

**PS3 Q1.** Here’s the full function the two pairs came from.

$$
f(x_1,x_2,x_3)=\sum m(1,2,3,5)
$$

Read that as “put 1 in cells 1, 2, 3 and 5.” Fill the other cells with 0. To place $m_5$, write $5$ as $101_2$. The first two bits $10$ give the **column**, and the last bit $1$ gives the **row**.

| Cell numbers | $x_1x_2=00$ | $01$ | $11$ | $10$ |
|---|---:|---:|---:|---:|
| $x_3=0$ | 0 | 2 | 6 | 4 |
| $x_3=1$ | 1 | 3 | 7 | 5 |

This is the formula-sheet layout. The columns go $00,01,11,10$ so only one bit changes between neighbours. The last and first columns, $10$ and $00$, also differ by one bit. That’s why you can circle cells across the left and right edges.

**Look for the two pairs you already solved.** Where do cells 1 and 5 touch?

```digital
{"kind":"kmap","title":"The first two pairs","variables":["x1","x2","x3"],"msb":"columns","ones":[1,2,3,5],"groups":[{"cells":[1,5],"label":"1 and 5 · across the edges"},{"cells":[2,3],"label":"2 and 3 · same column"}]}
```

One term lights up cells 1 and 5. The other lights up cells 2 and 3. Since either term can make the output 1, join them with OR ($+$).

$$
f=\bar x_2x_3+\bar x_1x_2
$$

This is called **SOP** (sum of products). Each group of 1s gives an AND term, and you OR the terms together.

## 3. Grow groups, then see which ones you need

**Why try for four?** If cells $0,1,4,5$ are all 1, you can circle the whole rectangle across the left and right edges. $x_1$ and $x_3$ both change within the rectangle. Only $x_2=0$ stays fixed, so four 1s give you the one term $\bar x_2$.

```digital
{"kind":"kmap","title":"Four cells, one fixed bit","variables":["x1","x2","x3"],"msb":"columns","ones":[0,1,4,5],"groups":[{"cells":[0,1,4,5],"label":"x2 stays 0"}]}
```

Groups must be rectangles with $1,2,4,8$ or $16$ cells. Edges can wrap and groups can overlap. A diagonal pair changes two bits at once. A group of three leaves out one of the four combinations, so you can’t drop both changing bits.

**Prime means you can’t grow that group.** In the four-cell example, the pair $\{0,4\}$ fits inside the rectangle, so the pair is not prime. The full rectangle is a **prime implicant**. A pair somewhere else on a map can still be prime if it can’t grow.

**Essential means one cell has nowhere else to go.** Back on PS3 Q1, the full list of prime groups is $\{1,5\},\{1,3\},\{2,3\}$. Cell 5 is in only the first pair, and cell 2 is in only the last pair. That makes those two pairs **essential prime implicants**. Together they cover all four 1s. The middle pair repeats coverage you already have.

**Your turn.** In PS3 Q1, is $\{1,3\}$ a prime group? Is it essential?

<details><summary>Check your answer</summary>

It’s prime because it can’t grow. It’s not essential because cell 1 is also in $\{1,5\}$ and cell 3 is also in $\{2,3\}$.

</details>

## 4. Circle zeros instead

Take the same PS3 Q1 map and look at zeros 0 and 4. They share $x_2=0$ and $x_3=0$. This time you want a term that **equals 0 at both cells**. The OR term $(x_2+x_3)$ does that, because it reads $0+0$ at each one.

**Try reading the second zero pair, $\{6,7\}$.** Both cells have $x_1=x_2=1$. Put a bar on each so the OR reads $0+0$ in those cells.

```digital
{"kind":"kmap","title":"Same function, now grouping zeros","variables":["x1","x2","x3"],"msb":"columns","ones":[1,2,3,5],"groups":[{"cells":[0,4],"label":"0 and 4"},{"cells":[6,7],"label":"6 and 7"}],"target":0}
```

You want either zero group to force the answer to 0. Multiply the two factors. One zero factor makes the whole product zero.

$$
f=(x_2+x_3)(\bar x_1+\bar x_2)
$$

This is **POS** (product of sums). To fill a map from $\prod M(\ldots)$, put **0** in the listed cells. The same test for essential groups works here. Look for a required **zero** that only one prime group covers.

| Inside the group | Circle 1s for SOP | Circle 0s for POS |
|---|---|---|
| Bit stays 0 | Bar it | Leave it plain |
| Bit stays 1 | Leave it plain | Bar it |
| Bit changes | Leave it out | Leave it out |

**Your turn.** On this same map, the third prime zero pair is $\{4,6\}$. Write its POS factor. Do you need the pair if you kept the two shown?

<details><summary>Check your answer</summary>

$x_1=1$ and $x_3=0$ are fixed, so the factor is $(\bar x_1+x_3)$. Both zeros are already covered by the two groups in the picture.

</details>

## 5. Use an X when it helps

Suppose $f=\prod M(0,4)+D(1,5)$. Cells 0 and 4 must be 0. Cells 1 and 5 can have either value. Mark them **X**. The other cells are 1.

On their own, zeros 0 and 4 give $(x_2+x_3)$. Include the two Xs and the group stretches across both rows. Now $x_3$ changes, so the factor is just $x_2$.

```digital
{"kind":"kmap","title":"Two zeros grow into four cells","variables":["x1","x2","x3"],"msb":"columns","ones":[2,3,6,7],"groups":[{"cells":[0,1,4,5],"label":"0 and 4 use X at 1 and 5"}],"dont_cares":[1,5],"target":0}
```

For SOP, you can use Xs with 1s. For POS, you can use Xs with 0s. Every group needs at least one required cell, and Xs can be left uncovered.

**Your turn.** For $f=\sum m(0)+D(4)$ in three variables, what term do you get by using the X? Start by comparing $000$ with $100$.

<details><summary>Check your answer</summary>

Circle 0 and 4. $x_1$ changes, while $x_2=x_3=0$. So $f=\bar x_2\bar x_3$.

</details>

## 6. Make the map one bit bigger

A fourth input gives each row a **two-bit** label, $x_3x_4$. Copy the same $00,01,11,10$ order down the side. For example, $m_{13}=1101_2$ goes in column $11$, row $01$.

| Cell numbers | $x_1x_2=00$ | $01$ | $11$ | $10$ |
|---|---:|---:|---:|---:|
| $x_3x_4=00$ | 0 | 4 | 12 | 8 |
| $01$ | 1 | 5 | 13 | 9 |
| $11$ | 3 | 7 | 15 | 11 |
| $10$ | 2 | 6 | 14 | 10 |

**Your turn.** If just the four corner cells are 1, can they make one group? Which bits stay fixed?

<details><summary>Check your answer</summary>

Yes. The top wraps to the bottom and the left wraps to the right. Across columns $00,10$, $x_2=0$ stays fixed. Across rows $00,10$, $x_4=0$ stays fixed. The four corners give $\bar x_2\bar x_4$.

</details>

## 7. Count cost when you choose a cover

**Worked example.** Find the cheapest way to circle all six 1s in $f=\sum m(0,1,3,4,6,7)$.

### 1. Fill the map and trace the pairs

| $x_3$ ↓ / $x_1x_2$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | **1** ($m_0$) | 0 ($m_2$) | **1** ($m_6$) | **1** ($m_4$) |
| 1 | **1** ($m_1$) | **1** ($m_3$) | **1** ($m_7$) | 0 ($m_5$) |

Start with cell 0. Look **down** and you see another 1 at cell 1. Look **left across the edge** and you see another 1 at cell 4. That gives pairs **0–1** and **0–4**. Scan the rest of the grid the same way.

| Where to look | Pairs of neighbouring 1s |
|---|---|
| Across the top row | **6–4**, **4–0** (wraps) |
| Across the bottom row | **1–3**, **3–7** |
| Down the columns | **0–1** in column $00$, **6–7** in column $11$ |

Every four-cell rectangle hits a 0 at cell 2 or cell 5. Each of the six pairs is as big as it can get. That’s what **prime pair** means here. Every 1 has two possible partners, so no single pair is forced.

### 2. Pick three pairs that cover every 1

Each pair covers two cells. For six 1s, you need at least three pairs. Try the two ways to pair cell 0. Each diagram circles all six 1s exactly once. Either choice is a **cover**.

```digital
{"kind":"kmap","title":"Cover A · pair 0 with 1","variables":["x1","x2","x3"],"msb":"columns","ones":[0,1,3,4,6,7],"groups":[{"cells":[0,1],"label":"0–1"},{"cells":[3,7],"label":"3–7"},{"cells":[4,6],"label":"4–6"}]}
```

```digital
{"kind":"kmap","title":"Cover B · pair 0 with 4","variables":["x1","x2","x3"],"msb":"columns","ones":[0,1,3,4,6,7],"groups":[{"cells":[0,4],"label":"0–4 (wraps)"},{"cells":[1,3],"label":"1–3"},{"cells":[6,7],"label":"6–7"}]}
```

### 3. Turn the circles into gates and count

In Cover A, pair **0–1** is $000$ and $001$. The last bit changes. The first two stay 0, so this pair gives $\bar x_1\bar x_2$. Read the other two circles in the same way.

| Circle in Cover A | Bits that stay fixed | Send this AND term into the final OR |
|---|---|---|
| 0–1 | $x_1=0,\ x_2=0$ | $\bar x_1\bar x_2$ |
| 3–7 | $x_2=1,\ x_3=1$ | $x_2x_3$ |
| 4–6 | $x_1=1,\ x_3=0$ | $x_1\bar x_3$ |

$$
f=\bar x_1\bar x_2+x_2x_3+x_1\bar x_3
$$

| What you build | Gates | Gate inputs |
|---|---:|---:|
| Three 2-input ANDs | 3 | 6 |
| One 3-input OR | 1 | 3 |
| Total | **4** | **9** |

**Cost = gates + gate inputs = $4+9=13$.** Cover B also uses three 2-input ANDs and one 3-input OR, so both are minimum. This count assumes the input complements are already available.

## 8. Put it together · POS with don’t-cares (Fall 2025 Q1)

**Your exam problem (5 marks, also PS3 Q2).** Draw the formula-sheet map. Find the minimum-cost POS and list all prime and essential prime groups.

$$
f(x_1,x_2,x_3,x_4)=\sum m(0,2,8,9,10,15)+D(1,3,6,7)
$$

Try it on paper first. Which cells must be 0? Pick one zero and grow its group before you look at the whole map.

<details><summary>Walkthrough · from the filled grid to the final POS</summary>

**Fill the map.** Put down the six 1s and four Xs. The cells left over are zeros $4,5,11,12,13,14$.

```digital
{"kind":"kmap","title":"Fall 2025 Q1 · filled map","variables":["x1","x2","x3","x4"],"msb":"columns","ones":[0,2,8,9,10,15],"groups":[],"dont_cares":[1,3,6,7],"target":0}
```

**Grow one group.** Start at zero 13. Cell 5 to its left is 0. Both cells directly above them are also 0 (4 and 12). That makes $\{4,5,12,13\}$. Every further expansion would include a 1, so this group is prime.

**Find the other groups.** From zero 14, use X at 6 and grow into $\{4,6,12,14\}$ across the top and bottom edges. Zero 11 can pair with X at 3 across the left and right edges. From zero 5, you can also grow down the full column $\{4,5,6,7\}$ or left into $\{1,3,5,7\}$.

| Prime group | Zero covered only by this group | Keep in the minimum POS? |
|---|---:|---|
| $\{4,5,12,13\}$ | 13 | Yes |
| $\{4,6,12,14\}$ | 14 | Yes |
| $\{3,11\}$ | 11 | Yes |
| $\{4,5,6,7\}$ | — | Already covered |
| $\{1,3,5,7\}$ | — | Already covered |

The first three are essential and cover all six zeros. The posted exam key draws those three groups. The full prime list also includes the last two, which use Xs and share their required zeros with the selected groups.

```digital
{"kind":"kmap","title":"Fall 2025 Q1 · essential groups","variables":["x1","x2","x3","x4"],"msb":"columns","ones":[0,2,8,9,10,15],"groups":[{"cells":[4,5,12,13],"label":"13 forces this group"},{"cells":[4,6,12,14],"label":"14 forces this group"},{"cells":[3,11],"label":"11 forces this group"}],"dont_cares":[1,3,6,7],"target":0}
```

**Read the factors.** In the first group, $x_2=1$ and $x_3=0$ stay fixed. Write $(\bar x_2+x_3)$ so that both inputs to the OR are 0. In the second group $x_2=1$ and $x_4=0$, giving $(\bar x_2+x_4)$. In the pair, $x_2=0$, $x_3=1$ and $x_4=1$, giving $(x_2+\bar x_3+\bar x_4)$.

$$
f=(\bar x_2+x_3)(\bar x_2+x_4)(x_2+\bar x_3+\bar x_4)
$$

Three OR gates and one AND gate give four gates. They take $2+2+3+3=10$ inputs, so the cost is $14$ with complemented inputs available.

</details>

## More practice · Compare SOP and POS

**Don’t-cares in SOP (PS3 Q2).** Reuse the map from Fall 2025 Q1, this time circling 1s. Find the minimum SOP and identify a wraparound group.

<details><summary>Solution · SOP with don’t-cares</summary>

Choose $\{0,2,8,10\}$ (the four corners), $\{0,1,8,9\}$, and $\{7,15\}$. Cells 9, 10 and 15 each force one of those groups. The result is $f=\bar x_2\bar x_4+\bar x_2\bar x_3+x_2x_3x_4$, also at cost 14.

</details>

**Which form is cheaper? (PS3 Q4).** Let $f=1$ when exactly two or three of its four input bits are 1. Find the minimum SOP and POS and compare costs.

<details><summary>Solution · Compare the two forms</summary>

The 1s are $3,5,6,7,9,10,11,12,13,14$. Every prime SOP pair covers one row with two 1s and one row with three 1s. There are six rows with two 1s, so you need at least six pairs. One cover is $\{3,7\},\{5,7\},\{6,7\},\{9,11\},\{10,14\},\{12,13\}$, for a cost of $7+24=31$.

For POS, pair 0 with each of $1,2,4,8$. Cell 15 stands alone. Each pair has a unique 0, so all five groups are essential.

$$
\begin{aligned}
f={}&(x_1+x_2+x_3)(x_1+x_2+x_4)(x_1+x_3+x_4)\\
 &{}\cdot(x_2+x_3+x_4)(\bar x_1+\bar x_2+\bar x_3+\bar x_4)
\end{aligned}
$$

The POS costs $6+21=27$ and saves 4.

</details>

## More practice · Share gates and meet gate limits

If $f=x_1x_2+x_3$ and $g=x_1x_2+x_4$, build $x_1x_2$ once and send it to both ORs. Two separate circuits cost $6+6=12$. Sharing gives three 2-input gates at cost 9. On two K-maps, a group can be worth keeping if both outputs can use it, even when one map could grow it.

**Shared outputs (PS3 Q5).** Minimize the combined SOP implementation for $f=\sum m(0,2,4,6,7,9)+D(10,11)$ and $g=\sum m(2,4,9,10,15)+D(0,13,14)$. Compare with implementing each output separately.

<details><summary>Solution · Shared outputs</summary>

Separately, $f$ can use groups $\{0,2,4,6\},\{6,7\},\{9,11\}$ for cost 15. For $g$, use $\{0,4\},\{2,10\},\{9,13\},\{13,15\}$ for cost 21. Total 36.

Together, use shared groups $\{0,4\},\{2,10\},\{9\}$. In $f$, add $\{6,7\}$. In $g$, add $\{14,15\}$. The shared singleton at 9 lets you build the term for that cell just once, because each output needs it and their legal expansions differ. You build five AND gates and two OR gates, with $3+3+4+3+3+4+4=24$ inputs. Total $7+24=31$, saving 5.

</details>

**Two-input gates (PS3 Q7).** Find a two-input-gate realization of $f=\sum m(0,3,4,7,9,10,13,14)$ using XOR or XNOR if useful. Fan-in means inputs per gate.

<details><summary>Solution · Two-input gates</summary>

Each 1 pairs with the row obtained by flipping $x_2$, so $x_2$ drops out. For $x_1=0$, $f=1$ when $x_3=x_4$ (XNOR). For $x_1=1$, that result flips. Use one XNOR and one XOR: $f=x_1\oplus(x_3\odot x_4)$.

</details>

**Two-input NAND only (PS3 Q10).** Use only 2-input NAND gates for $f=\sum m(0,1,2,3,4,6,8,9,12)$. Hint: group the zeros first.

<details><summary>Solution · Two-input NAND</summary>

The zeros group into $\bar f=x_2x_4+x_1x_3$. Use one NAND for each product and a third NAND to combine their outputs into $\bar f$. Tie both inputs of a fourth NAND to $\bar f$ to get $f$. Four gates and eight gate inputs cost 12.

</details>
