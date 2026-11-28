(sec-polish-groups-bc)=
# Polish groups

Polish groups are the groups of symmetries of descriptive set theory: the
automorphism groups of countable structures, the isometry groups of complete
separable metric spaces, the unitary group of a separable Hilbert space and the
homeomorphism groups of compact metrizable spaces. Their Baire category
properties make every Borel homomorphism between them continuous.

:::{prf:definition} Polish group
:label: def-polish-group-bc

A *Polish group* is a topological group whose topology is Polish
(Definition 9.2 of {cite}`Kechris1995`).
:::

:::{prf:example}
:label: ex-polish-groups-bc

The following are Polish groups (Sections 9.A and 9.B of {cite}`Kechris1995`).

1. Countable groups with the discrete topology, and Hausdorff, second
   countable, locally compact groups, such as Lie groups.
1. $(\mathbb{R},+)$, the circle group, and the additive group of a separable
   Banach space.
1. Products of sequences of Polish groups, such as the Cantor group
   $(\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$.
1. The unitary group $U(H)$ of a separable infinite-dimensional Hilbert
   space $H$, with the strong operator topology.
1. The group $S_\infty$ of all permutations of $\mathbb{N}$, with the
   topology of pointwise convergence, which is the relative topology of
   $S_\infty\subseteq\mathcal{N}$. A compatible complete metric is
   $\rho(x,y)=d(x,y)+d(x^{-1},y^{-1})$, with $d$ the usual metric of
   $\mathcal{N}$. The automorphism group of a countable structure with universe
   $\mathbb{N}$ is a closed subgroup of $S_\infty$.
1. The group $H(K)$ of homeomorphisms of a compact metrizable space $K$,
   with the topology of uniform convergence.
1. The isometry group $\mathrm{Iso}(X,d)$ of a complete separable metric
   space, with the topology of pointwise convergence.

The groups $U(H)$ and $S_\infty$ are not locally compact, and neither is
$H([0,1])$ (Section 9.B of {cite}`Kechris1995`).
:::

:::{prf:theorem} Birkhoff–Kakutani
:label: thm-birkhoff-kakutani-bc

A topological group $G$ is metrizable if and only if it is Hausdorff and its
identity has a countable neighbourhood basis. In that case $G$ admits a
compatible left-invariant metric, that is, one with $d(xy,xz)=d(y,z)$
(Theorem 9.1 of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-polish-subgroups

Let $G$ be a Polish group and $H\leq G$ a subgroup with the relative topology.
Then $H$ is Polish if and only if $H$ is $G_\delta$ in $G$
(Proposition 2.2.1 of {cite}`Gao2009`), if and only if $H$ is closed in $G$
(Exercise 9.6 of {cite}`Kechris1995`). A countable product of Polish groups is a
Polish group (Proposition 2.2.3 of {cite}`Gao2009`). Subgroups that carry a Polish
group topology of their own, possibly finer than the relative topology, are
the Polish subgroups of [](#sec-polish-subgroups).
:::

:::{prf:theorem} Pettis
:label: thm-pettis-bc

Let $G$ be a topological group and $A\subseteq G$ a non-meagre set with the
Baire property. Then $A^{-1}A=\{x^{-1}y : x,y\in A\}$ contains an open
neighbourhood of the identity (Theorem 9.9 of {cite}`Kechris1995`).
:::

:::{prf:theorem}
:label: thm-automatic-continuity-bc

Let $G,H$ be Polish groups and $\varphi\colon G\to H$ a homomorphism. If
$\varphi$ is Baire measurable, in particular if $\varphi$ is Borel, then
$\varphi$ is continuous (Theorem 9.10 of {cite}`Kechris1995`; Theorem 2.3.3 of {cite}`Gao2009`).
:::

:::{prf:proof}
It suffices to show that $\varphi$ is continuous at the identity. Let $U$ be
an open neighbourhood of $1$ in $H$, and $V$ an open neighbourhood of $1$ with
$V^{-1}V\subseteq U$. Let $\{h_n\}$ be dense in $H$, so that
$\bigcup_nh_nV=H$ and $\bigcup_n\varphi^{-1}(h_nV)=G$. Since $G$ is a Baire
space ({prf:ref}`thm-baire-category`), some $A=\varphi^{-1}(h_nV)$ is
non-meagre, and $A$ has the Baire property. By {prf:ref}`thm-pettis-bc`,
$A^{-1}A$ contains an open neighbourhood of $1$, and
$A^{-1}A\subseteq\varphi^{-1}(V^{-1}V)\subseteq\varphi^{-1}(U)$.
:::

:::{prf:theorem}
:label: thm-non-archimedean-bc

For a Polish group $G$ the following are equivalent
(Theorem 1.5.1 of {cite}`BeckerKechris1996`; Theorem 2.4.1 of {cite}`Gao2009`).

1. $G$ is isomorphic to a closed subgroup of $S_\infty$.
1. The identity of $G$ has a countable neighbourhood basis of open
   subgroups.
1. $G$ admits a compatible left-invariant ultrametric.

Such groups are called *non-archimedean*.
:::

:::{prf:theorem} Uspenskij
:label: thm-uspenskij

Every Polish group is isomorphic to a closed subgroup of the homeomorphism
group $H([0,1]^{\mathbb{N}})$ of the Hilbert cube
(Theorem 9.18 of {cite}`Kechris1995`), and to a closed subgroup of the isometry
group $\mathrm{Iso}(\mathbb{U})$ of the Urysohn universal metric space
(Theorem 2.5.2 of {cite}`Gao2009`).
:::
