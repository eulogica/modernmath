(sec-ramsey-numbers)=
# Ramsey numbers

If all pairs of elements of a sufficiently large finite set are coloured with two colours, there is a large subset all
of whose pairs have the same colour. The Ramsey numbers tell how large the set has to be. They are always finite,
but only very few of them are known.

Consider for example six persons, any two of whom either know each other or do not. Then there are three of them who
all know each other, or three of whom no two know each other. To see this, let $a$ be one of the six. Among the other
five there are three who know $a$, or three who do not know $a$. Suppose that $b$, $c$, and $d$ know $a$. If two of
them know each other, they form together with $a$ a group of three who all know each other. If not, no two of $b$,
$c$, $d$ know each other. The other case is similar. Five persons are not enough: if they sit around a table and
everyone knows exactly the two neighbours, there is no such group of three. So the Ramsey number $R(3,3)$ is equal to
$6$.

This page contains the following statements.

* {prf:ref}`def-ramsey-number`: Ramsey numbers.
* {prf:ref}`thm-finite-ramsey`: Ramsey's theorem for finite sets.
* {prf:ref}`prop-ramsey-number-elementary`: graphs and Ramsey numbers, and the simplest values.
* {prf:ref}`thm-ramsey-number-recursion`: a recursive upper bound.
* {prf:ref}`cor-ramsey-number-binomial`: an upper bound by binomial coefficients.
* {prf:ref}`thm-ramsey-number-lower-bound`: a lower bound, by counting colourings.
* {prf:ref}`thm-small-ramsey-numbers`: the numbers $R(3,3)$, $R(3,4)$, $R(3,5)$, and $R(4,4)$.
* {prf:ref}`thm-ramsey-number-three-colours`: triangles and three or more colours.
* {prf:ref}`thm-schur-sums`: Schur's theorem on the equation $x+y=z$.
* {prf:ref}`cor-fermat-equation-modulo-primes`: the equation $x^k+y^k=z^k$ modulo prime numbers.
* {prf:ref}`thm-convex-polygons-ramsey`: convex polygons in large sets of points.
* {prf:ref}`thm-ramsey-number-trees`: trees and independent sets.

For a set $X$ and an integer $k\geq0$ let $[X]^k$ be the set of the subsets of $X$ with exactly $k$ elements. The
infinite form of Ramsey's theorem is {prf:ref}`thm-ramsey-infinite`. Graphs are as in {prf:ref}`def-graph`,
and cliques and independent sets as in {prf:ref}`def-graph-clique`.

:::{prf:definition} Ramsey number
:label: def-ramsey-number

Let $k$, $r$, and $m_1,\dots,m_r$ be positive integers. The *Ramsey number* $R_k(m_1,\dots,m_r)$ is the least
integer $n\geq0$ with the following property: for every set $X$ with $n$ elements and every map
$c\colon[X]^k\to\{1,\dots,r\}$ there are an $i\in\{1,\dots,r\}$ and a subset $H$ of $X$ with $m_i$ elements such that
$c(A)=i$ for every $A\in[H]^k$.

For $k=2$ we write $R(m_1,\dots,m_r)$.
:::

If $n$ has this property, then so has every larger integer, because we can apply it to a subset of $X$ with $n$
elements. A set $H$ with fewer than $k$ elements satisfies the condition for every $i$, because $[H]^k$ is empty. The
next theorem shows that these numbers exist.

:::{prf:theorem} Ramsey's theorem for finite sets
:label: thm-finite-ramsey

For all positive integers $k$, $r$, and
$m_1,\dots,m_r$ the number $R_k(m_1,\dots,m_r)$ exists. If $k\geq2$ and $m_i\geq k$ for all $i$, then

$$
R_k(m_1,\dots,m_r)\leq1+R_{k-1}(N_1,\dots,N_r),\qquad\text{where }N_i=R_k(m_1,\dots,m_{i-1},m_i-1,m_{i+1},\dots,m_r).
$$
:::

:::{prf:proof}
We use induction on $k$. For $k=1$ the map $c$ is a colouring of the elements of $X$. If $X$ has $1+\sum_i(m_i-1)$
elements, there are $m_i$ elements of colour $i$ for some $i$. So the number exists.

Let $k\geq2$. We use induction on $m_1+\dots+m_r$. If $m_i<k$ for some $i$, every subset with $m_i$ elements has the
required property, so the number exists and is at most $m_i$. Let $m_i\geq k$ for all $i$. Then $m_i-1\geq1$, and by
induction the numbers $N_i$ and the number $n=1+R_{k-1}(N_1,\dots,N_r)$ exist. Let $X$ be a set with $n$ elements, and
let $c\colon[X]^k\to\{1,\dots,r\}$. We choose $x\in X$ and define a colouring $c'$ of $[X\setminus\{x\}]^{k-1}$ by
$c'(B)=c(B\cup\{x\})$. There are an $i$ and a subset $Z$ of $X\setminus\{x\}$ with $N_i$ elements such that
$c(B\cup\{x\})=i$ for every $B\in[Z]^{k-1}$. By the definition of $N_i$ one of the following holds. There are a
$j\neq i$ and a subset $H$ of $Z$ with $m_j$ elements such that all elements of $[H]^k$ have the colour $j$. Then $H$
is a set as required. Or there is a subset $H$ of $Z$ with $m_i-1$ elements such that all elements of $[H]^k$ have the
colour $i$. Then all elements of $[H\cup\{x\}]^k$ have the colour $i$, and $H\cup\{x\}$ has $m_i$ elements. So
$R_k(m_1,\dots,m_r)$ exists and is at most $n$.
:::

In the notation of {prf:ref}`def-partition-relation`, the theorem says that for all $k$, $r$, and $m$ there is
an integer $n$ with $n\to(m)^k_r$.

:::{prf:proposition} First properties of Ramsey numbers
:label: prop-ramsey-number-elementary

Let $s$ and $t$ be positive integers.

1. The number $R(s,t)$ is the least $n$ such that every graph with $n$ vertices has a clique with $s$ elements or
   an independent set with $t$ elements.
1. We have $R(s,t)=R(t,s)$, and $R(s,t)\leq R(s',t')$ if $s\leq s'$ and $t\leq t'$.
1. We have $R(1,t)=1$ and $R(2,t)=t$. More generally $R(m_1,\dots,m_r,2)=R(m_1,\dots,m_r)$ for all positive
   integers $r$ and $m_1,\dots,m_r$.
:::

:::{prf:proof}
(1) The graphs with vertex set $X$ correspond to the maps $c\colon[X]^2\to\{1,2\}$: two different vertices $x$ and $y$
are adjacent if $c(\{x,y\})=1$.

(2) The first equation follows if we exchange the two colours, and the second assertion holds because every subset of
a clique is a clique and every subset of an independent set is independent.

(3) One vertex is a clique with one element, and there is no clique in a graph without vertices. So $R(1,t)=1$. Let
$n=R(m_1,\dots,m_r)$, and let a set with $n$ elements and a colouring of its pairs with $r+1$ colours be given. If one
pair has the colour $r+1$, it is a set with two elements as required. Otherwise only the first $r$ colours occur, and
there is a set as required by the definition of $n$. So $R(m_1,\dots,m_r,2)\leq n$. Let $X$ be a set with $n-1$
elements with a colouring with $r$ colours for which no set as required exists. It is also a colouring with $r+1$
colours without such a set, since the colour $r+1$ does not occur. So $R(m_1,\dots,m_r,2)\geq n$. For $r=1$ we have
$R(t)=t$, and so $R(2,t)=R(t,2)=t$.
:::

:::{prf:theorem} Recursive bound for Ramsey numbers
:label: thm-ramsey-number-recursion

Let $s,t\geq2$. Then

$$
R(s,t)\leq R(s-1,t)+R(s,t-1).
$$

If both numbers on the right are even, then $R(s,t)\leq R(s-1,t)+R(s,t-1)-1$.
:::

:::{prf:proof}
Let $a=R(s-1,t)$ and $b=R(s,t-1)$. Let $v$ be a vertex of a graph $G$. If $v$ has at least $a$ neighbours, there is a
clique with $s-1$ elements or an independent set with $t$ elements among them. In the first case the clique together
with $v$ is a clique with $s$ elements. In the same way there is a clique with $s$ elements or an independent set with
$t$ elements if at least $b$ vertices different from $v$ are not adjacent to $v$.

Let $G$ have $a+b$ vertices. Then a vertex $v$ has at least $a$ neighbours, or there are at least $b$ vertices
different from $v$ that are not adjacent to $v$. This proves the first assertion.

Let $a$ and $b$ be even, and suppose that there is a graph $G$ with $a+b-1$ vertices that has neither a clique with
$s$ elements nor an independent set with $t$ elements. By what we have shown, every vertex $v$ satisfies
$d(v)\leq a-1$ and $(a+b-2)-d(v)\leq b-1$. So $d(v)=a-1$. Hence $G$ has an odd number of vertices, and all its degrees
are odd. This contradicts {prf:ref}`cor-odd-degree-vertices`.
:::

:::{prf:corollary} Binomial bound for Ramsey numbers
:label: cor-ramsey-number-binomial

For all positive integers $s$ and $t$ we have

$$
R(s,t)\leq\binom{s+t-2}{s-1}.
$$

In particular $R(s,s)\leq4^{s-1}$.
:::

:::{prf:proof}
We use induction on $s+t$. If $s=1$ or $t=1$, both sides are equal to $1$. Let $s,t\geq2$. By
{prf:ref}`thm-ramsey-number-recursion` and by induction

$$
R(s,t)\leq\binom{s+t-3}{s-2}+\binom{s+t-3}{s-1}=\binom{s+t-2}{s-1}.
$$

For $s=t$ the binomial coefficient is one of the summands of $(1+1)^{2s-2}=4^{s-1}$.
:::

For example $R(3,t)\leq\binom{t+1}2$.

:::{prf:theorem} Lower bound for Ramsey numbers
:label: thm-ramsey-number-lower-bound

Let $n\geq1$ and $s\geq2$ be integers with

$$
\binom ns\,2^{1-\binom s2}<1.
$$

Then $R(s,s)>n$. In particular $R(s,s)>2^{s/2}$ for every $s\geq3$.
:::

:::{prf:proof}
Let $X$ be a set with $n$ elements. There are $2^{\binom n2}$ maps $c\colon[X]^2\to\{1,2\}$. For a given subset $H$ of
$X$ with $s$ elements, the number of those maps that are constant on $[H]^2$ is $2\cdot2^{\binom n2-\binom s2}$. So
the number of the maps that are constant on $[H]^2$ for at least one $H$ with $s$ elements is at most

$$
\binom ns\,2^{1-\binom s2}\cdot2^{\binom n2}<2^{\binom n2}.
$$

So there is a map that is not constant on any of the sets $[H]^2$, and $R(s,s)>n$.

Let $s\geq3$, and let $n$ be the largest integer with $n\leq2^{s/2}$. Then

$$
\binom ns\,2^{1-\binom s2}\leq\frac{n^s}{s!}\,2^{1-s^2/2+s/2}\leq\frac{2^{1+s/2}}{s!}<1.
$$

The last inequality holds for $s=3$, since $2^{5/2}<6$. If we replace $s$ by $s+1$, the fraction is multiplied by
$\sqrt2/(s+1)<1$, so it holds for all $s\geq3$. Hence $R(s,s)\geq n+1>2^{s/2}$.
:::

So $2^{s/2}<R(s,s)\leq4^{s-1}$ for $s\geq3$. The proof shows that there is a colouring without a large set whose pairs
have the same colour, but it does not give an example.

:::{prf:theorem} Small Ramsey numbers
:label: thm-small-ramsey-numbers

We have

$$
R(3,3)=6,\qquad R(3,4)=9,\qquad R(3,5)=14,\qquad R(4,4)=18.
$$
:::

:::{prf:proof}
*Upper bounds.* We have $R(2,t)=t$. By {prf:ref}`thm-ramsey-number-recursion`

$$
\begin{aligned}
R(3,3)&\leq R(2,3)+R(3,2)=3+3=6,\\
R(3,4)&\leq R(2,4)+R(3,3)-1\leq4+6-1=9,\\
R(3,5)&\leq R(2,5)+R(3,4)\leq5+9=14,\\
R(4,4)&\leq R(3,4)+R(4,3)\leq9+9=18.
\end{aligned}
$$

In the second line we use that $R(2,4)=4$ and $R(3,3)=6$ are even. The equation $R(3,3)=6$ is shown in the next step.

*Lower bounds.* For an integer $n\geq2$ and a subset $S$ of $\mathbb{Z}/n$ with $S=-S$ and $0\notin S$ let
$G(n,S)$ be the graph with vertex set $\mathbb{Z}/n$ in which $x$ and $y$ are adjacent if $x-y\in S$. If $x$, $y$, $z$
form a triangle, then $x-y$, $y-z$, and their sum $x-z$ belong to $S$. So there is no triangle if no sum of two
elements of $S$ belongs to $S$. Let $H$ be an independent set with $t\geq2$ elements. We represent its elements by
integers $x_1<\dots<x_t$ in $\{0,\dots,n-1\}$. The *gaps* of $H$ are the positive integers
$x_2-x_1,\dots,x_t-x_{t-1},x_1+n-x_t$, which we arrange in a circle. Their sum is $n$. If $t\geq3$, neither a gap nor
the sum of two successive gaps is congruent to an element of $S$ modulo $n$, because these numbers are differences of
two different elements of $H$.

Let $n=5$ and $S=\{1,4\}$. The sums of two elements of $S$ are $2$, $0$, and $3$, so there is no triangle. In an
independent set with $3$ elements all gaps would be at least $2$, and their sum would be at least $6$. So $R(3,3)>5$.

Let $n=8$ and $S=\{1,4,7\}$. The sums of two elements of $S$ are $2$, $5$, $0$, $3$, and $6$, so there is no triangle.
In an independent set with $4$ elements all gaps are at least $2$ and their sum is $8$. So all of them are $2$, and
the sum of two successive gaps is $4\in S$, a contradiction. So $R(3,4)>8$.

Let $n=13$ and $S=\{1,5,8,12\}$. The sums of two elements of $S$ are $2,6,9,0,10,4,3,7,11$, so there is no triangle.
Suppose that there is an independent set with $5$ elements. All gaps are at least $2$ and their sum is $13$, so no gap
is greater than $5$, and $5$ is excluded. So the gaps are $2,2,2,3,4$ or $2,2,3,3,3$ in some order. In both cases a
gap $2$ and a gap $3$ are neighbours on the circle: in the second case this is clear, and in the first case at least
one of the two neighbours of the gap $3$ is not $4$. But their sum is $5\in S$, a contradiction. So $R(3,5)>13$.

Let $n=17$, and let $S=\{1,2,4,8,9,13,15,16\}$ be the set of the squares of the nonzero elements of the field
$\mathbb{Z}/17$. We have $-1=4^2$, and so $S=-S$. Suppose that $G(17,S)$ has a clique with $4$ elements. By
subtracting one of its elements from all of them, and then dividing by one of the others, which is a square, we obtain
a clique that contains $0$ and $1$. Its two other elements $x$ satisfy $x\in S$ and $x-1\in S$. So they belong to
$\{2,9,16\}$. But the differences $9-2=7$, $16-9=7$, and $16-2=14$ do not belong to $S$, and neither do their
negatives. This is a contradiction. The element $3$ is not a square. The multiplicative group has
$16$ elements, so the eight squares form a subgroup of index $2$. Hence the multiplication by $3$ maps independent
sets to cliques. So there is no independent set with $4$ elements either, and $R(4,4)>17$.
:::

:::{prf:theorem} Triangles and several colours
:label: thm-ramsey-number-three-colours

For $r\geq1$ let $T_r=R(3,\dots,3)$ with $r$ entries.

1. We have $T_1=3$, and $T_r\leq r(T_{r-1}-1)+2$ for $r\geq2$. So

$$
  T_r\leq1+r!\sum_{i=0}^r\frac1{i!}\leq1+\mathrm{e}\,r!\,.
$$

1. We have $T_3=R(3,3,3)=17$.
:::

:::{prf:proof}
(1) Clearly $T_1=3$. Let $r\geq2$, let $X$ have $r(T_{r-1}-1)+2$ elements, and let the pairs of elements of $X$ be
coloured with $r$ colours. Let $x\in X$. By the pigeonhole principle there are a colour $i$ and a set $Y$ of $T_{r-1}$
elements $y\neq x$ such that $\{x,y\}$ has the colour $i$. If a pair $\{y,z\}$ of elements of $Y$ has the colour $i$,
all pairs of elements of $\{x,y,z\}$ have the colour $i$. Otherwise only $r-1$ colours occur in $[Y]^2$, and $Y$ has a
subset with three elements all of whose pairs have the same colour.

Let $b_r=T_r-1$. Then $b_1=2$ and $b_r\leq r\,b_{r-1}+1$. By induction $b_r\leq r!\sum_{i=0}^r1/i!$, since
$r\cdot(r-1)!\sum_{i=0}^{r-1}1/i!+1=r!\sum_{i=0}^r1/i!$.

(2) By (1) and {prf:ref}`thm-small-ramsey-numbers` we have $T_3\leq3\cdot5+2=17$. Let $K$ be a field with $16$
elements. Its multiplicative group is cyclic of order $15$, and it has a subgroup $C$ of order $5$ and index $3$. We
colour the pairs $\{x,y\}$ of elements of $K$ by the coset of $C$ that contains $x-y$. Since $-1=1$ in $K$, this does
not depend on the order of $x$ and $y$. Suppose that all pairs of elements of $\{x,y,z\}$ have the same colour. Then
$a=x-y$, $b=y-z$, and $a+b=x-z$ belong to the same coset of $C$. If we divide by $a$, we obtain $1+u=w$ with
$u,w\in C$. We have $u\neq1$, since $w\neq0$. So $u$ has order $5$. Since $w\neq1$ and $w\neq u$, we have $w=u^j$ with
$j\in\{2,3,4\}$.

The powers $u,u^2,u^4,u^8=u^3$ are different, so the smallest $d\geq1$ with $u^{2^d}=u$ is $4$. A finite field
$\mathbb{F}_2(u)$ with $2^d$ elements satisfies $u^{2^d}=u$, so $\mathbb{F}_2(u)$ has $16$ elements, and $1,u,u^2,u^3$
are linearly independent over $\mathbb{F}_2$. So $1+u+u^j=0$ is impossible for $j=2$ and $j=3$. From $u^5=1$ and
$u\neq1$ we obtain $u^4=1+u+u^2+u^3$. So $1+u+u^4=u^2+u^3\neq0$. This is a contradiction. Hence $T_3>16$.
:::

:::{prf:theorem} Schur's theorem on sums
:label: thm-schur-sums

Let $r\geq1$, and let $n$ be an integer with $n\geq\mathrm{e}\,r!$, or more generally
with $n\geq R(3,\dots,3)-1$, where $R(3,\dots,3)$ has $r$ entries. If the numbers $1,\dots,n$ are coloured with $r$
colours, there are $x$, $y$, and $z$ among them, all of the same colour, with $x+y=z$. Here $x=y$ is allowed.
:::

:::{prf:proof}
By {prf:ref}`thm-ramsey-number-three-colours` we have $R(3,\dots,3)-1\leq\mathrm{e}\,r!$. So it suffices to
consider the second condition. Let $n\geq R(3,\dots,3)-1$, and let $c$ be a colouring of $\{1,\dots,n\}$ with $r$
colours. We colour the pairs $\{i,j\}$ of elements of $\{0,1,\dots,n\}$ with $i<j$ by $c(j-i)$. This set has at least
$R(3,\dots,3)$ elements. So there are $i<j<l$ in it such that $x=j-i$, $y=l-j$, and $z=l-i$ have the same colour, and
$x+y=z$.
:::

For two colours the theorem holds for $n\geq5$. The colouring of $1,2,3,4$ in which $1$ and $4$ have one colour and
$2$ and $3$ have the other one shows that $4$ numbers are not enough.

:::{prf:corollary} Fermat's equation modulo prime numbers
:label: cor-fermat-equation-modulo-primes

Let $k\geq1$, and let $p>\mathrm{e}\,k!+1$ be a prime number. Then there are integers $x$, $y$, and $z$, none of which
is divisible by $p$, with $x^k+y^k\equiv z^k\pmod p$.
:::

:::{prf:proof}
The multiplicative group $F$ of the field $\mathbb{Z}/p$ is cyclic of order $p-1$. So the subgroup $P$ of the $k$-th
powers has an index $r\leq k$ in $F$. We colour the numbers $1,\dots,p-1$ by the cosets of $P$ that contain their
residue classes. Since $p-1\geq\mathrm{e}\,k!\geq\mathrm{e}\,r!$, {prf:ref}`thm-schur-sums` gives numbers $a$, $b$,
and $a+b$ among $1,\dots,p-1$ whose classes belong to the same coset $gP$. So they are $gx^k$, $gy^k$, and $gz^k$ with
$x,y,z\in F$, and $gx^k+gy^k=gz^k$. The assertion follows if we divide by $g$.
:::

So one cannot prove that the equation $x^k+y^k=z^k$ has no solutions in positive integers by considering it modulo
infinitely many prime numbers.

:::{prf:theorem} Convex polygons in large sets of points
:label: thm-convex-polygons-ramsey

Let $m\geq3$, and let $X$ be a finite set of at least $R_3(m,m)$ points of the plane $\mathbb{R}^2$, no three of which
lie on a line. Then $X$ has a subset $H$ with $m$ elements such that no point $p\in H$ belongs to the convex hull of
$H\setminus\{p\}$. So the points of $H$ are the vertices of a convex polygon with $m$ vertices.
:::

:::{prf:proof}
For three different points $p,q,s\in X$ let $N(pqs)$ be the number of the points of $X$ that are different from $p$,
$q$, and $s$ and belong to the triangle with the vertices $p$, $q$, and $s$. We colour $\{p,q,s\}$ according to
whether $N(pqs)$ is even or odd. By {prf:ref}`thm-finite-ramsey` there is a subset $H$ of $X$ with $m$ elements
such that the numbers $N(pqs)$ for the subsets $\{p,q,s\}$ of $H$ are all even or all odd.

Suppose that some $d\in H$ belongs to the convex hull of $H\setminus\{d\}$. By {prf:ref}`thm-caratheodory` it
belongs to the convex hull of at most three points of $H\setminus\{d\}$. Since no three points of $X$ lie on a line,
there are exactly three, which we call $a$, $b$, and $c$, and $d$ lies in the interior of the triangle $abc$. This
triangle is the union of the triangles $abd$, $bcd$, and $acd$, and two of these have only a side with the end $d$ in
common. No point of $X$ except the ends lies on one of the sides. So

$$
N(abc)=N(abd)+N(bcd)+N(acd)+1.
$$

If all four numbers $N$ are even, the left side is even and the right side is odd. If all four are odd, the left side
is odd and the right side is even. This is a contradiction.
:::

:::{prf:theorem} Trees and independent sets
:label: thm-ramsey-number-trees

Let $T$ be a tree with $m\geq1$ vertices, and let $n\geq1$. Then $(m-1)(n-1)+1$ is the least number $N$ such that
every graph with $N$ vertices contains a subgraph isomorphic to $T$ or an independent set with $n$ elements.
:::

:::{prf:proof}
We show first by induction on $m$: if $H$ is a graph with at least one vertex and $\delta(H)\geq m-1$, then $H$
contains a subgraph isomorphic to $T$. This is clear for $m=1$. Let $m\geq2$. The tree $T$ has a vertex $v$ of degree
$1$, and $T-v$ is a tree by {prf:ref}`prop-tree-leaves`. By induction $H$ contains a subgraph $T'$ isomorphic
to $T-v$. Let $u$ be the vertex of $T'$ that corresponds to the neighbour of $v$. It has at least $m-1$ neighbours in
$H$, and at most $m-2$ of them are vertices of $T'$. So $u$ has a neighbour outside $T'$. If we add it and the edge to
$u$, we obtain a subgraph isomorphic to $T$.

Let $G$ be a graph with $(m-1)(n-1)+1$ vertices without an independent set with $n$ elements. Since $G$ has a vertex,
$n\geq2$. We have $\alpha(G)\leq n-1$, and by {prf:ref}`prop-chromatic-number-bounds`

$$
\chi(G)\geq\frac{(m-1)(n-1)+1}{n-1}>m-1.
$$

So $\chi(G)\geq m$. By {prf:ref}`thm-colouring-number` there is a subgraph $H$ of $G$ with at least one vertex and
$\delta(H)\geq m-1$. So $G$ contains a subgraph isomorphic to $T$.

A graph with fewer than $(m-1)(n-1)+1$ vertices need not have this property. If $m=1$ or $n=1$, this number is $1$,
and the graph without vertices has neither a subgraph isomorphic to $T$ nor an independent set with $n$ elements. Let
$m,n\geq2$, and let $G$ have $n-1$ components, each of which is a complete graph with $m-1$ vertices. A tree with $m$
vertices is connected, so it is not isomorphic to a subgraph of $G$. An independent set has at most one element in
each component, so it has at most $n-1$ elements. For a smaller number of vertices we take an induced subgraph of $G$.
:::

If $T$ is a path with two edges and $n\geq1$, the theorem says that every graph with $2n-1$ vertices in which no
vertex has two neighbours has an independent set with $n$ elements.

% history

Ramsey proved his theorem in a paper read in 1928 and published in 1930, in order to solve a case
of the decision problem of logic. He remarks that the numbers that he obtains are probably much
larger than necessary (Theorem B, p. 267 of {cite}`Ramsey1930`). Erdős and Szekeres found the
theorem again in 1935, when they studied a question of Esther Klein. She had observed that among
five points of the plane, no three on a line, there are always four that are the vertices of a
convex quadrilateral, and asked for the corresponding result for polygons with $n$ vertices (pp.
463–464 of {cite}`ErdosSzekeres1935`). They proved it in two ways. With this the applications of
Ramsey's theorem in geometry began (Chapter 25, Section 1, pp. 1335–1336 of
{cite}`HandbookCombinatorics1995`). The proof with the parity of the number of points in a
triangle, which we give here, was found later by Johnson (Section 1.3 of {cite}`Promel2013`).
{prf:ref}`thm-schur-sums` is older than Ramsey's theorem. It is a lemma in a paper of Schur,
printed in 1917. He uses it for a simpler proof of a theorem of Dickson, which is
{prf:ref}`cor-fermat-equation-modulo-primes` for prime numbers $k$ and all sufficiently large $p$
(pp. 114–115 of {cite}`Schur1917Kongruenz`; Section 0.1 of {cite}`Zhao2023`).

Erdős proved the lower bound in {prf:ref}`thm-ramsey-number-lower-bound` in 1947 (Theorem I of
{cite}`Erdos1947`). It is an early example of the probabilistic method, in which one shows that an
object exists by proving that a randomly chosen object has the required property with positive
probability (Chapter 11 of {cite}`Diestel2025`). The upper bound $4^s$ for $R(s,s)$ was replaced
by $(4-\varepsilon)^s$, for some $\varepsilon>0$ and all large $s$, by Campos, Griffiths, Morris,
and Sahasrabudhe (Section 2.4 of {cite}`RadziszowskiDS1`).

Erdős and Szekeres also proved the first inequality in {prf:ref}`thm-ramsey-number-recursion` and the
bound by a binomial coefficient in {prf:ref}`cor-ramsey-number-binomial` (pp. 465–466 of
{cite}`ErdosSzekeres1935`). The improvement for even numbers is due to Greenwood and Gleason
(Section 2.3 of {cite}`RadziszowskiDS1`). They found the last three values in
{prf:ref}`thm-small-ramsey-numbers` and the value $R(3,3,3)=17$ in 1955. The value of $R(5,5)$ is
not known (Sections 2.1 and 6.1 of {cite}`RadziszowskiDS1`). For $t\to\infty$ the order of
magnitude of $R(3,t)$ is $t^2/\log t$. The upper bound is due to Ajtai, Komlós, and Szemerédi
(Theorem 3, p. 358 of {cite}`AjtaiKomlosSzemeredi1980`), and the lower bound to Kim, in 1995
(Section 2.4 of {cite}`RadziszowskiDS1`). {prf:ref}`thm-ramsey-number-trees` was proved by Chvátal
in 1977 (Section 5.10 of {cite}`RadziszowskiDS1`).

% formalisation-note

Ramsey numbers for pairs are treated in Tau Ceti, by the Tau Ceti contributors, in the folder
`TauCeti/Combinatorics/Ramsey`: their definition and existence in `Basic.lean`, the upper bounds in
`UpperBound.lean`, the lower bound in `LowerBound.lean`, the values in
{prf:ref}`thm-small-ramsey-numbers` and {prf:ref}`thm-ramsey-number-three-colours` in `SmallValues.lean`, and
Schur's theorem in `Schur.lean`. The file `Hypergraph.lean` contains the theorem for sets with $k$
elements.
