(sec-profinite)=
# Profinite groups

A profinite group is an inverse limit of finite groups. By van Dantzig's
theorem these are exactly the compact totally disconnected groups. They
include the $p$-adic integers, the completions of residually finite groups in
their profinite topology, and the Galois groups of infinite Galois
extensions, whose closed subgroups correspond to the intermediate fields.

:::{prf:definition} Inverse limits
:label: def-inverse-limit

An *inverse system* of topological groups indexed by a directed set
$(I,\leq)$ consists of topological groups $G_i$ and continuous homomorphisms
$\nu_{ij}\colon G_j\to G_i$ for $i\leq j$ with $\nu_{ii}=\mathrm{id}$ and
$\nu_{ij}\circ\nu_{jk}=\nu_{ik}$ for $i\leq j\leq k$. Its *inverse
limit* is the subgroup
$$
\varprojlim G_i=\Bigl\{(x_i)\in\prod_{i\in I}G_i:\nu_{ij}(x_j)=x_i\text{ for all }i\leq j\Bigr\}
$$
of the product, with the induced topology and the restrictions $p_i$ of the
projections; it has the universal property that every family of continuous
homomorphisms $q_i\colon H\to G_i$ with $q_i=\nu_{ij}\circ q_j$ factors uniquely
as $q_i=p_i\circ t$ with $t\colon H\to\varprojlim G_i$ continuous, and it is
unique up to topological isomorphism
(Definition 3.3.5 and Proposition 3.3.6 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
When the $G_i$ are
Hausdorff, $\varprojlim G_i$ is a closed subgroup of $\prod_iG_i$
(Remark 3.3.7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:definition} Profinite groups
:label: def-profinite-group

A *profinite group* is a topological group topologically isomorphic to
an inverse limit of finite discrete groups; if the groups are finite
$p$-groups for a prime $p$, it is a *pro-$p$ group*
(Definition 8.5.6 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Section 5.1 of {cite}`EnglerPrestel2005`).
:::

:::{prf:theorem}
:label: thm-profinite-characterisation

For a topological group $G$ the following are equivalent:

1. $G$ is profinite;
1. $G$ is compact, Hausdorff and totally disconnected;
1. $G$ is compact and Hausdorff and its open normal subgroups form a basis
   of neighbourhoods of $e_G$.

In that case $G$ is topologically isomorphic to the inverse limit of the
finite groups $G/N$, for $N$ the open normal subgroups of $G$
(Remark 8.5.5 and Corollary 8.5.7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Section 5.1 of {cite}`EnglerPrestel2005`).
:::

:::{prf:proof}
A product of finite discrete groups is compact, Hausdorff and totally
disconnected, and so is every closed subgroup of it; this gives (i)$\Rightarrow$(ii)
(Section 5.1 of {cite}`EnglerPrestel2005`). Van Dantzig's theorem
({prf:ref}`thm-van-dantzig`) gives (ii)$\Rightarrow$(iii). Under (iii) the open
normal subgroups have finite index, by compactness, and $G$, being complete
({prf:ref}`prop-locally-compact-complete`), is its own completion, which is
the inverse limit of the finite groups $G/N$ by
{prf:ref}`prop-linear-completion`
(Remark 8.5.5 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition}
:label: prop-profinite-subgroups

Let $G$ be a profinite group. Every open subgroup of $G$ is closed and of
finite index, and a closed subgroup has finite index if and only if it is
open. Every closed subgroup $H$ is profinite, being the inverse limit of the
groups $HU/U$ for $U$ the open normal subgroups of $G$
(Section 5.1 of {cite}`EnglerPrestel2005`). For every closed normal subgroup $L$,
the quotient $G/L$ is topologically isomorphic to the inverse limit of the
finite groups $G/LU$ (Chapter III, §7, no. 3, Proposition 3(a) of {cite}`Bourbaki1989`).
:::

:::{prf:example} $p$-adic integers
:label: ex-p-adic-integers

For a prime $p$, the group $\mathbb{J}_p$ of $p$-adic integers is the inverse
limit of the cyclic groups $\mathbb{Z}/p^n\mathbb{Z}$ under the canonical
projections, and it is the completion of $\mathbb{Z}$ in its $p$-adic topology
(Example 3.3.8 and Exercise 7.3.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
The inverse limit $\widehat{\mathbb{Z}}$ of all the groups
$\mathbb{Z}/n\mathbb{Z}$, ordered by divisibility, contains $\mathbb{Z}$ as a
dense subgroup, every open subgroup of it is of the form $m\widehat{\mathbb{Z}}$,
and $\widehat{\mathbb{Z}}\cong\prod_p\mathbb{J}_p$
(Section 5.1 of {cite}`EnglerPrestel2005`).
:::

:::{prf:proposition} Profinite completions
:label: prop-profinite-completion

If a group $G$ is residually finite, its profinite topology is Hausdorff and
the completion of $G$ in this topology is a profinite group
(Remark 8.5.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). The compact
topology of a profinite group is coarser than its profinite topology, and the
two need not coincide
(Remark 8.5.8 and Exercise 8.7.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem} Galois groups
:label: thm-galois-profinite

Let $N$ be a Galois extension of a field $K$, and give its Galois group
$G(N/K)$ the topology in which the groups $G(N/F)$, for $F$ the intermediate
fields that are finite Galois extensions of $K$, form a basis of
neighbourhoods of the identity. Then $G(N/K)$ is a profinite group,
topologically isomorphic to the inverse limit of the finite Galois groups
$G(F/K)$ under restriction (Section 5.1 of {cite}`EnglerPrestel2005`), and the
maps $E\mapsto G(N/E)$ and $H\mapsto\mathrm{Fix}\,H$ are mutually inverse,
inclusion-reversing bijections between the fields $E$ with $K\subseteq
E\subseteq N$ and the closed subgroups $H$ of $G(N/K)$
(Theorem 5.1.2 of {cite}`EnglerPrestel2005`).
:::

:::{prf:remark}
:label: rem-profinite-polish

By {prf:ref}`thm-profinite-characterisation` and
{prf:ref}`rem-van-dantzig-polish`, the profinite groups that are Polish are
the compact non-Archimedean Polish groups of {prf:ref}`ex-non-archimedean`,
which are, up to isomorphism, the inverse limits of sequences of finite
groups.
:::
