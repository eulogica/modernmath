(sec-hahn-banach)=
# The Hahn–Banach theorem

The Hahn–Banach theorem extends linear functionals dominated by a sublinear
function. In normed spaces it gives norm-preserving extensions of continuous
functionals, functionals that norm a given vector, the isometric embedding of a
space into its bidual, and the separation of convex sets by closed
hyperplanes. It is the reason why the dual space of a normed space is large
enough to recover the space.

:::{prf:theorem} Hahn–Banach, analytic form
:label: thm-hahn-banach-sublinear

Let $E$ be a real vector space and $p\colon E\to\mathbb{R}$ *sublinear*,
that is, $p(\lambda x)=\lambda p(x)$ for $\lambda>0$ and
$p(x+y)\leq p(x)+p(y)$. If $G$ is a linear subspace of $E$ and $g\colon G\to
\mathbb{R}$ is linear with $g\leq p$ on $G$, then there is a linear functional
$f$ on $E$ extending $g$ with $f\leq p$ on $E$
(Theorem 1.1 of {cite}`Brezis2011`; Definition 2.6.3 and
Theorem 2.6.5 of {cite}`Davidson2025`). Brezis names the theorem after Helly, Hahn and
Banach (Theorem 1.1 of {cite}`Brezis2011`).
:::

:::{prf:proof}
By Zorn's lemma there is a maximal extension $(f,D)$ with $f\leq p$ on the
subspace $D$. If $x_0\notin D$, an extension to $D+\mathbb{R}x_0$ by
$f(x_0)=\alpha$ is dominated by $p$ exactly when
$\sup_{y\in D}(f(y)-p(y-x_0))\leq\alpha\leq\inf_{x\in D}(p(x+x_0)-f(x))$, and
such an $\alpha$ exists because $f(x)+f(y)\leq p(x+y)\leq p(x+x_0)+p(y-x_0)$.
So $D=E$ (proof of Theorem 1.1 of {cite}`Brezis2011`).
:::

:::{prf:theorem} Hahn–Banach
:label: thm-hahn-banach

Let $X$ be a normed space over $\mathbb{F}$ and $M$ a linear subspace. Every
continuous linear functional $g$ on $M$ has an extension $f\in X^*$ with
$\|f\|=\|g\|$ (Theorem 2.6.6 of {cite}`Davidson2025`; Corollary 1.2 and Proposition 11.23 of {cite}`Brezis2011`).
:::

:::{prf:proof}
In the real case apply {prf:ref}`thm-hahn-banach-sublinear` with
$p(x)=\|g\|\,\|x\|$; then $\pm f(x)=f(\pm x)\leq\|g\|\,\|x\|$. In the complex
case extend $\operatorname{Re}g$ to a real linear functional $h$ on $X$ with
$\|h\|=\|\operatorname{Re}g\|\leq\|g\|$ and put $f(x)=h(x)-ih(ix)$. Then $f$
is complex linear, extends $g$, and if $f(x)=e^{i\theta}|f(x)|$, then
$|f(x)|=f(e^{-i\theta}x)=h(e^{-i\theta}x)\leq\|g\|\,\|x\|$
(proof of Theorem 2.6.6 of {cite}`Davidson2025`).
:::

:::{prf:corollary} Norming functionals
:label: cor-norming-functionals

Let $X$ be a normed space. For every $x_0\in X$ there is $f\in X^*$ with
$\|f\|\leq1$ and $f(x_0)=\|x_0\|$; when $x_0\neq0$, one can choose $\|f\|=1$. Hence
$\|x\|=\max\{|f(x)|:f\in X^*,\ \|f\|\leq1\}$ for every $x\in X$, the maximum
being attained, and $X^*$ separates the points of $X$
(Corollaries 2.6.7 and 2.6.8 of {cite}`Davidson2025`; Corollaries 1.3 and 1.4 of {cite}`Brezis2011`). On the other hand, the supremum
defining the norm of $f\in X^*$ need not be attained
(Section 1.1, Remark 3 of {cite}`Brezis2011`); see also {prf:ref}`thm-james`.
:::

:::{prf:proof}
For $x_0=0$ take $f=0$. If $x_0\neq0$, apply {prf:ref}`thm-hahn-banach` to the
functional $\lambda x_0\mapsto\lambda\|x_0\|$ on $\mathbb{F}x_0$, which has norm $1$
(proof of Corollary 2.6.7 of {cite}`Davidson2025`).
:::

:::{prf:corollary}
:label: cor-distance-functional

If $M$ is a closed subspace of a Banach space $X$ and $x_0\in X\setminus M$,
there is $f\in X^*$ with $\|f\|=1$, $f|_M=0$ and
$f(x_0)=\operatorname{dist}(x_0,M)$ (Corollary 2.6.12 of {cite}`Davidson2025`).
:::

:::{prf:proof}
Take a norming functional $g$ on $X/M$ for $x_0+M$
({prf:ref}`cor-norming-functionals`) and put $f=g\circ Q$, where
$Q\colon X\to X/M$ is the quotient map; recall that
$\|x_0+M\|=\operatorname{dist}(x_0,M)$ (proof of
Corollary 2.6.12 of {cite}`Davidson2025`).
:::

:::{prf:definition} Bidual
:label: def-bidual

The *bidual* of a normed space $X$ is $X^{**}=(X^*)^*$. The
*canonical embedding* $J\colon X\to X^{**}$, $\langle Jx,f\rangle=f(x)$,
is a linear isometry, by {prf:ref}`cor-norming-functionals`
(Section 1.3 of {cite}`Brezis2011`; Corollary 2.6.9 of {cite}`Davidson2025`). It is
customary to regard $X$ as a subspace of $X^{**}$ through $J$; when $J$ is onto,
$X$ is called reflexive (see also {prf:ref}`def-reflexive`).
:::

:::{prf:theorem} Hahn–Banach, geometric forms
:label: thm-separation

Let $A$ and $B$ be disjoint non-empty convex subsets of a normed space $E$.

1. If $A$ or $B$ is open, there are $f\in E^*$, $f\neq0$, and
   $\alpha\in\mathbb{R}$ with $\operatorname{Re}f\leq\alpha$ on $A$ and
   $\operatorname{Re}f\geq\alpha$ on $B$.
1. If $A$ is closed and $B$ is compact, there are $f\in E^*$,
   $\alpha\in\mathbb{R}$ and $\varepsilon>0$ with
   $\operatorname{Re}f\leq\alpha-\varepsilon$ on $A$ and
   $\operatorname{Re}f\geq\alpha+\varepsilon$ on $B$.

(Theorems 1.6 and 1.7, Proposition 11.24 of {cite}`Brezis2011`). For real $E$ the
real part is not needed. Both statements hold in every locally convex
topological vector space (Theorem 3.3.6 and Corollary 3.3.9 of {cite}`Davidson2025`); see also
{prf:ref}`thm-locally-convex-separation`. Without further hypotheses two disjoint convex sets, even closed ones, need not
be separable by a closed hyperplane (Section 1.2, Remark 4 of {cite}`Brezis2011`).
:::

:::{prf:proof}
For (1) one may assume $A$ open. Then $C=A-B$ is open and convex and
$0\notin C$. Translating $C$ to contain $0$ and applying
{prf:ref}`thm-hahn-banach-sublinear` to its gauge $p(x)=\inf\{\alpha>0:
\alpha^{-1}x\in C\}$ gives a functional that is negative on $C$, that is,
$f(a)<f(b)$ for $a\in A$ and $b\in B$. For (2), $A-B$ is closed and misses a
ball $B(0,r)$; separating this ball from $A-B$ by (1) gives the strict
inequalities (Lemmas 1.2, 1.3 and proofs of Theorems 1.6
and 1.7 of {cite}`Brezis2011`).
:::

:::{prf:corollary} Density criterion
:label: cor-density-criterion

A linear subspace $F$ of a normed space $E$ is dense if and only if every
$f\in E^*$ that vanishes on $F$ is zero (Corollary 1.8 and
Remark 5 of {cite}`Brezis2011`).
:::

:::{prf:definition} Annihilators
:label: def-annihilator

For a subset $Y$ of a Banach space $X$, the *annihilator* of $Y$ is
$Y^\perp=\{f\in X^*:f|_Y=0\}$, and for $Z\subseteq X^*$ the
*preannihilator* is $Z_\perp=\{x\in X:f(x)=0\text{ for all }f\in Z\}$
(Definition 2.6.13 of {cite}`Davidson2025`; Section 1.3 of {cite}`Brezis2011`).
:::

:::{prf:proposition}
:label: prop-annihilators

Let $X$ be a Banach space, $Y\subseteq X$ and $Z\subseteq X^*$. Then $Y^\perp$
and $Z_\perp$ are norm-closed subspaces of $X^*$ and $X$, and $(Y^\perp)_\perp$
is the closed linear span of $Y$ (Lemma 2.6.15 of {cite}`Davidson2025`; Proposition 1.9 of {cite}`Brezis2011`). The subspace $(Z_\perp)^\perp$ contains
the closed linear span of $Z$ and may be strictly larger
(Proposition 1.9 and Remark 6 of {cite}`Brezis2011`); it is the weak\* closed linear
span of $Z$ (see also {prf:ref}`prop-weak-star-closed-subspaces`).
:::

:::{prf:proof}
If $x$ is not in the closed linear span $M$ of $Y$, then
{prf:ref}`cor-distance-functional` gives $f\in M^\perp=Y^\perp$ with
$f(x)\neq0$, so $x\notin(Y^\perp)_\perp$; the other inclusion is clear
(proof of Lemma 2.6.15 of {cite}`Davidson2025`).
:::

:::{prf:proposition} Duals of subspaces and quotients
:label: prop-subspace-quotient-duals

Let $M$ be a closed subspace of a Banach space $X$. Restriction of
functionals induces an isometric isomorphism $X^*/M^\perp\cong M^*$, and
composition with the quotient map $X\to X/M$ an isometric isomorphism
$(X/M)^*\cong M^\perp$ (Proposition 2.6.16 of {cite}`Davidson2025`; Propositions 11.9 and 11.10 of {cite}`Brezis2011`).
:::
