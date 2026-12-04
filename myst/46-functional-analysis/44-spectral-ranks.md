(sec-spectral-ranks)=
# Spectral ranks and dynamical lengths of FDI algebras

An FDI C*-algebra has only finite-dimensional irreducible representations, but
their dimensions may be unbounded and may change in every neighbourhood of a
primitive ideal; and even where the dimension is constant, an automorphism that is
locally implemented by unitaries need not be implemented by a unitary multiplier.
The results of this section, from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniSpectralRanks2026`, measure the first failure by two ordinal ranks, the
Fell rank and the Pedersen rank, and the second by the automorphism length of
[](#sec-derivation-automorphism-length), and determine exactly which
triples of the three invariants occur. Every ordinal and every half-stage value of
the automorphism length already occurs for algebras whose irreducible
representations all have dimension two; the upper fractional values need a genuine
jump of the dimension, and a Fell rank larger than one forces length at least one.
The preprint, which has not been refereed, also determines the Fell and Pedersen
ranks alone, completing an earlier version {cite}`LupiniRanks2026`; its proofs are
reproduced in [](#sec-proofs-spectral-ranks). The preprint calls FDI
algebras *preliminary*.

:::{prf:definition} Weighted spaces and their ranks
:label: def-la-spr-weighted-space

A *Fell space* is a second countable, locally compact, sober space, where
compact means quasicompact and local compactness means that every point has a basis
of compact neighbourhoods. A sequence in it is *Fell-convergent* if it
converges to each of its cluster points, and its *limit set* is the set of its
limits (p. 472 of {cite}`Fell1962`). A *weight* on a Fell space $X$ is a function
$w\colon X\to\{0,1,2,\ldots,\infty\}$ such that $\sum_{y\in C}w(y)\leq\liminf_jw(x_j)$
whenever $(x_j)$ is Fell-convergent with limit set $C$; a weight with values in
$\{1,2,\ldots\}$ makes $X$ a *preliminary weighted space*. For such a space,
let $\sigma_0X$ be the open set on which $w$ is locally constant, and define
$\partial_0X=X$, $\partial_{\alpha+1}X=\partial_\alpha X\setminus\sigma_0(\partial_\alpha X)$
(for the restricted weight) and $\partial_\lambda X=\bigcap_{\alpha<\lambda}\partial_\alpha X$
for limit $\lambda$. The *order* $o_w(x)$ of a point $x$ is the ordinal $\alpha$
with $x\in\partial_\alpha X\setminus\partial_{\alpha+1}X$, its *rank* is
$\operatorname{rk}_w(x)=\omega\cdot o_w(x)+w(x)$, and

$$
o(X,w)=\min\{\alpha:\partial_\alpha X=\varnothing\},\qquad
\operatorname{rk}(X,w)=\sup_{x\in X}\operatorname{rk}_w(x)
$$

are the order and the rank of $(X,w)$ (Definitions 3.1 and 3.5 and
Section 3.2 of {cite}`LupiniSpectralRanks2026`).
:::

:::{prf:definition} Fell rank, Pedersen rank and full frank
:label: def-la-spr-ranks

Let $A$ be a separable C*-algebra of type I. For $a\in A_+$ and
$t\in\operatorname{Prim}(A)$ put $w_a(t)=\operatorname{rank}\pi_t(a)$, where $\pi_t$
is an irreducible representation with kernel $t$, and $X_a=\{t:\pi_t(a)\neq0\}$.
A *positive local section* at $t$ is a pair $(U,a)$ with $a\in A_+$ and $U$ an
open neighbourhood of $t$ contained in $X_a$ on which $w_a$ is finite. The
*Fell rank* of $t$ is $\operatorname{rk}_F(t)=\min_{(U,a)}\operatorname{rk}(U,w_a|_U)$,
or $\infty$ if there is no such section, and the Fell rank of $A$ is
$\operatorname{rk}_F(A)=\sup_t\operatorname{rk}_F(t)$. If $A$ is FDI, its
*dimension weight* is $w_A(t)=\dim\pi_t$, and its *Pedersen length* and
*Pedersen rank* are

$$
\ell_P(A)=o(\operatorname{Prim}(A),w_A),\qquad
\operatorname{rk}_P(A)=\operatorname{rk}(\operatorname{Prim}(A),w_A),
$$

both $0$ for $A=0$. The *automorphism length* of $A$ is
$q(A)=\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))$, where
$\operatorname{Aut}(A)$ has the point-norm topology and
$\operatorname{Inn}(A)=\{\operatorname{Ad}u:u\in U(M(A))\}$ the Polish topology of
$U(M(A))/U(Z(M(A)))$, the unitary group of the multiplier algebra having the strict
topology; for unital $A$ it is $\ell_{\operatorname{Aut}}(A)$
({prf:ref}`def-la-dynamical-length`). The *full frank* of an FDI algebra is
$\operatorname{frank}^{\mathrm{full}}(A)=(\operatorname{rk}_F(A),\operatorname{rk}_P(A),q(A))$
(Section 1.1 and Definitions 3.10 and 3.12 of {cite}`LupiniSpectralRanks2026`).
:::

The finite part of the Pedersen rank matters: $\operatorname{rk}_P(M_n)=n$. A point
has Fell rank one exactly when it satisfies Fell's condition, so Fell rank one means
that $A$ is a Fell algebra ({prf:ref}`def-fell-algebra`). Write

$$
\mathcal F=\{\omega\alpha+1:\alpha<\omega_1\}\cup\{\omega\lambda:0<\lambda<\omega_1
\text{ a limit ordinal}\},
$$

$$
\mathcal Q_0=\{\alpha,\ \alpha+\tfrac12:\alpha<\omega_1\},\qquad
\mathcal Q_+=\{\alpha+\tfrac12+\varepsilon:0<\alpha<\omega_1\},
$$

where $\omega\alpha=\omega\cdot\alpha$ is the ordinal product and
$\mathcal Q_0,\mathcal Q_+$ are subsets of the scale $\omega_1^{\mathrm{Ph}}$
({prf:ref}`def-la-phantom-length`).

:::{prf:remark} Dimension-weight convention
:label: rem-la-spr-convention

An earlier preprint of the same author (Definitions 7.5, 8.5 and 9.1(2) of {cite}`LupiniPreliminary2026`)
defines the Pedersen rank of $A$ as the supremum of the ranks of all the weights
$w_a$, $a\in A$, rather than as the rank of the single weight $w_A$; the two need not
agree. For $A=C(\omega+1,M_2)$ the dimension is constantly two, so
$\operatorname{rk}_P(A)=2$, while the positive element with
$a(n)=\operatorname{diag}(1,1/(n+1))$ and $a(\omega)=\operatorname{diag}(1,0)$ has
weight of rank $\omega+1$ (Remark 3.11 of {cite}`LupiniSpectralRanks2026`). The
assertions of that preprint that a Fell algebra with Hausdorff spectrum has Pedersen
rank one (Section 10.2 of {cite}`LupiniPreliminary2026`) and that matrix amplification
produces Fell ranks $\omega\alpha+d$ with $d\geq2$
(Section 10.3 of {cite}`LupiniPreliminary2026`) fail for the invariants of
{prf:ref}`def-la-spr-ranks`, by {prf:ref}`prop-la-spr-basic`(2) and
{prf:ref}`thm-la-spr-ranks`(2) (Remark 3.11 and Section 3.4 of {cite}`LupiniSpectralRanks2026`)
(Remark 6.5 of {cite}`LupiniRanks2026`). Its revised
version adopts the dimension weight (Definitions 4.1 and 4.5 of {cite}`LupiniPreliminaryRevised2026`),
obtains the same values of the two ranks, realised by separable FDI AF algebras with
countable Hausdorff spectrum (Theorem 1.3 and Corollaries 7.4 and 7.5 of {cite}`LupiniPreliminaryRevised2026`),
and shows that a unital FDI algebra has a successor Pedersen rank
(Abstract and Proposition 5.4 of {cite}`LupiniPreliminaryRevised2026`).
:::

:::{prf:proposition} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: prop-la-spr-basic

Let $A$ be a separable C*-algebra of type I.

1. For a preliminary weighted space the derivative $(\partial_\alpha X)$ vanishes at a
   countable ordinal; each $\partial_\alpha X$ is closed
   (Lemma 3.4 of {cite}`LupiniSpectralRanks2026`).
2. If a point $t$ of $\operatorname{Prim}(A)$ has a positive local section and
   $\alpha$ is the least order of $t$ over all its local sections, then
   $\operatorname{rk}_F(t)=\omega\alpha+1$ (Proposition 3.16 of {cite}`LupiniSpectralRanks2026`).
3. If $A$ is FDI, then $\operatorname{rk}_F(A)\leq\operatorname{rk}_P(A)$
   (Proposition 3.17 of {cite}`LupiniSpectralRanks2026`), and both ranks of a $c_0$-direct
   sum are the suprema of those of the summands
   (Lemma 3.18 of {cite}`LupiniSpectralRanks2026`).
4. If $A\neq0$ is FDI, then $\operatorname{rk}_P(A)\leq\omega$ if and only if the
   dimension function is locally constant on $\operatorname{Prim}(A)$, if and only if
   $A$ is a $c_0$-direct sum $\bigoplus_nA_n$ with each $A_n$ zero or
   $n$-homogeneous. Then $\operatorname{rk}_F(A)=1$ and
   $\operatorname{rk}_P(A)=\sup\{n:A_n\neq0\}$; if $\operatorname{rk}_P(A)=1$, then $A$
   is commutative and $q(A)=0$ (Proposition 3.20 of {cite}`LupiniSpectralRanks2026`).

:::

*Proof summary.* The closed sets $\{w\leq n\}$ cover each nonempty residual,
which is a Baire space ({prf:ref}`prop-prim-separable`), so one of them has
interior, and each step removes a nonempty open set; second countability bounds the
length of the derivative. For (2), a local section $(U,a)$ gives the hereditary
subalgebra $\overline{aA_Ua}$, whose spectrum is $U$ and whose dimension function is
$w_a$ ({prf:ref}`prop-prim-hereditary`); on the quotient by the ideal of the
points of order below $\alpha$ the algebra is homogeneous near $t$, and lifting a
rank-one section of Fell's local form ({prf:ref}`thm-fell-homogeneous`) together
with a strictly positive element of that ideal gives a section of weight one at $t$
and order $\alpha$. A strictly positive element is a local section with weight
$w_A$, which gives (3).

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-ranks

1. The Fell ranks of the nonzero separable liminal C*-algebras are exactly the
   members of $\mathcal F$ (Proposition 3.19 and Corollary 3.35 of {cite}`LupiniSpectralRanks2026`).
2. The pairs $(\operatorname{rk}_F(A),\operatorname{rk}_P(A))$ of the nonzero
   separable FDI algebras are exactly the pairs $(\rho,\beta)$ with $\rho\in\mathcal F$
   and $\rho\leq\beta<\omega_1$; each is realised by an algebra with Hausdorff
   primitive ideal space (Proposition 3.34 of {cite}`LupiniSpectralRanks2026`).
3. For every nonzero countable ordinal $\beta$ there is a separable FDI Fell algebra
   of Pedersen rank $\beta$, and one of Pedersen length $\beta$
   (Theorem 3.24 of {cite}`LupiniSpectralRanks2026`).

These are the rank values of the earlier version (Theorem 1.1 of {cite}`LupiniRanks2026`).
:::

*Proof summary.* By {prf:ref}`prop-la-spr-basic`(2) every point Fell rank
is $\omega\alpha+1$, and a countable supremum of such ordinals that is not attained is
$\omega\lambda$ for a limit $\lambda$, by continuity of ordinal multiplication; the
supremum is countable by second countability. For the realisations, one-point
compactifications of sums of weighted compacta give a compact metrizable weighted
space of each rank $\omega\alpha+n$, and the algebra of compact operators on the
Hilbert module of {prf:ref}`ex-hilbert-module-dimensions` realises its weight as
the dimension function of a Fell algebra $B_\beta$ of ranks $(1,\beta)$. The
recursive unitizations
$R_\alpha=\bigl(\bigoplus_jM_2(R_{\alpha[j]})\bigr)^\sim$, along fundamental
sequences $\alpha[j]$, have compact Hausdorff spectrum and ranks
$(\omega\alpha+1,\omega\alpha+1)$: a positive element that is nonzero at the added
character is invertible on almost all summands. Countable sums give
$(\omega\lambda,\omega\lambda)$, and the sums $D_\rho\oplus B_\beta$ realise every
pair.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-continuous-trace

1. If $A$ is a separable FDI algebra and $\operatorname{Inn}(A)$ is a
   $\boldsymbol\Sigma^0_3$ subset of $\operatorname{Aut}(A)$, then $A$ has continuous
   trace; in particular $q(A)<1$ implies $\operatorname{rk}_F(A)=1$
   (Theorem 4.1 of {cite}`LupiniSpectralRanks2026`).
2. For every separable C*-algebra $A$ with continuous trace,
   $\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))$ is a countable
   ordinal or a half-stage value $\alpha+\tfrac12$, without any assumption of
   stability, unitality or constant dimension
   (Theorem 4.2 of {cite}`LupiniSpectralRanks2026`).
3. The value $\tfrac12+\varepsilon$ is not the automorphism length of an FDI algebra,
   and $\operatorname{rk}_P(A)\leq\omega$ implies $\operatorname{rk}_F(A)=1$ and
   $q(A)\in\mathcal Q_0$ (Corollary 4.6 of {cite}`LupiniSpectralRanks2026`).
4. If $X$ is the mapping telescope of the maps $S^1\to S^1$ of degree two and
   $\mathcal K$ the compact operators on $\ell^2$, then $q(C_0(X,\mathcal K))=\tfrac12$
   (Example 4.5 of {cite}`LupiniSpectralRanks2026`).

:::

*Proof summary.* For (1): if some derivation were not implemented by a
multiplier, the derivation dichotomy ({prf:ref}`thm-la-der-dichotomy`) would reduce
$E_0^{\mathbb N}$, which is not reducible to a $\boldsymbol\Sigma^0_3$ equivalence
relation, to inner equivalence of automorphisms; so every derivation is implemented by
a multiplier, the Akemann–Pedersen theorem makes $A$ a sum of a continuous-trace
algebra and simple algebras, and a simple FDI algebra is a matrix algebra. For (2),
exhaust the spectrum by compact sets $X_n$; every automorphism in the closure of
$\operatorname{Inn}(A)$ restricts to an inner automorphism over each $X_n$, because
the obstruction group of the exact sequence of Phillips and Raeburn
({prf:ref}`thm-phillips-raeburn`) is countable over a compact space
(Lemma 0.3 and Theorem 0.8 of {cite}`RaeburnRosenberg1988`). Comparing successive local implementers gives
central transition scalars, classes in the discrete groups
$\check H^1(X_n,\mathbb Z)$, and an automorphism is multiplier inner exactly when its
classes form a coboundary, after which the local implementers glue. This reduces the
coset relation to a translation action of a non-Archimedean Polish group, which is
classifiable by countable structures, and the corrigendum to the classification of
Polishable subgroups then excludes the fractional values with $\varepsilon$. For (4),
the coboundaries form the $F_\sigma$ subgroup of the sequences $(b_n)$ with
$\sum_n2^nb_n\in\mathbb Z$ in the $2$-adic integers.

:::{prf:remark}
:label: rem-la-spr-corrections

{prf:ref}`thm-la-spr-continuous-trace`(2) corrects the assertion, in the version of
{cite}`LupiniDerivationLength2026` reproduced in
[](#sec-proofs-derivation-automorphism-length), that a separable
continuous-trace algebra can have inner automorphism group of exact class
$D(\boldsymbol\Pi^0_2)$, which would give length $\tfrac12+\varepsilon$; part (4)
corrects the exclusion of the stable value $\tfrac12$ in a draft of Bergfalk, Lupini
and Panagiotopoulos (Theorem 8.5, draft of 4 August 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`)
(Remark 4.4 of {cite}`LupiniSpectralRanks2026`). That inner equivalence of automorphisms of a
separable continuous-trace algebra is classifiable by countable structures was stated
in the same draft (Theorem 8.4, draft of 4 August 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`);
the proof of {prf:ref}`thm-la-spr-continuous-trace`(2) adapts their comparison for
stable algebras (Theorem 6.11, draft of 2 September 2026 of {cite}`BergfalkLupiniPanagiotopoulos2026`).
:::

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-homogeneous

1. Every value in $\mathcal Q_0$ is the automorphism length of a separable
   $2$-homogeneous C*-algebra, which has Fell rank $1$ and Pedersen rank $2$
   (Proposition 9.5 of {cite}`LupiniSpectralRanks2026`).
2. There is a separable $2$-homogeneous C*-algebra whose automorphisms, up to
   multiplier-inner equivalence, are classifiable by countable structures but not
   smoothly classifiable (Corollary 9.6 of {cite}`LupiniSpectralRanks2026`).

:::

*Proof summary.* Torsion-free integer towers whose reductions modulo two are
the coordinate restrictions of $\mathbb F_2^{F_n}$, for finite sets $F_n$, are dualised
to compact connected groups and joined in a proper mapping telescope $X$. The parity
obstruction to lifting a continuous map $X\to\operatorname{PU}(2)$ to $U(2)$ gives a
continuous surjection $\Phi$ from the spectrum-fixing automorphisms of $C_0(X,M_2)$
onto $\mathbb F_2^{\mathbb N}$, with a continuous section, under which
$\operatorname{Inn}(C_0(X,M_2))$ is the inverse image of the image $H$ of the inverse
limit of the tower. Choosing the tower from a forest realises as $H$ the
non-Archimedean subgroups of the JEMS paper on Polishable subgroups, with the
corrected indices (Theorems 8.11 and 8.12 of {cite}`LupiniJEMS2026`)
(Section 4.1 of {cite}`LupiniCorrigendum2026`), whose phantom lengths are every ordinal and
every half-stage value; the section transports all canonical stages. For (2), the
example of length $\tfrac12$ has a nonclosed, hence nonsmooth, inner subgroup, while
part (2) of {prf:ref}`thm-la-spr-continuous-trace` reduces its coset relation to a
non-Archimedean translation relation.

Part (2) answers a question of Lupini (Question 7.1 of {cite}`Lupini2014`): whether the
automorphisms of some C*-algebra are classifiable by countable structures but not
concretely classifiable up to unitary equivalence. The preprint notes that the stable
example of {prf:ref}`thm-la-spr-continuous-trace`(4), with the comparison of
Bergfalk, Lupini and Panagiotopoulos, already gives an affirmative answer; the
homogeneous examples keep every irreducible dimension equal to two
(Section 1.4 of {cite}`LupiniSpectralRanks2026`).

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-upper

For every countable ordinal $\alpha>0$ there is a separable unital $2$-subhomogeneous
AF Fell algebra $U_\alpha$ with
$\operatorname{frank}^{\mathrm{full}}(U_\alpha)=(1,\omega+1,\alpha+\tfrac12+\varepsilon)$
(Theorem 11.5 of {cite}`LupiniSpectralRanks2026`).
:::

*Proof summary.* The algebra is the polarised boundary algebra of a compact
zero-dimensional scalar incidence system of the appropriate upper fractional length,
as in {prf:ref}`thm-la-afs-realizations`. Its first derivation residual is the
scalar incidence cover; a comparison through small logarithm charts leaves for the
automorphism residual the upper fractional value or the next lower fractional value,
and the latter is excluded by a first-stage comparison of strict multiplier
automorphisms with a weighted scalar Stone model, valid for every separable FDI
algebra. The dimension is two off a closed set and one on it, so the ranks are
$(1,\omega+1)$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-classification

A triple $(\rho,\beta,q)$ is the full frank of a nonzero separable FDI C*-algebra if
and only if $\rho\in\mathcal F$, $\rho\leq\beta<\omega_1$ and
$q\in\mathcal Q_0\cup\mathcal Q_+$, subject to the three conditions

$$
\beta=1\Rightarrow q=0,\qquad
\rho>1\Rightarrow q\geq1,\qquad
q\in\mathcal Q_+\Rightarrow\beta>\omega
$$

(Theorem 1.1 of {cite}`LupiniSpectralRanks2026`). The zero algebra adds only the triple
$(0,0,0)$ (Remark 3.36 of {cite}`LupiniSpectralRanks2026`).
:::

*Proof summary.* Necessity combines {prf:ref}`thm-la-spr-ranks`, the
commutativity of algebras of Pedersen rank one, {prf:ref}`thm-la-spr-continuous-trace`
and the exclusion of every lower fractional value for separable FDI algebras. For
sufficiency, the rank carriers $D_\rho$ have length zero for $\rho=1$ and one
otherwise, and the Fell algebras $B_\beta$ of {prf:ref}`thm-la-spr-ranks` have
length zero. Direct sums of these with a homogeneous algebra of
{prf:ref}`thm-la-spr-homogeneous` or an algebra $U_\alpha$ of
{prf:ref}`thm-la-spr-upper` adjust the ranks, while the canonical Solecki stages of
a product are the products of the stages, so that the length is preserved.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-unital

Let $A$ be a nonzero separable unital FDI C*-algebra.

1. The conditions $\ell_{\operatorname{aut}}(A)=0$, $\ell_{\operatorname{Aut}}(A)=0$,
   that the dimension function is locally constant, and $\ell_P(A)=1$ are equivalent,
   and then $\operatorname{frank}^{\mathrm{full}}(A)=(1,n,0)$ for some $n\geq1$; each of
   these occurs, for $A=M_n$ (Proposition 13.1 of {cite}`LupiniSpectralRanks2026`).
2. $\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)\in\{0\}\cup V_{\mathsf{AF}}$,
   with $V_{\mathsf{AF}}$ as in {prf:ref}`def-la-afs-spectra`. The full franks of
   these algebras with $(\operatorname{rk}_F(A),\operatorname{rk}_P(A))=(1,\omega+1)$ are
   exactly the triples $(1,\omega+1,v)$, $v\in V_{\mathsf{AF}}$, each realised by a
   $2$-subhomogeneous AF Fell algebra of Pedersen length two, and $(1,\omega+1)$ is
   coordinatewise minimal among the rank pairs of algebras with positive automorphism
   length (Theorem 13.3 of {cite}`LupiniSpectralRanks2026`).

:::

*Proof summary.* If the dimension function is locally constant, the algebra is a
finite sum of unital homogeneous algebras, whose derivations are inner by Sproston's
theorem ({prf:ref}`thm-continuous-trace-derivations`) and whose inner automorphisms
form a closed subgroup by the theorem of Raeburn and Rosenberg, the spectrum being
compact (Theorem 0.8 of {cite}`RaeburnRosenberg1988`). Conversely, length zero forces
continuous trace (Theorem 3.1 of {cite}`Phillips1987`), and then Fell's condition and the
Hausdorff spectrum make the dimension locally constant. Otherwise the first residual
$\partial_1\operatorname{Prim}(A)$ is nonempty, so the Pedersen length is at least two
and the Pedersen rank at least $\omega+1$. Positive derivation and automorphism lengths
agree for unital algebras ({prf:ref}`thm-la-der-equality`). The general exclusions leave the values in
$V_{\mathsf{AF}}$, and the AF realisations of
[](#sec-dynamical-spectra-af) and {prf:ref}`thm-la-spr-upper` have ranks
$(1,\omega+1)$.
