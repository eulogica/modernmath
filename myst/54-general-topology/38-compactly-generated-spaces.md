(sec-compactly-generated-spaces)=
# Compactly generated spaces and $k$-spaces

A space is compactly coherent, or a $k$-space, if its topology is determined by its compact subsets
({prf:ref}`def-compactly-coherent-space`), and compactly generated if it is determined by the continuous maps from compact
Hausdorff spaces ({prf:ref}`def-compactly-generated-space`). For Hausdorff spaces the two notions agree
({prf:ref}`prop-compactly-generated-criteria`). Weakly locally compact spaces and sequential spaces are compactly coherent
({prf:ref}`thm-compactly-coherent-examples`). A continuous map into a compactly coherent Hausdorff space is proper if and only if the
inverse images of compact sets are compact ({prf:ref}`thm-proper-maps-compact-sets`). Every topology can be refined to a compactly
coherent one with the same compact sets ({prf:ref}`prop-compact-coherentification`).

Many authors use the two names for the same notion, or for Hausdorff spaces only. In Definition 43.8 of {cite}`Willard1970` a $k$-space, or
compactly generated space, is a compactly coherent space. In Section 3.3 of {cite}`Engelking1989` a $k$-space is moreover a Hausdorff
space. The compactly generated spaces of {cite}`EscardoLawsonSimpson2004` are those of {prf:ref}`def-compactly-generated-space`. We
follow Mathlib in distinguishing the two names. According to p. 114 of {cite}`EscardoLawsonSimpson2004`, the first paper that mentions
$k$-spaces seems to be one of Gale, of 1950, which attributes the notion and its name to Hurewicz. Coherent topologies are in
[](#sec-gluing), and proper maps in [](#sec-proper-maps).

:::{prf:definition} Compactly coherent space
:label: def-compactly-coherent-space

A topological space $X$ is *compactly coherent*, or a *$k$-space*, if its topology is coherent with the set of the compact
subsets of $X$, that is, if a set $U\subseteq X$ is open whenever $U\cap K$ is open in the subspace $K$ for every compact set
$K\subseteq X$ (Definition 43.8 of {cite}`Willard1970`).
:::

:::{prf:proposition} Characterisations of compactly coherent spaces
:label: prop-compactly-coherent-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is compactly coherent;
- (b) a set $F\subseteq X$ is closed if and only if $F\cap K$ is closed in the subspace $K$ for every compact set $K\subseteq X$;
- (c) for every topological space $Y$, a map $f\colon X\to Y$ is continuous if and only if it is continuous on every compact subset of
   $X$;
- (d) a set $U\subseteq X$ is open if and only if $g^{-1}(U)$ is open in $C$ for every compact space $C$ and every continuous map
   $g\colon C\to X$.

That (a) implies (c) is Lemma 43.10 of {cite}`Willard1970`; for Hausdorff spaces the equivalence of (a) and (b) is contained in
Theorem 3.3.18 and Corollary 3.3.19 of {cite}`Engelking1989`.
:::

:::{prf:proof}
The equivalence of (a), (b) and (c) is {prf:ref}`prop-coherent-criteria` for the set of the compact subsets of $X$. In (d) the inverse
image of an open set under a continuous map is always open. Let (a) hold, and let $U\subseteq X$ be such that $g^{-1}(U)$ is open for all $C$
and $g$ as in (d). For a compact set $K\subseteq X$ the subspace $K$ is a compact space, and the inverse image of $U$ under its inclusion is
$U\cap K$. So $U\cap K$ is open in $K$ for every $K$, and $U$ is open. Conversely, let (d) hold, and let $U\subseteq X$ be such that $U\cap K$
is open in $K$ for every compact set $K\subseteq X$. Let $C$ be a compact space and $g\colon C\to X$ a continuous map. The set $K=g(C)$ is
compact ({prf:ref}`prop-compact-sets`), and $g$ is continuous as a map from $C$ to the subspace $K$
({prf:ref}`prop-subspace-maps`), so $g^{-1}(U)=g^{-1}(U\cap K)$ is open in $C$. By (d) the set $U$ is open.
:::

:::{prf:theorem} Examples of compactly coherent spaces
:label: thm-compactly-coherent-examples

1. Every weakly locally compact space is compactly coherent. In particular every compact space and every locally compact space is
   compactly coherent (Theorem 43.9 of {cite}`Willard1970`).
1. Every sequential space is compactly coherent. In particular every first countable space is compactly coherent
   (Theorem 43.9 of {cite}`Willard1970`). For Hausdorff spaces see also Theorem 3.3.20 of {cite}`Engelking1989`.

:::

:::{prf:proof}
Both assertions follow from {prf:ref}`prop-coherent-examples`, applied to the set of the compact subsets of the space. In (1) every point
has a neighbourhood in this set; compact spaces and locally compact spaces are weakly locally compact
({prf:ref}`prop-locally-compact-r1`). In (2) the points of a convergent sequence and a limit of it form a compact set
({prf:ref}`prop-compact-sets`). First countable spaces are sequential ({prf:ref}`thm-first-countable-frechet`).
:::

:::{prf:definition} Compactly generated space
:label: def-compactly-generated-space

A topological space $X$ is *compactly generated* if a set $U\subseteq X$ is open whenever $g^{-1}(U)$ is open in $C$ for every compact
Hausdorff space $C$ and every continuous map $g\colon C\to X$ (Definitions 3.1 and 3.3 of {cite}`EscardoLawsonSimpson2004`).
:::

:::{prf:proposition} Compactly generated spaces
:label: prop-compactly-generated-criteria

Let $X$ be a topological space.

1. The following are equivalent: $X$ is compactly generated; a set $F\subseteq X$ is closed whenever $g^{-1}(F)$ is closed in $C$ for every
   compact Hausdorff space $C$ and every continuous map $g\colon C\to X$; for every topological space $Y$, a map $f\colon X\to Y$ is continuous
   whenever $f\circ g$ is continuous for every compact Hausdorff space $C$ and every continuous map $g\colon C\to X$.
1. If $X$ is compactly generated, it is compactly coherent. If $X$ is a compactly coherent Hausdorff space, it is compactly generated. See also
   Remark 4.4 of {cite}`EscardoLawsonSimpson2004`.
1. Every weakly locally compact Hausdorff space is compactly generated (Corollary 3.4 of {cite}`EscardoLawsonSimpson2004`), and
   so is every sequential space (p. 106 of {cite}`EscardoLawsonSimpson2004`).

:::

:::{prf:proof}
(1) The second condition is the first one for the complements. Let the first condition hold and let $f$ be as in the third. If $W\subseteq Y$ is
open, then $g^{-1}(f^{-1}(W))$ is open for all $g$, so $f^{-1}(W)$ is open. Conversely, let the third condition hold and let $U\subseteq X$ be such
that $g^{-1}(U)$ is open for all $g$. Let $Y=\{0,1\}$ with the open sets $\emptyset$, $\{1\}$ and $Y$, and let $f\colon X\to Y$ be the map with
$f^{-1}(\{1\})=U$. All the composites $f\circ g$ are continuous, so $f$ is continuous and $U$ is open.

(2) If $X$ is compactly generated, condition (d) of {prf:ref}`prop-compactly-coherent-criteria` holds, because there $C$ ranges over all compact
spaces. Let $X$ be a compactly coherent Hausdorff space, and let $U\subseteq X$ be such that $g^{-1}(U)$ is open for every compact Hausdorff space $C$
and every continuous map $g\colon C\to X$. Every compact set $K\subseteq X$ is a compact Hausdorff space as a subspace of $X$
({prf:ref}`prop-hausdorff-permanence`). For its inclusion $g$ we obtain that $U\cap K$ is open in $K$. So $U$ is open.

(3) The first assertion follows from (2) and {prf:ref}`thm-compactly-coherent-examples`. Let $X$ be a sequential space and let $F\subseteq X$ be such that
$g^{-1}(F)$ is closed for all $g$ as in (1). Let $(x_n)_{n\in\mathbb{N}}$ be a sequence of points of $F$ that converges to $x\in X$. The subspace
$C=\{0\}\cup\{1/(n+1):n\in\mathbb{N}\}$ of $\mathbb{R}$ is a compact Hausdorff space, and the map $g\colon C\to X$ with $g(1/(n+1))=x_n$ and $g(0)=x$ is
continuous: the points $1/(n+1)$ are isolated in $C$, and every neighbourhood of $x$ contains $x_n$ for all but finitely many $n$. The closed set
$g^{-1}(F)$ contains the points $1/(n+1)$, so it contains $0$, that is, $x\in F$. Hence $F$ is sequentially closed, and it is closed because $X$ is
sequential. By (1) the space $X$ is compactly generated.
:::

:::{prf:proposition} Quotients and sums of compactly generated spaces
:label: prop-compactly-generated-quotients

1. Let $X$ be a compactly generated space, $Y$ a topological space and $f\colon X\to Y$ a map such that the topology of $Y$ is coinduced by $f$.
   Then $Y$ is compactly generated. In particular, if there is a quotient map $X\to Y$, then $Y$ is compactly generated
   (Lemma 3.2 of {cite}`EscardoLawsonSimpson2004`).
1. The sum of a family of compactly generated spaces is compactly generated (Lemma 3.2 of {cite}`EscardoLawsonSimpson2004`).

:::

:::{prf:proof}
(1) Let $U\subseteq Y$ be such that $g^{-1}(U)$ is open for every compact Hausdorff space $C$ and every continuous map $g\colon C\to Y$. If
$h\colon C\to X$ is a continuous map from a compact Hausdorff space, then $f\circ h$ is continuous, so $h^{-1}(f^{-1}(U))=(f\circ h)^{-1}(U)$ is open.
Hence $f^{-1}(U)$ is open in $X$, that is, $U$ is open in $Y$.

(2) Let $X$ be the sum of the compactly generated spaces $X_i$ and let $U\subseteq X$ be such that $g^{-1}(U)$ is open for every compact Hausdorff space
$C$ and every continuous map $g\colon C\to X$. Applying this to the maps $\mathrm{in}_i\circ h$, where $h\colon C\to X_i$ is continuous, we see that
$\mathrm{in}_i^{-1}(U)$ is open in $X_i$ for every $i$. So $U$ is open ({prf:ref}`prop-sum-topology`).
:::

:::{prf:theorem} Proper maps and inverse images of compact sets
:label: thm-proper-maps-compact-sets

Let $X$ be a topological space, $Y$ a compactly coherent Hausdorff space, for example a Hausdorff space that is locally compact or sequential, and
$f\colon X\to Y$ a map. Then $f$ is proper if and only if it is continuous and $f^{-1}(K)$ is compact for every compact set $K\subseteq Y$. For Hausdorff
spaces $X$ this is Theorem 3.7.18 of {cite}`Engelking1989`, and for Hausdorff spaces $X$ and locally compact spaces $Y$ it is
Chapter I, §10, no. 3, Proposition 7 of {cite}`Bourbaki1989`.
:::

:::{prf:proof}
If $f$ is proper, it is continuous, and $f^{-1}(K)$ is compact by {prf:ref}`prop-proper-map-compact`. Conversely, let $f$ be continuous and let
$f^{-1}(K)$ be compact for every compact set $K\subseteq Y$. In particular $f^{-1}(\{y\})$ is compact for every $y\in Y$. By
{prf:ref}`thm-proper-map-criteria` it is enough to show that $f$ is closed. Let $F\subseteq X$ be closed and $K\subseteq Y$ compact. The set
$F\cap f^{-1}(K)$ is compact, so $f(F)\cap K=f(F\cap f^{-1}(K))$ is compact ({prf:ref}`prop-compact-sets`). Since $Y$ is a Hausdorff space, this set is
closed in $Y$ ({prf:ref}`thm-compact-sets-hausdorff`), hence in $K$. By {prf:ref}`prop-compactly-coherent-criteria` the set $f(F)$ is closed. The
examples are compactly coherent by {prf:ref}`thm-compactly-coherent-examples`.
:::

:::{prf:definition} Compact coherentification
:label: def-compact-coherentification

Let $X$ be a topological space. The sets $U\subseteq X$ such that $U\cap K$ is open in the subspace $K$ for every compact set $K\subseteq X$ are the open sets
of a topology on the set $X$. The set $X$ with this topology is the *compact coherentification*, or *$k$-ification*, of $X$. We denote it by $kX$. For
Hausdorff spaces this construction is in Section 3.3, pp. 154–155 of {cite}`Engelking1989`.
:::

:::{prf:proposition} Properties of the compact coherentification
:label: prop-compact-coherentification

Let $X$ and $Y$ be topological spaces.

1. The topology of $kX$ is finer than that of $X$. The spaces $X$ and $kX$ have the same compact subsets, and every compact set carries the same
   subspace topology from $X$ and from $kX$.
1. The space $kX$ is compactly coherent, and $kX=X$ if and only if $X$ is compactly coherent. If $X$ is a Hausdorff space, so is $kX$.
1. A map $f\colon kX\to Y$ is continuous if and only if the map $f\colon X\to Y$ is continuous on every compact subset of $X$. In this case the map
   $f\colon kX\to kY$ is continuous. In particular, if $f\colon X\to Y$ is continuous, so is $f\colon kX\to kY$.

For Hausdorff spaces see Section 3.3, pp. 154–155 of {cite}`Engelking1989`.
:::

:::{prf:proof}
(1) If $U$ is open in $X$, then $U\cap K$ is open in $K$ for every compact set $K$, so $U$ is open in $kX$. Hence a compact subset of $kX$ is a compact subset
of $X$. Let $K$ be a compact subset of $X$. The topology that $K$ carries as a subspace of $kX$ is finer than the topology that it carries as a subspace of
$X$. Conversely, if $U$ is open in $kX$, then $U\cap K$ is open in the subspace $K$ of $X$ by definition. So the two topologies of $K$ agree, and $K$ is a compact
subset of $kX$ ({prf:ref}`prop-compact-sets`).

(2) Let $U\subseteq X$ be such that $U\cap K$ is open in the subspace $K$ of $kX$ for every compact subset $K$ of $kX$. By (1) the same holds for the subspaces $K$
of $X$ and all compact subsets $K$ of $X$, so $U$ is open in $kX$. Thus $kX$ is compactly coherent. The second assertion is the definition of a compactly coherent
space, and the third follows from (1) and {prf:ref}`prop-hausdorff-permanence`.

(3) By (2) and {prf:ref}`prop-compactly-coherent-criteria` the map $f\colon kX\to Y$ is continuous if and only if it is continuous on every compact subset of
$kX$. By (1) this means that $f\colon X\to Y$ is continuous on every compact subset $K$ of $X$. In this case $f(K)$ is a compact subset of $Y$, and $f$ gives a
continuous map from the subspace $K$ of $X$ to the subspace $f(K)$ of $Y$, which is also a subspace of $kY$ by (1). So $f\colon X\to kY$ is continuous on every compact
subset of $X$. By the first assertion, applied to $kY$, the map $f\colon kX\to kY$ is continuous.
:::

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Compactness/CompactlyCoherentSpace.lean`, by Floris van Doorn and
Hannah Scholz, `Topology/Compactness/CompactlyGeneratedSpace.lean`, by Dagur Asgeirsson and Etienne Marion, and
`Topology/Maps/Proper/CompactlyGenerated.lean`, by Anatole Dedecker and Etienne Marion.
