(sec-subshift-conjugacy)=
# Topological conjugacy of subshifts

Subshifts are the closed invariant subsets of a Bernoulli shift, and topological
conjugacy is their natural isomorphism. For subshifts over a fixed finite
alphabet it is a countable Borel equivalence relation, so the theory of
countable Borel equivalence relations measures how hard subshifts are to
classify. In general this relation is universal (Clemens; Gao, Jackson and
Seward), while for minimal subshifts its complexity is open, with results for
rank-one and Toeplitz subshifts.

:::{prf:definition} Subshifts and topological conjugacy
:label: def-subshift

Let $G$ be a countable group and $k\geq2$ an integer. The Bernoulli shift of $G$
on $k^G$ is the action $(g\cdot x)(h)=x(g^{-1}h)$, and a *subshift*, or
*subflow*, of $k^G$ is a non-empty closed $G$-invariant subset; it is
*minimal* if every orbit in it is dense, and *free* if no element other
than $1_G$ fixes a point of it (Section 1 of {cite}`SabokTsankov2017`). Two subshifts
$S$ and $T$ are *topologically conjugate* if there is a homeomorphism
$f\colon S\to T$ that commutes with the action of $G$. On the space of subshifts
of $k^G$, with the Vietoris topology, topological conjugacy ${\mathrm{TC}}$ and
its restrictions ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$ and ${\mathrm{TC}_{MF}}$ to the
free, the minimal, and the free minimal subshifts are countable Borel equivalence
relations (Section 1.5 of {cite}`GaoJacksonSeward2016`).
:::

:::{prf:theorem} Gao–Jackson–Seward
:label: thm-subshift-e0

Let $G$ be a countably infinite group and $k\geq2$. Then $E_0$ Borel embeds into
${\mathrm{TC}}$, ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$ and ${\mathrm{TC}_{MF}}$
(Theorem 1.5.3 of {cite}`GaoJacksonSeward2016`). Hence none of these relations has a
complete invariant computed by a Borel function
(Corollary 1.5.4 of {cite}`GaoJacksonSeward2016`), and $G$ has uncountably many
free minimal continuous actions on compact metric spaces, pairwise not
topologically conjugate (Corollary 1.5.5 of {cite}`GaoJacksonSeward2016`).
:::

:::{prf:theorem} Clemens, Gao–Jackson–Seward
:label: thm-subshift-dichotomy

Let $G$ be a countably infinite group and $k\geq2$. If $G$ is locally finite,
that is, if every finite subset generates a finite subgroup, then
${\mathrm{TC}}$, ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$ and ${\mathrm{TC}_{MF}}$ are
Borel bireducible with $E_0$. If $G$ is not locally finite, then ${\mathrm{TC}}$
and ${\mathrm{TC}_F}$ are universal countable Borel equivalence relations
(Theorem 1.5.6 of {cite}`GaoJacksonSeward2016`). For $G=\mathbb{Z}^n$ the universality
of ${\mathrm{TC}}$ is a theorem of Clemens, who proves it for $k=2$, first for
$n=1$ and then for every $n\geq1$ (Theorems 11 and 12 of {cite}`Clemens2009`; Section 1.5 of {cite}`GaoJacksonSeward2016`; Theorem 11.12 of {cite}`Kechris2024`).
:::

:::{prf:remark} Minimal subshifts
:label: rem-minimal-subshifts

For minimal subshifts of $k^{\mathbb{Z}}$, topological conjugacy lies between
$E_0$ and $E_\infty$, and its exact complexity is open
(Question 1.8 of {cite}`BuzziEtAl2023`). On some classes it is known: Gao and Hill
showed that topological isomorphism of non-degenerate rank-one systems is Borel
bireducible with $E_0$, so that topological conjugacy of minimal rank-one
systems has the complexity of $E_0$ (Theorem 1.3 and Section 1.3 of {cite}`GaoHill2016`),
and Thomas that it is not smooth on Toeplitz subshifts, the minimal subshifts
that contain a sequence in which every block appears periodically
(Section 1 of {cite}`Kaya2017`).
:::

:::{prf:theorem} Sabok–Tsankov, Kaya
:label: thm-toeplitz-conjugacy

1. If $G$ is a residually finite nonamenable group, topological conjugacy of
   Toeplitz $G$-subshifts is a nonamenable equivalence relation
   (abstract of {cite}`SabokTsankov2017`); on the free Toeplitz $G$-subshifts it is not
   hyperfinite (Example 7.7 of {cite}`Kechris2024`).
1. Topological conjugacy of Toeplitz subshifts with separated holes over a
   finite alphabet is hyperfinite (abstract of {cite}`Kaya2017`). This strengthens the
   theorem of Sabok and Tsankov that it is amenable
   (abstract of {cite}`SabokTsankov2017`), and answers in part their question whether
   topological conjugacy of all Toeplitz subshifts is hyperfinite, which remains
   open (Section 1 of {cite}`Kaya2017`).
:::

:::{prf:remark} Cantor minimal systems
:label: rem-cantor-minimal

Kaya proved that topological conjugacy of pointed Cantor minimal systems is Borel
bireducible with ${=^+}$, and that ${=^+}$ is Borel reducible to topological
conjugacy of Cantor minimal systems (Theorems 1 and 2 of {cite}`Kaya2017Pointed`);
whether topological conjugacy, and flip conjugacy, of
Cantor minimal systems are Borel is open (Questions 1.6 and 1.7 of {cite}`BuzziEtAl2023`).
Conjugacy of all homeomorphisms of the Cantor space is Borel complete
({prf:ref}`rem-cantor-homeomorphisms`).
:::
