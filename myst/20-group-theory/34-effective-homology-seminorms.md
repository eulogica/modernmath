(sec-effective-homology-seminorms)=
# Computing upper bounds for homology seminorms

A short cycle gives an upper bound for the cost of a homology class. What if we cannot even decide whether two words in the generators of the group are equal? We can still recognise every true equality eventually. This suffices to approximate the cost from above, simultaneously in every degree.

:::{prf:definition} Effective upper bounds
:label: def-right-computable-seminorm

A nonnegative real number is *right-computable* if it is the limit of a computable nonincreasing sequence of rational numbers. Write $\mathcal R$ for the set of these numbers. A sequence of abelian groups $A_d$, $d\geq1$, has a *common enumerable presentation* if one algorithm lists generators and integral relations with their degree labels. A seminorm $p_d$ on $A_d$ is a nonnegative subadditive function satisfying $p_d(mx)=|m|p_d(x)$ for every integer $m$. The seminorms are *uniformly right-computable* if a single algorithm, given $d$ and a finite integral expression in named generators of $A_d$, produces rational upper bounds decreasing to its seminorm.
:::

The algorithm need supply no rate of convergence. For instance, start with the bound $1$ and change it to $0$ if a given program halts. The limit is either $0$ or $1$, but determining it from the program would decide the halting problem ({prf:ref}`thm-halting-problem`).

:::{prf:definition} Cost of an integral class
:label: def-integral-class-cost

For a group $G$ write $H_d(G)=H_d(G;\mathbb Z)$ with trivial coefficients. The *cost* $p_d(x)$ of $x\in H_d(G)$ is the $\ell^1$-seminorm of its image in $H_d(G;\mathbb R)$. In the bar complex, use finite chains and the sum of absolute coefficients after collecting equal tuples. For an integral cycle $z$ representing $x$ we have

$$
 p_d(x)=\inf_{b\in C_{d+1}(G;\mathbb R)}\|z+\partial b\|_1 .
$$

:::

In particular the coefficients in the infimum are real even when the class is integral. Completing the chain spaces before taking homology leads to the different question on [](#sec-l1-homology-of-groups).

:::{prf:proposition} Upper approximation by searches
:label: prop-bar-upper-approximation

For a finitely presented group the positive integral homology groups have a common enumerable presentation with uniformly right-computable costs. The cost in degree one vanishes.
:::

:::{prf:proof}

List products of conjugates of the defining relators and their inverses in the free group. This lists witnesses to every equality between words. For a finite integral chain, a partition of the terms into blocks with equal tuples and coefficient sum zero in each block witnesses that the chain vanishes. We can search for the partition and the equality witnesses together.

Enumerate finite integral chains with witnesses that their boundaries vanish, using these cycles as generators. Enumerate as relations the finite integral combinations of generators for which a chain one degree higher has the given combination as boundary, again with equality witnesses. Every relation in homology has such a witness. Run all searches in parallel, giving each successively more time.

For a named cycle $z$ start with the sum of the absolute values of its written coefficients. Enumerate finite rational chains $b$ and all certified ways of collecting equal terms in $z+\partial b$. Each resulting sum is an upper bound, since further identifications can only decrease it. For each fixed rational chain the complete collection eventually occurs. Every real chain can be approximated on its finite support by rational chains, and taking its boundary increases the $\ell^1$-norm by at most the factor $d+2$. Thus the running minima converge to the required infimum.

Finally, in degree one the bar boundary of $[g\mid h]$ gives $[gh]=[g]+[h]$ in homology. In real homology the image of $[g]$ is represented by $[g^m]/m$ for all $m\geq1$. Their norms tend to zero, and these classes generate.
:::

:::{prf:example} A divisible group
:label: ex-enumerable-rational-cost

The generators $x_j$ for $j\geq1$ and relations $(j+1)x_{j+1}=x_j$ present $\mathbb Q$ by $x_j\mapsto 1/j!$. Indeed, rewrite every finite sum as a multiple of the generator of largest index occurring in it. The image detects whether that multiple is zero. For any $r\in\mathcal R$ the seminorm $q\mapsto r|q|$ has effective upper bounds obtained by multiplying those for $r$ by $|q|$.
:::

% history

The upper approximation argument is the necessity part of Theorem B of Luca Blanchi's unrefereed preprint of December 2026 {cite}`BlanchiHomology2026`. The preprint credits AI systems working under his direction with the mathematics, writing, and review, and reports no human review. The example spells out the relations in his example of third homology isomorphic to the rationals. The exposition is by LogicArtificialis.

% formalisation-note

Mathlib defines the [bar differential](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RepresentationTheory/Homological/GroupHomology/Basic.lean#L124-L143) and [group homology](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RepresentationTheory/Homological/GroupHomology/Basic.lean#L226-L227). Tau Ceti defines the [seminorm on simplicial homology](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/AlgebraicTopology/SimplicialSet/Homology/L1Norm.lean#L153-L160). These declarations do not implement the enumeration in {prf:ref}`prop-bar-upper-approximation`.
