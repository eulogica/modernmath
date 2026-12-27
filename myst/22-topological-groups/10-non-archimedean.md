(sec-non-archimedean)=
# Non-Archimedean Polish groups

A Polish group is non-Archimedean when its identity has a basis of open
subgroups. These are, up to isomorphism, the closed subgroups of the symmetric
group $S_\infty$, and also the groups with a compatible left-invariant
ultrametric. They are totally disconnected, and include the profinite groups,
the products of countable discrete groups, and the automorphism groups of
countable structures of [](#sec-automorphism-groups).

:::{prf:example} The symmetric group
:label: ex-s-infinity

Let $S_\infty$ be the group of all permutations of $\mathbb{N}$, with the
topology it inherits from the Baire space $\mathbb{N}^{\mathbb{N}}$, in which it
is a $G_\delta$ subset; it is a Polish group. The
metric $d(x,y)=2^{-n-1}$, where $n$ is least with $x(n)\neq y(n)$, is a
compatible left-invariant ultrametric on $S_\infty$, and
$D(x,y)=d(x,y)+d(x^{-1},y^{-1})$ is a compatible complete metric; but
$S_\infty$ admits no compatible complete left-invariant metric. For a bijection $b$ between finite
subsets of $\mathbb{N}$, the sets $N_b=\{g\in S_\infty : g\text{ extends }b\}$
form a basis that is invariant under left and right translations, and the
pointwise stabilisers of the finite subsets of $\mathbb{N}$ form a countable
neighbourhood basis of the identity consisting of open subgroups.
:::

:::{prf:definition} Non-Archimedean group
:label: def-non-archimedean

A Polish group is *non-Archimedean* if its identity has a neighbourhood
basis consisting of open subgroups.
:::

:::{prf:theorem}
:label: thm-non-archimedean

For a Polish group $G$ the following are equivalent.

1. $G$ is isomorphic to a closed subgroup of $S_\infty$.
1. The identity of $G$ has a countable neighbourhood basis of open
   subgroups, that is, $G$ is non-Archimedean.
1. $G$ has a countable basis closed under left multiplication (or one
   closed under right multiplication).
1. $G$ admits a compatible left-invariant ultrametric.
:::

:::{prf:proof}
The closed subgroups of $S_\infty$ have the properties (ii) to (iv) by
{prf:ref}`ex-s-infinity`. If $d$ is a left-invariant ultrametric, the balls
around $1_G$ are subgroups; and the left cosets of a countable basis of open
subgroups at $1_G$ form a countable basis closed under left multiplication. If
$U_0,U_1,\dots$ enumerates such a basis without repetition, then
$\pi_g(m)=n\iff gU_m=U_n$ defines a continuous injective homomorphism
$g\mapsto\pi_g$ of $G$ into $S_\infty$, which is a homeomorphism onto its
range, so its range is Polish and hence closed.
:::

:::{prf:proposition}
:label: prop-non-archimedean-closure

The class of non-Archimedean Polish groups is closed, up to isomorphism, under
closed subgroups, quotients by closed normal subgroups, and countable products. If
$H$ is a closed normal subgroup of a Polish group $G$, then $G$ is
non-Archimedean if and only if $H$ and $G/H$ are.
Compare [](#sec-categories-abelian-groups).
:::

:::{prf:example}
:label: ex-non-archimedean

Every countable discrete group, and every product of a sequence of countable
discrete groups, such as $(\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$ and
$\mathbb{Z}^{\mathbb{N}}$, is non-Archimedean. Since $S_\infty$ is totally
disconnected, no non-trivial connected Polish group, such as $\mathbb{R}^n$ or
$\mathbb{C}^n$, is non-Archimedean. A closed
subgroup $G$ of $S_\infty$ is compact if and only if every orbit
$\{g(n):g\in G\}$ is finite; the compact
non-Archimedean Polish groups are, up to isomorphism, the closed subgroups of
products of sequences of finite groups, and the inverse limits of sequences of
finite groups.
:::

:::{prf:remark}
:label: rem-zero-dimensional

Every zero-dimensional Polish space is homeomorphic to a closed subspace of the
Baire space, but a zero-dimensional Polish group need not be isomorphic to a
closed subgroup of $S_\infty$. By {prf:ref}`thm-non-archimedean`, $S_\infty$ is universal for
the Polish groups that admit a compatible left-invariant ultrametric.
:::

:::{prf:theorem}
:label: thm-non-archimedean-universal

The group $S_\infty$ is universal for the non-Archimedean Polish groups, and
there exists a surjectively universal non-Archimedean Polish group. Since $S_\infty$ is topologically
simple, its only continuous homomorphic images are itself and the trivial
group, so $S_\infty$ is far from surjectively universal.
:::

% history

Topological groups with a basis of open subgroups at the identity appeared first as Galois
groups. Krull gave the Galois group of an infinite algebraic extension such a topology in 1928
{cite:p}`Krull1928`. Van Dantzig found in 1931 that every locally compact group whose components
are points has a basis of open compact subgroups at the identity {cite:p}`VanDantzig1931`. The
group $S_\infty$ was studied by Schreier and Ulam in 1933. They proved that its only composition
series consists of the group of finitely supported permutations and the group of finitely
supported even permutations {cite:p}`SchreierUlam1933`. Both are dense, and Becker and Kechris
credit to Schreier and Ulam the fact that $S_\infty$ is topologically simple (Section 1.5 of
{cite}`BeckerKechris1996`).

{prf:ref}`thm-non-archimedean`, which identifies the non-Archimedean Polish groups with the
closed subgroups of $S_\infty$ and with the Polish groups that have a left-invariant
ultrametric, is in the book of Becker and Kechris of 1996 (Theorem 1.5.1 of
{cite}`BeckerKechris1996`), and the proof follows that book and the book of Gao
{cite:p}`Gao2009`. For a zero-dimensional Polish group that is not a closed subgroup of
$S_\infty$, Becker and Kechris refer to a paper of Dougherty of 1994 {cite:p}`Dougherty1994`.

After Ding had found a surjectively universal Polish group {cite:p}`Ding2012`, Gao proved in
2013 that there is also a surjectively universal non-Archimedean Polish group {cite:p}`Gao2013`.
The proof uses ultrametrics on free groups that are modelled on the metrics of Graev. The
description of the compact non-Archimedean Polish groups in {prf:ref}`ex-non-archimedean` is
taken from the paper of Gao and Xuan of 2014, which does not claim it as new (Corollary 2.4 of
{cite}`GaoXuan2014`).
