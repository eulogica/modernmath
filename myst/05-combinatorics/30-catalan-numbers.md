(sec-catalan-numbers)=
# Catalan numbers

The Catalan numbers $1,1,2,5,14,42,132,\dots$ count many kinds of finite objects that are built from two smaller objects of the same kind.
Examples are binary trees, words of balanced brackets, and divisions of a polygon into triangles by diagonals.

This page contains the following statements.

* {prf:ref}`def-catalan-number`: the Catalan numbers.
* {prf:ref}`thm-catalan-binomial`: a formula with binomial coefficients.
* {prf:ref}`thm-catalan-generating-function`: the generating function.
* {prf:ref}`def-binary-tree`: binary trees.
* {prf:ref}`thm-catalan-binary-trees`: the number of binary trees with $n$ nodes.
* {prf:ref}`def-dyck-word`: Dyck words.
* {prf:ref}`prop-dyck-word-operations`: joining and nesting Dyck words.
* {prf:ref}`thm-dyck-word-decomposition`: the decomposition of a Dyck word at its first return.
* {prf:ref}`thm-dyck-words-binary-trees`: a bijection between Dyck words and binary trees.
* {prf:ref}`cor-catalan-dyck-words`: the number of Dyck words.
* {prf:ref}`thm-catalan-triangulations`: the number of triangulations of a polygon.

:::{prf:definition} Catalan numbers
:label: def-catalan-number

The *Catalan numbers* $C_n$ for integers $n\geq0$ are defined by $C_0=1$ and by the recurrence

$$
C_{n+1}=\sum_{i=0}^nC_i\,C_{n-i}.
$$
:::

:::{prf:theorem} Formula for the Catalan numbers
:label: thm-catalan-binomial

For every integer $n\geq0$ we have

$$
(n+1)\,C_n=\binom{2n}n,\qquad\text{that is,}\qquad C_n=\frac1{n+1}\binom{2n}n=\frac{(2n)!}{n!\,(n+1)!}.
$$
:::

:::{prf:proof}
Let $b_n=\binom{2n}n$. Then $(n+1)\,b_{n+1}=2(2n+1)\,b_n$. We show by induction that $C_n=b_n/(n+1)$. This is true for $n=0$. Suppose that
it is true for all integers from $0$ to $n$. For $0\leq i\leq n+1$ let

$$
g_i=\frac{b_i\,b_{n+1-i}\,(2i-n-1)}{2(n+1)(n+2)}.
$$

We claim that for $0\leq i\leq n$

$$
g_{i+1}-g_i=\frac{b_i}{i+1}\cdot\frac{b_{n-i}}{n-i+1}.
$$

Let $p=i+1$ and $q=n-i+1$, so that $p+q=n+2$. We insert $b_{i+1}=\frac{2(2p-1)}pb_i$ and $b_{n+1-i}=\frac{2(2q-1)}qb_{n-i}$ and obtain

$$
g_{i+1}-g_i=\frac{b_i\,b_{n-i}}{(n+1)(n+2)}\cdot\frac{(2p-1)(p-q+1)\,q-(2q-1)(p-q-1)\,p}{pq}.
$$

The numerator of the last fraction is $p^2+2pq+q^2-p-q=(p+q)(p+q-1)=(n+2)(n+1)$. This proves the claim.

By the hypothesis of the induction, $C_{n+1}=\sum_{i=0}^nC_iC_{n-i}$ is the sum of the numbers $g_{i+1}-g_i$ for $0\leq i\leq n$. So

$$
C_{n+1}=g_{n+1}-g_0=\frac{b_{n+1}(n+1)}{2(n+1)(n+2)}+\frac{b_{n+1}(n+1)}{2(n+1)(n+2)}=\frac{b_{n+1}}{n+2}.
$$
:::

For $n\geq1$ we have $\binom{2n}{n-1}=\frac n{n+1}\binom{2n}n$. So the theorem also says that $C_n=\binom{2n}n-\binom{2n}{n-1}$.

:::{prf:theorem} Generating function
:label: thm-catalan-generating-function

1. The formal power series $C(x)=\sum_{n=0}^\infty C_nx^n$ satisfies $C(x)=1+x\,C(x)^2$.
1. For real numbers $x$ with $0<|x|<\frac14$ the series converges, and

   $$
   \sum_{n=0}^\infty C_n\,x^n=\frac{1-\sqrt{1-4x}}{2x}.
   $$
:::

:::{prf:proof}
(1) The constant terms of both sides are $1$. The coefficient of $x^{n+1}$ is $C_{n+1}$ on the left-hand side and $\sum_{i=0}^nC_iC_{n-i}$
on the right-hand side.

(2) By {prf:ref}`thm-catalan-binomial` we have $C_n\leq\binom{2n}n\leq2^{2n}=4^n$. So the series converges absolutely for
$|x|<\frac14$, and its sum $C(x)$ is a continuous function there. By (1),

$$
(1-2x\,C(x))^2=1-4x\bigl(C(x)-x\,C(x)^2\bigr)=1-4x.
$$

So the continuous function $1-2x\,C(x)$ has no zero for $|x|<\frac14$. It is $1$ for $x=0$, and hence it is positive and equal to
$\sqrt{1-4x}$.
:::

:::{prf:definition} Binary tree
:label: def-binary-tree

A *binary tree* is either the empty tree, or it consists of a node, which is called its *root*, and of an ordered pair $(l,r)$
of binary trees, which are called the *left subtree* and the *right subtree*. The empty tree has no nodes, and the number of
nodes of a nonempty tree is $1$ plus the numbers of nodes of $l$ and of $r$.
:::

A nonempty binary tree is determined by its left and its right subtree. For example, there are two binary trees with two nodes, since the
second node can be on the left or on the right of the root.

:::{prf:theorem} Number of binary trees
:label: thm-catalan-binary-trees

For every integer $n\geq0$ there are exactly $C_n$ binary trees with $n$ nodes.
:::

:::{prf:proof}
Let $T_n$ be the number of binary trees with $n$ nodes. Then $T_0=1$. A binary tree with $n+1$ nodes is given by a pair $(l,r)$ of binary
trees with $i$ and $n-i$ nodes for an integer $i$ with $0\leq i\leq n$. So $T_{n+1}=\sum_{i=0}^nT_iT_{n-i}$, and hence $T_n=C_n$ for all
$n$.
:::

:::{prf:definition} Dyck word
:label: def-dyck-word

A *Dyck word* is a finite word $w$ in the two letters $U$ and $D$ with the following properties:

1. The letters $U$ and $D$ occur equally often in $w$.
1. In every initial segment of $w$ the letter $U$ occurs at least as often as the letter $D$.

The number of occurrences of $U$ in $w$ is called the *semilength* of $w$. It is half of the length of $w$.
:::

If we read $U$ as an opening bracket and $D$ as a closing bracket, then the Dyck words are the words of balanced brackets. If we read $U$
as a step up and $D$ as a step down, then a Dyck word of semilength $n$ is a path from $(0,0)$ to $(2n,0)$ with steps $(1,1)$ and $(1,-1)$
that never goes below the horizontal axis.

:::{prf:proposition} Joining and nesting
:label: prop-dyck-word-operations

1. The empty word is a Dyck word. If $v$ and $w$ are Dyck words, then the joined word $vw$ is a Dyck word, and its semilength is the
   sum of the semilengths of $v$ and $w$.
1. If $w$ is a Dyck word, then $UwD$ is a Dyck word, and its semilength is $1$ plus the semilength of $w$.
1. Every nonempty Dyck word begins with $U$ and ends with $D$.
:::

:::{prf:proof}
(1) An initial segment of $vw$ is an initial segment of $v$, or it consists of $v$ and an initial segment of $w$. In both cases $U$ occurs
at least as often as $D$. The other assertions are clear.

(2) A nonempty initial segment of $UwD$ different from the whole word consists of $U$ and an initial segment of $w$. So $U$ occurs more
often than $D$ in it.

(3) The first letter is an initial segment, so it is $U$. If the last letter were $U$, then $U$ would occur less often than $D$ in the
initial segment without the last letter.
:::

:::{prf:theorem} Decomposition at the first return
:label: thm-dyck-word-decomposition

Every nonempty Dyck word $w$ can be written in exactly one way as $w=UxDy$ with Dyck words $x$ and $y$.
:::

:::{prf:proof}
For an initial segment $u$ of $w$ let $h(u)$ be the number of letters $U$ in $u$ minus the number of letters $D$ in $u$. Then $h(u)\geq0$,
and $h(w)=0$. Let $v$ be the shortest nonempty initial segment of $w$ with $h(v)=0$. By {prf:ref}`prop-dyck-word-operations` (3)
the word $w$ begins with $U$. So $h$ is $1$ at the first letter, and it is positive for all nonempty initial segments of $w$ that are
shorter than $v$. Hence the last letter of $v$ is $D$, and $v=UxD$ for a word $x$. If $x'$ is an initial segment of $x$, then
$h(Ux')\geq1$. So $U$ occurs in $x'$ at least as often as $D$, and it occurs equally often in $x$, since $h(v)=0$. Hence $x$ is a Dyck
word. Let $w=vy$. For every initial segment $y'$ of $y$ the number of letters $U$ in $y'$ minus the number of letters $D$ is
$h(vy')\geq0$, and it is $0$ for $y'=y$. So $y$ is a Dyck word.

Now let $w=UxDy$ with Dyck words $x$ and $y$. Then $h(Ux')\geq1$ for every initial segment $x'$ of $x$, and $h(UxD)=0$. So $UxD$ is the
shortest nonempty initial segment $v$ with $h(v)=0$, and $x$ and $y$ are determined by $w$.
:::

In the picture of the path, the last letter of $UxD$ is the step with which the path returns to the horizontal axis for the first time.

:::{prf:theorem} Dyck words and binary trees
:label: thm-dyck-words-binary-trees

There is exactly one map $\delta$ from the set of all binary trees to the set of all Dyck words that sends the empty tree to the empty
word and satisfies $\delta(t)=U\delta(l)D\delta(r)$ for every nonempty tree $t$ with the left subtree $l$ and the right subtree $r$. This
map is a bijection. It sends the trees with $n$ nodes to the Dyck words of semilength $n$.
:::

:::{prf:proof}
The conditions define $\delta(t)$ by recursion on the number of nodes of $t$. By {prf:ref}`prop-dyck-word-operations` the values
are Dyck words, and by induction the semilength of $\delta(t)$ is the number of nodes of $t$.

We show by induction on $n$ that every Dyck word $w$ of semilength $n$ is the image of exactly one tree. This is clear for $n=0$, because
only the empty tree has the empty word as its image. Let $n\geq1$, and let $w=UxDy$ as in {prf:ref}`thm-dyck-word-decomposition`. The
semilengths of $x$ and $y$ are smaller than $n$. So there are unique trees $l$ and $r$ with $\delta(l)=x$ and $\delta(r)=y$. By the
uniqueness of the decomposition, the tree with the subtrees $l$ and $r$ is the only one with the image $w$.
:::

:::{prf:corollary} Number of Dyck words
:label: cor-catalan-dyck-words

For every integer $n\geq0$ there are exactly $C_n$ Dyck words of semilength $n$.
:::

:::{prf:proof}
This follows from {prf:ref}`thm-catalan-binary-trees` and {prf:ref}`thm-dyck-words-binary-trees`.
:::

There are $\binom{2n}n$ words of length $2n$ in which $U$ and $D$ occur equally often. So by {prf:ref}`thm-catalan-binomial` the
proportion of the Dyck words among them is $\frac1{n+1}$. In an election in which two candidates receive $n$ votes each, this is the
probability that the first candidate is never behind the second one while the votes are counted.

:::{prf:theorem} Triangulations of a polygon
:label: thm-catalan-triangulations

Let $n\geq1$ be an integer. A convex polygon with $n+2$ vertices can be divided into triangles by diagonals that do not cross in exactly
$C_n$ ways.
:::

:::{prf:proof}
Let $T_n$ be the number of these divisions, and let $T_0=1$. We have $T_1=1$. Let $v_0,v_1,\dots,v_{n+1}$ be the vertices in their order
on the boundary. In every division the side $v_0v_{n+1}$ belongs to exactly one triangle. Let $v_{i+1}$ be the third vertex of this
triangle, where $0\leq i\leq n-1$. The triangle cuts the polygon into the polygon with the $i+2$ vertices $v_0,\dots,v_{i+1}$ and the
polygon with the $n-i+1$ vertices $v_{i+1},\dots,v_{n+1}$, and both are divided into triangles. If one of them has only two vertices, then
it is a side of the polygon, and nothing has to be divided. This is counted by $T_0=1$. Conversely, divisions of the two polygons give a
division of the whole polygon. So $T_n=\sum_{i=0}^{n-1}T_iT_{n-1-i}$ for all $n\geq1$, and hence $T_n=C_n$.
:::

% history

The mathematician Ming Antu found the numbers in the 1730s in China in connection with series for trigonometric functions. His book was
printed only in 1839 (Section 1 of {cite}`Pak2015`). In Europe the numbers appeared in a letter of Euler to Goldbach of 4 September 1751. Euler
asked for the number of triangulations of a polygon. He gave a product formula, which he had not proved completely, and the generating
function. Goldbach noticed the quadratic equation of {prf:ref}`thm-catalan-generating-function` (1) (Section 2 of {cite}`Pak2015`). Euler
told Segner about the problem, and Segner proved the recurrence in a paper that was printed in 1761 {cite:p}`Segner1761`. The same volume
contains a summary without a name, which is attributed to Euler and gives the product formula (Section 3 of {cite}`Pak2015`).

In 1838 Liouville passed on the question of Terquem whether there is a simple way from Segner's recurrence to Euler's formula. Lamé,
Catalan, and Rodrigues answered in the same volume of Liouville's journal (Section 5 of {cite}`Pak2015`). Catalan wrote the numbers as
$\frac1{n+1}\binom{2n}n$ and as the difference of two binomial coefficients, and he connected them with the ways to put brackets in a
product {cite:p}`Catalan1838`. Cayley counted plane trees in 1859 and found the same numbers (Section 6 of {cite}`Pak2015`). The name Catalan
numbers goes back to John Riordan, who used it in reviews in 1948 and 1964 and in a book in 1968. Before, the numbers were sometimes named
after Segner or after Euler and Segner (Section 9 of {cite}`Pak2015`). The paths of {prf:ref}`def-dyck-word` are named after Walther von
Dyck, because they are related to free groups, which he introduced around 1880 (Section I.5.3 of {cite}`FlajoletSedgewick2009`). Stanley's work
on enumerative combinatorics contains a list of $66$ kinds of objects that are counted by the Catalan numbers, as Flajolet and Sedgewick
report (p. 6 of {cite}`FlajoletSedgewick2009`).

The proof of {prf:ref}`thm-catalan-binomial` on this page is the one in Mathlib. It writes the summands of the recurrence as
differences of consecutive terms. The decomposition of Dyck words and the bijection with binary trees follow Mathlib as well. Gessel and
Stanley describe a binary tree as a rooted tree in which every node has a left child, a right child, neither, or both (Chapter 21,
Section 6 of {cite}`HandbookCombinatorics1995`). {prf:ref}`def-binary-tree` also admits the empty tree.

% formalisation-note

The Catalan numbers and their relation to binary trees are formalised in Mathlib by Julian Kuelshammer, in the files
`Catalan/Basic.lean` and `Catalan/Tree.lean` of the folder `Mathlib/Combinatorics/Enumerative`. Dyck words are
treated there by Jeremy Tan in the file `DyckWord.lean`. The equation for the generating function is due to Weijie Jiang, in the
file `Catalan.lean` of the folder `Mathlib/RingTheory/PowerSeries`. Triangulations of polygons are not treated there.
