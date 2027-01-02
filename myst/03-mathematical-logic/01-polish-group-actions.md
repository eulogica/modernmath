(sec-actions)=
# Polish group actions

A Polish group acts continuously on a Polish space, or in a Borel way on a
standard Borel space. The two settings are equivalent up to Borel isomorphism
({prf:ref}`thm-topological-realisation`), and every Polish group has a universal Borel
action. Stabilisers are closed and orbits are Borel; Effros's theorem says when
an orbit is homeomorphic to the corresponding coset space.

:::{prf:definition} Polish and Borel $G$-spaces
:label: def-g-space

An *action* of a group $G$ on a set $X$ is a map $G\times X\to X$,
$(g,x)\mapsto g\cdot x$, with $1_G\cdot x=x$ and $g\cdot(h\cdot x)=(gh)\cdot x$.
If $G$ is a Polish group, a *Polish $G$-space* is a Polish space $X$ with a
continuous action of $G$, and a *Borel $G$-space* is a standard Borel space
$X$ with an action of $G$ that is a Borel map.
:::

:::{prf:theorem}
:label: thm-separate-continuity

Let $G$ be a Polish group and $X$ a metrizable space. An action of $G$ on $X$ is
continuous if and only if it is separately continuous, that is, if
$x\mapsto g\cdot x$ is continuous for every $g\in G$ and $g\mapsto g\cdot x$ is
continuous for every $x\in X$.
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
and a *$G$-embedding* is an injective $G$-map.
:::

:::{prf:example}
:label: ex-actions

Every Polish group acts continuously on itself by left multiplication and by
conjugation, and, for every closed subgroup $H$,
on the Polish space $G/H$ by left translation.
A closed subgroup of $\mathrm{Iso}(X,d)$, or of $H(X)$ for compact $X$, acts
continuously on $X$. A countable discrete group $G$ acts continuously
on $X^G$ by the shift, for every topological space $X$. If a Polish group $G$ acts
continuously on a compact Polish space $X$, then $g\mapsto(x\mapsto g\cdot x)$
is a continuous homomorphism of $G$ into $H(X)$, and it is injective if and only if
$1_G$ is the only element of $G$ that fixes every point of $X$. For the logic action of $S_\infty$ on spaces of
countable structures, see also {prf:ref}`def-logic-action`.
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
the isomorphism relation $\cong_L$.
:::

:::{prf:theorem} Stabilisers and orbits of Borel actions
:label: thm-miller

Let $G$ be a Polish group and $X$ a Borel $G$-space. For every $x\in X$ the
stabiliser $G_x$ is closed and the orbit $G\cdot x$ is Borel.
:::

:::{prf:proposition}
:label: prop-orbit-er-analytic

Let $G$ be a Polish group and $X$ a Borel $G$-space. Then $E^X_G$ is an analytic
subset of $X\times X$, and it is Borel if the action is free. An analytic equivalence
relation with a class that is not Borel is therefore not the orbit
equivalence relation of a Borel action of a Polish group.
:::

:::{prf:proof}
$E^X_G$ is the projection to $X\times X$ of the Borel set
$A=\{(g,x,y):g\cdot x=y\}$, so it is analytic
({prf:ref}`prop-analytic-projections`). If the action is free, the
projection is injective on $A$, so its image is Borel by the Lusin–Souslin
theorem ({prf:ref}`thm-lusin-souslin`).
:::

:::{prf:theorem} Effros's theorem
:label: thm-effros

Let $G$ be a Polish group and $X$ a Polish $G$-space. For $x\in X$ the following
are equivalent.

1. The map $gG_x\mapsto g\cdot x$ is a homeomorphism of $G/G_x$ onto $G\cdot x$.
1. $G\cdot x$ is not meagre in its relative topology.
1. $G\cdot x$ is $G_\delta$ in $X$.

Moreover, $E^X_G$ is $G_\delta$ if and only if every orbit is $G_\delta$, if and
only if the orbit space $X/G$ is $T_0$; and $X/G$ is Hausdorff if and only if
$E^X_G$ is closed.
:::

:::{prf:theorem} Topological realisation of Borel actions
:label: thm-topological-realisation

Every Borel $G$-space is Borel isomorphic to a Polish $G$-space: if $X$ is a
Borel $G$-space, there is a Polish topology on $X$ that generates its Borel sets
and makes the action continuous.
:::

:::{prf:theorem} Universal Borel actions
:label: thm-universal-g-space

For every Polish group $G$ there is a universal Borel $G$-space: a Borel
$G$-space into which every Borel $G$-space has a Borel $G$-embedding. One can take the space
$F(G)^{\mathbb{N}}$ of sequences of closed subsets of $G$, with the Effros Borel
structure and the action by translation.
:::

:::{prf:theorem}
:label: thm-logic-action-universal

Let $L$ be a countable relational language in which the arities of the symbols
are unbounded. Then $\mathrm{Mod}(L)$, with the logic action, is a universal Borel
$S_\infty$-space: every Borel $S_\infty$-space has a Borel $S_\infty$-embedding
into $\mathrm{Mod}(L)$.
:::

:::{prf:theorem} Extension of an action to a larger group
:label: thm-mackey-hjorth

Let $H$ be a Polish group, $G$ a closed subgroup of $H$, and $X$ a Polish
$G$-space. There is a Polish $H$-space $Y$ that contains $X$ as a closed subset,
on which the action of $H$ extends that of $G$, and in which every $H$-orbit
contains exactly one $G$-orbit of $X$. For Borel
$G$-spaces the same holds with $Y$ a Borel $H$-space and $X$ a Borel subset of
$Y$.
:::

% history

Borel actions were first studied for locally compact groups, in ergodic theory and in the theory
of unitary representations. Mackey (Lemma 2, p. 329 of {cite}`Mackey1962`) and Varadarajan
{cite:p}`Varadarajan1963` showed in the early 1960s that a second countable locally compact group
has a universal Borel action; their arguments use Haar measure (p. 27 of
{cite}`BeckerKechris1996`). Mackey's universal space consists of the functions on the group that
are square summable on compact sets (p. 329 of {cite}`Mackey1962`); a compact space can also be
used (p. 27 of {cite}`BeckerKechris1996`). In 1964 Ryll-Nardzewski proved that the orbits of a
continuous action of a Polish group are Borel {cite:p}`RyllNardzewski1964`. Miller extended this
to Borel actions in 1977: an argument of Mackey with Haar measure, carried out with Baire category
instead, gives {prf:ref}`thm-miller` {cite:p}`Miller1977`.

Glimm proved in 1961 that several conditions of regularity on the orbits and on the orbit space of
a second countable locally compact transformation group are equivalent (Theorem 1, p. 124 of
{cite}`Glimm1961Transformation`). In 1965 Effros carried many of these results over to Polish
groups acting on Polish spaces, again with category in the place of local compactness, and applied
them to the representations of C*-algebras {cite:p}`Effros1965`. {prf:ref}`thm-effros` comes from
that paper, but for the class of $E^X_G$, which Effros treated in 1981 (p. 222 of
{cite}`Effros1981`); the criterion for a Hausdorff orbit space is Proposition 2.2.5 of
{cite}`BeckerKechris1996`. Vaught's paper of 1974 on invariant sets treats the isomorphism
relation on countable structures as the orbit equivalence relation of the group $S_\infty$, acting
as in {prf:ref}`def-logic-action` {cite:p}`Vaught1974`. For the continuity of separately
continuous operations, as in {prf:ref}`thm-separate-continuity`, compare Montgomery's theorem of
1936 on the multiplication of a group with a complete metric (Theorem 1, p. 879 of
{cite}`Montgomery1936`).

Miller raised the question whether a Borel action becomes continuous after a change of the topology
(pp. 169–170 of {cite}`Miller1977`). Ramsay asked in 1985 whether an invariant Borel set in a
compact metric space, on which a locally compact group acts continuously, has a Polish topology for
which the action is still continuous, and noted that this was known for discrete groups (p. 340 of
{cite}`Ramsay1985`). Wagh gave a positive answer for the Borel actions of the real line in 1988
{cite:p}`Wagh1988`. Becker and Kechris proved {prf:ref}`thm-topological-realisation` for all Polish
groups, together with the existence of universal actions ({prf:ref}`thm-universal-g-space`); they
sketched the proofs of both in 1993 (pp. 338–339 of {cite}`BeckerKechris1993`) and gave them in
full in their book {cite:p}`BeckerKechris1996`. The logic action is their example of a universal
action of $S_\infty$: first for a language with a relation symbol of each arity (Corollary 2.2 of
{cite}`BeckerKechris1993`), then for all languages with unbounded arities, as in
{prf:ref}`thm-logic-action-universal`, by an argument that they credit to Dougherty (p. 31 of
{cite}`BeckerKechris1996`). Hjorth constructed in 1999 a Polish $G$-space that is universal for
continuous $G$-maps {cite:p}`Hjorth1999Universal`.

Mackey associated in 1966 with every ergodic action of a closed subgroup an ergodic action of
the whole group (Section 4 of {cite}`Mackey1966`). For Borel actions of Polish groups
{prf:ref}`thm-mackey-hjorth` is called Mackey's theorem; the version for Polish spaces is due to
Hjorth and was published by Becker and Kechris (Theorem 2.3.5 of {cite}`BeckerKechris1996`).

The text follows Chapter 3 of Gao's book {cite:p}`Gao2009` and Chapters 2 and 5 of the book of
Becker and Kechris {cite:p}`BeckerKechris1996`. For {prf:ref}`thm-separate-continuity` and
{prf:ref}`thm-miller` see also Theorems 9.14, 9.17, and 15.14 of {cite}`Kechris1995`.
