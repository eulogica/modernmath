---
description: "A topological group has continuous multiplication and inversion. See the circle group, further examples, and how neighbourhoods of the identity determine the topology."
---

(sec-topological-groups)=
# Topological groups

A *topological group* is a group equipped with a topology in which
multiplication and inversion are continuous. Multiplication must be
continuous as a function of both inputs together
({prf:ref}`def-topological-group`).

An example is the circle group $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$, with the
multiplication of complex numbers and the topology of the plane. For
$z,w,z',w'\in\mathbb{S}$ we have $|zw-z'w'|\leq|z-z'|+|w-w'|$, so multiplication
is continuous; and $z^{-1}=\overline{z}$, so inversion is an isometry. The
additive groups $\mathbb{R}^n$ and the general linear groups are further examples
({prf:ref}`ex-topological-groups`). The circle group is also the
[unitary group](#sec-unitary-duals) $U(1)$, the one-dimensional case.

This page contains:

- {prf:ref}`def-topological-group`: group topologies, topological groups, and their
  isomorphisms;
- {prf:ref}`ex-topological-groups`: first examples;
- {prf:ref}`prop-translations`: translations and homogeneity;
- {prf:ref}`thm-identity-neighbourhoods`: the group topologies described by the
  neighbourhoods of the identity;
- {prf:ref}`ex-linear-topologies`: linear, profinite, and $p$-adic topologies;
- {prf:ref}`prop-continuous-homomorphisms`: continuous and open homomorphisms;
- {prf:ref}`rem-lattice-group-topologies` and {prf:ref}`prop-final-group-topology`:
  the lattice of group topologies and the final group topology.

The translations of a topological group are homeomorphisms, so the
topology is determined by the neighbourhoods of the identity, and three
conditions on a filter characterise the filters that arise in this way. Groups
in which the identity has a basis of normal subgroups, such as the profinite
and $p$-adic topologies, are the first examples beyond the classical groups of
analysis. Topological groups are not assumed to be Hausdorff on this page
and on the other pages about topological groups in general
([](#sec-about-topological-groups)); separation is the subject of
[](#sec-separation).

For groups built from finite quotients, see [](#sec-profinite); for groups with
separable, completely metrisable topologies, see [](#sec-polish-groups).

:::{prf:definition} Topological group
:label: def-topological-group

A topology on a group $G$ is a *group topology* if the map
$G\times G\to G$, $(x,y)\mapsto xy^{-1}$, is continuous, or equivalently if
the multiplication $(x,y)\mapsto xy$ and the inversion $x\mapsto x^{-1}$ are
continuous for the product topology on $G\times G$. A *topological
group* is a group with a group topology. A
*topological isomorphism* of topological groups is a group isomorphism
that is also a homeomorphism. We write $e_G$, or $e$, for
the identity of $G$ and $\mathcal{V}(e_G)$ for the filter of its
neighbourhoods. For the Polish groups, the topological groups whose topology
is Polish, see also {prf:ref}`def-polish-group`.
:::

:::{prf:example}
:label: ex-topological-groups

On every group the discrete and the indiscrete topology are group
topologies. The additive groups $\mathbb{R}^n$ with the Euclidean topology,
the groups $\mathrm{GL}_n(\mathbb{R})$ and $\mathrm{GL}_n(\mathbb{C})$ with the
topologies induced by $\mathbb{R}^{n^2}$ and $\mathbb{C}^{n^2}$, and the
circle group $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$, a closed subgroup of the
multiplicative group $\mathbb{C}\setminus\{0\}$, are topological groups.
For the general and special linear groups over a commutative topological ring,
see [](#sec-groups-of-units).
If $G$ is a topological group, its topology is a group topology on the
opposite group of $G$.
:::

:::{prf:proposition}
:label: prop-translations

Let $G$ be a topological group and $a\in G$. The left translation
$x\mapsto ax$, the right translation $x\mapsto xa$, the inner automorphism
$x\mapsto axa^{-1}$, and the inversion $x\mapsto x^{-1}$ are homeomorphisms of
$G$, and the neighbourhoods of $a$ are the sets $aV$, and also the sets $Va$,
for $V\in\mathcal{V}(e_G)$. If $A\subseteq G$ is
open and $B\subseteq G$ is arbitrary, then $AB$ and $BA$ are open. In particular $G$ is
homogeneous as a topological space, and $G$ is discrete if and only if
$\{e_G\}$ is open.
:::

:::{prf:proof}
The left translation by $a$ is continuous by the continuity of the
multiplication, and its inverse is the left translation by $a^{-1}$; the same
holds for right translations, and $x\mapsto axa^{-1}$ is the composite of a
left and a right translation. The set $AB$ is
the union of the open sets $Ab$, $b\in B$.
:::

:::{prf:theorem} Neighbourhoods of the identity
:label: thm-identity-neighbourhoods

Let $G$ be a group. If $\tau$ is a group topology on $G$, the filter
$\mathcal{V}$ of neighbourhoods of $e_G$ satisfies:

1. for every $U\in\mathcal{V}$ there is $V\in\mathcal{V}$ with $VV\subseteq U$;
1. for every $U\in\mathcal{V}$ there is $V\in\mathcal{V}$ with $V^{-1}\subseteq U$;
1. for every $U\in\mathcal{V}$ and $a\in G$ there is $V\in\mathcal{V}$ with
   $aVa^{-1}\subseteq U$.

Conversely, if $\mathcal{V}$ is a filter on $G$ satisfying (i)–(iii), there is a
unique group topology on $G$ for which $\mathcal{V}$ is the filter of
neighbourhoods of $e_G$; the neighbourhoods of $a\in G$ are then the sets $aU$,
$U\in\mathcal{V}$. A filter base
satisfying (i)–(iii) generates such a filter, and the symmetric
neighbourhoods $U=U^{-1}$ of $e_G$ form a basis of $\mathcal{V}$. Condition (iii) holds
automatically when $G$ is abelian, but it does not follow from (i) and (ii)
in general.
:::

:::{prf:proof}
Conditions (i), (ii), and (iii) express the continuity at $e_G$ of the
multiplication, of the inversion, and of the inner automorphisms. Conversely,
declare open the sets $O$ such that every $x\in O$ has $xV\subseteq O$ for some
$V\in\mathcal{V}$; condition (i) shows that the neighbourhood filter of $g$ in
this topology is $g\mathcal{V}$, and, given $U\in\mathcal{V}$, condition (iii)
gives $W$ with $Wy^{-1}\subseteq y^{-1}U$ and then (i) and (ii) give $V$ with
$VV^{-1}\subseteq W$, so that $(xV)(yV)^{-1}\subseteq xy^{-1}U$, which is the
continuity of $(x,y)\mapsto xy^{-1}$ at $(x,y)$.
:::

:::{prf:example} Linear topologies
:label: ex-linear-topologies

Let $\mathcal{B}$ be a filter base on a group $G$ consisting of normal
subgroups. Then $\mathcal{B}$ is a basis of neighbourhoods of $e_G$ for a group
topology, in which the cosets $gN$, $N\in\mathcal{B}$, form a basis of
neighbourhoods of $g$; such topologies are called *linear*, and the
topology is Hausdorff if and only if the subgroups in $\mathcal{B}$ have trivial
intersection. Taking for
$\mathcal{B}$ the normal subgroups of finite index gives the *profinite
topology* of $G$, and, for a prime $p$, taking the subgroups generated by
$\{g^{p^n}:g\in G\}$, $n\in\mathbb{N}$, gives the *$p$-adic topology*. Every
homomorphism between groups carrying their profinite (or their $p$-adic)
topologies is continuous. On the group
$\mathbb{J}_p$ of $p$-adic integers the subgroups $p^n\mathbb{J}_p$ form a basis
of neighbourhoods of $0$ for its compact topology, which is its $p$-adic
topology.
:::

:::{prf:proposition}
:label: prop-continuous-homomorphisms

Let $f\colon G\to H$ be a homomorphism of topological groups. Then $f$ is
continuous if and only if it is continuous at $e_G$, if and only if for every
$U\in\mathcal{V}(e_H)$ there is $V\in\mathcal{V}(e_G)$ with $f(V)\subseteq U$;
and $f$ is open if and only if $f(U)$ is a neighbourhood of $e_H$ for every
$U\in\mathcal{V}(e_G)$.
:::

:::{prf:remark}
:label: rem-lattice-group-topologies

The supremum of a family of group topologies on a group $G$, taken in the
lattice of all topologies on $G$, is again a group topology, so the group
topologies on $G$ form a complete lattice; their infimum, however, is in
general not the intersection of the topologies, which need not be a group
topology.
:::

:::{prf:proposition} Final group topology
:label: prop-final-group-topology

Let $X$ be a topological space, $G$ a group, and $f\colon X\to G$ a map. Among
the group topologies on $G$ for which $f$ is continuous there is a finest one,
the *final group topology* of $f$. It is the supremum, in the lattice of
all topologies on $G$, of the group topologies for which $f$ is continuous, and
a group topology $\sigma$ on $G$ makes $f$ continuous if and only if $\sigma$
is coarser than the final group topology of $f$. When $X$ is a topological
group and $f$ is a homomorphism, the final group topology of $f$ is also called the final topology of the family
$\{f\}$.
:::

:::{prf:proof}
Let $S$ be the set of group topologies on $G$ for which $f$ is continuous; it
contains the indiscrete topology. Let $\tau$ be the supremum of $S$ in the
lattice of all topologies on $G$, the topology generated by the union of the
members of $S$. It is a group topology
({prf:ref}`rem-lattice-group-topologies`), and $f$ is
continuous for $\tau$, since the preimage under $f$ of every member of a
generating family of open sets is open. So $\tau\in S$, and $\tau$ is the
largest element of $S$. If a group topology $\sigma$ is coarser than $\tau$,
every $\sigma$-open set is $\tau$-open, so $f$ is continuous for $\sigma$; the
converse holds because $\tau$ is an upper bound of $S$.
:::

% history

The continuous groups of transformations that Lie studied in the second half of the nineteenth
century were topological groups before there was a general notion (Chapter III, Historical Note
of {cite}`Bourbaki1989`). Schreier gave one in 1925, in order to study continuous groups without
assuming that they are differentiable {cite:p}`Schreier1925`: Schreier's groups are spaces with
a notion of limit, given by axioms, for which the product and the inverse are continuous. Two
years later Leja defined topological groups by neighbourhoods, for topological spaces in the
sense of Hausdorff {cite:p}`Leja1927`. Van Dantzig treated topological groups with a countable
base, and with them topological rings and fields, in a series of papers on topological algebra
that began in 1932 {cite:p}`VanDantzig1932`. Pontrjagin wrote a book on topological groups in
1939 {cite:p}`Pontrjagin1939`. In the following year Weil gave an account that assumes no axiom
of countability and uses filters in place of sequences {cite:p}`Weil1940`.

Arhangel'skii and Tkachenko credit the axioms for the topology of a group, as in
{prf:ref}`thm-identity-neighbourhoods`, to Weil's memoir of 1937 on uniform spaces
{cite:p}`Weil1937`, in their historical comments (Section 1.10 of
{cite}`ArhangelskiiTkachenko2008`). The linear topologies of {prf:ref}`ex-linear-topologies` are
older. In 1928 Krull made the Galois group of an infinite algebraic extension a topological
space, in which the subgroups that belong to the finite intermediate extensions, and their
cosets, are the neighbourhoods {cite:p}`Krull1928`. Van Dantzig studied the topologies that
decreasing sequences of normal subgroups define on countable groups {cite:p}`VanDantzig1936`.
The topology of a free group given by its subgroups of finite index was introduced by M. Hall in
1950 {cite:p}`HallM1950`.

A finest group topology for which a given map is continuous
({prf:ref}`prop-final-group-topology`) occurs in the theory of free topological groups, which
Markov announced in 1941 {cite:p}`Markoff1941`: the topology of the free topological group on a
completely regular space $X$ is the finest group topology that induces on $X$ its own topology
(Corollary 7.1.8 of {cite}`ArhangelskiiTkachenko2008`).

The text follows the book of Außenhofer, Dikranjan, and Giordano Bruno
{cite:p}`AussenhoferDikranjanGiordanoBruno2022` and Chapter III of Bourbaki
{cite:p}`Bourbaki1989`. For families of homomorphisms the final group topology is the final
topology of the former (Definition 3.3.9 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).

% formalisation-note

The final group topology of a map is defined in
Mathlib, in the file `Mathlib/Topology/Algebra/Group/GroupTopology.lean`
(by Johannes Hölzl, Mario Carneiro, and Patrick Massot).
