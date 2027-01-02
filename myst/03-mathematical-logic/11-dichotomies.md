(sec-dichotomies)=
# The Silver and Glimm–Effros dichotomies

The bottom of the Borel reducibility order is linear. Silver's theorem places
the identity relation on the reals directly above the countable ones, the
Harrington–Kechris–Louveau theorem places $E_0$ directly above the smooth
relations, and the linearity stops there ({prf:ref}`thm-nodes`).

:::{prf:theorem} Silver's theorem
:label: thm-silver

Let $E$ be a coanalytic equivalence relation on a standard Borel space. Then
either $E$ has countably many classes or $E$ has perfectly many classes.
:::

:::{prf:corollary}
:label: cor-silver-dichotomy

Let $E$ be a Borel equivalence relation on a Polish space. Then either
$E\leq_B\mathrm{id}(\mathbb{N})$ or $\mathrm{id}(2^{\mathbb{N}})\leq_BE$.
Hence
$$
\mathrm{id}(1)<_B\mathrm{id}(2)<_B\cdots<_B\mathrm{id}(\mathbb{N})<_B\mathrm{id}(2^{\mathbb{N}})
$$
is an initial segment of the Borel equivalence relations on nonempty Polish
spaces under $\leq_B$, and every such relation not in this list lies above
$\mathrm{id}(2^{\mathbb{N}})$.
:::

:::{prf:proof}
A Borel equivalence relation is coanalytic, so by {prf:ref}`thm-silver`
either $\mathrm{id}(2^{\mathbb{N}})\leq_BE$, by
{prf:ref}`prop-perfectly-many-classes`, or $E$ has countably many
classes $C_0,C_1,\dots$. Each class is Borel, being a section of $E$, so
$x\mapsto n$ for $x\in C_n$ is a Borel reduction of $E$ to
$\mathrm{id}(\mathbb{N})$. The strict inequalities compare cardinalities of the
quotients.
:::

:::{prf:theorem} Harrington–Kechris–Louveau theorem
:label: thm-hkl

Let $E$ be a Borel equivalence relation on a Polish space $X$. Then exactly
one of the following holds:

1. $E$ is smooth;
1. $E_0\sqsubseteq_cE$, that is, there is a continuous embedding of $E_0$
   into $E$.

Moreover, the second alternative holds if and only if $E$ has a nonatomic,
ergodic Borel probability measure. The proof uses effective descriptive set
theory.
:::

:::{prf:corollary}
:label: cor-e0-successor

The relations
$$
\mathrm{id}(1)<_B\mathrm{id}(2)<_B\cdots<_B\mathrm{id}(\mathbb{N})<_B\mathrm{id}(2^{\mathbb{N}})<_BE_0
$$
form an initial segment of the Borel equivalence relations on nonempty Polish
spaces under $\leq_B$, and $E_0\leq_BE$ for every such relation $E$ not in this
list.
:::

:::{prf:proof}
$E_0$ is not smooth by {prf:ref}`prop-e0-not-smooth`, and it is above
$\mathrm{id}(2^{\mathbb{N}})$ by {prf:ref}`cor-silver-dichotomy`, since it
has uncountably many classes. If $E$ is Borel and not smooth, then
$E_0\leq_BE$ by {prf:ref}`thm-hkl`; if $E$ is smooth, then
$E\leq_B\mathrm{id}(2^{\mathbb{N}})$, and {prf:ref}`cor-silver-dichotomy`
places it in the list.
:::

:::{prf:corollary} The dichotomy for $F_\sigma$ orbit equivalence relations
:label: cor-effros-dichotomy

Let $X$ be a Polish $G$-space whose orbit equivalence relation $E^X_G$ is
$F_\sigma$. Then either $E^X_G$ is smooth or $E_0\sqsubseteq_cE^X_G$. This is the original Glimm–Effros
dichotomy.
:::

:::{prf:corollary}
:label: cor-gdelta-smooth

Every $G_\delta$ equivalence relation on a Polish space is smooth.
:::

:::{prf:definition} Hypersmooth relations and $E_1$
:label: def-e1

An equivalence relation $E$ on a standard Borel space is *hypersmooth*
if $E=\bigcup_nF_n$ for smooth equivalence relations $F_0\subseteq F_1\subseteq\cdots$. The equivalence relation $E_1$ on
$(2^{\mathbb{N}})^{\mathbb{N}}$ is eventual agreement of sequences of points of
$2^{\mathbb{N}}$: $(x_n)\mathrel{E_1}(y_n)$ if and only if there is $m$ with
$x_n=y_n$ for all $n\geq m$. A Borel
equivalence relation is hypersmooth if and only if it is Borel reducible to
$E_1$.
:::

:::{prf:theorem} Dichotomy for hypersmooth relations
:label: thm-kechris-louveau

If $E$ is a hypersmooth Borel equivalence relation, then exactly one of the
following holds: $E\leq_BE_0$, or $E_1\sqsubseteq_BE$. Up to $\sim_B$, the only non-smooth
hypersmooth Borel equivalence relations are therefore $E_0$ and $E_1$.
:::

:::{prf:theorem} Relations comparable with all others
:label: thm-nodes

Call a Borel equivalence relation $E$ on a nonempty Polish space a
*node* if $E\leq_BF$ or $F\leq_BE$ for every such relation $F$. The only nodes are
$\mathrm{id}(n)$ for $1\leq n\leq\aleph_0$, $\mathrm{id}(2^{\mathbb{N}})$, and
$E_0$.
:::

:::{prf:remark}
:label: rem-no-more-dichotomies

It follows that, apart from the trivial pairs
$(\mathrm{id}(n),\mathrm{id}(n+1))$, the only pairs $E<_BE^*$ of Borel
equivalence relations on nonempty Polish spaces such that every such $F$ satisfies $F\leq_BE$ or
$E^*\leq_BF$ are those given by Silver's theorem and by the
Harrington–Kechris–Louveau theorem, $(\mathrm{id}(\mathbb{N}),\mathrm{id}(2^{\mathbb{N}}))$
and $(\mathrm{id}(2^{\mathbb{N}}),E_0)$.
:::

% history

The two dichotomies come from different fields. The one on $E_0$ began with Glimm, who treated
in 1961 the actions of second countable locally compact groups, after work on the type I problem
for C*-algebras {cite:p}`Glimm1961Transformation`. Effros extended the results to continuous
actions of Polish groups, in 1965 under a condition on the action by which every orbit is
$F_\sigma$ (Theorem 2.6 and Lemma 2.7, p. 42 of {cite}`Effros1965`), and in a later paper
{cite:p}`Effros1981`. Harrington, Kechris, and Louveau describe these results, with the
condition that the orbit equivalence relation is $F_\sigma$ (p. 906 of {cite}`HKL1990`). The
statements of Glimm and Effros are in terms of ergodic measures, of selectors, and of the
topology of the orbits. The embedding of $E_0$, as in {prf:ref}`cor-effros-dichotomy`, is
present in their proofs and was made explicit afterwards (p. 906 of {cite}`HKL1990`).

The other dichotomy comes from set theory. Friedman asked whether a Borel equivalence relation can
have uncountably many classes but no perfect set of inequivalent points, and Silver proved
{prf:ref}`thm-silver`, in work submitted in 1977 and published in 1980 {cite:p}`Silver1980`. It
extends the perfect set theorem for analytic sets ({prf:ref}`thm-perfect-set-analytic`).
Harrington gave a shorter proof with effective descriptive set theory
({prf:ref}`rem-silver-proof`). The same method, with further ideas, led Harrington, Kechris, and
Louveau to {prf:ref}`thm-hkl` in 1990, for all Borel equivalence relations, with no group in the
statement. Between the results of Effros and theirs there were cases of the dichotomy in ergodic
theory, for the orbits of one automorphism, and an unpublished one for $F_\sigma$ relations by
Dougherty, Jackson, and Kechris; an account is in the introduction of {cite}`HKL1990`. B. D.
Miller described in 2012 another approach to such dichotomies, through chromatic numbers of graphs
{cite:p}`MillerBD2012`.

Hypersmooth relations had been studied in a measure theoretic context in the Russian literature,
under the name tame equivalence relations, as Kechris and Louveau say (pp. 215 and 219 of
{cite}`KechrisLouveau1997`). The survey of Vershik and Fedorov on trajectory theory, in Russian from
1985 and in English from 1987, calls a partition of a compact space tame if it is the intersection
of a decreasing sequence of Borel partitions (p. 1804 of {cite}`VershikFedorov1987`). The relation
with these classes is then the union of an increasing sequence of smooth relations. Dougherty,
Jackson, and Kechris used the word hypersmooth in 1994, and announced the dichotomy for these
relations as a recent result of Kechris and Louveau (p. 213 of {cite}`DJK1994`). Kechris and Louveau proved {prf:ref}`thm-kechris-louveau`
and {prf:ref}`thm-nodes` in 1997, and observed the consequence in
{prf:ref}`rem-no-more-dichotomies` {cite:p}`KechrisLouveau1997`. The proof of {prf:ref}`thm-nodes`
uses an unpublished theorem of Harrington: no Borel equivalence relation is an upper bound for all
those that are induced by Borel actions of Polish groups (Theorem 5.2, p. 241 of
{cite}`KechrisLouveau1997`). Hjorth published a proof of it in 1998 (Theorem 5.5, p. 681 of
{cite}`Hjorth1998Absoluteness`). Tame now usually means smooth, as in the paper of Adams and
Kechris {cite:p}`AdamsKechris2000`, from which the form of {prf:ref}`cor-silver-dichotomy` and
{prf:ref}`cor-e0-successor` is taken. The rest follows Chapters 5, 6, and 8 of Gao's book
{cite:p}`Gao2009`.