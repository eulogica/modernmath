(sec-hahn-banach)=
# The Hahn–Banach theorem

The Hahn–Banach theorem extends linear functionals dominated by a sublinear
function. In normed spaces it gives norm-preserving extensions of continuous
functionals, functionals that norm a given vector, the isometric embedding of a
space into its bidual, and the separation of convex sets by closed
hyperplanes. It is the reason why the dual space of a normed space is large
enough to recover the space.

:::{prf:theorem} Hahn–Banach theorem, analytic form
:label: thm-hahn-banach-sublinear

Let $E$ be a real vector space and $p\colon E\to\mathbb{R}$ *sublinear*,
that is, $p(\lambda x)=\lambda p(x)$ for $\lambda>0$ and
$p(x+y)\leq p(x)+p(y)$. If $G$ is a linear subspace of $E$ and $g\colon G\to
\mathbb{R}$ is linear with $g\leq p$ on $G$, then there is a linear functional
$f$ on $E$ extending $g$ with $f\leq p$ on $E$.
:::

:::{prf:proof}
By Zorn's lemma there is a maximal extension $(f,D)$ with $f\leq p$ on the
subspace $D$. If $x_0\notin D$, an extension to $D+\mathbb{R}x_0$ by
$f(x_0)=\alpha$ is dominated by $p$ exactly when
$\sup_{y\in D}(f(y)-p(y-x_0))\leq\alpha\leq\inf_{x\in D}(p(x+x_0)-f(x))$, and
such an $\alpha$ exists because $f(x)+f(y)\leq p(x+y)\leq p(x+x_0)+p(y-x_0)$.
So $D=E$.
:::

:::{prf:theorem} Hahn–Banach theorem
:label: thm-hahn-banach

Let $X$ be a normed space over $\mathbb{F}$ and $M$ a linear subspace. Every
continuous linear functional $g$ on $M$ has an extension $f\in X^*$ with
$\|f\|=\|g\|$.
:::

:::{prf:proof}
In the real case apply {prf:ref}`thm-hahn-banach-sublinear` with
$p(x)=\|g\|\,\|x\|$; then $\pm f(x)=f(\pm x)\leq\|g\|\,\|x\|$. In the complex
case extend $\operatorname{Re}g$ to a real linear functional $h$ on $X$ with
$\|h\|=\|\operatorname{Re}g\|\leq\|g\|$ and put $f(x)=h(x)-ih(ix)$. Then $f$
is complex linear, extends $g$, and if $f(x)=e^{i\theta}|f(x)|$, then
$|f(x)|=f(e^{-i\theta}x)=h(e^{-i\theta}x)\leq\|g\|\,\|x\|$.
:::

:::{prf:corollary} Norming functionals
:label: cor-norming-functionals

Let $X$ be a normed space. For every $x_0\in X$ there is $f\in X^*$ with
$\|f\|\leq1$ and $f(x_0)=\|x_0\|$; when $x_0\neq0$, one can choose $\|f\|=1$. Hence
$\|x\|=\max\{|f(x)|:f\in X^*,\ \|f\|\leq1\}$ for every $x\in X$, the maximum
being attained, and $X^*$ separates the points of $X$. On the other hand, the supremum
defining the norm of $f\in X^*$ need not be attained; see also {prf:ref}`thm-james`.
:::

:::{prf:proof}
For $x_0=0$ take $f=0$. If $x_0\neq0$, apply {prf:ref}`thm-hahn-banach` to the
functional $\lambda x_0\mapsto\lambda\|x_0\|$ on $\mathbb{F}x_0$, which has norm $1$.
:::

:::{prf:corollary}
:label: cor-distance-functional

If $M$ is a closed subspace of a Banach space $X$ and $x_0\in X\setminus M$,
there is $f\in X^*$ with $\|f\|=1$, $f|_M=0$, and
$f(x_0)=\operatorname{dist}(x_0,M)$.
:::

:::{prf:proof}
Take a norming functional $g$ on $X/M$ for $x_0+M$
({prf:ref}`cor-norming-functionals`) and put $f=g\circ Q$, where
$Q\colon X\to X/M$ is the quotient map; recall that
$\|x_0+M\|=\operatorname{dist}(x_0,M)$.
:::

:::{prf:definition} Bidual
:label: def-bidual

The *bidual* of a normed space $X$ is $X^{**}=(X^*)^*$. The
*canonical embedding* $J\colon X\to X^{**}$, $\langle Jx,f\rangle=f(x)$,
is a linear isometry, by {prf:ref}`cor-norming-functionals`. It is
customary to regard $X$ as a subspace of $X^{**}$ through $J$; when $J$ is onto,
$X$ is called reflexive (see also {prf:ref}`def-reflexive`).
:::

:::{prf:theorem} Hahn–Banach theorem, geometric forms
:label: thm-separation

Let $A$ and $B$ be disjoint non-empty convex subsets of a normed space $E$.

1. If $A$ or $B$ is open, there are $f\in E^*$, $f\neq0$, and
   $\alpha\in\mathbb{R}$ with $\operatorname{Re}f\leq\alpha$ on $A$ and
   $\operatorname{Re}f\geq\alpha$ on $B$.
1. If $A$ is closed and $B$ is compact, there are $f\in E^*$,
   $\alpha\in\mathbb{R}$, and $\varepsilon>0$ with
   $\operatorname{Re}f\leq\alpha-\varepsilon$ on $A$ and
   $\operatorname{Re}f\geq\alpha+\varepsilon$ on $B$.

For real $E$ the
real part is not needed. Both statements hold in every locally convex
topological vector space; see also {prf:ref}`thm-locally-convex-separation`.
Without further hypotheses two disjoint convex sets, even closed ones, need not
be separable by a closed hyperplane.
:::

:::{prf:proof}
For (1) one may assume $A$ open. Then $C=A-B$ is open and convex and
$0\notin C$. Translating $C$ to contain $0$ and applying
{prf:ref}`thm-hahn-banach-sublinear` to its gauge $p(x)=\inf\{\alpha>0:
\alpha^{-1}x\in C\}$ gives a functional that is negative on $C$, that is,
$f(a)<f(b)$ for $a\in A$ and $b\in B$. For (2), $A-B$ is closed and misses a
ball $B(0,r)$; separating this ball from $A-B$ by (1) gives the strict
inequalities.
:::

:::{prf:corollary} Density criterion
:label: cor-density-criterion

A linear subspace $F$ of a normed space $E$ is dense if and only if every
$f\in E^*$ that vanishes on $F$ is zero.
:::

:::{prf:definition} Annihilators
:label: def-annihilator

For a subset $Y$ of a Banach space $X$, the *annihilator* of $Y$ is
$Y^\perp=\{f\in X^*:f|_Y=0\}$, and for $Z\subseteq X^*$ the
*preannihilator* is $Z_\perp=\{x\in X:f(x)=0\text{ for all }f\in Z\}$.
:::

:::{prf:proposition}
:label: prop-annihilators

Let $X$ be a Banach space, $Y\subseteq X$, and $Z\subseteq X^*$. Then $Y^\perp$
and $Z_\perp$ are norm-closed subspaces of $X^*$ and $X$, and $(Y^\perp)_\perp$
is the closed linear span of $Y$. The subspace $(Z_\perp)^\perp$ contains
the closed linear span of $Z$ and may be strictly larger; it is the weak\* closed linear
span of $Z$ (see also {prf:ref}`prop-weak-star-closed-subspaces`).
:::

:::{prf:proof}
If $x$ is not in the closed linear span $M$ of $Y$, then
{prf:ref}`cor-distance-functional` gives $f\in M^\perp=Y^\perp$ with
$f(x)\neq0$, so $x\notin(Y^\perp)_\perp$; the other inclusion is clear.
:::

:::{prf:proposition} Duals of subspaces and quotients
:label: prop-subspace-quotient-duals

Let $M$ be a closed subspace of a Banach space $X$. Restriction of
functionals induces an isometric isomorphism $X^*/M^\perp\cong M^*$, and
composition with the quotient map $X\to X/M$ an isometric isomorphism
$(X/M)^*\cong M^\perp$.
:::

% history

The theorem grew out of systems of linear equations in spaces of functions. In 1910 F. Riesz
determined when a function in $L^p$, $p>1$, can have prescribed integrals against given
functions: a single constant must bound all finite linear combinations of the data
{cite:p}`Riesz1910`. Two years later Helly gave a new proof of the corresponding theorem of
Riesz for continuous functions, in which the functional is extended to one further function
after another {cite:p}`Helly1912`. In 1921 Helly treated systems of equations in spaces of
sequences whose norm comes from an arbitrary symmetric convex body {cite:p}`Helly1921`.

Hahn proved the extension theorem for real normed spaces in 1927, with the norm preserved
({prf:ref}`thm-hahn-banach`). The same paper introduced the dual space and the canonical map of
a space into its bidual, and called a space regular when this map is onto {cite:p}`Hahn1927`;
see Definitions 1.10.1 and 1.11.6 of {cite}`Megginson1998`. Banach found the extension theorem
again in 1929, with the same proof, and later acknowledged that Hahn had been the first (Section
1.9 of {cite}`Megginson1998`). Banach's first note also has the functional of
{prf:ref}`cor-distance-functional` and the density criterion of {prf:ref}`cor-density-criterion`
{cite:p}`Banach1929`. The second note states the theorem for a sublinear function, as in
{prf:ref}`thm-hahn-banach-sublinear` (p. 226 of {cite}`Banach1929II`), and shows that a subspace
of the dual that is closed in a suitable weak sense contains every functional that vanishes on
its preannihilator. The book of 1932 starts from the sublinear form (Chapter II, §2 of
{cite}`Banach1932`). Hahn and Banach considered real scalars only; the extension to complex
scalars was given in 1938 by Bohnenblust and Sobczyk {cite:p}`BohnenblustSobczyk1938` and,
independently, by Soukhomlinoff, who also treated spaces over the quaternions
{cite:p}`Soukhomlinoff1938`.

The geometric form of {prf:ref}`thm-separation` came a little later. Ascoli proved in 1932 that
in a separable normed space every boundary point of a convex body lies on a supporting
hyperplane {cite:p}`Ascoli1932`, and Mazur proved it for all normed spaces in 1933
{cite:p}`Mazur1933`. Answering a question of Mazur, Eidelheit separated in 1936 two convex
bodies without common interior points {cite:p}`Eidelheit1936`. Tukey showed in 1942 that it is
enough that one of the two sets is open, and found a line and a closed convex set in Hilbert
space that no closed hyperplane separates {cite:p}`Tukey1942`. For a compact and a closed set in
a locally convex space Megginson refers to Tukey and to Klee's paper of 1951 ({cite}`Klee1951`;
Theorem 2.2.28 of {cite}`Megginson1998`).

The text follows Chapters 1 and 11 of the book of Brezis {cite:p}`Brezis2011`, where the
analytic form is named after Helly, Hahn, and Banach, and Sections 2.6 and 3.3 of the book of
Davidson {cite:p}`Davidson2025`. Narici and Beckenstein tell the history of the theorem in a
survey {cite:p}`NariciBeckenstein1997`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Analysis/Convex/Cone/Extension.lean` (by Yury Kudryashov and Frédéric Dupuis);
`HahnBanach.lean` (by Yury Kudryashov and Heather Macbeth) and `DoubleDual.lean` (by Heather
Macbeth and Michał Świętek) of the directory `Mathlib/Analysis/Normed/Module`;
`Mathlib/Analysis/LocallyConvex/Separation.lean` (by Bhavik Mehta and Yaël Dillies);
`Mathlib/LinearAlgebra/SesquilinearForm/Orthogonal.lean` (by Moritz Doll, Christopher
Hoskin, and Martin Winter); and
`Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Basic.lean` (by Jan-David Salchow,
Sébastien Gouëzel, Jean Lo, Yury Kudryashov, and Frédéric Dupuis). The other links point to
Tau Ceti, to the files `TauCeti/Analysis/Normed/Module/Annihilator.lean`;
`TauCeti/Analysis/LocallyConvex/Bipolar.lean`;
`TauCeti/Analysis/LocallyConvex/WeakDual/Annihilator.lean`; and `Submodule.lean` and
`Quotient.lean` of the directory `TauCeti/Analysis/Normed/Module/Dual`. In both libraries
the annihilator of a subspace is formed with `Submodule.orthogonalBilin` and
`topDualPairing`, and it is a subspace of the dual space. The extension theorem for
sublinear functionals is stated for partially defined linear maps on a real vector space.
