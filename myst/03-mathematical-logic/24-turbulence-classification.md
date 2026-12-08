(sec-turbulence-classification)=
# Turbulence and classification by countable structures

Turbulence is not only sufficient for an orbit equivalence relation to resist
classification by countable structures: for the GE groups, and in a broader
sense for all Polish groups, it is the only obstruction. This entry collects
Hjorth's characterisations of generic turbulence, the classifiability of the
actions of products of locally compact groups, the turbulence of the conjugation
action of the unitary group, and the results showing that there is no small basis
of turbulent orbit equivalence relations.

:::{prf:theorem} Hjorth
:label: thm-generic-turbulence-equivalences

Let $G$ be a Polish group and $X$ a nonempty Polish $G$-space. The following
are equivalent (Theorem 3.21 of {cite}`Hjorth2000`).

1. The action is generically turbulent in the sense of
   Definition 3.20 of {cite}`Hjorth2000`.
1. $E^X_G$ is generically ${=^+}$-ergodic.
1. For every countable language $L$, $E^X_G$ is generically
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

:::{prf:theorem} Hjorth
:label: thm-ge-turbulence-dichotomy

Let $G$ be a GE group ({prf:ref}`def-ge-group`), for instance an abelian
Polish group, and $X$ a Polish $G$-space. The following are equivalent
(Theorems 1.8 and 6.40 of {cite}`Hjorth2000`).

1. $E^X_G$ admits classification by countable structures.
1. There is a countable language $L$ such that
   $E^X_G\leq_B^f{\cong_L}$ ({prf:ref}`def-faithful-reduction`).
1. There is no turbulent Polish $G$-space $Y$ with a continuous injective
   $G$-equivariant map from $Y$ into $X$.
:::

:::{prf:theorem} Hjorth
:label: thm-products-locally-compact

Let $G$ be a countable product of locally compact Polish groups and $X$ a Polish
$G$-space. Then $E^X_G$ admits classification by countable structures
(Theorem 1.3 and Corollary 7.43 of {cite}`Hjorth2000`). In particular the actions of
locally compact Polish groups are never turbulent (Chapter 7 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Kechris–Sofronidis
:label: thm-unitary-conjugacy-turbulent

Let $U_\infty$ be the unitary group of an infinite-dimensional separable Hilbert
space. The action of $U_\infty$ on itself by conjugation is generically
turbulent (Theorem 3.27 of {cite}`Hjorth2000`). Consequently, by
{prf:ref}`thm-generic-turbulence-equivalences` and
{prf:ref}`lem-generic-ergodicity-nonreduction`, unitary conjugacy of unitary
operators does not admit classification by countable structures
(Theorem 1.1 of {cite}`Hjorth2000`).
:::

:::{prf:definition} Minimal turbulent relations
:label: def-minimal-turbulent

A turbulent orbit equivalence relation is *minimum turbulent* if it is Borel
reducible to every turbulent orbit equivalence relation. A turbulent orbit
equivalence relation $E^X_G$ is *minimal turbulent* if, for every
$E\leq_BE^X_G$, either $E$ admits classification by countable structures or
$E^X_G\leq_BE$ (Definition 3.31 of {cite}`Hjorth2000`). Hjorth's definition omits the
requirement that $E^X_G$ be turbulent, which the name and Farah's theorem
(Theorem 3.36 of {cite}`Hjorth2000`) presuppose: without it, every orbit equivalence
relation that admits classification by countable structures would be minimal
turbulent.
:::

:::{prf:theorem}
:label: thm-no-basis-turbulence

The following results are recorded by Hjorth (Section 3.4 of {cite}`Hjorth2000`).

1. (Hjorth) There is no minimum turbulent orbit equivalence relation
   (Theorem 3.32 of {cite}`Hjorth2000`), but $E_{\ell^1}$ is minimal turbulent
   (Theorem 3.33 of {cite}`Hjorth2000`).
1. (Oliver) $E_{c_0}$ is not minimal turbulent
   (Theorem 3.34 of {cite}`Hjorth2000`).
1. (Farah) There is no countable family of turbulent orbit equivalence
   relations such that every turbulent orbit equivalence relation lies
   $\leq_B$-above one of them (Theorem 3.35 of {cite}`Hjorth2000`); in fact every
   such family, for the orbit equivalence relations of continuous actions of
   Polish groups on Polish spaces, has the cardinality of the continuum
   (Theorem 1.2 of {cite}`Farah2001Basis1`). There is also a
   turbulent orbit equivalence relation that is not $\leq_B$-above any minimal
   turbulent one (Theorem 3.36 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-turbulence-dichotomy-general

For arbitrary Polish groups Hjorth proves a dichotomy in which classification by
countable structures is replaced by a weaker, definable notion: for every Polish
$G$-space $X$, either $E^X_G$ is reducible to equality of hereditarily countable
sets by an absolutely $\boldsymbol{\Delta}^1_2$ map, or some turbulent Polish
$G$-space embeds continuously and $G$-equivariantly into $X$
(Theorem 9.7 of {cite}`Hjorth2000`). The analogous dichotomy with nonempty
properly generically ergodic spaces in place of turbulent ones yields, for orbit
equivalence relations, the dichotomy of Becker and of Hjorth and Kechris: either
$E^X_G$ is reducible by such a map to equality of bounded subsets of
$\omega_1$, or $E_0\sqsubseteq_cE^X_G$
(Theorem 9.5 and Corollary 9.6 of {cite}`Hjorth2000`).
:::
