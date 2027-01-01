(sec-measure-preserving-classification)=
# Classification of measure-preserving actions

Ergodic theory classifies measure-preserving actions up to conjugacy, and, more coarsely, up to
orbit equivalence. Some classes have concrete invariants: the entropy for Bernoulli shifts and
the set of eigenvalues for transformations with discrete spectrum. In general, conjugacy of
ergodic transformations is not even Borel, and for every nonamenable group conjugacy and orbit
equivalence of its free ergodic actions are not Borel.

:::{prf:definition} Spaces of measure-preserving actions
:label: def-pmp-actions

Let $(X,\mu)$ be the standard atomless probability space and $\Gamma$ a countable
group. A measure-preserving (pmp) action of $\Gamma$ on $(X,\mu)$ is
*ergodic* if every invariant measurable set is null or co-null, and
*free* if for every $g\neq1$ the set of points fixed by $g$ is null. The pmp actions of $\Gamma$ on $(X,\mu)$
form a Polish space with the weak topology, in which the free ergodic actions
form a $G_\delta$ subset $\mathrm{FE}_\Gamma(X,\mu)$, again Polish. Two actions are *conjugate* if a
measure-preserving bijection carries one to the other, and *orbit equivalent* if a
measure-preserving bijection carries orbits to orbits almost everywhere. The conjugacy classes
in $\mathrm{FE}_\Gamma(X,\mu)$ are the orbits of the Polish group
$\mathrm{Aut}(X,\mu)$ of measure-preserving transformations, acting by conjugation.
Transformations and actions that are equal almost everywhere are identified, so that conjugacy is
meant up to null sets; for $\Gamma=\mathbb{Z}$ it is isomorphism modulo null sets (compare
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`).
:::

:::{prf:theorem} Ornstein isomorphism theorem
:label: thm-ornstein

Two Bernoulli shifts of $\mathbb{Z}$ whose bases are standard Borel spaces with probability measures are
isomorphic modulo null sets if and only if they have the same entropy. More generally, the Bernoulli shifts
of a countably infinite sofic group with bases of this kind are classified up to conjugacy by their sofic
entropy.
:::

The entropy of a measure-preserving map is defined in {prf:ref}`def-kolmogorov-sinai-entropy`, and isomorphic maps have the same entropy
({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`). For a Bernoulli shift with countably many letters of the probabilities $p_a$
it is $-\sum_ap_a\log p_a$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`), and for an arbitrary base it is given by
{prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base`.

So isomorphism of the Bernoulli shifts of $\mathbb{Z}$ with standard Borel bases is smooth ({prf:ref}`def-smooth`). Every standard Borel
space is isomorphic to a Borel subset of $[0,1]$, and so it is enough to consider the bases $([0,1],\nu)$, where $\nu$ runs through the
standard Borel space of the probability measures on $[0,1]$. The entropy of the shift is the supremum of the numbers $H_\nu(\eta)$ over the
finite partitions $\eta$ of $[0,1]$ ({prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base`), and by
{prf:ref}`prop-partitions-in-an-algebra` the countably many partitions into finite unions of intervals with rational end points, open,
closed, or half-open, are enough. Each number $H_\nu(\eta)$ is a Borel function of $\nu$. So the entropy is a Borel function of $\nu$ with
values in $[0,\infty]$, and two of these shifts are isomorphic if and only if it has the same value for both.

:::{prf:remark} Discrete spectrum
:label: rem-halmos-von-neumann

An ergodic measure-preserving transformation with discrete spectrum is
classified up to isomorphism by the countable subset of $\mathbb{C}$ formed by
its eigenvalues; this is the Halmos–von Neumann theorem. Compare the
classification of Riemann surfaces by countable subsets of $\mathbb{C}$
({prf:ref}`thm-riemann-countable-invariants`): in both cases the invariant is a
countable set of points rather than a single point.
:::

:::{prf:theorem} Conjugacy is not Borel
:label: thm-conjugacy-not-borel

Let $\Gamma$ be a countable group.

1. For $\Gamma=\mathbb{Z}$, conjugacy of free ergodic pmp transformations is not
   Borel. The pairs of conjugate ergodic transformations form a complete
   analytic set.
1. If $\Gamma$ is nonamenable, conjugacy of free ergodic pmp actions of
   $\Gamma$ on $(X,\mu)$ is not Borel, and the same holds for free weakly mixing
   actions. Isomorphism of countable abelian groups, which is a complete analytic set
   ({prf:ref}`rem-paolini-shelah-history`), is Borel reducible to this conjugacy relation,
   which is therefore a complete analytic set as well.

It is conjectured that conjugacy of free ergodic pmp actions is not
Borel for every infinite amenable group either.
:::

:::{prf:theorem} Orbit equivalence is not Borel
:label: thm-orbit-equivalence-not-borel

Let $\Gamma$ be a countable group and ${\sim_{OE}}$ orbit equivalence of free
ergodic pmp actions of $\Gamma$ on $(X,\mu)$.

1. $\Gamma$ is amenable if and only if ${\sim_{OE}}$ has a single class, and
   $\Gamma$ is nonamenable if and only if ${\sim_{OE}}$ is not Borel.
1. If $\Gamma$ is nonamenable, both ${\sim_{OE}}$ and conjugacy have
   uncountably many classes, all of them Borel, without a uniform bound on their
   Borel complexity.
1. For a nonamenable locally compact second countable unimodular group, the
   relations of conjugacy, orbit equivalence, stable orbit equivalence, von
   Neumann equivalence, and stable von Neumann equivalence of its free ergodic pmp
   actions are not Borel.

The first statement combines the non-Borel part with the fact that
any two free ergodic pmp actions of countably infinite amenable groups are orbit
equivalent.
:::

:::{prf:remark}
:label: rem-orbit-equivalence-history

A nonamenable group without property (T) ({prf:ref}`def-property-t`) has two free ergodic pmp actions that
are not orbit equivalent, and a countably infinite group with
property (T) has $2^{\aleph_0}$ such actions, pairwise not orbit equivalent.
The free groups $F_n$,
$n\geq2$, have uncountably many free ergodic pmp actions up to orbit
equivalence, and so do all groups that contain $F_2$ and, more generally, all nonamenable groups. For groups with the relative property (T),
conjugacy and orbit equivalence of weakly mixing free pmp actions are complete
analytic. For groups that contain a
nonamenable free group $F_n$, $2\leq n\leq\infty$, as a normal subgroup, orbit equivalence of weakly mixing free pmp actions is
not Borel, and their conjugacy is a complete analytic set.
:::

:::{prf:remark} Kakutani equivalence
:label: rem-kakutani

Two ergodic measure-preserving transformations of probability spaces are *Kakutani equivalent* if
they induce isomorphic transformations on two sets of positive measure, for the normalised measures
({prf:ref}`def-kakutani-equivalence`). Kakutani equivalence of ergodic measure-preserving
transformations is a complete analytic set, and hence not Borel. Where it lies among the analytic
equivalence
relations, and whether it is Borel reducible to an orbit equivalence relation of
$S_\infty$, are open.
:::

% history

Halmos and von Neumann showed in 1942 that an ergodic transformation with discrete spectrum is determined up to conjugacy by its eigenvalues
{cite:p}`HalmosVonNeumann1942`. In the 1940s von Neumann also asked whether the Bernoulli shifts of $\mathbb{Z}$ over two and over three
equally likely points are conjugate, as Gardella and Lupini recall (Section 1.1 of {cite}`GardellaLupini2026`). Kolmogorov
{cite:p}`Kolmogorov1958` and Sinai answered no at the end of the 1950s by means of a new invariant, the entropy. Ornstein proved in 1970
that Bernoulli shifts of $\mathbb{Z}$ with the same entropy are isomorphic {cite:p}`Ornstein1970`, and extended the theorem with Weiss to a
large class of amenable groups {cite:p}`OrnsteinWeiss1987`. Walters's book states the theorem of 1970 for all bases that are Lebesgue
spaces, with finite or infinite entropy (Theorem 4.28, p. 105 of {cite}`Walters1982`). Bowen {cite:p}`Bowen2010` and then Kerr and Li
{cite:p}`KerrLi2011` defined an entropy for actions of sofic groups and showed that conjugate Bernoulli shifts have the same entropy. The
converse, that Bernoulli shifts over bases of equal entropy are isomorphic for every countably infinite group, was completed by Seward
{cite:p}`Seward2022`. The remark that Ornstein's theorem makes isomorphism of Bernoulli shifts with finitely many letters smooth is in Gao's
book (Section 15.1 of {cite}`Gao2009`). Hjorth and Kechris compared the theorem of Halmos and von Neumann with their classification of
Riemann surfaces (Section 1 of {cite}`HjorthKechris2000`).

In lectures of 1956 Halmos asked when two measure-preserving transformations are conjugate
{cite:p}`Halmos1956`. Kechris made the question precise in the book on the space of actions of a
countable group {cite:p}`Kechris2010`: is conjugacy of the free ergodic actions a Borel set, or
a complete analytic one? Hjorth had shown in 2001 that isomorphism of all transformations,
ergodic or not, is not Borel {cite:p}`Hjorth2001`. Foreman, Rudolph, and Weiss settled the
ergodic case in 2011 {cite:p}`ForemanRudolphWeiss2011`. Gerber and Kunde strengthened their
theorem in a preprint of 2021, which proves the corresponding statement for Kakutani equivalence
and is the source of {prf:ref}`rem-kakutani` {cite:p}`GerberKunde2021`. That relation goes back
to a paper of Kakutani on induced transformations {cite:p}`Kakutani1943`; the open problems on
it are taken from a list compiled by Buzzi and others (Question 1.18 of {cite}`BuzziEtAl2023`).

Orbit equivalence was introduced by Dye in 1959, with the theorem that any two ergodic
transformations are orbit equivalent {cite:p}`Dye1959`. In 1980 Ornstein and Weiss extended this
to actions of all countably infinite amenable groups {cite:p}`OrnsteinWeiss1980`, while Connes
and Weiss {cite:p}`ConnesWeiss1980` and Schmidt {cite:p}`Schmidt1980` found two actions that are
not orbit equivalent for every nonamenable group without property (T). Hjorth supplied the
groups with property (T) (Theorems 1.3 and 1.4 of {cite}`Hjorth2005Dye`), so that amenability is
characterised by orbit equivalence. Uncountably many actions, pairwise not orbit equivalent,
were found by Gaboriau and Popa for the free groups {cite:p}`GaboriauPopa2005`, by Ioana for the
groups that contain $F_2$ {cite:p}`Ioana2011`, and by Epstein, who later published as Moroz, for
all nonamenable groups, in a preprint of 2007 {cite:p}`Epstein2007`.

Törnquist proved that conjugacy and orbit equivalence are complete analytic for groups with the
relative property (T) {cite:p}`Tornquist2009`; Gardella and Lupini credit the case of property
(T) to Hjorth (Section 1.3 of {cite}`GardellaLupini2026`). Moroz and Törnquist treated the
groups that contain a nonamenable free group as a normal subgroup (Theorems 1.2 and 1.3 of
{cite}`MorozTornquist2021`). Gardella and Lupini proved the results for all nonamenable groups,
that is, part (2) of {prf:ref}`thm-conjugacy-not-borel` and
{prf:ref}`thm-orbit-equivalence-not-borel` (Theorems A, B, and G of {cite}`GardellaLupini2026`).
The conjecture on infinite amenable groups is theirs (Conjecture 1.2 of
{cite}`GardellaLupini2026`). For conjugacy they reduce the isomorphism of countable abelian
groups, which is complete analytic by a theorem of Downey and Montalbán
{cite:p}`DowneyMontalban2008`. The text follows the introduction of their memoir and the account
of Moroz and Törnquist.
