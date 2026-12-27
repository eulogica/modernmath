(sec-operations-on-measures)=
# Operations on measures

New measures are made from given ones by a few operations. A measurable map carries a measure on its domain to a measure on its codomain;
a measure can be restricted to a subset; measures can be added, even infinitely many of them; and the measures on a space, ordered by
their values on each set, have suprema and infima. This page defines these operations and shows how they fit together. It also compares
measures by their null sets, and proves that a set that a map preserves up to a null set can be replaced by one that the map preserves
exactly.

This page contains, as its main results, the measure induced on an arbitrary subset, measurable or not
({prf:ref}`prop-subspace-measure`); the rules for absolute continuity, with its description by small sets for a finite measure
({prf:ref}`prop-absolute-continuity`); the complete lattice of the measures on a measurable space
({prf:ref}`thm-lattice-of-measures`); and the exact form of almost invariant sets ({prf:ref}`thm-almost-invariant-sets`).

It also contains image measures ({prf:ref}`def-image-measure` and {prf:ref}`prop-image-measures`); restrictions of measures
({prf:ref}`def-restriction-of-measure` and {prf:ref}`prop-restrictions-of-measures`); sums and monotone limits of measures
({prf:ref}`prop-sums-of-measures`); measures on countable spaces ({prf:ref}`prop-measures-on-countable-spaces`); the
definition of absolute continuity ({prf:ref}`def-absolute-continuity`); and quasi-measure-preserving maps
({prf:ref}`def-quasi-measure-preserving`).

**Conventions.** Measures and measurable maps are as on [](#sec-measures-and-extension). Negligible sets, the words almost
everywhere, and the outer measure $\mu^*$ of a measure $\mu$ are as in {prf:ref}`def-almost-everywhere`. Sums of families of
elements of $[0,\infty]$ are the suprema of their finite partial sums, and $0\cdot\infty=0$. The point mass at $x$ is written $\delta_x$.

:::{prf:definition} Image measures
:label: def-image-measure

Let $f\colon X\to Y$ be a measurable map between measurable spaces, and let $\mu$ be a measure on $X$. The *image* of $\mu$ under $f$
is the function $f_{*}\mu$ on the measurable subsets of $Y$ with

$$
f_{*}\mu(B)=\mu(f^{-1}(B)).
$$
:::

:::{prf:proposition} Rules for image measures
:label: prop-image-measures

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be measurable maps between measurable spaces, and let $\mu$ be a measure on $X$.

1. $f_{*}\mu$ is a measure on $Y$ with $f_{*}\mu(Y)=\mu(X)$, and $(g\circ f)_{*}\mu=g_{*}(f_{*}\mu)$. If $f'\colon X\to Y$ is
   measurable and equal to $f$ almost everywhere, then $f'_{*}\mu=f_{*}\mu$.
1. $f_{*}\delta_x=\delta_{f(x)}$ for every $x\in X$. If $f$ is constant with value $y$, then $f_{*}\mu=\mu(X)\delta_y$.
1. If a statement about points of $Y$ holds almost everywhere for $f_{*}\mu$, then it holds at $f(x)$ for almost every $x$ for $\mu$.
   The converse holds if the set of the points of $Y$ for which the statement holds is measurable.
1. If $f_{*}\mu$ is $\sigma$-finite, then so is $\mu$. The converse fails: if $\mu$ is counting measure on $\mathbb{N}$ and $Y$ has one
   point $y$, then $f_{*}\mu=\infty\cdot\delta_y$.
:::

:::{prf:proof}
(1) The preimages of a disjoint sequence of sets are disjoint, and the preimage of the union is the union of the preimages; so $f_{*}\mu$
is a measure. The second statement follows from $(g\circ f)^{-1}(C)=f^{-1}(g^{-1}(C))$. If $f=f'$ almost everywhere, then
$f^{-1}(B)=f'^{-1}(B)$ almost everywhere, and {prf:ref}`prop-negligible-sets`(3) applies. (2) is clear.

(3) Let $D$ be the set of the points of $Y$ for which the statement fails. If $D\subseteq N$ and $f_{*}\mu(N)=0$, then $f^{-1}(D)$ is
contained in the null set $f^{-1}(N)$. If $D$ is measurable and $f^{-1}(D)$ is negligible, then $f_{*}\mu(D)=\mu(f^{-1}(D))=0$.

(4) If $Y=\bigcup_nY_n$ with $f_{*}\mu(Y_n)<\infty$, then $X=\bigcup_nf^{-1}(Y_n)$ with $\mu(f^{-1}(Y_n))<\infty$. The example is clear.
:::

:::{prf:definition} Restrictions of a measure
:label: def-restriction-of-measure

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. The *restriction* of $\mu$ to a measurable set $A$ is the measure $\mu|_A$ on $X$ with $\mu|_A(B)=\mu(A\cap B)$ for
   $B\in\mathcal{A}$.
1. The *subspace measure* on an arbitrary subset $S$ of $X$ is the function $\mu_S$ on the trace
   $\mathcal{A}_S=\{A\cap S:A\in\mathcal{A}\}$ of $\mathcal{A}$ with $\mu_S(B)=\mu^*(B)$ for $B\in\mathcal{A}_S$.
:::

:::{prf:proposition} Rules for restrictions
:label: prop-restrictions-of-measures

Let $\mu$ and $\nu$ be measures on a measurable space $X$, and let $A$, $B$, and $A_1,A_2,\dots$ be measurable subsets of $X$.

1. $\mu|_A$ is a measure, and $(\mu|_A)|_B=\mu|_{A\cap B}$. A statement holds almost everywhere for $\mu|_A$ if and only if it holds
   for almost every point of $A$, that is, the points of $A$ for which it fails form a negligible set for $\mu$.
1. If $f\colon X\to Y$ is measurable and $C\subseteq Y$ is measurable, then $(f_{*}\mu)|_C=f_{*}(\mu|_{f^{-1}(C)})$.
1. If the sets $A_n$ are disjoint with union $A$, then $\mu|_A(B)=\sum_n\mu|_{A_n}(B)$.
1. If $X=\bigcup_nA_n$ and $\mu|_{A_n}=\nu|_{A_n}$ for every $n$, then $\mu=\nu$.
:::

:::{prf:proof}
(1) The sets $A\cap B_n$ are disjoint if the sets $B_n$ are, so $\mu|_A$ is a measure, and $(\mu|_A)|_B(C)=\mu(A\cap B\cap C)$. Let $D$ be
a subset of $X$. If $D\subseteq N$ with $\mu(A\cap N)=0$, then $D\cap A$ is contained in the null set $A\cap N$ of $\mu$. If
$D\cap A\subseteq N$ with $\mu(N)=0$, then $D$ is contained in $N\cup(X\setminus A)$, which is a null set of $\mu|_A$. (2) Both sides have
the value $\mu(f^{-1}(C)\cap f^{-1}(B))$ at $B$. (3) is the countable additivity of $\mu$. (4) The sets
$A'_n=A_n\setminus(A_1\cup\cdots\cup A_{n-1})$ are disjoint with union $X$, and $\mu|_{A'_n}=\nu|_{A'_n}$ by (1). So $\mu=\nu$ by (3).
:::

:::{prf:proposition} The subspace measure
:label: prop-subspace-measure

Let $(X,\mathcal{A},\mu)$ be a measure space, $S$ a subset of $X$, and $i\colon S\to X$ the inclusion.

1. $\mu_S$ is a measure on $(S,\mathcal{A}_S)$. If $S$ is measurable, it is the restriction of the function $\mu$ to the measurable
   subsets of $S$, and $i_{*}(\mu_S)=\mu|_S$.
1. If $H$ is a measurable hull of $S$, then $i_{*}(\mu_S)=\mu|_H$.
:::

:::{prf:proof}
(1) Let $B_1,B_2,\dots$ be a disjoint sequence in $\mathcal{A}_S$, and let $B_n=E_n\cap S$ with $E_n\in\mathcal{A}$. By
{prf:ref}`thm-measurable-hulls`(1) there is a measurable set $H\supseteq\bigcup_nB_n$ with $\mu(H)=\mu^*(\bigcup_nB_n)$. The sets

$$
H_n=(H\cap E_n)\setminus(E_1\cup\cdots\cup E_{n-1})
$$

are measurable and disjoint. For $m\neq n$ we have $B_n\cap E_m=B_n\cap S\cap E_m=B_n\cap B_m=\varnothing$, so $B_n\subseteq H_n$. Hence

$$
\sum_n\mu^*(B_n)\leq\sum_n\mu(H_n)\leq\mu(H)=\mu^*\Big(\bigcup_nB_n\Big),
$$

and the opposite inequality holds because $\mu^*$ is countably subadditive. If $S$ is measurable, the members of $\mathcal{A}_S$ are the
measurable subsets of $S$, on which $\mu^*$ and $\mu$ agree, and $i_{*}(\mu_S)(A)=\mu(A\cap S)$.

(2) For $A\in\mathcal{A}$ both sides have the value $\mu^*(A\cap S)=\mu(A\cap H)$.
:::

:::{prf:proposition} Sums and monotone limits of measures
:label: prop-sums-of-measures

Let $X$ be a measurable space.

1. If $(\mu_i)_{i\in I}$ is a family of measures on $X$, then $\mu(A)=\sum_{i\in I}\mu_i(A)$ defines a measure $\mu=\sum_i\mu_i$ on
   $X$. A measurable set is a null set of $\mu$ if and only if it is a null set of every $\mu_i$.
1. If $f\colon X\to Y$ is measurable and $A\subseteq X$ is measurable, then $f_{*}(\sum_i\mu_i)=\sum_if_{*}\mu_i$ and
   $(\sum_i\mu_i)|_A=\sum_i\mu_i|_A$.
1. If $\mu_1,\mu_2,\dots$ are measures on $X$ with $\mu_n(A)\leq\mu_{n+1}(A)$ for every $n$ and every measurable $A$, then
   $\mu(A)=\lim_n\mu_n(A)$ defines a measure on $X$.
1. If $\mu_1$ is finite and $\mu_n(A)\geq\mu_{n+1}(A)$ for every $n$ and every measurable $A$, then $\mu(A)=\lim_n\mu_n(A)$ defines a
   measure on $X$.
:::

:::{prf:proof}
(1) For a disjoint sequence $(A_n)$ both $\mu(\bigcup_nA_n)$ and $\sum_n\mu(A_n)$ are the sum of the family of the numbers $\mu_i(A_n)$
over all pairs $(i,n)$. A sum of elements of $[0,\infty]$ is $0$ if and only if all its terms are. (2) follows from the definitions.

(3) Let $A$ be the union of a disjoint sequence $(A_k)$. For every $m$ the sum $\sum_{k\leq m}\mu(A_k)$ is the limit, and the supremum, of
the sums $\sum_{k\leq m}\mu_n(A_k)$ over $n$. So $\sum_k\mu(A_k)$ is the supremum of these sums over $m$ and $n$, which is
$\sup_n\mu_n(A)=\mu(A)$.

(4) The function $\mu$ is a finite content on the $\sigma$-algebra of $X$. If a sequence $(A_k)$ of measurable sets decreases to the empty
set, then $\mu(A_k)\leq\mu_1(A_k)$, which tends to $0$. So $\mu$ is countably additive by {prf:ref}`thm-countably-additive-contents`.
:::

:::{prf:proposition} Measures on countable spaces
:label: prop-measures-on-countable-spaces

Let $X$ be a countable set with the $\sigma$-algebra of all its subsets.

1. For every measure $\mu$ on $X$ we have $\mu=\sum_{x\in X}\mu(\{x\})\delta_x$. So the measures on $X$ correspond to the functions
   $c\colon X\to[0,\infty]$, by $\mu=\sum_{x\in X}c(x)\delta_x$ and $c(x)=\mu(\{x\})$.
1. If $f\colon W\to X$ is a measurable map and $\mu$ is a measure on $W$, then $f_{*}\mu=\sum_{x\in X}\mu(f^{-1}(\{x\}))\delta_x$.
:::

:::{prf:proof}
(1) A subset $A$ of $X$ is the union of the countable disjoint family of the sets $\{x\}$ with $x\in A$, so
$\mu(A)=\sum_{x\in A}\mu(\{x\})=\sum_{x\in X}\mu(\{x\})\delta_x(A)$. Conversely, $\sum_xc(x)\delta_x$ is a measure by
{prf:ref}`prop-sums-of-measures`(1), with value $c(x)$ at $\{x\}$. (2) is (1) for the measure $f_{*}\mu$.
:::

:::{prf:definition} Absolute continuity of measures
:label: def-absolute-continuity

Let $\mu$ and $\nu$ be measures on a measurable space $X$. The measure $\nu$ is *absolutely continuous* with respect to $\mu$,
written $\nu\ll\mu$, if every null set of $\mu$ is a null set of $\nu$. The measures $\mu$ and $\nu$ are *equivalent* if $\nu\ll\mu$
and $\mu\ll\nu$, that is, if they have the same null sets.
:::

:::{prf:proposition} Rules for absolute continuity
:label: prop-absolute-continuity

Let $\mu$, $\nu$, and $\lambda$ be measures on a measurable space $X$.

1. $\nu\ll\mu$ if and only if every statement that holds almost everywhere for $\mu$ holds almost everywhere for $\nu$.
1. If $\lambda\ll\nu$ and $\nu\ll\mu$, then $\lambda\ll\mu$. If $\nu(A)\leq\mu(A)$ for every measurable $A$, then $\nu\ll\mu$; in
   particular $\mu|_A\ll\mu$. A sum $\sum_i\nu_i$ of measures is absolutely continuous with respect to $\mu$ if and only if every $\nu_i$
   is.
1. If $\nu\ll\mu$ and $f\colon X\to Y$ is measurable, then $f_{*}\nu\ll f_{*}\mu$.
1. Let $\nu$ be finite. Then $\nu\ll\mu$ if and only if for every $\varepsilon>0$ there is $\delta>0$ such that $\nu(A)<\varepsilon$
   for every measurable $A$ with $\mu(A)<\delta$.
:::

:::{prf:proof}
(1) If $\nu\ll\mu$, a negligible set for $\mu$ is contained in a null set of $\mu$, which is a null set of $\nu$. Conversely, if $N$ is a
null set of $\mu$, the statement $x\notin N$ holds almost everywhere for $\mu$, hence for $\nu$, so $\nu(N)=0$. (2) and (3) follow from
the definitions and from {prf:ref}`prop-sums-of-measures`(1).

(4) The condition implies that a null set $A$ of $\mu$ has $\nu(A)<\varepsilon$ for every $\varepsilon>0$. Conversely, suppose that the
condition fails for some $\varepsilon>0$. Then there are measurable sets $A_n$ with $\mu(A_n)<2^{-n}$ and $\nu(A_n)\geq\varepsilon$ for
$n\geq1$. Let $N=\bigcap_{m}\bigcup_{n\geq m}A_n$. By {prf:ref}`lem-finite-membership` we have $\mu(N)=0$. As $\nu$ is finite, it is
continuous from above, and $\nu(N)=\lim_m\nu(\bigcup_{n\geq m}A_n)\geq\varepsilon$. So $\nu$ is not absolutely continuous with respect to
$\mu$.
:::

:::{prf:theorem} The lattice of measures
:label: thm-lattice-of-measures

Order the measures on a measurable space $X$ by $\mu\leq\nu$ if $\mu(A)\leq\nu(A)$ for every measurable $A$.

1. Every family $(\mu_i)_{i\in I}$ of measures on $X$ with $I\neq\varnothing$ has a least upper bound $\bigvee_i\mu_i$ in this order.
   Its value at $A$ is the supremum of the sums $\mu_{i_1}(A_1)+\cdots+\mu_{i_n}(A_n)$ over all $i_1,\dots,i_n\in I$ and all finite
   disjoint families $A_1,\dots,A_n$ of measurable sets with union $A$. Every such family also has a greatest lower bound.
1. For two measures $\mu$ and $\nu$ and measurable $A$ the least upper bound and the greatest lower bound are
   \begin{align*}
   (\mu\vee\nu)(A)&=\sup\{\mu(B)+\nu(A\setminus B):B\subseteq A\text{ measurable}\},\\
   (\mu\wedge\nu)(A)&=\inf\{\mu(B)+\nu(A\setminus B):B\subseteq A\text{ measurable}\}.
   \end{align*}
:::

:::{prf:proof}
(1) Let $\lambda(A)$ be the supremum in the statement. Clearly $\lambda(\varnothing)=0$ and $\mu_i\leq\lambda$. If $\rho$ is a measure
with $\mu_i\leq\rho$ for every $i$, then $\mu_{i_1}(A_1)+\cdots+\mu_{i_n}(A_n)\leq\rho(A)$ for every sum in the definition, so
$\lambda\leq\rho$. It remains to see that $\lambda$ is countably additive. Let $A$ be the union of a disjoint sequence $(A^k)$ of
measurable sets. For a sum as in the definition of $\lambda(A)$,

$$
\sum_{j=1}^n\mu_{i_j}(A_j)=\sum_k\sum_{j=1}^n\mu_{i_j}(A_j\cap A^k)\leq\sum_k\lambda(A^k),
$$

so $\lambda(A)\leq\sum_k\lambda(A^k)$. For the opposite inequality let $m\geq1$ and take, for each $k\leq m$, a sum as in the definition
of $\lambda(A^k)$. These sums, together with the term $\mu_i(A\setminus(A^1\cup\cdots\cup A^m))$ for some $i\in I$, form a sum for $A$. So
$\sum_{k\leq m}\lambda(A^k)\leq\lambda(A)$ for every $m$.

The lower bounds of the family form a nonempty set, which contains the zero measure. Its least upper bound is at most every $\mu_i$, since
each $\mu_i$ is an upper bound of this set. So it is the greatest lower bound of the family.

(2) In a sum for $A$ with two measures the terms that belong to the same measure can be combined, which gives the formula for
$\mu\vee\nu$. Let $\kappa(A)$ be the infimum in the second formula. Taking $B=A$ and $B=\varnothing$ gives $\kappa\leq\mu$ and
$\kappa\leq\nu$. If $\rho$ is a measure with $\rho\leq\mu$ and $\rho\leq\nu$, then
$\rho(A)=\rho(B)+\rho(A\setminus B)\leq\mu(B)+\nu(A\setminus B)$, so $\rho\leq\kappa$. Again let $A$ be the union of a disjoint sequence
$(A^k)$. For measurable $B\subseteq A$,

$$
\mu(B)+\nu(A\setminus B)=\sum_k\big(\mu(B\cap A^k)+\nu(A^k\setminus B)\big)\geq\sum_k\kappa(A^k),
$$

so $\kappa(A)\geq\sum_k\kappa(A^k)$. For the opposite inequality we may assume that the sum is finite. Given $\varepsilon>0$, choose
measurable sets $B^k\subseteq A^k$ with $\mu(B^k)+\nu(A^k\setminus B^k)\leq\kappa(A^k)+\varepsilon/2^k$, and let $B=\bigcup_kB^k$. Then
$\kappa(A)\leq\mu(B)+\nu(A\setminus B)\leq\sum_k\kappa(A^k)+\varepsilon$. So $\kappa$ is a measure, and it is the greatest lower bound.
:::

:::{prf:definition} Quasi-measure-preserving maps
:label: def-quasi-measure-preserving

Let $(X,\mu)$ and $(Y,\nu)$ be measure spaces. A measurable map $f\colon X\to Y$ is *quasi-measure-preserving* if $f_{*}\mu\ll\nu$,
that is, if $\mu(f^{-1}(N))=0$ for every null set $N$ of $\nu$.
:::

A map with $f_{*}\mu=\nu$ is quasi-measure-preserving, and so is a composition of quasi-measure-preserving maps. If $f$ is
quasi-measure-preserving and two subsets of $Y$, or two maps on $Y$, are equal almost everywhere for $\nu$, then their preimages, or their
compositions with $f$, are equal almost everywhere for $\mu$.

:::{prf:theorem} Almost invariant sets
:label: thm-almost-invariant-sets

Let $(X,\mathcal{A},\mu)$ be a measure space and $f\colon X\to X$ a quasi-measure-preserving map. Let $A\in\mathcal{A}_\mu$ be a set such
that $f^{-1}(A)=A$ almost everywhere. Then there is a measurable set $B$ with $f^{-1}(B)=B$ that is equal to $A$ almost everywhere.
:::

:::{prf:proof}
By {prf:ref}`prop-negligible-sets`(5) there is a measurable set $A'$ equal to $A$ almost everywhere. Then
$f^{-1}(A')=f^{-1}(A)=A=A'$ almost everywhere, because $f$ is quasi-measure-preserving. So we may assume that $A$ is measurable. Let
$f^{-n}(A)$ be the preimage of $A$ under the $n$th iterate of $f$. If $f^{-n}(A)=A$ almost everywhere, then
$f^{-(n+1)}(A)=f^{-1}(f^{-n}(A))=f^{-1}(A)=A$ almost everywhere; so $f^{-n}(A)=A$ almost everywhere for every $n\geq0$. Let

$$
B=\bigcap_{m\geq0}\bigcup_{n\geq m}f^{-n}(A).
$$

Then $B$ is measurable, and $B=A$ almost everywhere by {prf:ref}`prop-negligible-sets`(4). A point $x$ belongs to $B$ if and only
if $f^n(x)\in A$ for infinitely many $n$. This holds for $x$ if and only if it holds for $f(x)$, so $f^{-1}(B)=B$.
:::

% history

The operations of this page are as old as the theory of measures on abstract sets, and most of them are used in the literature without
comment. Absolute continuity has the longest history. Vitali introduced it for functions of a real variable, and Nikodym, who credits him,
took the property in {prf:ref}`prop-absolute-continuity`(4) for integrals over sets as the reason to regard the measurable sets as
a metric space (p. 133 of {cite}`Nikodym1930`). For the theorem on densities ({prf:ref}`thm-radon-nikodym`), which describes the absolutely continuous measures, Kallenberg
names Radon, Daniell, and Nikodym as the authors of increasingly general forms (p. 854 of {cite}`Kallenberg2021`).

The text follows the books of Cohn {cite:p}`Cohn2013` and Kallenberg {cite:p}`Kallenberg2021`, and for the subspace measure on a set that need
not be measurable the treatise of Fremlin {cite:p}`Fremlin2003`. The measures on countable spaces are an example in the book of Billingsley,
for total mass one (Example 2.8 of {cite}`Billingsley1995`). Kallenberg states the existence of the least upper bound and the greatest lower
bound for two $\sigma$-finite measures, where he obtains them from the Hahn decomposition, and {prf:ref}`thm-almost-invariant-sets` for
a map that preserves a probability measure. The proofs given here need neither restriction.

% formalisation-note

The formalisation links on this page point to Mathlib. The operations are in the directory `Mathlib/MeasureTheory/Measure`:
image measures in `Map.lean`, restrictions in `Restrict.lean`, sums in `Sum.lean`, absolute continuity in
`AbsolutelyContinuous.lean`, the lattice of measures in `CompleteLattice.lean`, and quasi-measure-preserving maps in
`QuasiMeasurePreserving.lean` (all by Johannes Hölzl and Mario Carneiro); inverse images of measures, which give the subspace
measure, in `Comap.lean` (by Yury Kudryashov and Rémy Degenne); and point masses in `Dirac/Basic.lean` (by Johannes
Hölzl).
