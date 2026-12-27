(sec-local-homeomorphisms)=
# Partial homeomorphisms and local homeomorphisms

An open partial homeomorphism from $X$ to $Y$ is a homeomorphism of an open subspace of $X$ onto
an open subspace of $Y$. These maps can be inverted, restricted, and composed, and they are the
charts and the changes of charts of the theory of manifolds; the open partial homeomorphisms of
one space also give rise to groupoids of germs. A local homeomorphism is a map that coincides
near every point with an open partial homeomorphism. Local homeomorphisms are continuous and
open, and the images of their sections over open sets form a base of the topology of their
domain ({prf:ref}`prop-local-homeomorphism-sections`).

:::{prf:definition} Partial homeomorphism
:label: def-partial-homeomorphism

Let $X$, $Y$, and $Z$ be topological spaces. A *partial homeomorphism* from $X$ to $Y$ is a
homeomorphism $e\colon U\to V$ of a subspace $U$ of $X$ onto a subspace $V$ of $Y$. The set $U$
is the *source* and $V$ the *target* of $e$. It is an *open partial
homeomorphism* if $U$ is open in $X$ and $V$ is open in $Y$. For $X=Y$,
the open partial homeomorphisms are elsewhere called partial homeomorphisms.

Let $e\colon U\to V$ be an open partial homeomorphism from $X$ to $Y$ and $e'\colon U'\to V'$ an
open partial homeomorphism from $Y$ to $Z$.

1. The *inverse* of $e$ is the map $e^{-1}\colon V\to U$.
1. For an open set $W\subseteq X$, the *restriction* of $e$ to $W$ is the map
   $e|_W\colon U\cap W\to e(U\cap W)$ that agrees with $e$.
1. The *composite* $e'\circ e$ is the map $x\mapsto e'(e(x))$ from $e^{-1}(V\cap U')$ to
   $e'(V\cap U')$.

:::

:::{prf:proposition} Inverse, restriction, and composite
:label: prop-partial-homeomorphism-operations

Let $X$, $Y$, $Z$, and $T$ be topological spaces, and let $e\colon U\to V$, $e'\colon U'\to V'$, and
$e''\colon U''\to V''$ be open partial homeomorphisms from $X$ to $Y$, from $Y$ to $Z$, and from
$Z$ to $T$.

1. For every $A\subseteq U$, $e$ induces a homeomorphism of the subspace $A$ of $X$ onto the
   subspace $e(A)$ of $Y$.
1. The inverse $e^{-1}$ is an open partial homeomorphism from $Y$ to $X$, the restriction
   $e|_W$ to an open set $W\subseteq X$ is an open partial homeomorphism from $X$ to $Y$, and
   $e'\circ e$ is an open partial homeomorphism from $X$ to $Z$.
1. One has $(e^{-1})^{-1}=e$, $(e'\circ e)^{-1}=e^{-1}\circ e'^{-1}$, and
   $e''\circ(e'\circ e)=(e''\circ e')\circ e$. Moreover $e^{-1}\circ e=\mathrm{id}_U$ and
   $e\circ e^{-1}=\mathrm{id}_V$, and $(e'\circ e)|_W=e'\circ e|_W$ for every open set
   $W\subseteq X$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-subspaces`, the topology of $A$ as a subspace of $X$ is its
topology as a subspace of $U$, and the same holds for $e(A)$, $Y$, and $V$. The restriction of
the homeomorphism $e$ to $A$ is an embedding of $A$ in $V$, so it is a homeomorphism onto the
subspace $e(A)$ ({prf:ref}`prop-embeddings`).

(2) The inverse of a homeomorphism is a homeomorphism. The set $U\cap W$ is open in $X$, and
$e(U\cap W)$ is open in $V$, hence in $Y$ ({prf:ref}`prop-subspaces`); so $e|_W$ is an
open partial homeomorphism by (1). The set $V\cap U'$ is open in $Y$, so by what has been
proved $e$ induces a homeomorphism of the open set $e^{-1}(V\cap U')$ onto $V\cap U'$, and $e'$
one of $V\cap U'$ onto the open set $e'(V\cap U')$. The map $e'\circ e$ is the composite of the
two, a homeomorphism by {prf:ref}`prop-homeomorphisms`.

(3) In each equality both sides agree at the points where they are defined, so it is enough to
compare the sources. The first equality is clear. The source of $(e'\circ e)^{-1}$ is
$e'(V\cap U')$, which is the set of the $z\in V'$ with $e'^{-1}(z)\in V$, the source of
$e^{-1}\circ e'^{-1}$. The source of both triple composites is the set of the $x\in U$ with
$e(x)\in U'$ and $e'(e(x))\in U''$. The source of $e^{-1}\circ e$ is $e^{-1}(V)=U$, and that of
$e\circ e^{-1}$ is $V$. The source of $(e'\circ e)|_W$ and of $e'\circ e|_W$ is the set of the
$x\in U\cap W$ with $e(x)\in U'$.
:::

:::{prf:proposition} Local properties
:label: prop-partial-homeomorphism-neighbourhoods

Let $X$, $Y$, and $Z$ be topological spaces and $e\colon U\to V$ an open partial homeomorphism
from $X$ to $Y$.

1. A set $A\subseteq U$ is open in $X$ if and only if $e(A)$ is open in $Y$.
1. Let $x\in U$. A set $N\subseteq X$ is a neighbourhood of $x$ if and only if $e(N\cap U)$ is
   a neighbourhood of $e(x)$.
1. For every $B\subseteq Y$, the points $x\in U$ with $e(x)\in\operatorname{int}(B)$, with
   $e(x)\in\overline{B}$, and with $e(x)\in\partial B$ are respectively the points of $U$ in the
   interior, in the closure, and in the frontier of $\{x\in U:e(x)\in B\}$ in $X$.
1. Let $f\colon Y\to Z$ be a map and $y\in V$. Then $f$ is continuous at $y$ if and only if
   the map $f\circ e\colon U\to Z$ is continuous at $e^{-1}(y)$.
1. Let $g\colon Z\to X$ be a map and $z\in Z$ a point such that $g^{-1}(U)$ is a neighbourhood
   of $z$. Then $g$ is continuous at $z$ if and only if the map
   $e\circ g\colon g^{-1}(U)\to Y$ is continuous at $z$.

:::

:::{prf:proof}
(1) Since $U$ and $V$ are open, a subset of $U$ is open in $X$ if and only if it is open in $U$,
and a subset of $V$ is open in $Y$ if and only if it is open in $V$
({prf:ref}`prop-subspaces`). The homeomorphism $e$ maps the open sets of $U$ onto those
of $V$ ({prf:ref}`prop-homeomorphisms`).

(2) The set $N$ is a neighbourhood of $x$ if and only if there is an open set $A$ of $X$ with
$x\in A\subseteq N\cap U$, and (1) applies.

(3) Let $x\in U$ and $B'=\{x'\in U:e(x')\in B\}$. Since $e(B')=B\cap V$ and $V$ is a
neighbourhood of $e(x)$, (2) shows that $B'$ is a neighbourhood of $x$ if and only if $B$ is
one of $e(x)$; this is the assertion on interiors. The same applies to $Y\setminus B$, for which
the set is $U\setminus B'$. The point $x$ belongs to the closure of $B'$ if and only if
$X\setminus B'$, or equivalently $U\setminus B'$, is not a neighbourhood of $x$; this holds if and
only if $Y\setminus B$ is not a neighbourhood of $e(x)$, that is, $e(x)\in\overline{B}$. The
frontier of a set consists of the points of its closure that are not in its interior.

(4) The set $V$ is a neighbourhood of $y$, so $f$ is continuous at $y$ if and only if $f|_V$ is
({prf:ref}`prop-relative-continuity`). Now $f\circ e=f|_V\circ e$ and
$f|_V=(f\circ e)\circ e^{-1}$, where $e$ and $e^{-1}$ are continuous.

(5) Since $g^{-1}(U)$ is a neighbourhood of $z$, $g$ is continuous at $z$ if and only if its
restriction $g'\colon g^{-1}(U)\to U$ is
({prf:ref}`prop-relative-continuity` and {prf:ref}`prop-subspaces`). As $e\circ g=e\circ g'$
and $g'=e^{-1}\circ(e\circ g')$, the assertion follows.
:::

:::{prf:proposition} Open partial homeomorphisms and open embeddings
:label: prop-partial-homeomorphism-embeddings

Let $X$ and $Y$ be topological spaces.

1. If $e\colon U\to V$ is an open partial homeomorphism from $X$ to $Y$, the map $x\mapsto e(x)$
   from the subspace $U$ to $Y$ is an open embedding.
1. If $U\subseteq X$ is open and $f\colon U\to Y$ is a continuous injective open map, then
   $f(U)$ is open in $Y$ and $f$ is an open partial homeomorphism from $X$ to $Y$ with source $U$
   and target $f(U)$. In particular, every open embedding $f\colon X\to Y$ is an open partial
   homeomorphism with source $X$ and target $f(X)$.
1. The homeomorphisms of $X$ onto $Y$ are the open partial homeomorphisms from $X$ to $Y$ with
   source $X$ and target $Y$.

:::

:::{prf:proof}
(1) The map is the composite of the homeomorphism $e$ and the inclusion of $V$ in $Y$, so it is
an embedding, and its image $V$ is open. (2) The map $f$ is an open embedding by
{prf:ref}`prop-open-closed-embeddings`, so it is a homeomorphism of $U$ onto the open
subspace $f(U)$ ({prf:ref}`prop-embeddings`). (3) This is clear from the definitions.
:::

:::{prf:proposition} Products and disjoint unions
:label: prop-partial-homeomorphism-products

Let $X$, $X'$, $Y$, and $Y'$ be topological spaces.

1. If $e\colon U\to V$ and $e'\colon U'\to V'$ are open partial homeomorphisms from $X$ to $Y$ and
   from $X'$ to $Y'$, then $(x,x')\mapsto(e(x),e'(x'))$ is an open partial homeomorphism from
   $X\times X'$ to $Y\times Y'$ with source $U\times U'$ and target $V\times V'$. More generally,
   if $I$ is a finite set and $e_i\colon U_i\to V_i$ is an open partial homeomorphism from a space
   $X_i$ to a space $Y_i$ for every $i\in I$, then $(x_i)_i\mapsto(e_i(x_i))_i$ is an open partial
   homeomorphism from $\prod_iX_i$ to $\prod_iY_i$ with source $\prod_iU_i$ and target
   $\prod_iV_i$.
1. Let $e\colon U\to V$ and $e'\colon U'\to V'$ be open partial homeomorphisms from $X$ to $Y$
   with $U\cap U'=\emptyset$ and $V\cap V'=\emptyset$. The map from $U\cup U'$ to $V\cup V'$ that
   agrees with $e$ on $U$ and with $e'$ on $U'$ is an open partial homeomorphism from $X$ to $Y$.

:::

:::{prf:proof}
(1) Let $I$ be finite; the case of two factors is the same. The sets $\prod_iU_i$ and $\prod_iV_i$
are open ({prf:ref}`prop-product-topology`), and their topologies as subspaces are the
product topologies ({prf:ref}`prop-product-subspaces`). The map is a bijection between
them with inverse $(y_i)_i\mapsto(e_i^{-1}(y_i))_i$, and both maps are continuous by
{prf:ref}`prop-product-continuity`.

(2) The map is a bijection of $U\cup U'$ onto $V\cup V'$. It is continuous on each of the open sets
$U$ and $U'$, so it is continuous ({prf:ref}`prop-pasting` and {prf:ref}`prop-subspace-maps`).
Its inverse agrees with $e^{-1}$ on $V$ and with $e'^{-1}$ on $V'$ and is continuous for the same
reason. The sets $U\cup U'$ and $V\cup V'$ are open.
:::

:::{prf:definition} Local homeomorphism
:label: def-local-homeomorphism

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The map $f$ is a *local
homeomorphism at* $x\in X$ if there is an open set $U\ni x$ of $X$ such that $f(U)$ is open in $Y$
and $f$ induces a homeomorphism of the subspace $U$ onto the subspace $f(U)$. It is a *local
homeomorphism on* a set $A\subseteq X$ if it is one at every point of $A$, and a *local
homeomorphism* if it is one at every point of $X$. It is equivalent to ask that $U$ be a neighbourhood of $x$ and $f(U)$ a
neighbourhood of $f(x)$,
since $U$ can then be replaced by its subset
$\{z\in\operatorname{int}(U):f(z)\in\operatorname{int}(f(U))\}$.
:::

:::{prf:proposition} Local homeomorphisms
:label: prop-local-homeomorphisms

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map.

1. The map $f$ is a local homeomorphism if and only if every $x\in X$ has a neighbourhood $N$
   such that the restriction $f|_N\colon N\to Y$ is an open embedding.
1. If $f$ is a local homeomorphism, it is continuous and open. Moreover, for
   every $x\in X$, a set $W\subseteq Y$ is a neighbourhood of $f(x)$ if and only if $f^{-1}(W)$ is
   a neighbourhood of $x$.
1. Every open embedding is a local homeomorphism, in particular every homeomorphism and the
   inclusion of every open subspace.
1. An injective local homeomorphism is an open embedding, and a bijective local homeomorphism
   is a homeomorphism.

:::

:::{prf:proof}
(1) If $f$ induces a homeomorphism of an open set $U\ni x$ onto an open set $f(U)$, then $f|_U$ is
an open embedding by {prf:ref}`prop-partial-homeomorphism-embeddings`. Conversely, let $N$
be a neighbourhood of $x$ such that $f|_N$ is an open embedding, and let $U$ be the interior of
$N$. The inclusion of $U$ in $N$ is an open embedding, so $f|_U$ is one, and it is an open partial
homeomorphism from $X$ to $Y$ with source $U$ by
{prf:ref}`prop-partial-homeomorphism-embeddings`.

(2) By (1), $f$ is continuous on the sets of an open cover of $X$, so it is continuous
({prf:ref}`prop-pasting`). Let $x\in X$, let $V$ be a neighbourhood of $x$, and let
$U\ni x$ be an open set such that $f|_U$ is an open embedding. The set
$U\cap\operatorname{int}(V)$ is open in $U$, so $f(U\cap\operatorname{int}(V))$ is an open set that
contains $f(x)$ and is contained in $f(V)$. So $f(V)$ is a neighbourhood of $f(x)$, and $f$ is open
by {prf:ref}`prop-open-map-criteria`. If $f^{-1}(W)$ is a neighbourhood of $x$, then
$W\supseteq f(f^{-1}(W))$ is one of $f(x)$; the converse is the continuity of $f$ at $x$.

(3) If $f$ is an open embedding, (1) applies with $N=X$.

(4) An injective local homeomorphism is continuous, injective, and open by (2), so it is an open
embedding ({prf:ref}`prop-open-closed-embeddings`). If it is bijective, it is a
homeomorphism ({prf:ref}`prop-homeomorphism-criteria`).
:::

:::{prf:proposition} Composites of local homeomorphisms
:label: prop-local-homeomorphism-composition

Let $X$, $Y$, and $Z$ be topological spaces and $f\colon X\to Y$ and $g\colon Y\to Z$ maps.

1. If $f$ and $g$ are local homeomorphisms, so is $g\circ f$.
1. If $g\circ f$ and $g$ are local homeomorphisms and $f$ is continuous, then $f$ is a local
   homeomorphism.
1. If $g\circ f$ and $f$ are local homeomorphisms and $f$ is surjective, then $g$ is a local
   homeomorphism.
1. If $g$ is a local homeomorphism, $f$ is continuous, and $g\circ f$ is an open embedding, then
   $f$ is an open embedding.

:::

:::{prf:proof}
A map $h$ is a local homeomorphism at $x$ if and only if it agrees on the source of $e$ with $e$,
for some open partial homeomorphism $e$ whose source contains $x$.

(1) Let $x\in X$, and let $f$ agree with $d$ on the source of $d$, which contains $x$, and $g$ with
$e$ on the source of $e$, which contains $f(x)$. Then $g\circ f$ agrees with $e\circ d$ on the
source of $e\circ d$, which contains $x$, and $e\circ d$ is an open partial homeomorphism by
{prf:ref}`prop-partial-homeomorphism-operations`.

(2) Let $x\in X$, and let $g\circ f$ agree with $c$ on the source $U\ni x$ of $c$, and $g$ with $e$
on the source $W\ni f(x)$ of $e$. The set $U'=U\cap f^{-1}(W)$ is open and contains $x$. For
$z\in U'$ one has $c(z)=g(f(z))=e(f(z))$, so $f(z)=e^{-1}(c(z))$. So $f$ agrees on $U'$ with the
restriction of $e^{-1}\circ c$ to $U'$, whose source is $U'$.

(3) Let $y\in Y$ and choose $x$ with $f(x)=y$. Let $g\circ f$ agree with $c$ on the source of $c$ and
$f$ with $d$ on the source of $d$, both sources containing $x$. The source of $c\circ d^{-1}$
consists of the points $y'=d(z)=f(z)$ with $z$ in both sources, and there
$c(d^{-1}(y'))=g(f(z))=g(y')$. So $g$ agrees with $c\circ d^{-1}$ on its source, which contains $y$.

(4) By {prf:ref}`prop-local-homeomorphisms`, $g\circ f$ is a local homeomorphism, so $f$ is
one by (2). It is injective, since $g\circ f$ is, and so it is an open embedding by
{prf:ref}`prop-local-homeomorphisms`.
:::

:::{prf:proposition} Local homeomorphisms and discrete spaces
:label: prop-local-homeomorphism-discrete

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a local homeomorphism. Then $X$ is
discrete if and only if the subspace $f(X)$ of $Y$ is discrete. In particular, $X$ is discrete if
$Y$ is, and if $f$ is surjective, $X$ is discrete if and only if $Y$ is.
:::

:::{prf:proof}
The set $f(X)$ is open in $Y$ ({prf:ref}`prop-local-homeomorphisms`), so the subspace
$f(X)$ is discrete if and only if $\{f(x)\}$ is open in $Y$ for every $x\in X$
({prf:ref}`prop-discrete-indiscrete` and {prf:ref}`prop-subspaces`). If this holds and $x\in X$,
let $U\ni x$ be an open set on which $f$ is injective; then $\{x\}=U\cap f^{-1}(\{f(x)\})$ is open.
So $X$ is discrete. Conversely, if $\{x\}$ is open in $X$, then $\{f(x)\}$ is open in $Y$, because
$f$ is open. Subspaces of discrete spaces are discrete.
:::

:::{prf:proposition} Sections of local homeomorphisms
:label: prop-local-homeomorphism-sections

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a local homeomorphism. For an open set
$V\subseteq Y$, a *section* of $f$ over $V$ is a continuous map $s\colon V\to X$ with
$f(s(y))=y$ for every $y\in V$.

1. Every section of $f$ over an open set $V$ is an open embedding of $V$ in $X$.
1. The sets $s(V)$, where $V$ runs through the open subsets of $Y$ and $s$ through the sections
   of $f$ over $V$, form a base of the topology of $X$.

:::

:::{prf:proof}
(1) The map $f\circ s$ is the inclusion of $V$ in $Y$, an open embedding. By
{prf:ref}`prop-local-homeomorphism-composition`, $s$ is an open embedding.

(2) The sets $s(V)$ are open by (1). Let $W\subseteq X$ be open and $x\in W$. There is an open set
$U\ni x$ such that $f$ induces a homeomorphism of $U$ onto an open set of $Y$. By
{prf:ref}`prop-partial-homeomorphism-operations`, $f$ induces a homeomorphism $e$ of
$U\cap W$ onto an open set $V$ of $Y$. The map $s=e^{-1}\colon V\to X$ is a section of $f$ over
$V$ with $x\in s(V)=U\cap W\subseteq W$. By {prf:ref}`prop-topological-basis` the sets
$s(V)$ form a base.
:::

% history

Transformations that are defined only locally, with their inverses and composites, belong to the
theory of the infinite groups of Lie and Cartan. A set of homeomorphisms between open sets that
is closed under the operations of {prf:ref}`prop-partial-homeomorphism-operations` and under
patching is called a pseudogroup, a word that has been traced to the tract of Veblen and
Whitehead of 1932, which founds differential geometry on axioms for the changes of coordinates
{cite:p}`VeblenWhitehead1932`. In 1958 Haefliger connected pseudogroups with topological
groupoids, in the study of foliations {cite:p}`Haefliger1958`. Renault recalls how the open
partial homeomorphisms of a space give groupoids of germs, and uses these groupoids to describe
Cartan subalgebras of C*-algebras (pp. 35–36 of {cite}`Renault2008`).

Local homeomorphisms between general spaces were studied by Baer and Levi in 1932, as the maps
that are topological in the small; they considered the number of sheets and the relation to
discontinuous groups {cite:p}`BaerLevi1932`. Such maps became a basic notion of the theory of
sheaves around 1950, when Cartan's seminar described the sheaves on a space by the étalé spaces,
which are spaces with a local homeomorphism to the given one. The topology of an étalé space has
the images of the sections as a base, as in {prf:ref}`prop-local-homeomorphism-sections`.
Godement's book of 1958 made this description standard {cite:p}`Godement1958`; the early history
of sheaves is told by Gray {cite:p}`Gray1979`.

In the textbooks used here, local homeomorphisms are the subject of exercises: Willard (Problem
9K of {cite}`Willard1970`), Engelking (Exercise 4.4.D of {cite}`Engelking1989`), and Bourbaki
(Chapter I, §11, Exercise 25 of {cite}`Bourbaki1989`), who asks for a neighbourhood $U$ of $x$
whose image is a neighbourhood of $f(x)$. The definition of open partial homeomorphisms with
source and target, and the choice of the results on them, follow Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files of the folder
`Topology/OpenPartialHomeomorph`, by Sébastien Gouëzel, and in
`Topology/IsLocalHomeomorph.lean`, by Thomas Browning.
