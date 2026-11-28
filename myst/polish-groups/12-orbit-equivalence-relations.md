(sec-orbit-classes)=
# Orbit equivalence relations and classes of groups

The classes of Polish groups of the previous entries are reflected in the
orbit equivalence relations of their actions. Actions of locally compact groups
are essentially countable, those of CLI groups satisfy the Glimm–Effros
dichotomy and the topological Vaught conjecture, and Solecki determined which
products of countable abelian groups have only Borel orbit equivalence
relations.

:::{prf:definition} Borel reducibility
:label: def-borel-reducibility

Let $E$ and $F$ be equivalence relations on standard Borel spaces $X$ and $Y$. A
*reduction* of $E$ to $F$ is a map $f\colon X\to Y$ with
$x_1\mathrel{E}x_2\iff f(x_1)\mathrel{F}f(x_2)$; $E$ is *Borel reducible* to
$F$, written $E\leq_BF$, if there is a Borel reduction, and $E$ *Borel embeds* into $F$, written $E\sqsubseteq_BF$, if there is an injective one
(Definitions 5.1.1 to 5.1.3 of {cite}`Gao2009`). $E$ is *smooth* if it is Borel
reducible to the equality relation on $2^{\mathbb{N}}$
(Definition 5.4.1 of {cite}`Gao2009`). The relation $E_0$ on $2^{\mathbb{N}}$ is
eventual agreement: $x\mathrel{E_0}y$ if and only if $x(n)=y(n)$ for all large
enough $n$ (Definition 6.1.1 of {cite}`Gao2009`). $E$ is *countable* if its
classes are countable (Definition 7.1.1 of {cite}`Gao2009`), and *essentially countable* if it is Borel reducible to a countable Borel equivalence relation
(Section 7.5 of {cite}`Gao2009`).
:::

:::{prf:theorem} Kechris
:label: thm-kechris

Let $G$ be a locally compact Polish group and $X$ a Borel $G$-space. Then there
is a Borel set that meets every orbit in a non-empty countable set, and $E^X_G$ is
essentially countable (Theorem 7.5.2 and Corollary 7.5.3 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-thompson

Malicki records a partial converse due to Thompson: every Polish group that is
not CLI has an action whose orbit equivalence relation is not essentially
countable (Section 1 of {cite}`Malicki2011`). Hjorth records that Kechris
conjectured a converse to {prf:ref}`thm-kechris`
(Section 7.1 of {cite}`Hjorth2000`).
:::

:::{prf:proposition}
:label: prop-lc-orbits

If a locally compact Polish group acts continuously on a Polish space, every
orbit is $F_\sigma$ and the orbit equivalence relation is Borel, indeed
$F_\sigma$ (Section 9.4 of {cite}`Gao2009`). If a compact Polish group acts
continuously on a Polish space, the orbit equivalence relation is smooth
(Exercise 7.17 of {cite}`Hjorth2000`); Hjorth records that Solecki proved the
converse, that a Polish group all of whose Polish $G$-spaces have smooth orbit
equivalence relations is compact (Section 7.1 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Becker
:label: thm-becker

Let $G$ be a CLI Polish group and $X$ a Borel $G$-space. There is a Polish
topology on $X$ that makes the action continuous and in which every
$G_\delta$ orbit is closed (Theorem 6.5.1 of {cite}`Gao2009`). Consequently either
$E^X_G$ is smooth or $E_0\sqsubseteq_BE^X_G$: the Glimm–Effros dichotomy holds
for CLI groups (Theorem 6.5.2 of {cite}`Gao2009`; Theorem 7.52 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-glimm-effros-history

Gao notes that Becker's theorem implies earlier results of Sami for abelian
Polish groups, of Hjorth and Solecki for nilpotent Polish groups, and of
Solecki for TSI Polish groups (Section 6.5 of {cite}`Gao2009`). Hjorth gives proofs
for the TSI and nilpotent cases, and for countable products of locally compact
Polish groups, through the class of GE groups below
(Theorems 7.23, 7.25 and 7.40 of {cite}`Hjorth2000`).
:::

:::{prf:definition} GE group
:label: def-ge-group

A Polish group $H$ is a *GE group* if, whenever $Y$ is a Polish $H$-space and
$y\in Y$ has a $G_\delta$ orbit, every $z\in Y$ whose orbit has the same closure
as that of $y$ lies in the orbit of $y$ (Definition 6.36 of {cite}`Hjorth2000`).
:::

:::{prf:theorem}
:label: thm-ge-groups

Locally compact Polish groups, TSI Polish groups (Solecki), nilpotent Polish
groups and countable products of locally compact Polish groups are GE groups
(Section 6.2, Theorems 7.23, 7.25 and 7.40 of {cite}`Hjorth2000`). If $G$ is a GE group
and $X$ a Polish $G$-space, then exactly one of the following holds: $E^X_G$ is
smooth, or $E_0$ embeds continuously into $E^X_G$
(Theorem 7.9 of {cite}`Hjorth2000`).
:::

:::{prf:definition} Tame and wild groups
:label: def-tame

A Polish group $G$ is *tame* if the orbit equivalence relation of every
Borel $G$-space is Borel, and *wild* otherwise
(Definition 9.4.1 of {cite}`Gao2009`).
:::

:::{prf:theorem} Solecki
:label: thm-solecki

Let $(H_n)$ be a sequence of countable abelian groups. Then
$\prod_nH_n$ is tame if and only if $H_n$ is torsion for all but finitely many
$n$ and, for every prime $p$ and all but finitely many $n$, the $p$-component of
$H_n$ is of the form $F\times\mathbb{Z}(p^\infty)^k$ with $F$ a finite $p$-group
and $k\in\mathbb{N}$ (Theorem 1 of {cite}`Solecki1995`). In particular, for a
countable abelian group $H$ the group $H^{\mathbb{N}}$ is tame if and only if
$H\cong\bigoplus_p\bigl(F_p\times\mathbb{Z}(p^\infty)^{n_p}\bigr)$, with $F_p$ a
finite abelian $p$-group and $n_p\in\mathbb{N}$ (Corollary of Theorem 1 of {cite}`Solecki1995`). Thus $\mathbb{Z}^{\mathbb{N}}$ is wild
(Corollary 9.4.8 of {cite}`Gao2009`), which answers a question of Sami, while
$\mathbb{Z}(2^\infty)^{\mathbb{N}}$ is a tame abelian Polish group that is not
locally compact (Section 1 of {cite}`Solecki1995`).
:::

:::{prf:definition} Topological Vaught conjecture
:label: def-tvc

A Polish group $G$ satisfies the *topological Vaught conjecture* if every
Polish $G$-space has either countably many orbits or perfectly many orbits;
equivalently, the same holds for every Borel $G$-space
(Proposition 9.5.1 of {cite}`Gao2009`). Gao calls the statement that every Polish
group satisfies it the topological Vaught conjecture, and notes that it was
first formulated by Miller (Section 9.5 of {cite}`Gao2009`).
:::

:::{prf:theorem} Becker
:label: thm-tvc-cli

Every CLI Polish group satisfies the topological Vaught conjecture
(Theorem 9.5.2 of {cite}`Gao2009`). Gao records the earlier cases: tame, in
particular locally compact, Polish groups, by Silver's dichotomy; abelian
Polish groups, by Sami; nilpotent Polish groups, by Hjorth and Solecki; and TSI
Polish groups, by Solecki (Section 9.5 of {cite}`Gao2009`).
:::
