(sec-coverings-of-quivers)=
# Coverings of quivers and Schreier graphs

A morphism of quivers is a covering if it is bijective on the arrows that begin at each vertex and on the arrows that end at each vertex.
As for covering spaces in topology, paths can then be lifted in exactly one way. This page contains the basic properties of coverings. The
main example is the Schreier graph of a group action, in which the elements of a set of group elements are drawn as arrows.

This page contains the following statements.

* {prf:ref}`def-quiver-covering`: stars and coverings.
* {prf:ref}`prop-covering-composition`: coverings and the composition of morphisms.
* {prf:ref}`thm-covering-path-lifting`: the lifting of paths.
* {prf:ref}`prop-covering-reversal`: coverings of quivers with a reversal.
* {prf:ref}`ex-quiver-coverings`: directed cycles, and the paths that begin at a vertex.
* {prf:ref}`def-schreier-graph`: Schreier graphs.
* {prf:ref}`prop-schreier-covering`: the labels of a Schreier graph form a covering.
* {prf:ref}`prop-schreier-orbits`: the weak components of a Schreier graph.
* {prf:ref}`prop-schreier-equivariant`: equivariant maps.

:::{prf:definition} Star, covering
:label: def-quiver-covering

Let $v$ be a vertex of a quiver $Q$. The *star* $\operatorname{St}^+(v)$ is the set of all arrows of $Q$ with the source $v$, and the
*costar* $\operatorname{St}^-(v)$ is the set of all arrows with the target $v$. A morphism $F\colon Q\to R$ of quivers maps
$\operatorname{St}^+(v)$ to $\operatorname{St}^+(F(v))$ and $\operatorname{St}^-(v)$ to $\operatorname{St}^-(F(v))$. It is a
*covering* if these maps are bijective for all vertices $v$ of $Q$.
:::

:::{prf:proposition} Coverings and composition
:label: prop-covering-composition

Let $F\colon Q\to R$ and $G\colon R\to S$ be morphisms of quivers.

1. If $F$ is a covering, then it is injective on the set $Q(v,w)$ of arrows for all vertices $v$ and $w$ of $Q$.
1. If $F$ and $G$ are coverings, then $G\circ F$ is a covering.
1. If $G$ and $G\circ F$ are coverings, then $F$ is a covering.
1. If $F$ and $G\circ F$ are coverings and $F$ is surjective on the vertices, then $G$ is a covering.
:::

:::{prf:proof}
(1) The set $Q(v,w)$ is contained in the star of $v$. For the other parts, let $v$ be a vertex of $Q$. The map of $G\circ F$ from
$\operatorname{St}^+(v)$ to $\operatorname{St}^+(G(F(v)))$ is the composition of the map of $F$ from $\operatorname{St}^+(v)$ to
$\operatorname{St}^+(F(v))$ and the map of $G$ from $\operatorname{St}^+(F(v))$ to $\operatorname{St}^+(G(F(v)))$. If two of these three
maps are bijective, then so is the third one. The same is true for the costars. In (4) every vertex of $R$ has the form $F(v)$.
:::

:::{prf:theorem} Lifting of paths
:label: thm-covering-path-lifting

Let $F\colon Q\to R$ be a morphism of quivers. For a vertex $v$ of $Q$ let $F_v$ be the map $p\mapsto F(p)$ from the set of all paths in
$Q$ that begin at $v$ to the set of all paths in $R$ that begin at $F(v)$.

1. If the maps $\operatorname{St}^+(v)\to\operatorname{St}^+(F(v))$ are injective for all $v$, then the maps $F_v$ are injective.
1. If the maps $\operatorname{St}^+(v)\to\operatorname{St}^+(F(v))$ are surjective for all $v$, then the maps $F_v$ are surjective.

In particular, if $F$ is a covering, then for every vertex $v$ of $Q$ and every path $q$ in $R$ that begins at $F(v)$ there is exactly one
path $p$ in $Q$ that begins at $v$ and satisfies $F(p)=q$.
:::

:::{prf:proof}
(1) Let $p$ and $p'$ be paths that begin at $v$ and satisfy $F(p)=F(p')$. They have the same length, and we use induction on this length.
If it is positive, let $p=p_1a$ and $p'=p_1'a'$ with arrows $a$ and $a'$. Then $F(p_1)=F(p_1')$ and $F(a)=F(a')$. By induction $p_1=p_1'$.
So $a$ and $a'$ have the same source, and they are equal because $F$ is injective on the star of this vertex.

(2) We use induction on the length of the path $q$. The trivial path at $F(v)$ is the image of the trivial path at $v$. If $q=q_1b$ with
an arrow $b$, then by induction there is a path $p_1$ that begins at $v$ with $F(p_1)=q_1$. Let $u$ be its end. The arrow $b$ belongs to
the star of $F(u)$, so there is an arrow $a$ with the source $u$ and $F(a)=b$. Then $F(p_1a)=q$.
:::

The path $p$ is called the *lift* of $q$ at $v$. In the same way, the condition on the costars gives lifts with a prescribed end.

:::{prf:proposition} Coverings and reversals
:label: prop-covering-reversal

Let $F\colon Q\to R$ be a morphism of quivers.

1. Suppose that $Q$ and $R$ have reversals and that $F$ respects them. If the maps $\operatorname{St}^+(v)\to\operatorname{St}^+(F(v))$
   are bijective for all $v$, then $F$ is a covering. The same is true for the costars.
1. If $F$ is a covering, then the morphism $F^{\pm}\colon Q^{\pm}\to R^{\pm}$ of the symmetrifications is a covering.
:::

:::{prf:proof}
(1) The reversal of $Q$ maps $\operatorname{St}^+(v)$ bijectively to $\operatorname{St}^-(v)$, and the same holds for $R$. Since $F$
respects the reversals, the map on the costar of $v$ is the composition of these bijections with the map on the star. So one of the two
maps is bijective if and only if the other one is.

(2) The star of $v$ in $Q^{\pm}$ is the disjoint union of the set of all $a^+$ with $a\in\operatorname{St}^+(v)$ and the set of all $a^-$
with $a\in\operatorname{St}^-(v)$. The morphism $F^{\pm}$ maps $a^+$ to $F(a)^+$ and $a^-$ to $F(a)^-$, so it is bijective on the stars.
By (1) it is a covering.
:::

By (1), for quivers with a reversal the definition of a covering agrees with the usual one for graphs, which only uses the stars.

:::{prf:example} Directed cycles, and the paths that begin at a vertex
:label: ex-quiver-coverings

Let $m,n\geq1$. The map $\mathbb Z/mn\mathbb Z\to\mathbb Z/n\mathbb Z$ that sends the class of $k$ to the class of $k$ gives a covering
from the directed cycle $C_{mn}$ to the directed cycle $C_n$. The digraph on $\mathbb Z$ with $k\to k+1$ for all $k$ covers all directed
cycles.

Let $r$ be a vertex of a quiver $Q$, and let $P$ be the arborescence of the paths that begin at $r$ ({prf:ref}`ex-arborescences`). The
morphism $P\to Q$ that maps a path to its end and the arrow $(p,a)$ to $a$ is bijective on the stars. It is not a covering in general,
because the root of $P$ is not the target of an arrow. The root is the target of no arrow, but $r$ can be the target of arrows of $Q$. So
the condition on the stars does not imply the condition on the costars if there are no reversals.
:::

:::{prf:definition} Schreier graph
:label: def-schreier-graph

Let $G$ be a group that acts on a set $X$ from the left, let $S$ be a set, and let $\iota\colon S\to G$ be a map. The *Schreier
graph* of the action with respect to $\iota$ is the quiver $\operatorname{Sch}(X,S)$ with the vertex set $X$ and the arrow set $X\times S$
in which the arrow $(x,s)$ goes from $x$ to $\iota(s)x$. The element $s$ is called the *label* of the arrow $(x,s)$.
:::

Usually $S$ is a subset of $G$ and $\iota$ is the inclusion. If $H$ is a subgroup of $G$, then the group $G$ acts on the set $G/H$ of the
left cosets of $H$ by multiplication. For $H=\{1\}$ the Schreier graph has the vertex set $G$, and there is an arrow from $g$ to $sg$ for
every $g\in G$ and every $s\in S$. This is called a *Cayley graph* of $G$.

:::{prf:proposition} The covering of the labels
:label: prop-schreier-covering

Let $B_S$ be the quiver with one vertex whose arrows are the elements of $S$. In the situation of {prf:ref}`def-schreier-graph` the
map that sends every arrow to its label is a covering $\lambda_X\colon\operatorname{Sch}(X,S)\to B_S$. So for every vertex $x$ and every
$s\in S$ there is exactly one arrow with the source $x$ and the label $s$, and exactly one arrow with the target $x$ and the label $s$.
:::

:::{prf:proof}
The arrow with the source $x$ and the label $s$ is $(x,s)$. An arrow $(y,s)$ has the target $x$ if and only if $\iota(s)y=x$, that is, if
and only if $y=\iota(s)^{-1}x$.
:::

:::{prf:proposition} Weak components of a Schreier graph
:label: prop-schreier-orbits

In the situation of {prf:ref}`def-schreier-graph` let $H$ be the subgroup of $G$ that is generated by $\iota(S)$. Two elements $x$
and $y$ of $X$ belong to the same weak component of $\operatorname{Sch}(X,S)$ if and only if $y=hx$ for some $h\in H$. In particular, if
$\iota(S)$ generates $G$, then the weak components are the orbits of $G$, and the Schreier graph is weakly connected if and only if
$X\neq\emptyset$ and the action is transitive.
:::

:::{prf:proof}
In the symmetrification there is an arrow from $x$ to $\iota(s)x$ and an arrow from $x$ to $\iota(s)^{-1}x$ for every $x\in X$ and every
$s\in S$, and there are no other arrows. So the ends of the paths that begin at $x$ are the elements $g_n\dotsm g_1x$ with $n\geq0$ such
that every $g_i$ is an element $\iota(s)$ or $\iota(s)^{-1}$ with $s\in S$. The elements $g_n\dotsm g_1$ of $G$ of this form are the
elements of $H$.
:::

:::{prf:proposition} Equivariant maps
:label: prop-schreier-equivariant

Let $G$ act on sets $X$ and $Y$ from the left, let $\iota\colon S\to G$ be a map, and let $f\colon X\to Y$ be a map.

1. There is a morphism $F\colon\operatorname{Sch}(X,S)\to\operatorname{Sch}(Y,S)$ that is equal to $f$ on the vertices and maps every
   arrow to an arrow with the same label if and only if $f(\iota(s)x)=\iota(s)f(x)$ for all $x\in X$ and $s\in S$. In this case $F$ is
   unique, and it is a covering.
1. If $\iota(S)$ generates $G$, then the condition in (1) holds if and only if $f(gx)=gf(x)$ for all $g\in G$ and $x\in X$.
:::

:::{prf:proof}
(1) A morphism with these properties has to map the arrow $(x,s)$ to the arrow $(f(x),s)$. This is possible if and only if the target
$\iota(s)f(x)$ of $(f(x),s)$ is the image $f(\iota(s)x)$ of the target of $(x,s)$. In this case $\lambda_Y\circ F=\lambda_X$ for the
coverings of {prf:ref}`prop-schreier-covering`, so $F$ is a covering by {prf:ref}`prop-covering-composition`.

(2) The set of all $g\in G$ such that $f(gx)=gf(x)$ for all $x\in X$ is a subgroup of $G$: if $g$ belongs to this set, then
$gf(g^{-1}x)=f(gg^{-1}x)=f(x)$, so $f(g^{-1}x)=g^{-1}f(x)$, and the other properties are clear. So this subgroup is equal to $G$ if and
only if it contains $\iota(S)$.
:::

% history

Stallings treats the coverings of graphs as an analogue of covering spaces, in order to study the subgroups of free groups. He calls a map
of graphs an immersion if it is injective on the stars, and he shows with foldings and immersions how to compute with finitely generated
subgroups (Introduction and Sections 3 to 5 of {cite}`Stallings1983`). A subgroup $H$ of the free group on a set $S$ corresponds to a covering
of a graph with one vertex, and the theorem of Schreier that $H$ is a free group is treated on the page about [groups acting on trees](#sec-groups-acting-on-trees) by
the action on a tree. Vorobets characterises the Schreier graphs of a finitely generated group among the directed graphs with labels by
the property of {prf:ref}`prop-schreier-covering` for the sources and by a condition on the closed paths
(Proposition 4.1 of {cite}`Vorobets2012`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/Quiver`. Coverings are in
`Covering.lean` by Antoine Labelle and Rémi Bottinelli. Schreier graphs are in `Schreier.lean` by Runtian Zhou, for the
action of a group by a map from an arbitrary set to the group as on this page.
