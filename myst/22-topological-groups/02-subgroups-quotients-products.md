(sec-subgroups-quotients-products)=
# Subgroups, quotients and products

Subgroups, quotients and products of topological groups are topological
groups, and inverse limits are closed subgroups of products. Closures of subgroups are subgroups, open subgroups are closed, and a
quotient by a normal subgroup is Hausdorff exactly when the subgroup is
closed. The first isomorphism theorem holds in the form that a continuous
surjective homomorphism induces a continuous isomorphism from the quotient by
its kernel, which is a topological isomorphism exactly when the homomorphism
is open. So the short exact sequences of topological groups are, up to
topological isomorphism, those given by a closed normal subgroup and the
quotient by it; the quotient by the closure of the commutator subgroup is the
largest Hausdorff abelian quotient. The metrizable case, for Polish groups, is in
[](#sec-subgroups-quotients). The statements on the induced topology
of a subgroup, on open, closed and discrete subgroups and on strict morphisms,
the definitions of short exact sequences and of the topological abelianisation,
and the sequence given by a closed normal subgroup
are formalised in Mathlib, in the files
`Mathlib/Topology/Algebra/Group/Basic.lean` and
`Mathlib/Topology/Algebra/Group/Neighborhood.lean` (Johannes Hölzl, Mario
Carneiro and Patrick Massot), `Mathlib/Topology/Algebra/OpenSubgroup.lean`
(Johan Commelin, Nailin Guan, Yi Song and Xuchun Li),
`Mathlib/Topology/Algebra/Group/ClosedSubgroup.lean` (Nailin Guan),
`Mathlib/Topology/Algebra/IsUniformGroup/DiscreteSubgroup.lean` (David
Loeffler), `Mathlib/Topology/Maps/Strict/Basic.lean` and
`Mathlib/Topology/Maps/Strict/Group.lean` (Ziyan Wei and Anatole
Dedecker), `Mathlib/Topology/Algebra/Group/Extension.lean` (Thomas
Browning), and
`Mathlib/Topology/Algebra/Group/TopologicalAbelianization.lean` (María
Inés de Frutos-Fernández).

:::{prf:proposition} Subgroups
:label: prop-topological-subgroups

Let $G$ be a topological group and $H$ a subgroup of $G$. The topology induced
by $G$ on $H$ is a group topology, so $H$ with this topology is a topological
group, and the inclusion of $H$ in $G$ is a continuous homomorphism
(Section 3.1.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1 of {cite}`Bourbaki1989`).
:::

:::{prf:proof}
The topology induced on $H\times H$ by $G\times G$ is the product of the
topologies induced on the factors. Multiplication and inversion of $H$ are the
restrictions of those of $G$ to $H\times H$ and to $H$, and they take values in
$H$; the restriction of a continuous map to a subspace is continuous, and so
is a continuous map with values in a subspace, regarded as a map into it. The
inclusion of $H$ is a homomorphism, and it is continuous by the definition of
the induced topology.
:::

:::{prf:proposition}
:label: prop-closures-in-groups

Let $G$ be a topological group and $A\subseteq G$. The closure of $A$ is
$\bigcap_{U}UA=\bigcap_{U}AU=\bigcap_{U}UAU$, the intersections over
$U\in\mathcal{V}(e_G)$
(Lemma 3.1.1(a) of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §3, no. 1, formula (1) of {cite}`Bourbaki1989`). The closure of a
subgroup (respectively, a normal subgroup) of $G$ is a subgroup (respectively,
a normal subgroup)
(Lemma 3.1.1(b) of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1, Proposition 1 of {cite}`Bourbaki1989`). In particular the
closure $N$ of $\{e_G\}$ is a closed normal subgroup, equal to the
intersection of all neighbourhoods of $e_G$, and the closure of $\{x\}$ is
$xN=Nx$ for every $x\in G$
(Lemma 2.1.16, Remark 2.1.17(a) and
Corollary 3.1.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
A point $x$ is outside the closure of $A$ when some neighbourhood $W$ of $x$
misses $A$; by continuity of $(a,b)\mapsto axb$ there is a symmetric
$U\in\mathcal{V}(e_G)$ with $UxU\subseteq W$, and then $x\notin UAU$. If $H$
is a subgroup and $x,y$ lie in its closure, then $x\in UH$ and $y\in HU$ for
every $U$, so $xy\in UHU$ for every $U$, and $xy$ lies in the closure of $H$;
inversion and inner automorphisms are homeomorphisms
(Lemma 3.1.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition}
:label: prop-open-subgroups

Let $H$ be a subgroup of a topological group $G$.

1. $H$ is open if and only if it has non-empty interior, and every open
   subgroup is closed (Proposition 3.1.7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1, Corollary to Proposition 4 of {cite}`Bourbaki1989`).
1. If $H$ has finite index, then $H$ is closed if and only if it is open
   (Proposition 3.1.7(c) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
1. If $H$ is locally closed at one of its points, then $H$ is closed
   (Chapter III, §2, no. 1, Proposition 4 of {cite}`Bourbaki1989`).
1. If $G$ is Hausdorff and $H$ is discrete, then $H$ is closed
   (Proposition 3.1.17 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1, Proposition 5 of {cite}`Bourbaki1989`).
1. The subgroup generated by a symmetric neighbourhood of $e_G$ is open,
   and hence closed (Chapter III, §2, no. 2 of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
If $H$ contains a non-empty open set $V$ and $h_0\in V$, then
$U=h_0^{-1}V\subseteq H$ is an open neighbourhood of $e_G$ and $hU\subseteq H$
for every $h\in H$, so $H$ is open. If $H$ is open, so is every coset, and
$G\setminus H$ is the union of the cosets other than $H$; if $H$ is closed of
finite index, $G\setminus H$ is a finite union of closed cosets
(Proposition 3.1.7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:example} Subgroups of the real line
:label: ex-subgroups-of-reals

For a proper subgroup $H$ of $\mathbb{R}$ the following are equivalent: $H$
is cyclic; $H$ is discrete; $H$ is closed; $H$ is not dense
(Proposition 3.1.11 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Hence, for
an irrational $\theta$, the closed subgroups $\mathbb{Z}$ and $\theta\mathbb{Z}$
have a sum $\mathbb{Z}+\theta\mathbb{Z}$ that is dense and not closed
(Example 3.1.12 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §1, no. 1 of {cite}`Bourbaki1989`). A proper subgroup of the circle
group is either finite and cyclic, and then closed, or infinite and dense
(Example 3.1.14(a) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
A cyclic subgroup $h_0\mathbb{Z}$ is discrete, a discrete subgroup of
$\mathbb{R}$ is closed ({prf:ref}`prop-open-subgroups`), and a closed
proper subgroup is not dense. Conversely, let $H\neq\{0\}$ be a subgroup that
is not dense. Its closure is a closed subgroup that is not dense, and
subgroups of cyclic groups are cyclic, so we may assume that $H$ is closed.
Let $h_0=\inf\{h\in H:h>0\}$. If $h_0=0$, then
$H$ meets every open interval of length $\varepsilon$ for every
$\varepsilon>0$ and is dense, so $h_0>0$ and $h_0\in H$; for $h\in H$ and the
largest $m$ with $mh_0\leq h$ one has $0\leq h-mh_0<h_0$, so $h=mh_0$
(Proposition 3.1.11 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition} Operations on open subgroups
:label: prop-operations-open-subgroups

Let $G$ be a topological group.

1. Every subgroup of $G$ that contains an open subgroup is open. In
   particular, the subgroup generated by two open subgroups is open.
1. The intersection of finitely many open subgroups of $G$ is an open
   subgroup, and the intersection of finitely many open normal subgroups is an
   open normal subgroup; the subgroup generated by two open normal subgroups is
   an open normal subgroup. So the open subgroups, and the open normal
   subgroups, of $G$ form lattices for inclusion.
1. If $K$ is a topological group, $f\colon K\to G$ a continuous
   homomorphism and $U$ an open subgroup of $G$, then $f^{-1}(U)$ is an open
   subgroup of $K$.
1. If $H$ is a topological group and $U$ and $V$ are open subgroups of $G$
   and $H$, then $U\times V$ is an open subgroup of $G\times H$.

:::

:::{prf:proof}
(i) A subgroup $L$ that contains an open subgroup $U$ has non-empty interior,
since $e_G\in U\subseteq L$, so it is open
({prf:ref}`prop-open-subgroups`(i)). The
subgroup generated by two open subgroups contains each of them.
(ii) A finite intersection of open subgroups is a subgroup and an open set,
and a finite intersection of normal subgroups is normal. The subgroup
generated by two normal subgroups $N_1$ and $N_2$ is $N_1N_2$, which is normal,
and it is open by (i).
(iii) The preimage of a subgroup under a homomorphism is a subgroup, and the
preimage of an open set under a continuous map is open.
(iv) $U\times V$ is a subgroup of $G\times H$, and it is open in the product
topology.
:::

:::{prf:proposition} Normal core of a closed subgroup
:label: prop-normal-core-closed

Let $G$ be a topological group and $H$ a closed subgroup of $G$. Then the
*normal core* $\bigcap_{g\in G}gHg^{-1}$ of $H$, the largest normal
subgroup of $G$ contained in $H$, is closed.
:::

:::{prf:proof}
The intersection $C=\bigcap_{g\in G}gHg^{-1}$ is a normal subgroup contained in
$H$, and every normal subgroup $N\subseteq H$ satisfies
$N=gNg^{-1}\subseteq gHg^{-1}$ for every $g$, so $N\subseteq C$. Each
$gHg^{-1}$ is the image of $H$ under the inner automorphism $x\mapsto gxg^{-1}$,
which is a homeomorphism of $G$
({prf:ref}`prop-translations`), so it is closed,
and $C$ is an intersection of closed sets.
:::

:::{prf:proposition} Discreteness and subgroups of finite index
:label: prop-finite-index-discrete

Let $G$ be a Hausdorff topological group and $H\subseteq K$ subgroups of $G$
such that $H$ has finite index in $K$, both with the topology induced by $G$.
Then $H$ is discrete if and only if $K$ is discrete. In particular, a subgroup
of finite index of $G$ is discrete if and only if $G$ is discrete.
:::

:::{prf:proof}
If $K$ is discrete, so is its subspace $H$. Suppose that $H$ is discrete. With
the topology induced by $G$, $K$ is a topological group
({prf:ref}`prop-topological-subgroups`), which is Hausdorff, and $H$ is a
discrete subgroup of it, so $H$ is closed in $K$
({prf:ref}`prop-open-subgroups`(iv)); being of finite index, it is open
in $K$ ({prf:ref}`prop-open-subgroups`(ii)). Since
$\{e_G\}$ is open in $H$ and $H$ is open in $K$, $\{e_G\}$ is open in $K$, so
$K$ is discrete ({prf:ref}`prop-translations`). The last assertion is
the case $K=G$.
:::

:::{prf:corollary} Discreteness and commensurable subgroups
:label: cor-commensurable-discrete

Let $G$ be a Hausdorff topological group, and let $H$ and $K$ be subgroups of
$G$ that are *commensurable*, that is, $H\cap K$ has finite index in $H$
and in $K$. Then $H$ is discrete if and only if $K$ is discrete.
:::

:::{prf:proof}
By {prf:ref}`prop-finite-index-discrete`, applied to the inclusions of
$H\cap K$ in $H$ and in $K$, each of $H$ and $K$ is discrete if and only if
$H\cap K$ is.
:::

:::{prf:proposition} Extension of identities
:label: prop-extension-of-identities

Let $G$ be a Hausdorff topological group. If $G$ has a dense abelian
subgroup, then $G$ is abelian; if it has a dense nilpotent subgroup of class
$s$, then $G$ is nilpotent of class $s$
(Theorems 3.1.22 and 3.1.24 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1, Proposition 2 of {cite}`Bourbaki1989`). In particular, a
Hausdorff group with a dense cyclic subgroup is abelian
(Corollary 3.1.23 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). The
centraliser of every subset of $G$, and so the centre of $G$, is closed
(Example 3.1.25 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 1, Proposition 3 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition} Quotient groups
:label: prop-quotient-groups

Let $G$ be a topological group, $H$ a normal subgroup and $q\colon G\to G/H$
the canonical projection. The quotient topology on $G/H$ is a group
topology, $q$ is continuous and open, the images under $q$ of a basis of
neighbourhoods of $e_G$ form a basis of neighbourhoods of the identity of
$G/H$, and a homomorphism $f$ from $G/H$ to a topological group is continuous
if and only if $f\circ q$ is continuous
(Section 3.2 and Lemma 3.2.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 6, Propositions 16 and 17 of {cite}`Bourbaki1989`).
Moreover $G/H$ is Hausdorff if and only if $H$ is closed, and discrete if and
only if $H$ is open
(Lemma 3.2.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 6, Proposition 18 of {cite}`Bourbaki1989`). For a subgroup
$H$ that is not normal, the space $G/H$ of left cosets with the quotient
topology is a homogeneous space and $q$ is still open
(Remark 3.2.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition} Open subgroups of compact groups
:label: prop-compact-open-subgroups

Let $G$ be a topological group, not necessarily Hausdorff, such that every
open cover of $G$ has a finite subcover; for instance, a compact group. Every
open subgroup of $G$ has finite index, and if $U$ is an open subgroup of $G$,
every open subgroup of $U$, with the topology induced by $G$, has finite index
in $U$.
:::

:::{prf:proof}
If $U$ is an open subgroup of $G$, the space $G/U$ of left cosets is discrete,
since its points are the images of the open cosets $gU$ under the open
projection ({prf:ref}`prop-quotient-groups`). Every open cover of $G/U$
has a finite subcover, since $G/U$ is a continuous image of $G$, and a discrete
space with this property is finite. An open subgroup $U$ of $G$ is closed
({prf:ref}`prop-open-subgroups`(i)), so every open cover of $U$ has a
finite subcover, and with the topology induced by $G$ it is a topological group
({prf:ref}`prop-topological-subgroups`); the first assertion applied to
$U$ gives the second.
:::

:::{prf:theorem}
:label: thm-first-isomorphism-theorem

Let $f\colon G\to H$ be a continuous surjective homomorphism of topological
groups and $q\colon G\to G/\ker f$ the canonical projection. The homomorphism
$f_1\colon G/\ker f\to H$ with $f=f_1\circ q$ is a continuous isomorphism, and
it is a topological isomorphism if and only if $f$ is open
(Theorem 3.2.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 8, Definition 1 and Proposition 24 of {cite}`Bourbaki1989`).
Außenhofer, Dikranjan and Giordano Bruno call this the Frobenius theorem. If
$G$ is compact and $H$ is Hausdorff, then $f_1$ is a topological isomorphism,
and so $f$ is open (Chapter III, §2, no. 8, Remark 1 of {cite}`Bourbaki1989`). For
continuous homomorphisms that are not surjective, see also
{prf:ref}`prop-strict-morphisms`.
:::

:::{prf:proposition} Quotient homomorphisms are open
:label: prop-quotient-homomorphisms-open

Let $f\colon G\to H$ be a continuous surjective homomorphism of topological
groups. Then $f$ is open if and only if it is a quotient map, that is, a subset
$V$ of $H$ is open if and only if $f^{-1}(V)$ is open in $G$.
:::

:::{prf:proof}
If $f$ is open and $f^{-1}(V)$ is open, then $V=f(f^{-1}(V))$ is open, since
$f$ is surjective; and $f^{-1}(V)$ is open for open $V$ by continuity.
Conversely, let $f$ be a quotient map and $U\subseteq G$ open. Then
$f^{-1}(f(U))=U\ker f$ is open ({prf:ref}`prop-translations`), so
$f(U)$ is open.
:::

:::{prf:proposition} Strict morphisms
:label: prop-strict-morphisms

Let $f\colon G\to H$ be a continuous homomorphism of topological groups, with
$f(G)$ carrying the topology induced by $H$; let $q\colon G\to G/\ker f$ be the
canonical projection, $G/\ker f$ carrying the quotient topology, and
$\bar f\colon G/\ker f\to H$ the injective homomorphism with $f=\bar f\circ q$.
The homomorphism $f$ is a *strict morphism* if the bijective homomorphism
of $G/\ker f$ onto $f(G)$ induced by $f$ is a topological isomorphism
(Chapter III, §2, no. 8, Definition 1 of {cite}`Bourbaki1989`). The following are
equivalent (for (i), (iii) and (v),
Chapter III, §2, no. 8, Proposition 24 of {cite}`Bourbaki1989`):

1. $f$ is a strict morphism;
1. $\bar f$ is a topological embedding;
1. $f$ maps open subsets of $G$ to open subsets of $f(G)$;
1. the map $G\to f(G)$ induced by $f$ is a quotient map;
1. for every neighbourhood $U$ of $e_G$, $f(U)$ is a neighbourhood of
   $e_H$ in $f(G)$.
:::

:::{prf:proof}
Statements (i) and (ii) say the same thing, since $\bar f$ is the composite of
the bijection of (i) with the inclusion of $f(G)$ in $H$, and $f(G)$ carries
the topology induced by $H$. With this topology $f(G)$ is a topological group
({prf:ref}`prop-topological-subgroups`), and $f$ induces a continuous
surjective homomorphism $f'\colon G\to f(G)$. By
{prf:ref}`thm-first-isomorphism-theorem`, applied to $f'$, (i) holds if and
only if $f'$ is open, which is (iii); and $f'$ is open if and only if it is a
quotient map ({prf:ref}`prop-quotient-homomorphisms-open`), which is
(iv). Finally, (iii) and (v) are equivalent by
{prf:ref}`prop-continuous-homomorphisms`, applied to $f'$.
:::

:::{prf:remark}
:label: rem-strict-morphisms

Bourbaki states (v) with neighbourhoods of $e_H$ in $H$; the proof, through
Proposition 15 of no. 5 applied to the action of $G$ on $f(G)$, gives it with
neighbourhoods in $f(G)$, as here
(Chapter III, §2, no. 8, Proposition 24 of {cite}`Bourbaki1989`). The notion of
strict morphism of {prf:ref}`prop-strict-morphisms` differs from that of a strict morphism in a quasi-abelian category
(compare {prf:ref}`def-strict-morphism`): in the quasi-abelian category of
Hausdorff abelian topological groups the image of a morphism is the closure of
its set-theoretic image, and a morphism is strict in that sense if and only if
it is a strict morphism with closed image (see also
{prf:ref}`prop-hausdorff-abelian-quasi-abelian`).
:::

:::{prf:corollary} Products of strict morphisms
:label: cor-strict-morphisms-products

Let $f\colon G\to H$ and $f'\colon G'\to H'$ be continuous homomorphisms of
topological groups. Then $f\times f'\colon G\times G'\to H\times H'$ is a strict
morphism if and only if $f$ and $f'$ are strict morphisms.
:::

:::{prf:proof}
The image of $f\times f'$ is $f(G)\times f'(G')$, whose topology, induced by
$H\times H'$, is the product topology. If $f$ and $f'$ are strict, then for
open $U\subseteq G$ and $U'\subseteq G'$ the set
$(f\times f')(U\times U')=f(U)\times f'(U')$ is open in $f(G)\times f'(G')$;
every open subset of $G\times G'$ is a union of such products, and images
preserve unions, so $f\times f'$ satisfies condition (iii) of
{prf:ref}`prop-strict-morphisms`
(Chapter III, §2, no. 8, Proposition 24 of {cite}`Bourbaki1989`). Conversely, if
$f\times f'$ is strict and $U\subseteq G$ is open, then
$(f\times f')(U\times G')=f(U)\times f'(G')$ is open in $f(G)\times f'(G')$, so
$f(U)$, its image under the open projection onto the first factor, is open in
$f(G)$; similarly for $f'$.
:::

:::{prf:theorem} Isomorphism theorems
:label: thm-isomorphism-theorems

Let $G$ be a topological group, $N$ a normal subgroup and $q\colon G\to G/N$
the canonical projection; quotients carry the quotient topology. Then the
following hold (Theorem 3.2.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 7, Proposition 20 and Corollary to
Proposition 22 of {cite}`Bourbaki1989`).

1. For every subgroup $H$ of $G$, the map $HN/N\to q(H)$, $xN\mapsto q(x)$,
   is a topological isomorphism.
1. For every normal subgroup $H\supseteq N$, the map
   $G/H\to(G/N)/(H/N)$ is a topological isomorphism, and $q(H)$ is closed if
   $H$ is closed.
1. For every subgroup $H$, the map $H/(H\cap N)\to HN/N$ is a continuous
   isomorphism, which is a topological isomorphism if and only if the
   restriction of $q$ to $H$ is open onto $HN/N$.

The map in (iii) need not be a topological isomorphism: for
$G=\mathbb{R}$, $N=\mathbb{Z}$ and $H=\theta\mathbb{Z}$ with $\theta$
irrational, $H/(H\cap N)$ is discrete while $(H+N)/N$ is not
(Chapter III, §2, no. 7 of {cite}`Bourbaki1989`). It is a topological isomorphism
when $N$ is compact and $H$ is closed
(Chapter III, §4, no. 1, Corollary 3 to Proposition 1 of {cite}`Bourbaki1989`).
:::

:::{prf:definition} Short exact sequences
:label: def-short-exact-sequence-topological-groups

A *short exact sequence* of topological groups
$$
1\longrightarrow A\xrightarrow{\ \varphi\ }B\xrightarrow{\ \psi\ }C\longrightarrow1
$$
consists of topological groups $A$, $B$ and $C$, a homomorphism
$\varphi\colon A\to B$ that is a homeomorphism of $A$ onto a closed subgroup of
$B$, and a continuous, open and surjective homomorphism $\psi\colon B\to C$ with
$\ker\psi=\varphi(A)$; the group $B$ is then an *extension* of $C$ by $A$.
Bello, Chasco, Domínguez and Tkachenko define the extensions of topological
abelian groups as the algebraic short exact sequences in which $\varphi$ and
$\psi$ are continuous, and open as maps onto their images
(Section 1 of {cite}`BelloChascoDominguezTkachenko2016`). When $C$ is Hausdorff the
two definitions agree for abelian groups, since $\varphi(A)=\psi^{-1}(e_C)$ is
then closed in $B$.
:::

:::{prf:proposition} Extensions by closed normal subgroups
:label: prop-closed-normal-subgroup-extension

Let $G$ be a topological group and $N$ a closed normal subgroup of $G$, with
the induced topology. The inclusion of $N$ in $G$ and the canonical projection
of $G$ onto $G/N$ form a short exact sequence of topological groups
$$
1\longrightarrow N\longrightarrow G\longrightarrow G/N\longrightarrow1 .
$$
:::

:::{prf:proof}
The inclusion is a homeomorphism of $N$ onto the closed subgroup $N$ of $G$, by
the definition of the induced topology. The canonical projection is continuous,
open and surjective ({prf:ref}`prop-quotient-groups`), and its kernel is
$N$.
:::

:::{prf:proposition} Short exact sequences up to isomorphism
:label: prop-short-exact-sequence-quotient

Let $1\to A\xrightarrow{\varphi}B\xrightarrow{\psi}C\to1$ be a short exact
sequence of topological groups. Then $N=\varphi(A)$ is a closed normal subgroup
of $B$, $\varphi$ is a topological isomorphism of $A$ onto $N$, and $\psi$
induces a topological isomorphism of $B/N$ onto $C$
(Theorem 3.2.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). In particular $C$
is Hausdorff, and $B$ is Hausdorff if and only if $A$ is.
:::

:::{prf:proof}
The subgroup $N$ is closed, by definition, and normal, being the kernel of
$\psi$; and $\varphi$ is a homeomorphism of $A$ onto $N$, by definition. Since
$\psi$ is open, it induces a topological isomorphism of $B/N$ onto $C$
({prf:ref}`thm-first-isomorphism-theorem`), so $C$ is Hausdorff
({prf:ref}`prop-quotient-groups`). If $B$ is Hausdorff, so is its
subspace $N$, which is homeomorphic to $A$. If $A$ is Hausdorff, then
$\{e_B\}$ is closed in $N$, and $N$ is closed in $B$, so $\{e_B\}$ is closed in
$B$, and $B$ is Hausdorff ({prf:ref}`prop-quotient-groups`, for the
trivial subgroup).
:::

:::{prf:definition} Topological abelianisation
:label: def-topological-abelianisation

Let $G$ be a topological group and $[G,G]$ its commutator subgroup, the
subgroup generated by the commutators $xyx^{-1}y^{-1}$ with $x,y\in G$. Its
closure $\overline{[G,G]}$ is a closed normal subgroup of $G$
({prf:ref}`prop-closures-in-groups`), and the *topological
abelianisation* of $G$ is the quotient
$$
G^{\mathrm{ab}}=G/\overline{[G,G]}
$$
with the quotient topology; for profinite groups, see
Chapter IV, §1, Exercise 5 of {cite}`Neukirch1999`. It is a Hausdorff abelian
topological group ({prf:ref}`prop-quotient-groups`). If $[G,G]$ is
closed, for instance if $G$ is discrete, it is the quotient $G/[G,G]$. Gao and
Xuan use the name for one such quotient, of a completion of a free group
(the paragraph after the proof of Corollary 4.2 of {cite}`GaoXuan2014`).
:::

:::{prf:proposition} Universal property of the topological abelianisation
:label: prop-topological-abelianisation

Let $G$ be a topological group and $q\colon G\to G^{\mathrm{ab}}$ the canonical
projection. For every continuous homomorphism $f$ of $G$ into a Hausdorff
abelian topological group $A$ there is a unique homomorphism
$\bar f\colon G^{\mathrm{ab}}\to A$ with $f=\bar f\circ q$, and $\bar f$ is
continuous. For profinite groups $G$ and $A$ this is
Chapter IV, §1, Exercise 5 of {cite}`Neukirch1999`. Consequently every continuous
homomorphism $g\colon G\to H$ of topological groups induces a continuous
homomorphism $G^{\mathrm{ab}}\to H^{\mathrm{ab}}$.
:::

:::{prf:proof}
Since $A$ is abelian, $\ker f$ contains every commutator, and since $A$ is
Hausdorff, $\ker f=f^{-1}(e_A)$ is closed; so $\ker f$ contains
$\overline{[G,G]}$. Hence $f$ factors through $q$, in a unique way because $q$
is surjective, and the factor is continuous
({prf:ref}`prop-quotient-groups`). For the last assertion take for $f$
the composite of $g$ with the projection of $H$ onto $H^{\mathrm{ab}}$.
:::

:::{prf:example} Commutator subgroups that are not closed
:label: ex-commutator-subgroup-not-closed

Let $\pi\colon\mathbb{R}\to\mathbb{T}=\mathbb{R}/\mathbb{Z}$ be the canonical
projection and $\theta$ an irrational number. With the multiplication
$$
(x_1,x_2,t_1,t_2)(x_1',x_2',t_1',t_2')
=\bigl(x_1+x_1',\,x_2+x_2',\,t_1+t_1'+\pi(x_2x_1'),\,t_2+t_2'+\pi(\theta x_2x_1')\bigr)
$$
the space $G=\mathbb{R}^2\times\mathbb{T}^2$ is a topological group whose
commutator subgroup is not closed
(Chapter III, §4, Exercise 20 of {cite}`Bourbaki1989`). Precisely,
$[G,G]=\{0\}\times L$ with $L=\{(\pi(r),\pi(\theta r)):r\in\mathbb{R}\}$, the
closure of $[G,G]$ is $\{0\}\times\mathbb{T}^2$, and $G^{\mathrm{ab}}$ is
topologically isomorphic to $\mathbb{R}^2$, while the quotient $G/[G,G]$ is
not Hausdorff. Another example is the orthogonal group $\mathrm{O}_2(\mathbb{Q})$
with the topology induced by $\mathbb{Q}^4$: its commutator subgroup is not
closed, and the closure is $\mathrm{SO}_2(\mathbb{Q})$
(Chapter III, §2, Exercise 6 of {cite}`Bourbaki1989`).
:::

:::{prf:proof}
For the first group, let $g=(x_1,x_2,t_1,t_2)$ and
$g'=(x_1',x_2',t_1',t_2')$. The elements $(0,0,s_1,s_2)$ are central, and $gg'$
is the product of $g'g$ and $(0,0,\pi(r),\pi(\theta r))$ with
$r=x_2x_1'-x_2'x_1$, so this central element is the commutator
$gg'g^{-1}g'^{-1}$. Every real number is a value of $r$, and $L$ is a subgroup
of $\mathbb{T}^2$, so $[G,G]=\{0\}\times L$. The closure $\overline{L}$ contains
the elements $(\pi(n),\pi(\theta n))=(0,\pi(\theta n))$ for $n\in\mathbb{Z}$;
the subgroup $\pi(\theta\mathbb{Z})$ of the circle group $\mathbb{T}$ is
infinite, hence dense ({prf:ref}`ex-subgroups-of-reals`), so
$\{0\}\times\mathbb{T}\subseteq\overline{L}$. Since $\overline{L}$ is a subgroup
({prf:ref}`prop-closures-in-groups`) and $\pi$ is surjective,
$\overline{L}=\mathbb{T}^2$. But $L\neq\mathbb{T}^2$: if
$(\pi(r),\pi(\theta r))=(0,\pi(\tfrac12))$, then $r$ is an integer and
$\theta r-\tfrac12$ is an integer, so $r\neq0$ and $\theta$ is rational. Finally
$(x_1,x_2,t_1,t_2)\mapsto(x_1,x_2)$ is a continuous, open and surjective
homomorphism of $G$ onto $\mathbb{R}^2$ with kernel $\{0\}\times\mathbb{T}^2$
({prf:ref}`thm-first-isomorphism-theorem`), and $G/[G,G]$ is not Hausdorff,
since $[G,G]$ is not closed ({prf:ref}`prop-quotient-groups`).

Now let $G=\mathrm{O}_2(\mathbb{Q})$. The elements of $\mathrm{SO}_2(\mathbb{Q})$ are
rotations and commute with each other, and the other elements of $G$ are
reflections. If $\sigma$ is a reflection and $\rho$ a rotation, then
$\sigma\rho\sigma^{-1}=\rho^{-1}$, so $\sigma\rho\sigma^{-1}\rho^{-1}=\rho^{-2}$; and
if $\sigma$ and $\tau$ are reflections, then $\sigma\tau$ is a rotation and
$\sigma\tau\sigma^{-1}\tau^{-1}=(\sigma\tau)^2$. So
$[G,G]=\{\rho^2:\rho\in\mathrm{SO}_2(\mathbb{Q})\}$. The rotation by $\pi/2$ lies in
$\mathrm{SO}_2(\mathbb{Q})$ but not in $[G,G]$, since the rotations of which it is the
square, those by $\pi/4$ and $5\pi/4$, have irrational entries. There are
infinitely many pairs $(a,b)$ of rational numbers with $a^2+b^2=1$, and at most
two rotations have the same square, so $[G,G]$ is an infinite subgroup of the
circle group $\mathrm{SO}_2(\mathbb{R})$, hence dense in it
({prf:ref}`ex-subgroups-of-reals`). So $[G,G]$ is dense in
$\mathrm{SO}_2(\mathbb{Q})$, which is closed in $G$, as the kernel of the
determinant.
:::

:::{prf:proposition} Products
:label: prop-product-groups

The product $G=\prod_{i\in I}G_i$ of a family of topological groups, with the
product topology, is a topological group; the sets
$U_{j_1}\times\cdots\times U_{j_n}\times\prod_{i\notin J}G_i$, for finite
$J=\{j_1,\dots,j_n\}\subseteq I$ and $U_j\in\mathcal{V}(e_{G_j})$, form a basis
of neighbourhoods of the identity
(Proposition 3.3.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §2, no. 9, Definition 2 of {cite}`Bourbaki1989`). The subgroup of
elements with only finitely many coordinates different from the identity is
dense (Chapter III, §2, no. 9, Proposition 25 of {cite}`Bourbaki1989`), and for
normal subgroups $H_i$ of $G_i$ the groups $G/\prod_iH_i$ and
$\prod_i(G_i/H_i)$ are topologically isomorphic
(Chapter III, §2, no. 9, Corollary to Proposition 26 of {cite}`Bourbaki1989`).
The product topology is the coarsest group topology on $G$ for which the
projections are continuous
(Definition 3.3.2 and Example 3.3.3(b) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
For countable products of Polish groups, see also
{prf:ref}`prop-products`.
:::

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
