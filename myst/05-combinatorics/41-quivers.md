(sec-quivers)=
# Quivers and directed graphs

A quiver consists of vertices and of arrows between them. Several arrows may have the same source and the same target, and an arrow may
begin and end at the same vertex. A directed graph in which there is at most one arrow from one vertex to another is the same as a binary
relation on the set of its vertices. This page contains the definitions of these notions, morphisms of quivers, the quiver that arises
when every arrow gets a reverse arrow, and the Boolean algebra of all directed graphs on a set.

This page contains the following statements.

* {prf:ref}`def-quiver`: quivers.
* {prf:ref}`ex-quivers`: quivers from sets, categories, and graphs.
* {prf:ref}`def-quiver-morphism`: morphisms of quivers.
* {prf:ref}`def-wide-subquiver`: wide subquivers.
* {prf:ref}`prop-quiver-push`: changing the vertices of a quiver along a map.
* {prf:ref}`def-symmetrification`: reversals and the symmetrification of a quiver.
* {prf:ref}`prop-symmetrification`: the universal property of the symmetrification.
* {prf:ref}`def-digraph`: digraphs.
* {prf:ref}`prop-digraph-boolean-algebra`: the Boolean algebra of the digraphs on a set.
* {prf:ref}`def-underlying-graphs`: the two underlying graphs of a digraph.
* {prf:ref}`prop-underlying-graphs`: their basic properties.

Graphs without further explanation are the undirected graphs without loops and multiple edges of {prf:ref}`def-graph`.

:::{prf:definition} Quiver
:label: def-quiver

A *quiver* $Q$ consists of a set $V(Q)$ of *vertices*, a set $A(Q)$ of *arrows*, and two maps $s,t\colon A(Q)\to V(Q)$. The
vertex $s(a)$ is the *source* of the arrow $a$, and $t(a)$ is its *target*. We write $a\colon v\to w$ if $s(a)=v$ and $t(a)=w$,
and $Q(v,w)$ for the set of all arrows from $v$ to $w$. An arrow $a$ with $s(a)=t(a)$ is a *loop*.

The quiver $Q$ is *thin* if for all vertices $v$ and $w$ there is at most one arrow from $v$ to $w$. The *opposite quiver*
$Q^{\mathrm{op}}$ has the same vertices and the same arrows as $Q$, but the source of $a$ in $Q^{\mathrm{op}}$ is $t(a)$ and its target is
$s(a)$. The quiver $Q$ is *finite* if $V(Q)$ and $A(Q)$ are finite sets.
:::

:::{prf:example} Quivers from sets, categories, and graphs
:label: ex-quivers

1. Every set $X$ gives a quiver with only one vertex $*$ whose arrows are the elements of $X$. All arrows are loops.
1. Every small category $\mathcal C$ has an *underlying quiver*. Its vertices are the objects of $\mathcal C$, and its arrows are
   the morphisms of $\mathcal C$. The composition and the identities are forgotten.
1. Every graph $G$ gives a thin quiver with the vertex set $V(G)$ and with one arrow from $v$ to $w$ whenever $v$ and $w$ are adjacent.
   So every edge of $G$ gives two arrows.
:::

:::{prf:definition} Morphism of quivers
:label: def-quiver-morphism

Let $Q$ and $R$ be quivers. A *morphism* $F\colon Q\to R$ consists of a map $V(Q)\to V(R)$ and a map $A(Q)\to A(R)$, both denoted by
$F$, such that $F(a)$ is an arrow from $F(v)$ to $F(w)$ for every arrow $a\colon v\to w$ of $Q$. The composition of two morphisms and the
identity morphism of a quiver are defined by the composition of maps and by identity maps. An *isomorphism* is a morphism that has an
inverse morphism.
:::

The composition is associative, and the identity morphisms are neutral for it. So quivers and their morphisms form a category. A morphism
is an isomorphism if and only if both maps are bijective. Every functor between small categories is a morphism between the underlying
quivers.

:::{prf:definition} Wide subquiver
:label: def-wide-subquiver

A *wide subquiver* of a quiver $Q$ is a quiver whose vertices are all the vertices of $Q$, whose arrows form a subset of $A(Q)$, and
whose arrows have the same source and the same target as in $Q$. So the wide subquivers of $Q$ correspond to the subsets of $A(Q)$.
:::

:::{prf:proposition} Change of vertices
:label: prop-quiver-push

Let $Q$ be a quiver, let $W$ be a set, and let $\sigma\colon V(Q)\to W$ be a map. Let $\sigma_*Q$ be the quiver with the vertex set $W$
and the arrow set $A(Q)$ in which an arrow $a$ has the source $\sigma(s(a))$ and the target $\sigma(t(a))$. The map $\sigma$ and the
identity map of $A(Q)$ form a morphism $\iota\colon Q\to\sigma_*Q$. It has the following property. Let $F\colon Q\to R$ be a morphism of
quivers and let $\tau\colon W\to V(R)$ be a map such that $F(v)=\tau(\sigma(v))$ for all $v\in V(Q)$. Then there is exactly one morphism
$G\colon\sigma_*Q\to R$ that is equal to $\tau$ on the vertices and satisfies $G\circ\iota=F$.
:::

:::{prf:proof}
Since $\iota$ is the identity on the arrows, the condition $G\circ\iota=F$ means that $G(a)=F(a)$ for all $a\in A(Q)$. So $G$ is
determined by $\tau$ and $F$. Conversely, let $G$ be the pair of the map $\tau$ and the map $a\mapsto F(a)$. The arrow $F(a)$ goes from
$F(s(a))=\tau(\sigma(s(a)))$ to $F(t(a))=\tau(\sigma(t(a)))$, so $G$ is a morphism.
:::

For example, if $W$ has only one element, then $\sigma_*Q$ is the quiver of the set $A(Q)$ in {prf:ref}`ex-quivers`.

:::{prf:definition} Reversal, symmetrification
:label: def-symmetrification

A *reversal* on a quiver $Q$ is a map $a\mapsto\bar a$ from $A(Q)$ to itself such that $\bar a\colon w\to v$ for every arrow
$a\colon v\to w$ and such that $\bar{\bar a}=a$ for every arrow $a$. A morphism $F\colon Q\to R$ between quivers with reversals
*respects* the reversals if $F(\bar a)=\overline{F(a)}$ for all arrows $a$ of $Q$.

Let $Q$ be a quiver. The *symmetrification* $Q^{\pm}$ of $Q$ is the quiver with the vertex set $V(Q)$ that has two arrows
$a^+\colon v\to w$ and $a^-\colon w\to v$ for every arrow $a\colon v\to w$ of $Q$. It has the reversal that exchanges $a^+$ and $a^-$. The
identity map of $V(Q)$ and the map $a\mapsto a^+$ form a morphism from $Q$ to $Q^{\pm}$.
:::

The graphs of {prf:ref}`def-serre-graph` are the quivers with a reversal such that $\bar a\neq a$ for all arrows $a$. The
symmetrification of every quiver has this property.

:::{prf:proposition} Universal property of the symmetrification
:label: prop-symmetrification

Let $F\colon Q\to R$ be a morphism of quivers, and suppose that $R$ has a reversal. Then there is exactly one morphism
$\widehat F\colon Q^{\pm}\to R$ that respects the reversals and satisfies $\widehat F(a^+)=F(a)$ for all arrows $a$ of $Q$ and
$\widehat F(v)=F(v)$ for all vertices $v$. In particular, every morphism $F\colon Q\to R$ of quivers gives a morphism
$F^{\pm}\colon Q^{\pm}\to R^{\pm}$ that respects the reversals and satisfies $F^{\pm}(a^+)=F(a)^+$ and $F^{\pm}(a^-)=F(a)^-$.
:::

:::{prf:proof}
A morphism with these properties satisfies $\widehat F(a^-)=\widehat F(\overline{a^+})=\overline{F(a)}$, so it is unique. Conversely, let
$\widehat F$ be equal to $F$ on the vertices, and let $\widehat F(a^+)=F(a)$ and $\widehat F(a^-)=\overline{F(a)}$. If $a\colon v\to w$,
then $\overline{F(a)}$ is an arrow from $F(w)$ to $F(v)$, so $\widehat F$ is a morphism. It respects the reversals because
$\overline{\overline{F(a)}}=F(a)$. The last part is the case of the composition of $F$ with the morphism from $R$ to $R^{\pm}$.
:::

:::{prf:definition} Digraph
:label: def-digraph

A *digraph* $D$ on a set $V$ is a binary relation on $V$. The elements of $V$ are the *vertices* of $D$, and we write $v\to w$
if the pair $(v,w)$ belongs to the relation. We identify $D$ with the thin quiver with the vertex set $V$ that has one arrow from $v$ to
$w$ whenever $v\to w$. If $D$ and $E$ are digraphs on $V$, then we write $D\leq E$ if $v\to w$ in $D$ implies $v\to w$ in $E$. The
*complete digraph* on $V$ is the relation that contains all pairs, and the *empty digraph* is the relation that contains no
pair.
:::

In this way, digraphs on $V$ are the same as thin quivers with the vertex set $V$ up to the names of the arrows. Often a digraph is not
allowed to have loops. A digraph without loops is a relation such that $v\to v$ holds for no vertex $v$.

:::{prf:proposition} The Boolean algebra of digraphs
:label: prop-digraph-boolean-algebra

The set of all digraphs on a set $V$ with the order $\leq$ is a complete atomic Boolean algebra. Its largest element is the complete
digraph, and its smallest element is the empty digraph. For a family $(D_i)_{i\in I}$ of digraphs on $V$ we have $v\to w$ in the supremum
if and only if $v\to w$ in $D_i$ for some $i\in I$, and $v\to w$ in the infimum if and only if $v\to w$ in $D_i$ for all $i\in I$. In the
complement of $D$ we have $v\to w$ if and only if this does not hold in $D$. The atoms are the digraphs with exactly one arrow.
:::

:::{prf:proof}
A digraph on $V$ is a subset of $V\times V$, and $\leq$ is the inclusion of subsets. So the ordered set of the digraphs on $V$ is the
power set of $V\times V$. The power set of every set is a complete atomic Boolean algebra whose suprema, infima, and complements are
unions, intersections, and complements of sets, and whose atoms are the sets with one element.
:::

:::{prf:definition} Underlying graphs of a digraph
:label: def-underlying-graphs

Let $D$ be a digraph on $V$. The *underlying graph* $G(D)$ is the graph on $V$ in which two different vertices $v$ and $w$ are
adjacent if $v\to w$ or $w\to v$. The *strict underlying graph* $G_{\mathrm s}(D)$ is the graph on $V$ in which two different
vertices $v$ and $w$ are adjacent if $v\to w$ and $w\to v$.
:::

For every graph $G$, the digraph with $v\to w$ whenever $v$ and $w$ are adjacent in $G$ has both underlying graphs equal to $G$. An
*orientation* of $G$ is a digraph $D$ without loops such that $G(D)=G$ and $G_{\mathrm s}(D)$ has no edges.

:::{prf:proposition} Properties of the underlying graphs
:label: prop-underlying-graphs

Let $D$ and $E$ be digraphs on $V$.

1. The graph $G_{\mathrm s}(D)$ is a subgraph of $G(D)$.
1. If $D\leq E$, then $G(D)$ is a subgraph of $G(E)$, and $G_{\mathrm s}(D)$ is a subgraph of $G_{\mathrm s}(E)$.
1. If $D$ is the complete digraph, then in both graphs any two different vertices are adjacent. If $D$ is the empty digraph, then both
   graphs have no edges.
:::

:::{prf:proof}
All statements follow directly from the definitions. For (1), if $v\to w$ and $w\to v$, then in particular $v\to w$.
:::

% history

The word *quiver* goes back to a paper of Gabriel of 1972 on linear representations. He proposes the German word *Köcher* and
avoids the word *graph*, because too many related notions are already attached to it (Section 1.1 of {cite}`Gabriel1972`). The paper
classifies the quivers that have only finitely many isomorphism classes of indecomposable linear representations. Mac Lane calls the same
objects directed graphs, diagram schemes, or precategories (Section II.7 of {cite}`MacLane1998`), and they are the directed graphs in the book
of Diestel (Section 1.10 of {cite}`Diestel2025`). In the book of Bang-Jensen and Gutin a digraph is finite and has no loops, and directed
graphs with loops and parallel arrows are called directed pseudographs (Section 1.2 of {cite}`BangJensenGutin2002`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics`. Quivers, their morphisms, and wide
subquivers are in `Quiver/Basic.lean` and `Quiver/Prefunctor.lean` by David Wärn and Kim Morrison and in
`Quiver/Subquiver.lean` by David Wärn. The change of vertices is in `Quiver/Push.lean` by Rémi Bottinelli, the
symmetrification in `Quiver/Symmetric.lean` by David Wärn, Antoine Labelle, and Rémi Bottinelli, and the quivers with one vertex in
`Quiver/SingleObj.lean` by Antoine Labelle. Digraphs are in `Digraph/Basic.lean` by Kyle Miller, Jack Cheverton, and Jeremy
Tan, and their underlying graphs in `Digraph/Orientation.lean` by Rida Hamadani. A quiver is given there by the types of arrows
from one vertex to another, and a morphism of quivers is called a prefunctor.
