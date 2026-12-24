(sec-paths-in-quivers)=
# Paths in quivers and free categories

A path in a quiver follows the arrows in their direction. Two paths can be composed if the second one begins where the first one ends. In
this way the vertices and the paths of a quiver form a category, the free category of the quiver. This page contains the basic properties
of paths and of their composition, the universal property of the free category, and the weights of paths.

This page contains the following statements.

* {prf:ref}`def-quiver-path`: paths, their length, and their composition.
* {prf:ref}`prop-quiver-path-composition`: associativity and cancellation.
* {prf:ref}`prop-quiver-path-splitting`: the decompositions of a path.
* {prf:ref}`prop-quiver-path-boundary`: a path that leaves a set of vertices.
* {prf:ref}`cor-quiver-path-distinct`: paths without repeated vertices.
* {prf:ref}`prop-quiver-path-image`: images of paths under morphisms.
* {prf:ref}`def-free-category`: the free category of a quiver.
* {prf:ref}`thm-free-category`: its universal property.
* {prf:ref}`ex-words-free-category`: words and free monoids.
* {prf:ref}`prop-category-quotient-free`: every small category is a quotient of a free category.
* {prf:ref}`def-quiver-path-weight`: the weight of a path.
* {prf:ref}`prop-quiver-path-weight`: its basic properties.

The notation for quivers is that of {prf:ref}`def-quiver`.

:::{prf:definition} Path
:label: def-quiver-path

Let $v$ and $w$ be vertices of a quiver $Q$. A *path* $p$ of *length* $|p|=n\geq0$ from $v$ to $w$ consists of vertices
$v_0,v_1,\dots,v_n$ with $v_0=v$ and $v_n=w$ and of arrows $a_i\colon v_{i-1}\to v_i$ for $1\leq i\leq n$. The vertices $v_0,\dots,v_n$
are the *vertices of* $p$. For $n=0$ this is the *trivial path* $1_v$ at $v$. An arrow is a path of length $1$. If $p$ is a path
from $u$ to $v$ and $q$ is a path from $v$ to $w$, then the *composition* $pq$ is the path from $u$ to $w$ that consists of the
arrows of $p$ followed by the arrows of $q$.
:::

The vertices and the arrows of a path need not be different. So a path in a quiver corresponds to a walk in the sense of
{prf:ref}`def-graph-walk`, and in the quiver of a graph ({prf:ref}`ex-quivers`) the paths are the walks of the graph. A path of
positive length is determined by its arrows.

:::{prf:proposition} Composition and cancellation
:label: prop-quiver-path-composition

Let $p$ and $p'$ be paths from $u$ to $v$, let $q$ and $q'$ be paths from $v$ to $w$, and let $r$ be a path from $w$ to $x$ in a quiver.

1. We have $(pq)r=p(qr)$, $1_up=p=p1_v$, and $|pq|=|p|+|q|$.
1. If $pq=p'q'$ and $|p|=|p'|$ or $|q|=|q'|$, then $p=p'$ and $q=q'$. In particular, $pq=p'q$ implies $p=p'$, and $pq=pq'$ implies
   $q=q'$.
1. The path $pq$ is trivial if and only if $p$ and $q$ are trivial.
:::

:::{prf:proof}
(1) is clear from the definition. In (2) both conditions are equivalent by (1). If they hold, then the first $|p|$ arrows of $pq$ are the
arrows of $p$ and of $p'$, and the other ones are the arrows of $q$ and of $q'$. Since $p$ and $p'$ begin at the same vertex, and also $q$
and $q'$, the paths are equal. (3) follows from $|pq|=|p|+|q|$.
:::

:::{prf:proposition} Decompositions of a path
:label: prop-quiver-path-splitting

Let $p$ be a path from $v$ to $w$ with the vertices $v_0,\dots,v_n$.

1. For every $k$ with $0\leq k\leq n$ there is exactly one pair of paths $p_1$ and $p_2$ such that $p=p_1p_2$ and $|p_1|=k$. The path
   $p_1$ ends at $v_k$.
1. If $u$ is a vertex of $p$, then there are a path $p_1$ from $v$ to $u$ and a path $p_2$ from $u$ to $w$ such that $p=p_1p_2$ and
   such that $u$ is different from all vertices of $p_2$ after the first one.
:::

:::{prf:proof}
(1) The first $k$ arrows form a path $p_1$ from $v_0$ to $v_k$, and the other ones form a path $p_2$ from $v_k$ to $v_n$. The uniqueness
is part (2) of {prf:ref}`prop-quiver-path-composition`, because $p_1$ has to end at the vertex with the number $k$ of $p$.

(2) Let $k$ be the largest number such that $v_k=u$, and apply (1).
:::

:::{prf:proposition} Leaving a set of vertices
:label: prop-quiver-path-boundary

Let $p$ be a path from $v$ to $w$ in a quiver $Q$, and let $S\subseteq V(Q)$ be a set that contains exactly one of the vertices $v$ and
$w$. Then there are an arrow $a\colon x\to y$, a path $p_1$ from $v$ to $x$, and a path $p_2$ from $y$ to $w$ such that $p=p_1ap_2$ and
such that $x\in S$ and $y\notin S$ if $v\in S$, and $x\notin S$ and $y\in S$ if $w\in S$.
:::

:::{prf:proof}
Let $v_0,\dots,v_n$ be the vertices of $p$. Suppose that $v\in S$ and $w\notin S$. Let $k$ be the smallest number such that $v_k\notin S$.
Then $k\geq1$ and $v_{k-1}\in S$. The statement follows from {prf:ref}`prop-quiver-path-splitting` with the arrow $a$ from
$v_{k-1}$ to $v_k$. If $v\notin S$ and $w\in S$, we apply this to the complement of $S$.
:::

:::{prf:corollary} Paths without repeated vertices
:label: cor-quiver-path-distinct

If there is a path from $v$ to $w$ in a quiver, then there is a path from $v$ to $w$ whose vertices are pairwise different.
:::

:::{prf:proof}
Let $p$ be a path of the least length from $v$ to $w$, and let $v_0,\dots,v_n$ be its vertices. If $v_i=v_j$ with $i<j$, then
{prf:ref}`prop-quiver-path-splitting` gives $p=p_1p_2p_3$, where $p_2$ is a path from $v_i$ to $v_j$ of length $j-i$. Then $p_1p_3$
is a shorter path from $v$ to $w$. This is a contradiction.
:::

:::{prf:proposition} Images of paths
:label: prop-quiver-path-image

Let $F\colon Q\to R$ be a morphism of quivers. For every path $p$ in $Q$ from $v$ to $w$ with the arrows $a_1,\dots,a_n$, the arrows
$F(a_1),\dots,F(a_n)$ form a path $F(p)$ in $R$ from $F(v)$ to $F(w)$. Then $|F(p)|=|p|$, $F(1_v)=1_{F(v)}$, and $F(pq)=F(p)F(q)$ whenever
$pq$ is defined. If $G\colon R\to S$ is another morphism, then $(G\circ F)(p)=G(F(p))$.
:::

:::{prf:proof}
The target of $F(a_i)$ is the image of the target of $a_i$, which is the source of $a_{i+1}$. So $F(p)$ is a path. The other statements
are clear from the definition.
:::

:::{prf:definition} Free category
:label: def-free-category

Let $Q$ be a quiver. The *free category* $\mathrm{Pa}(Q)$ of $Q$ has the vertices of $Q$ as objects. The morphisms from $v$ to $w$
are the paths from $v$ to $w$. The composite $q\circ p$ of a path $p$ from $u$ to $v$ and a path $q$ from $v$ to $w$ is the path $pq$, and
the identity morphism of $v$ is the trivial path $1_v$. This is a category by {prf:ref}`prop-quiver-path-composition`. The quiver
$Q$ is a wide subquiver of the underlying quiver of $\mathrm{Pa}(Q)$, because the arrows are the paths of length $1$.
:::

:::{prf:theorem} Universal property of the free category
:label: thm-free-category

Let $Q$ be a quiver, and let $\mathcal C$ be a category. Let $F$ assign an object $F(v)$ of $\mathcal C$ to every vertex $v$ of $Q$ and a
morphism $F(a)\colon F(v)\to F(w)$ to every arrow $a\colon v\to w$ of $Q$. Then there is exactly one functor
$\widehat F\colon\mathrm{Pa}(Q)\to\mathcal C$ that is equal to $F$ on the vertices and on the arrows of $Q$. For a path $p$ from $v$ to
$w$ with the arrows $a_1,\dots,a_n$ we have

$$
\widehat F(p)=F(a_n)\circ\dots\circ F(a_1),
$$

and $\widehat F(1_v)$ is the identity morphism of $F(v)$. If $\mathcal C$ is small, then the condition on $F$ means that $F$ is a morphism
from $Q$ to the underlying quiver of $\mathcal C$.
:::

:::{prf:proof}
In $\mathrm{Pa}(Q)$ the path $p$ is the composite $a_n\circ\dots\circ a_1$. So a functor that is equal to $F$ on the vertices and on the
arrows is given by the formula. Conversely, let $\widehat F$ be equal to $F$ on the vertices, and define it on the paths by the formula.
The composition in $\mathcal C$ is associative, so $\widehat F(pq)=\widehat F(q)\circ\widehat F(p)$ whenever $pq$ is defined. Therefore
$\widehat F$ is a functor.
:::

In particular, a morphism $F\colon Q\to R$ of quivers gives a functor from $\mathrm{Pa}(Q)$ to $\mathrm{Pa}(R)$. This is the map
$p\mapsto F(p)$ of {prf:ref}`prop-quiver-path-image`.

:::{prf:example} Words and free monoids
:label: ex-words-free-category

Let $Q$ be the quiver with one vertex $*$ whose arrows are the elements of a set $X$. The paths in $Q$ are the finite sequences
$x_1x_2\dots x_n$ of elements of $X$, which are also called *words* over $X$. The composition of paths is the concatenation of words.
A monoid $M$ gives a category with one object whose morphisms are the elements of $M$ and in which $g\circ f$ is the product $fg$. So
{prf:ref}`thm-free-category` says that every map from $X$ to a monoid $M$ extends in exactly one way to a homomorphism from the monoid
of the words over $X$ to $M$. The monoid of the words over $X$ is called the *free monoid* on $X$.
:::

:::{prf:proposition} Every small category is a quotient of a free category
:label: prop-category-quotient-free

Let $\mathcal C$ be a small category, let $Q$ be its underlying quiver, and let $E\colon\mathrm{Pa}(Q)\to\mathcal C$ be the functor that
is the identity on the objects and on the arrows of $Q$. For two paths $p$ and $q$ from $v$ to $w$ let $p\sim q$ if $E(p)=E(q)$. This is
an equivalence relation, and $p\sim p'$ and $q\sim q'$ imply $pq\sim p'q'$. So the equivalence classes of paths are the morphisms of a
category $\mathrm{Pa}(Q)/{\sim}$ with the same objects, and $E$ gives an isomorphism from $\mathrm{Pa}(Q)/{\sim}$ to $\mathcal C$.
:::

:::{prf:proof}
The functor $E$ exists by {prf:ref}`thm-free-category`. If $E(p)=E(p')$ and $E(q)=E(q')$, then $E(pq)=E(q)\circ E(p)=E(p'q')$. So the
composition of equivalence classes is well defined. The functor from $\mathrm{Pa}(Q)/{\sim}$ to $\mathcal C$ is injective on morphisms by
the definition of $\sim$. It is surjective, because every morphism $a$ of $\mathcal C$ is an arrow of $Q$ with $E(a)=a$. On the objects it
is the identity.
:::

:::{prf:definition} Weight of a path
:label: def-quiver-path-weight

Let $Q$ be a quiver, let $M$ be a monoid, and let $\omega\colon A(Q)\to M$ be a map. The *weight* of a path $p$ with the arrows
$a_1,\dots,a_n$ is the product $\omega(p)=\omega(a_1)\omega(a_2)\dotsm\omega(a_n)$. The weight of a trivial path is the neutral element
$1$.
:::

If the monoid is written additively, the weight of a path is the sum of the weights of its arrows. For the constant map with the value $1$
in the additive monoid $\mathbb N$ this is the length.

:::{prf:proposition} Weights and composition
:label: prop-quiver-path-weight

In the situation of {prf:ref}`def-quiver-path-weight` the following statements hold.

1. We have $\omega(pq)=\omega(p)\omega(q)$ whenever $pq$ is defined.
1. Let $M=\mathbb R$ with the multiplication. If $\omega(a)>0$ for all arrows $a$, then $\omega(p)>0$ for all paths $p$. If
   $\omega(a)\geq0$ for all arrows $a$, then $\omega(p)\geq0$ for all paths $p$.
:::

:::{prf:proof}
(1) follows from the associativity of the multiplication in $M$. (2) holds because products of positive numbers are positive, and products
of numbers that are not negative are not negative.
:::

The first part also follows from {prf:ref}`thm-free-category`, because a monoid is a category with one object.

% history

Mac Lane calls the paths of a quiver strings, and he constructs from the free category the categories given by generators and relations
(Sections II.7 and II.8 of {cite}`MacLane1998`). Stallings uses the category of the paths of a graph to define the fundamental groupoid of the
graph: two paths are homotopic if one can get from one to the other by inserting and deleting an arrow followed by its reverse arrow, and
the homotopy classes of paths form a groupoid (Section 2.2 of {cite}`Stallings1983`). In graph theory a path often has no repeated vertices.
With this convention, {prf:ref}`cor-quiver-path-distinct` says that a directed walk can be reduced to a directed path
(Chapter 2, Proposition 2.1 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib. Paths are in the folder `Mathlib/Combinatorics/Quiver`, in `Path.lean`
by David Wärn, Kim Morrison, Matteo Cipollina, and Runtian Zhou, in the files `Path/Vertices.lean`,
`Path/Decomposition.lean`, and `Path/Weight.lean` by Matteo Cipollina, and for one vertex in `SingleObj.lean` by
Antoine Labelle. The free category is in `Mathlib/CategoryTheory/PathCategory/Basic.lean` by Kim Morrison and Robin Carlier.
{prf:ref}`cor-quiver-path-distinct` is not contained in these files.
