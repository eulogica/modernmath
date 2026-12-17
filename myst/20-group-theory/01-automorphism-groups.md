---
description: "The automorphism group of a structure: definition, the example of a graph, and why countable structures give exactly the closed subgroups of S∞."
---

(sec-automorphism-groups)=
# Automorphism groups of countable structures

An *automorphism* of a structure is a permutation of its points that preserves
the structure in both directions. The automorphisms form a group under
composition, the *automorphism group* of the structure. For a graph, they are
the permutations of the vertices under which two vertices are adjacent if and
only if their images are adjacent.

For example, take the integers as vertices and join $m$ and $n$ by an edge when
$|m-n|=1$. The translations $n\mapsto n+a$ and the reflections $n\mapsto a-n$,
for $a\in\mathbb{Z}$, are automorphisms of this graph, and there are no others,
since an automorphism is determined by the images of $0$ and $1$, which are
adjacent.

This entry contains:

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
Polish group ({prf:ref}`def-automorphism-group`).

The closed subgroups of $S_\infty$ are exactly the automorphism groups of
countable structures in countable relational languages. This is the bridge
between non-Archimedean Polish groups and countable model theory, and the
reason why many results on Polish group actions were first proved for
$S_\infty$. The symmetric group itself has strong rigidity properties: its
topology is determined by its algebraic structure.

:::{prf:definition} Automorphism group
:label: def-automorphism-group

A *relational language* is a set $L$ of relation symbols, each with an
arity. An *$L$-structure* $M$ is a set $|M|$ with a relation $R^M$ on $|M|$
of the right arity for each $R\in L$, and an *automorphism* of $M$ is a
bijection $f$ of $|M|$ such that $R^M(x_1,\dots,x_n)\iff R^M(f(x_1),\dots,f(x_n))$
for every $n$-ary $R\in L$ and all $x_1,\dots,x_n\in|M|$. The automorphisms of
$M$ form the group $\mathrm{Aut}(M)$, with the topology of pointwise convergence
on $|M|$ (with the discrete topology); if $|M|$ is countable, $\mathrm{Aut}(M)$ is
a Polish group (Section 2.4 and Exercise 2.4.7 of {cite}`Gao2009`). Functions and
constants of a structure can be replaced by relations, so relational languages
suffice (Section 2.4 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-automorphism-groups

For a Polish group $G$ the following are equivalent
(Theorem 2.4.4 of {cite}`Gao2009`; Section 1.5 of {cite}`BeckerKechris1996`).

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
on $\{0,\dots,n-1\}$ with some element of $G$; as $G$ is closed, $f\in G$
(Theorem 2.4.4 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-isometry-relations

Let $(X,d)$ be a complete separable metric space and $G$ a Polish group. Then
$G$ is isomorphic to a closed subgroup of $\mathrm{Iso}(X,d)$ if and only if it is
isomorphic to the group of isometries of $X$ that preserve each of countably
many closed relations $R_n\subseteq X^n$ (Theorem 2.4.5 of {cite}`Gao2009`).
Gao presents this as a generalisation of {prf:ref}`thm-automorphism-groups`,
since $S_\infty$ is the isometry group of $\mathbb{N}$ with the metric that
takes only the values $0$ and $1$.
:::

:::{prf:theorem} Kallman
:label: thm-kallman

The topology of pointwise convergence is the only Polish topology on
$S_\infty$ that makes it a topological group (Exercise 2.3.9 of {cite}`Gao2009`; Section 1.5 of {cite}`BeckerKechris1996`). Becker and Kechris derive it from a
result of Gaughan: this topology is the smallest Hausdorff topology on
$S_\infty$ making it a topological group.
:::

:::{prf:definition} Small index property
:label: def-small-index

A Polish group has the *small index property* if every subgroup of index
less than $2^{\aleph_0}$ is open (Section 1.5 of {cite}`BeckerKechris1996`).
:::

:::{prf:proposition}
:label: prop-small-index

Let $G$ be a closed subgroup of $S_\infty$ with the small index property. Then
the open subgroups of $G$ are exactly its subgroups of index less than
$2^{\aleph_0}$, so the topology of $G$ is determined by its algebraic
structure, and every homomorphism from $G$ to $S_\infty$ is continuous
(Section 1.5 of {cite}`BeckerKechris1996`).
:::

:::{prf:remark}
:label: rem-s-infinity

Becker and Kechris record the following properties of $S_\infty$, with
references (Section 1.5 of {cite}`BeckerKechris1996`): it has the small index
property, a result of Rabinovich; it is topologically simple, that is, it has
no non-trivial closed normal subgroups, a result of Schreier and Ulam; and
every algebraic automorphism of $S_\infty$ is inner.
:::
