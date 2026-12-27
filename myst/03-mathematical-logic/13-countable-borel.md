(sec-countable-borel)=
# Countable Borel equivalence relations

A Borel equivalence relation all of whose classes are countable is the orbit
equivalence relation of a Borel action of a countable group. Among these
relations, the hyperfinite ones are exactly those reducible to $E_0$, there is
a universal one, $E_\infty$, and between $E_0$ and $E_\infty$ the order
$\leq_B$ is as complicated as inclusion of Borel sets.

:::{prf:definition} Countable Borel equivalence relations
:label: def-countable-er

An equivalence relation on a standard Borel space is *finite*, or
*countable*, if all its classes are finite, or countable. A *countable Borel equivalence relation*
is a countable equivalence relation that is a Borel subset of $X\times X$. An
equivalence relation $E$ on a standard Borel space is *essentially
countable* if $E\leq_BF$ for some countable Borel equivalence relation $F$.
:::

:::{prf:theorem} Lusin–Novikov theorem
:label: thm-lusin-novikov

Let $X,Y$ be standard Borel spaces and $P\subseteq X\times Y$ a Borel set all
of whose sections $P_x=\{y : (x,y)\in P\}$ are countable. Then the projection
of $P$ to $X$ is Borel and $P$ has a Borel uniformisation. Moreover,
$P=\bigcup_nP_n$, where each $P_n$ is the graph of a Borel function defined on
a Borel subset of $X$.
:::

:::{prf:theorem} Feldman–Moore theorem
:label: thm-feldman-moore

Let $E$ be a countable Borel equivalence relation on a standard Borel space
$X$. Then there are a countable group $G$ and a Borel action of $G$ on $X$ with
$E=E^X_G$.
:::

:::{prf:definition} Hyperfinite equivalence relations
:label: def-hyperfinite

A Borel equivalence relation $E$ is *hyperfinite* if $E=\bigcup_nF_n$
for finite Borel equivalence relations $F_0\subseteq F_1\subseteq\cdots$. The relation $E_0$ is hyperfinite: it is the
union of the relations $x\mathrel{F_n}y\iff\forall m\geq n\ x(m)=y(m)$.
:::

:::{prf:theorem} Characterisation of the hyperfinite relations
:label: thm-djk

For a countable Borel equivalence relation $E$ on a standard Borel space $X$
the following are equivalent.

1. $E\leq_BE_0$.
1. $E$ is hyperfinite.
1. There is a Borel automorphism $T$ of $X$ such that $x\mathrel{E}y$ if and
   only if $T^n(x)=y$ for some $n\in\mathbb{Z}$.

Moreover, any two non-smooth hyperfinite Borel equivalence relations are
Borel bi-embeddable. Hence every non-smooth
hyperfinite Borel equivalence relation is Borel bireducible with $E_0$.
:::

:::{prf:definition} The equivalence relation $E_\infty$
:label: def-e-infinity

Let $F_2$ be the free group on two generators, acting on $2^{F_2}$ by
$(g\cdot x)(h)=x(g^{-1}h)$. The orbit equivalence relation of this action is
denoted by $E_\infty$. A countable Borel
equivalence relation $F$ is *universal* if $E\leq_BF$ for every countable
Borel equivalence relation $E$.
:::

:::{prf:theorem} Universality of $E_\infty$
:label: thm-e-infinity-universal

$E_\infty$ is a universal countable Borel equivalence relation.
:::

:::{prf:theorem}
:label: thm-e-infinity-not-hyperfinite

$E_\infty$ is not hyperfinite. In particular, $E_0<_BE_\infty$. The proof uses the non-amenability of $F_2$
and the product measure on the free part of $2^{F_2}$.
:::

:::{prf:corollary}
:label: cor-countable-interval

Every countable Borel equivalence relation $E$ that is not smooth satisfies
$E_0\leq_BE\leq_BE_\infty$.
:::

:::{prf:proof}
$E\leq_BE_\infty$ by {prf:ref}`thm-e-infinity-universal`, and $E_0\leq_BE$ by
{prf:ref}`cor-e0-successor`, since $E$ is Borel and not smooth.
:::

:::{prf:theorem} Complexity of the order on countable relations
:label: thm-adams-kechris

The partial order of Borel subsets of $2^{\mathbb{N}}$ under inclusion embeds
into the countable Borel equivalence relations under $\leq_B$: there is a map
$A\mapsto E_A$ assigning to each Borel set $A\subseteq2^{\mathbb{N}}$ a
countable Borel equivalence relation $E_A$ such that $A_1\subseteq A_2$ if and
only if $E_{A_1}\leq_BE_{A_2}$. In
particular, there are continuum many pairwise $\leq_B$-incomparable countable
Borel equivalence relations. The proof uses Zimmer's superrigidity theorem.
:::

% history

Sets with countable sections were studied by Lusin in connection with implicit functions that
take countably many values. Lusin's book of 1930 shows that such a function splits into
countably many single-valued functions in the classification of Baire (Chapter IV of
{cite}`Lusin1930Lecons`). Novikov, whose name is printed as Novikoff, proved in 1931 that a
Borel set in the plane with countable sections has a Borel projection and a Borel uniformisation
{cite:p}`Novikoff1931`. {prf:ref}`thm-lusin-novikov` is stated in this form by Kechris (Theorem
18.10 of {cite}`Kechris1995`).

Countable relations come from ergodic theory. Dye classified the orbits of measure preserving
automorphisms in 1959 and 1963, and introduced hyperfiniteness for the actions of countable
groups ({cite}`Dye1959`; {cite}`Dye1963`). Feldman and Moore gave up the group and took as the
object of study a Borel equivalence relation with countable classes.
{prf:ref}`thm-feldman-moore`, from 1977, shows that nothing is lost: a group can always be found
(Theorem 1 of {cite}`FeldmanMoore1977`).

The Borel theory, with no measure given in advance, began with Weiss, whose paper of 1984
contains much of the equivalence of hyperfiniteness with the action of one automorphism
{cite:p}`Weiss1984`. Slaman and Steel proved the remaining implication in a study of functions
on Turing degrees {cite:p}`SlamanSteel1988`. Dougherty, Jackson, and Kechris attribute the steps
in this way (Section 5 of {cite}`DJK1994`). In the same paper of 1994 they proved that the
hyperfinite relations that are not smooth are bi-embeddable (Theorem 1 of {cite}`DJK1994`), and
that every countable Borel equivalence relation embeds into $E_\infty$, which they write
$E(F_2,2)$ (Proposition 1.8 of {cite}`DJK1994`). Gao attributes to them all the results of the
section on universal relations (Section 7.3 of {cite}`Gao2009`).

For some years only two relations strictly between $E_0$ and $E_\infty$ and not bireducible with
each other were known. They came from results of Adams in ergodic theory. Whether two countable
relations can be incomparable was a problem of long standing until {prf:ref}`thm-adams-kechris`
was proved by Adams and Kechris in 2000; the account is in the introduction of their paper
{cite:p}`AdamsKechris2000`.
