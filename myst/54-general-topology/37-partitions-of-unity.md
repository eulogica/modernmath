(sec-partitions-of-unity)=
# Partitions of unity

A partition of unity is a family of continuous functions with values $\geq0$ and sum $1$ such that near every point
only finitely many of them are not zero ({prf:ref}`def-partition-of-unity`). Such families paste functions that
are given on the sets of an open cover ({prf:ref}`prop-partition-of-unity-sums`). On a normal space every locally
finite open cover has a partition of unity subordinate to it, and on a paracompact Hausdorff space every open cover has
one ({prf:ref}`thm-partition-of-unity-normal`). In locally compact Hausdorff spaces there are partitions of unity on
compact sets that consist of functions with compact support
({prf:ref}`thm-partition-of-unity-locally-compact`).

Locally finite families and paracompact spaces are in [](#sec-paracompact-spaces). The support of a function
$f\colon X\to\mathbb{R}$ is the closure $\operatorname{supp}(f)$ of the set where $f$ is not zero
({prf:ref}`def-function-support`).

:::{prf:definition} Partition of unity
:label: def-partition-of-unity

Let $X$ be a topological space and $A\subseteq X$. A *partition of unity on* $A$ in $X$ is a family $(f_i)_{i\in I}$ of
continuous functions $f_i\colon X\to\mathbb{R}$ with $f_i(x)\geq0$ for all $i\in I$ and $x\in X$ such that the family of the sets
$\{x\in X:f_i(x)\neq0\}$ is locally finite, $\sum_{i\in I}f_i(x)=1$ for every $x\in A$, and $\sum_{i\in I}f_i(x)\leq1$ for every
$x\in X$. These sums have only finitely many nonzero terms. The partition of unity $(f_i)_{i\in I}$ is *subordinate* to a
family $(U_i)_{i\in I}$ of subsets of $X$ if $\operatorname{supp}(f_i)\subseteq U_i$ for every $i\in I$.
:::

Elsewhere a partition of unity on $X$ is called subordinate to a cover if each of its
functions vanishes outside some set of the cover, which is a weaker condition.

:::{prf:proposition} Sums of locally finite families of functions
:label: prop-partition-of-unity-sums

Let $X$ be a topological space.

1. Let $(g_i)_{i\in I}$ be a family of continuous functions $g_i\colon X\to\mathbb{R}$ such that the family of the sets
   $\{x\in X:g_i(x)\neq0\}$ is locally finite. Then $x\mapsto\sum_{i\in I}g_i(x)$ is a continuous function on $X$.
1. Let $(f_i)_{i\in I}$ be a partition of unity on a set $A\subseteq X$, and let $(h_i)_{i\in I}$ be a family of functions
   $h_i\colon X\to\mathbb{R}$ such that $h_i$ is continuous at every point of $\operatorname{supp}(f_i)$ for every $i\in I$. Then
   $x\mapsto\sum_{i\in I}f_i(x)h_i(x)$ is a continuous function on $X$. In particular this holds if $(f_i)$ is subordinate to a
   family $(U_i)_{i\in I}$ of open sets and $h_i$ is continuous on $U_i$ for every $i\in I$.

:::

:::{prf:proof}
(1) Let $x\in X$. There are a neighbourhood $V$ of $x$ and a finite set $J\subseteq I$ such that $g_i$ is zero on $V$ for
$i\in I\setminus J$. On $V$ the sum agrees with $\sum_{i\in J}g_i$, which is a continuous function
({prf:ref}`lem-continuous-real-functions`). So the sum is continuous at $x$ ({prf:ref}`prop-relative-continuity`). Since $x$
is arbitrary, it is continuous ({prf:ref}`thm-continuity-criteria`).

(2) The set where $f_ih_i$ is not zero is contained in the set where $f_i$ is not zero, so these sets form a locally finite family
({prf:ref}`prop-locally-finite-families`). By (1) it is enough to show that $f_ih_i$ is continuous. At a point of
$\operatorname{supp}(f_i)$ both $f_i$ and $h_i$ are continuous, so the map $x\mapsto(f_i(x),h_i(x))$ is
({prf:ref}`prop-product-continuity`), and hence so is $f_ih_i$, because the multiplication of $\mathbb{R}$ is continuous. On the
open set $X\setminus\operatorname{supp}(f_i)$ the function $f_ih_i$ is zero, so it is continuous at the points of this set. If $U_i$ is
open and $h_i$ is continuous on $U_i$, then $h_i$ is continuous at every point of $U_i$
({prf:ref}`prop-relative-continuity`).
:::

:::{prf:theorem} Partitions of unity on normal spaces
:label: thm-partition-of-unity-normal

Let $X$ be a normal space, $F\subseteq X$ a closed set, and $(U_i)_{i\in I}$ a family of open sets with
$F\subseteq\bigcup_{i\in I}U_i$.

1. If the family $(U_i)_{i\in I}$ is locally finite, there is a partition of unity
   $(f_i)_{i\in I}$ on $F$ in $X$ that is subordinate to $(U_i)_{i\in I}$.
1. If $X$ is paracompact, there is a partition of unity $(f_i)_{i\in I}$ on $F$ in $X$ that is
   subordinate to
   $(U_i)_{i\in I}$. In particular every open cover of a paracompact Hausdorff space has a
   partition of unity subordinate to it.

:::

:::{prf:proof}
(1) Every point belongs to only finitely many $U_i$ ({prf:ref}`prop-locally-finite-families`). By
{prf:ref}`thm-shrinking-lemma`, applied twice, there are open sets $V_i$ and $W_i$ with $F\subseteq\bigcup_iW_i$ and
$\overline{W_i}\subseteq V_i\subseteq\overline{V_i}\subseteq U_i$ for every $i\in I$. By {prf:ref}`thm-urysohn-lemma` there are
continuous functions $h_i\colon X\to[0,1]$ equal to $1$ on $\overline{W_i}$ and to $0$ on $X\setminus V_i$. Then
$\operatorname{supp}(h_i)\subseteq\overline{V_i}\subseteq U_i$, and the family of the sets where $h_i$ is not zero is locally finite,
because each of them is contained in $U_i$ ({prf:ref}`prop-locally-finite-families`). By {prf:ref}`prop-partition-of-unity-sums` the function $h=\sum_ih_i$ is continuous, and
$h(x)\geq1$ for every $x\in F$, because $x\in W_i$ for some $i$. Let
$$
f_i=\frac{h_i}{\max(h,1)}\qquad(i\in I).
$$
These functions are continuous ({prf:ref}`lem-continuous-real-functions`) and $\geq0$, and $f_i$ has the same support as $h_i$. Their
sum $h/\max(h,1)$ is $\leq1$, and it is equal to $1$ on $F$. So $(f_i)_{i\in I}$ is a partition of unity on $F$ subordinate to
$(U_i)_{i\in I}$.

(2) By {prf:ref}`prop-paracompact-refinements` there is a locally finite family $(U_i')_{i\in I}$ of open sets with
$U_i'\subseteq U_i$ for every $i$ and $F\subseteq\bigcup_iU_i'$. A partition of unity subordinate to $(U_i')$, which exists by (1), is
subordinate to $(U_i)$. A paracompact Hausdorff space is normal ({prf:ref}`thm-paracompact-normal`).
:::

:::{prf:theorem} Partitions of unity on locally compact spaces
:label: thm-partition-of-unity-locally-compact

Let $X$ be a locally compact Hausdorff space, $K\subseteq X$ a compact set, and $(U_i)_{i\in I}$ a finite, or more generally a locally
finite, family of open sets with $K\subseteq\bigcup_{i\in I}U_i$. Then there is a partition of unity $(f_i)_{i\in I}$ on $K$ in $X$ that
is subordinate to $(U_i)_{i\in I}$ such that every $f_i$ has compact support. In particular, if $U_1,\dots,U_n$ are open sets with
$K\subseteq U_1\cup\dots\cup U_n$, there are continuous functions $f_1,\dots,f_n\colon X\to[0,1]$ with compact support such that
$\operatorname{supp}(f_i)\subseteq U_i$ for every $i$ and $f_1(x)+\dots+f_n(x)=1$ for every $x\in K$.
:::

:::{prf:proof}
Only finitely many of the sets $U_i$ meet $K$ ({prf:ref}`prop-locally-finite-compact`); let $f_i=0$ for the other indices. So we may
suppose that $I=\{1,\dots,n\}$. By {prf:ref}`thm-shrinking-locally-compact` there are open sets $V_1,\dots,V_n$ with
$K\subseteq V_1\cup\dots\cup V_n$ such that $\overline{V_i}$ is compact and $\overline{V_i}\subseteq U_i$. The space $X$ is regular
({prf:ref}`prop-locally-compact-r1`). By {prf:ref}`thm-urysohn-locally-compact`, applied to the compact set $\overline{V_i}$ and the
closed set $X\setminus U_i$, there is a continuous function $h_i\colon X\to[0,1]$ with compact support that is equal to $1$ on
$\overline{V_i}$ and satisfies $\operatorname{supp}(h_i)\subseteq U_i$. Let $h=h_1+\dots+h_n$ and $f_i=h_i/\max(h,1)$. These
functions are continuous ({prf:ref}`lem-continuous-real-functions`) and $\geq0$, and $f_i$ has the same support as $h_i$. Their
sum $h/\max(h,1)$ is $\leq1$ on $X$, and it is equal to $1$ on $K$, because $h\geq1$ there.
:::

If $(U_i)_{i\in I}$ is an arbitrary family of open sets that covers $K$, the theorem applies to a finite subfamily that covers $K$; for
the other indices one takes $f_i=0$.

% history

Partitions of unity are usually credited to Dieudonné and Bochner, independently, in 1937. In a
paper of that year Dieudonné showed that continuous functions on the product of two compact
spaces can be approximated uniformly by sums of products of functions of one variable, by means
of the functions that Urysohn's lemma provides {cite:p}`Dieudonne1937`. Bochner's paper of the
same year gives a proof of the theorem of Green on manifolds that avoids the integral over a
boundary {cite:p}`Bochner1937`.

Dieudonné's paper of 1944 on paracompact spaces contains the tools for infinite covers: every
open cover of a paracompact Hausdorff space has a locally finite open refinement, and every open
cover of a normal space in which each point belongs to finitely many sets can be shrunk
{cite:p}`Dieudonne1944`. Michael stated in 1953 that a $T_1$ space is paracompact and Hausdorff
if and only if every open cover has a partition of unity subordinate to it, and that it makes no
difference whether this is required to be locally finite. Michael remarked that the existence of
partitions of unity on paracompact spaces seemed to be known; the converse is the new part
{cite:p}`Michael1953Paracompact`.

The theorem of Michael is Theorem 5.1.9 of {cite}`Engelking1989`, and the statement for locally
finite covers of normal spaces is a problem in Kelley's book (Chapter 5, Problem W of
{cite}`Kelley1975`); see also Problem 20C of {cite}`Willard1970`. For Michael, Kelley, and
Engelking the functions have sum $1$ on the whole space, and a partition of unity is subordinate
to a cover if each function vanishes outside some set of the cover. The text works with
partitions of unity on a closed set and with supports, and the proof of
{prf:ref}`thm-partition-of-unity-normal` is the usual one, by the shrinking lemma and Urysohn's
lemma.

% formalisation-note

The statements are formalised in Mathlib, in the file `Topology/PartitionOfUnity.lean`, by Yury Kudryashov.
