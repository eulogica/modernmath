(sec-partial-automorphisms-posets)=
# Partial automorphisms of finite ordered sets

A partial automorphism can specify where a point goes without specifying where its image goes. Two extensions can make incompatible choices. Weak amalgamation asks whether one can first enlarge the system so that later extensions always agree on the original points after embedding in a common system.

:::{prf:definition} Systems and witnesses
:label: def-poset-witness

Fix $n\geq1$. A system is a finite partially ordered set $B$ with $n$ partial automorphisms. Each is an isomorphism between two induced suborders. An embedding is an order embedding preserving the graph of each map. It may send a point outside the domain to one where the larger map is defined.

A witness for $B$ is an embedding $e$ into a finite system $E$ such that for any two embeddings $f_i$ of $E$ into finite systems $C_i$, there are embeddings $g_i$ of $C_i$ into a common finite system with $g_1f_1e=g_2f_2e$. The equality is required only on $B$.
:::

:::{prf:proposition} Joint embedding and an obstruction
:label: prop-joint-poset-systems

Any two systems embed in a common system. The identity on a one-point system with empty partial maps need not be a witness.
:::

:::{prf:proof}

Take the disjoint union with no comparisons between the components and the union of each pair of maps. For the second assertion, in one extension let the first map fix the old point. In another let it send the old point to a distinct new point. In an amalgam identifying the old points the map would have to take two values there. Injectivity of the second embedding keeps those values distinct.
:::

:::{prf:theorem} Weak amalgamation with a size bound
:label: thm-poset-witness

Every nonempty system on $b$ points has a witness on exactly $2b+4nc$ points, where $c$ is the number of downward closed subsets, including the empty set. In particular $2b+4n2^b$ points suffice. For the empty system the identity is a witness.
:::

The cited construction controls extensions by recording cuts. The upper estimate uses only that each cut is a subset. For an empty base the conclusion also follows directly from {prf:ref}`prop-joint-poset-systems`.

:::{prf:corollary} Bounded width
:label: cor-poset-width-witness

If no set of pairwise incomparable points has more than $w$ elements, then for $b\geq1$ a witness can be found with at most

$$
 2b+4n\sum_{j=0}^w\binom bj
$$

points. For fixed $n,w$ the bound is polynomial in $b$.
:::

:::{prf:proof}

A downward closed subset is determined by its maximal points, since every point of the subset lies below a maximal one by finiteness. The maximal points are pairwise incomparable. Count their possible sets and apply {prf:ref}`thm-poset-witness`.
:::

% history

Ruijun Wang's unrefereed Lean development {cite}`WangRandomPoset2026` contains the finite-system theorem. The count by maximal points gives the width refinement here. The exposition is by LogicArtificialis.

% formalisation-note

Wang defines [partial automorphisms](https://github.com/RayjunWang/RandomPoset/blob/2af728b4bb30be8c512edd4d52f89aee19dd123e/RandomPoset/Basic.lean#L21-L32), [witnesses](https://github.com/RayjunWang/RandomPoset/blob/2af728b4bb30be8c512edd4d52f89aee19dd123e/RandomPoset/Basic.lean#L149-L159) and [cuts](https://github.com/RayjunWang/RandomPoset/blob/2af728b4bb30be8c512edd4d52f89aee19dd123e/RandomPoset/Development.lean#L44-L47), and proves [the finite-system theorem](https://github.com/RayjunWang/RandomPoset/blob/2af728b4bb30be8c512edd4d52f89aee19dd123e/RandomPoset/Theorem1.lean#L97-L137). Mathlib relates [upper sets and lower sets by complementation](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Order/UpperLower/Basic.lean#L43-L54). Tau Ceti identifies [upper sets with antichains](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Order/UpperLower.lean#L90-L107) under well-foundedness. Apply this to the opposite order for cuts in a finite order.
