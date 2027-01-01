(sec-turbulence-classification)=
# Turbulence and classification by countable structures

Turbulence is not only sufficient for an orbit equivalence relation to resist classification by
countable structures: for the GE groups, and in a broader sense for all Polish groups, it is the
only obstruction. This page collects characterisations of generic turbulence, the
classifiability of the actions of products of locally compact groups, the turbulence of the
conjugation action of the unitary group, and the results showing that there is no small basis of
turbulent orbit equivalence relations.

:::{prf:theorem} Characterisations of generic turbulence
:label: thm-generic-turbulence-equivalences

Let $G$ be a Polish group and $X$ a nonempty Polish $G$-space. The following
are equivalent.

1.  Every orbit is meagre, for comeagre many $x\in X$ the orbit of $x$ is dense, and for
   comeagre many $x,y\in X$ and all basic open $U\ni x$ in $X$ and $V\ni1_G$ in $G$ the
   closure of the local orbit $O(x,U,V)$ meets the orbit of $y$.
1. $E^X_G$ is properly generically ${=^+}$-ergodic.
1. For every countable language $L$, $E^X_G$ is properly generically
   ${\cong_L}$-ergodic.
1. Every orbit is meagre, and for comeagre many $x\in X$ the orbit of $x$ is
   dense and, for all basic open $U\ni x$ in $X$ and $V\ni1_G$ in $G$, the local
   orbit $O(x,U,V)$ is dense in some nonempty open subset of $U$.
1. Some orbit is dense, every orbit is meagre, and there is $x\in X$ such
   that, for all basic open $U\ni x$ in $X$ and $V\ni1_G$ in $G$, the local orbit
   $O(x,U,V)$ is dense in some nonempty open subset of $U$.
1. Some invariant dense $G_\delta$ subset of $X$ is a turbulent Polish
   $G$-space.
:::

:::{prf:theorem} Dichotomy for actions of GE groups
:label: thm-ge-turbulence-dichotomy

Let $G$ be a GE group ({prf:ref}`def-ge-group`), for instance an abelian
Polish group, and $X$ a Polish $G$-space. The following are equivalent.

1. $E^X_G$ admits classification by countable structures.
1. There is a countable language $L$ such that
   $E^X_G\leq_B^f{\cong_L}$ ({prf:ref}`def-faithful-reduction`).
1. There is no turbulent Polish $G$-space $Y$ with a continuous injective
   $G$-equivariant map from $Y$ into $X$.
:::

:::{prf:theorem} Products of locally compact groups
:label: thm-products-locally-compact

Let $G$ be a countable product of locally compact Polish groups and $X$ a Polish
$G$-space. Then $E^X_G$ admits classification by countable structures. In particular the actions of
locally compact Polish groups are never turbulent.
:::

:::{prf:theorem} Conjugacy of unitary operators
:label: thm-unitary-conjugacy-turbulent

Let $U_\infty$ be the unitary group of an infinite-dimensional separable Hilbert
space. The action of $U_\infty$ on itself by conjugation is generically
turbulent. Consequently, by
{prf:ref}`thm-generic-turbulence-equivalences` and
{prf:ref}`lem-generic-ergodicity-nonreduction`, unitary conjugacy of unitary
operators does not admit classification by countable structures.
:::

:::{prf:definition} Minimal turbulent relations
:label: def-minimal-turbulent

A turbulent orbit equivalence relation is *minimum turbulent* if it is Borel
reducible to every turbulent orbit equivalence relation. A turbulent orbit
equivalence relation $E^X_G$ is *minimal turbulent* if, for every
$E\leq_BE^X_G$, either $E$ admits classification by countable structures or
$E^X_G\leq_BE$. Without the
requirement that $E^X_G$ be turbulent, every orbit equivalence
relation that admits classification by countable structures would be minimal
turbulent.
:::

:::{prf:theorem} No small basis
:label: thm-no-basis-turbulence

The turbulent orbit equivalence relations have the following properties.

1.  There is no minimum turbulent orbit equivalence relation, but $E_{\ell^1}$ is minimal turbulent.
1.  $E_{c_0}$ is not minimal turbulent.
1.  There is no countable family of turbulent orbit equivalence
   relations such that every turbulent orbit equivalence relation lies
   $\leq_B$-above one of them; in fact every
   such family, for the orbit equivalence relations of continuous actions of
   Polish groups on Polish spaces, has the cardinality of the continuum. There is also a
   turbulent orbit equivalence relation that is not $\leq_B$-above any minimal
   turbulent one.
:::

:::{prf:remark}
:label: rem-turbulence-dichotomy-general

For arbitrary Polish groups there is a dichotomy in which classification by
countable structures is replaced by a weaker, definable notion: for every Polish
$G$-space $X$, either $E^X_G$ is reducible to equality of hereditarily countable
sets by an absolutely $\boldsymbol{\Delta}^1_2$ map, or some turbulent Polish
$G$-space embeds continuously and $G$-equivariantly into $X$. The analogous dichotomy with nonempty
properly generically ergodic spaces in place of turbulent ones yields, for orbit
equivalence relations, a dichotomy of Glimm–Effros type: either
$E^X_G$ is reducible by such a map to equality of bounded subsets of
$\omega_1$, or $E_0\sqsubseteq_cE^X_G$.
:::

% history

The results of this page belong to the theory of turbulence that Hjorth developed in the second
half of the 1990s and published with proofs in the book of 2000 {cite:p}`Hjorth2000`; a survey of
1997 had announced the turbulence theorem and versions of the dichotomies of this page (Section 8,
p. 337, of {cite}`HjorthKechris1997`). Condition (1) of
{prf:ref}`thm-generic-turbulence-equivalences` is Hjorth's definition of a generically turbulent
action (Definition 3.20 of {cite}`Hjorth2000`), and the GE groups of
{prf:ref}`thm-ge-turbulence-dichotomy` were defined there too (Definition 6.36 and Theorem 6.40 of
{cite}`Hjorth2000`). Kechris gave an exposition of the theory in lectures of 1997, published in
2002 (Sections 7–13 of {cite}`Kechris2002`).

For one locally compact group, {prf:ref}`thm-products-locally-compact` follows from a theorem of
Kechris of 1992: every Borel action of such a group has a Borel section that meets each orbit in a
nonempty countable set, so that the orbit equivalence relation is reducible to a countable one
(Theorem 1.1 and Corollary 1.3 of {cite}`Kechris1992`). Products are due to Hjorth (Corollary 7.43
of {cite}`Hjorth2000`). The unitary group was treated by Kechris and Sofronidis, in a paper that
appeared in 2001 {cite:p}`KechrisSofronidis2001` and is quoted in Hjorth's book (Theorem 3.27 of
{cite}`Hjorth2000`); there it is recalled that Choksi and Nadkarni had shown before that the
orbits are meagre and that some orbit is dense, and proofs are in a book of Nadkarni (Proposition
8.23 and Theorem 8.25 of {cite}`Nadkarni2020`).

The dichotomies in the last remark have an older model, the theorem of Harrington, Kechris, and
Louveau on $E_0$ and the Borel equivalence relations {cite:p}`HKL1990`. In 1995 Hjorth and
Kechris proved a version with reductions to bounded subsets of $\omega_1$
{cite:p}`HjorthKechris1995`: for the orbit equivalence relations of Polish groups (Theorem 2.1 of
{cite}`HjorthKechris1995`), which Becker had obtained independently, and, under a hypothesis on
sharps, for all analytic equivalence relations (Theorem 1 of {cite}`HjorthKechris1995`). Hjorth
recovers the case of orbit equivalence relations (Corollary 9.6 of {cite}`Hjorth2000`), and
obtains it by the method that yields the dichotomy for turbulence (Theorems 9.5 and 9.7 of
{cite}`Hjorth2000`). See also Becker's paper of 1998 {cite:p}`Becker1998`.

Hjorth and Kechris thought it possible in 1997 that the turbulent relations have a finite basis,
and conjectured that $E_{c_0}$, or the relation of the summable ideal, which is equivalent to
$E_{\ell^1}$, is reducible to each of them (Conjecture 7, p. 338, of {cite}`HjorthKechris1997`).
Part (1) of {prf:ref}`thm-no-basis-turbulence` is due to Hjorth, who obtained it in 1996 and
published it in 2000 (Theorem 5.3 and Corollary 6.3 of {cite}`Hjorth2000Banach`). Oliver disproved
Hjorth's conjecture that $E_{c_0}$ is minimal turbulent, and with it the conjecture of 1997, by
reducing to $E_{c_0}$ a large family of incomparable relations; Hjorth's book quotes the result
(Theorem 3.34 of {cite}`Hjorth2000`), which Oliver published in 2006 (Theorem 2.3, p. 2424, of
{cite}`Oliver2006`). Farah showed in 2001 that there is no finite basis, and that a basis has the
cardinality of the continuum (Theorem 1.2 of {cite}`Farah2001Basis1`); the relation without a
minimal turbulent one below it is from the second part of the same work (Corollary 5.7 of
{cite}`Farah2001Basis2`).

The text follows Hjorth's book. The requirement in {prf:ref}`def-minimal-turbulent` that $E^X_G$
be turbulent is missing from Hjorth's definition (Definition 3.31 of {cite}`Hjorth2000`), but the
name and Farah's theorem presuppose it.