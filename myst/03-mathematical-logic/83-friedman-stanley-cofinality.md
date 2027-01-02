(sec-friedman-stanley-cofinality)=
# Friedman–Stanley cofinality without Borel completeness

A single Borel class of countable structures can classify every countable stage of the Friedman–Stanley hierarchy and still fail to classify countable graphs. The hierarchy uses countable sets at successors and products at limits. We describe these choices, show that the stages strictly increase, and give the cofinality result in {prf:ref}`thm-wang-fs-cofinality`.

:::{prf:definition} Product limits
:label: def-wang-fs-tower

Put $J_0$ equal to equality on Cantor space. For $\alpha<\omega_1$ take $J_{\alpha+1}$ to be $J_\alpha^+$ with one extra isolated point forming a class of its own. This point codes the empty set. All other codes are sequences, equivalent when they enumerate the same set of $J_\alpha$-classes. At each nonzero countable limit $\lambda$ fix a strictly increasing sequence $(\lambda_n)$ cofinal in $\lambda$ and put

$$
 J_\lambda=\prod_{n\in\mathbb N}J_{\lambda_n},
$$

with coordinatewise equivalence on the product of the code spaces.
:::

:::{prf:proposition} Independence of the cofinal sequences
:label: prop-wang-fs-stages

Each $J_\alpha$ is a Borel equivalence relation on a standard Borel space. Its Borel degree is independent of the chosen sequences, and $J_\alpha<_B J_\beta$ whenever $\alpha<\beta<\omega_1$.
:::

:::{prf:proof}
Induct on the stage. The spaces can be given Polish topologies by taking products and disjoint sums. The jump test is a countable intersection of countable unions of Borel tests and the limit test a countable intersection. Constant sequences embed the previous stage at successors. At a limit, any earlier stage reduces to some factor by induction and cofinality. Vary that factor alone, fixing points in all others. This proves monotonicity for each system of choices. Every stage has at least two classes, so {prf:ref}`thm-jump-increases` gives strictness at successors even before adjoining the empty set. Monotonicity then gives strictness for every pair.

Compare two systems by induction. At successors use the previous reductions term by term and send the empty code to the empty code. At a limit with sequences $(\lambda_n)$ and $(\gamma_m)$ choose strictly increasing indices $m(n)$ with $\lambda_n\leq\gamma_{m(n)}$. By induction and monotonicity reduce the first system's $n$th factor to the second system's $m(n)$th factor. Combine these maps, holding unused coordinates constant. This is a Borel reduction, and the same construction applies in the other direction.
:::

:::{prf:definition} Bounded trees
:label: def-wang-bounded-trees

For $0<\alpha<\omega_1$, write $I_\alpha$ for isomorphism of trees in $\mathrm{Tr}$ admitting an assignment of ordinals below $\alpha$ to their nodes that strictly decreases from parent to child. Isomorphisms are bijections preserving and reflecting the child relation. The empty tree is allowed. At $\alpha=1$ the only possibilities are the empty tree and the tree consisting of its root.
:::

The domain of $I_\alpha$ is Borel. For each finite string $s$, test whether it is absent or the subtree rooted at $s$ admits such an assignment below $\alpha$. At zero only absence qualifies. At a positive stage a present node qualifies precisely when for some $\beta<\alpha$ every immediate successor passes the test at $\beta$. Indeed one may assign $\beta$ to the node and combine the assignments below its children. The tests are Borel by induction using countable unions and intersections. Apply the test at the empty string.

:::{prf:lemma} Three coding results
:label: lem-wang-fs-coding

For every countable $\alpha$, $J_\alpha$ reduces to $E_{\pi(G)}$ on $S_\infty$ for some closed subgroup $G$ of $S_\infty$ and continuous injective homomorphism $\pi\colon G\to S_\infty$ with Borel image.

There is one invariant Borel class $\mathcal K$ of structures on $\mathbb N$ in a countable relational language such that every such image coset relation reduces to isomorphism on $\mathcal K$, while isomorphism of simple undirected graphs on $\mathbb N$ does not.

For each positive countable $\alpha$, $I_\alpha$ reduces to $J_\beta$ for some countable $\beta$.
:::

We use these coding results without proof. The distinction between a closed subgroup and its image matters. To keep track of the map one can act on two copies of $\mathbb N$, by $g$ on the first and by $\pi(g)$ on the second. The resulting subgroup is closed by continuity and closedness of $G$. On the second copy one sees exactly the image. In the construction of $\mathcal K$ a real parameter codes a dense sequence in a closed group, and markers enumerate a distinguished set. Isomorphism within each fixed parameter is Borel.

:::{prf:theorem} Cofinality without completeness
:label: thm-wang-fs-cofinality

Some invariant Borel class of countable relational structures admits Borel reductions to its isomorphism relation from every $J_\alpha$ and every $I_\alpha$ in their respective ranges, yet is not Borel complete.
:::

:::{prf:proof}
Use the same $\mathcal K$ throughout {prf:ref}`lem-wang-fs-coding`. For each stage compose its reduction to the cosets with the reduction from the cosets to isomorphism on $\mathcal K$. {prf:ref}`prop-wang-fs-stages` allows any cofinal sequences. Precompose with the tree reductions for the last assertion about trees. Borel completeness would give a reduction of graph isomorphism by {prf:ref}`thm-graphs-complete`, contrary to the lemma.
:::

:::{prf:corollary} No bound by a single stage
:label: cor-wang-fs-no-stage

The isomorphism relation just obtained is strictly above every $J_\alpha$ and strictly below graph isomorphism.
:::

:::{prf:proof}
A reduction back to $J_\alpha$ would put $J_{\alpha+1}$ below $J_\alpha$, contradicting {prf:ref}`prop-wang-fs-stages`. Every invariant Borel class reduces to graph isomorphism by {prf:ref}`thm-graphs-complete`, and the reverse reduction has been excluded.
:::

% history

Friedman and Stanley introduced the hierarchy in the form of {prf:ref}`def-wang-bounded-trees`, as
isomorphism of the well-founded trees of bounded countable rank, and showed that it is strictly
increasing (p. 899 and Section 1.2, pp. 901–902 of {cite}`FriedmanStanley1989`). They asked
whether a class of countable structures to which all stages reduce must be Borel complete (p. 899
of {cite}`FriedmanStanley1989`). Shelah and Ulrich repeat the question on p. 2 of the version
arXiv:1804.08152v1 of their paper {cite:p}`ShelahUlrich2019`.

Louveau iterates the jump through the countable ordinals, from equality on Cantor space (p. 151 of
{cite}`Louveau1994`). At limits Harvey Friedman takes disjoint unions of the earlier stages (p. 62
of {cite}`Friedman2000`), as in Kanovei's book (Example 4.2.3, pp. 53–54 of {cite}`Kanovei2008`),
and Gao takes the product of all of them (Notation 12.2.6, p. 281 of {cite}`Gao2009`). No Borel
equivalence relation lies above all stages of such a hierarchy: this is a theorem of Harrington,
reported by Louveau (p. 152 of {cite}`Louveau1994`) and derived from potential classes by Hjorth,
Kechris, and Louveau (Corollary 5.11, p. 94 of {cite}`HKL1998`). Friedman proved that every Borel
equivalence relation that is classifiable by countable structures reduces to one of the stages
(Theorem 1.5, pp. 64–65 of {cite}`Friedman2000`), so that, the hierarchy being strict, the
isomorphism relation of {prf:ref}`thm-wang-fs-cofinality` cannot be Borel (Remark 5.2, p. 23 of
{cite}`WangFriedmanStanleyPreprint2026`).

Ruijun Wang's preprint of 3 November 2026, which has not been refereed, answers the question of
Friedman and Stanley in the negative: {prf:ref}`thm-wang-fs-cofinality` is its Theorem 1.2 (p. 2
of {cite}`WangFriedmanStanleyPreprint2026`). The three parts of {prf:ref}`lem-wang-fs-coding` are
its Theorem 4.1, its Proposition 3.2 with Theorem 3.7, and its Proposition 4.15. The proof in Lean
is in a repository, which states the cofinality and the graph obstruction together (Theorem 1.2 of
{cite}`WangFriedmanStanley2026`). The exposition is by LogicArtificialis.

% formalisation-note

Wang's Lean files give the
[tower](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/Definitions/Def_FSCofinalityHierarchy20261102.lean#L97-L113),
[coset reduction](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/Solutions/CosetCofinality.lean#L7-L15),
[invariant class](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/FSCofinalityProof/ParameterClassDefinition.lean#L21-L50),
[image reduction](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/FSCofinalityProof/ParameterClassGraphCapture.lean#L36-L40),
[graph obstruction](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/FSCofinalityProof/ParameterClassFibers.lean#L100-L102),
[tree classifiers](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/FSCofinalityProof/TreeClassifiers.lean#L127),
and
[combined theorem](https://github.com/RayjunWang/FriedmanStanley/blob/ed09360fe124a7b066315efff8647899e0e55934/Solutions/Main.lean#L7-L29).
Mathlib proves
[countable cofinality for countable nonzero limit ordinals](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean#L125).
Tau Ceti proves
[transitivity of reductions](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/SetTheory/Descriptive/BorelReducibility.lean#L240-L242).