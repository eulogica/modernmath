(sec-group-uniformities)=
# Uniform structures on groups

A topological group carries uniform structures compatible with its topology,
obtained by translating pairs of points to the identity on the left or on the
right. These two uniformities coincide for abelian and for compact groups, but
not in general; their least upper bound, the two-sided uniformity, governs
completions ([](#sec-group-completions)), and their greatest lower
bound, the Roelcke uniformity, gives compactifications of many large groups.
The right uniformity is the one of the right uniformly continuous functions of
the entries on topological dynamics ({prf:ref}`def-ruc`).

:::{prf:definition} Uniform structures
:label: def-uniform-structure

A *uniformity* on a set $X$ is a filter $\mathcal{U}$ on $X\times X$,
whose members are called *entourages*, such that every entourage contains
the diagonal, $V^{-1}=\{(y,x):(x,y)\in V\}$ is an entourage whenever $V$ is,
and for every entourage $V$ there is an entourage $W$ with $W\circ W\subseteq V$
(Chapter II, §1, no. 1, Definition 1 of {cite}`Bourbaki1989`). The sets
$V(x)=\{y:(x,y)\in V\}$, for entourages $V$, are the neighbourhoods of $x$ for
a unique topology, the topology of the uniformity
(Chapter II, §1, no. 2, Proposition 1 of {cite}`Bourbaki1989`). A map $f$ of
uniform spaces is *uniformly continuous* if for every entourage $V'$ of
the target there is an entourage $V$ of the source with $(f(x),f(y))\in V'$
whenever $(x,y)\in V$ (Chapter II, §2, no. 1, Definition 1 of {cite}`Bourbaki1989`).
:::

:::{prf:definition} Left, right, two-sided and Roelcke uniformities
:label: def-group-uniformities

Let $G$ be a topological group. The *right uniformity* of $G$ is the
uniformity with fundamental system of entourages the sets
$\{(x,y):yx^{-1}\in V\}$, and the *left uniformity* the one with the sets
$\{(x,y):x^{-1}y\in V\}$, for $V\in\mathcal{V}(e_G)$; both are compatible with
the topology of $G$, the neighbourhoods they give of $x$ being the sets $Vx$
and $xV$ (Chapter III, §3, no. 1, Definition 1 of {cite}`Bourbaki1989`). The least
upper bound of the two is again compatible with the topology; it is the
*two-sided uniformity*
(Chapter III, §3, Exercise 6 of {cite}`Bourbaki1989`). The greatest lower bound of
the two, called the *lower uniformity* by Roelcke and Dierolf, is the
*Roelcke uniformity*; for $U\in\mathcal{V}(e_G)$, the covers
$\{xU:x\in G\}$, $\{Ux:x\in G\}$, $\{xU\cap Ux:x\in G\}$ and
$\{UxU:x\in G\}$ are uniform for the left, right, two-sided and Roelcke
uniformities respectively and generate them (Section 1 of {cite}`Uspenskij2001`).
A bounded function $f\colon G\to\mathbb{C}$ is right uniformly continuous in
the sense of {prf:ref}`def-ruc` if and only if it is uniformly
continuous for the right uniformity ({prf:ref}`rem-ruc-conventions`).
:::

:::{prf:proposition}
:label: prop-uniformities-properties

Let $G$ be a topological group.

1. Left and right translations are isomorphisms of the right uniformity
   onto itself, and likewise of the left uniformity; inner automorphisms
   preserve both (Chapter III, §3, no. 1, Proposition 1 of {cite}`Bourbaki1989`).
1. The inversion $x\mapsto x^{-1}$ is an isomorphism of the right
   uniformity onto the left uniformity
   (Chapter III, §3, no. 1, Proposition 2 of {cite}`Bourbaki1989`).
1. Every continuous homomorphism of topological groups is uniformly
   continuous for the right uniformities, and for the left uniformities
   (Chapter III, §3, no. 1, Proposition 3 of {cite}`Bourbaki1989`).
1. The right uniformity induces on a subgroup its own right uniformity,
   and the right uniformity of a product is the product of the right
   uniformities; similarly for the left uniformity
   (Chapter III, §3, no. 2 of {cite}`Bourbaki1989`).
1. The left and right uniformities coincide if $G$ is commutative or
   compact (Chapter III, §3, no. 1 of {cite}`Bourbaki1989`).
1. The right uniformity is the only uniformity compatible with the topology
   of $G$ that has a fundamental system of entourages invariant under all maps
   $(x,y)\mapsto(xa,ya)$ (Chapter III, §3, Exercise 1 of {cite}`Bourbaki1989`).

:::

:::{prf:proposition}
:label: prop-equal-uniformities

For a topological group $G$ the following are equivalent
(Chapter III, §3, Exercise 3 of {cite}`Bourbaki1989`).

1. The left and right uniformities of $G$ coincide.
1. For every $V\in\mathcal{V}(e_G)$ there is $W\in\mathcal{V}(e_G)$ with
   $xWx^{-1}\subseteq V$ for all $x\in G$.
1. The inversion is uniformly continuous from $G$ with its right uniformity
   to itself.
1. The multiplication is uniformly continuous from one of the products of
   $G$ with its left or right uniformity with itself to $G$ with its left or
   right uniformity.

For metrizable groups, compare condition (ii) with Klee's theorem
({prf:ref}`thm-klee`).
:::

:::{prf:example}
:label: ex-distinct-uniformities

By an exercise of Bourbaki, $\mathrm{GL}(2,\mathbb{R})$, with the sets $V_n$ of
matrices
$\begin{pmatrix}x&y\\z&t\end{pmatrix}$ with $|x-1|<1/n$, $|y|<1/n$,
$|z|<1/n$ and $|t-1|<1/n$ as a basis of neighbourhoods of the identity, is a
locally compact group whose left and right uniformities are distinct
(Chapter III, §3, Exercise 4 of {cite}`Bourbaki1989`). The left and right
uniformities of a product of topological groups coincide if and only if they
coincide on each factor (Chapter III, §3, no. 2 of {cite}`Bourbaki1989`).
:::

:::{prf:definition} Roelcke precompact groups
:label: def-roelcke-precompact

Let $G$ be a Hausdorff topological group. A uniform space is
*precompact* if its completion is compact, equivalently if every uniform
cover has a finite subcover. The group $G$ is precompact for its left
uniformity if and only if it is precompact for its right, or for its
two-sided, uniformity, if and only if it is a topological subgroup of a
compact group; and this holds if and only if for every $U\in\mathcal{V}(e_G)$
there is a finite $F\subseteq G$ with $UF=FU=G$. The group $G$ is
*Roelcke precompact* if it is precompact for its Roelcke uniformity, that
is, if for every $U\in\mathcal{V}(e_G)$ there is a finite $F\subseteq G$ with
$UFU=G$; the completion of $G$ for its Roelcke uniformity is its
*Roelcke completion*, a compactification of $G$ when $G$ is Roelcke
precompact (Section 1 of {cite}`Uspenskij2001`).
:::

:::{prf:example}
:label: ex-roelcke-precompact

Every precompact group is Roelcke precompact, but not conversely: the unitary
group of an infinite-dimensional Hilbert space and the group of all
permutations of an infinite discrete set,
both with the topology of pointwise convergence, are Roelcke precompact and
not precompact. Roelcke precompactness does not pass to subgroups; indeed
every Hausdorff topological group is a subgroup of a Roelcke precompact
group
(Section 1 of {cite}`Uspenskij2001`), where these results are credited to earlier
papers of Uspenskij and to Roelcke and Dierolf. If $X$ is a zero-dimensional
compact space whose non-empty clopen subsets are all homeomorphic to each
other, such as the Cantor set, then the group of homeomorphisms of $X$ with
the compact-open topology is Roelcke precompact, its Roelcke compactification
is the semigroup of closed relations on $X$ with domain and range $X$, and the
group is topologically simple and *minimal*, that is, it admits no
strictly coarser Hausdorff group topology
(Section 1 and Main Theorem 1.1 of {cite}`Uspenskij2001`).
:::
