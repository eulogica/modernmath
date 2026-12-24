(sec-exponential-law)=
# The exponential law

A map $f\colon X\times Y\to Z$ is the same thing as a map that sends each point $x\in X$ to a map $Y\to Z$. If $f$ is
continuous, the second map is continuous for the compact-open topology on $C(Y,Z)$, and the converse holds if $Y$ is
locally compact ({prf:ref}`thm-compact-open-curry`). This correspondence is the subject of the page. It gives the
continuity of the evaluation map ({prf:ref}`prop-compact-open-evaluation`) and of composition
({prf:ref}`prop-compact-open-composition`). Under suitable conditions it is a homeomorphism of $C_c(X\times Y,Z)$
onto $C_c(X,C_c(Y,Z))$ ({prf:ref}`thm-exponential-law`). It also shows that the product of a quotient map with the
identity map of a locally compact space is a quotient map ({prf:ref}`thm-quotient-map-product`).

The notation $C_c(X,Y)$ and $M(K,U)$ is that of {prf:ref}`def-compact-open-topology`. Locally compact spaces need
not be Hausdorff spaces.

:::{prf:definition} Curried map, evaluation map
:label: def-curried-map

Let $X$, $Y$, and $Z$ be topological spaces.

1. Let $f\colon X\times Y\to Z$ be a continuous map. The *curried map* of $f$ is the map
   $\Lambda(f)\colon X\to C(Y,Z)$ with $\Lambda(f)(x)(y)=f(x,y)$. The map $\Lambda$ is the *exponential map*.
1. Let $g\colon X\to C(Y,Z)$ be a map. The *uncurried map* of $g$ is the map $X\times Y\to Z$,
   $(x,y)\mapsto g(x)(y)$.
1. The *evaluation map* is the map $C(X,Y)\times X\to Y$, $(f,x)\mapsto f(x)$. The *coevaluation map* is the
   map $X\to C(Y,X\times Y)$ that sends $x$ to the map $y\mapsto(x,y)$.

:::

The maps $y\mapsto f(x,y)$ in (1) are continuous by {prf:ref}`prop-product-sections`. The evaluation map is the
uncurried map of the identity map of $C(X,Y)$, and the coevaluation map is the curried map of the identity map of
$X\times Y$.

:::{prf:lemma} Compact neighbourhoods with small image
:label: lem-compact-neighbourhood-maps

Let $X$ and $Y$ be topological spaces. Let $X$ be locally compact, or let $X$ be weakly locally compact and $Y$ an $R_1$
space. Let $f\colon X\to Y$ be a continuous map, $K\subseteq X$ a compact set, and $U\subseteq Y$ an open set with
$f(K)\subseteq U$. Then there is a compact set $L\subseteq X$ whose interior contains $K$ with $f(L)\subseteq U$.
:::

:::{prf:proof}
It suffices to find for every $x\in K$ a compact neighbourhood $L_x$ of $x$ with $f(L_x)\subseteq U$. Then $K$ is
contained in the union of the interiors of finitely many of the sets $L_x$, and the union of these sets $L_x$ has the
required properties. If $X$ is locally compact, $f^{-1}(U)$ contains a compact neighbourhood of $x$. In the second case
let $C$ be a compact neighbourhood of $x$. The subspace $f(C)$ of $Y$ is a compact $R_1$ space ({prf:ref}`prop-compact-sets`
and {prf:ref}`prop-hausdorff-permanence`), so it is regular ({prf:ref}`prop-locally-compact-r1`). So the neighbourhood
$f(C)\cap U$ of $f(x)$ in $f(C)$ contains a neighbourhood $N$ of $f(x)$ that is closed in $f(C)$
({prf:ref}`thm-regular-criteria`). The set $L_x=C\cap f^{-1}(N)$ is closed in $C$, so it is compact, and it is a
neighbourhood of $x$ with $f(L_x)\subseteq U$.
:::

:::{prf:theorem} Continuity of curried maps
:label: thm-compact-open-curry

Let $X$, $Y$, and $Z$ be topological spaces.

1. If $f\colon X\times Y\to Z$ is continuous, the curried map $\Lambda(f)\colon X\to C_c(Y,Z)$ is continuous. In
   particular the coevaluation map $X\to C_c(Y,X\times Y)$ is continuous, and so is the map $X\to C_c(Y,X)$ that sends $x$
   to the constant map with value $x$.
1. Let $Y$ be locally compact, or let $Y$ be weakly locally compact and $Z$ an $R_1$ space. A map
   $g\colon X\to C_c(Y,Z)$ is continuous if and only if the uncurried map $X\times Y\to Z$ is continuous. So $\Lambda$ is a
   bijection of $C(X\times Y,Z)$ onto $C(X,C_c(Y,Z))$.

:::

:::{prf:proof}
(1) Let $K\subseteq Y$ be compact, $U\subseteq Z$ open, and $x_0\in X$ a point with $\Lambda(f)(x_0)\in M(K,U)$. Then
$\{x_0\}\times K\subseteq f^{-1}(U)$, so there is a neighbourhood $N$ of $x_0$ with $N\times K\subseteq f^{-1}(U)$
({prf:ref}`thm-tube-lemma`). So $\Lambda(f)(x)\in M(K,U)$ for all $x\in N$. The inverse image of $M(K,U)$ is therefore
open, and $\Lambda(f)$ is continuous. The coevaluation map is the curried map of the identity map, and the last map is the
curried map of the projection $X\times Y\to X$.

(2) If the uncurried map $f$ is continuous, then $g=\Lambda(f)$ is continuous by (1). Let $g$ be continuous, let
$(x_0,y_0)\in X\times Y$, and let $U$ be an open neighbourhood of $g(x_0)(y_0)$. By
{prf:ref}`lem-compact-neighbourhood-maps`, applied to $g(x_0)$ and the set $\{y_0\}$, there is a compact neighbourhood
$L$ of $y_0$ with $g(x_0)\in M(L,U)$. The set $N$ of the points $x\in X$ with $g(x)\in M(L,U)$ is a neighbourhood of
$x_0$, and the uncurried map sends $N\times L$ into $U$. So it is continuous. The map $\Lambda$ is injective, and by the
first claim it is surjective.
:::

:::{prf:proposition} Evaluation map
:label: prop-compact-open-evaluation

Let $X$ and $Y$ be topological spaces and $H\subseteq C(X,Y)$.

1. Every topology on $H$ for which the evaluation map $H\times X\to Y$ is continuous is finer than the topology
   induced by the compact-open topology.
1. If $X$ is locally compact, or if $X$ is weakly locally compact and $Y$ is an $R_1$ space, the evaluation map
   $C_c(X,Y)\times X\to Y$ is continuous. So the topology induced on $H$ by the compact-open topology is the coarsest
   topology for which the evaluation map $H\times X\to Y$ is continuous.
1. Let $X$ be a Tychonoff space. The evaluation map $C_c(X,\mathbb{R})\times X\to\mathbb{R}$ is continuous if and only
   if $X$ is locally compact.

:::

:::{prf:proof}
(1) Let $H$ carry such a topology. By {prf:ref}`thm-compact-open-curry`(1) the curried map of the evaluation map is
continuous. This is the inclusion $H\to C_c(X,Y)$.

(2) The evaluation map is the uncurried map of the identity map of $C_c(X,Y)$, so it is continuous by
{prf:ref}`thm-compact-open-curry`(2). Its restriction to $H\times X$ is continuous, and the second claim follows
from (1).

(3) If $X$ is locally compact, the map is continuous by (2). Let the map be continuous, and let $x_0\in X$. By
{prf:ref}`thm-compact-open-compact-convergence` there are a neighbourhood $N$ of $x_0$, a compact set $K\subseteq X$, and
$\varepsilon>0$ such that $|f(x)|<1$ for all $x\in N$ and all $f\in C(X,\mathbb{R})$ with $|f(y)|<\varepsilon$ for all
$y\in K$. Suppose that there is a point $x\in N\setminus K$. The set $K$ is closed
({prf:ref}`thm-compact-sets-hausdorff`), so there is a continuous function $f\colon X\to[0,1]$ with $f(x)=1$ and
$f(y)=0$ for all $y\in K$. This is a contradiction. So $N\subseteq K$, and $K$ is a compact neighbourhood of $x_0$. So $X$
is a weakly locally compact Hausdorff space, and it is locally compact ({prf:ref}`prop-locally-compact-r1`).
:::

If $Y$ is a uniform space and $X$ is weakly locally compact, the continuity of the evaluation map is also a case of
{prf:ref}`prop-evaluation-continuity`.

:::{prf:proposition} Continuity of composition
:label: prop-compact-open-composition

Let $X$, $Y$, and $Z$ be topological spaces. Let $Y$ be locally compact, or let $Y$ be weakly locally compact and $Z$ an
$R_1$ space. Then the map
$$
C_c(X,Y)\times C_c(Y,Z)\to C_c(X,Z),\qquad(f,g)\mapsto g\circ f,
$$
is continuous.
:::

:::{prf:proof}
Let $K\subseteq X$ be compact, $U\subseteq Z$ open, and $g_0\circ f_0\in M(K,U)$. The set $f_0(K)$ is compact, and
$g_0(f_0(K))\subseteq U$. By {prf:ref}`lem-compact-neighbourhood-maps` there is a compact set $L\subseteq Y$ whose
interior $L^\circ$ contains $f_0(K)$ with $g_0(L)\subseteq U$. Then $f_0\in M(K,L^\circ)$ and $g_0\in M(L,U)$. If
$f\in M(K,L^\circ)$ and $g\in M(L,U)$, then $g(f(K))\subseteq g(L)\subseteq U$. So the inverse image of $M(K,U)$ is a
neighbourhood of $(f_0,g_0)$.
:::

:::{prf:theorem} Exponential law
:label: thm-exponential-law

Let $X$, $Y$, and $Z$ be topological spaces. The exponential map
$$
\Lambda\colon C_c(X\times Y,Z)\to C_c(X,C_c(Y,Z)),\qquad\Lambda(f)(x)(y)=f(x,y),
$$
has the following properties.

1. If $X$ and $Y$ are $R_1$ spaces, for example Hausdorff spaces, then $\Lambda$ is an embedding.
1. Let $X$ and $Y$ be $R_1$ spaces. If $Y$ is weakly locally compact, or if $X\times Y$ is compactly coherent, then
   $\Lambda$ is a homeomorphism. In particular $\Lambda$ is a homeomorphism if $X$ and $Y$ are first countable Hausdorff
   spaces.
1. If $X$ and $Y$ are locally compact, then $\Lambda$ is a homeomorphism.

:::

:::{prf:proof}
By {prf:ref}`thm-compact-open-curry`(1) the values of $\Lambda$ are continuous maps, and $\Lambda$ is injective.

(1) Let $\mathfrak{K}$ be the set of the sets $J\times K$ with $J\subseteq X$ and $K\subseteq Y$ compact. These sets are
compact ({prf:ref}`thm-tychonoff`). We show that $\mathfrak{K}$ has the property in
{prf:ref}`prop-compact-open-subbase`(2). Let $L\subseteq X\times Y$ be compact and $W\supseteq L$ open. The
projections $A\subseteq X$ and $B\subseteq Y$ of $L$ are compact $R_1$ spaces, so they are locally compact
({prf:ref}`prop-locally-compact-r1`). For $(x,y)\in L$ there are open sets $P\ni x$ and $Q\ni y$ with
$P\times Q\subseteq W$, a compact neighbourhood $J\subseteq P$ of $x$ in $A$, and a compact neighbourhood $K\subseteq Q$ of
$y$ in $B$. So $J\times K$ is a neighbourhood of $(x,y)$ in $A\times B$ that is contained in $W$. Since
$L\subseteq A\times B$ is compact, finitely many of these sets cover $L$.

The space $X\times Y$ is an $R_1$ space ({prf:ref}`prop-hausdorff-permanence`). So the sets $M(J\times K,U)$ with
$J$ and $K$ compact and $U\subseteq Z$ open form a subbase of $C_c(X\times Y,Z)$. The sets $M(K,U)$ form a subbase of
$C_c(Y,Z)$, and $X$ is an $R_1$ space, so by the same proposition the sets $M(J,M(K,U))$ form a subbase of
$C_c(X,C_c(Y,Z))$. Since $\Lambda^{-1}(M(J,M(K,U)))=M(J\times K,U)$, the map $\Lambda$ is inducing, and it is injective.

(2) By (1) it suffices to show that $\Lambda$ is surjective ({prf:ref}`prop-homeomorphism-criteria`). If $Y$ is
weakly locally compact, it is locally compact ({prf:ref}`prop-locally-compact-r1`), and the claim is
{prf:ref}`thm-compact-open-curry`(2). Let $X\times Y$ be compactly coherent, let $g\in C(X,C_c(Y,Z))$, and let $f$ be
the uncurried map of $g$. Let $L\subseteq X\times Y$ be compact, and let $B\subseteq Y$ be the projection of $L$. The
subspace $B$ is locally compact, as in (1). The map $X\to C_c(B,Z)$, $x\mapsto g(x)|_B$, is continuous
({prf:ref}`prop-compact-open-maps`(2)). By {prf:ref}`thm-compact-open-curry`(2) the restriction of $f$ to
$X\times B$ is continuous. So $f$ is continuous on every compact subset of $X\times Y$, and it is continuous
({prf:ref}`prop-compactly-coherent-criteria`). If $X$ and $Y$ are first countable, then so is $X\times Y$
({prf:ref}`prop-first-countable`), and $X\times Y$ is compactly coherent
({prf:ref}`thm-compactly-coherent-examples`).

(3) By {prf:ref}`thm-compact-open-curry`(2) the map $\Lambda$ is bijective. The space $X\times Y$ is locally compact
({prf:ref}`prop-locally-compact-constructions`). So the map
$$
C_c(X\times Y,Z)\times X\times Y\to Z,\qquad(f,x,y)\mapsto f(x,y),
$$
is continuous ({prf:ref}`prop-compact-open-evaluation`). By {prf:ref}`thm-compact-open-curry`(1) the map
$C_c(X\times Y,Z)\times X\to C_c(Y,Z)$, $(f,x)\mapsto\Lambda(f)(x)$, is continuous, and by the same theorem $\Lambda$ is
continuous. The map
$$
C_c(X,C_c(Y,Z))\times X\times Y\to Z,\qquad(g,x,y)\mapsto g(x)(y),
$$
is continuous, because it is the composite of the evaluation maps of $C_c(X,C_c(Y,Z))$ and of $C_c(Y,Z)$. By
{prf:ref}`thm-compact-open-curry`(1) the inverse of $\Lambda$ is continuous.
:::

:::{prf:theorem} Products of quotient maps
:label: thm-quotient-map-product

Let $q\colon X\to Y$ be a quotient map.

1. Let $T$ be a locally compact space. Then $q\times\mathrm{id}_T\colon X\times T\to Y\times T$ is a quotient map. So
   a map $g\colon Y\times T\to Z$ to a topological space is continuous if and only if the map $X\times T\to Z$,
   $(x,t)\mapsto g(q(x),t)$, is continuous.
1. Let $q'\colon X'\to Y'$ be a quotient map, and let $Y$ and $X'$ be locally compact. Then the map
   $q\times q'\colon X\times X'\to Y\times Y'$ is a quotient map.

:::

:::{prf:proof}
(1) We first prove the second claim. If $g$ is continuous, so is its composite with the continuous map
$q\times\mathrm{id}_T$. Conversely, let $f\colon X\times T\to Z$, $f(x,t)=g(q(x),t)$, be continuous. By
{prf:ref}`thm-compact-open-curry`(1) the curried map $\Lambda(f)\colon X\to C_c(T,Z)$ is continuous. Since $q$ is
surjective, every map $t\mapsto g(y,t)$ with $y\in Y$ is a value of $\Lambda(f)$, so it is continuous. Let
$G\colon Y\to C_c(T,Z)$ be the map $G(y)(t)=g(y,t)$. Then $G\circ q=\Lambda(f)$ is continuous, so $G$ is continuous
({prf:ref}`prop-quotient-universal`). By {prf:ref}`thm-compact-open-curry`(2) the uncurried map $g$ of $G$ is
continuous.

Let $Z$ be the set $Y\times T$ with the topology coinduced by $q\times\mathrm{id}_T$. This topology is finer than the
product topology, because $q\times\mathrm{id}_T$ is continuous. By the second claim the identity map $Y\times T\to Z$ is
continuous, so the product topology is finer than the topology of $Z$. So the topologies agree, and the surjection
$q\times\mathrm{id}_T$ is a quotient map.

(2) The map $q\times q'$ is the composite of $q\times\mathrm{id}_{X'}$ and $\mathrm{id}_Y\times q'$. Both are quotient maps
by (1), and composites of quotient maps are quotient maps ({prf:ref}`prop-quotient-map-composition`).
:::

:::{prf:example}
:label: ex-exponential-law

1. Let $X$ and $Y$ be topological spaces and $I=[0,1]$. By {prf:ref}`thm-compact-open-curry`(2) a map
   $h\colon X\times I\to Y$ is continuous if and only if the map that sends $x\in X$ to $t\mapsto h(x,t)$ is a continuous map
   from $X$ to the space $C_c(I,Y)$ of paths in $Y$. If $h$ is continuous, the map that sends $t\in I$ to $x\mapsto h(x,t)$
   is a path in $C_c(X,Y)$. If $X$ is locally compact, every path in $C_c(X,Y)$ arises in this way from exactly one
   continuous map $h$.
1. In {prf:ref}`thm-compact-open-curry`(2) the condition on $Y$ cannot be omitted. The space $\mathbb{Q}$ is a
   Tychonoff space that is not locally compact. So the evaluation map
   $C_c(\mathbb{Q},\mathbb{R})\times\mathbb{Q}\to\mathbb{R}$ is not continuous
   ({prf:ref}`prop-compact-open-evaluation`(3)). Its curried map is the identity map of $C_c(\mathbb{Q},\mathbb{R})$,
   which is continuous. So for $X=C_c(\mathbb{Q},\mathbb{R})$, $Y=\mathbb{Q}$, and $Z=\mathbb{R}$ the exponential map
   $C(X\times Y,Z)\to C(X,C_c(Y,Z))$ is not surjective.

:::

% history

The correspondence between continuous maps on a product and continuous maps into a space of maps
was the subject of Fox's paper of 1945. Fox proved that the curried map of every continuous map is
continuous, and that the exponential map $\Lambda$ is a bijection of $C(X\times Y,Z)$ onto
$C(X,C_c(Y,Z))$ if $Y$ is regular and locally compact, or if $X$ and $Y$ are first countable
(Lemma 1 and Theorems 1 and 2, p. 430 of {cite}`Fox1945`). Fox also proved that a separable
metrizable space $Y$ is locally compact if $C(Y,\mathbb{R})$ has a topology with the following
property: for every space $X$, a map $X\to C(Y,\mathbb{R})$ is continuous if and only if its
uncurried map is continuous (Theorem 3, p. 430 of {cite}`Fox1945`). Hurewicz had asked Fox for a
topology with this property for spaces that are not locally compact (p. 429 of {cite}`Fox1945`).
In 1946 Arens proved that every topology on $C(Y,Z)$ for which the evaluation map is continuous is
finer than the compact-open topology, and that the evaluation map is continuous for the
compact-open topology if $Y$ is a locally compact Hausdorff space (Theorem 2, p. 482 of
{cite}`Arens1946Topology`). Conversely, a completely regular space $Y$ is locally compact if there
is a coarsest topology on $C(Y,[0,1])$ for which the evaluation map is continuous (Theorem 3, p.
483 of {cite}`Arens1946Topology`; Theorem 6.2 of {cite}`ArensDugundji1951`).

Jackson proved in 1952 that $\Lambda$ is an embedding for Hausdorff spaces $X$ and $Y$, and a
homeomorphism if in addition $Y$ is locally compact (Theorem 1.1 and Corollary 1.3, p. 327 of
{cite}`Jackson1952Products`; notes to Section 3.4 of {cite}`Engelking1989`). In 1956 Morita
proved the first of these results again, and showed that $\Lambda$ is a homeomorphism if
$X\times Y$ is a $k$-space (Theorems 1 and 2 of {cite}`Morita1956`). He was interested in the
case in which one of the spaces is a CW complex and the other one is a compact Hausdorff space.

Arens and Dugundji call a topology on $C(Y,Z)$ *proper* if the curried map of every continuous map
is continuous, and *admissible* if the evaluation map is continuous (Section 2 of
{cite}`ArensDugundji1951`). The second term is already in Arens's paper of 1946 (p. 482 of
{cite}`Arens1946Topology`). Engelking uses both terms (Section 2.6 of {cite}`Engelking1989`).
Kelley calls an admissible topology *jointly continuous* (Chapter 7, p. 223 of
{cite}`Kelley1975`).

{prf:ref}`thm-quotient-map-product`(1) was proved by J. H. C. Whitehead in 1948, for locally
compact Hausdorff spaces $T$ (notes to Section 3.3 of {cite}`Engelking1989`;
{cite}`Whitehead1948`). In 1968 Michael showed that a regular space $T$ is locally compact if the
product of $\mathrm{id}_T$ with every quotient map is a quotient map (Problem 3.12.14(b) of
{cite}`Engelking1989`; {cite}`Michael1968`). Day and Kelly found in 1970 a condition on the open
sets of $T$ that is necessary and sufficient for this property of the products, for all spaces $T$.
It holds if every point of $T$ has arbitrarily small compact neighbourhoods, and for regular spaces
it is equivalent to this (Theorem 3, p. 554, and Proposition 5, p. 555 of {cite}`DayKelly1970`).

The page follows Bourbaki (Chapter X, §3, no. 4 of {cite}`Bourbaki1989b`) and Engelking
(Section 3.4 of {cite}`Engelking1989`), who treat Hausdorff spaces $X$ and locally compact
Hausdorff spaces $Y$ in {prf:ref}`thm-exponential-law`.

% formalisation-note

The statements are formalised in Mathlib, in the file `CompactOpen.lean` (by Reid Barton) of the folder
`Topology`. Its results on the evaluation map and on composition are stated for a locally compact pair of spaces. This
is a pair $X$, $Y$ for which the conclusion of {prf:ref}`lem-compact-neighbourhood-maps` holds for all continuous maps
$X\to Y$ and all sets $K$ with one point.
