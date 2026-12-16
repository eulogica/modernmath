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
*countable*, if all its classes are finite, or countable
(Definition 7.1.1 of {cite}`Gao2009`). A *countable Borel equivalence relation*
is a countable equivalence relation that is a Borel subset of $X\times X$. An
equivalence relation $E$ on a standard Borel space is *essentially
countable* if $E\leq_BF$ for some countable Borel equivalence relation $F$
(Definition 7.2.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Lusin–Novikov
:label: thm-lusin-novikov

Let $X,Y$ be standard Borel spaces and $P\subseteq X\times Y$ a Borel set all
of whose sections $P_x=\{y : (x,y)\in P\}$ are countable. Then the projection
of $P$ to $X$ is Borel and $P$ has a Borel uniformisation. Moreover,
$P=\bigcup_nP_n$, where each $P_n$ is the graph of a Borel function defined on
a Borel subset of $X$ (Theorem 18.10 of {cite}`Kechris1995`; Theorem 7.1.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} {cite:t}`FeldmanMoore1977`
:label: thm-feldman-moore

Let $E$ be a countable Borel equivalence relation on a standard Borel space
$X$. Then there are a countable group $G$ and a Borel action of $G$ on $X$ with
$E=E^X_G$ (Theorem 1 of {cite}`FeldmanMoore1977`; Theorem 7.1.4 of {cite}`Gao2009`).
:::

:::{prf:definition} Hyperfinite equivalence relations
:label: def-hyperfinite

A Borel equivalence relation $E$ is *hyperfinite* if $E=\bigcup_nF_n$
for finite Borel equivalence relations $F_0\subseteq F_1\subseteq\cdots$
(Definition 7.2.1 of {cite}`Gao2009`). The relation $E_0$ is hyperfinite: it is the
union of the relations $x\mathrel{F_n}y\iff\forall m\geq n\ x(m)=y(m)$.
:::

:::{prf:theorem} {cite:t}`DJK1994`
:label: thm-djk

For a countable Borel equivalence relation $E$ on a standard Borel space $X$
the following are equivalent (Theorem 7.2.3 of {cite}`Gao2009`).

1. $E\leq_BE_0$.
1. $E$ is hyperfinite.
1. There is a Borel automorphism $T$ of $X$ such that $x\mathrel{E}y$ if and
   only if $T^n(x)=y$ for some $n\in\mathbb{Z}$.

Moreover, any two non-smooth hyperfinite Borel equivalence relations are
Borel bi-embeddable (Theorem 1 of {cite}`DJK1994`). Hence every non-smooth
hyperfinite Borel equivalence relation is Borel bireducible with $E_0$.
:::

:::{prf:definition} The equivalence relation $E_\infty$
:label: def-e-infinity

Let $F_2$ be the free group on two generators, acting on $2^{F_2}$ by
$(g\cdot x)(h)=x(g^{-1}h)$. The orbit equivalence relation of this action is
denoted by $E_\infty$ (Notation 7.3.7 of {cite}`Gao2009`). A countable Borel
equivalence relation $F$ is *universal* if $E\leq_BF$ for every countable
Borel equivalence relation $E$.
:::

:::{prf:theorem} {cite:t}`DJK1994`
:label: thm-e-infinity-universal

$E_\infty$ is a universal countable Borel equivalence relation
(Theorem 7.3.8 of {cite}`Gao2009`). Gao attributes all the results of his section on
universal countable Borel equivalence relations to Dougherty, Jackson and
Kechris (Section 7.3 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-e-infinity-not-hyperfinite

$E_\infty$ is not hyperfinite. In particular, $E_0<_BE_\infty$
(Theorem 7.4.10 of {cite}`Gao2009`). The proof uses the non-amenability of $F_2$
and the product measure on the free part of $2^{F_2}$.
:::

:::{prf:corollary}
:label: cor-countable-interval

Every countable Borel equivalence relation $E$ that is not smooth satisfies
$E_0\leq_BE\leq_BE_\infty$.
:::

:::{prf:proof}
$E\leq_BE_\infty$ by {prf:ref}`thm-e-infinity-universal`
(Theorem 7.3.8 of {cite}`Gao2009`), and $E_0\leq_BE$ by
{prf:ref}`cor-e0-successor`, since $E$ is Borel and not smooth
(Theorem 6.3.1 of {cite}`Gao2009`).
:::

:::{prf:theorem} {cite:t}`AdamsKechris2000`
:label: thm-adams-kechris

The partial order of Borel subsets of $2^{\mathbb{N}}$ under inclusion embeds
into the countable Borel equivalence relations under $\leq_B$: there is a map
$A\mapsto E_A$ assigning to each Borel set $A\subseteq2^{\mathbb{N}}$ a
countable Borel equivalence relation $E_A$ such that $A_1\subseteq A_2$ if and
only if $E_{A_1}\leq_BE_{A_2}$ (Theorem 1 of {cite}`AdamsKechris2000`). In
particular, there are continuum many pairwise $\leq_B$-incomparable countable
Borel equivalence relations. The proof uses Zimmer's superrigidity theory
{cite}`AdamsKechris2000`.
:::
