(sec-hyperfinite-solvable-actions)=
# Hyperfiniteness of Borel actions of solvable groups

Every Borel action of a countable solvable group admits an increasing sequence of finite Borel equivalence relations whose union is the orbit relation. This exhaustion works at all points, with arbitrary stabilisers. In particular it applies when the commutator subgroup is abelian, the case of metabelian groups.

Throughout, $G$ is countable and acts on a standard Borel space $X$ by Borel maps. Write $E$ for its orbit relation. It is countable Borel since it is the union of the graphs of the translations. Recall from {prf:ref}`def-solvable-group` that $G$ is solvable if the series $G^{(0)}=G$, $G^{(n+1)}=[G^{(n)},G^{(n)}]$ reaches the trivial subgroup.

:::{prf:lemma} Bounded comparisons of repeated records
:label: lem-solvable-repeated-records

Suppose $G$ is solvable and $f:X\to 2^{\mathbb N}$ is Borel. There are finite sets $D_p\subseteq G$ and increasing Borel equivalence relations $R_p\subseteq E$ covering $E$ with the following property. If $x\mathrel{R_p}y$ then some $g\in D_p$ satisfies, for every $h\geq2\cdot12^p$,
$$
 f(y)(j)=f(gx)(j)\qquad(0\leq j<h).
$$
:::

This is the specialisation of an induction on derived length to a record which repeats $f(x)$ at every date. The deeper induction allows records with inactive dates. Starting at the end of a sufficiently long active interval, a comparison checks the entries through that date at the next date, in particular at the identity of the group. Here every date is active. Entry zero records activity and entry $j+1$ records bit $j$. For a comparison of denominator $12^p$, any $h\geq2\cdot12^p$ is an admissible starting date. The possible translations form a finite ball for an integer length on $G$.

One difficulty in this induction is that the orbit space of an abelian normal subgroup $A$ need not be standard Borel. For $Q=G/A$ one can instead work on $X\times Q$. Choose a section $\sigma:Q\to G$ and read $(x,u)$ at the point $\sigma(u)x$. If $\pi:G\to Q$ denotes the quotient, the points read at $(gx,u)$ and $(x,u\pi(g))$ differ by the translation
$$
 \sigma(u)g\sigma(u\pi(g))^{-1}\in A.
$$
Thus comparisons in the quotient leave a comparison inside the abelian subgroup. The induction controls the possible returns by finite lists of translations.

:::{prf:theorem} Solvable actions
:label: thm-solvable-orbit-hyperfinite

If $G$ is solvable, then $E$ is hyperfinite. In fact there are finite sets $D_p\subseteq G$ and an increasing exhaustion by Borel equivalence relations $R_p$ with $[x]_{R_p}\subseteq D_p x$ for every $p$ and $x$.
:::

:::{prf:proof}
Choose a Borel injection $f:X\to 2^{\mathbb N}$ by {prf:ref}`thm-isomorphism-theorem`. For $x\mathrel{R_p}y$, use the same $g$ from {prf:ref}`lem-solvable-repeated-records` for all $h$. For each $j$ choose $h$ larger than $j$ and at least $2\cdot12^p$. It follows that $f(y)=f(gx)$, so $y=gx$. Thus each class has at most $|D_p|$ elements. The union is $E$ by the lemma.
:::

:::{prf:corollary} Metabelian actions
:label: cor-metabelian-orbit-hyperfinite

If $[G,G]$ is abelian then $E$ is hyperfinite.
:::

:::{prf:proof}
Since $G^{(2)}=[[G,G],[G,G]]=1$, {prf:ref}`thm-solvable-orbit-hyperfinite` applies.
:::

A direct construction in the metabelian case gives two families of approximations on different parts of $X$. The next lemma explains how to combine them even if the parts are not invariant.

:::{prf:lemma} Combining two pointwise exhaustions
:label: lem-two-hyperfinite-exhaustions

Let $U\subseteq X$ be Borel. For each of $U$ and $X\setminus U$ suppose there is a sequence of finite Borel equivalence relations on that part, contained in the restriction of $E$, such that every related pair in the part belongs to all sufficiently late terms. Then $E$ is hyperfinite.
:::

:::{prf:proof}
Replace the $n$th term in each sequence by the intersection of all terms from $n$ onwards. These intersections are Borel and finite because each is contained in the $n$th term. They increase and exhaust the respective restrictions. Call them $P_n$ on $U$ and $Q_n$ off $U$.

Enumerate $G$ as $(g_i)_{i\geq0}$, allowing repetitions. The saturation $Z=\bigcup_i g_i^{-1}U$ is invariant and Borel. On $Z$ let $i(x)$ be the first index with $g_{i(x)}x\in U$ and put $r(x)=g_{i(x)}x$. Both maps are Borel. At stage $n$ pull $P_n$ back along $r$ on $\{x\in Z:i(x)\leq n\}$ and leave the other points of $Z$ as singletons. Each fibre of this restricted map has at most $n+1$ elements, since a given image $z$ has only the candidates $g_i^{-1}z$ with $i\leq n$. Hence the pullback classes are finite. On $X\setminus Z$ use the restriction of $Q_n$.

The resulting relations are increasing Borel subrelations of $E$. Related points in $Z$ eventually have both indices in range and their images eventually lie in a common $P_n$-class. Outside $Z$ the assertion follows from the exhaustion by $Q_n$. Invariance excludes mixed pairs.
:::

:::{prf:corollary} Subrelations of solvable orbits
:label: cor-solvable-orbit-subrelation

Every Borel equivalence relation contained in the orbit relation of such a solvable action is generated by a single Borel automorphism. If it is not smooth it is Borel bireducible with $E_0$.
:::

:::{prf:proof}
Intersect the given relation with each term of the exhaustion in {prf:ref}`thm-solvable-orbit-hyperfinite`. The intersections still have finite classes and their union is the given relation. Both conclusions follow from {prf:ref}`thm-djk`.
:::

% history

RayjunWang's unreviewed 2026 repositories give separate constructions for metabelian groups {cite}`WangMetabelian2026` and solvable groups {cite}`WangSolvable2026`. The argument combining two exhaustions follows the first construction. The induction on records and its application to injective labels follow the second. Exposition by LogicArtificialis.

% formalisation-note

The [solvable action theorem](https://github.com/RayjunWang/Solvable/blob/f77a9a1c476fbcf16dda19bcd879a7f0be019a7d/SolvableHyperfinite.lean#L14-L18) uses [induction on derived length](https://github.com/RayjunWang/Solvable/blob/f77a9a1c476fbcf16dda19bcd879a7f0be019a7d/SolvableProof/Induction.lean#L65-L76) and [repeated records](https://github.com/RayjunWang/Solvable/blob/f77a9a1c476fbcf16dda19bcd879a7f0be019a7d/SolvableProof/Orbit.lean#L46-L56). The [metabelian action theorem](https://github.com/RayjunWang/Metabelian/blob/beb90e87f6dde28fdc9d80facb9fbb8351e7af50/MetabelianHyperfinite.lean#L13-L32) uses [two exhaustions](https://github.com/RayjunWang/Metabelian/blob/beb90e87f6dde28fdc9d80facb9fbb8351e7af50/MetabelianProof/Assembly.lean#L26-L33). Mathlib defines the [derived series](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/GroupTheory/Solvable.lean#L52) and [solvability](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/GroupTheory/Solvable.lean#L145). Tau Ceti characterises [derived length exactly two](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/GroupTheory/Solvable/DerivedLength.lean#L147-L151) and proves that [Borel equivariant injections reduce orbit relations](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelAction.lean#L45-L49).
