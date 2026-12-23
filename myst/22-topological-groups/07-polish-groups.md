---
description: "Polish groups: definition, compatible and left-invariant metrics, metrizability, completion, and examples from permutations, isometries, homeomorphisms, and unitary operators."
---

(sec-polish-groups)=
# Polish groups

A Polish group is a topological group whose topology is separable and
completely metrizable. Such groups arise as the groups of symmetries of
separable structures: permutations of a countable set, isometries of a
complete separable metric space, homeomorphisms of a compact metrizable space,
unitary operators of a separable Hilbert space. Every metrizable group has a
metric invariant under left translations, but a Polish group need not have
one that is also complete, and that difference sorts Polish groups into the
classes of the later entries.

:::{prf:definition} Polish group
:label: def-polish-group

A *topological group* is a group $G$ with a topology for which the map
$(g,h)\mapsto gh^{-1}$ from $G^2$ to $G$ is continuous. A *Polish group* is
a topological group whose topology is Polish, that is, separable and
completely metrizable. A metric on $G$ is *compatible* if it
induces the topology of $G$, and *left-invariant* if $d(gh,gk)=d(h,k)$ for
all $g,h,k\in G$.
:::

:::{prf:theorem} Birkhoff–Kakutani theorem
:label: thm-birkhoff-kakutani

A topological group $G$ is metrizable if and only if it is Hausdorff and its
identity $1_G$ has a countable neighbourhood basis. If $G$ is metrizable, it
admits a compatible left-invariant metric.
:::

:::{prf:proof}
Choose open neighbourhoods $V_0=G\supseteq V_1\supseteq\cdots$ of $1_G$ that
form a basis at $1_G$, with $V_n=V_n^{-1}$ and $V_{n+1}^3\subseteq V_n$. Put
$\rho(h,k)=\inf\{2^{-n}:h^{-1}k\in V_n\}$ and let $d(h,k)$ be the infimum of
$\sum_{i\leq l}\rho(g_i,g_{i+1})$ over all chains $h=g_0,g_1,\dots,g_{l+1}=k$.
Then $\rho$ and $d$ are left-invariant, $\tfrac12\rho\leq d\leq\rho$, and $d$ is
a compatible metric.
:::

:::{prf:proposition}
:label: prop-completion

Let $G$ be a topological group with a compatible left-invariant metric $d$, and
put $D(h,k)=d(h,k)+d(h^{-1},k^{-1})$. Then $D$ is a compatible metric on $G$,
the multiplication of $G$ extends uniquely to the completion $\widehat G$ of
$(G,D)$, making $\widehat G$ a topological group, and $d$ extends uniquely to a
compatible left-invariant metric on $\widehat G$. In
particular, every separable metrizable group is a dense subgroup of a Polish
group.
:::

:::{prf:example}
:label: ex-polish-groups

The following are Polish groups.

1. Every countable group with the discrete topology.
1. The additive groups $\mathbb{R}^n$ and $\mathbb{C}^n$, the multiplicative
   groups of positive reals and of non-zero reals, the circle group
   $\mathbb{T}$, and the additive group of a separable Banach space.
1. The groups $\mathrm{GL}(n,\mathbb{K})$ and $\mathrm{SL}(n,\mathbb{K})$ for
   $\mathbb{K}=\mathbb{R}$ or $\mathbb{C}$, the compact groups $U(n)$, $O(n)$,
   $SU(n)$, and $SO(n)$, and more generally all second countable Lie groups.
1. The unitary group $U(H)$ of a separable infinite-dimensional complex
   Hilbert space $H$, with the strong (equivalently, the weak) operator
   topology. A compatible complete metric is
   $d(S,T)=\sum_n2^{-n-1}\bigl(\|Sx_n-Tx_n\|+\|S^*x_n-T^*x_n\|\bigr)$, where
   $\{x_n\}$ is dense in the unit ball of $H$.
1. The group $S_\infty$ of all permutations of $\mathbb{N}$, with the
   topology of pointwise convergence, and the automorphism group of every
   countable structure ([](#sec-automorphism-groups)).
1. The group $H(X)$ of homeomorphisms of a compact metrizable space $X$,
   with the topology of uniform convergence. If $d_u$ is the supremum metric
   $d_u(f,g)=\sup_{x\in X}d(f(x),g(x))$ for a compatible metric $d$ on $X$, then
   $d_u(f,g)+d_u(f^{-1},g^{-1})$ is a compatible complete metric on $H(X)$.
1. The group $\mathrm{Iso}(X,d)$ of isometries of a complete separable
   metric space, with the topology of pointwise convergence.
1. The group $\mathrm{Aut}(X,\mu)$ of measure-preserving automorphisms of a
   Borel probability space, modulo null sets, and the group $C(X,G)$ of
   continuous maps from a compact metrizable space $X$ to a Polish group $G$,
   with pointwise multiplication.
:::

:::{prf:proposition}
:label: prop-products

The product of a sequence of Polish groups is a Polish group. For
example, the Cantor group $(\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$, the groups
$\mathbb{Z}^{\mathbb{N}}$ and $\mathbb{R}^{\mathbb{N}}$, and $G^{\mathbb{N}}$
for every Polish group $G$ are Polish.
:::

:::{prf:proof}
If $d_n\leq1$ is a compatible complete metric on $G_n$, then
$d(g,h)=\sum_n2^{-n}d_n(g_n,h_n)$ is a compatible complete metric on
$\prod_nG_n$.
:::

:::{prf:remark}
:label: rem-not-locally-compact

The groups $U(H)$, $O(H)$, and $S_\infty$ are not locally compact, and neither is
$H([0,1])$. Locally compact
Polish groups are the subject of [](#sec-locally-compact).
:::

% history

Banach studied in 1931 groups that are at the same time complete separable metric spaces and in
which the operations are continuous, and proved that a continuous surjective homomorphism
between two of them is open {cite:p}`Banach1931`. These are the groups that are now called
Polish. Birkhoff and Kakutani proved independently in 1936 that a topological group is
metrizable when it is Hausdorff and its identity has a countable neighbourhood basis
{cite:p}`Birkhoff1936, Kakutani1936`. The proofs also give a metric that is invariant on one
side. Such a metric need not be complete, even when the group has another metric that is. Klee
proved in 1952 that a metric invariant on both sides is always complete in this case, which
answered a question of Banach on linear metric spaces {cite:p}`Klee1952`.

Several of the groups in {prf:ref}`ex-polish-groups` were studied first for their own sake.
Schreier and Ulam considered in 1933 the group of all permutations of $\mathbb{N}$ with a metric
that is a sum of two terms, one for the permutations and one for their inverses, and found a
subgroup generated by three elements that is dense in the group of finitely supported
permutations {cite:p}`SchreierUlam1933`. Halmos applied the Baire category theorem to the group
of measure-preserving transformations in 1944 {cite:p}`Halmos1944`.

Descriptive set theory made Polish groups a subject in its own right. The entry follows the
books of Kechris (Section 9 of {cite}`Kechris1995`), of Becker and Kechris (Chapter 1 of
{cite}`BeckerKechris1996`), and of Gao (Chapter 2 of {cite}`Gao2009`). The completion of
{prf:ref}`prop-completion` is stated in the last two; it is the completion for the two-sided
uniformity of [](#sec-group-completions).
