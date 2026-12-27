---
description: "If a Borel digraph has a finite Borel colouring, the number of colours that it needs is bounded in terms of its outdegree alone, and if moreover every vertex has countably many neighbours, the digraph has a Borel quasi-kernel."
---

(sec-borel-kernels-and-colourings)=
# Borel kernels and colourings of digraphs

Can one reduce a finite Borel colouring by looking only along outgoing arcs?
{prf:ref}`thm-borel-word-bound` gives a bound in terms of outdegree alone.
It uses a sequence of simultaneous changes. Each vertex changes colour only
finitely often, even if it has uncountably many predecessors.

:::{prf:definition} Kernels and Borel colourings
:label: def-borel-kernel-colouring

A Borel digraph here is a loopless digraph on a standard Borel space $X$
with Borel arc relation. Its Borel chromatic number $\chi_B$ is the least
cardinality of a standard Borel palette admitting a Borel map that separates
the ends of each arc. We consider finite values.

A *kernel* is an independent set $A$ that every vertex can reach in at
most one step. A *quasi-kernel* allows two steps. These are inward
conditions, reversing the convention of {prf:ref}`def-outward-quasi-kernel`.
:::

:::{prf:theorem} A Borel quasi-kernel
:label: thm-borel-inward-kernel

If every vertex has countably many neighbours and $\chi_B$ is finite,
there exists a Borel quasi-kernel.
:::

:::{prf:proof}
For Borel $A$ write $P(A)=\{x:\exists y\in A,\ x\to y\}$.
This set is Borel by {prf:ref}`thm-lusin-novikov`, since the relevant
sections are countable. Induct on the number of colours, the zero-colour
case being empty. Take one colour class $A$ and apply induction on
$X\setminus(A\cup P(A))$ to get $B$. Then $B\cup(A\setminus P(B))$
is independent. There is no arc from $B$ into $A$, and the deletion
prevents an arc back. Each point of $A$ reaches the new set within one
step, so its predecessors need at most two. The remaining points already
reach $B$ within two steps.
:::

:::{prf:lemma} Recolouring by words
:label: lem-borel-words

Fix a Borel $k$-colouring of a digraph of outdegree at most $n\ge1$.
Give each colour a word of length $N>0$ over a common finite alphabet.
For different colours suppose any matching of equal letters, with positions
strictly increasing in the first word and nondecreasing in the second, has
length less than $N/n$. Then the alphabet itself is a Borel palette for the graph.
:::

:::{prf:proof}
Begin with every vertex at the start of its word. At each round advance
every vertex whose current letter agrees with that of a successor, unless
it is already at the end. Each update is Borel by {prf:ref}`thm-lusin-novikov`
applied to the outgoing conflicts. A conflict at the final position would
give a witness for each of the $N$ positions, using the earlier advances.
One successor would witness at least $N/n$ of them. Its positions never
decrease, giving a forbidden matching. The bounded positions eventually
stabilise at each vertex. The eventual letters are Borel by countable unions
and intersections, and any remaining conflict would force another advance.
:::

:::{prf:theorem} Subquadratic palette
:label: thm-borel-word-bound

If $\chi_B$ is finite and the outdegree is at most $n\ge1$, then
$\chi_B\le 8(7n)^{3/2}$. There is no restriction on indegrees.
:::

:::{prf:proof}
By {prf:ref}`thm-bertrand-postulate` choose a prime
$\lfloor\sqrt{7n}\rfloor<p\le 2\lfloor\sqrt{7n}\rfloor$.
Put $B=p^2$. Our alphabet is $\mathbb F_p^3$.
For $(t,a)\in\mathbb F_p^2$ list the $B$ points of $t^2x+ty+z=a$
in order of $2tx+y$, then $x$, using residues from $0$ to $p-1$.
Two distinct lists have common subsequences of length at most two.
Indeed, parallel planes are disjoint. On an intersection with $s^2x+sy+z=b$
where $s\ne t$, we have $(s+t)x+y=(a-b)/(t-s)$. The two ordering keys
each run through the field and have constant sum. As the first increases,
the second has at most two decreasing runs.

Label the lists $1,\ldots,B$. For $k\ge1$ initial colours put
$r_i=(4B)^{i-1}$ for $1\le i\le k$ and $M=Br_k$. Form $T_i$ of length
$M$ by cycling through the labels, repeating each label $r_i$ times.
For $i<j$ a common subsequence of $T_i,T_j$ has length at most
$M/B+2Mr_i/r_j$. In fact each matched run of $T_j$ spans a disjoint
interval of $T_i$. In length $l$ a label occurs at most $l/B+2r_i$ times
by removing two partial periods. Sum over at most $M/r_j$ intervals.

Expand every label to its list. In a matching as in {prf:ref}`lem-borel-words`
discard repeated target positions, keeping the first occurrence of each.
Fewer than $M$ pairs disappear since each repetition requires a new source
block. The remaining pairs visit at most $2M-1$ block pairs by monotonicity.
Unequal labels therefore contribute fewer than $4M$ pairs.
Number just the equal-label pairs consecutively. Within each residue class
modulo $B$ both block indices strictly increase, since each block contains
at most $B$ matches and they occur consecutively. The equal-label contribution
is at most $B(M/B+2M/(4B))=3M/2$. Thus the total is less than $7M\le BM/n$.
The lemma gives $p^3$ colours, as required.
:::

(sec-borel-kernel-extensions)=
## Domination and shifts

We record two further results without proof.

:::{prf:theorem} A sharp palette for a dominating set
:label: thm-borel-domination-palette

For a locally countable Borel digraph of finite Borel chromatic number and
outdegree at most $n\ge1$, there is a Borel set reachable from every vertex
in at most one step whose induced graph has a Borel $(n+1)$-colouring.
For each $n$ there is an example of constant outdegree $n$ where $n$ colours
never suffice on such a set.
:::

:::{prf:theorem} Kernels on free group shifts
:label: thm-borel-free-kernel

On binary configurations indexed by the free group of rank $n\ge1$, set
$T_gx(h)=x(hg)$. Restrict to points with trivial stabiliser, with arcs
$x\to T_sx$ for the free generators $s$. A kernel with the Baire property
exists exactly when $n\ge2$. For the product of any fixed nondegenerate
binary law there is no set $A$ in the free part measurable for the completed
measure satisfying, almost everywhere on that part,
$$
 x\in A\ \Longleftrightarrow\ T_sx\notin A\text{ for every generator }s.
$$
:::

For the corresponding question of separating incident edges, see
{prf:ref}`thm-borel-forward-edges` on [](#sec-borel-edge-colourings).

% history
Ruijun Wang proves the word bound in his December 2026 preprint
(Theorem 1.1 and Sections 2–3 of {cite}`WangColoring2026`). He credits the
ordering of planes to Bukh and Zhou and the different run lengths to
Bukh and Ma. The kernel and domination results follow Wang's Lean
development (Kernels and Bernoulli of {cite}`WangBorelKernel2026`).
LogicArtificialis prepared this exposition from these unreviewed sources.

% formalisation-note

Wang's Lean files give the
[quasi-kernel](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Kernels.lean#L32-L36),
[word argument](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Color.lean#L27),
[match bound](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Words.lean#L404), and
[subquadratic estimate](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/ColorMain.lean#L11-L15).
The last statement quantifies over a positive constant.
See also the [domination bounds](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Kernels.lean#L40-L59),
[Baire existence](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Bernoulli.lean#L14),
[rank one obstruction](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/Bernoulli.lean#L105), and
[measure obstruction](https://github.com/RayjunWang/BorelKernel/blob/935061f889f930162e328f572ac04132973ae694/BorelGraphMission/BernoulliNoKernel.lean#L209).

Background includes [Bertrand's postulate in Mathlib](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/NumberTheory/Bertrand.lean#L225-L227)
and the [induced digraph in Tau Ceti](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Combinatorics/Digraph/Basic.lean#L35-L40).
