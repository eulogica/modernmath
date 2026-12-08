(sec-dichotomies)=
# The Silver and Glimm–Effros dichotomies

The bottom of the Borel reducibility order is linear. Silver's theorem places
the identity relation on the reals directly above the countable ones, the
Harrington–Kechris–Louveau theorem places $E_0$ directly above the smooth
relations, and Kechris and Louveau proved that the linearity stops there.

:::{prf:theorem} {cite:t}`Silver1980`
:label: thm-silver

Let $E$ be a coanalytic equivalence relation on a standard Borel space. Then
either $E$ has countably many classes or $E$ has perfectly many classes
(Theorem 5.3.5 of {cite}`Gao2009`).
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
$\mathrm{id}(2^{\mathbb{N}})$ {cite}`AdamsKechris2000`,
(Theorem 5.4.2 of {cite}`Gao2009`).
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

:::{prf:theorem} {cite:t}`HKL1990`
:label: thm-hkl

Let $E$ be a Borel equivalence relation on a Polish space $X$. Then exactly
one of the following holds:

1. $E$ is smooth;
1. $E_0\sqsubseteq_cE$, that is, there is a continuous embedding of $E_0$
   into $E$.

Moreover, the second alternative holds if and only if $E$ has a nonatomic,
ergodic Borel probability measure (Theorem 1.1 of {cite}`HKL1990`; Theorem 6.3.1 of {cite}`Gao2009`). The proof uses effective descriptive set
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
list
{cite}`AdamsKechris2000`.
:::

:::{prf:proof}
$E_0$ is not smooth by {prf:ref}`prop-e0-not-smooth`, and it is above
$\mathrm{id}(2^{\mathbb{N}})$ by {prf:ref}`cor-silver-dichotomy`, since it
has uncountably many classes. If $E$ is Borel and not smooth, then
$E_0\leq_BE$ by {prf:ref}`thm-hkl`; if $E$ is smooth, then
$E\leq_B\mathrm{id}(2^{\mathbb{N}})$, and {prf:ref}`cor-silver-dichotomy`
places it in the list.
:::

:::{prf:corollary} Effros
:label: cor-effros-dichotomy

Let $X$ be a Polish $G$-space whose orbit equivalence relation $E^X_G$ is
$F_\sigma$. Then either $E^X_G$ is smooth or $E_0\sqsubseteq_cE^X_G$
(Corollary 6.2.4 of {cite}`Gao2009`). This is the original Glimm–Effros
dichotomy, proved by Effros, strengthening earlier work of Glimm on actions of
locally compact groups (Section 6.2 of {cite}`Gao2009`).
:::

:::{prf:corollary}
:label: cor-gdelta-smooth

Every $G_\delta$ equivalence relation on a Polish space is smooth
(Corollary 1.2 of {cite}`HKL1990`).
:::

:::{prf:definition} Hypersmooth relations and $E_1$
:label: def-e1

An equivalence relation $E$ on a standard Borel space is *hypersmooth*
if $E=\bigcup_nF_n$ for smooth equivalence relations $F_0\subseteq F_1\subseteq\cdots$
(Definition 8.1.1 of {cite}`Gao2009`). The equivalence relation $E_1$ on
$(2^{\mathbb{N}})^{\mathbb{N}}$ is eventual agreement of sequences of points of
$2^{\mathbb{N}}$: $(x_n)\mathrel{E_1}(y_n)$ if and only if there is $m$ with
$x_n=y_n$ for all $n\geq m$ (Definition 8.1.2 of {cite}`Gao2009`). A Borel
equivalence relation is hypersmooth if and only if it is Borel reducible to
$E_1$ (Proposition 8.1.4 of {cite}`Gao2009`).
:::

:::{prf:theorem} {cite:t}`KechrisLouveau1997`
:label: thm-kechris-louveau

If $E$ is a hypersmooth Borel equivalence relation, then exactly one of the
following holds: $E\leq_BE_0$, or $E_1\sqsubseteq_BE$
(Theorem 1 of {cite}`KechrisLouveau1997`). Up to $\sim_B$, the only non-smooth
hypersmooth Borel equivalence relations are therefore $E_0$ and $E_1$.
:::

:::{prf:theorem} {cite:t}`KechrisLouveau1997`
:label: thm-nodes

Call a Borel equivalence relation $E$ on a nonempty Polish space a
*node* if $E\leq_BF$ or $F\leq_BE$ for every such relation $F$. The only nodes are
$\mathrm{id}(n)$ for $1\leq n\leq\aleph_0$, $\mathrm{id}(2^{\mathbb{N}})$ and
$E_0$ (Theorem 2 of {cite}`KechrisLouveau1997`).
:::

:::{prf:remark}
:label: rem-no-more-dichotomies

Kechris and Louveau deduce that, apart from the trivial pairs
$(\mathrm{id}(n),\mathrm{id}(n+1))$, the only pairs $E<_BE^*$ of Borel
equivalence relations on nonempty Polish spaces such that every such $F$ satisfies $F\leq_BE$ or
$E^*\leq_BF$ are those given by Silver's theorem and by the
Harrington–Kechris–Louveau theorem, $(\mathrm{id}(\mathbb{N}),\mathrm{id}(2^{\mathbb{N}}))$
and $(\mathrm{id}(2^{\mathbb{N}}),E_0)$ {cite}`KechrisLouveau1997`.
:::
