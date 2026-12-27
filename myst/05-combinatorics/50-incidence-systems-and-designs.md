(sec-incidence-systems-and-designs)=
# Incidence systems and block designs

An incidence system consists of a set of points and a family of subsets of it, which are called blocks. The same subset can occur several
times as a block. A block design is a finite incidence system in which all blocks have the same size and in which any $t$ points lie
together in the same number of blocks. The page contains the basic notions for incidence systems, the relations between the parameters of
a design, Fisher's inequality, and the necessary condition for the existence of Steiner triple systems.

This page contains the following statements.

* {prf:ref}`def-incidence-system`: incidence systems.
* {prf:ref}`def-incidence-system-hypergraph`: incidence systems and hypergraphs.
* {prf:ref}`prop-incidence-system-basic`: the first properties of incidence systems.
* {prf:ref}`ex-incidence-systems`: discrete and indiscrete incidence systems.
* {prf:ref}`def-dual-incidence-system`: the dual of an incidence system.
* {prf:ref}`prop-incidence-count`: the two ways of counting the incidences.
* {prf:ref}`def-block-design`: block designs and Steiner systems.
* {prf:ref}`prop-design-fewer-points`: a $t$-design is an $i$-design for every $i\leq t$.
* {prf:ref}`cor-design-parameters`: the relations between the parameters of a $2$-design.
* {prf:ref}`thm-fisher-inequality`: Fisher's inequality.
* {prf:ref}`prop-steiner-triple-necessary`: the number of points of a Steiner triple system.
* {prf:ref}`ex-block-designs`: three kinds of designs.

The number of elements of a finite set $A$ is denoted by $|A|$.

:::{prf:definition} Incidence system
:label: def-incidence-system

An *incidence system* $D$ consists of a set $X$, a set $I$, and a family $(B_i)_{i\in I}$ of subsets of $X$. The elements of $X$ are
the *points* of $D$, and the sets $B_i$ are the *blocks* of $D$. A point $x$ and an index $i$ are *incident* if $x\in B_i$.
The incidence system is

* *finite* if $X$ and $I$ are finite;
* *simple* if $B_i\neq B_j$ for all $i\neq j$;
* *$k$-uniform*, for an integer $k\geq0$, if every block has exactly $k$ elements.
:::

So an incidence system is simple if no subset of $X$ occurs twice as a block. Every relation between two sets $X$ and $I$ gives an
incidence system: the block $B_i$ is the set of all $x\in X$ that are related to $i$.

:::{prf:definition} Incidence systems and hypergraphs
:label: def-incidence-system-hypergraph

Let $D$ be an incidence system with the set $X$ of points and the family $(B_i)_{i\in I}$ of blocks. The *hypergraph of $D$* is the
hypergraph with the vertex set $X$ and the set $\{B_i:i\in I\}$ of edges. Let $H$ be a hypergraph. The *incidence system of $H$* has
the set $V(H)$ of points and the family $(e)_{e\in E(H)}$ of blocks, which is indexed by the edges themselves.
:::

The edges of a hypergraph form a set, so an edge has no multiplicity. The hypergraph of $D$ forgets how often a set occurs as a block.

:::{prf:proposition} First properties
:label: prop-incidence-system-basic

1. The union of the blocks of an incidence system is contained in its set of points.
1. If an incidence system is $k$-uniform with $k\geq1$, then its blocks are finite and not empty.
1. The incidence system of a hypergraph $H$ is simple, and its hypergraph is $H$.
:::

:::{prf:proof}
(1) and (2) are clear from the definitions. (3) The blocks with the indices $e$ and $f$ are $e$ and $f$. So they are different for
$e\neq f$, and the set of the blocks is $E(H)$.
:::

Let $D$ be an incidence system with the blocks $(B_i)_{i\in I}$. The map $i\mapsto B_i$ from $I$ to the set of the edges of the hypergraph
of $D$ is surjective, and it is injective if and only if $D$ is simple. So the simple incidence systems are the same as the hypergraphs,
up to the names of the indices.

:::{prf:example} Discrete and indiscrete incidence systems
:label: ex-incidence-systems

Let $X$ be a set.

1. The *discrete* incidence system on $X$ has the index set $X$ and the blocks $B_x=\{x\}$. It is simple and $1$-uniform.
1. An *indiscrete* incidence system on $X$ has only one index, and its block is $X$. It is simple. If $X$ is finite, it is
   $|X|$-uniform.
:::

:::{prf:definition} Dual incidence system
:label: def-dual-incidence-system

Let $D$ be an incidence system with the set $X$ of points and the family $(B_i)_{i\in I}$ of blocks. The *dual* $D^*$ of $D$ is the
incidence system with the set $I$ of points and the blocks

$$
B^*_x=\{i\in I:x\in B_i\}\qquad(x\in X).
$$

If $B^*_x$ is finite, its number of elements $r(x)=|B^*_x|$ is called the *replication number* of $x$.
:::

So $r(x)$ is the number of blocks that contain $x$, where every block is counted as often as it occurs. A point $x$ and an index $i$ are
incident in $D$ if and only if they are incident in $D^*$, and hence $(D^*)^*=D$. The dual of a simple incidence system need not be
simple. For example, the points $x$ and $y$ give the same block of $D^*$ if every block of $D$ contains both or none of them.

:::{prf:proposition} Counting the incidences
:label: prop-incidence-count

Let $D$ be a finite incidence system with the set $X$ of points and the family $(B_i)_{i\in I}$ of blocks. Then

$$
\sum_{x\in X}r(x)=\sum_{i\in I}|B_i|.
$$
:::

:::{prf:proof}
Let $R=\{(x,i)\in X\times I:x\in B_i\}$. There are $r(x)$ elements of $R$ with the first entry $x$ and $|B_i|$ elements of $R$ with the
second entry $i$. So both sums are equal to $|R|$ by {prf:ref}`thm-double-counting`.
:::

:::{prf:definition} Block design
:label: def-block-design

Let $v\geq k\geq t\geq0$ and $\lambda\geq1$ be integers. A *$t$-$(v,k,\lambda)$ design* is a finite $k$-uniform incidence system with
$v$ points such that for every set $T$ of $t$ points there are exactly $\lambda$ indices $i$ with $T\subseteq B_i$. A $2$-$(v,k,\lambda)$
design is also called a *balanced incomplete block design*. A *Steiner system* $S(t,k,v)$ is a $t$-$(v,k,1)$ design. A
*Steiner triple system* is a Steiner system $S(2,3,v)$.
:::

The case $t=0$ only means that the design has $\lambda$ blocks. For $t=1$ the condition says that every point has the replication number
$\lambda$. So the points and the blocks of a Steiner triple system are such that every block has three points and any two points lie
together in exactly one block.

:::{prf:proposition} Sets with fewer points
:label: prop-design-fewer-points

Let $D$ be a $t$-$(v,k,\lambda)$ design, and let $0\leq i\leq t$. Then $D$ is an $i$-$(v,k,\lambda_i)$ design with

$$
\lambda_i=\lambda\binom{v-i}{t-i}\bigg/\binom{k-i}{t-i}.
$$

We have $\lambda_t=\lambda$ and $(k-i)\lambda_i=(v-i)\lambda_{i+1}$ for all $i<t$. The number of blocks is $\lambda_0$, and every point
has the replication number $\lambda_1$ if $t\geq1$.
:::

:::{prf:proof}
Let $S$ be a set of $i$ points, and let $n$ be the number of indices $j$ with $S\subseteq B_j$. We count the pairs $(T,j)$ such that $T$
is a set of $t$ points with $S\subseteq T\subseteq B_j$. There are $\binom{v-i}{t-i}$ sets $T$ of $t$ points with $S\subseteq T$, and each
of them is contained in exactly $\lambda$ blocks. On the other hand, each of the $n$ blocks that contain $S$ contains exactly
$\binom{k-i}{t-i}$ such sets $T$. So

$$
\lambda\binom{v-i}{t-i}=n\binom{k-i}{t-i}
$$

by {prf:ref}`thm-double-counting`, and hence $n=\lambda_i$. This number does not depend on $S$, and it is positive because $v\geq t$.
For $i<t$ the equation $(k-i)\lambda_i=(v-i)\lambda_{i+1}$ follows from

$$
\binom{v-i}{t-i}=\frac{v-i}{t-i}\binom{v-i-1}{t-i-1}\qquad\text{and}\qquad\binom{k-i}{t-i}=\frac{k-i}{t-i}\binom{k-i-1}{t-i-1}.
$$

The last sentence is the statement for $i=0$ and for $i=1$.
:::

The numbers $\lambda_i$ have to be integers. This is a strong condition for the parameters of a design.

:::{prf:corollary} Parameters of $2$-designs
:label: cor-design-parameters

Let $D$ be a $2$-$(v,k,\lambda)$ design. Let $b$ be the number of its blocks. Then all points have the same replication number $r$, and

$$
bk=vr\qquad\text{and}\qquad r(k-1)=\lambda(v-1).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-design-fewer-points` we have $b=\lambda_0$, and all points have the replication number $r=\lambda_1$. The two
equations are $k\lambda_0=v\lambda_1$ and $(k-1)\lambda_1=(v-1)\lambda_2$ with $\lambda_2=\lambda$.
:::

:::{prf:theorem} Fisher's inequality
:label: thm-fisher-inequality

A $2$-$(v,k,\lambda)$ design with $k<v$ has at least $v$ blocks.
:::

:::{prf:proof}
Let $b$ be the number of blocks, and let $r$ be the replication number of the points. By {prf:ref}`cor-design-parameters` we have
$r(k-1)=\lambda(v-1)>\lambda(k-1)$, and so $r>\lambda$. Let $A$ be the *incidence matrix* of the design. It is the $v\times b$ matrix
over $\mathbb{R}$ with rows indexed by the points and columns indexed by the blocks, whose entry $A_{x,i}$ is $1$ if $x\in B_i$ and $0$
otherwise. For points $x$ and $y$, the entry of $AA^{\mathsf T}$ in the row $x$ and the column $y$ is the number of the blocks that
contain $x$ and $y$. It is $r$ for $x=y$ and $\lambda$ for $x\neq y$. So for every vector $z\in\mathbb{R}^v$ we get

$$
z^{\mathsf T}AA^{\mathsf T}z=(r-\lambda)\sum_{x}z_x^2+\lambda\Bigl(\sum_{x}z_x\Bigr)^2\geq(r-\lambda)\sum_xz_x^2.
$$

If $A^{\mathsf T}z=0$, then the left-hand side is $0$, and hence $z=0$. So the linear map $z\mapsto A^{\mathsf T}z$ from $\mathbb{R}^v$ to
$\mathbb{R}^b$ is injective, and therefore $v\leq b$.
:::

The condition $k<v$ is necessary: for $k=v$ a single block that contains all points is a $2$-$(v,v,1)$ design.

:::{prf:proposition} Steiner triple systems
:label: prop-steiner-triple-necessary

If there is a Steiner triple system with $v$ points, then $v\equiv1$ or $v\equiv3$ modulo $6$. The number of its blocks is $v(v-1)/6$, and
every point belongs to $(v-1)/2$ blocks.
:::

:::{prf:proof}
{prf:ref}`cor-design-parameters` with $k=3$ and $\lambda=1$ gives $r=(v-1)/2$ and $b=vr/3=v(v-1)/6$. Since $r$ is an integer, $v$ is
odd. So $v$ is congruent to $1$, $3$, or $5$ modulo $6$. In the last case neither $v$ nor $v-1$ is divisible by $3$, but $v(v-1)=6b$ is
divisible by $3$. So this case is impossible.
:::

Conversely, there is a Steiner triple system with $v$ points for every $v\geq3$ with $v\equiv1$ or $v\equiv3$ modulo $6$. This is much
harder to prove.

:::{prf:example} Three kinds of designs
:label: ex-block-designs

1. Let $v\geq k\geq t\geq0$. All subsets with $k$ elements of a set with $v$ elements form a $t$-$(v,k,\lambda)$ design with
   $\lambda=\binom{v-t}{k-t}$.
1. The sets $\{i,i+1,i+3\}$ with $i\in\mathbb{Z}/7\mathbb{Z}$ are the blocks of a Steiner triple system with the set
   $\mathbb{Z}/7\mathbb{Z}$ of points. For the proof, we note that the six differences of two different elements of $\{0,1,3\}$ are $1$,
   $2$, $3$, $4$, $5$, and $6$ modulo $7$. So for any two points $x\neq y$ there is exactly one pair $(a,b)$ of elements of $\{0,1,3\}$
   with $a-b=x-y$, and $i=x-a=y-b$ is the only index with $x,y\in\{i,i+1,i+3\}$.
1. Let $F$ be a finite field with $q$ elements, and let $n\geq1$. The lines $\{a+sb:s\in F\}$ with $a,b\in F^n$ and $b\neq0$ have $q$
   points, and there is exactly one line through two different points. So the points and the lines of $F^n$ form a Steiner system
   $S(2,q,q^n)$. For $q=3$ it is a Steiner triple system with $3^n$ points.
:::

% history

Block designs were studied in statistics under the name of balanced incomplete block designs. There the points were called varieties, and
the word incomplete meant the condition $k<v$ (Chapter 14, Section 1 of {cite}`HandbookCombinatorics1995`). Fisher proved the
inequality of {prf:ref}`thm-fisher-inequality` in 1940, in the form $r\geq k$. He considered the numbers of points that the other
blocks have in common with one block, and he used that a sum of squares of their differences is not negative (Section 1, pp. 53–54
of {cite}`Fisher1940`). Bose gave a short proof with the determinant of the matrix $AA^{\mathsf T}$ in 1949 (pp. 619–620 of
{cite}`Bose1949`). Arguments with this matrix also give more general results (Chapter 14, Section 2 of
{cite}`HandbookCombinatorics1995`).

The question whether there are Steiner systems with given parameters goes back to work of Plücker in 1835, Kirkman in 1846, and Steiner in
1853 (Section 1 of {cite}`Keevash2014`). In 1847 Kirkman proved that Steiner triple systems exist for all numbers of points that are allowed by
{prf:ref}`prop-steiner-triple-necessary` (Chapter 14, Section 10 of {cite}`HandbookCombinatorics1995`). For general $t$, $k$, and
$\lambda$, the numbers $\lambda_i$ of {prf:ref}`prop-design-fewer-points` have to be integers. The existence conjecture says that
this condition is also sufficient if $v$ is large enough. Wilson proved it for $t=2$, and Keevash proved it for all $t$
(Section 1 of {cite}`Keevash2014`).

% formalisation-note

The definition of incidence systems and their relation to hypergraphs are formalised in Mathlib by Thomas Browning and Bhavik Mehta in the
file `Mathlib/Combinatorics/Design/Defs.lean`. There the family of blocks is indexed by a subset of a type.
{prf:ref}`prop-incidence-count` is formalised by Thomas Browning in the file `Mathlib/Combinatorics/Configuration.lean`. The
results on designs with the parameters $t$, $v$, $k$, and $\lambda$ are not in Mathlib.
