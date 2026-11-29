(sec-weak-topologies)=
# Weak and weak\* topologies

The closed unit ball of an infinite-dimensional normed space is not compact
({prf:ref}`thm-riesz-compact-ball`). Weak topologies are the remedy: they
have fewer open sets and so more compact sets, and the unit ball of a dual
space is compact for the weak\* topology. This section collects their basic
properties; reflexivity and separability are taken up in
[](#sec-reflexivity) and [](#sec-separability).

:::{prf:definition} Weak topology
:label: def-weak-topology

The *weak topology* $\sigma(X,X^*)$ of a normed space $X$ is the coarsest
topology on $X$ for which every $f\in X^*$ is continuous. A neighbourhood base
of $x_0$ consists of the sets $\{x:|f_i(x-x_0)|<\varepsilon,\ i=1,\dots,k\}$
with $f_1,\dots,f_k\in X^*$ and $\varepsilon>0$
(Section 3.2, Definition, and Proposition 3.4 of {cite}`Brezis2011`; Examples 3.1.4(2) of {cite}`Davidson2025`). A sequence $(x_n)$ converges weakly
to $x$, written $x_n\rightharpoonup x$, if and only if $f(x_n)\to f(x)$ for every
$f\in X^*$ (Proposition 3.5(i) of {cite}`Brezis2011`).
:::

:::{prf:definition} Weak* topology
:label: def-weak-star-topology

The *weak\* topology* $\sigma(X^*,X)$ on the dual $X^*$ of a normed space
$X$ is the coarsest topology for which the evaluations $f\mapsto f(x)$, $x\in
X$, are continuous; a net $(f_\lambda)$ converges weak\* to $f$ if and only if
$f_\lambda(x)\to f(x)$ for every $x\in X$ (Section 3.4, Definition, and
Propositions 3.12 and 3.13(i) of {cite}`Brezis2011`; Definition 2.6.13 and
Remark 2.6.14 of {cite}`Davidson2025`). Since $X\subseteq X^{**}$, it is coarser than the
weak topology $\sigma(X^*,X^{**})$, and strictly so unless $X$ is reflexive
(Section 3.4, Remark 11 of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-weak-convergence

Let $X$ be a Banach space. The weak topology of $X$ and the weak\* topology of
$X^*$ are Hausdorff. If $x_n\rightharpoonup x$ in $X$, then $(x_n)$ is
bounded and $\|x\|\leq\liminf_n\|x_n\|$; if moreover $f_n\to f$ in norm in
$X^*$, then $f_n(x_n)\to f(x)$. Likewise, a weak\* convergent sequence
$f_n\to f$ in $X^*$ is bounded and $\|f\|\leq\liminf_n\|f_n\|$
(Propositions 3.3, 3.5, 3.11 and 3.13 of {cite}`Brezis2011`). In general one
cannot conclude that $f_n(x_n)\to f(x)$ when both sequences converge only
weakly (Section 3.4, Remark 9 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Boundedness follows from {prf:ref}`cor-weakly-bounded`. Passing to the limit
in $|f(x_n)|\leq\|f\|\,\|x_n\|$ and taking the supremum over $\|f\|\leq1$
gives $\|x\|\leq\liminf\|x_n\|$ by {prf:ref}`cor-norming-functionals`, and
$|f_n(x_n)-f(x)|\leq\|f_n-f\|\,\|x_n\|+|f(x_n-x)|$
(proof of Proposition 3.5 of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-weak-infinite-dimension

On a finite-dimensional space the weak and norm topologies coincide. If $X$ is
infinite-dimensional, every weak neighbourhood of a point contains a line
through it; the weak closure of the unit sphere is the closed unit ball, the open
unit ball is not weakly open, and the weak topology is not metrizable
(Proposition 3.6 and Section 3.2, Remarks 2 and 3 of {cite}`Brezis2011`).
:::

:::{prf:proposition} Weakly continuous functionals
:label: prop-weak-continuous-functionals

The linear functionals on a normed space $X$ that are continuous for
$\sigma(X,X^*)$ are exactly the elements of $X^*$. The linear functionals on
$X^*$ that are continuous for $\sigma(X^*,X)$ are exactly the evaluations at
points of $X$; consequently a weak\* closed hyperplane in $X^*$ has the form
$\{f:f(x_0)=\alpha\}$ with $x_0\in X$ (Proposition 3.14, Lemma 3.2 and
Corollary 3.15 of {cite}`Brezis2011`; Lemma 3.1.7 and
Corollary 3.1.8 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Mazur
:label: thm-mazur

A convex subset of a normed space is weakly closed if and only if it is norm
closed. Consequently, if $x_n\rightharpoonup x$, then some sequence of convex
combinations of the $x_n$ converges to $x$ in norm, and every norm-closed ball
of $X^*$ is weak\* closed (Theorem 3.7 and Corollary 3.8 of {cite}`Brezis2011`; Proposition 3.3.13 of {cite}`Davidson2025`).
:::

:::{prf:proof}
If $C$ is norm closed and convex and $x_0\notin C$, the second geometric form of
the Hahn–Banach theorem ({prf:ref}`thm-separation`) gives $f\in X^*$ and
$\alpha$ with $\operatorname{Re}f(x_0)<\alpha<\operatorname{Re}f(y)$ for all
$y\in C$; so $\{x:\operatorname{Re}f(x)<\alpha\}$ is a weak neighbourhood of
$x_0$ disjoint from $C$ (proof of Theorem 3.7 of {cite}`Brezis2011`). For the
second statement apply this to the norm closure of the convex hull of
$\{x_n\}$ (proof of Corollary 3.8 of {cite}`Brezis2011`). A closed ball of $X^*$ is an
intersection of the weak\* closed sets $\{f:|f(x)|\leq r\}$, $\|x\|\leq1$.
:::

:::{prf:proposition} Continuity of operators
:label: prop-weak-continuity-operators

Let $X$ and $Y$ be Banach spaces. A linear map $T\colon X\to Y$ is bounded if and
only if it is continuous for the weak topologies. The adjoint of $T\in B(X,Y)$ is
continuous for the weak\* topologies, and conversely every linear map $Y^*\to
X^*$ that is continuous for the weak\* topologies is the adjoint of some
$T\in B(X,Y)$ (Propositions 4.1.4 and 4.1.5 and
Theorem 4.1.2(6) of {cite}`Davidson2025`; Theorem 3.10 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Banach–Alaoglu
:label: thm-banach-alaoglu

The closed unit ball of the dual of a Banach space is weak\* compact
(Theorem 3.4.1 of {cite}`Davidson2025`; Theorem 3.16 of {cite}`Brezis2011`). Brezis
names it after Banach, Alaoglu and Bourbaki (Theorem 3.16 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Let $D=\prod_{x\in X}\{z\in\mathbb{F}:|z|\leq\|x\|\}$, which is compact by
Tychonoff's theorem. The map $f\mapsto(f(x))_{x\in X}$ is a homeomorphism of
the unit ball of $X^*$ with its weak\* topology onto its image in $D$, and the
image, the set of linear elements of $D$, is closed
(proof of Theorem 3.4.1 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Goldstine
:label: thm-goldstine

For a Banach space $X$, the image of the closed unit ball of $X$ in $X^{**}$ is
weak\* dense in the closed unit ball of $X^{**}$; in particular $X$ is weak\*
dense in $X^{**}$ (Theorem 3.3.14 of {cite}`Davidson2025`; Lemma 3.4 of {cite}`Brezis2011`).
:::

:::{prf:proof}
Let $A$ be the weak\* closure of the unit ball of $X$ in $X^{**}$; it is convex
and contained in the unit ball of $X^{**}$, which is weak\* closed by
{prf:ref}`thm-mazur`. If $\Phi$ is in that ball but not in $A$, separation
in the locally convex space $(X^{**},\sigma(X^{**},X^*))$
({prf:ref}`thm-separation`), whose continuous functionals are given by $X^*$
({prf:ref}`prop-weak-continuous-functionals`), yields $f\in X^*$ with
$\|f\|=\sup_{a\in A}\operatorname{Re}a(f)<\operatorname{Re}\Phi(f)\leq\|f\|$,
which is absurd (proof of Theorem 3.3.14 of {cite}`Davidson2025`).
:::

:::{prf:theorem} Krein–Šmulian
:label: thm-krein-smulian

Let $X$ be a Banach space and $K\subseteq X^*$ convex. Then $K$ is weak\* closed
if and only if $K\cap rB_{X^*}$ is weak\* closed for every $r>0$. In particular a
subspace of $X^*$ is weak\* closed if and only if its intersection with the
closed unit ball is weak\* closed, and an element of $X^{**}$ belongs to $X$ if
and only if it is weak\* continuous on the unit ball of $X^*$
(Theorem 3.6.2 and Corollaries 3.6.3 and 3.6.4 of {cite}`Davidson2025`; Theorem 3.33 of {cite}`Brezis2011`). If $X$ is separable, a convex subset of $X^*$
is weak\* closed as soon as it is weak\* sequentially closed
(Corollary 3.6.7 of {cite}`Davidson2025`). Brezis names the theorem after Banach,
Dieudonné, Krein and Šmulian (Theorem 3.33 of {cite}`Brezis2011`).
:::

:::{prf:proposition} Weak* closed subspaces
:label: prop-weak-star-closed-subspaces

Let $X$ be a Banach space and $Z\subseteq X^*$. The annihilator $Y^\perp$ of
any $Y\subseteq X$ is weak\* closed, and $(Z_\perp)^\perp$ is the weak\* closed
linear span of $Z$. Consequently every weak\* closed subspace $N$ of $X^*$ is
isometrically isomorphic to the dual of $X/N_\perp$, through
{prf:ref}`prop-subspace-quotient-duals`
(Lemma 2.6.15 and Corollary 2.6.17 of {cite}`Davidson2025`).
:::
