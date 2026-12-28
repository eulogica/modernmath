(sec-prescribing-group-homology)=
# Prescribing the integral homology of a group

Can one prescribe the integral homology groups in every positive degree and also prescribe the costs of their classes? Finite presentation constrains the first two degrees. In higher degrees one can even ask for divisible groups, with given costs on elements related by division. The distinction between a list of independent elements and a presentation is essential here.

We give the two realisation criteria ({prf:ref}`thm-finite-skeleton-homology` and {prf:ref}`thm-prescribed-homology-costs`) and deduce the existence of a single group containing all the prescribed summands ({prf:ref}`prop-universal-homology-summands`). The criteria are used as external results. The costs and the effectiveness conditions are those of [](#sec-effective-homology-seminorms).

:::{prf:definition} Finite skeleton condition
:label: def-finite-skeleton-group

A group is of *type $F_n$* if it is the fundamental group of a connected CW complex with contractible universal cover and finitely many cells of dimension at most $n$.
:::

:::{prf:theorem} Integral realisation
:label: thm-finite-skeleton-homology

Fix an integer $n\geq2$. A sequence $(A_i)_{i\geq1}$ of abelian groups occurs as the integral homology in positive degrees of one group of type $F_n$ if and only if it has a common enumerable presentation and $A_1,\ldots,A_n$ are finitely generated.
:::

The finiteness condition comes from the cellular chain groups up to degree $n$. The reverse direction separates the first $n$ groups from the tail. For the tail the construction first realises $A_{n+j-1}$ in degrees $j\geq2$ in a finitely generated perfect group. Doubling over this group inside an acyclic group shifts the positive homology up one degree. After $n-1$ such shifts the tail is in place. The construction of the initial group, the embeddings with controlled finiteness, and the separate construction for the first $n$ groups are the substantial inputs here.

:::{prf:theorem} Realisation with costs
:label: thm-prescribed-homology-costs

Let $(A_i,p_i)_{i\geq1}$ be a sequence of seminormed abelian groups. There exist a finitely presented group $G$ and cost-preserving isomorphisms $A_i\to H_i(G;\mathbb Z)$ in every positive degree if and only if $A_1,A_2$ are finitely generated, $p_1=0$, and the groups have a common enumerable presentation with uniformly right-computable seminorms.
:::

{prf:ref}`prop-bar-upper-approximation` explains the effective restriction. The converse needs more than an abstract homology isomorphism. The construction encodes the costs by invariant measures, builds cycles from marked tori, and uses bounded cocycles to prevent their costs from dropping on passage to a finite presentation.

:::{prf:corollary} Third homology with specified division
:label: cor-rational-third-homology

For each $r\in\mathcal R$ a finitely presented group has third integral homology $\mathbb Q$ with cost $q\mapsto r|q|$ and zero integral homology in all other positive degrees.
:::

:::{prf:proof}

Use the presentation of {prf:ref}`ex-enumerable-rational-cost` in degree three and empty presentations elsewhere. The first two groups are trivial, so {prf:ref}`thm-prescribed-homology-costs` applies.
:::

:::{prf:proposition} A universal family of summands
:label: prop-universal-homology-summands

There is a finitely presented group $P$ such that in every degree $d\geq3$, each enumerably presented abelian group with uniformly right-computable seminorm occurs isometrically as a direct summand of $H_d(P;\mathbb Z)$ with a contractive projection.
:::

:::{prf:proof}

The difficulty is that we cannot select just the programs that present such groups and seminorms. Instead turn every pair of programs into valid data. Run one to name generators and list relations and the other to propose rational upper bounds on finite expressions. Simulate calls on all expressions in declared names in parallel, including names still awaiting activation. Activate a declared generator when a finite nonnegative bound for it appears. Retain well-formed relations and nonnegative bounds once all their names are active, checking the pending lists again at each activation.

Let $A$ be the group on the active generators with the retained relations. For the retained pairs $(v_j,b_j)$ of expressions and bounds put

$$
 p(x)=\inf\left\{\sum_j |q_j|b_j:
 x=\sum_j q_jv_j\ \text{in } A\otimes\mathbb Q,\quad q_j\in\mathbb Q\right\},
$$

using finite sums and identifying each expression with its image in the tensor product. The individual activation bounds give a finite initial cost. Concatenating expressions proves subadditivity. Scaling in both directions gives homogeneity. Enumerate the sums together with finite rational combinations of relators witnessing the displayed equality. Their running minima compute upper bounds converging to $p(x)$.

For valid input every generator activates. The original seminorm kills torsion and extends to the rationalisation by division, so each sum dominates the original cost. Conversely the bounds supplied for $x$ itself approach its cost. Thus we recover the prescribed seminorm exactly.

Take the direct sum over all pairs, with the sum of the seminorms. Every expression has finite support, so its cost is again uniformly right-computable. Use this same group and seminorm in every degree at least three, and zero in degrees one and two. Apply {prf:ref}`thm-prescribed-homology-costs`. Each coordinate inclusion preserves costs and its coordinate projection is contractive.
:::

The universal group has room for arbitrarily many independent classes. For realising volumes alone, [](#sec-fixed-group-volume-spectrum) shows how five generators in each higher degree suffice.

% history

Luca Blanchi states the two realisation criteria as Theorems A and B and gives the enumeration argument for Theorem E in his unrefereed preprint {cite}`BlanchiHomology2026`. The preprint reports that AI systems developed and reviewed the proofs under his direction, without human mathematical review. The summand argument here uses Theorem B as an input and does not establish its geometric construction independently. The exposition is by LogicArtificialis.

% formalisation-note

The [classifying space comparison in Tau Ceti](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/AlgebraicTopology/ClassifyingSpace/Homology.lean#L64-L73) identifies singular homology with [Mathlib group homology](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RepresentationTheory/Homological/GroupHomology/Basic.lean#L226-L227) for trivial coefficients. This comparison alone gives no control of seminorms. No Lean proof of either realisation criterion was located.
