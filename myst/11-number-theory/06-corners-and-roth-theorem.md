(sec-corners-and-roth-theorem)=
# Corners and Roth's theorem

Roth's theorem says that a set of integers without three-term arithmetic progressions is sparse: for every $\varepsilon>0$ and every
large number $n$, a subset of $\{0,1,\dots,n-1\}$ with at least $\varepsilon n$ elements contains an arithmetic progression with three
terms. The corners theorem is a version in the plane: a dense subset of a square grid contains three points $(x,y)$, $(x+d,y)$, and
$(x,y+d)$ with $d\neq0$. Both theorems are proved here with the triangle removal lemma. The points of the set give triangles in a graph, and
a further triangle of the graph gives a corner.

This page contains the following statements.

* {prf:ref}`def-corner`: corners and corner-free sets.
* {prf:ref}`prop-corner-free-freiman`: corner-free sets and Freiman homomorphisms.
* {prf:ref}`def-triangle-index-graph`: the tripartite graph of a set of triples.
* {prf:ref}`prop-triangle-index-graph`: its triangles.
* {prf:ref}`thm-corners-groups`: the corners theorem for finite abelian groups.
* {prf:ref}`thm-corners`: the corners theorem for integers.
* {prf:ref}`cor-corners-positive`: corners with a given orientation.
* {prf:ref}`thm-roth-groups`: Roth's theorem for finite abelian groups.
* {prf:ref}`thm-roth`: Roth's theorem.
* {prf:ref}`cor-roth-number-density`: the growth of the Roth numbers.

Progression-free sets are defined in {prf:ref}`def-progression-free`, and the Roth numbers $r_3(n)$ are defined in
{prf:ref}`def-roth-number`. The number of elements of a finite set $A$ is denoted by $|A|$.

:::{prf:definition} Corner, corner-free set
:label: def-corner

Let $M$ be a commutative monoid, written additively, and let $A\subseteq M\times M$. A *corner* in $A$ consists of three points
$(x,y)$, $(x',y)$, and $(x,y')$ of $A$ such that $x+y'=x'+y$. It is *trivial* if $x=x'$. The set $A$ is *corner-free* if every corner
in $A$ is trivial.
:::

If $M$ is a group, the corners in $A$ are the triples of points $(x,y)$, $(x+d,y)$, and $(x,y+d)$ of $A$, and such a corner is trivial if and only if
$d=0$. For pairs of natural numbers we get the same description with an integer $d$, which may be negative.

:::{prf:proposition} Corner-free sets and Freiman homomorphisms
:label: prop-corner-free-freiman

Let $S$ and $T$ be subsets of commutative monoids, let $A\subseteq S\times S$, and let $f:S\to T$ be a map. Let
$A'=\{(f(x),f(y)):(x,y)\in A\}$.

1. If $f$ is an injective Freiman homomorphism of order $2$ and $A'$ is corner-free, then $A$ is corner-free.
1. If $f$ is a Freiman isomorphism of order $2$, then $A$ is corner-free if and only if $A'$ is corner-free.
:::

:::{prf:proof}
(1) Let $(x,y)$, $(x',y)$, and $(x,y')$ be a corner in $A$. Then $f(x)+f(y')=f(x')+f(y)$, so the images of the three points are a corner in $A'$. So
$f(x)=f(x')$ and $x=x'$. (2) We apply (1) to $f$ and to $f^{-1}$, which is a Freiman isomorphism by {prf:ref}`prop-freiman-homomorphism`(1).
:::

:::{prf:definition} Graph of a set of triples
:label: def-triangle-index-graph

Let $X$, $Y$, and $Z$ be finite sets, and let $T\subseteq X\times Y\times Z$. The graph $G(T)$ has the disjoint union of $X$, $Y$, and $Z$ as its
set of vertices. Its edges are the pairs $xy$, $xz$, and $yz$ for all $(x,y,z)\in T$, where $x\in X$, $y\in Y$, and $z\in Z$.
:::

The three vertices of every element of $T$ form a triangle of $G(T)$. There may be other triangles, whose three edges come from different elements of
$T$.

:::{prf:proposition} Triangles of the graph of a set of triples
:label: prop-triangle-index-graph

Let $X$, $Y$, and $Z$ be finite sets, let $T\subseteq X\times Y\times Z$, and let $n=|X|+|Y|+|Z|$. Suppose that any two elements of $T$ that agree in
two coordinates are equal.

1. Let $\varepsilon$ be a real number with $|T|\geq\varepsilon n^2$. Then $G(T)$ is $\varepsilon$-far from being triangle-free.
1. Suppose that $x=x'$, $y=y'$, or $z=z'$ whenever $(x',y,z)$, $(x,y',z)$, and $(x,y,z')$ belong to $T$. Then the triangles of $G(T)$ are exactly
   the sets $\{x,y,z\}$ with $(x,y,z)\in T$. Their number is $|T|$, and $G(T)$ is locally linear.
:::

:::{prf:proof}
For every $t=(x,y,z)\in T$ the set $\{x,y,z\}$ is a triangle of $G(T)$. The triangles of two different elements of $T$ have at most one vertex in
common, because these elements do not agree in two coordinates. So (1) follows from {prf:ref}`prop-far-from-triangle-free`(4).

(2) No two elements of the same one of the three sets are adjacent. So a triangle consists of three elements $x\in X$, $y\in Y$, and $z\in Z$. Its edges
come from elements $(x',y,z)$, $(x,y',z)$, and $(x,y,z')$ of $T$. By the assumption one of these three elements is $(x,y,z)$, so
$(x,y,z)\in T$. Hence the triangles of $G(T)$ correspond to the elements of $T$, and any two different ones have at most one vertex in common. Every edge
is contained in a triangle by the definition of $G(T)$. So $G(T)$ is locally linear.
:::

:::{prf:theorem} Corners theorem for finite abelian groups
:label: thm-corners-groups

For every $\varepsilon>0$ there is an integer $n_0$ with the following property. If $G$ is an abelian group with $n$ elements, $n_0\leq n<\infty$, and $A$ is
a subset of $G\times G$ with $|A|\geq\varepsilon n^2$, then $A$ is not corner-free.
:::

:::{prf:proof}
Let $\delta$ be the number that {prf:ref}`thm-triangle-removal` gives for $\frac\varepsilon9$, and let $n_0$ be an integer greater than
$\frac{1}{27\delta}$. Let $G$ be an abelian group with $n\geq n_0$ elements. Suppose that $A$ is a corner-free subset of $G\times G$ with
$|A|\geq\varepsilon n^2$. Let

$$
T=\{(x,y,x+y):(x,y)\in A\}\subseteq G\times G\times G.
$$

Two elements of $T$ that agree in two coordinates are equal. Let $(x',y,z)$, $(x,y',z)$, and $(x,y,z')$ be elements of $T$. Then the points
$(x,y)$, $(x',y)$, and $(x,y')$ belong to $A$, and $x'+y=z=x+y'$. So they are a corner in $A$, and $x=x'$. Hence the assumptions of
{prf:ref}`prop-triangle-index-graph` hold.

The graph $G(T)$ has $3n$ vertices, and $|T|=|A|\geq\frac\varepsilon9(3n)^2$. So it is $\frac\varepsilon9$-far from being triangle-free, and it has
exactly $|A|$ triangles. By {prf:ref}`thm-triangle-removal` it has at least $\delta(3n)^3$ triangles. So
$27\delta n^3\leq|A|\leq n^2$ and $n\leq\frac{1}{27\delta}$, a contradiction.
:::

:::{prf:theorem} Corners theorem
:label: thm-corners

For every $\varepsilon>0$ there is an integer $n_0$ such that no subset $A$ of $\{0,1,\dots,n-1\}^2$ with $n\geq n_0$ and
$|A|\geq\varepsilon n^2$ is corner-free. So $A$ contains three points $(x,y)$, $(x+d,y)$, and $(x,y+d)$, where $d$ is an integer different from $0$.
:::

:::{prf:proof}
Let $n_0\geq1$ be an integer that has the property of {prf:ref}`thm-corners-groups` for $\frac\varepsilon9$. Let $n\geq n_0$, and let
$A\subseteq\{0,1,\dots,n-1\}^2$ with $|A|\geq\varepsilon n^2$. The map from $\{0,1,\dots,n-1\}$ to the set of the residue classes
modulo $2n+1$ of these numbers is a Freiman isomorphism of order $2$ by {prf:ref}`prop-freiman-no-wraparound`. Let $A'$ be the set of the pairs of
the residue classes of the pairs in $A$. Then

$$
|A'|=|A|\geq\varepsilon n^2=\frac\varepsilon9(3n)^2\geq\frac\varepsilon9(2n+1)^2.
$$

So $A'$ is not corner-free by {prf:ref}`thm-corners-groups`, and $A$ is not corner-free by {prf:ref}`prop-corner-free-freiman`(2).
:::

:::{prf:corollary} Corners with a given orientation
:label: cor-corners-positive

For every $\varepsilon>0$ there is an integer $n_0$ such that every subset $A$ of $\{0,1,\dots,n-1\}^2$ with $n\geq n_0$ and
$|A|\geq\varepsilon n^2$ contains three points $(x,y)$, $(x+d,y)$, and $(x,y+d)$ with $d>0$.
:::

:::{prf:proof}
Let $n_0\geq1$ be an integer that has the property of {prf:ref}`thm-corners` for $\frac{\varepsilon^2}{4}$. Let $n\geq n_0$, and let
$A\subseteq\{0,1,\dots,n-1\}^2$ with $|A|\geq\varepsilon n^2$. For $z\in\mathbb{Z}^2$ let $A_z=\{a\in A:z-a\in A\}$. The numbers $|A_z|$ have the sum
$|A|^2$, because every pair $(a,b)\in A\times A$ is counted exactly once, for $z=a+b$. Only the $(2n-1)^2$ elements $z$ of $\{0,1,\dots,2n-2\}^2$
contribute to the sum. So there is a $z$ with

$$
|A_z|\geq\frac{|A|^2}{(2n)^2}\geq\frac{\varepsilon^2}{4}n^2.
$$

By {prf:ref}`thm-corners` there are points $(x,y)$, $(x+d,y)$, and $(x,y+d)$ of $A_z$ with $d\neq0$. If $d>0$, we are done, because
$A_z\subseteq A$. If $d<0$, let $z=(z_1,z_2)$, $u=z_1-x$, and $v=z_2-y$. By the definition of $A_z$ the points $(u,v)$, $(u-d,v)$, and $(u,v-d)$
belong to $A$, and $-d>0$.
:::

:::{prf:theorem} Roth's theorem for finite abelian groups
:label: thm-roth-groups

For every $\varepsilon>0$ there is an integer $n_0$ with the following property. If $G$ is an abelian group with $n$ elements, $n_0\leq n<\infty$, and $A$ is
a subset of $G$ with $|A|\geq\varepsilon n$, then $A$ is not progression-free. So there are $a,b,c\in A$ with $a+c=2b$ and $a\neq b$.
:::

:::{prf:proof}
Let $n_0$ be the integer of {prf:ref}`thm-corners-groups` for $\varepsilon$. Let $G$ be an abelian group with $n\geq n_0$ elements, and let $A$ be a
subset of $G$ with $|A|\geq\varepsilon n$. Let $B=\{(x,y)\in G\times G:y-x\in A\}$. For every $x\in G$ there are exactly $|A|$ elements $y$ with
$(x,y)\in B$. So $|B|=n|A|\geq\varepsilon n^2$, and by {prf:ref}`thm-corners-groups` there are points $(x,y)$, $(x+d,y)$, and $(x,y+d)$ of $B$ with
$d\neq0$. Let $b=y-x$. Then $b-d$, $b$, and $b+d$ belong to $A$. For $a=b-d$ and $c=b+d$ we have $a+c=2b$ and $a\neq b$.
:::

If the group has elements of order $2$, it may happen that $a=c$ in this theorem. If $n$ is odd, then $a$, $b$, and $c$ are three different elements, because
$2(b-a)=c-a$.

:::{prf:theorem} Roth's theorem
:label: thm-roth

For every $\varepsilon>0$ there is an integer $n_0$ such that every subset $A$ of $\{0,1,\dots,n-1\}$ with $n\geq n_0$ and $|A|\geq\varepsilon n$ contains three
numbers $a$, $a+d$, and $a+2d$ with $d>0$.
:::

:::{prf:proof}
Let $n_0\geq1$ be an integer that has the property of {prf:ref}`thm-roth-groups` for $\frac\varepsilon3$. Let $n\geq n_0$, and let
$A\subseteq\{0,1,\dots,n-1\}$ with $|A|\geq\varepsilon n$. Let $\bar A$ be the set of the residue classes modulo $2n+1$ of the elements of $A$. By
{prf:ref}`prop-freiman-no-wraparound` there is a Freiman isomorphism $A\to\bar A$ of order $2$. Since
$|\bar A|=|A|\geq\frac\varepsilon3\cdot3n\geq\frac\varepsilon3(2n+1)$, the set $\bar A$ is not progression-free by {prf:ref}`thm-roth-groups`. So $A$ is not
progression-free by {prf:ref}`prop-progression-free-freiman`(2), and there are $a,b,c\in A$ with $a+c=2b$ and $a\neq b$. Then $a\neq c$. If $a<c$, we take
$d=b-a$. If $c<a$, we exchange $a$ and $c$.
:::

:::{prf:corollary} Growth of the Roth numbers
:label: cor-roth-number-density

We have

$$
\lim_{n\to\infty}\frac{r_3(n)}{n}=0.
$$
:::

:::{prf:proof}
Let $\varepsilon>0$, and let $n_0$ be the integer of {prf:ref}`thm-roth`. For $n\geq n_0$ a progression-free subset of $\{0,1,\dots,n-1\}$ has fewer than
$\varepsilon n$ elements. So $r_3(n)<\varepsilon n$.
:::

% history

Erdős and Turán wrote in 1936 that probably $r_3(n)=o(n)$ {cite:p}`ErdosTuran1936`. Roth proved this in a note of 1952. A paper of 1953 gives the details, with a
form of the method of Hardy and Littlewood, and the bound $r_3(n)<\frac{cn}{\log\log n}$ for a constant $c$ (Section 1 of {cite}`Roth1953`; {cite}`Szemeredi1990`).
After many improvements Kelley and Meka found a much stronger bound in 2023 (Theorem 1.1 of {cite}`KelleyMeka2023`). According to Elsholtz, Hunter, Proske, and
Sauermann, they proved that there is a constant $c>0$ with $r_3(n)\leq n\,e^{-c(\log n)^{1/12}}$ for all $n\geq3$ (Section 1 of
{cite}`ElsholtzHunterProskeSauermann2024`). Another proof of Roth's theorem, which is due to Ruzsa and Szemerédi and was published in 1978, uses graphs (Section 2.4
of {cite}`Zhao2023`). Its quantitative bounds are much weaker, because it rests on the regularity lemma (Remark 2.4.5 of {cite}`Zhao2023`).

The corners theorem for integers was first proved by Ajtai and Szemerédi in 1974, with Szemerédi's theorem on arithmetic progressions with any number of
terms. Solymosi gave the short proof with the triangle removal lemma in 2003 (Remark 2.4.3 of {cite}`Zhao2023`). We have not seen these two papers. For finite
abelian groups the theorem was proved by Shkredov, with an effective bound. Solymosi proved a version for finite groups that need not be abelian. The proof of
{prf:ref}`thm-corners-groups` given here is his proof for abelian groups (Section 2 and proof of Theorem 2.1 of {cite}`Solymosi2013`). The deduction of Roth's theorem from
the corners theorem and the proof of {prf:ref}`cor-corners-positive` follow Zhao (Section 2.4 of {cite}`Zhao2023`).

Dillies and Mehta formalised the corners theorem and Roth's theorem in Lean, after the regularity lemma and the triangle removal lemma
{cite:p}`DilliesMehta2022`. The graph of a set of triples in {prf:ref}`def-triangle-index-graph` is a common form of the graphs in these proofs, and it is
taken from Mathlib.

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies and Bhavik Mehta, in the folder `Mathlib/Combinatorics/Additive/Corner` and in the
file `Mathlib/Combinatorics/SimpleGraph/Triangle/Tripartite.lean`. {prf:ref}`cor-corners-positive` is not stated there.
