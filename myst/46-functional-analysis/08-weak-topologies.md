(sec-weak-topologies)=
# Weak and weak\* topologies

The closed unit ball of an infinite-dimensional normed space is not compact
({prf:ref}`thm-riesz-compact-ball`). Weak topologies are the remedy: they have fewer open sets
and so more compact sets, and the unit ball of a dual space is compact for the weak\* topology.
This page collects their basic properties; reflexivity and separability are taken up in
[](#sec-reflexivity) and [](#sec-separability). The weak-star derived sets, the transfinite
iterates of the weak-star sequential closure, are the subject of
[](#sec-weak-star-derived-sets).

(sec-weak-convergence)=
## Weak convergence and weakly closed sets

:::{prf:definition} Weak topology
:label: def-weak-topology

The *weak topology* $\sigma(X,X^*)$ of a normed space $X$ is the coarsest
topology on $X$ for which every $f\in X^*$ is continuous. A neighbourhood base
of $x_0$ consists of the sets $\{x:|f_i(x-x_0)|<\varepsilon,\ i=1,\dots,k\}$
with $f_1,\dots,f_k\in X^*$ and $\varepsilon>0$. A sequence $(x_n)$ converges weakly
to $x$, written $x_n\rightharpoonup x$, if and only if $f(x_n)\to f(x)$ for every
$f\in X^*$.
:::

:::{prf:definition} Weak* topology
:label: def-weak-star-topology

The *weak\* topology* $\sigma(X^*,X)$ on the dual $X^*$ of a normed space
$X$ is the coarsest topology for which the evaluations $f\mapsto f(x)$, $x\in
X$, are continuous; a net $(f_\lambda)$ converges weak\* to $f$ if and only if
$f_\lambda(x)\to f(x)$ for every $x\in X$. Since $X\subseteq X^{**}$, it is coarser than the
weak topology $\sigma(X^*,X^{**})$, and strictly so unless $X$ is reflexive.
:::

:::{prf:proposition}
:label: prop-weak-convergence

Let $X$ be a Banach space. The weak topology of $X$ and the weak\* topology of
$X^*$ are Hausdorff. If $x_n\rightharpoonup x$ in $X$, then $(x_n)$ is
bounded and $\|x\|\leq\liminf_n\|x_n\|$; if moreover $f_n\to f$ in norm in
$X^*$, then $f_n(x_n)\to f(x)$. Likewise, a weak\* convergent sequence
$f_n\to f$ in $X^*$ is bounded and $\|f\|\leq\liminf_n\|f_n\|$. In general one
cannot conclude that $f_n(x_n)\to f(x)$ when both sequences converge only
weakly.
:::

:::{prf:proof}
Boundedness follows from {prf:ref}`cor-weakly-bounded`. Passing to the limit
in $|f(x_n)|\leq\|f\|\,\|x_n\|$ and taking the supremum over $\|f\|\leq1$
gives $\|x\|\leq\liminf\|x_n\|$ by {prf:ref}`cor-norming-functionals`, and
$|f_n(x_n)-f(x)|\leq\|f_n-f\|\,\|x_n\|+|f(x_n-x)|$.
:::

:::{prf:proposition}
:label: prop-weak-infinite-dimension

On a finite-dimensional space the weak and norm topologies coincide. If $X$ is
infinite-dimensional, every weak neighbourhood of a point contains a line
through it; the weak closure of the unit sphere is the closed unit ball, the open
unit ball is not weakly open, and the weak topology is not metrizable.
:::

:::{prf:proposition} Weakly continuous functionals
:label: prop-weak-continuous-functionals

The linear functionals on a normed space $X$ that are continuous for
$\sigma(X,X^*)$ are exactly the elements of $X^*$. The linear functionals on
$X^*$ that are continuous for $\sigma(X^*,X)$ are exactly the evaluations at
points of $X$; consequently a weak\* closed hyperplane in $X^*$ has the form
$\{f:f(x_0)=\alpha\}$ with $x_0\in X$.
:::

:::{prf:theorem} Mazur's theorem
:label: thm-mazur

A convex subset of a normed space is weakly closed if and only if it is norm
closed. Consequently, if $x_n\rightharpoonup x$, then some sequence of convex
combinations of the $x_n$ converges to $x$ in norm, and every norm-closed ball
of $X^*$ is weak\* closed.
:::

:::{prf:proof}
If $C$ is norm closed and convex and $x_0\notin C$, the second geometric form of
the Hahn–Banach theorem ({prf:ref}`thm-separation`) gives $f\in X^*$ and
$\alpha$ with $\operatorname{Re}f(x_0)<\alpha<\operatorname{Re}f(y)$ for all
$y\in C$; so $\{x:\operatorname{Re}f(x)<\alpha\}$ is a weak neighbourhood of
$x_0$ disjoint from $C$. For the
second statement apply this to the norm closure of the convex hull of
$\{x_n\}$. A closed ball of $X^*$ is an
intersection of the weak\* closed sets $\{f:|f(x)|\leq r\}$, $\|x\|\leq1$.
:::

:::{prf:proposition} Continuity of operators
:label: prop-weak-continuity-operators

Let $X$ and $Y$ be Banach spaces. A linear map $T\colon X\to Y$ is bounded if and
only if it is continuous for the weak topologies. The adjoint of $T\in B(X,Y)$ is
continuous for the weak\* topologies, and conversely every linear map $Y^*\to
X^*$ that is continuous for the weak\* topologies is the adjoint of some
$T\in B(X,Y)$.
:::

(sec-weak-star-unit-balls)=
## Unit balls in the weak* topology

:::{prf:theorem} Banach–Alaoglu theorem
:label: thm-banach-alaoglu

The closed unit ball of the dual of a Banach space is weak\* compact.
:::

:::{prf:proof}
Let $D=\prod_{x\in X}\{z\in\mathbb{F}:|z|\leq\|x\|\}$, which is compact by
Tychonoff's theorem. The map $f\mapsto(f(x))_{x\in X}$ is a homeomorphism of
the unit ball of $X^*$ with its weak\* topology onto its image in $D$, and the
image, the set of linear elements of $D$, is closed.
:::

:::{prf:theorem} Goldstine's theorem
:label: thm-goldstine

For a Banach space $X$, the image of the closed unit ball of $X$ in $X^{**}$ is
weak\* dense in the closed unit ball of $X^{**}$; in particular $X$ is weak\*
dense in $X^{**}$.
:::

:::{prf:proof}
Let $A$ be the weak\* closure of the unit ball of $X$ in $X^{**}$; it is convex
and contained in the unit ball of $X^{**}$, which is weak\* closed by
{prf:ref}`thm-mazur`. If $\Phi$ is in that ball but not in $A$, separation
in the locally convex space $(X^{**},\sigma(X^{**},X^*))$
({prf:ref}`thm-separation`), whose continuous functionals are given by $X^*$
({prf:ref}`prop-weak-continuous-functionals`), yields $f\in X^*$ with
$\|f\|=\sup_{a\in A}\operatorname{Re}a(f)<\operatorname{Re}\Phi(f)\leq\|f\|$,
which is absurd.
:::

:::{prf:theorem} Krein–Šmulian theorem
:label: thm-krein-smulian

Let $X$ be a Banach space and $K\subseteq X^*$ convex. Then $K$ is weak\* closed
if and only if $K\cap rB_{X^*}$ is weak\* closed for every $r>0$. In particular a
subspace of $X^*$ is weak\* closed if and only if its intersection with the
closed unit ball is weak\* closed, and an element of $X^{**}$ belongs to $X$ if
and only if it is weak\* continuous on the unit ball of $X^*$. If $X$ is separable, a convex subset of $X^*$
is weak\* closed as soon as it is weak\* sequentially closed.
:::

:::{prf:proposition} Weak* closed subspaces
:label: prop-weak-star-closed-subspaces

Let $X$ be a Banach space and $Z\subseteq X^*$. The annihilator $Y^\perp$ of
any $Y\subseteq X$ is weak\* closed, and $(Z_\perp)^\perp$ is the weak\* closed
linear span of $Z$. Consequently every weak\* closed subspace $N$ of $X^*$ is
isometrically isomorphic to the dual of $X/N_\perp$, through
{prf:ref}`prop-subspace-quotient-duals`.
:::

% history

Weak convergence of sequences was used by Hilbert in $\ell^2$ and by Riesz in the spaces $L^p$
and $\ell^p$ ({cite}`Hilbert1906`; {cite}`Riesz1910`; {cite}`Riesz1913`), and Banach's book of
1932 treats it in general Banach spaces, for elements and for functionals {cite:p}`Banach1932`.
Von Neumann introduced the weak topology on Hilbert space in 1929
{cite:p}`vonNeumann1929Algebra`. The weak topologies of arbitrary normed spaces were studied by
Bourbaki in 1938 and Alaoglu in 1940 (pp. 1702–1704 of {cite}`Bourbaki1938`; {cite}`Alaoglu1940`). Mazur proved
in 1933 that closed convex sets are weakly sequentially closed, by a method that also gives
{prf:ref}`thm-mazur` {cite:p}`Mazur1933`; see Theorem 2.5.16 of {cite}`Megginson1998`.

The compactness of the dual unit ball has a sequential form for separable spaces in Banach's
book (Chapter VIII, Theorem 3 of {cite}`Banach1932`). The general theorem was proved by Alaoglu
{cite:p}`Alaoglu1940`, and Brezis names it after Banach, Alaoglu, and Bourbaki
{cite:p}`Brezis2011`. Goldstine's theorem is from 1938 {cite:p}`Goldstine1938`. Banach proved
that a subspace of the dual of a separable space is weak\* closed as soon as it is weak\*
sequentially closed (p. 124 of {cite}`Banach1932`). Krein and Šmulian proved the criterion by
balls for convex sets in 1940 {cite:p}`KreinSmulian1940`. Dieudonné gave it for subspaces in a
general study of duality in 1942 (Theorem 23, p. 129 of {cite}`Dieudonne1942Duality`), and in 1950 studied the bounded
weak\* topology, which leads to another proof {cite:p}`Dieudonne1950`. Brezis names the theorem
after all four authors.

The page follows the books of Brezis {cite:p}`Brezis2011` and Davidson {cite:p}`Davidson2025`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean` (by Kalle Kytölä and Moritz Doll);
`Mathlib/Analysis/Normed/Module/WeakDual.lean` (by Kalle Kytölä, Yury Kudryashov, and Michał
Świętek); and `WeakDual.lean` (by Moritz Doll) and `WeakSpace.lean` (by Jireh Loreaux) of
the directory `Mathlib/Analysis/LocallyConvex`. The other links point to Tau Ceti, to the
files `TauCeti/Analysis/LocallyConvex/StrongOperatorTopology/Basic.lean`; `Bounded.lean`,
`FiniteDimensional.lean`, and `Sphere.lean` of the directory
`TauCeti/Analysis/Normed/Module/WeakSpace`;
`TauCeti/Analysis/LocallyConvex/WeakSpace/Norm.lean`;
`TauCeti/Topology/Algebra/Module/WeakSpace/Basic.lean`;
`TauCeti/Analysis/LocallyConvex/Mazur.lean`; `Basic.lean` and `Annihilator.lean` of the
directory `TauCeti/Analysis/LocallyConvex/WeakDual`; and `Goldstine.lean`,
`KreinSmulian.lean`, and `Quotient.lean` of the directory
`TauCeti/Analysis/Normed/Module/Dual`. In both libraries the weak topology of $X$ is the
topology of a second type, `WeakSpace`, with the same elements, and the weak\* topology of
the dual is that of the type `WeakDual`.
