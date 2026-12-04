(sec-actions)=
# Polish group actions

A Polish group acts continuously on a Polish space, or in a Borel way on a
standard Borel space. The two settings are equivalent up to Borel isomorphism,
by a theorem of Becker and Kechris, and every Polish group has a universal Borel
action. Stabilisers are closed and orbits are Borel; Effros's theorem says when
an orbit is homeomorphic to the corresponding coset space.

:::{prf:definition} Polish and Borel $G$-spaces
:label: def-g-space

An *action* of a group $G$ on a set $X$ is a map $G\times X\to X$,
$(g,x)\mapsto g\cdot x$, with $1_G\cdot x=x$ and $g\cdot(h\cdot x)=(gh)\cdot x$.
If $G$ is a Polish group, a *Polish $G$-space* is a Polish space $X$ with a
continuous action of $G$, and a *Borel $G$-space* is a standard Borel space
$X$ with an action of $G$ that is a Borel map
(Definitions 3.1.1, 3.1.2 and 3.3.1 of {cite}`Gao2009`; Sections 2.1 and 2.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:theorem}
:label: thm-separate-continuity

Let $G$ be a Polish group and $X$ a metrizable space. An action of $G$ on $X$ is
continuous if and only if it is separately continuous, that is, if
$x\mapsto g\cdot x$ is continuous for every $g\in G$ and $g\mapsto g\cdot x$ is
continuous for every $x\in X$ (Theorem 3.1.4 of {cite}`Gao2009`; Theorem 9.14 of {cite}`Kechris1995`; Proposition 2.2.1 of {cite}`BeckerKechris1996`).
:::

:::{prf:definition} Orbits and stabilisers
:label: def-orbits

Let $G$ act on $X$. The *orbit* of $x\in X$ is $G\cdot x=\{g\cdot x:g\in G\}$
and its *stabiliser* is $G_x=\{g\in G:g\cdot x=x\}$; the map
$gG_x\mapsto g\cdot x$ is a bijection from $G/G_x$ onto $G\cdot x$, and
$G_{g\cdot x}=gG_xg^{-1}$. The action is *free* if every stabiliser is
trivial. The *orbit equivalence relation* $E^X_G$ is given by
$x\mathrel{E^X_G}y$ if and only if $g\cdot x=y$ for some $g\in G$. A
*$G$-map* is a map $f$ between $G$-spaces with $f(g\cdot x)=g\cdot f(x)$,
and a *$G$-embedding* is an injective $G$-map
(Definitions 3.1.6 to 3.1.9 and 3.4.2 of {cite}`Gao2009`; Section 2.1 of {cite}`BeckerKechris1996`).
:::

:::{prf:example}
:label: ex-actions

Every Polish group acts continuously on itself by left multiplication and by
conjugation (Example 3.1.5 of {cite}`Gao2009`), and, for every closed subgroup $H$,
on the Polish space $G/H$ by left translation (Section 7.1 of {cite}`Hjorth2000`).
A closed subgroup of $\mathrm{Iso}(X,d)$, or of $H(X)$ for compact $X$, acts
continuously on $X$ (Example 3.1.5 of {cite}`Gao2009`). A countable discrete group $G$ acts continuously
on $X^G$ by the shift, for every topological space $X$
(Exercises 3.1.1 and 3.1.2 of {cite}`Gao2009`). If a Polish group $G$ acts
continuously on a compact Polish space $X$, then $g\mapsto(x\mapsto g\cdot x)$
is an isomorphism of $G$ with a subgroup of $H(X)$
(Exercise 3.1.3 of {cite}`Gao2009`). The logic action of $S_\infty$ on spaces of
countable structures is introduced in {prf:ref}`def-logic-action`.
:::

:::{prf:definition} The logic action
:label: def-logic-action

Let $L=\{R_i\}_{i\in I}$ be a countable relational language, $R_i$ an
$n_i$-ary relation symbol. The space $\mathrm{Mod}(L)$ of $L$-structures with
universe $\mathbb{N}$ is identified with $\prod_{i\in I}2^{\mathbb{N}^{n_i}}$,
a compact Polish space. The *logic action* of $S_\infty$ on
$\mathrm{Mod}(L)$ is given by $g\cdot M=N$ if and only if
$R_i^N(k_1,\dots,k_{n_i})\iff R_i^M(g^{-1}(k_1),\dots,g^{-1}(k_{n_i}))$ for
all $i$ and $k_1,\dots,k_{n_i}$. It is continuous, and $g\cdot M=N$ if and only
if $g$ is an isomorphism of $M$ onto $N$, so its orbit equivalence relation is
the isomorphism relation $\cong_L$ (Section 3.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Miller
:label: thm-miller

Let $G$ be a Polish group and $X$ a Borel $G$-space. For every $x\in X$ the
stabiliser $G_x$ is closed and the orbit $G\cdot x$ is Borel
(Theorem 3.3.2 of {cite}`Gao2009`; Theorems 9.17 and 15.14 of {cite}`Kechris1995`). For Polish
$G$-spaces, that orbits are Borel is due to Ryll-Nardzewski
(Proposition 3.1.10 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-orbit-er-analytic

Let $G$ be a Polish group and $X$ a Borel $G$-space. Then $E^X_G$ is an analytic
subset of $X\times X$, and it is Borel if the action is free
(Section 3.4 and Proposition 3.4.8 of {cite}`Gao2009`). An analytic equivalence
relation with a class that is not Borel is therefore not the orbit
equivalence relation of a Borel action of a Polish group
(Section 3.4 of {cite}`Gao2009`).
:::

:::{prf:proof}
$E^X_G$ is the projection to $X\times X$ of the Borel set
$A=\{(g,x,y):g\cdot x=y\}$, so it is analytic
({prf:ref}`prop-analytic-projections`). If the action is free, the
projection is injective on $A$, so its image is Borel by the Lusin–Souslin
theorem ({prf:ref}`thm-lusin-souslin`) (Proposition 3.4.8 of {cite}`Gao2009`).
:::

:::{prf:theorem} Effros
:label: thm-effros

Let $G$ be a Polish group and $X$ a Polish $G$-space. For $x\in X$ the following
are equivalent (Theorem 3.2.4 of {cite}`Gao2009`; Theorem 2.2.2 of {cite}`BeckerKechris1996`).

1. The map $gG_x\mapsto g\cdot x$ is a homeomorphism of $G/G_x$ onto $G\cdot x$.
1. $G\cdot x$ is not meagre in its relative topology.
1. $G\cdot x$ is $G_\delta$ in $X$.

Moreover, $E^X_G$ is $G_\delta$ if and only if every orbit is $G_\delta$, if and
only if the orbit space $X/G$ is $T_0$ (Theorem 3.4.4 of {cite}`Gao2009`; Theorem 2.2.4 of {cite}`BeckerKechris1996`); and $X/G$ is Hausdorff if and only if
$E^X_G$ is closed (Proposition 3.4.5 of {cite}`Gao2009`; Proposition 2.2.5 of {cite}`BeckerKechris1996`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-topological-realisation

Every Borel $G$-space is Borel isomorphic to a Polish $G$-space: if $X$ is a
Borel $G$-space, there is a Polish topology on $X$ that generates its Borel sets
and makes the action continuous (Theorem 5.2.1 of {cite}`BeckerKechris1996`; Theorem 4.4.6 of {cite}`Gao2009`). Becker and Kechris note that this answers
questions of Ramsay and Miller.
:::

:::{prf:theorem} Becker–Kechris
:label: thm-universal-g-space

For every Polish group $G$ there is a universal Borel $G$-space: a Borel
$G$-space into which every Borel $G$-space has a Borel $G$-embedding
(Theorem 2.6.1 of {cite}`BeckerKechris1996`). One can take the space
$F(G)^{\mathbb{N}}$ of sequences of closed subsets of $G$, with the Effros Borel
structure and the action by translation (Theorem 3.3.4 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-logic-action-universal

Let $L$ be a countable relational language in which the arities of the symbols
are unbounded. Then $\mathrm{Mod}(L)$, with the logic action, is a universal Borel
$S_\infty$-space: every Borel $S_\infty$-space has a Borel $S_\infty$-embedding
into $\mathrm{Mod}(L)$ (Theorem 3.6.1 of {cite}`Gao2009`). Hjorth attributes to
Becker and Kechris the result that every Polish $S_\infty$-space has a Borel
$S_\infty$-embedding into $\mathrm{Mod}(L)$ for some countable language $L$
(proof of Theorem 2.39 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Mackey–Hjorth
:label: thm-mackey-hjorth

Let $H$ be a Polish group, $G$ a closed subgroup of $H$ and $X$ a Polish
$G$-space. There is a Polish $H$-space $Y$ that contains $X$ as a closed subset,
on which the action of $H$ extends that of $G$, and in which every $H$-orbit
contains exactly one $G$-orbit of $X$ (Theorem 3.5.2 of {cite}`Gao2009`). For Borel
$G$-spaces the same holds with $Y$ a Borel $H$-space and $X$ a Borel subset of
$Y$; this is due to Mackey (Theorem 3.5.3 of {cite}`Gao2009`).
:::
