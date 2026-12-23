(sec-subshift-conjugacy)=
# Topological conjugacy of subshifts

Subshifts are the closed invariant subsets of a Bernoulli shift, and topological conjugacy is
their natural isomorphism. For subshifts over a fixed finite alphabet it is a countable Borel
equivalence relation, so the theory of countable Borel equivalence relations measures how hard
subshifts are to classify. In general this relation is universal, while for minimal subshifts
its complexity is open, with results for rank-one and Toeplitz subshifts.

:::{prf:definition} Subshifts and topological conjugacy
:label: def-subshift

Let $G$ be a countable group and $k\geq2$ an integer. The Bernoulli shift of $G$
on $k^G$ is the action $(g\cdot x)(h)=x(g^{-1}h)$, and a *subshift*, or
*subflow*, of $k^G$ is a non-empty closed $G$-invariant subset; it is
*minimal* if every orbit in it is dense, and *free* if no element other
than $1_G$ fixes a point of it. Two subshifts
$S$ and $T$ are *topologically conjugate* if there is a homeomorphism
$f\colon S\to T$ that commutes with the action of $G$. On the space of subshifts
of $k^G$, with the Vietoris topology, topological conjugacy ${\mathrm{TC}}$ and
its restrictions ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$, and ${\mathrm{TC}_{MF}}$ to the
free, the minimal, and the free minimal subshifts are countable Borel equivalence
relations.
:::

:::{prf:theorem} Nonsmoothness of topological conjugacy
:label: thm-subshift-e0

Let $G$ be a countably infinite group and $k\geq2$. Then $E_0$ Borel embeds into
${\mathrm{TC}}$, ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$, and ${\mathrm{TC}_{MF}}$. Hence none of these relations has a
complete invariant computed by a Borel function, and $G$ has uncountably many
free minimal continuous actions on compact metric spaces, pairwise not
topologically conjugate.
:::

:::{prf:theorem} Locally finite groups and other groups
:label: thm-subshift-dichotomy

Let $G$ be a countably infinite group and $k\geq2$. If $G$ is locally finite,
that is, if every finite subset generates a finite subgroup, then
${\mathrm{TC}}$, ${\mathrm{TC}_F}$, ${\mathrm{TC}_M}$, and ${\mathrm{TC}_{MF}}$ are
Borel bireducible with $E_0$. If $G$ is not locally finite, then ${\mathrm{TC}}$
and ${\mathrm{TC}_F}$ are universal countable Borel equivalence relations. This applies in particular
to $G=\mathbb{Z}^n$ with $n\geq1$.
:::

:::{prf:remark} Minimal subshifts
:label: rem-minimal-subshifts

For minimal subshifts of $k^{\mathbb{Z}}$, topological conjugacy lies between
$E_0$ and $E_\infty$, and its exact complexity is open. On some classes more is known.
Topological isomorphism of non-degenerate rank-one systems is Borel
bireducible with $E_0$, so that topological conjugacy of minimal rank-one
systems has the complexity of $E_0$. Topological conjugacy is not smooth on Toeplitz subshifts, the minimal subshifts
that contain a sequence in which every block appears periodically.
:::

:::{prf:theorem} Toeplitz subshifts
:label: thm-toeplitz-conjugacy

1. If $G$ is a residually finite nonamenable group, topological conjugacy of
   Toeplitz $G$-subshifts is a nonamenable equivalence relation; on the free Toeplitz $G$-subshifts it is not
   hyperfinite.
1. Topological conjugacy of Toeplitz subshifts with separated holes over a
   finite alphabet is hyperfinite, and in particular amenable. Whether
   topological conjugacy of all Toeplitz subshifts is hyperfinite is
   open.
:::

:::{prf:remark} Cantor minimal systems
:label: rem-cantor-minimal

Topological conjugacy of pointed Cantor minimal systems is Borel
bireducible with ${=^+}$, and ${=^+}$ is Borel reducible to topological
conjugacy of Cantor minimal systems.
Conjugacy of all homeomorphisms of the Cantor space is Borel complete
({prf:ref}`rem-cantor-homeomorphisms`).
:::

% history

That topological conjugacy of subshifts has countable classes goes back to the theorem of
Curtis, Hedlund, and Lyndon that continuous maps commuting with the shift are given by finite
block codes, published by Hedlund in 1969 {cite:p}`Hedlund1969`. Clemens proved in 2009 that,
for the group $\mathbb{Z}$ and the alphabet with two symbols, this relation is a universal
countable Borel equivalence relation, and then the same for $\mathbb{Z}^n$ (Theorems 11 and 12
of {cite}`Clemens2009`; Theorem 11.12 of {cite}`Kechris2024`). In a memoir of 2016, received in
2011, Gao, Jackson, and Seward treated all countably infinite groups, and found that the answer
depends on whether the group is locally finite (Theorems 1.5.3 and 1.5.6 of
{cite}`GaoJacksonSeward2016`). They asked how complex the relation is on free minimal subshifts.

For minimal subshifts over $\mathbb{Z}$ the question is still open; Gao states it in the list of
problems of Buzzi, Chandgotia, Foreman, Gao, García-Ramos, Gorodetski, Le Maître,
Rodríguez-Hertz, and Sabok (Question 1.8 of {cite}`BuzziEtAl2023`), together with two questions
on Cantor minimal systems (Questions 1.6 and 1.7 of {cite}`BuzziEtAl2023`). Thomas gave in 2013
a direct proof that conjugacy of minimal subshifts is not smooth, by means of Toeplitz subshifts
{cite:p}`Thomas2013Subshifts`, as Kaya reports (Section 1 of {cite}`Kaya2017`). Gao and Hill
settled the rank-one systems in 2016 (Theorem 1.3 of {cite}`GaoHill2016`).

The first part of {prf:ref}`thm-toeplitz-conjugacy` is due to Sabok and Tsankov, who also proved
that conjugacy of Toeplitz subshifts over $\mathbb{Z}$ with separated holes is amenable, and
asked whether conjugacy of all Toeplitz subshifts is hyperfinite {cite:p}`SabokTsankov2017`; the
statement on free Toeplitz subshifts is taken from the book of Kechris (Example 7.7 of
{cite}`Kechris2024`). Kaya answered their question in part, by the second part of the theorem
{cite:p}`Kaya2017`, and also proved the results on Cantor minimal systems in
{prf:ref}`rem-cantor-minimal` (Theorems 1 and 2 of {cite}`Kaya2017Pointed`). The questions
whether conjugacy and flip conjugacy of Cantor minimal systems are Borel are answered in the
negative by two preprints of September 2026, neither of which has been refereed. Deka, Kasprzak,
Kunde, Kwietniak, and García-Ramos show that both relations are complete analytic
{cite:p}`DekaEtAl2026Cantor`. Dai, Deng, Shi, Wu, and Yang show that conjugacy of Cantor minimal
systems is Borel bireducible with isomorphism of countable graphs {cite:p}`DaiEtAl2026Cantor`.
