(sec-function-space-uniformities)=
# Uniformities on spaces of maps

The set of all maps from a set $X$ to a uniform space $Y$ is a uniform space in several ways. For a set $\mathfrak{S}$
of subsets of $X$, the uniformity of $\mathfrak{S}$-convergence describes uniform convergence on the sets of
$\mathfrak{S}$ ({prf:ref}`def-s-convergence` and {prf:ref}`prop-s-convergence`). Uniform convergence,
pointwise convergence, and compact convergence are special cases. If $Y$ is complete, these spaces are complete, and
under a condition on $\mathfrak{S}$ the continuous maps form a closed subset
({prf:ref}`thm-function-space-complete`). The section also treats metrics for uniform convergence
({prf:ref}`prop-uniform-metric`), the maps between spaces of maps ({prf:ref}`prop-s-convergence-maps`),
and the continuity of the evaluation map ({prf:ref}`prop-evaluation-continuity`).

Limits of families of maps along a filter are those of [](#sec-uniform-convergence). For spaces of continuous
linear maps, see {prf:ref}`def-s-topology`. Uniform spaces need not be Hausdorff spaces.

:::{prf:definition} Uniformity of $\mathfrak{S}$-convergence
:label: def-s-convergence

Let $X$ be a set, $Y$ a uniform space, and $\mathcal{F}(X,Y)$ the set of all maps $X\to Y$. For $A\subseteq X$ and an
entourage $V$ of $Y$ let
$$
W(A,V)=\{(u,v)\in\mathcal{F}(X,Y)\times\mathcal{F}(X,Y):(u(x),v(x))\in V\text{ for all }x\in A\}.
$$

1. The *uniformity of uniform convergence* on $\mathcal{F}(X,Y)$ is the uniformity with the fundamental
   system of entourages that consists of the sets $W(X,V)$ for the entourages $V$ of $Y$. The set $\mathcal{F}(X,Y)$ with
   this uniformity is denoted by $\mathcal{F}_u(X,Y)$.
1. Let $\mathfrak{S}$ be a set of subsets of $X$. The *uniformity of $\mathfrak{S}$-convergence* on
   $\mathcal{F}(X,Y)$ is the initial uniformity for the restriction maps
   $\mathcal{F}(X,Y)\to\mathcal{F}_u(A,Y)$, $u\mapsto u|_A$, with $A\in\mathfrak{S}$. The set $\mathcal{F}(X,Y)$ with
   this uniformity is denoted by $\mathcal{F}_{\mathfrak{S}}(X,Y)$, and its topology is the *topology of
   $\mathfrak{S}$-convergence*.
1. If $\mathfrak{S}$ is the set of the finite subsets of $X$, one speaks of the uniformity and the topology of
   *pointwise convergence*, and writes $\mathcal{F}_p(X,Y)$. If $X$ is a topological space and $\mathfrak{S}$ is the
   set of the compact subsets of $X$, one speaks of the uniformity and the topology of *compact convergence*, and
   writes $\mathcal{F}_c(X,Y)$.
1. A set $H\subseteq\mathcal{F}(X,Y)$ carries the induced uniformities. For a topological space $X$, $C(X,Y)$ is
   the set of the continuous maps $X\to Y$, and $C_u(X,Y)$, $C_{\mathfrak{S}}(X,Y)$, $C_p(X,Y)$, and $C_c(X,Y)$ are this
   set with the uniformities induced by those of $\mathcal{F}_u(X,Y)$, $\mathcal{F}_{\mathfrak{S}}(X,Y)$,
   $\mathcal{F}_p(X,Y)$, and $\mathcal{F}_c(X,Y)$.

:::

That the sets $W(X,V)$ form a fundamental system of entourages of a uniformity is part of
{prf:ref}`prop-s-convergence`(1). For $\mathfrak{S}=\{X\}$ the uniformity of $\mathfrak{S}$-convergence is the
uniformity of uniform convergence.

:::{prf:proposition} Entourages and convergence
:label: prop-s-convergence

Let $X$ be a set, $Y$ a uniform space, and $\mathfrak{S}$ a set of subsets of $X$.

1. The sets $W(X,V)$ for the entourages $V$ of $Y$ form a fundamental system of entourages of a uniformity on
   $\mathcal{F}(X,Y)$. If $\mathcal{B}$ is a fundamental system of entourages of $Y$, the finite intersections of the
   sets $W(A,V)$ with $A\in\mathfrak{S}$ and $V\in\mathcal{B}$ form a fundamental system of entourages of
   $\mathcal{F}_{\mathfrak{S}}(X,Y)$. If $\mathfrak{S}$ is not empty and any two sets of $\mathfrak{S}$ are contained in
   a set of $\mathfrak{S}$, the sets $W(A,V)$ with $A\in\mathfrak{S}$ and $V\in\mathcal{B}$ form one.
1. A family $(u_i)_{i\in I}$ in $\mathcal{F}_{\mathfrak{S}}(X,Y)$ tends to $u$ along a filter $\mathcal{G}$ on $I$
   if and only if it converges uniformly to $u$ on every $A\in\mathfrak{S}$ along $\mathcal{G}$.
1. Let $\mathfrak{S}'$ be a set of subsets of $X$ such that every set of $\mathfrak{S}$ is contained in a finite
   union of sets of $\mathfrak{S}'$. Then the uniformity of $\mathfrak{S}'$-convergence is finer than the uniformity of
   $\mathfrak{S}$-convergence. In particular, for a topological space $X$ the uniformity of uniform convergence is finer
   than that of compact convergence, and this is finer than that of pointwise convergence. If $X$ is compact, uniform
   convergence and compact convergence have the same uniformity.
1. For every $x\in\bigcup_{A\in\mathfrak{S}}A$ the map $\mathcal{F}_{\mathfrak{S}}(X,Y)\to Y$, $u\mapsto u(x)$, is
   uniformly continuous. If $Y$ is a Hausdorff space and $\mathfrak{S}$ covers $X$, then
   $\mathcal{F}_{\mathfrak{S}}(X,Y)$ is a Hausdorff space.
1. The uniformity of pointwise convergence is the product uniformity on $\mathcal{F}(X,Y)=\prod_{x\in X}Y$.

:::

:::{prf:proof}
(1) For entourages $V$ and $V'$ of $Y$ we have $W(X,V\cap V')=W(X,V)\cap W(X,V')$, $W(X,V^{-1})=W(X,V)^{-1}$, and
$W(X,V)\circ W(X,V)\subseteq W(X,V\circ V)$, and $W(X,V)$ contains the diagonal. So the first claim follows from
{prf:ref}`prop-entourage-bases`. The inverse image in $\mathcal{F}(X,Y)\times\mathcal{F}(X,Y)$ of the entourage
$W(A,V)$ of $\mathcal{F}_u(A,Y)$ is the set $W(A,V)$, and $W(A,V)\subseteq W(A,V')$ if $V\subseteq V'$. So the second
claim follows from the definition of the initial uniformity. If $A_1,\dots,A_n\in\mathfrak{S}$ are contained in
$A\in\mathfrak{S}$ and $V\in\mathcal{B}$ is contained in $V_1\cap\dots\cap V_n$, then
$W(A,V)\subseteq\bigcap_{k=1}^nW(A_k,V_k)$.

(2) By (1) and {prf:ref}`prop-uniform-topology`, the finite intersections of the sets
$\{v:(u,v)\in W(A,V)\}$ with $A\in\mathfrak{S}$ and entourages $V$ of $Y$ form a fundamental system of neighbourhoods
of $u$. The index $i$ belongs to the inverse image of such a set $\{v:(u,v)\in W(A,V)\}$ if and only if
$(u(x),u_i(x))\in V$ for all $x\in A$.

(3) If $A\subseteq A_1\cup\dots\cup A_n$, then $\bigcap_{k=1}^nW(A_k,V)\subseteq W(A,V)$. Every finite set is compact,
and every subset of $X$ is contained in $X$.

(4) Let $x\in A\in\mathfrak{S}$. If $(u,v)\in W(A,V)$, then $(u(x),v(x))\in V$. If $Y$ is a Hausdorff space and $(u,v)$
belongs to all entourages of $\mathcal{F}_{\mathfrak{S}}(X,Y)$, then $(u(x),v(x))$ belongs to every entourage of $Y$
for every $x\in X$, so $u=v$ ({prf:ref}`prop-uniform-separation`).

(5) By (3) the set of the finite subsets of $X$ can be replaced by the set of the sets $\{x\}$ with $x\in X$. The
uniformity of uniform convergence on $\mathcal{F}(\{x\},Y)=Y$ is the uniformity of $Y$, so the claim follows from the
definition of the product uniformity.
:::

:::{prf:proposition} Metrics for uniform convergence
:label: prop-uniform-metric

Let $X$ be a set and $Y$ a pseudometric space.

1. The uniformity of uniform convergence on $\mathcal{F}(X,Y)$ is the uniformity of the pseudometric
   $$
   (u,v)\mapsto\sup_{x\in X}\,\min\bigl(1,d(u(x),v(x))\bigr),
   $$
   where the supremum is $0$ if $X$ is empty. If $X$ is a compact space, the uniformity of $C_u(X,Y)$ is also the
   uniformity of the pseudometric $(u,v)\mapsto\sup_{x\in X}d(u(x),v(x))$, which has finite values on $C(X,Y)$. If $Y$ is
   a metric space, these are metrics.
1. Let $\mathfrak{S}$ be a set of subsets of $X$ and $(A_n)_{n\in\mathbb{N}}$ a sequence of sets of $\mathfrak{S}$
   with $A_n\subseteq A_{n+1}$ for all $n$ such that every set of $\mathfrak{S}$ is contained in some $A_n$. Then the
   uniformity of $\mathfrak{S}$-convergence is the uniformity of a pseudometric. In particular this holds for the
   uniformity of compact convergence if $X$ is a topological space that has an exhaustion by compact sets.

:::

:::{prf:proof}
(1) For $\varepsilon>0$ let $V_\varepsilon=\{(y,z)\in Y\times Y:d(y,z)<\varepsilon\}$. These sets form a fundamental
system of entourages of $Y$ ({prf:ref}`prop-metric-balls`). Let $d'(u,v)$ be the first supremum, which is a
pseudometric. For $0<\varepsilon<1$ we have
$$
W(X,V_{\varepsilon/2})\subseteq\{(u,v):d'(u,v)<\varepsilon\}\subseteq W(X,V_\varepsilon),
$$
so the uniformities agree. If $X$ is compact and $u,v\in C(X,Y)$, the function $x\mapsto d(u(x),v(x))$ is continuous
({prf:ref}`prop-distance-function`), so its image is a compact subset of $\mathbb{R}$
({prf:ref}`prop-compact-sets`), and it is bounded. The same inclusions hold for the second supremum. If $d$ is
a metric and one of the suprema is $0$, then $u=v$.

(2) Any two sets of $\mathfrak{S}$ are contained in some $A_n$. By {prf:ref}`prop-s-convergence`(1) the sets
$W(A,V_{1/m})$ with $A\in\mathfrak{S}$ and $m\ge1$ form a fundamental system of entourages. If $A\subseteq A_n$, then
$W(A_n,V_{1/m})\subseteq W(A,V_{1/m})$, so the countably many sets $W(A_n,V_{1/m})$ form one. The claim follows from
{prf:ref}`thm-metrizable-uniformity`, and the last claim from {prf:ref}`prop-compact-exhaustions`.
:::

:::{prf:proposition} Maps between spaces of maps
:label: prop-s-convergence-maps

Let $X$ be a set, $Y$ a uniform space, and $\mathfrak{S}$ a set of subsets of $X$.

1. Let $Y$ carry the initial uniformity for a family $(h_j\colon Y\to Y_j)_{j\in J}$ of maps into uniform spaces.
   Then $\mathcal{F}_{\mathfrak{S}}(X,Y)$ carries the initial uniformity for the maps
   $\mathcal{F}(X,Y)\to\mathcal{F}_{\mathfrak{S}}(X,Y_j)$, $u\mapsto h_j\circ u$, with $j\in J$.
1. Let $h\colon Y\to Y'$ be a map to a uniform space $Y'$. If $h$ is uniformly continuous, or uniformly inducing,
   or a uniform embedding, then the map $\mathcal{F}_{\mathfrak{S}}(X,Y)\to\mathcal{F}_{\mathfrak{S}}(X,Y')$,
   $u\mapsto h\circ u$, has the same property.
1. If $(Y_j)_{j\in J}$ is a family of uniform spaces, the map
   $$
   \mathcal{F}_{\mathfrak{S}}\Bigl(X,\prod_{j\in J}Y_j\Bigr)\to\prod_{j\in J}\mathcal{F}_{\mathfrak{S}}(X,Y_j)
   $$
   that sends $u$ to the family of its components is a uniform isomorphism.
1. Let $\mathfrak{S}'$ be a set of subsets of a set $X'$ and $g\colon X'\to X$ a map such that for every
   $A'\in\mathfrak{S}'$ the set $g(A')$ is contained in a finite union of sets of $\mathfrak{S}$. Then the map
   $\mathcal{F}_{\mathfrak{S}}(X,Y)\to\mathcal{F}_{\mathfrak{S}'}(X',Y)$, $u\mapsto u\circ g$, is uniformly continuous.

:::

:::{prf:proof}
Let $h\colon Y\to Y'$ be a map to a uniform space, $V'$ an entourage of $Y'$, and $A\subseteq X$. For
$u,v\in\mathcal{F}(X,Y)$ we have
$$
(u,v)\in W\bigl(A,(h\times h)^{-1}(V')\bigr)\quad\text{if and only if}\quad(h\circ u,h\circ v)\in W(A,V').
$$

(1) The finite intersections of the sets $(h_j\times h_j)^{-1}(V)$, with $j\in J$ and $V$ an entourage of $Y_j$, form
a fundamental system of entourages of $Y$. Since $W(A,V\cap V')=W(A,V)\cap W(A,V')$, the finite intersections of the
sets $W(A,(h_j\times h_j)^{-1}(V))$ with $A\in\mathfrak{S}$ form a fundamental system of entourages of
$\mathcal{F}_{\mathfrak{S}}(X,Y)$ ({prf:ref}`prop-s-convergence`). By the equivalence above they also form one
of the initial uniformity in the claim.

(2) If $h$ is uniformly continuous, the claim follows from the equivalence above. If $h$ is uniformly inducing, $Y$
carries the initial uniformity for $h$, and (1) gives the claim. If $h$ is injective, so is $u\mapsto h\circ u$.

(3) The map is bijective. By (1), $\mathcal{F}_{\mathfrak{S}}(X,\prod_jY_j)$ carries the initial uniformity for the
components of the map, so the map is uniformly inducing ({prf:ref}`prop-initial-uniformity`). A bijective
uniformly inducing map is a uniform isomorphism ({prf:ref}`prop-uniform-embeddings`).

(4) Let $A'\in\mathfrak{S}'$ with $g(A')\subseteq A_1\cup\dots\cup A_n$ and $A_k\in\mathfrak{S}$, and let $V$ be an
entourage of $Y$. If $(u,v)\in W(A_k,V)$ for all $k$, then $(u\circ g,v\circ g)\in W(A',V)$.
:::

:::{prf:theorem} Completeness of spaces of maps
:label: thm-function-space-complete

Let $X$ be a set, $Y$ a uniform space, and $\mathfrak{S}$ a set of subsets of $X$.

1. If $Y$ is complete, then $\mathcal{F}_{\mathfrak{S}}(X,Y)$ is complete.
1. Let $X$ be a topological space. The set of the maps $X\to Y$ whose restriction to every $A\in\mathfrak{S}$ is
   continuous is closed in $\mathcal{F}_{\mathfrak{S}}(X,Y)$.
1. Let $X$ be a topological space whose topology is coherent with $\mathfrak{S}$. Then $C(X,Y)$ is closed in
   $\mathcal{F}_{\mathfrak{S}}(X,Y)$, and if $Y$ is complete, $C_{\mathfrak{S}}(X,Y)$ is complete.

In particular, for every topological space $X$ the set $C(X,Y)$ is closed in $\mathcal{F}_u(X,Y)$, and if $X$ is
compactly coherent, for example locally compact or first countable, it is closed in $\mathcal{F}_c(X,Y)$. If $Y$ is
complete, then $C_u(X,Y)$ is complete, and so is $C_c(X,Y)$ if $X$ is compactly coherent.
:::

:::{prf:proof}
(1) Let $\mathcal{H}$ be a Cauchy filter on $\mathcal{F}_{\mathfrak{S}}(X,Y)$. We consider the family $(u)_u$ of all
maps $u\in\mathcal{F}(X,Y)$, indexed by themselves, along the filter $\mathcal{H}$. For $A\in\mathfrak{S}$ and an
entourage $V$ of $Y$ the filter $\mathcal{H}$ contains a $W(A,V)$-small set. So the family is uniformly Cauchy on
every $A\in\mathfrak{S}$. For $x\in\bigcup_{A\in\mathfrak{S}}A$ the image of $\mathcal{H}$ under $u\mapsto u(x)$ is a
Cauchy filter, because this map is uniformly continuous ({prf:ref}`prop-s-convergence`
and {prf:ref}`prop-cauchy-filters`). So it converges to a point $v(x)$ of $Y$. Fix $u_0\in\mathcal{F}(X,Y)$, and let
$v(x)=u_0(x)$ for the other points $x$ of $X$. By {prf:ref}`prop-uniform-convergence`(4) the family converges
uniformly to $v$ on every $A\in\mathfrak{S}$, that is, $\mathcal{H}$ converges to $v$
({prf:ref}`prop-s-convergence`).

(2) Let $H$ be this set and $v$ a point of its closure. There is a proper filter $\mathcal{H}$ on $\mathcal{F}(X,Y)$
that contains $H$ and converges to $v$ ({prf:ref}`prop-closure-filters`). Let $A\in\mathfrak{S}$. Along
$\mathcal{H}$ the family $(u|_A)_u$ converges uniformly to $v|_A$, and every set of $\mathcal{H}$ contains an element
of $H$, whose restriction to $A$ is continuous. By {prf:ref}`thm-uniform-limits`, $v|_A$ is continuous. So
$v\in H$.

(3) A map $X\to Y$ is continuous if and only if its restriction to every $A\in\mathfrak{S}$ is continuous
({prf:ref}`prop-coherent-criteria`), so the first claim follows from (2). Closed subsets of complete spaces are
complete ({prf:ref}`prop-complete-uniform-permanence` and {prf:ref}`thm-complete-uniform-criteria`).

Every topology on $X$ is coherent with $\{X\}$, and the topology of a compactly coherent space is coherent with the
set of the compact subsets. For the examples see {prf:ref}`thm-compactly-coherent-examples`.
:::

:::{prf:proposition} Continuity of the evaluation map
:label: prop-evaluation-continuity

Let $X$ be a topological space, $Y$ a uniform space, and $\mathfrak{S}$ a set of subsets of $X$ such that every point of
$X$ has a neighbourhood that belongs to $\mathfrak{S}$. The map
$$
\mathcal{F}_{\mathfrak{S}}(X,Y)\times X\to Y,\qquad(u,x)\mapsto u(x),
$$
is continuous at every point $(u,x)$ for which $u$ is continuous at $x$. In particular the map
$C_{\mathfrak{S}}(X,Y)\times X\to Y$, $(u,x)\mapsto u(x)$, is continuous. This holds for uniform convergence, and for
compact convergence if $X$ is weakly locally compact.
:::

:::{prf:proof}
Let $V$ be an entourage of $Y$ and $W$ an entourage with $W\circ W\subseteq V$. Let $A\in\mathfrak{S}$ be a
neighbourhood of $x$ and $U\subseteq A$ a neighbourhood of $x$ with $(u(x),u(y))\in W$ for all $y\in U$. If
$(u,v)\in W(A,W)$ and $y\in U$, then $(u(x),u(y))$ and $(u(y),v(y))$ belong to $W$, so $(u(x),v(y))\in V$. The set of
these $v$ is a neighbourhood of $u$ in $\mathcal{F}_{\mathfrak{S}}(X,Y)$. For $\mathfrak{S}=\{X\}$ and, if $X$ is
weakly locally compact, for the set of the compact subsets, the condition on $\mathfrak{S}$ holds.
:::

:::{prf:example}
:label: ex-function-space-uniformities

1. On $C([0,1),\mathbb{R})$ the topologies of pointwise, compact, and uniform convergence are pairwise different.
   The functions $x\mapsto x^n$ converge to $0$ in the topology of compact convergence, but not in the topology of
   uniform convergence ({prf:ref}`ex-uniform-convergence`(1)). The restrictions to $[0,1)$ of the functions $u_n$ of
   {prf:ref}`ex-uniform-convergence`(3) converge to $0$ pointwise, but not uniformly on the compact set
   $[0,\frac12]$, because $u_n(\frac1n)=1$.
1. The set $C([0,1],\mathbb{R})$ is not closed in $\mathcal{F}_p([0,1],\mathbb{R})$, by
   {prf:ref}`ex-uniform-convergence`(1). So $C_p([0,1],\mathbb{R})$ is not complete: the functions $x\mapsto x^n$ form
   a Cauchy sequence in it, which has no limit in it.
1. The topology of uniform convergence depends on the uniformity of $Y$, and not only on its topology. The metrics
   $|x-y|$ and $|x^3-y^3|$ on $\mathbb{R}$ define the same topology and different uniformities
   ({prf:ref}`ex-uniformities`). The maps $x\mapsto x+\frac1n$ from $\mathbb{R}$ to $\mathbb{R}$ converge uniformly to
   the identity map for the first uniformity, but not for the second one, because $(x+\frac1n)^3-x^3>\frac{3x^2}n$ for
   $x>0$. The topology of pointwise convergence is the product topology, and it depends only on the topology of $Y$.

:::

% history

In 1935 Tychonoff gave the set of the real-valued functions on $[0,1]$ the topology of pointwise
convergence, and showed that the functions with values in $[-k,k]$ form a subspace that is
homeomorphic to a product of closed intervals, and so is a compact Hausdorff space (pp. 762–763 of
{cite}`Tychonoff1935`). According to Willard, the uniformities of pointwise and of uniform
convergence were first defined explicitly by Tukey (notes to Section 42, p. 320 of
{cite}`Willard1970`). Tukey's book of 1940 defines both by means of coverings, for the functions
from a set to a Hausdorff uniform space: the first is the uniformity of a product of equal factors,
and the second is shown to be complete if the space of values is complete (Chapter VII, §3, pp.
73–74 of {cite}`Tukey1940`). Engelking refers to Bourbaki's book of 1949 for the
uniformity of uniform convergence, and to a paper of Arens of 1946 for the uniformity of compact
convergence (notes to Section 8.2 of {cite}`Engelking1989`). Arens defined it for the maps from a
Hausdorff space to a Hausdorff uniform space (Section 12, p. 489 of {cite}`Arens1946Topology`). The
paper also shows that the space of all these maps is complete if the space of values is complete,
and that the same holds for the continuous maps on a space that is locally compact or first
countable (Lemma 1, Theorem 10, and note 16, pp. 489–490 of {cite}`Arens1946Topology`).

The section follows Bourbaki, who treats all these uniformities together as uniformities of
$\mathfrak{S}$-convergence (Chapter X, §1 of {cite}`Bourbaki1989b`). Kelley has the same
construction for a covering of the space by sets (Chapter 7, Theorem 10 of {cite}`Kelley1975`). He
proves that the continuous maps from a $k$-space to a complete uniform space are complete for
compact convergence (Chapter 7, Theorem 12 of {cite}`Kelley1975`), and Bourbaki has this for
locally compact and for metrizable spaces (Chapter X, §1, no. 6, Corollary 3 to Theorem 2 of
{cite}`Bourbaki1989b`). Compact convergence is also called uniform convergence on compacta
(Chapter 7, p. 229 of {cite}`Kelley1975`).

% formalisation-note

The statements are formalised in Mathlib, in the files `UniformSpace/UniformConvergenceTopology.lean` (by Anatole Dedecker) and
`MetricSpace/UniformConvergence.lean` (by Jireh Loreaux) of the folder `Topology`. Mathlib has the types
`UniformFun` and `UniformOnFun` for the sets of maps with these uniformities.
