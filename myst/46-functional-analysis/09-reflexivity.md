---
description: "Reflexive Banach spaces, with examples and counterexamples, weak compactness of the unit ball and of convex hulls, sequential compactness, and functionals that attain their norm."
---

(sec-reflexivity)=
# Reflexivity and weak compactness

A Banach space is reflexive when it is its own bidual through the canonical embedding. Reflexivity is the same as weak compactness of the
closed unit ball, and the Eberlein–Šmulian theorem and James's theorem describe weak compactness by sequences and by norm-attaining
functionals. By the Bishop–Phelps theorem the norm-attaining functionals are dense in the dual of every Banach space, reflexive or not.

:::{prf:definition} Reflexive space
:label: def-reflexive

A Banach space $X$ is *reflexive* if the canonical embedding
$J\colon X\to X^{**}$ is surjective. It is
essential to use $J$ here: there is a non-reflexive Banach space
that is isometrically isomorphic to its bidual; see also
{prf:ref}`ex-james-space`.
:::

:::{prf:example}
:label: ex-reflexive-spaces

Finite-dimensional spaces and Hilbert spaces are reflexive, and so are $L^p$
and $\ell^p$ for $1<p<\infty$. The spaces $\ell^1$, $\ell^\infty$, $c$, and
$c_0$ are not reflexive; neither are
$L^1$ and $L^\infty$, except for measure spaces consisting of finitely many
atoms, nor $C(K)$ for an
infinite compact metric space $K$.
:::

:::{prf:theorem} Kakutani's theorem
:label: thm-kakutani

A Banach space is reflexive if and only if its closed unit ball is weakly
compact. Consequently, in a reflexive space every bounded, closed, and convex
set is weakly compact.
:::

:::{prf:proof}
If $X$ is reflexive, $J$ maps $B_X$ homeomorphically, for the weak topology and the weak* topology of $X^{**}$, onto $B_{X^{**}}$, which is
weak* compact by {prf:ref}`thm-banach-alaoglu`. Conversely, if $B_X$ is weakly compact, then $J(B_X)$ is weak* compact, hence weak* closed,
and weak* dense in $B_{X^{**}}$ by {prf:ref}`thm-goldstine`. For the last statement use {prf:ref}`thm-mazur`.
:::

:::{prf:proposition}
:label: prop-reflexive-permanence

Closed subspaces and quotients of a reflexive space are reflexive, a Banach
space is reflexive if and only if its dual is, and reflexivity is preserved
under passing to an equivalent norm, so it is invariant under isomorphism.
:::

:::{prf:theorem} Eberlein–Šmulian theorem
:label: thm-eberlein-smulian

For a subset $A$ of a Banach space $X$ the following are equivalent: the weak
closure of $A$ is weakly compact; every sequence in $A$ has a subsequence
converging weakly in $X$; every countably infinite subset of $A$ has a weak
cluster point in $X$. In particular, $X$ is reflexive
if and only if every bounded sequence in $X$ has a weakly convergent
subsequence.
:::

:::{prf:theorem} Krein–Šmulian weak compactness theorem
:label: thm-krein-smulian-weak

The closed convex hull of a weakly compact subset of a Banach space is weakly
compact.
:::

:::{prf:theorem} James's theorem
:label: thm-james

Let $X$ be a real Banach space. A weakly closed subset $S$ of $X$ is weakly
compact if and only if every continuous linear functional on $X$ attains its
supremum on $S$. In
particular, $X$ is reflexive if and only if every $f\in X^*$ attains its norm on
the closed unit ball.
:::

The second statement follows from the first applied to the unit ball, by
{prf:ref}`thm-kakutani`. For complex scalars one applies the theorem to the underlying real
space, whose continuous linear functionals are the real parts of the elements of $X^*$.

:::{prf:theorem} Bishop–Phelps theorem
:label: thm-bishop-phelps

Let $X\neq\{0\}$ be a real or complex Banach space. For every $f\in X^*$ and every $\varepsilon>0$ there are $g\in X^*$ and $x\in X$ with

$$
\|x\|=1,\qquad g(x)=\|g\|,\qquad\text{and}\qquad\|f-g\|\leq\varepsilon.
$$

In other words, the functionals that attain their norm on the closed unit ball of $X$ are norm dense in $X^*$.
:::

:::{prf:proof}
*Real scalars.* If $f=0$, take $g=0$ and any unit vector $x$. If $f\neq0$, we may divide $f$ and $\varepsilon$ by $\|f\|$ and assume that
$\|f\|=1$. Choose $\delta$ with $0<\delta<1$ and $\delta\leq\varepsilon$, let $B$ be the closed unit ball of $X$, and put

$$
D(x)=\{y\in B:f(y-x)\geq\delta\|y-x\|\}\qquad\text{for }x\in B.
$$

This set is closed and contains $x$. If $y\in D(x)$ and $z\in D(y)$, then
$f(z-x)=f(z-y)+f(y-x)\geq\delta\|z-y\|+\delta\|y-x\|\geq\delta\|z-x\|$. So $D(y)\subseteq D(x)$ for every $y\in D(x)$.

We first find $x\in B$ with $D(x)=\{x\}$. Put $x_1=0$. If $x_k$ is given, choose $x_{k+1}\in D(x_k)$ with
$f(x_{k+1})\geq\sup_{D(x_k)}f-2^{-k}$; this supremum is at most $1$. Then $D(x_{k+1})\subseteq D(x_k)$, and every $y\in D(x_{k+1})$
satisfies

$$
\delta\|y-x_{k+1}\|\leq f(y)-f(x_{k+1})\leq2^{-k}.
$$ (eq-bishop-phelps-diameter)

For $m>k$ we have $x_m\in D(x_m)\subseteq D(x_{k+1})$. So $(x_k)$ is a Cauchy sequence by {eq}`eq-bishop-phelps-diameter`, and it converges
to a point $x\in B$, because $X$ is complete. The closed set $D(x_k)$ contains $x_m$ for all $m\geq k$, and hence it contains $x$. Therefore
$D(x)\subseteq D(x_k)$ for every $k$. If $y\in D(x)$, then $\|y-x_{k+1}\|\leq2^{-k}/\delta$ for every $k$ by
{eq}`eq-bishop-phelps-diameter`, and so $y=\lim_kx_k=x$.

In the real normed space $X\times\mathbb{R}$ with the norm $\|(v,t)\|=\|v\|+|t|$ consider the sets

$$
K_1=\{(s(y-x),sf(y-x)):s\geq0,\ y\in B\}\qquad\text{and}\qquad K_2=\{(v,t):t>\delta\|v\|\}.
$$

The set $K_2$ is open and convex. The set $K_1$ is closed under multiplication by numbers $r\geq0$. It is also closed under sums, since
$s(y-x)+s'(y'-x)=(s+s')(y''-x)$ with $y''=(sy+s'y')/(s+s')\in B$ if $s+s'>0$. So $K_1$ is convex. If $(s(y-x),sf(y-x))$ belongs to $K_2$,
then $s>0$ and $f(y-x)>\delta\|y-x\|$. Hence $y\in D(x)$, so $y=x$ and $0>0$, a contradiction. So $K_1$ and $K_2$ are disjoint, and by
{prf:ref}`thm-separation`(1) there are a continuous linear functional $\Phi\neq0$ on $X\times\mathbb{R}$ and $\alpha\in\mathbb{R}$ with
$\Phi\leq\alpha$ on $K_1$ and $\Phi\geq\alpha$ on $K_2$. Since $(0,0)\in K_1$, $\alpha\geq0$. Since $(0,t)\in K_2$ for all $t>0$, we get
$t\,\Phi(0,1)\geq\alpha$ for all $t>0$, and so $\alpha\leq0$ and $c=\Phi(0,1)\geq0$. Thus $\alpha=0$. If $c$ were $0$, then
$\Phi(v,0)=\Phi(v,\delta\|v\|+1)\geq0$ for every $v\in X$, also for $-v$ in place of $v$, and $\Phi$ would be $0$. So $c>0$, and after
division by $c$ we may assume that $c=1$. Then $\Phi(v,t)=t-u(v)$ with $u\in X^*$. For $t>\delta\|v\|$ we have $u(v)\leq t$, and so
$u(v)\leq\delta\|v\|$ for all $v\in X$, that is, $\|u\|\leq\delta$.

Put $g=f-u$. Then $\|f-g\|\leq\delta\leq\varepsilon$. On the elements of $K_1$ with $s=1$ the inequality $\Phi\leq0$ says that $g(y)\leq
g(x)$ for all $y\in B$. Hence $g(x)=\|g\|$. Moreover $\|g\|\geq1-\delta>0$, and $\|g\|=g(x)\leq\|g\|\|x\|$ gives $\|x\|=1$.

*Complex scalars.* For a continuous real linear functional $h\colon X\to\mathbb{R}$ put $h_{\mathbb{C}}(y)=h(y)-ih(iy)$. Since
$h_{\mathbb{C}}(iy)=h(iy)+ih(y)=ih_{\mathbb{C}}(y)$, this is a complex linear functional with real part $h$. If $|\lambda|=1$ and $\lambda
h_{\mathbb{C}}(y)=|h_{\mathbb{C}}(y)|$, then $|h_{\mathbb{C}}(y)|=h_{\mathbb{C}}(\lambda y)=h(\lambda y)\leq\|h\|\|y\|$. Since also
$|h(y)|\leq|h_{\mathbb{C}}(y)|$, we have $\|h_{\mathbb{C}}\|=\|h\|$. Every $f\in X^*$ is $h_{\mathbb{C}}$ for $h=\operatorname{Re}f$,
because $\operatorname{Re}f(iy)=-\operatorname{Im}f(y)$. By the first part, applied to $X$ as a real Banach space, there are a continuous
real linear functional $h$ and $x\in X$ with $\|x\|=1$, $h(x)=\|h\|$, and $\|\operatorname{Re}f-h\|\leq\varepsilon$. Put $g=h_{\mathbb{C}}$.
Then $\|f-g\|=\|(\operatorname{Re}f-h)_{\mathbb{C}}\|\leq\varepsilon$. Finally $\operatorname{Re}g(x)=h(x)=\|g\|\geq|g(x)|$, and so
$g(x)=\|g\|$.
:::

For example, the dual of $c_0$ is $\ell^1$ ({prf:ref}`thm-sequence-space-duals`), and the functional $x\mapsto\sum_na_nx_n$ given by
$a\in\ell^1$ attains its norm $\sum_n|a_n|$ on the closed unit ball if and only if only finitely many of the $a_n$ are different from $0$.
Indeed, if $\|x\|\leq1$ and $|\sum_na_nx_n|=\sum_n|a_n|$, then $|x_n|=1$ whenever $a_n\neq0$, while $x_n\to0$. Conversely, if $a$ has finite
support, take $x_n=\overline{a_n}/|a_n|$ for $a_n\neq0$ and $x_n=0$ for the other $n$. The sequences of finite support are dense in
$\ell^1$, as the theorem requires, but they are not the whole dual. By {prf:ref}`thm-james` every real Banach space that is not reflexive
has functionals that do not attain their norm.

% history

Hahn introduced the spaces that are equal to their bidual in 1927, under the name of regular spaces {cite:p}`Hahn1927`. The name reflexive
is due to Lorch and dates from 1939 {cite:p}`Lorch1939`. Pettis proved in 1938 that a Banach space is reflexive if and only if its dual is
{cite:p}`Pettis1938Regular`. James showed in 1951 that a Banach space may be isometric with its bidual without being reflexive
{cite:p}`James1951`; see also (Section 3.5, Remark 14 of {cite}`Brezis2011`).

For separable spaces a characterisation of reflexivity by weakly convergent sequences is in
Banach's book of 1932 {cite:p}`Banach1932`. Kakutani studied reflexivity by means of the weak
topology in 1939 {cite:p}`Kakutani1939Weak`, and stated in 1940 that reflexivity is the same as
weak compactness of the unit ball {cite:p}`Kakutani1940`. Brezis attaches Kakutani's name to
this theorem.

Šmulian proved in 1940 that weak compactness gives weakly convergent subsequences {cite:p}`Smulian1940Linear`. Eberlein proved the converse
in 1947: a weakly closed subset of a Banach space is weakly compact if and only if each of its infinite subsets has a weak limit point, and
a Banach space is reflexive if and only if each infinite subset of its unit ball has a weak limit point (Section 2, Theorem and Corollary of
{cite}`Eberlein1947`). Eberlein notes that the latter property implies weak sequential compactness, and refers to Šmulian for this (Section
2 of {cite}`Eberlein1947`). Grothendieck extended the theorem to function spaces and locally convex spaces in 1952
{cite:p}`Grothendieck1952`, and Davidson names it after all three {cite:p}`Davidson2025`. The theorem on the closed convex hull was proved
by Krein in 1937 for separable spaces {cite:p}`Krein1937`, and by Krein and Šmulian in general in 1940 {cite:p}`KreinSmulian1940`; see
(Sections 2.8 and 2.9 of {cite}`Megginson1998`) for these credits.

James proved in 1957 that a separable Banach space is reflexive when every continuous linear functional attains its norm on the unit ball
{cite:p}`James1957`, and in 1964 removed the separability {cite:p}`James1964Reflexivity`. Klee had conjectured in 1962 that the same
criterion holds for weakly closed sets {cite:p}`Klee1962`. James proved this in another paper of 1964, the source of {prf:ref}`thm-james`,
and describes the earlier steps there (introduction of {cite}`James1964WeaklyCompact`).

Bishop and Phelps call a normed space subreflexive if the functionals that attain their norm are dense in its dual. They state that some
incomplete normed spaces have this property and others do not, with a reference to an earlier paper of Phelps. In the paper of 1961 they
prove that every Banach space has it (p. 97 of {cite}`BishopPhelps1961`). They treat real spaces, pass to complex spaces by real parts, and
use Zorn's lemma to find a maximal element for a partial order on a part of the unit ball. A remark added in proof extends the theorem to
functionals that attain their supremum on a bounded closed convex set, and answers a question of Klee (p. 98 of {cite}`BishopPhelps1961`).
In Phelps's book a sequence replaces Zorn's lemma (Lemma 3.12, pp. 44–45 of {cite}`Phelps1993`). The proof on this page, with a sequence and
the separation of two cones, follows the one that Lupini gives for positive functionals on Banach lattices, in a preprint of 2026 that has
not been refereed (proof of Theorem 8.1 of {cite}`LupiniAbsoluteSums2026`).

The other results follow the books of Brezis {cite:p}`Brezis2011` and Davidson.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file `Mathlib/Analysis/Normed/Module/DoubleDual.lean` (by Heather Macbeth and
Michał Swiętek). The other links point to Tau Ceti, to the files `Basic.lean`, `WeakCompact.lean`, `Submodule.lean`, and
`NormAttaining.lean` of the directory `TauCeti/Analysis/Normed/Module/Dual/Reflexive`; `TauCeti/Analysis/Convex/Uniform/Basic.lean`;
`TauCeti/MeasureTheory/Function/Lp/UniformConvex.lean`; `TauCeti/Analysis/Normed/Lp/Reflexive.lean`;
`TauCeti/Topology/ContinuousMap/ZeroAtInfty/Reflexive.lean`; `TauCeti/Analysis/Normed/Module/WeakSpace/EberleinSmulian.lean`; and, for the
Bishop–Phelps theorem, `TauCeti/Analysis/Normed/Module/Dual/BishopPhelps.lean`. Neither library has a name for reflexive spaces; the
declarations of Tau Ceti state that the map `NormedSpace.inclusionInDoubleDual` is surjective. James's theorem is there for separable spaces
only, and {prf:ref}`thm-krein-smulian-weak` was not found in either library.
