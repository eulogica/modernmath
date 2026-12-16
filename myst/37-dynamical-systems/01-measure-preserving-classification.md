(sec-measure-preserving-classification)=
# Classification of measure-preserving actions

Ergodic theory classifies measure-preserving actions up to conjugacy, and, more
coarsely, up to orbit equivalence. Some classes have concrete invariants: the
entropy for Bernoulli shifts (Ornstein) and the set of eigenvalues for
transformations with discrete spectrum (Halmos and von Neumann). In general,
conjugacy of ergodic transformations is not even Borel (Foreman, Rudolph and
Weiss), and for every nonamenable group conjugacy and orbit equivalence of its
free ergodic actions are not Borel (Gardella and Lupini).

:::{prf:definition} Spaces of measure-preserving actions
:label: def-pmp-actions

Let $(X,\mu)$ be the standard atomless probability space and $\Gamma$ a countable
group. A measure-preserving (pmp) action of $\Gamma$ on $(X,\mu)$ is
*ergodic* if every invariant measurable set is null or co-null, and
*free* if for every $g\neq1$ the set of points fixed by $g$ is null
(Section 1.2 of {cite}`GardellaLupini2026`). The pmp actions of $\Gamma$ on $(X,\mu)$
form a Polish space with the weak topology, in which the free ergodic actions
form a $G_\delta$ subset $\mathrm{FE}_\Gamma(X,\mu)$, again Polish
(Section 1.2 of {cite}`GardellaLupini2026`). Two actions are *conjugate* if a
measure-preserving bijection carries one to the other
(Chapter 1 of {cite}`GardellaLupini2026`), and *orbit equivalent* if a
measure-preserving bijection carries orbits to orbits almost everywhere
(Section 1.3 of {cite}`GardellaLupini2026`). The conjugacy classes
in $\mathrm{FE}_\Gamma(X,\mu)$ are the orbits of the Polish group
$\mathrm{Aut}(X,\mu)$ of measure-preserving transformations, acting by conjugation
(Section 1.3 of {cite}`GardellaLupini2026`).
:::

:::{prf:theorem} Ornstein
:label: thm-ornstein

Two Bernoulli shifts of $\mathbb{Z}$ are isomorphic if and only if they have the
same entropy (Theorem 15.1.5 of {cite}`Gao2009`). Since the entropy is a real
number, Gao observes, this shows that isomorphism of Bernoulli shifts is smooth
(Section 15.1 of {cite}`Gao2009`).
Through work of Ornstein and Weiss, Bowen, Kerr and Li, and Seward, Bernoulli
shifts of a sofic group are classified up to conjugacy by their sofic entropy
(Section 1.1 of {cite}`GardellaLupini2026`).
:::

:::{prf:remark} Discrete spectrum
:label: rem-halmos-von-neumann

An ergodic measure-preserving transformation with discrete spectrum is
classified up to isomorphism by the countable subset of $\mathbb{C}$ formed by
its eigenvalues, by a theorem of Halmos and von Neumann that Hjorth and Kechris
recall (Section 1 of {cite}`HjorthKechris2000`). They compare it with their
classification of Riemann surfaces by countable subsets of $\mathbb{C}$
({prf:ref}`thm-riemann-countable-invariants`): in both cases the invariant is a
countable set of points rather than a single point
(Section 1 of {cite}`HjorthKechris2000`).
:::

:::{prf:theorem} Foreman–Rudolph–Weiss, Gardella–Lupini
:label: thm-conjugacy-not-borel

Halmos asked when two measure-preserving transformations are conjugate, and
Kechris reformulated the question as whether conjugacy of free ergodic pmp
actions of a countable group $\Gamma$ is Borel
(Section 1.2 and Question 1.1 of {cite}`GardellaLupini2026`).

1. For $\Gamma=\mathbb{Z}$, conjugacy of free ergodic pmp transformations is not
   Borel, by a theorem of Foreman, Rudolph and Weiss, later strengthened by Gerber
   and Kunde (Section 1.2 of {cite}`GardellaLupini2026`). Foreman, Rudolph and Weiss
   show that the pairs of conjugate ergodic transformations form a complete
   analytic set (Corollary 8 of {cite}`ForemanRudolphWeiss2011`).
1. If $\Gamma$ is nonamenable, conjugacy of free ergodic pmp actions of
   $\Gamma$ on $(X,\mu)$ is not Borel, and the same holds for free weakly mixing
   actions (Theorem A of {cite}`GardellaLupini2026`). Gardella and Lupini reduce
   isomorphism of countable abelian groups to this conjugacy relation, which is
   therefore a complete analytic set (Section 1.2 of {cite}`GardellaLupini2026`), by a
   theorem of Downey and Montal\'ban ({prf:ref}`rem-paolini-shelah-history`).

Gardella and Lupini conjecture that conjugacy of free ergodic pmp actions is not
Borel for every infinite amenable group either (Conjecture 1.2 of {cite}`GardellaLupini2026`).
:::

:::{prf:theorem} Gardella–Lupini
:label: thm-orbit-equivalence-not-borel

Let $\Gamma$ be a countable group and ${\sim_{OE}}$ orbit equivalence of free
ergodic pmp actions of $\Gamma$ on $(X,\mu)$.

1. $\Gamma$ is amenable if and only if ${\sim_{OE}}$ has a single class, and
   $\Gamma$ is nonamenable if and only if ${\sim_{OE}}$ is not Borel
   (Theorem B and Corollary C of {cite}`GardellaLupini2026`).
1. If $\Gamma$ is nonamenable, both ${\sim_{OE}}$ and conjugacy have
   uncountably many classes, all of them Borel, without a uniform bound on their
   Borel complexity (Corollary D of {cite}`GardellaLupini2026`).
1. For a nonamenable locally compact second countable unimodular group, the
   relations of conjugacy, orbit equivalence, stable orbit equivalence, von
   Neumann equivalence and stable von Neumann equivalence of its free ergodic pmp
   actions are not Borel (Theorem G of {cite}`GardellaLupini2026`).

The first statement combines the theorem of Dye and of Ornstein and Weiss, that
any two free ergodic pmp actions of countably infinite amenable groups are orbit
equivalent, with the non-Borel part (Section 1.3 of {cite}`GardellaLupini2026`).
:::

:::{prf:remark}
:label: rem-orbit-equivalence-history

Gardella and Lupini survey the results that preceded Theorem B
(Section 1.3 of {cite}`GardellaLupini2026`). Connes and Weiss, and Schmidt, showed that
a nonamenable group without property (T) has two free ergodic pmp actions that
are not orbit equivalent, and Hjorth that a countably infinite group with
property (T) has $2^{\aleph_0}$ such actions, pairwise not orbit equivalent
(Theorems 1.3 and 1.4 of {cite}`Hjorth2005Dye`).
Gaboriau and Popa proved that the free groups $F_n$,
$n\geq2$, have uncountably many free ergodic pmp actions up to orbit
equivalence; Ioana extended this to all groups that contain $F_2$, and Moroz
(formerly Epstein) to all nonamenable groups. That orbit equivalence is not
Borel had been shown for groups with property (T): Gardella and Lupini credit
this to Hjorth (Section 1.3 of {cite}`GardellaLupini2026`), while Moroz and Törnquist
cite Törnquist's proof that, for groups with the relative property (T),
conjugacy and orbit equivalence of weakly mixing free pmp actions are complete
analytic (Section 1 of {cite}`MorozTornquist2021`). For groups that contain a
nonamenable free group $F_n$, $2\leq n\leq\infty$, as a normal subgroup, Moroz and
Törnquist proved that orbit equivalence of weakly mixing free pmp actions is
not Borel, and that their conjugacy is a complete analytic set
(Theorems 1.2 and 1.3 of {cite}`MorozTornquist2021`).
:::

:::{prf:remark} Kakutani equivalence
:label: rem-kakutani

Kakutani equivalence of ergodic measure-preserving transformations is a complete
analytic set, and hence not Borel, by a theorem of Gerber and Kunde
(Theorem 20 of {cite}`GerberKunde2021`). Where it lies among the analytic equivalence
relations, and whether it is Borel reducible to an orbit equivalence relation of
$S_\infty$, are open (Question 1.18 of {cite}`BuzziEtAl2023`).
:::
