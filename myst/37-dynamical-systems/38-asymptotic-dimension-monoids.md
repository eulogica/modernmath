(sec-asymptotic-dimension-monoids)=
# Asymptotic dimension of commutative monoid actions

Commuting maps need not be invertible. Even so, a separate bound on the sizes of the fibres of each generator gives a uniform bound on the dimension of the resulting graph at large scales.

:::{prf:definition} Bounded fibres and partitions at a scale
:label: def-monoid-asymptotic-dimension

Let a finitely generated commutative monoid $M$ act on a set $X$. Write $mx$ for the image of $x$ under $m$, so $0x=x$ and $(m+n)x=m(nx)$. The action is bounded-to-one if for each $m$ there is a finite bound on the cardinalities of the fibres of $x\mapsto mx$. Let $r$ be the rational dimension of the group completion tensored with $\mathbb Q$.

For a finite generating set $S$, join each $x$ to each distinct $sx$ for $s\in S$. Use undirected path distance, infinite across components. The asymptotic dimension is at most $n$ if for each integer $s\geq1$ there is a partition into sets of uniformly bounded diameter such that each closed ball of radius $s$ meets at most $n+1$ parts. In the Borel version on a standard Borel space the action maps and the equivalence relation of each partition must be Borel.
:::

:::{prf:lemma} Independence of generators
:label: lem-monoid-change-generators

One can test the fibre condition on the generators. The dimension bounds in the definition are independent of the chosen finite generating set.
:::

:::{prf:proof}

A composite of two maps with fibre bounds $a,b$ has fibre bound $ab$, by taking inverse images in two steps. For two generating sets choose $L\geq1$ so that every generator in either set is a sum of at most $L$ generators in the other. Each edge becomes a path of length at most $L$, also when traversed backwards. A partition at scale $Ls$ for the first distance works at scale $s$ for the second, and its diameter bound increases by at most the factor $L$. This uses the same partition, so preserves Borelness.
:::

:::{prf:theorem} A bound in terms of the rank
:label: thm-monoid-rank-asdim

Every bounded-to-one action of a finitely generated commutative monoid of rank $r$ has asymptotic dimension at most

$$
 N_r=\sum_{j=1}^r3^j=\frac{3^{r+1}-3}{2}.
$$

For a bounded-to-one Borel action the same upper bound holds for Borel asymptotic dimension. Neither assertion requires freeness.
:::

The ordinary estimate uses reduction to a lattice and induction on rank. The Borel conclusion uses a separate comparison theorem. The following application requires no information about the relations among the given maps beyond commutation.

:::{prf:corollary} Commuting maps
:label: cor-commuting-asdim

The graph of $d$ commuting Borel self-maps with uniformly bounded finite fibres on a standard Borel space has Borel asymptotic dimension at most $N_d$.
:::

:::{prf:proof}

Let the standard generators of $\mathbb N^d$ act by the given maps. Commutation gives an action and {prf:ref}`lem-monoid-change-generators` gives the fibre condition. The group completion is $\mathbb Z^d$. Apply {prf:ref}`thm-monoid-rank-asdim`.
:::

% history

The bound and its Borel consequence are from Ruijun Wang's unrefereed preprint {cite}`WangAsdim2026`. He credits AI assistance in the proof and reports reviewing the generated material. His Lean project {cite}`WangFinAsdim2026` treats the ordinary estimate. The exposition is by LogicArtificialis.

% formalisation-note

Wang formalises the [partition definition](https://github.com/RayjunWang/FinAsdim/blob/98da7b7db98da000690b32a56bca4d86316106b2/FiniteAsdim/Metric.lean#L62-L70) and the [ordinary bound](https://github.com/RayjunWang/FinAsdim/blob/98da7b7db98da000690b32a56bca4d86316106b2/FiniteAsdim/Theorem.lean#L63-L85). This does not establish the Borel comparison in Lean. Mathlib defines [extended graph distance](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/SimpleGraph/Metric.lean#L54-L64). Tau Ceti gives [steps along shortest paths](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Combinatorics/SimpleGraph/Metric.lean#L69-L86) for its natural-valued counterpart.
