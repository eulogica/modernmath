(sec-borel-upper-bounds)=
# Borel upper bounds for equivalence relations

Can a single Borel equivalence relation classify all equivalence relations whose graphs are countable unions of closed sets? On compact spaces bounded difference suffices. Allowing arbitrary Polish spaces rules out every Borel target, however high its graph lies in the Borel hierarchy.

We give the obstruction by trees ({prf:ref}`thm-wang-no-upper-bound`) and the stronger conclusion about the regularity of the reducing map available for targets with $F_\sigma$ graph ({prf:ref}`thm-wang-hilbert-obstruction`). [](#sec-reductions-on-conull-sets) considers restrictions to sets of full measure.

:::{prf:definition} Upper bound
:label: def-wang-upper-bound

An *upper bound* for a family of equivalence relations is an equivalence relation $F$ to which every member Borel reduces. It is *universal* for that family if it also belongs to it. We call $F$ Borel or $F_\sigma$ according to its graph. For a subgroup $H$ of a Polish group $G$ write $x\mathrel{E_H}y$ if $x^{-1}y\in H$. This is equality of left cosets. If $H$ is $F_\sigma$, so is $E_H$, by continuity of $(x,y)\mapsto x^{-1}y$.
:::

:::{prf:lemma} Trees with a branch
:label: lem-wang-ill-founded

Let $\mathrm{Tr}$ be the space of subsets of $\mathbb N^{<\mathbb N}$ closed under initial segments, with the product topology on their indicators. The set $\mathrm{IF}$ of trees containing every initial segment of some infinite sequence is not Borel.
:::

:::{prf:proof}
The space $\mathrm{Tr}$ is closed since failure of the initial segment condition has a finite witness. By {prf:ref}`thm-analytic-not-borel` and {prf:ref}`prop-analytic-projections` take a closed subset $D$ of the square of Baire space whose first projection is not Borel. Put $s\in T_x$ if $D$ meets the product of the cylinders determined by $x$ restricted to the first $|s|$ places and by $s$. This defines a continuous map $x\mapsto T_x$, since membership of each $s$ depends on only finitely many coordinates. A sequence $y$ is a branch of $T_x$ precisely when $(x,y)$ is in the closure of $D$, hence in $D$. The inverse image of $\mathrm{IF}$ is the chosen projection.
:::

:::{prf:lemma} Transfer by category
:label: lem-wang-category-transfer

Let $P$ be standard Borel, let $G,A_0,A_1,\ldots$ be Polish groups, and let $h_n(p,\cdot)\colon A_n\to G$ be continuous homomorphisms, Borel jointly in both variables. Write $H_p$ for the subgroup generated algebraically by their images. For a Borel map $z\colon P\to G$ put $M=\{p:z(p)\in H_p\}$. If one Borel equivalence relation on a Polish space bounds all $E_{H_p}$ for $p\notin M$, then $M$ is Borel.
:::

:::{prf:lemma} A family of subgroups
:label: lem-wang-tree-family

There are data as in {prf:ref}`lem-wang-category-transfer` with $P=\mathrm{Tr}$, $z$ constant, $M=\mathrm{IF}$, and $H_T$ an $F_\sigma$ subgroup whenever $T\notin\mathrm{IF}$.
:::

We use these two lemmas without proof. The first is a uniformity result. It makes no demand that the reductions depend measurably on $p$. In the second, two copies of the graph of a linear operator determined by the tree generate the subgroup in a central extension. The distinguished central element belongs to the subgroup exactly when the tree has a branch.

:::{prf:theorem} No Borel upper bound
:label: thm-wang-no-upper-bound

The $F_\sigma$ equivalence relations on Polish spaces have no Borel upper bound on a Polish space.
:::

:::{prf:proof}
Take the family of {prf:ref}`lem-wang-tree-family`. A proposed upper bound receives every $E_{H_T}$ for $T\notin\mathrm{IF}$ since these graphs are $F_\sigma$. {prf:ref}`lem-wang-category-transfer` would make $\mathrm{IF}$ Borel, contradicting {prf:ref}`lem-wang-ill-founded`.
:::

:::{prf:corollary} Countably many targets
:label: cor-wang-countable-targets

Given countably many Borel equivalence relations on Polish spaces, some single $F_\sigma$ coset relation on a Polish group reduces to none of them.
:::

:::{prf:proof}
Put the targets on disjoint open components with no equivalences between components. The sum is Polish by bounding complete metrics by one and putting distance two between components. The graph is Borel as a countable union. Each target reduces to this sum by inclusion. The preceding proof applied to the sum gives the required coset relation.
:::

:::{prf:theorem} Hilbert space obstruction
:label: thm-wang-hilbert-obstruction

For each $F_\sigma$ equivalence relation $F$ on a Polish space, some $F_\sigma$ real linear subspace $H$ of real $\ell^2$ has the property that no reduction of $E_H$ to $F$ is Baire measurable, meaning that inverse images of open sets have the Baire property. Here $\ell^2$ has its norm topology.
:::

We use this theorem without proof. Its argument assigns a countable bound to an iteration on a closed cover of the target graph. The source subspaces are built to exceed any prescribed countable bound.

:::{prf:corollary} The role of compactness
:label: cor-wang-compact-domains

Bounded difference is an upper bound for $F_\sigma$ equivalence relations on $\sigma$-compact Polish spaces. A coset relation as in {prf:ref}`thm-wang-hilbert-obstruction` can fail to reduce to any such relation.
:::

:::{prf:proof}
Intersect each closed piece of the graph with each square of an increasing compact exhaustion. The resulting countable compact cover permits application of {prf:ref}`thm-rosendal`. Apply {prf:ref}`thm-wang-hilbert-obstruction` to bounded difference, itself $F_\sigma$. A Borel reduction to any of the given relations would compose to a Borel reduction to bounded difference, hence to a Baire measurable one by {prf:ref}`prop-baire-property`.
:::

% history

Rosendal proved that bounded difference is bireducible with a complete $K_\sigma$ equivalence
relation (Theorem 17 and Proposition 19, pp. 1333–1335 of {cite}`Rosendal2005`), and asked whether
every $F_\sigma$ equivalence relation reduces to it (Problem 28, p. 1340 of {cite}`Rosendal2005`).
The completeness is credited there to Kechris and to Louveau and Rosendal. Gao proves directly
that every $K_\sigma$ equivalence relation reduces to bounded difference (Theorem 8.4.2, p. 195 of
{cite}`Gao2009`), and records the question (p. 196 of {cite}`Gao2009`).

Ruijun Wang's preprint of 22 October 2026, which has not been refereed, answers the question in
the negative: {prf:ref}`thm-wang-hilbert-obstruction` is its Theorem 1.1 (p. 2 of
{cite}`WangNoUniversalFSigmaPreprint2026`), and it concludes that bounded difference is not an
upper bound for all $F_\sigma$ relations (Corollary 8.1, p. 17 of
{cite}`WangNoUniversalFSigmaPreprint2026`). Wang's preprint of 2 November 2026, not refereed
either, treats arbitrary Borel targets: {prf:ref}`thm-wang-no-upper-bound` is its Theorem 1.1 (p.
2 of {cite}`WangNoBorelBound2026`), and {prf:ref}`lem-wang-category-transfer` and
{prf:ref}`lem-wang-tree-family` are its Lemmas 3.1 and 4.1. The proofs in Lean are in two
repositories of Wang, one for the Hilbert space obstruction (Theorem 1.1 of
{cite}`WangNoUniversalFSigma2026`) and one for Borel targets (Theorem 1 of
{cite}`WangNoUniversalBorelClass2026`).

{prf:ref}`lem-wang-ill-founded` is classical. In Kechris's book the set of the trees with a branch
is shown to be complete analytic (Theorem 27.1, p. 209 of {cite}`Kechris1995`). The exposition is
by LogicArtificialis.

% formalisation-note

Wang's Lean proofs cover the
[Hilbert space obstruction](https://github.com/RayjunWang/NoUniversalFSigma/blob/1f6ad34a59f59d690e77ffeb40c6613f0985e2d5/NoUniversalFSigma/Theorem1_1.lean#L15-L41),
[category transfer](https://github.com/RayjunWang/NoUniversalBorelClass/blob/2470c9fac8146e88f4e2f91d8d044b44703ae17c/NoBorelUpperBound/CategoryTransferFinal.lean#L14-L29),
[membership test](https://github.com/RayjunWang/NoUniversalBorelClass/blob/2470c9fac8146e88f4e2f91d8d044b44703ae17c/NoBorelUpperBound/ConstructionFamily.lean#L55-L77),
[subgroup complexity](https://github.com/RayjunWang/NoUniversalBorelClass/blob/2470c9fac8146e88f4e2f91d8d044b44703ae17c/NoBorelUpperBound/Construction.lean#L138-L151),
and
[absence of a Borel upper bound](https://github.com/RayjunWang/NoUniversalBorelClass/blob/2470c9fac8146e88f4e2f91d8d044b44703ae17c/NoBorelUpperBound/Main.lean#L24-L54).
Mathlib defines
[standard Borel spaces](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Constructions/Polish/Basic.lean#L84)
and Tau Ceti defines
[Borel reducibility](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelReducibility.lean#L213-L214).