(sec-selectors)=
# Selectors, transversals and smoothness

A smooth equivalence relation is one whose classes can be told apart by
countably many Borel sets. A stronger property is to have a Borel selector,
which picks a point in each class in a Borel way. This entry compares the two,
following Kechris and Burgess, and collects the characterisations of
smoothness, and of the relations above $E_0$, that the Glimm–Effros
dichotomy yields.

:::{prf:definition} Transversals and selectors
:label: def-selector

Let $E$ be an equivalence relation on a set $X$. For $A\subseteq X$,
$[A]_E=\{y\in X : \exists x\in A\ x\mathrel{E}y\}$ is the *saturation* of
$A$; $A$ is *invariant* if $[A]_E=A$, and a *complete section* if
$[A]_E=X$ (Definition 3.4.1 of {cite}`Gao2009`). A *transversal* for $E$ is a
set $T\subseteq X$ that meets every $E$-class in exactly one point, and a
*selector* for $E$ is a map $s\colon X\to X$ such that $s(x)\mathrel{E}x$
for all $x$ and $s(x)=s(y)$ whenever $x\mathrel{E}y$
(Definition 3.4.3 of {cite}`Gao2009`). If $s$ is a Borel selector, then
$\{x : s(x)=x\}$ is a Borel transversal; if $E$ is Borel and $T$ is a Borel
transversal, the map sending $x$ to the unique point of $T\cap[x]_E$ is a Borel
selector (Section 3.4 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-closed-classes-selector

Let $E$ be an equivalence relation on a Polish space $X$ whose classes are
closed and such that the saturation of every open set is Borel. Then $E$ has a
Borel selector. In particular, if $G$ is a Polish group and $X$ a Polish
$G$-space in which every orbit is closed, then $E^X_G$ has a Borel selector
(Proposition 3.4.6 of {cite}`Gao2009`). If moreover the saturation of every closed
set is closed, then $X/G$ is Polish (Proposition 3.4.7 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-selector-smooth

Let $E$ be an equivalence relation on a standard Borel space.

1. If $E$ has a Borel selector, then $E$ is smooth
   (Proposition 5.4.8 of {cite}`Gao2009`).
1. If $E$ is a closed equivalence relation on a Polish space, then $E$ is
   smooth (Proposition 5.4.7 of {cite}`Gao2009`).
:::

:::{prf:proof}

*Proof of (1).* If $s$ is a Borel selector, then $x\mathrel{E}y$ if and only if $s(x)=s(y)$, so
$s$ is a Borel reduction of $E$ to the identity relation on $X$, and $E$ is
smooth by {prf:ref}`thm-isomorphism-theorem` and
{prf:ref}`prop-smooth-separating`.
:::

:::{prf:lemma}
:label: lem-invariant-separation

Let $E$ be an analytic equivalence relation on a standard Borel space $X$, and
let $A,B\subseteq X$ be disjoint $E$-invariant analytic sets. Then there is an
$E$-invariant Borel set $C$ with $A\subseteq C$ and $B\cap C=\emptyset$
(Lemma 5.4.6 of {cite}`Gao2009`).
:::

:::{prf:definition} Idealistic equivalence relations
:label: def-idealistic

An equivalence relation $E$ on a standard Borel space $X$ is *idealistic*
if one can assign to each $E$-class $C$ a $\sigma$-ideal $I_C$ of subsets of
$C$ with $C\notin I_C$, in such a way that for every Borel set
$A\subseteq X\times X$ the set
$\{x\in X : \{y\in[x]_E : (x,y)\in A\}\in I_{[x]_E}\}$ is Borel
(Definition 5.4.9 of {cite}`Gao2009`). If $G$ is a Polish group and $X$ a Borel
$G$-space, then $E^X_G$ is idealistic (Proposition 5.4.10 of {cite}`Gao2009`).
:::

:::{prf:theorem} Kechris
:label: thm-kechris-selector

An equivalence relation on a standard Borel space has a Borel selector if and
only if it is smooth and idealistic (Theorem 5.4.11 of {cite}`Gao2009`).
:::

:::{prf:corollary} Burgess
:label: cor-burgess-selector

Let $G$ be a Polish group and $X$ a Borel $G$-space. If $E^X_G$ is smooth, then
it has a Borel selector, and hence a Borel transversal
(Corollary 5.4.12 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-e0-no-transversal

By {prf:ref}`prop-selector-smooth`, $E_0$ has no Borel selector and no
Borel transversal, since it is not smooth
({prf:ref}`prop-e0-not-smooth`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-dense-orbit-e0

Let $X$ be a Polish space and $G$ a group of homeomorphisms of $X$ such that
$E^X_G$ is meagre and some orbit is dense. Then $E_0\sqsubseteq_cE^X_G$
(Theorem 6.2.1 of {cite}`Gao2009`). Consequently, if $G$ is a Polish group and $X$ a
nonempty Polish $G$-space with no $G_\delta$ orbit, then $E_0\sqsubseteq_cE^X_G$
(Corollary 6.2.2 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-gdelta-fsigma-orbits

Let $G$ be a Polish group and $X$ a Polish $G$-space in which every $G_\delta$
orbit is $F_\sigma$. Then either every orbit is $G_\delta$, and $E^X_G$ is
smooth, or $E_0\sqsubseteq_cE^X_G$ (Theorem 6.2.3 of {cite}`Gao2009`). Effros's
dichotomy for $F_\sigma$ orbit equivalence relations
(compare {prf:ref}`cor-effros-dichotomy`) is a special case
(Corollary 6.2.4 of {cite}`Gao2009`).
:::

:::{prf:definition} Universally measurable sets
:label: def-universally-measurable

A subset of a standard Borel space $X$ is *universally measurable* if it is
$\mu$-measurable for every $\sigma$-finite Borel measure $\mu$ on $X$, and a map
$f\colon X\to Y$ into a standard Borel space is universally measurable if it is
$\mu$-measurable for every such $\mu$. By a theorem of Lusin, analytic sets are
universally measurable, hence so is every set in the $\sigma$-algebra
$\sigma(\boldsymbol{\Sigma}^1_1)$ generated by the analytic sets
(Definition 6.4.1 of {cite}`Gao2009`; Theorem 2.53 of {cite}`Hjorth2000`). A map is
$\sigma(\boldsymbol{\Sigma}^1_1)$-measurable if the preimage of every Borel set
belongs to $\sigma(\boldsymbol{\Sigma}^1_1)$ (Section 6.4 of {cite}`Gao2009`).
:::

:::{prf:theorem} Jankov–von Neumann
:label: thm-jankov-von-neumann

Let $X,Y$ be standard Borel spaces and $P\subseteq X\times Y$ an analytic set.
There is a $\sigma(\boldsymbol{\Sigma}^1_1)$-measurable map $f$, defined on the
projection of $P$ to $X$, with $(x,f(x))\in P$ for all $x$ in its domain
(Theorem 6.4.3 of {cite}`Gao2009`). Hjorth states it for Polish $X$ and $Y$, with a
uniformising map whose preimages of open sets have the Baire property and are
universally measurable (Theorem 2.54 of {cite}`Hjorth2000`).
:::

:::{prf:theorem}
:label: thm-smooth-characterisations

Let $E$ be a Borel equivalence relation on a standard Borel space $X$. The
following are equivalent (Theorem 6.4.4 of {cite}`Gao2009`).

1. $E$ is smooth.
1. $E$ is closed in $X\times X$ for some Polish topology on $X$ that
   generates its Borel structure.
1. $E$ is $G_\delta$ in $X\times X$ for some such topology.
1. Every $E$-class is $G_\delta$ for some such topology.
1. $E$ has a countable separating family of analytic sets.
1. $E$ has a countable separating family of universally measurable sets.
1. There is a universally measurable reduction of $E$ to
   $\mathrm{id}(2^{\mathbb{N}})$.
1. $E$ has a $\sigma(\boldsymbol{\Sigma}^1_1)$-measurable selector.
1. $E$ has a universally measurable selector.
:::

:::{prf:theorem}
:label: thm-e0-characterisations

Let $E$ be a Borel equivalence relation on a Polish space $X$. The following
are equivalent (Theorem 6.4.5 of {cite}`Gao2009`).

1. $E_0\sqsubseteq_cE$.
1. $E_0\leq_BE$.
1. There is a universally measurable reduction of $E_0$ to $E$.
1. There is an $E$-nonatomic, $E$-ergodic Borel probability measure on $X$.
:::
