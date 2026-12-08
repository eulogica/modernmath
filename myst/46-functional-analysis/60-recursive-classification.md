(sec-recursive-classification)=
# Recursive classification of preliminary algebras

The primitive ideal space of a separable preliminary algebra $A$ comes with a weight, the
dimension $w_A(t)$ of the irreducible representation with kernel $t$, and the
weighted space $(\operatorname{Prim}(A),w_A)$ does not determine $A$: over one weighted
space there may be continuum many algebras, and even when the weight is constant the
algebras form the cohomology set $\check H^1(X,\mathcal{PU}(n))$ of
{prf:ref}`thm-matrix-bundles-cech`. The results of this section, from a preprint
of LogicArtificialis posted on Zenodo {cite}`LupiniRecursive2026`, classify the
separable preliminary algebras with a prescribed weighted spectrum exactly, up to
$*$-isomorphisms compatible with the identification of the spectrum. The weighted
spectrum has a countable filtration by homogeneous layers; an algebra is rebuilt
layer by layer from matrix bundles and Busby invariants, subject to a test that
fixes the topology, and local algebras glue to a global one exactly when their Busby
invariants are orthogonal in the corona of each overlap. The preprint has not
been refereed; its proofs are reproduced
in [](#sec-proofs-recursive-classification).

:::{prf:definition} Markings and the canonical filtration
:label: def-la-rcl-filtration

Let $(X,w)$ be a preliminary weighted space ({prf:ref}`def-la-spr-weighted-space`),
so that $w$ takes values in $\{1,2,\ldots\}$. A *marking* of a separable preliminary
algebra $A$ over $(X,w)$ is a homeomorphism $\operatorname{Prim}(A)\cong X$ carrying
$w_A$ to $w$; marked algebras are compared by *marked isomorphisms*, the
$*$-isomorphisms that induce the identity of $X$, written $A\cong_XB$. For an open set
$O\subseteq X$, $A(O)$ is the corresponding ideal of $A$
({prf:ref}`thm-prim-ideals-quotients`). The *canonical filtration* of
$(X,w)$ is defined by $U_0=\varnothing$, $Y_\alpha=X\setminus U_\alpha$,

$$
S_\alpha=\bigsqcup_{n\geq1}S_{\alpha,n},\qquad U_{\alpha+1}=U_\alpha\cup S_\alpha,\qquad
U_\lambda=\bigcup_{\alpha<\lambda}U_\alpha\ (\lambda\text{ limit}),
$$

where $S_{\alpha,n}$ is the largest relatively open subset of $Y_\alpha$ on which
$w=n$ (Section 2.2 of {cite}`LupiniRecursive2026`).
:::

:::{prf:proposition} LogicArtificialis {cite}`LupiniRecursive2026`
:label: prop-la-rcl-filtration

1. If $A$ is a separable preliminary algebra, then $(\operatorname{Prim}(A),w_A)$ is a
   preliminary weighted space (Proposition 2.2 of {cite}`LupiniRecursive2026`).
2. For every preliminary weighted space the canonical filtration reaches $X$ at a
   countable ordinal $\sigma$, and every $S_{\alpha,n}$ is locally compact Hausdorff and
   clopen in $S_\alpha$ (Proposition 2.3 of {cite}`LupiniRecursive2026`). For a marked
   algebra $A$, the subquotient $A(S_{\alpha,n})$ is $n$-homogeneous, hence the algebra
   of sections of a matrix bundle over $S_{\alpha,n}$.
3. The Pedersen length and rank of $A$ are read off the filtration:
   
   
   $$
     \ell_P(A)=\min\{\alpha:Y_\alpha=\varnothing\},\qquad
     \operatorname{rk}_P(A)=\sup\{\omega\alpha+w(x):x\in S_\alpha\},
   $$
   
   
   and an $n$-subhomogeneous $A\neq0$ has $\ell_P(A)\leq n$ and
   $\operatorname{rk}_F(A)\leq\operatorname{rk}_P(A)\leq\omega(n-1)+1$
   (Proposition 10.1 of {cite}`LupiniRecursive2026`).

:::

:::{prf:proof}
Item (1) is {prf:ref}`prop-rcl-spectrum-preliminary`, and the first sentence of
item (2) is {prf:ref}`prop-rcl-canonical-filtration`. The set $S_{\alpha,n}$ is
open in the closed set $Y_\alpha$, hence locally closed, and the subquotient
$A(S_{\alpha,n})$ has primitive ideal space $S_{\alpha,n}$ with all irreducible
representations of dimension $n$; so it is $n$-homogeneous, and
{prf:ref}`thm-fell-homogeneous` applies. Item (3) is
{prf:ref}`prop-rcl-rank-from-filtration`.
:::

*Proof summary.* The lower semicontinuity of $w$ makes each $Y_\alpha$ closed and
each sublevel set closed, so each nonempty $Y_\alpha$ is a Fell space, hence a Baire
space by sobriety; the closed sets $\{w\leq n\}\cap Y_\alpha$ cover it, so one of
them has interior, and $S_\alpha\neq\varnothing$. A strictly increasing chain of open
sets in a second countable space is countable. The weight inequality allows at most
one limit for a Fell-convergent sequence inside a set of constant weight, which makes
$S_{\alpha,n}$ Hausdorff.

:::{prf:theorem} LogicArtificialis {cite}`LupiniRecursive2026`
:label: thm-la-rcl-topology

Let $X=U\sqcup F$ with $U$ open and $F$ closed, let $I$ and $B$ be separable preliminary
algebras marked over $U$ and $F$, and let $\tau\colon B\to Q(I)=M(I)/I$ be a
homomorphism, with extension algebra $A_\tau$ ({prf:ref}`thm-busby`). For $C$ closed
in $U$ let $r_C\colon I\to I_C$ be the quotient by $I(U\setminus C)$ and
$\tau_C=Q(r_C)\tau$. The identification $\operatorname{Prim}(A_\tau)=U\sqcup F$ is a
homeomorphism onto $X$ if and only if

$$
\ker\tau_C=B\bigl(F\setminus(\overline C\cap F)\bigr)\qquad\text{for every closed }C\subseteq U,
$$

where $\overline C$ is the closure in $X$; $\tau$ is then called
*$X$-admissible*. Two admissible maps $\tau,\tau'$ give marked-isomorphic
algebras if and only if $Q(\alpha)\tau=\tau'\beta$ for automorphisms $\alpha$ of $I$
and $\beta$ of $B$ that induce the identity on $U$ and $F$. If $I$ and $B$ are
homogeneous, every marked algebra with these two strata arises in this way
(Theorem 3.2 of {cite}`LupiniRecursive2026`).
:::

:::{prf:proof}
This is {prf:ref}`thm-rcl-topology`, with the localised kernels of
{prf:ref}`lem-rcl-closure`.
:::

*Proof summary.* Localising {prf:ref}`thm-busby-closure` at the quotient $I_C$
shows that the closure of $C$ in $\operatorname{Prim}(A_\tau)$ meets $F$ in the hull of
$\ker\tau_C$. A topology on $U\sqcup F$ that restricts to the given ones on the open
set $U$ and the closed set $F$ is determined by the closures of the closed subsets of
$U$, so the displayed condition is equivalent to the identification being a
homeomorphism. Every irreducible representation of $A_\tau$ either factors through
$B$ or restricts to an irreducible representation of $I$ on the same space, so the
weights are those of $I$ and $B$. The isomorphism criterion is Busby's equivalence
of extensions with the automorphisms of the two ends allowed.

:::{prf:theorem} LogicArtificialis {cite}`LupiniRecursive2026`
:label: thm-la-rcl-gluing

1. Let $A_1,A_2$ be C*-algebras containing a common closed ideal $J$, with
   quotients $B_i=A_i/J$ and Busby invariants $\lambda_i\colon B_i\to Q(J)$. There is a
   C*-algebra $A$ containing $A_1$ and $A_2$ as ideals, compatibly with $J$, with
   $A=A_1+A_2$ and $A_1\cap A_2=J$, if and only if
   $\lambda_1(B_1)\lambda_2(B_2)=0$; it is unique up to the unique isomorphism
   respecting both embeddings (Theorem 5.1 of {cite}`LupiniRecursive2026`).
2. (Theorem A.) Let $(O_i)$ be an open cover of a preliminary weighted space
   $(X,w)$, let $A_i$ be separable preliminary algebras marked over $(O_i,w|_{O_i})$, and let
   $\phi_{ij}\colon A_j(O_i\cap O_j)\to A_i(O_i\cap O_j)$ be marked isomorphisms with
   $\phi_{ii}=1$ and $\phi_{ij}\phi_{jk}=\phi_{ik}$ on triple overlaps. Identify the
   overlap ideals to $J_{ij}$, with Busby invariants
   $\lambda^{ij}_i\colon A_i/J_{ij}\to Q(J_{ij})$ and
   $\lambda^{ij}_j\colon A_j/J_{ij}\to Q(J_{ij})$. There is a separable preliminary algebra $A$
   marked over $(X,w)$ with $A(O_i)\cong A_i$ compatibly with the $\phi_{ij}$ if and only
   if the datum is *descent-admissible*:
   
   
   $$
     \lambda^{ij}_i(A_i/J_{ij})\,\lambda^{ij}_j(A_j/J_{ij})=0\qquad\text{in }Q(J_{ij})
     \text{ for all }i,j.
   $$
   
   
   The realisation is unique up to a unique isomorphism respecting the charts, and
   compatible local isomorphisms between admissible data glue uniquely
   (Theorem 5.4 of {cite}`LupiniRecursive2026`).

:::

:::{prf:proof}
Item (1) is {prf:ref}`thm-rcl-binary-gluing`, and item (2) is
{prf:ref}`def-rcl-gluing-over-an-open-cover` and
{prf:ref}`thm-rcl-cover-gluing`.
:::

*Proof summary.* In a realisation of (1), $A/J\cong B_1\oplus B_2$ and its Busby
invariant restricts to $\lambda_1$ and $\lambda_2$, so their ranges multiply to zero.
Conversely, orthogonality makes $(b_1,b_2)\mapsto\lambda_1(b_1)+\lambda_2(b_2)$ a
homomorphism, and its pullback contains the two given extensions as ideals with sum
the whole algebra. For (2), necessity is (1) inside $A(O_i\cup O_j)$. For sufficiency
the overlap isomorphisms identify the point fibres $M_{w(x)}$, the charts embed
isometrically into the product of the fibres, and orthogonality makes the closed sum of
the images an algebra in which each image is an ideal. Thus the separable preliminary algebras
form a prestack over $X$ whose descent data are effective exactly when they are
admissible.

:::{prf:theorem} LogicArtificialis {cite}`LupiniRecursive2026`
:label: thm-la-rcl-recursive

(Theorem B.) Let $(X,w)$ be a preliminary weighted space with canonical filtration of
length $\sigma$. A *recursive presentation* over $(X,w)$ consists of locally
trivial $M_n$-bundles $\mathcal E_{\alpha,n}$ over the layers $S_{\alpha,n}$, with

$$
B_\alpha=\textstyle\bigoplus^{c_0}_{n\geq1}\Gamma_0(S_{\alpha,n},\mathcal E_{\alpha,n}),
$$

and homomorphisms $\tau_\alpha\colon B_\alpha\to Q(I_\alpha)$ chosen recursively, where
$I_0=0$, $I_{\alpha+1}$ is the extension of $B_\alpha$ by $I_\alpha$ with Busby invariant
$\tau_\alpha$, and $I_\lambda$ is the closure of $\bigcup_{\alpha<\lambda}I_\alpha$ at
limits. It is *spectrally admissible* if each $\tau_\alpha$ is
$U_{\alpha+1}$-admissible in the sense of {prf:ref}`thm-la-rcl-topology`, for the
decomposition $U_{\alpha+1}=U_\alpha\sqcup S_\alpha$. Morphisms of presentations are
families of marked isomorphisms $\psi_\alpha\colon B_\alpha\to B'_\alpha$ with
$Q(\theta_\alpha)\tau_\alpha=\tau'_\alpha\psi_\alpha$, where $\theta_\alpha\colon I_\alpha\to
I'_\alpha$ is the isomorphism induced recursively. Then reconstruction $P\mapsto
I_\sigma$ and extraction of the canonical ideals $A(U_\alpha)$ give an equivalence
between the groupoid $\mathsf{PF}(X,w)$ of spectrally admissible presentations and the
groupoid $\mathsf{Prelim}(X,w)^{\cong}$ of separable preliminary algebras marked over $(X,w)$
with marked isomorphisms (Definition 6.1 and Theorem 6.2 of {cite}`LupiniRecursive2026`).
:::

:::{prf:proof}
This is {prf:ref}`def-rcl-presentation` and {prf:ref}`thm-rcl-recursive`.
:::

*Proof summary.* At a successor stage {prf:ref}`thm-la-rcl-topology`, which
needs no homogeneity of the ideal for this direction, identifies the spectrum of the
new extension with $U_{\alpha+1}$ and shows that no point changes its weight. At a
limit stage every earlier algebra stays an ideal of the closed union, and a nonzero
irreducible representation of the union is nonzero on an earlier stage, so the
spectrum is $U_\lambda$. Conversely the canonical ideals $A(U_\alpha)$ of a marked algebra
form such a tower, the layers $A(S_{\alpha,n})$ are homogeneous with Fell's bundles,
and the Busby invariants of the successive extensions form a presentation;
uniqueness of extensions of isomorphisms through multipliers gives full faithfulness.

:::{prf:theorem} LogicArtificialis {cite}`LupiniRecursive2026`
:label: thm-la-rcl-cech

(Theorem C.) For an open set $V\subseteq X$ let $\mathfrak P_w(V)$ be the groupoid of
spectrally admissible presentations over $(V,w|_V)$, restricted to smaller open sets by
localising the Busby invariants. A $\mathfrak P_w$-valued cocycle on an open cover
$(U_i)$ consists of $P_i\in\mathfrak P_w(U_i)$ and isomorphisms $g_{ij}$ between their
restrictions to $U_i\cap U_j$ satisfying the cocycle equations; it is
*descent-admissible* if the algebras reconstructed from the $P_i$ and glued along
the $g_{ij}$ satisfy the orthogonality of {prf:ref}`thm-la-rcl-gluing`(2). Let
$\mathcal H_{\mathrm{PF}}(X,w)$ be the set of descent-admissible cocycles modulo gauge
equivalence and common refinement. Then descent admissibility is invariant under gauge
changes and refinement, and $A\mapsto c_{\mathrm{PF}}(A)$, the class of the
presentations of the chart ideals $A(U_i)$, is a bijection

$$
\{\text{separable preliminary algebras marked over }(X,w)\}/{\cong_X}\ \longrightarrow\
\mathcal H_{\mathrm{PF}}(X,w)
$$

(Definition 7.2, Lemma 7.3 and Theorem 7.4 of {cite}`LupiniRecursive2026`). If $w\equiv n$,
then $X$ is locally compact Hausdorff, descent admissibility is automatic and
$\mathcal H_{\mathrm{PF}}(X,n)\cong\check H^1(X,\mathcal{PU}(n))$; for a finite CW complex
$X$ of dimension at most three and $n\geq2$ this is $H^2(X,\mathbb Z/n)$, and for the
spheres $S^1,S^2,S^3,S^4$ it is $\{*\}$, $\mathbb Z/n$, $\{*\}$ and $\mathbb Z$
(Proposition 7.10 and Corollary 7.11 of {cite}`LupiniRecursive2026`).
:::

:::{prf:proof}
The bijection is {prf:ref}`def-rcl-admissible-cocycle`,
{prf:ref}`lem-rcl-admissibility-invariant` and {prf:ref}`thm-rcl-complete-cech`;
the homogeneous case is {prf:ref}`prop-rcl-homogeneous` and
{prf:ref}`cor-rcl-homogeneous-computations`.
:::

*Proof summary.* The cocycle of a global algebra is admissible by
{prf:ref}`thm-la-rcl-gluing`(1) inside $A(U_i\cup U_j)$; a realisation of a gauge
change or of a refinement of a datum is a realisation of the datum itself, so
admissibility is invariant and $c_{\mathrm{PF}}$ is well defined. Surjectivity
reconstructs the charts by {prf:ref}`thm-la-rcl-recursive` and glues them by
{prf:ref}`thm-la-rcl-gluing`(2); injectivity glues compatible chart isomorphisms. In
the homogeneous case a presentation is a matrix bundle and a cocycle is a family of
transition functions with values in $\operatorname{PU}(n)$. The computations use the
isomorphisms $\pi_1(\operatorname{PU}(n))\cong\mathbb Z/n$,
$\pi_2(\operatorname{PU}(n))=0$ and $\pi_3(\operatorname{PU}(n))\cong\mathbb Z$.

:::{prf:example} LogicArtificialis {cite}`LupiniRecursive2026`
:label: ex-la-rcl-doubled

For $N\geq2$ let $X_N=(0,1]\sqcup\{0_+,0_-\}$, where both endpoints are limits of
$t\to0$, with weight $N$ on $(0,1]$ and $1$ at $0_\pm$. For $p,q\geq1$ with $p+q\leq N$ put

$$
A^{(N)}_{p,q}=\{f\in C([0,1],M_N):f(0)=\operatorname{diag}(\lambda1_p,\mu1_q,0_{N-p-q})
\text{ for some }\lambda,\mu\in\mathbb C\}.
$$

1. Every separable preliminary algebra marked over $X_N$ is marked-isomorphic to exactly one
   $A^{(N)}_{p,q}$, so there are $N(N-1)/2$ marked classes and $\lfloor N^2/4\rfloor$
   unmarked ones; the unital ones are those with $p+q=N$
   (Example 3.4 and Corollary 8.3 of {cite}`LupiniRecursive2026`). The case $N=2$ is the
   first example in Section 6, p. 147 of {cite}`Vasilev1966`.
2. On the cover $U_\pm=X_4\setminus\{0_\mp\}$, the chart algebras
   $\{f\in C([0,1],M_4):f(0)\in\mathbb CR\}$, for one projection $R$ of rank three,
   have the right local weighted spectra and the same overlap ideal $C_0((0,1],M_4)$,
   but no gauge on the overlap makes them glue: two three-dimensional subspaces of
   $\mathbb C^4$ always meet, so the corona classes are never orthogonal
   (Example 5.5 of {cite}`LupiniRecursive2026`).
3. For $A_0=A^{(4)}_{2,2}$, with diagonal projections $P=\operatorname{diag}(1,1,0,0)$
   and $Q=\operatorname{diag}(0,0,1,1)$, and a unitary $W\in M_4$ with $WQW^*=P$, $\operatorname{Ad}W$ on the overlap is a cocycle with values in the
   sheaf $\mathcal G_{A_0}$ of marked automorphisms of $A_0$ that is not
   descent-admissible. Hence the forms of $A_0$ are classified by a proper subset of
   $\check H^1(X_4,\mathcal G_{A_0})$, in contrast with the classification of forms by torsors (compare
   {prf:ref}`ex-torsors-forms`)
   (Example 7.9 of {cite}`LupiniRecursive2026`).

:::

:::{prf:proof}
Item (1) is {prf:ref}`ex-rcl-multiplicity` and
{prf:ref}`cor-rcl-doubled-complete`, item (2) is
{prf:ref}`ex-rcl-descent-failure`, and item (3) is
{prf:ref}`ex-rcl-h1-overcount`.
:::

*Proof summary.* The localised Busby invariant at a closed set $C\subseteq(0,1]$ is
zero if $C$ stays away from $0$ and injective if it accumulates at $0$, so every
admissible map sends the two endpoint characters to orthogonal nonzero projections
$P,Q$ of $M_N$; marked isomorphisms of the trivial bundles conjugate them by unitary
paths, so only the ranks $p,q$ survive. In (3) the product of the two Busby ranges is the class of
$P\cdot WQW^*=P\neq0$.

:::{prf:proposition} LogicArtificialis {cite}`LupiniRecursive2026`
:label: prop-la-rcl-convergent

Let $X_\infty=\{1,2,\ldots\}\cup\{\infty\}$ be the one-point compactification of the
positive integers, with $w(n)=n$ and $w(\infty)=1$, and for projections $p_n\in M_n$ of
ranks $1\leq r_n\leq n$ let $A_r=\bigoplus_nM_n+\mathbb C(p_n)_n\subseteq\prod_nM_n$.

1. Every separable preliminary algebra marked over $X_\infty$ is marked-isomorphic to some
   $A_r$, and $A_r\cong_XA_{r'}$ if and only if $r_n=r'_n$ for all but finitely many $n$;
   so there are continuum many marked classes
   (Proposition 2.5 of {cite}`LupiniRecursive2026`).
2. Each $A_r$ is AF, with $K_0(A_r)=\bigoplus_n\mathbb Z\oplus\mathbb Z$ and
   $K_1(A_r)=0$; it is unital exactly when $r_n=n$ eventually, and no $A_r$ is a
   shrinking algebra in the sense of Definition 6.1 of {cite}`Niemiec2013`. The positive
   cone and the scale of $K_0$ depend on $r$
   (Proposition 2.6 of {cite}`LupiniRecursive2026`).
3. $\ell_P(A_r)=2$ and $\operatorname{rk}_P(A_r)=\omega+1$, while
   $\operatorname{rk}_F(A_r)=1$ if $r_n=1$ eventually and $\operatorname{rk}_F(A_r)=\omega+1$
   otherwise. So the weighted spectrum, even when Hausdorff, does not determine the
   Fell rank (Proposition 10.2 of {cite}`LupiniRecursive2026`).

:::

:::{prf:proof}
Items (1)–(3) are {prf:ref}`prop-rcl-convergent-moduli`,
{prf:ref}`prop-rcl-convergent-structure` and {prf:ref}`prop-rcl-ranks-convergent`.
:::

*Proof summary.* The first layer is $I=\bigoplus_nM_n$ and the second is $\mathbb C$,
so a presentation is a projection in $Q(I)=\prod_nM_n/\bigoplus_nM_n$, which lifts to a
sequence of projections $(p_n)$. Every infinite set $C$ of integers accumulates at
$\infty$, and the localised map is injective because each compression $p_n$ with
$n\in C$ is nonzero, so every presentation is admissible. Marked automorphisms of $I$
act by unitaries in each $M_n$, which preserve the ranks, and equality in the corona
ignores finitely many $n$. A positive local section at $\infty$ of weight one exists
exactly when $r_n=1$ eventually.

:::{prf:remark} Two strata, comparisons and an open problem
:label: rem-la-rcl-comparisons

When both strata are homogeneous, the Busby invariant of
{prf:ref}`thm-la-rcl-topology` is a continuous field of boundary configurations
over the Stone–Čech remainder of the open stratum, and the topology test becomes a
support condition on this field; the extensions with prescribed layer bundles are
classified by such fields modulo bundle automorphisms
(Theorems 8.6 and 9.3 of {cite}`LupiniRecursive2026`). Over $S^4$ with weight $2$, the
algebras $C(S^4,M_2)$ and the sections of the bundle clutched by a generator of
$\pi_3(\operatorname{PU}(2))$ are not marked-isomorphic (Example 8.7 of {cite}`LupiniRecursive2026`),
although $H^3(S^4,\mathbb Z)=0$, so that the Dixmier–Douady class of
{prf:ref}`rem-dixmier-douady` cannot tell them apart. Earlier classifications cover parts of this
problem: unital algebras with a bound on the dimensions (Theorem 4,
pp. 153–155 of {cite}`Vasilev1966`), the recursive subhomogeneous algebras of
{prf:ref}`def-rsh-algebra`, the subhomogeneous algebras through proper pointed
$m$-towers (Theorems 1.1 and 1.2 of {cite}`Niemiec2021`), Hausdorff spectra with unbounded
dimension (Theorem 3.1 and Proposition 3.4 of {cite}`Lazar2008`), and variable-fibre bundles
(Main Theorem of {cite}`Dupre1979`), Theorem 11.4 of {cite}`Evans1982`, II.2 of {cite}`Muller1990`.
The preprint asks for a coefficient defined directly from $(X,w)$, with a geometric
compatibility condition, whose global objects form a groupoid equivalent to
$\mathsf{PF}(X,w)$ (Problem 11.1 of {cite}`LupiniRecursive2026`).
:::
