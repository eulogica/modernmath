---
description: "The automorphism group records the symmetries of a structure. See the example of an infinite path graph and how closed permutation groups arise from countable structures."
---

(sec-automorphism-groups)=
# Automorphism groups of countable structures

The *automorphism group* of a structure consists of the permutations of its
points that preserve the structure in both directions, with composition as
the group operation. Each such permutation is an *automorphism*. For a graph,
these are the permutations of the vertices under which two vertices are
adjacent if and only if their images are adjacent.

For example, take the integers as vertices and join $m$ and $n$ by an edge when
$|m-n|=1$. The translations $n\mapsto n+a$ and the reflections $n\mapsto a-n$,
for $a\in\mathbb{Z}$, are automorphisms of this graph, and there are no others,
since an automorphism is determined by the images of $0$ and $1$, which are
adjacent.

This page contains:

- {prf:ref}`def-automorphism-group`: automorphisms, the group $\mathrm{Aut}(M)$ and
  its topology;
- {prf:ref}`thm-automorphism-groups`: the closed subgroups of the group
  $S_\infty$ of all permutations of $\mathbb{N}$, as automorphism groups;
- {prf:ref}`thm-isometry-relations`: isometries that preserve closed relations;
- {prf:ref}`thm-kallman`: the only Polish group topology on $S_\infty$;
- {prf:ref}`def-small-index` and {prf:ref}`prop-small-index`: the small index
  property;
- {prf:ref}`rem-s-infinity`: further properties of $S_\infty$.

The countable case matters because of its topology. An automorphism of a
countable structure can be approximated by its values on finite sets of points,
and for this topology, that of pointwise convergence, the automorphism group is a
[Polish group](#sec-polish-groups) ({prf:ref}`def-automorphism-group`).

The closed subgroups of $S_\infty$ are exactly the automorphism groups of countable structures
in countable relational languages. This is the bridge between non-Archimedean Polish groups and
countable model theory. The symmetric group itself has strong rigidity properties: its topology
is determined by its algebraic structure.

:::{prf:definition} Automorphism group
:label: def-automorphism-group

A *relational language* is a set $L$ of relation symbols, each with an
arity. An *$L$-structure* $M$ is a set $|M|$ with a relation $R^M$ on $|M|$
of the right arity for each $R\in L$, and an *automorphism* of $M$ is a
bijection $f$ of $|M|$ such that $R^M(x_1,\dots,x_n)\iff R^M(f(x_1),\dots,f(x_n))$
for every $n$-ary $R\in L$ and all $x_1,\dots,x_n\in|M|$. The automorphisms of
$M$ form the group $\mathrm{Aut}(M)$, with the topology of pointwise convergence
on $|M|$ (with the discrete topology); if $|M|$ is countable, $\mathrm{Aut}(M)$ is
a Polish group. Functions and
constants of a structure can be replaced by relations, so relational languages
suffice.
:::

:::{prf:theorem}
:label: thm-automorphism-groups

For a Polish group $G$ the following are equivalent.

1. $G$ is isomorphic to a closed subgroup of $S_\infty$, that is, $G$ is
   non-Archimedean.
1. $G$ is isomorphic to $\mathrm{Aut}(M)$ for a countable structure $M$ in some
   relational language.
1. $G$ is isomorphic to $\mathrm{Aut}(M)$ for a countable structure $M$ in a
   countable relational language.
:::

:::{prf:proof}
If $|M|=\mathbb{N}$, then $\mathrm{Aut}(M)$ is a closed subgroup of $S_\infty$: a
pointwise limit of automorphisms preserves each relation, since each instance
of a relation involves finitely many points. Conversely, for a closed subgroup
$G$ of $S_\infty$ let $L$ have an $n$-ary relation symbol for each orbit of $G$
on $\mathbb{N}^n$, interpreted as that orbit. Then $G\subseteq\mathrm{Aut}(M)$, and
an automorphism $f$ of $M$ maps $(0,\dots,n-1)$ into its own orbit, so it agrees
on $\{0,\dots,n-1\}$ with some element of $G$; as $G$ is closed, $f\in G$.
:::

:::{prf:theorem}
:label: thm-isometry-relations

Let $(X,d)$ be a complete separable metric space and $G$ a Polish group. Then
$G$ is isomorphic to a closed subgroup of $\mathrm{Iso}(X,d)$ if and only if it is
isomorphic to the group of isometries of $X$ that preserve each of countably
many closed relations $R_n\subseteq X^n$.
This generalises {prf:ref}`thm-automorphism-groups`,
since $S_\infty$ is the isometry group of $\mathbb{N}$ with the metric that
takes only the values $0$ and $1$.
:::

:::{prf:theorem} Uniqueness of the Polish topology of $S_\infty$
:label: thm-kallman

The topology of pointwise convergence is the only Polish topology on
$S_\infty$ that makes it a topological group. This follows from a stronger
statement: this topology is the smallest Hausdorff topology on
$S_\infty$ making it a topological group.
:::

:::{prf:definition} Small index property
:label: def-small-index

A Polish group has the *small index property* if every subgroup of index
less than $2^{\aleph_0}$ is open.
:::

:::{prf:proposition}
:label: prop-small-index

Let $G$ be a closed subgroup of $S_\infty$ with the small index property. Then
the open subgroups of $G$ are exactly its subgroups of index less than
$2^{\aleph_0}$, so the topology of $G$ is determined by its algebraic
structure, and every homomorphism from $G$ to $S_\infty$ is continuous.
:::

:::{prf:remark}
:label: rem-s-infinity

The group $S_\infty$ has the small index
property; it is topologically simple, that is, it has
no non-trivial closed normal subgroups; and
every algebraic automorphism of $S_\infty$ is inner.
:::

% history

Schreier and Ulam studied the group $S_\infty$ of all permutations of $\mathbb{N}$ in 1933. They
found that its only non-trivial proper normal subgroups are the group of the permutations with
finite support and the group of the even ones among them, and they considered a metric on the
group {cite:p}`SchreierUlam1933`. Both subgroups are dense, so $S_\infty$ is topologically
simple. Three years later they proved that every automorphism of $S_\infty$ is inner
{cite:p}`SchreierUlam1936`.

In 1967 Gaughan studied the topologies that make the group of permutations of an infinite set a
topological group, and showed that such a topology is Hausdorff if and only if the stabilisers
of points are open {cite:p}`Gaughan1967`; so the topology of pointwise convergence is the
smallest one that is Hausdorff. Kallman proved in 1979 that $S_\infty$ has only one Polish group
topology {cite:p}`Kallman1979`, which is {prf:ref}`thm-kallman`. The derivation of this theorem
from that of Gaughan is due to Becker and Kechris (Section 1.5 of {cite}`BeckerKechris1996`);
Gao gives the theorem as an exercise with another proof (Exercise 2.3.9 of {cite}`Gao2009`).

The small index property of $S_\infty$ was announced by Semmes in 1981, and Dixon, Neumann, and
Thomas published a proof in 1986 ({cite}`DixonNeumannThomas1986`; Section 4.8 of
{cite}`Cameron1990`); Becker and Kechris attribute the result to Rabinovich (Section 1.5 of
{cite}`BeckerKechris1996`). Hodges, Hodkinson, Lascar, and Shelah proved the property in 1993 for
the automorphism groups of the random graph and of the structures that are both $\omega$-stable
and $\omega$-categorical {cite:p}`HodgesHodkinsonLascarShelah1993`.

The description of the closed subgroups of $S_\infty$ as automorphism groups
({prf:ref}`thm-automorphism-groups`) is in Cameron's lectures on oligomorphic permutation groups
((2.6) of {cite}`Cameron1990`) and in the book of Becker and Kechris (Section 1.5 of
{cite}`BeckerKechris1996`), who build the structure from the orbits on the finite sequences as
the proof given here does. The text follows Section 2.4 of Gao's book {cite:p}`Gao2009`, which
also has the version for isometry groups ({prf:ref}`thm-isometry-relations`), and for the small
index property and the remaining properties of $S_\infty$ Section 1.5 of the book of Becker and
Kechris. Gao notes that many results on the actions of Polish groups were first obtained for
$S_\infty$, because of its link with logic (Section 2.4 of {cite}`Gao2009`).
