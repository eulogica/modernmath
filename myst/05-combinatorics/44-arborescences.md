(sec-arborescences)=
# Arborescences

An arborescence is a tree with a root in which all arrows point away from the root. More precisely, it is a quiver with a vertex from
which there is exactly one path to every vertex. This page contains characterisations of arborescences and the theorem that a quiver in
which all vertices can be reached from one vertex contains an arborescence of shortest paths. This theorem is the analogue for quivers of
the theorem that every connected graph has a spanning tree.

This page contains the following statements.

* {prf:ref}`def-arborescence`: arborescences.
* {prf:ref}`prop-arborescence-height`: a condition on the arrows that end at the vertices.
* {prf:ref}`thm-geodesic-arborescence`: the arborescence of shortest paths.
* {prf:ref}`cor-arborescence-reachable`: spanning arborescences and reachable vertices.
* {prf:ref}`cor-arborescence-minimal`: arborescences as minimal quivers.
* {prf:ref}`prop-spanning-arborescence`: finite quivers with a spanning arborescence.
* {prf:ref}`ex-arborescences`: words, and the paths that begin at a vertex.

:::{prf:definition} Arborescence
:label: def-arborescence

A quiver $Q$ is an *arborescence* with the *root* $r\in V(Q)$ if for every vertex $v$ there is exactly one path from $r$ to $v$.
A *spanning arborescence* of a quiver $Q$ is a wide subquiver of $Q$ that is an arborescence.
:::

The root is determined by the quiver. If $r$ and $r'$ are roots, then there are a path $p$ from $r$ to $r'$ and a path $q$ from $r'$ to
$r$. The path $pq$ is the only path from $r$ to $r$, so it is trivial, and $r=r'$.

:::{prf:proposition} Arborescences with a height function
:label: prop-arborescence-height

Let $Q$ be a quiver, let $r$ be a vertex of $Q$, and let $h\colon V(Q)\to\mathbb N$ be a map with the following properties.

1. We have $h(v)<h(w)$ for every arrow $a\colon v\to w$.
1. Every vertex is the target of at most one arrow.
1. Every vertex different from $r$ is the target of an arrow.

Then $Q$ is an arborescence with the root $r$.
:::

:::{prf:proof}
We first show by induction on $h(v)$ that there is a path from $r$ to $v$. For $v=r$ there is the trivial path. If $v\neq r$, then by (3)
there is an arrow $a\colon u\to v$. Since $h(u)<h(v)$, there is a path $p$ from $r$ to $u$, and $pa$ is a path from $r$ to $v$.

Now we show by induction on the length of $p$ that two paths $p$ and $q$ from $r$ to $v$ are equal. By (1) the map $h$ increases along
every path of positive length, so such a path does not go from $r$ to $r$. If one of the paths $p$ and $q$ is trivial, then $v=r$, so both
of them are trivial. Otherwise, let $a$ and $b$ be the last arrows of $p$ and $q$. They have the target $v$, so $a=b$ by (2). Therefore
$p=p'a$ and $q=q'a$ with paths $p'$ and $q'$ from $r$ to the source of $a$. By induction $p'=q'$, so $p=q$.
:::

Conversely, let $Q$ be an arborescence with the root $r$, let $p_v$ be the path from $r$ to $v$, and let $h(v)=|p_v|$. If $a\colon v\to w$
is an arrow, then $p_va$ is a path from $r$ to $w$, so $p_w=p_va$. So $h(w)=h(v)+1$, and $a$ is the last arrow of $p_w$. Therefore $h$ has
the properties (1), (2), and (3), and no arrow has the target $r$.

:::{prf:theorem} Arborescence of shortest paths
:label: thm-geodesic-arborescence

Let $Q$ be a quiver, and let $r$ be a vertex from which all vertices are reachable. For every vertex $v$ let $p_v$ be a path of the least
possible length from $r$ to $v$. Let $T$ be the wide subquiver of $Q$ whose arrows are the last arrows of the paths $p_v$ with $v\neq r$.
Then $T$ is an arborescence with the root $r$.
:::

:::{prf:proof}
Let $h(v)=|p_v|$. We check the conditions of {prf:ref}`prop-arborescence-height` for $T$. Let $a\colon u\to v$ be an arrow of $T$.
It is the last arrow of $p_v$, so $p_v=pa$ for a path $p$ from $r$ to $u$. Therefore $h(u)\leq|p|=h(v)-1<h(v)$, and this is (1). The only
arrow of $T$ with the target $v$ is the last arrow of $p_v$ if $v\neq r$, and there is no such arrow if $v=r$. So (2) and (3) hold.
:::

In the proof $|p|=h(u)$, because otherwise $p_ua$ would be a path from $r$ to $v$ that is shorter than $p_v$. So $h$ increases by one
along every arrow of $T$, and the path from $r$ to $v$ in $T$ has the length $h(v)$. It is a shortest path from $r$ to $v$ in $Q$. If $Q$
is the quiver of a connected graph ({prf:ref}`ex-quivers`), then the edges that belong to the arrows of $T$ form a spanning tree of the
graph (see {prf:ref}`thm-spanning-trees`).

:::{prf:corollary} Spanning arborescences and reachable vertices
:label: cor-arborescence-reachable

A quiver $Q$ has a spanning arborescence with the root $r$ if and only if all vertices of $Q$ are reachable from $r$.
:::

:::{prf:proof}
If all vertices are reachable from $r$, we apply {prf:ref}`thm-geodesic-arborescence`. The converse is clear, because a path in a wide
subquiver of $Q$ is a path in $Q$.
:::

:::{prf:corollary} Arborescences as minimal quivers
:label: cor-arborescence-minimal

Let $Q$ be a quiver, and let $r$ be a vertex from which all vertices are reachable. Then $Q$ is an arborescence with the root $r$ if and
only if after the removal of any arrow there is a vertex that is no longer reachable from $r$.
:::

:::{prf:proof}
Let $Q$ be an arborescence with the root $r$, let $a\colon v\to w$ be an arrow, and let $p$ be the path from $r$ to $v$. The only path
from $r$ to $w$ is $pa$, so $w$ is not reachable from $r$ without the arrow $a$. Conversely, suppose that the condition holds. By
{prf:ref}`cor-arborescence-reachable` there is a spanning arborescence $T$ of $Q$ with the root $r$. All vertices are reachable from
$r$ in $T$, so $T$ contains all arrows of $Q$, and $Q=T$.
:::

:::{prf:proposition} Finite quivers with a spanning arborescence
:label: prop-spanning-arborescence

Let $Q$ be a finite quiver. Then $Q$ has a spanning arborescence if and only if there is exactly one strong component $C$ of $Q$ such that
no arrow goes from a vertex outside $C$ to a vertex in $C$. In this case, the vertices of $C$ are the roots of the spanning arborescences
of $Q$.
:::

:::{prf:proof}
We call a strong component $C$ initial if no arrow goes from a vertex outside $C$ to a vertex in $C$. This means that $C$ is a minimal
element for the order of {prf:ref}`prop-condensation`: if $C'\leq C$ and $C'\neq C$, then a path from a vertex of $C'$ to a vertex
of $C$ contains an arrow that enters $C$ by {prf:ref}`prop-quiver-path-boundary`, and if an arrow enters $C$, then the component of
its source is less than $C$.

Let $r$ be a vertex from which all vertices are reachable. Then the component of $r$ is the least element for this order. So it is the
only minimal element, that is, the only initial component. Conversely, suppose that there is exactly one initial component $C$, and let
$r\in C$. Let $v$ be a vertex. The set of all components that are less than or equal to the component of $v$ is finite, so it contains a
minimal element of the order. This is $C$, so $v$ is reachable from $r$. Now the statement follows from
{prf:ref}`cor-arborescence-reachable`.
:::

:::{prf:example} Words, and the paths that begin at a vertex
:label: ex-arborescences

1. The digraph on $\mathbb N$ with $n\to n+1$ for all $n$ is an arborescence with the root $0$.
1. Let $X$ be a set. The digraph on the set of all words over $X$ ({prf:ref}`ex-words-free-category`) with $w\to wx$ for every word
   $w$ and every $x\in X$ is an arborescence. The root is the empty word.
1. Let $r$ be a vertex of a quiver $Q$. Let $P$ be the quiver whose vertices are the paths in $Q$ that begin at $r$ and which has an
   arrow $(p,a)$ from $p$ to $pa$ for every such path $p$ and every arrow $a$ whose source is the end of $p$. Then $P$ is an arborescence,
   and its root is the trivial path at $r$. This follows from {prf:ref}`prop-arborescence-height` with $h(p)=|p|$: a path of
   positive length is the target of the arrow that belongs to its last arrow, and of no other arrow. The quivers in (1) and (2) are the
   special cases of the quivers with one vertex and one arrow, and with one vertex and the set $X$ of arrows.
:::

% history

In the book of Bang-Jensen and Gutin a spanning arborescence is called an out-branching, and the opposite notion, in which all arrows
point towards the root, an in-branching (Section 1.6 of {cite}`BangJensenGutin2002`). The arborescence of shortest paths of a finite digraph is
found by the breadth-first search, which visits the vertices in the order of their distances from the root (Chapter 2,
Section 2.1 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib by David Wärn in the file `Mathlib/Combinatorics/Quiver/Arborescence.lean`, with
the exception of {prf:ref}`cor-arborescence-minimal` and {prf:ref}`prop-spanning-arborescence`.
