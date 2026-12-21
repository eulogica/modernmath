(sec-open-closed-maps)=
# Homeomorphisms, open maps and closed maps

A homeomorphism is a bijection that is continuous in both directions, an isomorphism of
topological spaces ({prf:ref}`def-homeomorphism`); it maps the open sets, the
closed sets, the closures and the neighbourhoods of one space onto those of the other
({prf:ref}`prop-homeomorphisms`). An open map, or a closed map, is a map whose
images of open, or closed, sets are open, or closed ({prf:ref}`def-open-closed-map`);
these classes are closed under composition and restriction
({prf:ref}`prop-open-closed-maps`) and can be recognised by neighbourhoods,
interiors and closures ({prf:ref}`prop-open-map-criteria`). A bijection is a
homeomorphism if and only if it is continuous and open, or continuous and closed
({prf:ref}`prop-homeomorphism-criteria`), and the embeddings with open, or
closed, image are the continuous injective open, or closed, maps
({prf:ref}`def-open-closed-embedding` and
{prf:ref}`prop-open-closed-embeddings`). The treatment follows Chapter I, §1,
no. 1, §2, no. 1, and §5, no. 1 and 3 of {cite}`Bourbaki1989`, and Sections 1.4
and 2.1 of {cite}`Engelking1989`.

Open and closed maps are not assumed to be continuous, as in
(Chapter I, §5, no. 1, Definition 1 of {cite}`Bourbaki1989`) and in Mathlib; Engelking
defines closed and open mappings among the continuous ones
(Section 1.4 of {cite}`Engelking1989`). Embeddings and subspaces are those of
{prf:ref}`def-embedding` and {prf:ref}`def-subspace`.

:::{prf:definition} Homeomorphism
:label: def-homeomorphism

Let $X$ and $Y$ be topological spaces. A *homeomorphism* of $X$ onto $Y$ is a
bijection $f\colon X\to Y$ such that $f$ and its inverse $f^{-1}$ are continuous; the
spaces $X$ and $Y$ are *homeomorphic* if there is a homeomorphism of $X$ onto $Y$
(Section 1.4 of {cite}`Engelking1989`). Equivalently, a homeomorphism is a bijection that
maps the set of open subsets of $X$ onto the set of open subsets of $Y$, an isomorphism
of the topological structures
(Chapter I, §1, no. 1, Definition 3, and §2, no. 1, Theorem 2 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition} Homeomorphisms
:label: prop-homeomorphisms

Let $X$, $Y$ and $Z$ be topological spaces.

1. The identity of $X$ is a homeomorphism; the inverse of a homeomorphism
   $f\colon X\to Y$ is a homeomorphism of $Y$ onto $X$; and the composite of
   homeomorphisms $f\colon X\to Y$ and $g\colon Y\to Z$ is a homeomorphism of $X$ onto
   $Z$. Consequently, being homeomorphic is an equivalence relation
   (Section 1.4 of {cite}`Engelking1989`).
1. Let $f\colon X\to Y$ be a homeomorphism. A set $A\subseteq X$ is open, or closed,
   if and only if $f(A)$ is open, or closed, and a set $B\subseteq Y$ is open, or
   closed, if and only if $f^{-1}(B)$ is open, or closed
   (Chapter I, §1, no. 1 and 4 of {cite}`Bourbaki1989`). For every $A\subseteq X$, $f$ maps
   the closure, the interior and the frontier of $A$ onto the closure, the interior and
   the frontier of $f(A)$, and for every $x\in X$ it maps the neighbourhoods of $x$ onto
   the neighbourhoods of $f(x)$.

:::

:::{prf:proof}
The identity is continuous, the inverse of $f^{-1}$ is $f$, and the composite and the
inverse $f^{-1}\circ g^{-1}$ of $g\circ f$ are continuous
({prf:ref}`prop-continuous-composition`). In the second part, $f(A)=(f^{-1})^{-1}(A)$
and $A=f^{-1}(f(A))$, so continuity of $f^{-1}$ and of $f$ give the statements on open
and closed sets ({prf:ref}`thm-continuity-criteria`). Since $f$ is a bijection that
preserves inclusions, open sets and closed sets in both directions, it maps the
smallest closed set containing $A$ onto the smallest closed set containing $f(A)$ and
the largest open set contained in $A$ onto the largest open set contained in $f(A)$
({prf:ref}`prop-closure` and {prf:ref}`prop-interior`); the frontier is the closure
minus the interior ({prf:ref}`def-interior-closure`), and $f$ maps differences
onto differences. A set $V$ is a neighbourhood of $x$ if and only if it contains an open
set containing $x$, which holds if and only if $f(V)$ contains an open set containing
$f(x)$.
:::

:::{prf:definition} Open map, closed map
:label: def-open-closed-map

Let $X$ and $Y$ be topological spaces. A map $f\colon X\to Y$ is *open* if $f(U)$ is
open in $Y$ for every open set $U\subseteq X$, and *closed* if $f(F)$ is closed in
$Y$ for every closed set $F\subseteq X$
(Chapter I, §5, no. 1, Definition 1 of {cite}`Bourbaki1989`). If $f$ is open, or closed,
then $f(X)$ is open, or closed, in $Y$.
:::

:::{prf:proposition} Composites and restrictions of open and closed maps
:label: prop-open-closed-maps

Let $X$, $Y$ and $Z$ be topological spaces and $f\colon X\to Y$ and $g\colon Y\to Z$
maps.

1. The identity of $X$ is open and closed, and if $f$ and $g$ are open, or closed,
   then $g\circ f$ is open, or closed.
1. If $g\circ f$ is open, or closed, and $f$ is continuous and surjective, then $g$ is
   open, or closed (Chapter I, §5, no. 1, Proposition 1 of {cite}`Bourbaki1989`).
1. If $f$ is open, or closed, and $B\subseteq Y$, then the map from the subspace
   $f^{-1}(B)$ to the subspace $B$ that agrees with $f$ is open, or closed
   (Chapter I, §5, no. 1, Proposition 2 of {cite}`Bourbaki1989`; Proposition 2.1.4 of {cite}`Engelking1989`).
1. If $A\subseteq X$ is open, or closed, the inclusion of the subspace $A$ in $X$ is
   open, or closed (Chapter I, §5, no. 1, Example 1 of {cite}`Bourbaki1989`; Section 2.1 of {cite}`Engelking1989`).
1. If $f$ is a bijection whose inverse is continuous, then $f$ is open and closed
   (Chapter I, §5, no. 1, Example 6 of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
The first part holds because $(g\circ f)(A)=g(f(A))$. For the second, let $A\subseteq Y$
be open, or closed; then $f^{-1}(A)$ is open, or closed
({prf:ref}`thm-continuity-criteria`), and $g(A)=(g\circ f)(f^{-1}(A))$ since $f$ is
surjective. For the third, the open, or closed, sets of $f^{-1}(B)$ are the sets
$C\cap f^{-1}(B)$ with $C$ open, or closed, in $X$
({prf:ref}`prop-subspaces`), and $f(C\cap f^{-1}(B))=f(C)\cap B$ is open, or
closed, in $B$ (Chapter I, §5, no. 1, proof of Proposition 2 of {cite}`Bourbaki1989`). The
fourth part is the third part of {prf:ref}`prop-subspaces`. For the last, $f(A)$
is the inverse image of $A$ under the continuous map $f^{-1}$, so it is open if $A$ is
open and closed if $A$ is closed.
:::

:::{prf:proposition} Criteria for open and closed maps
:label: prop-open-map-criteria

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map.

1. The map $f$ is open if and only if for every $x\in X$ and every neighbourhood $V$
   of $x$, $f(V)$ is a neighbourhood of $f(x)$
   (Chapter I, §5, no. 3, Proposition 5 of {cite}`Bourbaki1989`), and if and only if
   $f(\operatorname{int}(A))\subseteq\operatorname{int}(f(A))$ for every $A\subseteq X$.
1. The map $f$ is closed if and only if $\overline{f(A)}\subseteq f(\overline{A})$ for
   every $A\subseteq X$.
1. If $f$ is continuous, then $f$ is closed if and only if
   $\overline{f(A)}=f(\overline{A})$ for every $A\subseteq X$
   (Exercise 1.4.C of {cite}`Engelking1989`).

:::

:::{prf:proof}
If $f$ is open and $V$ is a neighbourhood of $x$, $V$ contains an open set $U$
containing $x$, and $f(V)$ contains the open set $f(U)$, which contains $f(x)$. If the
condition on neighbourhoods holds and $U$ is open, $U$ is a neighbourhood of each of its
points, so $f(U)$ is a neighbourhood of each of its points and is open
({prf:ref}`prop-neighbourhoods`). If $f$ is open, $f(\operatorname{int}(A))$ is an open
set contained in $f(A)$, hence in its interior; and if the condition on interiors holds
and $U$ is open, $f(U)=f(\operatorname{int}(U))\subseteq\operatorname{int}(f(U))$, so $f(U)$ is open
({prf:ref}`prop-interior`). In the second part, if $f$ is closed, $f(\overline{A})$
is a closed set containing $f(A)$, so it contains $\overline{f(A)}$; if the condition
holds and $F$ is closed, $\overline{f(F)}\subseteq f(F)$, so $f(F)$ is closed
({prf:ref}`prop-closure`). For continuous $f$ the inclusion
$f(\overline{A})\subseteq\overline{f(A)}$ always holds
({prf:ref}`thm-continuity-criteria`), so the condition of the second part is then
the equality of the third.
:::

:::{prf:proposition} Criteria for homeomorphisms
:label: prop-homeomorphism-criteria

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The following are
equivalent:

- (a) $f$ is a homeomorphism of $X$ onto $Y$;
- (b) $f$ is continuous and there is a continuous map $g\colon Y\to X$ with
   $g\circ f=\mathrm{id}_X$ and $f\circ g=\mathrm{id}_Y$;
- (c) $f$ is bijective, continuous and open;
- (d) $f$ is bijective, continuous and closed;
- (e) $f$ is a surjective embedding.

The equivalence of (a) and (b) is (Chapter I, §2, no. 1, Theorem 2 of {cite}`Bourbaki1989`),
and that of (a), (c) and (d) is (Chapter I, §5, no. 1, Example 2 of {cite}`Bourbaki1989`)
and (Proposition 1.4.18 of {cite}`Engelking1989`).
:::

:::{prf:proof}
A map with a two-sided inverse is a bijection whose inverse is that map, so (a) and (b)
are equivalent. A homeomorphism is open and closed
({prf:ref}`prop-homeomorphisms`), so (a) implies (c) and (d). Conversely, if $f$
is a bijection, then $(f^{-1})^{-1}(A)=f(A)$ for every $A\subseteq X$, so $f^{-1}$ is
continuous if and only if $f$ is open, and if and only if $f$ is closed
({prf:ref}`thm-continuity-criteria`); so (c) and (d) imply (a)
(Proposition 1.4.18 of {cite}`Engelking1989`). A homeomorphism is an embedding
({prf:ref}`prop-embeddings`) and surjective. If $f$ is a surjective embedding,
then $f(X)=Y$ carries the topology of $Y$, and the map from $X$ to the subspace
$f(X)$ agreeing with $f$, which is $f$, is a homeomorphism
({prf:ref}`prop-embeddings`).
:::

:::{prf:definition} Open embedding, closed embedding
:label: def-open-closed-embedding

Let $X$ and $Y$ be topological spaces. An embedding $f\colon X\to Y$ is an
*open embedding* if $f(X)$ is open in $Y$, and a *closed embedding* if $f(X)$ is closed
in $Y$. These are the embeddings that are open maps, or closed maps, as Engelking
observes (Section 2.1 of {cite}`Engelking1989`); cf. {prf:ref}`prop-open-closed-embeddings`.
:::

:::{prf:proposition} Open and closed embeddings
:label: prop-open-closed-embeddings

Let $X$, $Y$ and $Z$ be topological spaces and $f\colon X\to Y$ and $g\colon Y\to Z$
maps.

1. The map $f$ is an open embedding if and only if it is an embedding and an open
   map, and a closed embedding if and only if it is an embedding and a closed map
   (Section 2.1 of {cite}`Engelking1989`). It is an open embedding if and only if it is
   continuous, injective and open, and a closed embedding if and only if it is
   continuous, injective and closed.
1. If $A\subseteq X$ is open, or closed, the inclusion of the subspace $A$ in $X$ is
   an open, or closed, embedding.
1. If $f$ and $g$ are open embeddings, or closed embeddings, so is $g\circ f$.

:::

:::{prf:proof}
Let $f$ be an embedding and $f'\colon X\to f(X)$ the homeomorphism agreeing with $f$
({prf:ref}`prop-embeddings`). If $f(X)$ is open, then $f=\iota_{f(X)}\circ f'$ is
a composite of open maps ({prf:ref}`prop-open-closed-maps`
and {prf:ref}`prop-homeomorphisms`); conversely, an open map has open image. The same
argument applies to closed embeddings. If $f$ is continuous, injective and open, then
$f'$ is a continuous bijection ({prf:ref}`prop-subspace-maps`), and it is open by the third part of
{prf:ref}`prop-open-closed-maps` with $B=f(X)$; so $f'$ is a homeomorphism
({prf:ref}`prop-homeomorphism-criteria`) and $f=\iota_{f(X)}\circ f'$ is an
embedding ({prf:ref}`prop-embeddings`) with open image; the closed case is the
same. Conversely, an open, or closed, embedding is continuous and injective, as an
embedding, and open, or closed, by what was shown first. The second part follows from the first and from
{prf:ref}`prop-embeddings` and {prf:ref}`prop-open-closed-maps`, and the third from
the first and from the composition of embeddings and of open, or closed, maps.
:::

% formalisation-note

The statements of this entry are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Basic.lean` and
`Defs/Induced.lean` (by Johannes Hölzl, Mario Carneiro and Jeremy Avigad),
`Constructions.lean` and `Maps/Basic.lean` (by Johannes Hölzl, Mario
Carneiro and Patrick Massot), `Homeomorph/Defs.lean` and
`Homeomorph/Lemmas.lean` (by Johannes Hölzl, Patrick Massot, Sébastien Gouëzel,
Zhouhang Zhou and Reid Barton) and `LocalAtTarget.lean` (by Andrew Yang).
Mathlib has both bundled homeomorphisms, structures `Homeomorph X Y` that hold a
bijection, its inverse and the continuity of both, and the predicate
`IsHomeomorph f` on a map, which asks that $f$ be continuous, open and
bijective; {prf:ref}`prop-homeomorphism-criteria` relates them. As here, open
and closed maps need not be continuous.
