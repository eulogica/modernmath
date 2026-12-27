(sec-universal-embeddings-bounded-cohomology)=
# Universal embeddings and bounded cohomology

Can a single finitely presented group contain every finitely generated recursively presented group while preserving the cost of representing homology classes? In degrees at least three, bounded cocycles can be extended with enough control to preserve this cost. Requiring an extension to preserve ordinary exactness raises a further question, already in degree three.

:::{prf:definition} Two kernels in bounded cohomology
:label: def-zero-seminorm-bounded-cohomology

Use trivial real coefficients. Write $c_G:H_b^n(G)\to H^n(G)$ for comparison, induced by inclusion of the bounded cochains. Put
$$
 EH_b^n(G)=\ker c_G,\qquad
 N^n(G)=\{x\in H_b^n(G):\|x\|_\infty=0\}.
$$
Here bounded cohomology is unreduced. If $B_b^n$ denotes the space of coboundaries of bounded cochains, then $N^n(G)=\overline{B_b^n}/B_b^n$, with closure in the uniform norm. Indeed the seminorm of a class is the distance of any representative from $B_b^n$.
:::

:::{prf:lemma} Vanishing on finite cycles
:label: lem-zero-seminorm-implies-exact

For every group $G$ one has $N^n(G)\subseteq EH_b^n(G)$.
:::

:::{prf:proof}
A finite real bar cycle $z$ evaluates on any representative of $x$ with the same value. Taking the infimum over representatives gives
$$
 |\langle c_Gx,[z]\rangle|\leq \|x\|_\infty\|z\|_1 .
$$
For $x\in N^n(G)$ the left side vanishes for every $z$. Ordinary real cohomology is detected by these evaluations by {prf:ref}`prop-group-homology-duality`.
:::

:::{prf:definition} Stable commutator length on chains
:label: def-stable-commutator-length-chains

Take finite real sums of symbols $[g]$ whose image in $H_1(G;\mathbb R)$ vanishes. Impose $[hgh^{-1}]=[g]$ and $[g^m]=m[g]$ for all integers $m$. On the resulting space $B_1^H(G)$ we use the dual formula for stable commutator length,
$$
 \operatorname{scl}_G(z)=\tfrac12\sup_{D(q)\leq1}|q(z)| .
$$
Here $q$ ranges over homogeneous real quasimorphisms, extended linearly, and $D(q)=\sup_{g,h}|q(gh)-q(g)-q(h)|$. Conjugacy invariance and homogeneity make the evaluation well defined. It is bounded on each fixed chain for $D(q)\leq1$, since that chain is a finite sum of multiples of boundaries $[g]+[h]-[gh]$.
:::

:::{prf:theorem} A universal embedding preserving seminorms
:label: thm-universal-embedding-seminorms

There exists a finitely presented group $J$ with the following property. Every group $G$ given by finitely many generators and a recursively enumerable list of relations admits an embedding $j:G\to J$ preserving stable commutator length on $B_1^H(G)$. For every $d\geq3$, the induced map on integral homology is injective and that on real homology preserves the simplicial seminorm. Restriction $j^*:H_b^d(J)\to H_b^d(G)$ is surjective and
$$
 \|x\|_\infty=\inf_{j^*y=x}\|y\|_\infty .
$$
For $d\geq4$ there are linear right inverses $s_b$ and $s$ of bounded and ordinary restriction, respectively, with $s_b$ isometric and $c_Js_b=sc_G$.
:::

We take the construction of $J$ as given. It assembles the presentations by free products, uses periodic approximations to reduce the number of generators and passes to a finite presentation using diagonal subgroups. The distinction between a quotient and a section arises when passing from extended cocycles to classes. For a section, changing the cocycle by a bounded coboundary must leave the extended class unchanged.

Here is why the quotient assertion alone suffices for the real homology estimate. By {prf:ref}`thm-duality-homology-seminorm`, the seminorm of a class $a$ is the supremum of its absolute evaluations against bounded classes of seminorm at most one. For each such class $x$ and each $\varepsilon>0$, lift $x$ to $y$ of seminorm at most $1+\varepsilon$. Then
$$
 |\langle c_Gx,a\rangle|=|\langle c_Jy,j_*a\rangle|
 \leq(1+\varepsilon)\|j_*a\|_1 .
$$
Take the supremum and let $\varepsilon$ decrease to zero. The opposite inequality follows by applying $j$ to each tuple of a cycle.

:::{prf:theorem} Distance from restrictions of exact classes
:label: thm-exact-restriction-distance

There exist a two-generator recursively presented group $K$ and a linear isometry $T:\ell^\infty(\mathbb N)\to EH_b^3(K)$ such that for every finitely presented group $L$, every homomorphism $u:K\to L$ and every bounded real sequence $a$,
$$
 \inf_{v\in EH_b^3(L)}\|Ta-u^*v\|_\infty=\|a\|_\infty .
$$
:::

The construction, omitted here, encodes halting times in lower bounds on the filling costs of torus cycles. Approximation with smaller error would bound those times by the sizes of fillings in the fixed target. The argument uses finite generation of its second integral homology to decide whether the images bound.

:::{prf:corollary} Obstruction in degree three
:label: cor-no-compatible-section-degree-three

For this $K$, no embedding in a finitely presented group admits linear sections of both restrictions in degree three compatible with comparison.
:::

:::{prf:proof}
Take $a$ to be the constant sequence one. Compatibility would give $c_Ls_bTa=sc_KTa=0$. Thus $s_bTa$ would be an exact bounded class restricting to $Ta$, contradicting distance one in {prf:ref}`thm-exact-restriction-distance`.
:::

This leaves open the existence of an isometric linear section without compatibility. For the next application we only need a bounded section on exact classes, under a geometric hypothesis on the subgroup.

:::{prf:proposition} Free groups and lifting exact classes
:label: prop-free-zero-seminorm-and-lifting

Let $n\geq3$. For the free group $F_2$ of rank two, $\dim_{\mathbb R}N^n(F_2)=2^{\aleph_0}$. If $H$ is hyperbolically embedded in $G$, restriction $EH_b^n(G)\to EH_b^n(H)$ has a linear right inverse bounded for the cohomology seminorm.
:::

We recall the ideas of these two inputs without proving them. On an infinite cyclic cover of a closed hyperbolic $n$-manifold, let $h$ denote a height increasing by one under the deck generator. Multiply a closed form of degree $n-1$ pairing to one with a level cycle by a smoothed positive power $h^r$ at large positive heights, with $0<r<1$. The derivative of the weight tends to zero there. Cutting off that derivative gives bounded primitives whose coboundaries converge uniformly after integration on straight simplices. Evaluations of the original primitives on translates of the cycle grow like distinct powers of the translation distance. This rules out a bounded primitive for each nontrivial finite linear combination. A retraction on bounded cohomology transfers the classes of the countable covering group to $F_2$.

For the lifting assertion one first extends an ordinary primitive of a bounded cocycle. Changing the primitive by an ordinary cocycle creates an ambiguity controlled by its values on finitely many simplices. Projecting away the resulting finite-dimensional space of classes removes this ambiguity. Control of the projection and of fillings on that finite list is needed to bound the section.

:::{prf:theorem} Dimension of the zero-seminorm subspace
:label: thm-zero-seminorm-acylindrical

If $G$ is acylindrically hyperbolic or admits an epimorphism onto $F_2$, then for each $n\geq3$
$$
 \dim_{\mathbb R}N^n(G)\geq2^{\aleph_0},
$$
with equality for countable $G$. In particular $H_b^n(G)$ is non-Hausdorff in its seminorm topology.
:::

:::{prf:proof}
An epimorphism $p:G\to F_2$ splits by choosing lifts of two free generators. Pullback by the splitting is a left inverse of $p^*$, and both maps are contractions by {prf:ref}`prop-bounded-cohomology-functoriality`. Hence $p^*$ injects $N^n(F_2)$ into $N^n(G)$, giving the desired lower bound by {prf:ref}`prop-free-zero-seminorm-and-lifting`.

In the acylindrically hyperbolic case, {prf:ref}`thm-osin-acylindrically-hyperbolic` and {prf:ref}`thm-dgo-free-subgroups` give a hyperbolically embedded $H\cong F_2\times K$ with $K$ finite. The first argument applied to the projection gives the lower bound for $H$. By {prf:ref}`lem-zero-seminorm-implies-exact` every element of $N^n(H)$ is exact. The right inverse in {prf:ref}`prop-free-zero-seminorm-and-lifting` is injective and sends these elements into $N^n(G)$ by boundedness.

For countable $G$ there are at most $2^{\aleph_0}$ real functions on $G^n$, which bounds the dimension of every subquotient of the cochains. Finally, a nonzero class of seminorm zero belongs to every neighbourhood of zero.
:::

% history

The universal embedding, distance obstruction and dimension statement are Theorems C, D and F of Luca Blanchi's unrefereed preprint of 27 December 2026 {cite}`BlanchiHomology2026`. Sections 3–7 construct the embedding, Section 8 gives the obstruction and Section 21 proves the free case and lifting assertion. The preprint credits AI systems under Blanchi's direction with developing the proofs, writing and reviewing the paper, and reports no human review. The exposition is by LogicArtificialis.

% formalisation-note

Mathlib defines the [induced map on ordinary group cohomology](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RepresentationTheory/Homological/GroupCohomology/Functoriality.lean#L140-L145). Tau Ceti treats [functoriality for equal subgroups](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/RepresentationTheory/Homological/GroupCohomology/Functoriality.lean#L77). No Lean formalisation of Theorems C, D or F was located.
