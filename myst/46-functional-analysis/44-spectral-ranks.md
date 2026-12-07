(sec-spectral-ranks)=
# Spectral ranks and dynamical lengths of preliminary algebras

A C*-algebra is *preliminary* if all its irreducible representations are
finite-dimensional; such algebras have also been called FDI algebras. Their
dimensions may be unbounded and may change in every neighbourhood of a primitive
ideal; and even where the dimension is constant, an automorphism that is locally
implemented by unitaries need not be implemented by a unitary multiplier. The
first failure is measured by the Pedersen rank and the Pedersen length, which
record how often the dimension function must be stripped of its locus of local
constancy, and by the Fell rank, which does the same for the ranks of positive
elements and characterises liminal algebras; these come from an arXiv preprint of
LogicArtificialis {cite}`LupiniPreliminary2026`, whose proofs are reproduced in
[](#sec-proofs-fell-pedersen-ranks). The second failure is measured by the
automorphism length of [](#sec-derivation-automorphism-length). A preprint
of LogicArtificialis posted on Zenodo {cite}`LupiniSpectralRanks2026` determines
exactly which triples of the three invariants occur: every ordinal and every
half-stage value of the automorphism length already occurs for algebras whose
irreducible representations all have dimension two, the upper fractional values
need a genuine jump of the dimension, and a Fell rank larger than one forces length
at least one. Its proofs are reproduced in [](#sec-proofs-spectral-ranks).
Neither preprint has been refereed.

:::{prf:definition} Weighted spaces and their ranks
:label: def-la-spr-weighted-space

A *Fell space* is a second countable, locally compact, hereditarily Baire
$T_0$ space. A *weight* on a second countable space $X$ is a function
$w\colon X\to\{0,1,2,\ldots,\infty\}$ such that $\sum_{y\in L}w(y)\leq\liminf_iw(x_i)$
for every sequence $(x_i)$ with set of limits $L$. A *preliminary space* is a
Fell space with a weight taking values in $\{1,2,\ldots\}$; we also call it a
*preliminary weighted space*. For such a space, let $Y_{\mathrm{lc}}$ be the set of
points of a subspace $Y$ at which $w|_Y$ is locally constant, and define

$$
\partial_0X=X,\qquad \partial_{\alpha+1}X=\partial_\alpha X\setminus(\partial_\alpha X)_{\mathrm{lc}},
\qquad \partial_\lambda X=\bigcap_{\alpha<\lambda}\partial_\alpha X\ (\lambda\text{ limit}),
$$

and $\sigma_\alpha X=\partial_\alpha X\setminus\partial_{\alpha+1}X$. For $x\in\sigma_\alpha X$ put
$o_w(x)=\alpha$ and $\operatorname{rk}_w(x)=\omega\alpha+w(x)$; the *length* and
the *rank* of $(X,w)$ are

$$
o(X,w)=\min\{\alpha:\partial_\alpha X=\varnothing\},\qquad
\operatorname{rk}(X,w)=\sup_{x\in X}\operatorname{rk}_w(x),
$$

both $0$ for the empty space (Definitions 2.1 and 2.4 of {cite}`LupiniPreliminary2026`).
:::

:::{prf:definition} Fell rank, Pedersen rank and full frank
:label: def-la-spr-ranks

Let $A$ be a separable C*-algebra of type I, with spectrum $\widehat A$ identified with
$\operatorname{Prim}(A)$. For $a\in A_+$ the function $w_a([\pi])=\operatorname{rank}\pi(a)$
is a weight on $\widehat A$, and so is the dimension function $w_A([\pi])=\dim\pi$
(Proposition 3.1 of {cite}`LupiniPreliminary2026`). A *local section* at
$t\in\widehat A$ is a pair $(U,a)$ with $U$ an open neighbourhood of $t$ and $a\in A_+$
such that $0<w_a(s)<\infty$ for $s\in U$ (Definition 3.2 of {cite}`LupiniPreliminary2026`).
The *Fell rank* of $t$ and of $A$ are

$$
\operatorname{rk}_F(t,A)=\inf_{(U,a)}\operatorname{rk}(U,w_a|_U),\qquad
\operatorname{rk}_F(A)=\sup_{t\in\widehat A}\operatorname{rk}_F(t,A),
$$

where the infimum over no local sections is a symbol $\infty$ larger than every
ordinal, and $\operatorname{rk}_F(0)=0$ (Definition 4.5 of {cite}`LupiniPreliminary2026`). If
$A$ is preliminary, its *Pedersen length* and *Pedersen rank* are

$$
\ell_P(A)=o(\widehat A,w_A),\qquad
\operatorname{rk}_P(A)=\operatorname{rk}(\widehat A,w_A)
$$

(Definition 4.1 of {cite}`LupiniPreliminary2026`). The *automorphism length* of $A$ is
$q(A)=\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))$, where
$\operatorname{Aut}(A)$ has the point-norm topology and
$\operatorname{Inn}(A)=\{\operatorname{Ad}u:u\in U(M(A))\}$ the Polish topology of
$U(M(A))/U(Z(M(A)))$, the unitary group of the multiplier algebra having the strict
topology; for unital $A$ it is $\ell_{\operatorname{Aut}}(A)$
({prf:ref}`def-la-dynamical-length`). The *full frank* of a preliminary
algebra is
$\operatorname{frank}^{\mathrm{full}}(A)=(\operatorname{rk}_F(A),\operatorname{rk}_P(A),q(A))$
(Section 1.1 and Definitions 3.10 and 3.12 of {cite}`LupiniSpectralRanks2026`).
:::

The finite part of the Pedersen rank matters: $\operatorname{rk}_P(M_n)=n$. A nonzero
algebra has Fell rank one exactly when it satisfies Fell's condition
(Section 4.2 of {cite}`LupiniPreliminary2026`), that is, when it is a Fell algebra
({prf:ref}`def-fell-algebra`). Write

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

:::{prf:remark} Element weights
:label: rem-la-spr-convention

The Pedersen rank is the rank of the single weight $w_A$, not a supremum over the
weights $w_a$ of elements. For the convergent sequence $X=\{0\}\cup\{1/n:n\geq1\}$ and
$A=C(X,M_2)$ the dimension is constantly two, so $\ell_P(A)=1$,
$\operatorname{rk}_P(A)=2$ and $\operatorname{rk}_F(A)=1$; but the positive element
$a(t)=\operatorname{diag}(1,t)$ has $w_a(0)=1$ and $w_a(1/n)=2$, so
$\operatorname{rk}(X,w_a)=\omega+1$, and the hereditary subalgebra generated by $a$ has
Pedersen rank $\omega+1$, larger than that of $A$. The unital
$2$-subhomogeneous algebra $\{f\in C(X,M_2):f(0)\in\mathbb C1_2\}$ has Pedersen length two
and Pedersen and Fell rank $\omega+1$ (Examples 6.2 and 6.3 of {cite}`LupiniPreliminary2026`).
:::

:::{prf:proposition} LogicArtificialis {cite}`LupiniPreliminary2026`
:label: prop-la-spr-basic

Let $A$ be a separable C*-algebra of type I.

1. For a preliminary space the derivative $(\partial_\alpha X)$ vanishes at a
   countable ordinal, and its strata $\sigma_\alpha X$ are locally compact Polish spaces
   on which the weight is locally constant (Lemma 2.3 of {cite}`LupiniPreliminary2026`).
   If $A$ is preliminary, there is a continuous increasing chain of ideals
   $(I_\alpha)_{\alpha\leq\ell_P(A)}$ from $0$ to $A$ whose subquotients
   $I_{\alpha+1}/I_\alpha$ have spectrum $\sigma_\alpha\widehat A$ and are countable direct
   sums of homogeneous algebras; $\ell_P(A)=1$ exactly when $A\neq0$ and $w_A$ is
   locally constant (Proposition 4.4 of {cite}`LupiniPreliminary2026`).
2. Every Fell rank of a point that is an ordinal is of the form $\omega\alpha+1$,
   and every nonzero countable Fell rank of an algebra lies in $\mathcal F$
   (Corollary 4.8 of {cite}`LupiniPreliminary2026`).
3. The Fell ranks of the points of an ideal are the same in the ideal and in $A$;
   if $A$ is preliminary, then $\operatorname{rk}_F(t,A)\leq\operatorname{rk}_P(t,A)$ for
   every $t$ and $\operatorname{rk}_F(A)\leq\operatorname{rk}_P(A)$
   (Proposition 4.6 of {cite}`LupiniPreliminary2026`). The Pedersen length, the Pedersen rank
   and the Fell rank of a countable direct sum are the suprema of those of the
   summands, and if $\ell_P(A)=\alpha+1$ and the dimensions on the last stratum are at
   most $m$, then $\operatorname{rk}_P(M_d(A))=\omega\alpha+dm$
   (Lemma 7.1 of {cite}`LupiniPreliminary2026`).
4. If $A\neq0$ is preliminary and $n\geq1$, then $\operatorname{rk}_P(A)\leq n$ if
   and only if $w_A$ is locally constant and bounded by $n$, if and only if
   $A\cong\bigoplus_{d=1}^nA_d$ with each $A_d$ zero or $d$-homogeneous; so
   $\operatorname{rk}_P(A)=1$ exactly when $A$ is commutative. If the dimensions are at
   most $n$, then $\ell_P(A)\leq n$ and $\operatorname{rk}_P(A)\leq\omega(n-1)+1$
   (Proposition 6.1 of {cite}`LupiniPreliminary2026`).
5. If $A\neq0$ has compact spectrum, in particular if $A$ is unital, then
   $\ell_P(A)=\alpha+1$ and $\operatorname{rk}_P(A)=\omega\alpha+d$ for some countable
   $\alpha$ and $d\geq1$ when $A$ is preliminary, and $\operatorname{rk}_F(A)=\omega\beta+1$
   for some countable $\beta$, attained at a point, when $A$ is liminal
   (Proposition 5.4 of {cite}`LupiniPreliminary2026`).

:::

:::{prf:proof}
Item (1) is {prf:ref}`lem-fpr-exhaustion` and
{prf:ref}`prop-fpr-homogeneous-filtration`, item (2) is
{prf:ref}`cor-fpr-fell-point-form`, item (3) is
{prf:ref}`prop-fpr-fell-locality` and {prf:ref}`lem-fpr-sums`, and item (5) is
{prf:ref}`prop-fpr-compact-spectrum`. Item (4) is
{prf:ref}`prop-fpr-finite-pedersen`, with
{prf:ref}`prop-fpr-homogeneous-filtration` for local constancy; for $n=1$ the
decomposition makes $A$ a $1$-homogeneous, hence commutative, algebra.
:::

*Proof summary.* The closed sets $\{w\leq n\}$ cover each nonempty derivative,
which is a Baire space, so one of them has interior, and each step removes a
nonempty open set; second countability bounds the length of the derivative. The
open sets $\partial_0\widehat A\setminus\partial_\alpha\widehat A$ give the ideals of (1).
For (2), a local section $(U,a)$ is the dimension weight of the hereditary subalgebra
generated by $a$ over $U$; on the stratum of $t$ that subalgebra is homogeneous near
$t$, and a rank-one section of Fell's local form ({prf:ref}`thm-fell-homogeneous`)
lifted along a strictly positive element of the earlier ideal gives a section of
weight one at $t$ of the same order. A strictly positive element is a local section
with weight $w_A$, which gives (3); a countable supremum of ordinals
$\omega\alpha+1$ that is not attained is $\omega\lambda$ with $\lambda$ a limit. For (5), a
compact spectrum cannot be exhausted at a limit stage.

:::{prf:theorem} LogicArtificialis {cite}`LupiniPreliminary2026`
:label: thm-la-spr-characterisations

Let $A$ be a separable C*-algebra.

1. If $A$ is of type I, then $A$ is liminal if and only if every point of
   $\widehat A$ has a local section, if and only if $\operatorname{rk}_F(A)<\omega_1$
   (Theorem 5.1 of {cite}`LupiniPreliminary2026`).
2. $A$ is preliminary if and only if there are a countable ordinal $\delta$ and an
   increasing chain of closed ideals $(I_\alpha)_{\alpha\leq\delta}$ with $I_0=0$,
   $I_\delta=A$ and $I_\lambda=\overline{\bigcup_{\alpha<\lambda}I_\alpha}$ for limit $\lambda$,
   such that each $I_{\alpha+1}/I_\alpha$ is a countable $c_0$-direct sum of homogeneous
   algebras of finite dimensions, which may vary between the summands. Then
   $\ell_P(A)$ and $\operatorname{rk}_P(A)$ are countable, and $\ell_P(A)$ is the least
   length $\delta$ of such a chain (Theorem 5.2 of {cite}`LupiniPreliminary2026`).

:::

:::{prf:proof}
Items (1) and (2) are {prf:ref}`thm-fpr-ccr` and {prf:ref}`thm-fpr-preliminary`.
:::

*Proof summary.* In a liminal algebra, cutting a positive element down by
functional calculus gives local sections of finite rank. Conversely, a local section
$(U,a)$ is the dimension-weighted spectrum of a full hereditary preliminary
subalgebra of the ideal over $U$, so that ideal is liminal; the countable local
bounds combine into a countable bound by second countability. For (2), the chain of
{prf:ref}`prop-la-spr-basic`(1) has length $\ell_P(A)$. Conversely, an
irreducible representation is nonzero on a first ideal $I_{\alpha+1}$ of a chain as in
(2), so it is a representation of a homogeneous summand of $I_{\alpha+1}/I_\alpha$ and
finite-dimensional. Each layer has locally constant dimension, so by induction the
$\alpha$-th derivative misses the spectrum of $I_\alpha$, and the chain is at least
$\ell_P(A)$ long.

:::{prf:theorem} LogicArtificialis {cite}`LupiniPreliminary2026`
:label: thm-la-spr-values

1. The Fell ranks of the nonzero separable liminal C*-algebras are exactly the
   members of $\mathcal F$, and each is the Fell rank of a separable preliminary AF
   algebra with countable Hausdorff spectrum
   (Theorem 5.1 and Corollary 7.5 of {cite}`LupiniPreliminary2026`).
2. Every nonzero countable ordinal is the Pedersen rank of a separable preliminary
   AF algebra of Fell rank one with countable Hausdorff spectrum
   (Corollaries 7.4 and 7.8 of {cite}`LupiniPreliminary2026`).
3. For every countable $\alpha$ there is a separable unital preliminary AF algebra
   $A_\alpha$ with countable compact Hausdorff spectrum, $\ell_P(A_\alpha)=\alpha+1$ and
   $\operatorname{rk}_P(A_\alpha)=\operatorname{rk}_F(A_\alpha)=\omega\alpha+1$
   (Theorem 7.3 of {cite}`LupiniPreliminary2026`). The Pedersen lengths and ranks of the
   nonzero separable unital preliminary algebras are exactly the nonzero countable
   successor ordinals, and the Fell ranks of the nonzero separable unital liminal
   algebras are exactly the ordinals $\omega\alpha+1$ with $\alpha$ countable
   (Corollary 7.6 of {cite}`LupiniPreliminary2026`).

:::

:::{prf:proof}
By {prf:ref}`thm-fpr-ccr` the Fell rank of a nonzero separable liminal algebra is a
nonzero countable ordinal, so item (1) is {prf:ref}`cor-fpr-all-fell`. Item (2) is
{prf:ref}`cor-fpr-all-pedersen` and {prf:ref}`cor-fpr-independent-pedersen`, and
item (3) is {prf:ref}`thm-fpr-successor-realization` and
{prf:ref}`cor-fpr-unital-realizations`.
:::

*Proof summary.* By {prf:ref}`prop-la-spr-basic`(2) and
{prf:ref}`thm-la-spr-characterisations`(1) the Fell ranks of liminal algebras lie
in $\mathcal F$. The algebras $A_\alpha$ start from $\mathbb C$ and iterate the scalar
unitisation of countable direct sums of matrix amplifications; a distinguished
character survives to the $\alpha$-th derivative and forces Fell rank
$\omega\alpha+1$: a positive element that is nonzero there is invertible on almost all
summands, so near that character its weight is the dimension weight. Direct sums give the limit values. A preliminary hereditary
subalgebra of $C_0(X)\otimes\mathcal K$ with spectrum $X$, dimension function any lower
semicontinuous $w$ and Fell rank one gives (2), and
{prf:ref}`prop-la-spr-basic`(5) gives the restrictions in the unital case.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-ranks

1. The pairs $(\operatorname{rk}_F(A),\operatorname{rk}_P(A))$ of the nonzero
   separable preliminary algebras are exactly the pairs $(\rho,\beta)$ with
   $\rho\in\mathcal F$ and $\rho\leq\beta<\omega_1$; each is realised by an algebra with
   Hausdorff primitive ideal space (Proposition 3.34 of {cite}`LupiniSpectralRanks2026`).
2. For every nonzero countable ordinal $\beta$ there is a separable preliminary Fell
   algebra of Pedersen length $\beta$ (Theorem 3.24 of {cite}`LupiniSpectralRanks2026`).
3. If $\operatorname{rk}_P(A)=1$, then $q(A)=0$
   (Proposition 3.20 of {cite}`LupiniSpectralRanks2026`).

:::

:::{prf:proof}
Item (1) is {prf:ref}`prop-spr-rank-pairs`, item (2) is
{prf:ref}`thm-spr-fell-arbitrary-pedersen`, and item (3) is
{prf:ref}`prop-spr-ra-low`.
:::

*Proof summary.* Necessity in (1) is {prf:ref}`prop-la-spr-basic`(3) and
{prf:ref}`thm-la-spr-values`(1). One-point compactifications of sums of weighted
compacta give a compact metrisable weighted space of each rank $\omega\alpha+n$, and
the algebra of compact operators on the Hilbert module of
{prf:ref}`ex-hilbert-module-dimensions` realises its weight as the dimension
function of a Fell algebra $B_\beta$ of ranks $(1,\beta)$; sums $D_\rho\oplus B_\beta$ with
algebras $D_\rho$ of ranks $(\rho,\rho)$ realise every pair. For (3), an algebra of
Pedersen rank one is commutative, so $\operatorname{Inn}(A)$ is trivial and
$\operatorname{Aut}(A)/\operatorname{Inn}(A)$ is a Polish group.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-continuous-trace

1. If $A$ is a separable preliminary algebra and $\operatorname{Inn}(A)$ is a
   $\boldsymbol\Sigma^0_3$ subset of $\operatorname{Aut}(A)$, then $A$ has continuous
   trace; in particular $q(A)<1$ implies $\operatorname{rk}_F(A)=1$
   (Theorem 4.1 of {cite}`LupiniSpectralRanks2026`).
2. For every separable C*-algebra $A$ with continuous trace,
   $\ell_{\mathrm{Ph}}(\operatorname{Aut}(A)/\operatorname{Inn}(A))$ is a countable
   ordinal or a half-stage value $\alpha+\tfrac12$, without any assumption of
   stability, unitality or constant dimension
   (Theorem 4.2 of {cite}`LupiniSpectralRanks2026`).
3. The value $\tfrac12+\varepsilon$ is not the automorphism length of a preliminary algebra,
   and $\operatorname{rk}_P(A)\leq\omega$ implies $\operatorname{rk}_F(A)=1$ and
   $q(A)\in\mathcal Q_0$ (Corollary 4.6 of {cite}`LupiniSpectralRanks2026`).
4. If $X$ is the mapping telescope of the maps $S^1\to S^1$ of degree two and
   $\mathcal K$ the compact operators on $\ell^2$, then $q(C_0(X,\mathcal K))=\tfrac12$
   (Example 4.5 of {cite}`LupiniSpectralRanks2026`).

:::

:::{prf:proof}
Items (1)–(4) are {prf:ref}`thm-spr-low-complexity` and {prf:ref}`thm-spr-ct-thm-ct`,
{prf:ref}`cor-spr-low-exclusions` and {prf:ref}`ex-spr-stable-half`.
:::

*Proof summary.* For (1): if some derivation were not implemented by a
multiplier, the derivation dichotomy ({prf:ref}`thm-la-der-dichotomy`) would reduce
$E_0^{\mathbb N}$, which is not reducible to a $\boldsymbol\Sigma^0_3$ equivalence
relation, to inner equivalence of automorphisms; so every derivation is implemented by
a multiplier, the Akemann–Pedersen theorem makes $A$ a sum of a continuous-trace
algebra and simple algebras, and a simple preliminary algebra is a matrix algebra. For (2),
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

:::{prf:proof}
Item (1) is {prf:ref}`prop-spr-hg-spectrum`, together with $M_2$ for the value
$0$, and item (2) is {prf:ref}`cor-spr-ct-nonsmooth`.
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

:::{prf:proof}
This is {prf:ref}`thm-spr-upper-carriers`.
:::

*Proof summary.* The algebra is the polarised boundary algebra of a compact
zero-dimensional scalar incidence system of the appropriate upper fractional length,
as in {prf:ref}`thm-la-afs-realizations`. Its first derivation residual is the
scalar incidence cover; a comparison through small logarithm charts leaves for the
automorphism residual the upper fractional value or the next lower fractional value,
and the latter is excluded by a first-stage comparison of strict multiplier
automorphisms with a weighted scalar Stone model, valid for every separable preliminary
algebra. The dimension is two off a closed set and one on it, so the ranks are
$(1,\omega+1)$.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-classification

A triple $(\rho,\beta,q)$ is the full frank of a nonzero separable preliminary C*-algebra if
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

:::{prf:proof}
This is {prf:ref}`thm-spr-classification`, with {prf:ref}`rem-spr-zero` for the
zero algebra.
:::

*Proof summary.* Necessity combines {prf:ref}`thm-la-spr-ranks`, the
commutativity of algebras of Pedersen rank one, {prf:ref}`thm-la-spr-continuous-trace`
and the exclusion of every lower fractional value for separable preliminary algebras. For
sufficiency, the rank carriers $D_\rho$ have length zero for $\rho=1$ and one
otherwise, and the Fell algebras $B_\beta$ of {prf:ref}`thm-la-spr-ranks` have
length zero. Direct sums of these with a homogeneous algebra of
{prf:ref}`thm-la-spr-homogeneous` or an algebra $U_\alpha$ of
{prf:ref}`thm-la-spr-upper` adjust the ranks, while the canonical Solecki stages of
a product are the products of the stages, so that the length is preserved.

:::{prf:theorem} LogicArtificialis {cite}`LupiniSpectralRanks2026`
:label: thm-la-spr-unital

Let $A$ be a nonzero separable unital preliminary C*-algebra.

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

:::{prf:proof}
Item (1) is {prf:ref}`prop-spr-zero-profile` and item (2) is
{prf:ref}`thm-spr-unital-dynamics`.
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
