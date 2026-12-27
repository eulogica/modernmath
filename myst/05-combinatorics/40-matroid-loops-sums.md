(sec-matroid-loops-sums)=
# Loops, preimages, and direct sums of matroids

A loop of a matroid is an element that belongs to no base, and a coloop is an element that belongs to every base. This page contains the
properties of loops, coloops, and parallel elements, and two constructions of new matroids: the preimage of a matroid under a map and the
direct sum of matroids on disjoint sets. The preimage adds loops and parallel elements to a matroid. The conventions are those of
the page about [matroids](#sec-matroids).

This page contains the following statements.

* {prf:ref}`def-matroid-loop`: loops, coloops, and parallel elements.
* {prf:ref}`prop-matroid-loops`: characterisations of loops.
* {prf:ref}`prop-matroid-coloops`: characterisations of coloops.
* {prf:ref}`prop-matroid-parallel`: parallel elements.
* {prf:ref}`prop-matroid-loops-independence`: independent sets, loops, and coloops.
* {prf:ref}`prop-matroid-loops-contraction`: deletion and contraction of loops and coloops.
* {prf:ref}`thm-matroid-preimage`: the preimage of a matroid under a map.
* {prf:ref}`thm-matroid-direct-sum`: the direct sum of matroids.
* {prf:ref}`rem-matroid-direct-sum-dual`: circuits and the dual matroid of a direct sum.
* {prf:ref}`ex-loops-vectors-graphs`: loops, parallel elements, and direct sums for vectors and graphs.

:::{prf:definition} Loops, coloops, parallel elements
:label: def-matroid-loop

Let $M$ be a matroid on $E$. An element $e\in E$ is a *loop* of $M$ if the set $\{e\}$ is dependent. It is a *coloop* of $M$ if
it is a loop of the dual matroid $M^*$. Two elements $e$ and $f$ of $E$ that are not loops are *parallel* if $e=f$ or if the set
$\{e,f\}$ is dependent.
:::

:::{prf:proposition} Characterisations of loops
:label: prop-matroid-loops

Let $M$ be a matroid on $E$ and let $e\in E$. The following conditions are equivalent.

1. The element $e$ is a loop.
1. We have $e\in\operatorname{cl}(\emptyset)$.
1. The set $\{e\}$ is a circuit.
1. The element $e$ is not contained in any base.

In particular, $\operatorname{cl}(\emptyset)$ is the set of all loops, and it is contained in every flat.
:::

:::{prf:proof}
The empty set is the only independent subset of $\emptyset$, and it is the only proper subset of $\{e\}$. So (2) and (3) are equivalent to
(1). A set is independent if and only if it is contained in a base, so (4) is equivalent to (1). The last part follows from
{prf:ref}`prop-matroid-flats`.
:::

:::{prf:proposition} Characterisations of coloops
:label: prop-matroid-coloops

Let $M$ be a matroid on $E$ and let $e\in E$. The following conditions are equivalent.

1. The element $e$ is a coloop.
1. The set $\{e\}$ is a cocircuit.
1. The element $e$ is contained in every base.
1. The element $e$ is not contained in any circuit.
1. For every $X\subseteq E$ we have $e\in\operatorname{cl}(X)$ if and only if $e\in X$.
1. The set $E\setminus\{e\}$ is not spanning.
:::

:::{prf:proof}
We apply {prf:ref}`prop-matroid-loops` to $M^*$, whose bases are the complements of the bases of $M$. So (1), (2), and (3) are
equivalent. By {prf:ref}`prop-matroid-spanning-sets` the set $E\setminus\{e\}$ is not spanning if and only if it contains no base,
so (3) and (6) are equivalent.

(3)$\Rightarrow$(4): Suppose that $e$ is contained in a circuit $C$. By {prf:ref}`prop-matroid-independent-sets` the independent
set $C\setminus\{e\}$ is contained in a base $B$. By (3) we have $e\in B$, so $C\subseteq B$, which is impossible.

(4)$\Rightarrow$(5): Let $X\subseteq E$. If $e\in\operatorname{cl}(X)$ and $e\notin X$, then $e$ is contained in a circuit by
{prf:ref}`prop-matroid-closure-circuits`.

(5)$\Rightarrow$(6): By (5) for the set $X=E\setminus\{e\}$ we have $e\notin\operatorname{cl}(E\setminus\{e\})$.
:::

:::{prf:proposition} Parallel elements
:label: prop-matroid-parallel

Let $M$ be a matroid on $E$, and let $e$ and $f$ be different elements of $E$ that are not loops. The following conditions are equivalent.

1. The elements $e$ and $f$ are parallel.
1. We have $\operatorname{cl}(\{e\})=\operatorname{cl}(\{f\})$.
1. The set $\{e,f\}$ is a circuit.

In particular, being parallel is an equivalence relation on the set of the elements that are not loops.
:::

:::{prf:proof}
The sets $\emptyset$, $\{e\}$, and $\{f\}$ are independent. So (1) and (3) are equivalent. If $\{e,f\}$ is dependent, then
$f\in\operatorname{cl}(\{e\})$ and $e\in\operatorname{cl}(\{f\})$, so the two closures are equal by
{prf:ref}`thm-matroid-closure-properties`. Conversely, if the closures are equal, then $f\in\operatorname{cl}(\{e\})$ and $f\neq e$, so
$\{e,f\}$ is dependent by {prf:ref}`prop-matroid-closure-basis`. The last part follows because (2) is an equivalence relation, also
if $e=f$ is allowed.
:::

:::{prf:proposition} Independent sets, loops, and coloops
:label: prop-matroid-loops-independence

Let $M$ be a matroid on $E$, let $L$ be the set of its loops, let $K$ be the set of its coloops, and let $R=E\setminus(L\cup K)$. A set
$I\subseteq E$ is independent if and only if $I\cap L=\emptyset$ and $I\cap R$ is independent.
:::

:::{prf:proof}
If $I$ is independent, then it contains no loop, and its subset $I\cap R$ is independent. Conversely, suppose that $I\cap L=\emptyset$ and
that $I\cap R$ is contained in a base $B$. By {prf:ref}`prop-matroid-coloops` we have $K\subseteq B$. So
$I=(I\cap R)\cup(I\cap K)\subseteq B$ is independent.
:::

So $M$ is determined by $L$, $K$, and its restriction to $R$. The sets $L$ and $K$ are disjoint, because there is at least one base.

:::{prf:proposition} Deletion and contraction of loops and coloops
:label: prop-matroid-loops-contraction

Let $M$ be a matroid on $E$, and let $X\subseteq E$. If all elements of $X$ are loops, or if all elements of $X$ are coloops, then
$M/X=M\setminus X$.
:::

:::{prf:proof}
If all elements of $X$ are loops, then the empty set is the only basis of $X$. By {prf:ref}`thm-matroid-contraction` a set
$I\subseteq E\setminus X$ is independent in $M/X$ if and only if it is independent in $M$. So $M/X=M\setminus X$. If all elements of $X$
are coloops, then they are loops of $M^*$, and {prf:ref}`prop-matroid-deletion-contraction` gives
$(M/X)^*=M^*\setminus X=M^*/X=(M\setminus X)^*$. So $M/X=M\setminus X$, because every matroid is the dual matroid of its dual matroid.
:::

:::{prf:theorem} Preimage of a matroid
:label: thm-matroid-preimage

Let $N$ be a matroid on $F$ and let $f\colon E\to F$ be a map. There is exactly one matroid on $E$ in which a set $I\subseteq E$ is
independent if and only if $f$ is injective on $I$ and $f(I)$ is independent in $N$. Let $I\subseteq X\subseteq E$. In this matroid, $I$
is a basis of $X$ if and only if $f$ is injective on $I$ and $f(I)$ is a basis of $f(X)$ in $N$. If $N$ is finitary, then the matroid on
$E$ is finitary.
:::

:::{prf:proof}
Let $\mathcal I$ be the set of all $I\subseteq E$ such that $f$ is injective on $I$ and $f(I)$ is independent in $N$. We first show that a
set $I\in\mathcal I$ with $I\subseteq X$ is maximal among the members of $\mathcal I$ that are contained in $X$ if and only if $f(I)$ is a
basis of $f(X)$. If $f(I)$ is not a basis of $f(X)$, then there is an element $e\in X$ such that $f(e)\notin f(I)$ and $f(I)\cup\{f(e)\}$
is independent. Then $I\cup\{e\}\in\mathcal I$, and $I$ is not maximal. Conversely, if $f(I)$ is a basis of $f(X)$ and
$e\in X\setminus I$, then either $f(e)\in f(I)$ and $f$ is not injective on $I\cup\{e\}$, or $f(I\cup\{e\})$ is dependent. So $I$ is
maximal.

Now we check the conditions of {prf:ref}`thm-matroid-independence-axioms` for $\mathcal I$. The first two conditions are clear. For the
fourth one let $I\in\mathcal I$ and $I\subseteq X\subseteq E$. By {prf:ref}`prop-matroid-basis-of-set` there is a basis $J$ of
$f(X)$ that contains $f(I)$. For every $y\in J\setminus f(I)$ we choose an element $e_y\in X$ with $f(e_y)=y$. Then $f$ maps the set
$I\cup\{e_y:y\in J\setminus f(I)\}$ bijectively to $J$. So this set is in $\mathcal I$, and it is maximal by the first step. For the third
condition, let $I$ be a member of $\mathcal I$ that is not maximal, and let $J$ be a maximal member. By the first step for $X=E$ the set
$f(I)$ is not a basis of $f(E)$, and $f(J)$ is a basis of $f(E)$. By {prf:ref}`thm-matroid-restriction` the bases of $f(E)$ are the
bases of the matroid $N|f(E)$, so by {prf:ref}`prop-matroid-independent-sets` there is an element $x\in J$ such that
$f(x)\notin f(I)$ and $f(I)\cup\{f(x)\}$ is independent. Then $x\in J\setminus I$ and $I\cup\{x\}\in\mathcal I$. This proves the
existence, and the uniqueness is clear. The description of the bases of $X$ is the first step.

Finally, let $N$ be finitary, and let $I$ be a subset of $E$ all of whose finite subsets are in $\mathcal I$. Then $f$ is injective on
$I$, because it is injective on all subsets of $I$ with two elements. Every finite subset of $f(I)$ is the image of a finite subset of
$I$, so it is independent in $N$. Therefore $f(I)$ is independent, and $I\in\mathcal I$.
:::

The matroid of the theorem is called the *preimage* of $N$ under $f$. Its loops are the elements $e\in E$ such that $f(e)$ is a loop
of $N$. If $e$ and $e'$ are not loops and $f(e)=f(e')$, then $e$ and $e'$ are parallel. For the inclusion map of a subset $E\subseteq F$
the preimage is the restriction $N|E$.

:::{prf:theorem} Direct sum of matroids
:label: thm-matroid-direct-sum

Let $(E_k)_{k\in K}$ be a family of pairwise disjoint sets with the union $E$, and let $M_k$ be a matroid on $E_k$ for every $k\in K$.
There is exactly one matroid $\bigoplus_{k\in K}M_k$ on $E$ in which a set $I\subseteq E$ is independent if and only if $I\cap E_k$ is
independent in $M_k$ for all $k\in K$. In this matroid the following statements hold.

1. A set $B\subseteq E$ is a base if and only if $B\cap E_k$ is a base of $M_k$ for all $k\in K$.
1. Let $I\subseteq X\subseteq E$. The set $I$ is a basis of $X$ if and only if $I\cap E_k$ is a basis of $X\cap E_k$ in $M_k$ for all
   $k\in K$.

If all matroids $M_k$ are finitary, then $\bigoplus_{k\in K}M_k$ is finitary.
:::

:::{prf:proof}
Let $\mathcal I$ be the set of all $I\subseteq E$ such that $I\cap E_k$ is independent in $M_k$ for all $k\in K$. For $x\in E_k$ a set
$I\cup\{x\}$ is in $\mathcal I$ if and only if $I\in\mathcal I$ and $(I\cap E_k)\cup\{x\}$ is independent in $M_k$. So a set
$I\in\mathcal I$ with $I\subseteq X$ is maximal among the members of $\mathcal I$ that are contained in $X$ if and only if $I\cap E_k$ is
a basis of $X\cap E_k$ for all $k\in K$.

We check the conditions of {prf:ref}`thm-matroid-independence-axioms`. The first two are clear. For the fourth one, let
$I\in\mathcal I$ and $I\subseteq X\subseteq E$. For every $k\in K$ we choose a basis $J_k$ of $X\cap E_k$ in $M_k$ that contains
$I\cap E_k$. The union of the sets $J_k$ is a maximal member of $\mathcal I$ between $I$ and $X$. For the third one, let $I$ be a member
of $\mathcal I$ that is not maximal, and let $J$ be a maximal member. Then there is a $k\in K$ such that $I\cap E_k$ is not a base of
$M_k$, while $J\cap E_k$ is a base of $M_k$. By {prf:ref}`prop-matroid-independent-sets` there is an element
$x\in(J\cap E_k)\setminus I$ such that $(I\cap E_k)\cup\{x\}$ is independent in $M_k$. So $I\cup\{x\}\in\mathcal I$. This proves the
existence, and the uniqueness is clear. The first step contains (2), and (1) is the case $X=E$.

If all $M_k$ are finitary and all finite subsets of $I$ are in $\mathcal I$, then all finite subsets of $I\cap E_k$ are independent in
$M_k$. So $I\cap E_k$ is independent for all $k\in K$, and $I\in\mathcal I$.
:::

The matroid $\bigoplus_{k\in K}M_k$ is called the *direct sum* of the matroids $M_k$. By
{prf:ref}`prop-matroid-loops-independence`, every matroid $M$ is the direct sum of its restrictions to the set of its loops, the
set of its coloops, and the set of the other elements.

:::{prf:remark} Circuits and duals of direct sums
:label: rem-matroid-direct-sum-dual

Let $M=\bigoplus_{k\in K}M_k$ as in {prf:ref}`thm-matroid-direct-sum`. A subset of $E$ is dependent if and only if its intersection
with some $E_k$ is dependent in $M_k$. So the circuits of $M$ are the circuits of the matroids $M_k$. By part (1) of the theorem, the
complements of the bases of $M$ are the sets whose intersection with every $E_k$ is the complement of a base of $M_k$ in $E_k$. Therefore

$$
\Bigl(\bigoplus_{k\in K}M_k\Bigr)^*=\bigoplus_{k\in K}M_k^*.
$$
:::

In particular, if all $M_k$ are finite matroids, then the direct sum and its dual matroid are finitary.

:::{prf:example} Vectors and graphs
:label: ex-loops-vectors-graphs

Let $M$ be the matroid of a family $(v_e)_{e\in E}$ of vectors in a vector space $V$ ({prf:ref}`ex-vector-matroid`). It is the preimage
of the matroid of all vectors in $V$ under the map $e\mapsto v_e$. An element $e$ is a loop if and only if $v_e=0$. Two elements $e$ and
$f$ that are not loops are parallel if and only if $v_e$ is a multiple of $v_f$.

Let $M$ be the cycle matroid of a graph ({prf:ref}`ex-cycle-matroid`). By {prf:ref}`prop-matroid-coloops` an edge is a coloop if
and only if it is not contained in any cycle, that is, if and only if it is a bridge ({prf:ref}`prop-bridge`). Since every cycle is
contained in one component, $M$ is the direct sum of the cycle matroids of the components of the graph. A graph in the sense of
the page about [graphs](#sec-graphs-and-degrees) has no loops and no parallel edges, so $M$ has no loops and no two different parallel elements. For
graphs with loops and multiple edges, the loops and the parallel edges are the loops and the parallel elements of the cycle matroid, and
this explains the names.
:::

% history

The names of loops and parallel elements come from graphs, where a loop and a pair of parallel edges are circuits with one and with two
elements of the cycle matroid (Section 1.1 of {cite}`Oxley2011`). Coloops are defined as the loops of the dual matroid also in Oxley's
book (Section 2.1 of {cite}`Oxley2011`), which gives characterisations of the loops and the coloops of a finite matroid as exercises
(Exercise 2 of Section 1.2, Exercise 6 of Section 1.4, and Exercise 5 of Section 2.1 of {cite}`Oxley2011`). It states that the deletion
and the contraction of an element of a finite matroid are equal if and only if the element is a loop or a coloop (Corollary 3.1.24 of
{cite}`Oxley2011`).

For finitely many finite matroids, the direct sum is treated in Section 4.2 of {cite}`Oxley2011`, and for two of them, also its dual
matroid (Section 3 of {cite}`Oxley2003`). The direct sums of finite matroids are finitary, and so are their dual matroids. Las Vergnas and
Bean proved that there are no other finitary matroids with finitary dual matroids (Section 2.1 of {cite}`BruhnEtAl2013`).

% formalisation-note

The results of this page are formalised in Mathlib by Peter Nelson in the folder `Mathlib/Combinatorics/Matroid`, in the files
`Loop.lean`, `Map.lean`, and `Sum.lean`, and {prf:ref}`prop-matroid-loops-contraction` in
`Minor/Contract.lean`. The preimage is called `comap` there. The file on sums also contains the direct sum of matroids on
arbitrary sets, whose ground set is the disjoint union of these sets.
