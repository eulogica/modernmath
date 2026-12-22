---
description: "Profinite groups are inverse limits of finite groups: definition, the p-adic integers, Galois groups, profinite completions and free profinite groups."
---

(sec-profinite)=
# Profinite groups

A *profinite group* is a topological group that is an inverse limit of finite groups
with the discrete topology ({prf:ref}`def-inverse-limit` and
{prf:ref}`def-profinite-group`). Its elements are the
compatible families of elements of these finite groups. Equivalently, it is a compact
Hausdorff group that is totally disconnected ({prf:ref}`thm-profinite-characterisation`).

For example, a $p$-adic integer is a family of residues modulo $p,p^2,p^3,\dots$ in
which each residue reduces to the previous one, and two families are added term by
term ({prf:ref}`ex-p-adic-integers`). Every integer gives such a family: for $p=2$, the
integer $-1$ is the family of the residues $1,3,7,15,\dots$ modulo $2,4,8,16,\dots$.

This entry contains:

- {prf:ref}`def-profinite-group`: profinite groups and pro-$p$ groups;
- {prf:ref}`thm-profinite-characterisation`: the characterisation by compactness and
  total disconnectedness;
- {prf:ref}`prop-profinite-subgroups`, {prf:ref}`prop-profinite-closed-intersection` and
  {prf:ref}`cor-profinite-closed-normal-intersection`: open and closed subgroups, and
  quotients;
- {prf:ref}`ex-p-adic-integers`: the $p$-adic integers and the group
  $\widehat{\mathbb{Z}}$;
- {prf:ref}`prop-profinite-completion`: completions of residually finite groups;
- {prf:ref}`thm-galois-profinite`: Galois groups and the Galois correspondence;
- {prf:ref}`rem-profinite-polish`: the profinite groups that are Polish;
- [](#sec-free-profinite-groups): also the completions of free groups, the Schreier
  formula and Frattini covers;
- [](#sec-relative-pro-p-completions): completions that keep a finite quotient of the
  group;
- [](#sec-fibre-products-finite-perfect): subgroups of free profinite groups obtained
  from a finite perfect group;
- [](#sec-nonindicable-subgroup): the example given by the alternating group $A_5$.

Profinite groups include the completions of residually finite groups in
their profinite topology and the Galois groups of infinite Galois
extensions, whose closed subgroups correspond to the intermediate fields. Every
closed subgroup of a profinite group is an intersection of open subgroups.

The last four subsections treat free profinite groups and the abstract finitely
generated subgroups that they contain. Their main results come from a preprint of
Lupini posted on Zenodo {cite}`LupiniNonindicable2026`, which has not been refereed: a
finitely presented subgroup of the free profinite group of rank two whose
abelianisation is finite and nontrivial ({prf:ref}`thm-nonindicable-subgroup`), so
that free profinite groups of rank at least two are not locally indicable
({prf:ref}`cor-free-profinite-not-locally-indicable`). The results credited to the
preprint are proved below by its arguments.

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

:::{prf:proposition} Closed subgroups as intersections of open subgroups
:label: prop-profinite-closed-intersection

Let $G$ be a profinite group. Every closed subgroup $H$ of $G$ is the
intersection of the open subgroups of $G$ that contain $H$
(Proposition 2.1.4(d) of {cite}`RibesZalesskii2010`).
:::

:::{prf:proof}
The open normal subgroups $U$ of $G$ form a basis of neighbourhoods of $e_G$
({prf:ref}`thm-profinite-characterisation`), so $H$, being closed, is the
intersection of the sets $HU$ ({prf:ref}`prop-closures-in-groups`). Since
$U$ is normal, $HU$ is a subgroup, and it is open because it contains $U$
({prf:ref}`prop-operations-open-subgroups`(i)).
:::

:::{prf:corollary} Closed normal subgroups
:label: cor-profinite-closed-normal-intersection

Every closed normal subgroup $H$ of a profinite group $G$ is the intersection
of the open normal subgroups of $G$ that contain $H$
(Proposition 2.1.4(d) of {cite}`RibesZalesskii2010`).
:::

:::{prf:proof}
In the proof of {prf:ref}`prop-profinite-closed-intersection` the
subgroups $HU$ are normal when $H$ is.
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

(sec-free-profinite-groups)=
## Free profinite groups, Sylow subgroups and projectivity

The following subsections concern free profinite groups and the abstract finitely
generated subgroups that they contain. This one gathers the notions of the theory of
profinite groups on which they rest: free profinite and free pro-$p$ groups, the
completions of an abstract group, Sylow subgroups, projective profinite groups and
Frattini covers, as Ribes and Zalesskii present them {cite}`RibesZalesskii2010`. In
these subsections a homomorphism between profinite groups is continuous, while a
homomorphism whose domain is an abstract group carries no continuity requirement; a
subset of a profinite group *topologically generates* the closed subgroup that
it generates; $C_m$ is a cyclic group of order $m$, $F_d$ is the abstract free group of
rank $d$, and $G_{\mathrm{ab}}=G/[G,G]$ is the abelianisation of an abstract group $G$.

:::{prf:definition} Free profinite groups
:label: def-free-profinite-group

Let $G$ be a profinite group. A subset $Y$ of $G$ *converges to $e$* if every
open subgroup of $G$ contains all but finitely many elements of $Y$; a map from a set
to $G$ converges to $e$ if its image does
(Section 3.3 of {cite}`RibesZalesskii2010`). Let $X$ be a set. A *free profinite group
on $X$* is a profinite group $F$ that contains $X$ as a subset converging to $e$ and
such that, for every profinite group $G$ and every map $\mu\colon X\to G$ converging to
$e$ whose image topologically generates $G$, there is a unique continuous homomorphism
$F\to G$ extending $\mu$ (Section 3.3 and Lemma 3.3.4 of {cite}`RibesZalesskii2010`). A
*free pro-$p$ group on $X$*, for a prime $p$, is defined in the same way, with
pro-$p$ groups in place of profinite groups. These groups exist and are unique up to an
isomorphism that is the identity on $X$ (Proposition 3.3.2 and
Section 3.3 of {cite}`RibesZalesskii2010`); $X$ is a *basis* of $F$, and the cardinality of
a basis, which does not depend on the basis, is the *rank* of $F$
(Lemma 3.3.5(a) of {cite}`RibesZalesskii2010`). For a positive integer $d$, $\widehat{F}_d$
denotes the free profinite group of rank $d$.
:::

:::{prf:definition} Profinite and pro-$p$ completions
:label: def-pro-p-completion

Let $G$ be an abstract group and $p$ a prime. The *pro-$p$ completion*
$G^{\widehat{p}}$ of $G$ is the inverse limit of the finite $p$-groups $G/N$, for $N$
the normal subgroups of $G$ of finite $p$-power index, and the *profinite
completion* $\widehat{G}$ of $G$ is the inverse limit of the finite groups $G/N$, for
$N$ the normal subgroups of $G$ of finite index, with the quotient maps $G/N\to G/N'$
for $N\le N'$; each comes with the homomorphism from $G$ whose components are the
quotient maps $G\to G/N$, and its image is dense
(Example 2.1.6 and Section 3.2 of {cite}`RibesZalesskii2010`). Every homomorphism $\varphi$
from $G$ to a pro-$p$ group (respectively, a profinite group) $P$ is the composite of
this homomorphism and a unique continuous homomorphism from $G^{\widehat{p}}$
(respectively, $\widehat{G}$) to $P$ (Lemma 3.2.1 of {cite}`RibesZalesskii2010`): indeed
$\varphi^{-1}(U)$ is a normal subgroup of $G$ of finite $p$-power (respectively,
finite) index for every open normal subgroup $U$ of $P$, so that $\varphi$ is continuous
for the topology on $G$ to which that lemma refers. For a residually finite group this is the
completion in the profinite topology (Section 3.2 of {cite}`RibesZalesskii2010`) (compare
{prf:ref}`prop-profinite-completion`).
:::

:::{prf:proposition} Propositions 3.3.6 and 3.3.15 of {cite}`RibesZalesskii2010`
:label: prop-free-group-completions

Let $\Phi$ be an abstract free group on a finite set $X$ and let $p$ be a prime. The
canonical homomorphisms from $\Phi$ to $\widehat{\Phi}$ and to $\Phi^{\widehat{p}}$ are
injective, $\widehat{\Phi}$ is a free profinite group on $X$, and $\Phi^{\widehat{p}}$
is a free pro-$p$ group on $X$. In particular the profinite completion of $F_d$ is
$\widehat{F}_d$, and the pro-$p$ completion of an abstract free group of finite rank $r$
is a free pro-$p$ group of rank $r$.
:::

:::{prf:proof}
If $X$ is empty there is nothing to prove. Otherwise
(Proposition 3.3.15 of {cite}`RibesZalesskii2010`), applied to the cyclic group $C_p$ of
order $p$ and to the class of finite $p$-groups, which contains every finite group
whose composition factors are all of order $p$, shows that $\Phi$ is residually a
finite $p$-group: the normal subgroups of $\Phi$ of finite $p$-power index meet in
$\{e\}$. This intersection is the kernel of the canonical homomorphism to
$\Phi^{\widehat{p}}$, and it contains the kernel of the canonical homomorphism to
$\widehat{\Phi}$. By Proposition 3.3.6 of {cite}`RibesZalesskii2010`, applied to the class
of all finite groups and to the class of finite $p$-groups, $\widehat{\Phi}$ and
$\Phi^{\widehat{p}}$ are free on $X$.
:::

:::{prf:proposition} Lemma 3.3.11 of {cite}`RibesZalesskii2010`
:label: prop-free-profinite-retract

Let $F$ be a free profinite group on a set $X$ and let $Y\subseteq X$. The closed
subgroup $F_Y$ of $F$ topologically generated by $Y$ is a free profinite group on
$Y$, and there is a continuous homomorphism $\rho\colon F\to F_Y$ with $\rho(y)=y$ for
$y\in Y$, $\rho(x)=e$ for $x\in X\setminus Y$ and $\rho(g)=g$ for $g\in F_Y$. In
particular, if $X$ has at least two elements, $F$ has a closed subgroup isomorphic to
$\widehat{F}_2$, and if $2\le d\le d'$ are integers, $\widehat{F}_d$ is isomorphic to a
closed subgroup of $\widehat{F}_{d'}$.
:::

:::{prf:proof}
Let $F'$ be a free profinite group on $Y$. The map from $X$ to $F'$ that is the
identity on $Y$ and sends $X\setminus Y$ to $e$ converges to $e$ and has an image
that topologically generates $F'$, so it extends to a continuous homomorphism
$\varphi\colon F\to F'$; and the inclusion of $Y$ in $F$ extends to a continuous
homomorphism $\sigma\colon F'\to F$, with $\varphi\sigma$ the identity of $F'$
(Lemma 3.3.11 and its proof of {cite}`RibesZalesskii2010`). Thus $\sigma$ is injective,
and being continuous on a compact group it is a topological isomorphism onto its
image, which is closed and topologically generated by $Y$, hence equal to $F_Y$. The
homomorphism $\rho=\sigma\varphi$ has the stated values. The last assertions follow by
choosing $Y$ with two elements, and with $d$ elements in a basis of $d'$ elements.
:::

:::{prf:theorem} Schreier formula, Theorem 3.6.2 of {cite}`RibesZalesskii2010`
:label: thm-profinite-schreier

Let $d$ be a positive integer and let $U$ be an open subgroup of $\widehat{F}_d$. Then
$U$ is a free profinite group of rank $1+[\widehat{F}_d:U](d-1)$.
:::

:::{prf:definition} Index, order and Sylow subgroups
:label: def-profinite-sylow

A *supernatural number* is a formal product $\prod_pp^{n(p)}$ over the primes $p$,
where each $n(p)$ is a nonnegative integer or $\infty$; divisibility, products and least
common multiples of supernatural numbers are defined exponent by exponent. Let $G$ be a
profinite group and $H$ a closed subgroup. The *index* $[G:H]$ is the least common
multiple of the indices $[G/U:HU/U]$, for $U$ the open normal subgroups of $G$, and the
*order* of $G$ is $\#G=[G:\{e\}]$; for an open subgroup the index is the usual one
(Section 2.3 and Proposition 2.3.2 of {cite}`RibesZalesskii2010`). The group $G$ is a pro-$p$
group, for a prime $p$, exactly when $\#G$ is a power of $p$ (possibly
$p^\infty$) (Section 2.3 of {cite}`RibesZalesskii2010`). A *Sylow $p$-subgroup* of $G$
is a closed subgroup $P$ of $G$ that is a pro-$p$ group and whose index $[G:P]$ is not
divisible by $p$ (Section 2.3 of {cite}`RibesZalesskii2010`).
:::

:::{prf:theorem} Sylow, Corollary 2.3.6 of {cite}`RibesZalesskii2010`
:label: thm-profinite-sylow

Let $G$ be a profinite group and $p$ a prime. Then $G$ has a Sylow $p$-subgroup, every
closed subgroup of $G$ that is a pro-$p$ group is contained in a Sylow $p$-subgroup,
and any two Sylow $p$-subgroups of $G$ are conjugate.
:::

:::{prf:lemma} Exercise 2.3.3(b) of {cite}`RibesZalesskii2010`
:label: lem-sylow-image

Let $\rho\colon K\to E$ be a continuous epimorphism of profinite groups, let $p$ be a
prime and let $L$ be a Sylow $p$-subgroup of $K$. Then $\rho(L)$ is a Sylow
$p$-subgroup of $E$.
:::

:::{prf:proof}
The argument is the one given in proof of Proposition 3.3 of {cite}`LupiniNonindicable2026`.
The subgroup $\rho(L)$ is compact, hence closed. Let $U$ be an open normal subgroup of
$E$ and $V=\rho^{-1}(U)$, an open normal subgroup of $K$. The homomorphism $\rho$
induces an isomorphism $K/V\to E/U$ that maps $LV/V$ onto $\rho(L)U/U$, so
$[E/U:\rho(L)U/U]=[K/V:LV/V]$, which divides $[K:L]$ by the definition of the index.
Taking the least common multiple over $U$, $[E:\rho(L)]$ divides $[K:L]$, and so is not
divisible by $p$. Moreover $\rho(L)U/U\cong L/(L\cap V)$ is a finite quotient of $L$
by an open normal subgroup, hence a $p$-group, since $\#L$ is a power of $p$ and
$\#L=[L:L\cap V]\,\#(L\cap V)$ (Proposition 2.3.2(d) of {cite}`RibesZalesskii2010`). As the
subgroups $\rho(L)\cap U$ form a basis of open normal subgroups of $\rho(L)$,
$\#\rho(L)$ is a power of $p$ (Proposition 2.3.2(c) of {cite}`RibesZalesskii2010`), and
$\rho(L)$ is a Sylow $p$-subgroup of $E$.
:::

:::{prf:definition} Projective profinite groups
:label: def-projective-profinite-group

A profinite group $P$ is *projective* if for all continuous epimorphisms
$\varphi\colon P\to B$ and $\alpha\colon A\to B$ of profinite groups there is a
continuous homomorphism $\psi\colon P\to A$ with $\alpha\psi=\varphi$
(Section 7.6 of {cite}`RibesZalesskii2010`). It suffices to require this when $A$ is finite
(Lemma 7.6.1 of {cite}`RibesZalesskii2010`).
:::

:::{prf:theorem} Corollary 7.7.6 of {cite}`RibesZalesskii2010`
:label: thm-projective-sylow-free

A profinite group is projective if and only if, for every prime $p$, its Sylow
$p$-subgroups are free pro-$p$ groups.
:::

:::{prf:lemma} Lemma 7.6.3(a) and its proof of {cite}`RibesZalesskii2010`
:label: lem-projective-closed-subgroup-free

Let $K$ be a projective profinite group topologically generated by $d$ elements, for
a positive integer $d$. Then there is a continuous epimorphism $q\colon\widehat{F}_d\to
K$, every such epimorphism has a continuous homomorphism $s\colon K\to\widehat{F}_d$
with $qs=\mathrm{id}_K$, and $K$ is topologically isomorphic to a closed subgroup of
$\widehat{F}_d$.
:::

:::{prf:proof}
Send a basis of $\widehat{F}_d$ to $d$ elements that topologically generate $K$; a
finite set converges to $e$, so this map extends to a continuous homomorphism
$q\colon\widehat{F}_d\to K$, whose image is compact, hence closed, and contains a
dense subset of $K$, so $q$ is surjective. Projectivity of $K$, applied to the
epimorphisms $\mathrm{id}_K\colon K\to K$ and $q$, gives $s$ with $qs=\mathrm{id}_K$.
Then $s$ is injective and continuous on a compact group, hence a topological
isomorphism onto the closed subgroup $s(K)$.
:::

:::{prf:definition} Frattini covers
:label: def-frattini-cover

The *Frattini subgroup* $\Phi(G)$ of a profinite group $G$ is the intersection
of the maximal open subgroups of $G$ (Section 2.8 of {cite}`RibesZalesskii2010`). A
continuous epimorphism $\varphi\colon K\to G$ of profinite groups is a *Frattini
cover* of $G$ if $\ker\varphi\subseteq\Phi(K)$ (Section 2.8, after
Lemma 2.8.15 of {cite}`RibesZalesskii2010`).
:::

(sec-relative-pro-p-completions)=
## Relative pro-$p$ completions

Let $\Gamma$ be an abstract group mapped onto a finite group with a kernel that is
free of finite rank. The relative pro-$p$ completion of $\Gamma$, in the form constructed
by Lupini {cite}`LupiniNonindicable2026`, keeps the finite quotient and replaces the
kernel by its pro-$p$ completion; it agrees with the relative pro-$p$ completion of
Hain and Matsumoto ({prf:ref}`rem-relative-completion-hain-matsumoto`). When $\Gamma$
is a free product of cyclic groups of orders prime to $p$, the Sylow $p$-subgroups of
the completion are free pro-$p$ groups
({prf:ref}`cor-relative-completion-cyclic`), although every homomorphism from
$\Gamma$ to a pro-$p$ group is trivial ({prf:ref}`rem-relative-completion-not-maximal`).

:::{prf:lemma}
:label: lem-characteristic-p-power-index

Let $R$ be a finitely generated abstract group and $p$ a prime. Every normal subgroup
of $R$ of finite $p$-power index contains a characteristic subgroup of $R$ of finite
$p$-power index.
:::

:::{prf:proof}
A subgroup $W$ of $R$ of finite index $n$ is the stabiliser of a point for the action
of $R$ on the $n$ cosets of $W$; numbering the cosets gives a homomorphism from $R$ to
the symmetric group on $n$ points, which is determined by the images of a finite
generating set of $R$. So there are finitely many such homomorphisms, and $R$ has
finitely many subgroups of index $n$. Let $U$ be a normal subgroup of $R$ of finite
$p$-power index. Automorphisms of $R$ preserve normality and index, so the orbit of
$U$ under the automorphism group of $R$ is finite, and its intersection $V$ is a
characteristic subgroup of $R$ contained in $U$. The group $R/V$ embeds in the product
of the finitely many quotients $R/W$, for $W$ in the orbit, which are finite
$p$-groups; so $V$ has finite $p$-power index.
:::

:::{prf:definition} Relative pro-$p$ completions, proof of Proposition 2.2 of {cite}`LupiniNonindicable2026`
:label: def-relative-pro-p-completion

Let $\theta\colon\Gamma\to S$ be an epimorphism from an abstract group onto a finite
group, let $R=\ker\theta$ and let $p$ be a prime. Let $\mathcal V$ be the set of
characteristic subgroups of $R$ of finite $p$-power index. Every $V\in\mathcal V$ is
normal in $\Gamma$, since conjugation by an element of $\Gamma$ restricts to an
automorphism of $R$, and $\mathcal V$ is closed under finite intersections. The
*relative pro-$p$ completion of $\Gamma$ along $\theta$* is the inverse limit

$$
E=\varprojlim_{V\in\mathcal V}\Gamma/V
$$

of the finite groups $\Gamma/V$, with the quotient maps $\Gamma/V\to\Gamma/V'$ for
$V\le V'$. It comes with the homomorphism $\iota\colon\Gamma\to E$ whose components
are the quotient maps $\Gamma\to\Gamma/V$, and with the continuous homomorphism
$\bar\theta\colon E\to S$ induced by the homomorphisms $\Gamma/V\to S$ that $\theta$
induces.
:::

:::{prf:remark}
:label: rem-relative-completion-hain-matsumoto

Hain and Matsumoto define the relative pro-$\ell$ completion of a discrete or profinite
group $\Gamma$ with respect to a continuous homomorphism with dense image to a profinite
group $P$ as the inverse limit of a system of profinite groups $G$, each receiving a
continuous homomorphism from $\Gamma$ with dense image and mapping continuously to $P$
with pro-$\ell$ kernel, compatibly with the given homomorphism
(Section 1 of {cite}`HainMatsumoto2009`); it has the corresponding universal property
(Section 2.1 of {cite}`HainMatsumoto2009`). Take $\ell=p$ and the epimorphism
$\theta\colon\Gamma\to S$ of {prf:ref}`def-relative-pro-p-completion`. The finite
members of their system are the quotients $\Gamma/N$ by the normal subgroups $N$ of
$\Gamma$ contained in $R$ with $R/N$ a finite $p$-group. Every member $G$ is the inverse
limit of its quotients by the open normal subgroups contained in the kernel of $G\to S$,
which is open, and these quotients are finite members of the system; so the inverse
limit of the whole system is the inverse limit of the groups $\Gamma/N$. Every
$V\in\mathcal V$ is such an $N$. If $R$ is finitely generated, every such $N$, being a
normal subgroup of $R$ of finite $p$-power index, contains a member of $\mathcal V$
({prf:ref}`lem-characteristic-p-power-index`); so $\mathcal V$ is cofinal among these
subgroups, and the inverse limit of the groups $\Gamma/N$ is $E$
(Lemma 1.1.9 of {cite}`RibesZalesskii2010`), compatibly with the maps from $\Gamma$ and to $S$.
Thus, for $R$ finitely generated, the relative pro-$p$ completion of $\Gamma$ with respect
to $\theta$ in the sense of Hain and Matsumoto is $E$.
:::

:::{prf:proposition} Proposition 2.2 of {cite}`LupiniNonindicable2026`
:label: prop-relative-pro-p-completion

Let $\theta\colon\Gamma\to S$ be an epimorphism from an abstract group onto a finite
group whose kernel $R$ is a free group of finite rank, let $p$ be a prime, and let $E$,
$\iota$ and $\bar\theta$ be as in {prf:ref}`def-relative-pro-p-completion`. Then:

- (i) $E$ is a profinite group, $\iota$ is injective with dense image, $\bar\theta$ is a
  continuous epimorphism with $\bar\theta\iota=\theta$, and the restriction of $\iota$
  to $R$ extends to a topological isomorphism from $R^{\widehat{p}}$ onto
  $\ker\bar\theta$;
- (ii) if $T$ is a Sylow $p$-subgroup of $S$ and $\Delta=\theta^{-1}(T)$, then
  $\bar\theta^{-1}(T)$ is a Sylow $p$-subgroup of $E$, and the restriction of $\iota$ to
  $\Delta$ extends to a topological isomorphism from $\Delta^{\widehat{p}}$ onto
  $\bar\theta^{-1}(T)$;
- (iii) if moreover $\Delta$ is a free group, then it has finite rank $r$ and every Sylow
  $p$-subgroup of $E$ is a free pro-$p$ group of rank $r$.
:::

:::{prf:proof}
Since $R$ is finitely generated and has finite index in $\Gamma$, the groups $\Gamma$ and
$\Delta$ are finitely generated. The group $E$ is an inverse limit of finite groups,
hence profinite. The composite of $\iota$ with each projection $E\to\Gamma/V$ is
surjective; so $\iota(\Gamma)$ and $E$ have the same images in all the groups
$\Gamma/V$, and $\iota(\Gamma)$ is dense (Corollary 1.1.8 of {cite}`RibesZalesskii2010`).
The homomorphism $\bar\theta$ factors through a projection, so it is continuous, and
$\bar\theta\iota=\theta$, which is surjective.

The kernel of $\bar\theta$ consists of the elements of $E$ whose components lie in the
subgroups $R/V$, so it is the inverse limit of the groups $R/V$. By
{prf:ref}`lem-characteristic-p-power-index`, $\mathcal V$ is cofinal among the normal
subgroups of $R$ of finite $p$-power index, so this inverse limit is $R^{\widehat{p}}$
(Lemma 1.1.9 of {cite}`RibesZalesskii2010`), compatibly with the maps from $R$. The kernel of
$\iota$ is $\bigcap_{V\in\mathcal V}V$. Every normal subgroup of $R$ of finite
$p$-power index contains a member of $\mathcal V$, and these normal subgroups meet in
$\{e\}$ because the canonical homomorphism from the free group $R$ of finite rank to
$R^{\widehat{p}}$ is injective ({prf:ref}`prop-free-group-completions`); so
$\iota$ is injective. This proves (i).

For (ii), every $V\in\mathcal V$ is contained in $R\le\Delta$ and normal in $\Delta$, and
$\Delta/V$ is an extension of the finite $p$-group $R/V$ by $\Delta/R\cong T$, so it is
a finite $p$-group. Conversely, let $W$ be a normal subgroup of $\Delta$ of finite
$p$-power index. Then $W\cap R$ is normal in $R$, and $R/(W\cap R)$ embeds in
$\Delta/W$, so its order is a power of $p$; {prf:ref}`lem-characteristic-p-power-index`
gives $V\in\mathcal V$ with $V\le W\cap R\le W$. Thus $\mathcal V$ is cofinal among the
normal subgroups of $\Delta$ of finite $p$-power index, and $\varprojlim_{V\in\mathcal
V}\Delta/V$ is $\Delta^{\widehat{p}}$ (Lemma 1.1.9 of {cite}`RibesZalesskii2010`). An element of
$E$ lies in $\bar\theta^{-1}(T)$ exactly when its components lie in the subgroups
$\Delta/V$, so $\bar\theta^{-1}(T)=\varprojlim_{V\in\mathcal V}\Delta/V$, compatibly with
the maps from $\Delta$, and it is a pro-$p$ group. As $\bar\theta$ is a continuous
epimorphism onto the discrete group $S$, $\bar\theta^{-1}(T)$ is an open subgroup of $E$
of index $[S:T]$, which is not divisible by $p$; so $\bar\theta^{-1}(T)$ is a Sylow
$p$-subgroup of $E$.

For (iii), $\Delta$ is finitely generated, so it has finite rank $r$, and
$\Delta^{\widehat{p}}$ is a free pro-$p$ group of rank $r$
({prf:ref}`prop-free-group-completions`). The Sylow $p$-subgroups of $E$ are
conjugate to $\bar\theta^{-1}(T)$ ({prf:ref}`thm-profinite-sylow`), hence free pro-$p$
of rank $r$.
:::

:::{prf:corollary} Corollary 2.3 of {cite}`LupiniNonindicable2026`
:label: cor-relative-completion-cyclic

Let $p$ be a prime, let $\Gamma=C_{m_1}*\cdots*C_{m_k}$ be the free product of finitely
many finite cyclic groups whose orders $m_i$ are prime to $p$, and let
$\theta\colon\Gamma\to S$ be an epimorphism onto a finite group that is injective on
each factor $C_{m_i}$. Let $T$ be a Sylow $p$-subgroup of $S$, $R=\ker\theta$ and
$\Delta=\theta^{-1}(T)$. Then $R$ and $\Delta$ are free groups of finite rank that meet
every conjugate of every factor $C_{m_i}$ in $\{e\}$. The relative pro-$p$ completion
$E$ of $\Gamma$ along $\theta$ contains $\iota(\Gamma)\cong\Gamma$ as a dense subgroup,
and every Sylow $p$-subgroup of $E$ is a free pro-$p$ group of rank equal to the rank
of $\Delta$.
:::

:::{prf:proof}
Let $u\in\Gamma$ and $1\le i\le k$. As $\theta$ is injective on $uC_{m_i}u^{-1}$,
$R\cap uC_{m_i}u^{-1}=\{e\}$. The group $\Delta\cap uC_{m_i}u^{-1}$ is mapped injectively
by $\theta$ into the $p$-group $T$, while its order divides $m_i$, which is prime to $p$;
so it is trivial as well. By {prf:ref}`thm-kurosh`, $R$ and $\Delta$ are free
products of a free group and of trivial groups, hence free.

The group $\Gamma$ is generated by the generators $x_1,\dots,x_k$ of its factors, and
$R$ has finite index. Choose a set $Q$ of representatives of the right cosets of $R$
containing $e$, and write $\bar g$ for the representative of $Rg$. If
$r=x_{j_1}^{\epsilon_1}\cdots x_{j_n}^{\epsilon_n}\in R$, with $\epsilon_l=\pm1$, and
$t_l$ is the representative of $Rx_{j_1}^{\epsilon_1}\cdots x_{j_l}^{\epsilon_l}$, then
$t_0=t_n=e$ and $r=\prod_{l=1}^n t_{l-1}x_{j_l}^{\epsilon_l}t_l^{-1}$, where
$t_l=\overline{t_{l-1}x_{j_l}^{\epsilon_l}}$. So $R$ is generated by the finitely many
elements $tx_j^{\pm1}\big(\overline{tx_j^{\pm1}}\big)^{-1}$ with $t\in Q$; it is a free
group of finite rank, and so is $\Delta$, which is generated by $R$ and finitely many
representatives of the cosets of $R$ in $\Delta$. {prf:ref}`prop-relative-pro-p-completion`
gives the remaining assertions.
:::

:::{prf:remark}
:label: rem-relative-completion-not-maximal

In the setting of {prf:ref}`cor-relative-completion-cyclic`, if $\Gamma\ne\{e\}$,
the relative completion $E$, which contains a copy of $\Gamma$, is not the pro-$p$
completion of $\Gamma$: every homomorphism from
$\Gamma$ to a pro-$p$ group $P$ is trivial (Remark 2.4 of {cite}`LupiniNonindicable2026`).
Indeed the image of a factor $C_{m_i}$ in each finite $p$-group $P/U$, for $U$ an open
normal subgroup of $P$, has order dividing both $m_i$ and a power of $p$, so it is
trivial, and these factors generate $\Gamma$. The construction of $E$ keeps the finite
quotient $S$ while completing the free kernel $R$ at $p$.
:::

(sec-fibre-products-finite-perfect)=
## Fibre products over a finite perfect group

A finite group $S$ is *perfect* if $S=[S,S]$. Given epimorphisms
$\theta_i\colon\Gamma_i\to S$, the *fibre product* of the groups $\Gamma_i$ over
$S$ is the subgroup of $\prod_i\Gamma_i$ of the tuples $(g_i)_i$ for which
$\theta_i(g_i)$ does not depend on $i$. Lupini takes, for every prime $p$ dividing the
order of a finite perfect group $S$, a free product $\Gamma_p$ of cyclic groups of
orders prime to $p$ mapped onto $S$, and compares the abstract fibre product $H$ of the
groups $\Gamma_p$ with the fibre product $K$ of their relative pro-$p$ completions
{cite}`LupiniNonindicable2026`. The abstract group $H$ has finite abelianisation, while
$K$ is projective and embeds in a free profinite group of finite rank
({prf:ref}`prop-fibre-product-construction`). Here $\operatorname{Hom}(G,\mathbb{Q})$
is the group of homomorphisms from an abstract group $G$ to the additive group of
$\mathbb{Q}$, with no topology involved.

:::{prf:lemma}
:label: lem-invariant-rational-character

Let $R$ be a normal subgroup of finite index of an abstract group $\Gamma$. Every
homomorphism $\lambda$ from $R$ to the additive group $\mathbb{Q}$ such that $\lambda(grg^{-1})=\lambda(r)$
for all $g\in\Gamma$ and $r\in R$ extends to a homomorphism $\Gamma\to\mathbb{Q}$.
:::

:::{prf:proof}
This is the normalised transfer. Choose a set $Q$ of representatives of the right
cosets of $R$ in $\Gamma$, and let $n$ be its cardinality. For $t\in Q$ and $g\in\Gamma$
write $tg=r(t,g)t_g$, with $r(t,g)\in R$ and $t_g\in Q$ the representative of $Rtg$, and
put

$$
\widetilde\lambda(g)=\frac1n\sum_{t\in Q}\lambda(r(t,g)).
$$

For $g,h\in\Gamma$ we have $t(gh)=r(t,g)r(t_g,h)(t_g)_h$, and $(t_g)_h=t_{gh}$, so
$r(t,gh)=r(t,g)r(t_g,h)$. Since $t\mapsto t_g$ is a permutation of $Q$, summing gives
$\widetilde\lambda(gh)=\widetilde\lambda(g)+\widetilde\lambda(h)$. If $r\in R$, then
$Rtr=Rt$ by normality, so $t_r=t$ and $r(t,r)=trt^{-1}$; the invariance of $\lambda$
gives $\widetilde\lambda(r)=\lambda(r)$.
:::

:::{prf:lemma} Lemma 3.2 of {cite}`LupiniNonindicable2026`
:label: lem-fibre-product-characters

Let $S$ be a finite group and let $\theta_i\colon\Gamma_i\to S$, for $1\le i\le k$, be
epimorphisms of abstract groups such that every homomorphism from $\Gamma_i$ to the
additive group $\mathbb{Q}$ is zero. Let $H$ be the subgroup of $\prod_{i=1}^k\Gamma_i$
of the tuples $(g_1,\dots,g_k)$ with $\theta_1(g_1)=\dots=\theta_k(g_k)$. Then every
homomorphism from $H$ to $\mathbb{Q}$ is zero, and if $H$ is finitely generated, its
abelianisation $H/[H,H]$ is finite.
:::

:::{prf:proof}
Each coordinate projection $H\to\Gamma_i$ is surjective: given $g_i\in\Gamma_i$, lift
$\theta_i(g_i)$ to every other coordinate. Let $R_i=\ker\theta_i$, regarded as the
subgroup of $H$ of the tuples supported in the $i$-th coordinate. Let
$\chi\colon H\to\mathbb{Q}$ be a homomorphism and $\lambda_i=\chi|_{R_i}$. For
$g\in\Gamma_i$ choose $h\in H$ with $i$-th coordinate $g$; conjugation by $h$ acts on
the copy of $R_i$ as conjugation by $g$, so
$\lambda_i(grg^{-1})=\chi(hrh^{-1})=\chi(r)=\lambda_i(r)$ for $r\in R_i$. By
{prf:ref}`lem-invariant-rational-character`, $\lambda_i$ extends to a homomorphism
$\Gamma_i\to\mathbb{Q}$, which is zero by hypothesis. So $\chi$ vanishes on
$R_1\cdots R_k=R_1\times\dots\times R_k$, which is the kernel of the homomorphism
$H\to S$ given by the common image; $\chi$ factors through the finite group $S$, and
since $\mathbb{Q}$ has no nontrivial finite subgroup, $\chi=0$.

Let $H$ be finitely generated, and let $A=H_{\mathrm{ab}}$, an abelian group generated
by finitely many elements $a_1,\dots,a_n$ with $\operatorname{Hom}(A,\mathbb{Q})=0$. We
show by induction on $n$ that such a group is finite. For $n=0$ it is trivial. The group
$A/\langle a_n\rangle$ is generated by $n-1$ elements and has no nonzero homomorphism to
$\mathbb{Q}$, so by induction it is finite, of order $m$, say; then $ma\in\langle
a_n\rangle$ for every $a\in A$. If $a_n$ had infinite order, writing $ma=ka_n$ with a
unique integer $k$ would define a homomorphism $a\mapsto k/m$ from $A$ to $\mathbb{Q}$
taking the value $1$ at $a_n$, which is impossible. So $\langle a_n\rangle$ is finite,
and so is $A$.
:::

:::{prf:lemma}
:label: lem-perfect-prime-to-p-generation

Let $S$ be a finite group with $S=[S,S]$ and let $p$ be a prime. Then $S$ is generated
by its elements of order prime to $p$.
:::

:::{prf:proof}
Let $N$ be the subgroup generated by the elements of order prime to $p$; it is normal,
since conjugation preserves orders. If $s\in S$ has order $p^am$ with $m$ prime to $p$,
then $s^{p^a}$ has order $m$ and lies in $N$; so every element of $S/N$ has $p$-power
order. If a prime $q\ne p$ divided $|S/N|$, a Sylow $q$-subgroup of $S/N$
({prf:ref}`thm-profinite-sylow`), whose order is the largest power of $q$ dividing
$|S/N|$, would contain an element of order a positive power of $q$; so $S/N$ is a
$p$-group, and it is perfect, as a quotient of $S$. A nontrivial finite $p$-group $P$ is
not perfect: by the class equation, $|P|$ is the sum of $|Z(P)|$ and of indices of
centralisers that are positive powers of $p$, so the centre $Z(P)$ is nontrivial; if $P$
were perfect, so would be $P/Z(P)$, which is smaller, and by induction on the order
$P/Z(P)$ would be trivial, making $P$ abelian and perfect, hence trivial. Thus $S/N$ is
trivial.
:::

:::{prf:proposition} Section 3, after Proposition 3.3, and proof of Theorem 1.2 of {cite}`LupiniNonindicable2026`
:label: prop-perfect-cyclic-presentations

Let $S$ be a nontrivial finite group. Then $S$ is perfect, that is, $S=[S,S]$, if and
only if, for every prime $p$ dividing $|S|$, there are finitely many integers
$m_1,\dots,m_k\ge2$ prime to $p$ and an epimorphism onto $S$ from the free product
$C_{m_1}*\cdots*C_{m_k}$ of cyclic groups of orders $m_1,\dots,m_k$ that is injective on
each factor $C_{m_j}$.
:::

:::{prf:proof}
Suppose that such epimorphisms exist and let $p$ divide $|S|$. The abelian group
$S_{\mathrm{ab}}$ is generated by the images of the generators of the factors
$C_{m_j}$, whose orders divide the integers $m_j$, so $|S_{\mathrm{ab}}|$ divides
$m_1\cdots m_k$ and is prime to $p$. Since this holds for every prime dividing $|S|$, and
$|S_{\mathrm{ab}}|$ divides $|S|$, $S_{\mathrm{ab}}$ is trivial: $S$ is perfect.

Conversely, let $S$ be perfect and $p$ a prime dividing $|S|$. By
{prf:ref}`lem-perfect-prime-to-p-generation`, the elements $s_1,\dots,s_k$ of $S$ of
order prime to $p$ other than $e$ generate $S$, and $k\ge1$ since $S$ is nontrivial. Let
$m_j\ge2$ be the order of $s_j$. The homomorphism from $C_{m_1}*\cdots*C_{m_k}$ to $S$
that sends the generator of $C_{m_j}$ to $s_j$, which exists by the universal property of
the free product, is surjective and injective on each factor.
:::

:::{prf:proposition} Proposition 3.3 of {cite}`LupiniNonindicable2026`
:label: prop-fibre-product-construction

Let $S$ be a nontrivial finite group and $\pi$ the set of primes dividing $|S|$. For
each $p\in\pi$ let $\Gamma_p=C_{m_{p,1}}*\cdots*C_{m_{p,k_p}}$ be the free product of
finitely many cyclic groups of orders $m_{p,j}\ge2$ prime to $p$, and let
$\theta_p\colon\Gamma_p\to S$ be an epimorphism that is injective on each factor. Let
$R_p=\ker\theta_p$, let $E_p$, $\iota_p$ and $\bar\theta_p$ be the relative pro-$p$
completion of $\Gamma_p$ along $\theta_p$ and its maps
({prf:ref}`def-relative-pro-p-completion`), and let

$$
H=\Bigl\{(g_p)_{p\in\pi}\in\prod_{p\in\pi}\Gamma_p:\theta_p(g_p)\text{ does not depend on }p\Bigr\},
$$

$$
K=\Bigl\{(x_p)_{p\in\pi}\in\prod_{p\in\pi}E_p:\bar\theta_p(x_p)\text{ does not depend on }p\Bigr\}.
$$

Then:

- (i) $H$ is infinite, torsion-free and finitely presented, the abelianisation
  $H/[H,H]$ of $H$ is finite, and the homomorphism $H\to S$ given by the common image is surjective, with kernel
  $\prod_{p\in\pi}R_p$, a product of free groups of finite rank;
- (ii) $K$ is a topologically finitely generated profinite group, and
  $j\colon(g_p)_p\mapsto(\iota_p(g_p))_p$ is an injective homomorphism from $H$ onto a
  dense subgroup of $K$;
- (iii) the homomorphism $K\to S$ given by the common image is a continuous epimorphism
  with kernel $\prod_{p\in\pi}\ker\bar\theta_p$, which is topologically isomorphic to
  $\prod_{p\in\pi}R_p^{\widehat{p}}$;
- (iv) for $p\in\pi$, every Sylow $p$-subgroup of $K$ is a free pro-$p$ group,
  topologically isomorphic to a Sylow $p$-subgroup of $E_p$, and for every prime
  $\ell\notin\pi$ the Sylow $\ell$-subgroups of $K$ are trivial; $K$ is projective;
- (v) if $H$ is generated by $d$ elements, then $d\ge2$, $K$ is topologically isomorphic
  to a closed subgroup of $\widehat{F}_d$, and $H$ is isomorphic to a subgroup of
  $\widehat{F}_2$.
:::

:::{prf:proof}
*The abstract group $H$.* The homomorphism $H\to S$ given by the common image is
surjective, since each $\theta_p$ is, and its kernel is $N=\prod_{p\in\pi}R_p$, the
tuples supported in a single coordinate generating it. By
{prf:ref}`cor-relative-completion-cyclic`, applied with a Sylow $p$-subgroup of $S$
({prf:ref}`thm-profinite-sylow`), each $R_p$ is a free group of finite rank.

The hypotheses force $k_p\ge2$ for every $p\in\pi$: $k_p\ge1$ since $S\ne\{e\}$, and if
$k_p=1$, then $\theta_p$ would identify $S$ with a cyclic group of order $m_{p,1}$,
prime to $p$, although $p$ divides $|S|$. Let $g_1\in C_{m_{p,1}}$ and $g_2\in
C_{m_{p,2}}$ be different from $e$. By the normal form theorem for free products
(Chapter I, §1.2, Theorem 1 of {cite}`Serre2003`), $(g_1g_2)^n$ has the reduced
decomposition $g_1g_2\cdots g_1g_2$ of length $2n$, so it is not $e$ for $n\ge1$, and
$g_1g_2\ne g_2g_1$. So $\Gamma_p$ is infinite and not abelian, and $R_p$, of finite index
$|S|$ in $\Gamma_p$, is infinite; so is $H\supseteq R_p$.

Torsion-freeness. Let $h=(g_p)_p\in H$ have finite order, and let $s$ be its common
image. Writing $\Gamma_p=C_{m_{p,1}}*(C_{m_{p,2}}*\cdots*C_{m_{p,k_p}})$ and applying
repeatedly that every finite subgroup of a free product of two groups lies in a
conjugate of one of the factors (Chapter I, §4.3, Corollary to
Theorem 8 of {cite}`Serre2003`), the finite group $\langle g_p\rangle$ lies in a conjugate of some
factor $C_{m_{p,j}}$, so the order of $g_p$, and hence that of $s=\theta_p(g_p)$, is prime
to $p$. This holds for every $p\in\pi$, while the order of $s$ divides $|S|$; so $s=e$
and $h\in N$. A cyclic subgroup of a free group is free
({prf:ref}`thm-schreier`), and a nontrivial free group is infinite, so free groups
are torsion-free, and so is $N$; thus $h=e$.

Finite presentation. Let $Y_p$ be a finite basis of $R_p$, the sets $Y_p$ being
disjoint. The group $P$ with generators $\bigcup_pY_p$ and relators the commutators
$[y,y']$ with $y\in Y_p$, $y'\in Y_q$ and $p\ne q$ maps onto $N$. In $P$ the subgroups
$B_p$ generated by the sets $Y_p$ commute with each other, so the homomorphisms $R_p\to
B_p$ that are the identity on $Y_p$ combine to a homomorphism $N\to P$, which is
surjective and inverse to $P\to N$; so $N$ is finitely presented. The finite group $S$ is
presented by generators $x_s$, for $s\in S$, and the relators $x_sx_tx_{st}^{-1}$: in the
group so presented $x_e$ is the identity, $x_{s^{-1}}$ is the inverse of $x_s$, and every
element is a generator, so this group has at most $|S|$ elements and maps onto $S$. Write
$N=\langle Y\mid Q\rangle$ and $S=\langle Z\mid P'\rangle$ for these finite
presentations, and for each generator $z\in Z$ choose $h_z\in H$ mapping to the element
of $S$ that $z$ represents. Let $G$ be the
group with generators $Y\cup Z$ and the following relators: those of $Q$; for each $w\in
P'$, the relator $w\,u_w^{-1}$, where $u_w$ is a word in $Y$ equal in $N$ to the element
$w(h_z)$ of $N$; and for $z\in Z$, $y\in Y$ and $\epsilon=\pm1$, the relator $z^\epsilon
yz^{-\epsilon}v_{z,y,\epsilon}^{-1}$, where $v_{z,y,\epsilon}$ is a word in $Y$ equal to
$h_z^\epsilon yh_z^{-\epsilon}\in N$. The assignment $y\mapsto y$, $z\mapsto h_z$ defines
a homomorphism $G\to H$, which is surjective because $H$ is generated by $N$ and the
elements $h_z$. The subgroup $M$ of $G$ generated by $Y$ is normal, by the last relators,
and is a quotient of $N$ whose composite with $G\to H$ is the identity of $N$; so $G\to H$
is injective on $M$. Killing $M$ turns the presentation of $G$ into $\langle Z\mid
P'\rangle$, so $G/M\to S$ is an isomorphism. Hence an element of $G$ mapped to $e$ in $H$
lies in $M$ and is $e$: $G\cong H$, and $H$ is finitely presented.

Each $\Gamma_p$ is generated by finite cyclic subgroups, whose images in the torsion-free
group $\mathbb{Q}$ are trivial, so $\operatorname{Hom}(\Gamma_p,\mathbb{Q})=0$, and
{prf:ref}`lem-fibre-product-characters` shows that $H_{\mathrm{ab}}$ is finite. This
proves (i).

*The profinite group $K$.* The group $K$ is the subgroup of the profinite group
$\prod_pE_p$ on which the continuous maps $\bar\theta_p$ to the discrete group $S$ agree,
so it is closed, hence profinite ({prf:ref}`prop-profinite-subgroups`). Since
$\bar\theta_p\iota_p=\theta_p$ and the maps $\iota_p$ are injective
({prf:ref}`prop-relative-pro-p-completion`), $j$ is an injective homomorphism
from $H$ to $K$. Its image is dense: let $(x_p)_p\in K$ have common image $s$, and for
each $p$ let $U_p$ be an open neighbourhood of $x_p$ in $E_p$. Then
$U_p\cap\bar\theta_p^{-1}(s)$ is an open neighbourhood of $x_p$, and the density of
$\iota_p(\Gamma_p)$ gives $g_p\in\Gamma_p$ with $\iota_p(g_p)$ in it; then $(g_p)_p\in
H$ and $j((g_p)_p)$ lies in $\prod_pU_p$. As $H$ is finitely presented by (i), it is
finitely generated, and the images of its generators topologically generate $K$. This
proves (ii). The homomorphism $K\to S$
given by the common image is continuous, surjective because each $\bar\theta_p$ is, and
its kernel is $\prod_p\ker\bar\theta_p$, which is topologically isomorphic to
$\prod_pR_p^{\widehat{p}}$ by {prf:ref}`prop-relative-pro-p-completion`. This
proves (iii); write $P_q=\ker\bar\theta_q$.

Fix $p\in\pi$ and let $\rho_p\colon K\to E_p$ be the projection. It is surjective: to
lift $x\in E_p$, choose in every other coordinate an element mapped to $\bar\theta_p(x)$.
Its kernel is $\prod_{q\in\pi,\,q\ne p}P_q$, whose order is a product of powers of primes
$q\ne p$ (Proposition 2.3.2(g) of {cite}`RibesZalesskii2010`). Let $L$ be a Sylow $p$-subgroup
of $K$. The order of $L\cap\ker\rho_p$ divides both $\#L$, a power of $p$, and
$\#\ker\rho_p$ (Proposition 2.3.2(d) of {cite}`RibesZalesskii2010`), so $L\cap\ker\rho_p$ is
trivial, and $\rho_p$ restricts to a topological isomorphism from $L$ onto $\rho_p(L)$,
which is a Sylow $p$-subgroup of $E_p$ ({prf:ref}`lem-sylow-image`) and so a free
pro-$p$ group ({prf:ref}`cor-relative-completion-cyclic`). For a prime
$\ell\notin\pi$, $\#K=|S|\prod_q\#P_q$ (Proposition 2.3.2(d) and
(g) of {cite}`RibesZalesskii2010`) is not divisible by $\ell$, so a Sylow $\ell$-subgroup of $K$,
whose order is a power of $\ell$ dividing $\#K$, is trivial, the free pro-$\ell$ group on
the empty set. By {prf:ref}`thm-projective-sylow-free`, $K$ is projective. This
proves (iv).

Let $H$ be generated by $d$ elements. Their images under $j$ topologically generate $K$,
since $j(H)$ is dense, and {prf:ref}`lem-projective-closed-subgroup-free` shows that $K$
is topologically isomorphic to a closed subgroup of $\widehat{F}_d$. The group $H$ maps
onto every $\Gamma_p$, which is not cyclic, so $d\ge2$. Send a basis $\{x_1,x_2\}$ of
$\widehat{F}_2$ to a generator of $C_{d-1}$ and to $e$; the kernel $U$ of the resulting
continuous epimorphism $\widehat{F}_2\to C_{d-1}$ (with $C_1=\{e\}$) is an open subgroup
of index $d-1$, so by {prf:ref}`thm-profinite-schreier` it is a free profinite group
of rank $1+(d-1)(2-1)=d$. Thus $H\cong j(H)\le K$ is isomorphic to a subgroup of $U\le
\widehat{F}_2$. This proves (v).
:::

:::{prf:theorem} Theorem 1.2 of {cite}`LupiniNonindicable2026`
:label: thm-perfect-quotient-free-profinite

Let $S$ be a nontrivial finite group with $S=[S,S]$ and let $\pi$ be the set of primes
dividing $|S|$. There is an infinite, finitely presented, torsion-free abstract group
$H_S$ with finite abelianisation $H_S/[H_S,H_S]$ and an epimorphism $H_S\to S$ whose kernel is a direct product
$\prod_{p\in\pi}R_p$ of free groups $R_p$ of finite rank; and $H_S$ is isomorphic to a
subgroup of $\widehat{F}_d$ for every integer $d\ge2$.
:::

:::{prf:proof}
For every $p\in\pi$, {prf:ref}`prop-perfect-cyclic-presentations` gives a free
product $\Gamma_p$ of finitely many cyclic groups of orders $m\ge2$ prime to $p$ and an
epimorphism $\theta_p\colon\Gamma_p\to S$ injective on each factor. The group $H_S=H$ of
{prf:ref}`prop-fibre-product-construction` has the stated properties, and it is
isomorphic to a subgroup of $\widehat{F}_2$, which is isomorphic to a closed subgroup of
$\widehat{F}_d$ for $d\ge2$ ({prf:ref}`prop-free-profinite-retract`).
:::

:::{prf:proposition} Proposition 5.1 of {cite}`LupiniNonindicable2026`
:label: prop-fibre-product-closure-perfect

Let $S$, $\Gamma_p$, $\theta_p$, $H$, $K$ and $j$ be as in
{prf:ref}`prop-fibre-product-construction`. Then every continuous homomorphism
from $K$ to an abelian profinite group is trivial, so that $K$ is the closure of its
commutator subgroup; but the abelianisation $H/[H,H]$ is nontrivial, and the continuous
homomorphism $\widehat{H}\to K$ extending $j$ is surjective and not injective.
:::

:::{prf:proof}
By {prf:ref}`prop-perfect-cyclic-presentations`, $S$ is perfect. Keep the notation
$P_q=\ker\bar\theta_q$ and $\rho_p\colon K\to E_p$ of the proof of
{prf:ref}`prop-fibre-product-construction`.

Fix $p\in\pi$, and let $f\colon E_p\to A$ be a continuous epimorphism onto a finite
abelian group. As $E_p/P_p\cong S$ is perfect, its abelian quotient $A/f(P_p)$ is
trivial, so $A=f(P_p)$ is a quotient of the pro-$p$ group $P_p$ by an open normal
subgroup, hence a $p$-group (Proposition 2.3.2(d) of {cite}`RibesZalesskii2010`). Each
factor $C_{m_{p,j}}$ of $\Gamma_p$ has order prime to $p$, so $f\iota_p$ kills it, and
these factors generate $\Gamma_p$; since $\iota_p(\Gamma_p)$ is dense and $A$ is
discrete, $f$ is trivial.

Let $f\colon K\to C_\ell$ be a continuous homomorphism, for a prime $\ell$. Its image has
order dividing $\#K=|S|\prod_q\#P_q$ (Proposition 2.3.2(d) and
(g) of {cite}`RibesZalesskii2010`), so $f$ is trivial if $\ell\notin\pi$. If $\ell\in\pi$, the
image of $\ker\rho_\ell=\prod_{q\ne\ell}P_q$ has order dividing both $\ell$ and
$\#\ker\rho_\ell$, which is prime to $\ell$, so $f$ factors through the continuous
epimorphism $\rho_\ell$ of compact groups, as $f=f'\rho_\ell$ with $f'\colon E_\ell\to
C_\ell$ continuous; by the previous paragraph $f'$, hence $f$, is trivial. Every
nontrivial finite abelian group has a quotient of prime order, so every continuous
homomorphism from $K$ to a finite abelian group is trivial. If $f\colon K\to B$ is a
continuous homomorphism to an abelian profinite group and $f(K)\ne\{e\}$, the profinite
group $f(K)$ has an open normal subgroup $V\ne f(K)$
({prf:ref}`thm-profinite-characterisation`), and $K\to f(K)/V$ is a nontrivial
continuous homomorphism to a finite abelian group; so $f$ is trivial. The closure $C$ of
$[K,K]$ is a closed normal subgroup with $K/C$ an abelian profinite group
({prf:ref}`prop-profinite-subgroups`), so $C=K$.

The projection $H\to\Gamma_p$ is surjective, and $\Gamma_p$ maps onto the nontrivial
abelian group $C_{m_{p,1}}$ by the homomorphism that kills the other factors; so
$H_{\mathrm{ab}}\ne\{e\}$. By {prf:ref}`def-pro-p-completion`, $j$ extends to a
continuous homomorphism $\hat\jmath\colon\widehat{H}\to K$, whose image is compact and
contains the dense subgroup $j(H)$, so it is surjective. If $\hat\jmath$ were injective
it would be a topological isomorphism, and the epimorphism from $H$ onto the nontrivial
finite abelian group $C_{m_{p,1}}$, extended to $\widehat{H}$, would give a nontrivial
continuous homomorphism from $K$ to $C_{m_{p,1}}$; so $\hat\jmath$ is not injective.
:::

:::{prf:proposition} Section 5, after Proposition 5.1 of {cite}`LupiniNonindicable2026`
:label: prop-frattini-cover-retract

Let $S$ and $K$ be as in {prf:ref}`prop-fibre-product-construction`, let
$\pi_S\colon K\to S$ be the continuous epimorphism given by the common image, and let
$\varphi\colon\widetilde{S}\to S$ be a Frattini cover of $S$ with $\widetilde{S}$
projective, for instance the universal Frattini cover of $S$ constructed by Ershov and
Fried (Section 1 and Theorem 1.1 of {cite}`ErshovFried1980`). Then there is a continuous
epimorphism $\psi\colon K\to\widetilde{S}$ with $\varphi\psi=\pi_S$, and every continuous
epimorphism $\psi\colon K\to\widetilde{S}$ has a continuous homomorphism
$\sigma\colon\widetilde{S}\to K$ with $\psi\sigma=\mathrm{id}_{\widetilde{S}}$; so
$\widetilde{S}$ is topologically isomorphic to the closed subgroup $\sigma(\widetilde{S})$
of $K$, which is the image of the retraction $\sigma\psi$ of $K$.
:::

:::{prf:proof}
Ershov and Fried call a surjective homomorphism a frattini cover when its kernel lies in
the intersection of all maximal proper subgroups of its domain, and their universal
Frattini cover $\widetilde{S}\to S$ of a finite group $S$ is such a cover of a profinite
group that is projective in their sense (Section 1 and Theorem 1.1,
p. 235 of {cite}`ErshovFried1980`). A maximal open subgroup $M$ of a profinite
group is a maximal proper subgroup, since every subgroup containing $M$ is a union of
cosets of $M$ and so is open; hence that kernel lies in $\Phi(\widetilde{S})$, and the
universal Frattini cover is a Frattini cover in the sense of
{prf:ref}`def-frattini-cover`. Their projectivity, tested on homomorphisms with
open kernel to finite groups, gives projectivity in the sense of
{prf:ref}`def-projective-profinite-group` by
Lemma 7.6.1 of {cite}`RibesZalesskii2010`.

The group $K$ is projective ({prf:ref}`prop-fibre-product-construction`), so the
continuous epimorphisms $\pi_S$ and $\varphi$ give a continuous homomorphism
$\psi\colon K\to\widetilde{S}$ with $\varphi\psi=\pi_S$. Its image $L$ is closed and
$\varphi(L)=S$, so $L\ker\varphi=\widetilde{S}$, and since
$\ker\varphi\subseteq\Phi(\widetilde{S})$, $L=\widetilde{S}$
(Corollary 2.8.5 of {cite}`RibesZalesskii2010`). If $\psi\colon K\to\widetilde{S}$ is any
continuous epimorphism, the projectivity of $\widetilde{S}$, applied to
$\mathrm{id}_{\widetilde{S}}$ and $\psi$, gives $\sigma$ with
$\psi\sigma=\mathrm{id}_{\widetilde{S}}$; then $\sigma$ is injective and continuous on a
compact group, hence a topological isomorphism onto its closed image, and $\sigma\psi$ is
a continuous retraction of $K$ onto $\sigma(\widetilde{S})$.
:::

:::{prf:proposition} Proposition 5.2 of {cite}`LupiniNonindicable2026`
:label: prop-fibre-product-no-perfect

Let $H$ be as in {prf:ref}`prop-fibre-product-construction`. Then $\{e\}$ is
the only subgroup $P$ of $H$ with $P=[P,P]$.
:::

:::{prf:proof}
Let $\Gamma$ be a free product of finite cyclic groups and $L\ne\{e\}$ a subgroup. By
{prf:ref}`thm-kurosh`, $L$ is the free product of a free group and of subgroups of
conjugates of the cyclic factors, and since $L\ne\{e\}$ one of these factors, say $X$, is
nontrivial. A nontrivial free group maps onto $\mathbb{Z}$, and a nontrivial subgroup of a
cyclic group is a nontrivial abelian group, so $X$ has a nontrivial homomorphism to an
abelian group; extending it by $e$ on the other factors, by the universal property of the
free product, gives a nontrivial homomorphism from $L$ to an abelian group. So $L$ is not
perfect. If $P\le H$ is perfect, its image under each coordinate projection $H\to\Gamma_p$
is a perfect subgroup of $\Gamma_p$, hence trivial; as $H\le\prod_p\Gamma_p$, $P=\{e\}$.
:::

(sec-nonindicable-subgroup)=
## A finitely presented nonindicable subgroup of $\widehat{F}_2$

For the alternating group $A_5$, the smallest nonabelian finite simple group, the
construction of [](#sec-fibre-products-finite-perfect) can be made
explicit with two cyclic factors in each coordinate. The ranks of the free kernels and
of the Sylow subgroups can then be computed, two generators suffice, and the
abelianisation is $(\mathbb{Z}/60\mathbb{Z})^2$
({prf:ref}`thm-nonindicable-subgroup`); so free profinite groups of rank at least two
are not locally indicable ({prf:ref}`cor-free-profinite-not-locally-indicable`).
Permutations are composed from right to left.

:::{prf:lemma}
:label: lem-a5-triangle-presentation

In the alternating group $A_5$ let $x=(1\,2)(3\,4)$, $y=(1\,3\,5)$ and
$z=xy=(1\,4\,3\,5\,2)$. Each of the pairs $x,y$; $y,z$; $x,z$ generates $A_5$. If $T$ is the
group with generators $a,b$ and relations $a^2=b^3=(ab)^5=e$, the assignment $a\mapsto
x$, $b\mapsto y$ extends to an isomorphism $T\to A_5$.
:::

:::{prf:proof}
Let $L$ be the subgroup generated by $x$ and $y$. The elements $x$, $y$, $z$ have orders
$2$, $3$, $5$, so $30$ divides $|L|$, and $|A_5|=60$; so either $L=A_5$ or $L$ has index
two. A subgroup of index two is normal and contains every element of odd order, whose
image in the quotient of order two is trivial; but $A_5$ has $20$ elements of order three
and $24$ of order five, so such a subgroup would have more than $30$ elements. Thus
$L=A_5$, and since $x=zy^{-1}$ and $y=xz$, the pairs $y,z$ and $x,z$ generate $A_5$ as
well.

Let $\Sigma^*(2,3,5)$ be the group generated by the reflections in the sides of a
spherical triangle with angles $\pi/2$, $\pi/3$, $\pi/5$, and $\Sigma(2,3,5)$ its subgroup
of index two of the orientation-preserving elements (Section 2, p. 179 of {cite}`Milnor1975`).
The group $\Sigma^*(2,3,5)$ has order $4/(\tfrac12+\tfrac13+\tfrac15-1)=120$
(Corollary 2.4, p. 182 of {cite}`Milnor1975`), so $\Sigma(2,3,5)$ has order $60$, and
$\Sigma(2,3,5)$ has the presentation with generators $\tau_1,\tau_2,\tau_3$ and relations
$\tau_1^2=\tau_2^3=\tau_3^5=\tau_1\tau_2\tau_3=e$ (Corollary 2.5, p. 182 of {cite}`Milnor1975`).
Eliminating $\tau_3=(\tau_1\tau_2)^{-1}$ gives the presentation of $T$, so $|T|=60$. Since
$x^2=y^3=(xy)^5=e$, the assignment $a\mapsto x$, $b\mapsto y$ extends to a homomorphism
$T\to A_5$, which is surjective, hence bijective.
:::

:::{prf:lemma} Lemma 3.1 and Corollary 3.2 of {cite}`Milnor1975`
:label: lem-binary-icosahedral

Let $\Gamma'$ be the group with generators $y_1,y_2,y_3$ and relations
$y_1^2=y_2^3=y_3^5=y_1y_2y_3$, and let $c=y_1y_2y_3$. Then $c$ is central in $\Gamma'$
and has order two, $\Gamma'$ is perfect, and, with $x,y\in A_5$ as in
{prf:ref}`lem-a5-triangle-presentation`, the assignment $y_1\mapsto x$, $y_2\mapsto y$,
$y_3\mapsto(xy)^{-1}$ extends to an epimorphism $\Gamma'\to A_5$ with kernel $\{e,c\}$.
:::

:::{prf:proof}
As $c=y_1^2=y_2^3=y_3^5$, $c$ commutes with the generators, so it is central. By
Lemma 3.1, p. 186 of {cite}`Milnor1975`, $\Gamma'$ is the centrally extended triangle group
$\Gamma'(2,3,5)$, which contains a central subgroup $C$ with quotient $\Sigma(2,3,5)$;
$C$ is generated by $y_1y_2y_3=c$ (Section 3, pp. 186–188 of {cite}`Milnor1975`), and since
$\tfrac12+\tfrac13+\tfrac15>1$ (the spherical case) it is cyclic of order two
(Section 3, p. 186 of {cite}`Milnor1975`). So $c$ has order two. The abelianisation of
$\Gamma'(p,q,r)$ has order $|qr+pr+pq-pqr|$ (Corollary 3.2, p. 190 of {cite}`Milnor1975`),
which is $|15+10+6-30|=1$ here; so $\Gamma'$ is perfect. Adding the relation $c=e$ to the
presentation of $\Gamma'$ gives the presentation of $\Sigma(2,3,5)$ of
Corollary 2.5 of {cite}`Milnor1975`, and eliminating $y_3=(y_1y_2)^{-1}$ gives that of the
group $T$ of {prf:ref}`lem-a5-triangle-presentation`, with $y_1\mapsto a$ and
$y_2\mapsto b$. Composing with the isomorphism $T\to A_5$ of that lemma gives the
epimorphism $\Gamma'\to A_5$, whose kernel is the normal subgroup $\{e,c\}$ generated by
$c$.
:::

:::{prf:definition} The group $H_{A_5}$, Section 4 of {cite}`LupiniNonindicable2026`
:label: def-a5-fibre-product

Let $x,y,z\in A_5$ be as in {prf:ref}`lem-a5-triangle-presentation`, and let

$$
\Gamma_2=\langle b_2,c_2\mid b_2^3=c_2^5=e\rangle,\qquad
\Gamma_3=\langle a_3,c_3\mid a_3^2=c_3^5=e\rangle,
$$

$$
\Gamma_5=\langle a_5,b_5\mid a_5^2=b_5^3=e\rangle,
$$

the free products $C_3*C_5$, $C_2*C_5$ and $C_2*C_3$. Let $\theta_2\colon\Gamma_2\to
A_5$, $\theta_3\colon\Gamma_3\to A_5$ and $\theta_5\colon\Gamma_5\to A_5$ be the
homomorphisms with $\theta_2(b_2)=y$, $\theta_2(c_2)=z$, $\theta_3(a_3)=x$,
$\theta_3(c_3)=z$, $\theta_5(a_5)=x$ and $\theta_5(b_5)=y$, which exist because $x$, $y$,
$z$ have orders $2$, $3$, $5$, and let $R_p=\ker\theta_p$. Put

$$
H_{A_5}=\{(g_2,g_3,g_5)\in\Gamma_2\times\Gamma_3\times\Gamma_5:
\theta_2(g_2)=\theta_3(g_3)=\theta_5(g_5)\},
$$

$$
u=(c_2b_2^{-1},a_3,a_5),\qquad v=(b_2,a_3c_3,b_5),
$$

and let $K_{A_5}$ be the subgroup of $E_2\times E_3\times E_5$ of the triples whose
coordinates have the same image in $A_5$, where $E_p$, with its maps $\iota_p$ and
$\bar\theta_p$, is the relative pro-$p$ completion of $\Gamma_p$ along $\theta_p$
({prf:ref}`def-relative-pro-p-completion`).
:::

:::{prf:proposition} Section 4, equations (11) and (12) of {cite}`LupiniNonindicable2026`
:label: prop-a5-fibre-product-ranks

In the notation of {prf:ref}`def-a5-fibre-product`:

- (i) each $\theta_p$ is an epimorphism that is injective on the two cyclic factors of
  $\Gamma_p$, whose orders are prime to $p$; so $S=A_5$ and the groups $\Gamma_p$ and maps
  $\theta_p$, for $p\in\{2,3,5\}$, satisfy the hypotheses of
  {prf:ref}`prop-fibre-product-construction`, whose groups $H$ and $K$ are then
  $H_{A_5}$ and $K_{A_5}$;
- (ii) $R_2$, $R_3$ and $R_5$ are free groups of ranks $29$, $19$ and $11$;
- (iii) if $T_p$ is a Sylow $p$-subgroup of $A_5$, then $\theta_p^{-1}(T_p)$ is a free group
  of rank $8$, $7$ and $3$ for $p=2$, $3$ and $5$;
- (iv) the Sylow $p$-subgroups of $K_{A_5}$ are free pro-$p$ groups of rank $8$, $7$ and $3$
  for $p=2$, $3$ and $5$, and trivial for every other prime $p$.
:::

:::{prf:proof}
By {prf:ref}`lem-a5-triangle-presentation` the pairs $y,z$; $x,z$; $x,y$ generate
$A_5$, so the maps $\theta_p$ are surjective, and they send the generators of the factors
of $\Gamma_p$, of orders $3,5$; $2,5$; $2,3$, to elements of the same orders, so they are
injective on the factors. The primes dividing $|A_5|=60$ are $2$, $3$ and $5$. This
proves (i). Each $R_p$ has index $60$ in $\Gamma_p$ and meets every conjugate of the
factors in $\{e\}$ ({prf:ref}`cor-relative-completion-cyclic`), so
{prf:ref}`lem-free-product-subgroup-rank` gives the ranks

$$
1+60\Bigl(1-\frac13-\frac15\Bigr)=29,\quad
1+60\Bigl(1-\frac12-\frac15\Bigr)=19,\quad
1+60\Bigl(1-\frac12-\frac13\Bigr)=11.
$$

As $60=4\cdot3\cdot5$, the Sylow subgroups $T_2$, $T_3$, $T_5$ have orders $4$, $3$, $5$,
so $\theta_p^{-1}(T_p)$ has index $15$, $20$, $12$ in $\Gamma_p$; it meets every
conjugate of the factors in $\{e\}$ ({prf:ref}`cor-relative-completion-cyclic`), and
{prf:ref}`lem-free-product-subgroup-rank` gives the ranks
$1+15\cdot\frac7{15}=8$, $1+20\cdot\frac3{10}=7$ and $1+12\cdot\frac16=3$. Finally, by
{prf:ref}`prop-fibre-product-construction` the Sylow $p$-subgroups of $K_{A_5}$ are
topologically isomorphic to those of $E_p$ for $p\in\{2,3,5\}$, which are free pro-$p$
groups of the rank of $\theta_p^{-1}(T_p)$ ({prf:ref}`cor-relative-completion-cyclic`),
and trivial for the other primes.
:::

:::{prf:lemma} proof of Theorem 1.1 of {cite}`LupiniNonindicable2026`
:label: lem-a5-fibre-product-generators

In the notation of {prf:ref}`def-a5-fibre-product`:

- (i) $R_2$, $R_3$ and $R_5$ are the normal closures in $\Gamma_2$, $\Gamma_3$ and
  $\Gamma_5$ of $r_2=(c_2b_2^{-1})^2$, $r_3=(a_3c_3)^3$ and $r_5=(a_5b_5)^5$;
- (ii) $u$ and $v$ are elements of $H_{A_5}$ whose coordinates have the common images $x$
  and $y$ in $A_5$, and they generate $H_{A_5}$;
- (iii) $H_{A_5}$ is not cyclic.
:::

:::{prf:proof}
In $\Gamma_2$ put $a=c_2b_2^{-1}$ and $b=b_2$; then $c_2=ab$, and $\Gamma_2$ has the
presentation $\langle a,b\mid b^3=(ab)^5=e\rangle$. Adding the relation $a^2=e$ gives
the group $T$ of {prf:ref}`lem-a5-triangle-presentation`, and $\theta_2$ maps $a$ to
$zy^{-1}=x$ and $b$ to $y$; so $\theta_2$ induces the isomorphism $T\to A_5$ of that
lemma, and its kernel $R_2$ is the normal closure of $a^2=r_2$. In $\Gamma_3$ put $a=a_3$
and $b=a_3c_3$; then $c_3=a^{-1}b=ab$, $\Gamma_3=\langle a,b\mid a^2=(ab)^5=e\rangle$,
adding $b^3=e$ gives $T$, and $\theta_3$ maps $a$ to $x$ and $b$ to $xz=y$; so $R_3$ is the
normal closure of $b^3=r_3$. In $\Gamma_5$, adding $(a_5b_5)^5=e$ gives $T$, with $\theta_5$
mapping $a_5$ to $x$ and $b_5$ to $y$; so $R_5$ is the normal closure of $r_5$. This proves
(i).

The coordinates of $u$ are mapped to $zy^{-1}=x$, $x$, $x$, and those of $v$ to $y$,
$xz=y$, $y$; so $u,v\in H_{A_5}$. Let $L$ be the subgroup they generate. Since

$$
uv=(c_2,c_3,a_5b_5),
$$

the coordinate projections map $L$ onto $\Gamma_2$ (which is generated by the first
coordinates $b_2$ of $v$ and $c_2$ of $uv$), onto $\Gamma_3$ (by $a_3$ and $c_3$) and onto
$\Gamma_5$ (by $a_5$ and $b_5$). Direct calculation gives

$$
u^2=(r_2,e,e),\qquad v^3=(e,r_3,e),\qquad (uv)^5=(e,e,r_5).
$$

Conjugating $u^2$ by the elements of $L$, whose first coordinates range over
$\Gamma_2$, gives all elements $(gr_2g^{-1},e,e)$ with $g\in\Gamma_2$, which generate
$R_2\times\{e\}\times\{e\}$ by (i); similarly $L$ contains $\{e\}\times R_3\times\{e\}$ and
$\{e\}\times\{e\}\times R_5$. So $L$ contains $R_2\times R_3\times R_5$, the kernel of the
homomorphism $H_{A_5}\to A_5$ given by the common image, and $L$ maps onto $A_5$, as $x$
and $y$ generate it ({prf:ref}`lem-a5-triangle-presentation`). Thus $L=H_{A_5}$, proving
(ii). The group $H_{A_5}$ maps onto the nonabelian group $A_5$, so it is not cyclic.
:::

:::{prf:proposition} Proposition 4.1 of {cite}`LupiniNonindicable2026`
:label: prop-a5-fibre-product-abelianization

The abelianisation $H_{A_5}/[H_{A_5},H_{A_5}]$ of the group $H_{A_5}$ of
{prf:ref}`def-a5-fibre-product` is isomorphic to $(\mathbb{Z}/60\mathbb{Z})^2$.
:::

:::{prf:proof}
The structure of the argument is that of Proposition 4.1 of {cite}`LupiniNonindicable2026`,
which computes the groups $M_p$ and the element $\zeta$ below with the five-term exact
sequence of integral homology and the Schur multiplier of $A_5$; here the central
extension $\Gamma'$ of {prf:ref}`lem-binary-icosahedral` takes their place. Write
$H=H_{A_5}$, and let $N=R_2\times R_3\times R_5$, the kernel of the epimorphism $H\to A_5$
given by the common image.

For $p\in\{2,3,5\}$ let $G_p=\Gamma_p/[R_p,\Gamma_p]$, let $\rho_p\in G_p$ be the image of
the element $r_p$ of {prf:ref}`lem-a5-fibre-product-generators`, and let $M_p$ be the
image of $R_p$ in $G_p$. Then $M_p$ is central in $G_p$, and it is cyclic, generated by
$\rho_p$, since $R_p$ is generated by the conjugates of $r_p$
({prf:ref}`lem-a5-fibre-product-generators`), all of which have image $\rho_p$.

*The commutators with $N$.* The coordinate projections of $H$ are surjective, so
for $r\in R_2$ and $g\in\Gamma_2$ there is $h\in H$ with first coordinate $g$, and
$[(r,e,e),h]=([r,g],e,e)$; arguing likewise in the other coordinates, $[N,H]$ contains
$[R_2,\Gamma_2]\times[R_3,\Gamma_3]\times[R_5,\Gamma_5]$, and it is contained in it, since
$[(n_p)_p,(h_p)_p]=([n_p,h_p])_p$. So the homomorphism $H\to G_2\times G_3\times G_5$ has
kernel $[N,H]$ and identifies $\bar H=H/[N,H]$ with a subgroup of $G_2\times G_3\times
G_5$, in which the image $\bar N$ of $N$ is $M_2\times M_3\times M_5$, central in $\bar
H$. As $[N,H]\subseteq[H,H]$, $H_{\mathrm{ab}}\cong\bar H_{\mathrm{ab}}$.

*A homomorphism from $\Gamma'$.* Let $\bar u$ and $\bar v$ be the images of $u$ and
$v$ in $\bar H$, and put

$$
Y_1=\bar u\,(\rho_2^7,\rho_3^5,\rho_5^{-3}),\qquad
Y_2=\bar v\,(\rho_2^5,\rho_3^3,\rho_5^{-2}),\qquad
\zeta=(\rho_2^{15},\rho_3^{10},\rho_5^{-6}),
$$

elements of $\bar H$, since the triples lie in $\bar N$. We claim that
$Y_1^2=Y_2^3=\zeta$ and $(Y_1Y_2)^5=\zeta^4$. It suffices to compute coordinatewise,
where $\rho_p$ is central. In $G_2$: $(c_2b_2^{-1}\rho_2^7)^2=\rho_2^{15}$,
$(b_2\rho_2^5)^3=\rho_2^{15}$, and $c_2b_2^{-1}\rho_2^7\,b_2\rho_2^5=c_2\rho_2^{12}$ has
fifth power $\rho_2^{60}$. In $G_3$: $(a_3\rho_3^5)^2=\rho_3^{10}$,
$(a_3c_3\rho_3^3)^3=\rho_3^{10}$, and $a_3\rho_3^5\,a_3c_3\rho_3^3=c_3\rho_3^8$ has fifth
power $\rho_3^{40}$. In $G_5$: $(a_5\rho_5^{-3})^2=\rho_5^{-6}$,
$(b_5\rho_5^{-2})^3=\rho_5^{-6}$ and $(a_5b_5\rho_5^{-5})^5=\rho_5^{-24}$. With
$Y_3=\zeta(Y_1Y_2)^{-1}$, and $\zeta$ central, it follows that
$Y_1^2=Y_2^3=Y_3^5=Y_1Y_2Y_3=\zeta$; so there is a homomorphism $\Psi\colon\Gamma'\to\bar
H$ with $\Psi(y_i)=Y_i$ and $\Psi(c)=\zeta$ ({prf:ref}`lem-binary-icosahedral`).

*The orders of the groups $M_p$.* As $c^2=e$, $\zeta^2=e$, that is,
$\rho_2^{30}=\rho_3^{20}=\rho_5^{12}=e$. Conversely, the homomorphisms from $\Gamma_2$ to $C_3\times
C_5$, from $\Gamma_3$ to $C_2\times C_5$ and from $\Gamma_5$ to $C_2\times C_3$ that
send the generators of the two factors to generators of the two factors map $r_2$, $r_3$
and $r_5$ to elements of orders $15$, $10$ and $6$; these homomorphisms kill
$[R_p,\Gamma_p]$, as their targets are abelian, so the order of $\rho_p$
is divisible by $15$, $10$ and $6$ respectively. Let $Q$ be the quotient of
$\Gamma'\times\mathbb{Z}/4\mathbb{Z}$ by its central subgroup $\{(e,0),(c,2)\}$, and write
$[g,k]$ for the image of $(g,k)$. As $[y_1,1]^2=[c,2]$, $[y_2,2]^3=[c,6]$ and
$[y_1y_2,0]^5=[(y_1y_2)^5,0]$, with $(y_1y_2)^5=(cy_3^{-1})^5=e$, are trivial, there are
homomorphisms from $\Gamma_2$, $\Gamma_3$ and $\Gamma_5$ to $Q$ with

$$
b_2\mapsto[y_2,2],\quad c_2\mapsto[y_1y_2,0];\qquad
a_3\mapsto[y_1,1],\quad c_3\mapsto[y_1y_2,0];
$$

$$
a_5\mapsto[y_1,1],\quad b_5\mapsto[y_2,2].
$$

They map $r_2$ to $[y_1,2]^2=[c,0]$, of order two, and $r_3$ to $[cy_2,1]^3=[e,3]$ and
$r_5$ to $[(y_1y_2)^5,15]=[e,3]$, of order four. These images are central, so the normal
closures $R_p$ of the elements $r_p$ are mapped into central subgroups and the subgroups
$[R_p,\Gamma_p]$ are killed. Hence the order of $\rho_2$ is even and those of $\rho_3$ and
$\rho_5$ are divisible by four. Altogether $M_2$, $M_3$ and $M_5$ are cyclic of orders
$30$, $20$ and $12$, generated by $\rho_2$, $\rho_3$ and $\rho_5$.

*The commutator subgroup.* By {prf:ref}`lem-a5-fibre-product-generators`, $\bar H$
is generated by $\bar u$ and $\bar v$, which are $Y_1$ and $Y_2$ times central elements of
$\bar N$; so $\bar H=\Psi(\Gamma')\bar N$ and, $\Gamma'$ being perfect,
$[\bar H,\bar H]=[\Psi(\Gamma'),\Psi(\Gamma')]=\Psi([\Gamma',\Gamma'])=\Psi(\Gamma')$.
The composite of $\Psi$ with the epimorphism $\bar H\to A_5$ given by the common image
sends $y_1$ to $x$ and $y_2$ to $y$, and $\Gamma'$ is generated by $y_1$ and $y_2$,
as $y_3=(y_1y_2)^{-1}y_1^2$; so it is the epimorphism of
{prf:ref}`lem-binary-icosahedral`, with kernel $\{e,c\}$; hence
$\Psi(\Gamma')\cap\bar N=\{e,\zeta\}$, and

$$
H_{\mathrm{ab}}\cong\bar H/\Psi(\Gamma')=\Psi(\Gamma')\bar N/\Psi(\Gamma')\cong\bar
N/\{e,\zeta\}.
$$

*The computation.* Identify $\bar N$ with
$\mathbb{Z}/30\mathbb{Z}\times\mathbb{Z}/20\mathbb{Z}\times\mathbb{Z}/12\mathbb{Z}$
through the generators $\rho_p$; then $\zeta=(15,10,6)$. The components of $\zeta$ of order
prime to two vanish, so the $3$- and $5$-primary parts of $\bar N/\{e,\zeta\}$ are
$(\mathbb{Z}/3\mathbb{Z})^2$ and $(\mathbb{Z}/5\mathbb{Z})^2$. The $2$-primary part of
$\bar N$ is $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/4\mathbb{Z}\times\mathbb{Z}/4\mathbb{Z}$,
in which $\zeta$ is $(1,2,2)$, and $(\alpha,\beta,\gamma)\mapsto(\beta+2\alpha,\gamma+2\alpha)$
induces an isomorphism from its quotient by $\{0,(1,2,2)\}$ onto
$(\mathbb{Z}/4\mathbb{Z})^2$. So $H_{\mathrm{ab}}\cong(\mathbb{Z}/4\mathbb{Z})^2\times
(\mathbb{Z}/3\mathbb{Z})^2\times(\mathbb{Z}/5\mathbb{Z})^2\cong(\mathbb{Z}/60\mathbb{Z})^2$.
:::

:::{prf:theorem} Theorem 1.1 of {cite}`LupiniNonindicable2026`
:label: thm-nonindicable-subgroup

In the notation of {prf:ref}`def-a5-fibre-product`, the homomorphisms $\theta_2$,
$\theta_3$ and $\theta_5$ are epimorphisms that are injective on the cyclic factors, and
the group $H_{A_5}$ has the following properties.

- (i) It is infinite, torsion-free and finitely presented.
- (ii) It has a normal subgroup of index $60$ isomorphic to $F_{29}\times F_{19}\times
  F_{11}$, where $F_r$ is the free group of rank $r$.
- (iii) Its abelianisation $H_{A_5}/[H_{A_5},H_{A_5}]$ is isomorphic to
  $(\mathbb{Z}/60\mathbb{Z})^2$.
- (iv) It is isomorphic to a subgroup of $\widehat{F}_d$ for every integer $d\ge2$.
- (v) It is generated by two elements, and it is not cyclic.
:::

:::{prf:proof}
By {prf:ref}`prop-a5-fibre-product-ranks`(i) the maps $\theta_p$ are epimorphisms
injective on the factors, and {prf:ref}`prop-fibre-product-construction` applies to
$H=H_{A_5}$ and $K=K_{A_5}$, giving (i). The kernel of the epimorphism $H_{A_5}\to A_5$
given by the common image is $R_2\times R_3\times R_5$, of index $60$, which is
isomorphic to $F_{29}\times F_{19}\times F_{11}$ by
{prf:ref}`prop-a5-fibre-product-ranks`(ii); this is (ii). Part (iii) is
{prf:ref}`prop-a5-fibre-product-abelianization`, and (v) is
{prf:ref}`lem-a5-fibre-product-generators`. For (iv), the group $K_{A_5}$ is projective
({prf:ref}`prop-fibre-product-construction`) and topologically generated by the
images of $u$ and $v$ under the homomorphism $j$ of that proposition, since $u$ and $v$
generate $H_{A_5}$ and $j(H_{A_5})$ is dense; by
{prf:ref}`lem-projective-closed-subgroup-free` it is topologically isomorphic to a closed
subgroup of $\widehat{F}_2$, and so $H_{A_5}$ is isomorphic to a subgroup of
$\widehat{F}_2$, which is isomorphic to a closed subgroup of $\widehat{F}_d$ for $d\ge2$
({prf:ref}`prop-free-profinite-retract`).
:::

:::{prf:corollary} Section 4, after Proposition 4.1 of {cite}`LupiniNonindicable2026`
:label: cor-free-profinite-not-locally-indicable

Let $F$ be a free profinite group on a set with at least two elements, for instance
$\widehat{F}_d$ with $d\ge2$. Then $F$, regarded as an abstract group, has a nontrivial
finitely presented subgroup $H$ such that every homomorphism from $H$ to $\mathbb{Z}$ is
trivial; in particular $F$ is not locally indicable.
:::

:::{prf:proof}
By {prf:ref}`prop-free-profinite-retract`, $F$ has a closed subgroup isomorphic to
$\widehat{F}_2$, which has a subgroup $H$ isomorphic to $H_{A_5}$
({prf:ref}`thm-nonindicable-subgroup`). This group is infinite, finitely presented and
has finite abelianisation, so every homomorphism from it to the torsion-free group
$\mathbb{Z}$ has finite, hence trivial, image. So $H$ is a nontrivial finitely generated
subgroup of $F$ that is not indicable, and $F$ is not locally indicable
({prf:ref}`def-locally-indicable`).
:::

:::{prf:remark}
:label: rem-local-indicability-context

Jaikin-Zapirain proved that a finitely generated residually finite group with the same
finite quotients as a finitely generated free group or a surface group is locally
indicable (Corollary 1.2, p. 3 of {cite}`JaikinZapirain2023`), and conjectured that every
finitely generated free profinite group is locally indicable as an abstract group
(Conjecture 4, p. 3 of {cite}`JaikinZapirain2023`). The question is Problem 25 of the problem
list of the workshop Profinite Rigidity held in Madrid in June 2023
(p. 3 of {cite}`ProfiniteRigidityProblems2023`), and Conte recalls the conjecture in her thesis
(pp. 113–114 of {cite}`Conte2023`). {prf:ref}`cor-free-profinite-not-locally-indicable`
shows that the conjecture fails {cite}`LupiniNonindicable2026`.

Right after stating the conjecture, Jaikin-Zapirain observes that a nonabelian free
profinite group, unlike a free pro-$p$ group, has finitely generated closed subgroups with
trivial abelianisation, namely the universal Frattini covers of finite perfect groups
(p. 3 of {cite}`JaikinZapirain2023`). Nikolov conjectured that every finitely generated perfect
profinite group has a dense finitely generated subgroup that is perfect as an abstract
group (Conjecture B2, p. 1 of {cite}`Nikolov2023`), and noted that this conjecture for perfect
profinite groups with an open pronilpotent subgroup, applied to universal Frattini covers,
would answer Jaikin-Zapirain's question in the negative (p. 1 of {cite}`Nikolov2023`). Pagano
and Shusterman constructed, for every $d\ge2$, a projective profinite group topologically
generated by $d$ elements, perfect as an abstract group, whose finite continuous quotients
are exactly the finite perfect groups generated by $d$ elements
(Theorem 7.1(ii) and (iv) of {cite}`PaganoShusterman2026`); this proves Nikolov's
Conjecture B1, and they distinguish it from Conjecture B2
(Remark 7.14 of {cite}`PaganoShusterman2026`).

For local indicability a finite abelianisation suffices, and no perfect subgroup is
needed. In {prf:ref}`prop-fibre-product-construction`, the closure $K$ of $H$ is
projective and has no nontrivial continuous abelian quotient
({prf:ref}`prop-fibre-product-closure-perfect`); its open normal subgroup
$\prod_pR_p^{\widehat{p}}$ is a product of pro-$p$ groups for distinct primes $p$, hence
pronilpotent, that is, an inverse limit of finite nilpotent groups; and $K$ has the
universal Frattini cover of $S$ as a retract
({prf:ref}`prop-frattini-cover-retract`). Yet $H$ has a nontrivial finite
abelianisation and no perfect subgroup other than $\{e\}$
({prf:ref}`prop-fibre-product-closure-perfect`
and {prf:ref}`prop-fibre-product-no-perfect`). So a finitely generated dense subgroup of a
profinite group without nontrivial continuous abelian quotients can have nontrivial
finite abelian quotients, which are then not continuous for the topology induced from the
closure, and $K$ is a quotient of the profinite completion of $H$ but not that completion
(Section 5 of {cite}`LupiniNonindicable2026`).
:::

% formalisation-note

That every closed subgroup of a profinite group is an intersection of open
subgroups is formalised in Mathlib, in the file
`Mathlib/Topology/Algebra/ClopenNhdofOne.lean` (Nailin Guan, Yi Song,
Xuchun Li and Bryan Wang).
