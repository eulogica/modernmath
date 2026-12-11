(sec-lengths-primitive-ideal-space)=
# Dynamical lengths and the primitive ideal space

For a unital C*-algebra $A$, the inner derivations form a norm-closed subspace
of the derivations exactly when the distance from $a$ to the centre of $A$ is
bounded by a constant multiple of the norm of $\operatorname{ad}(a)$, and
Somerset computed the best such constant for self-adjoint $a$ from the
primitive ideal space of $A$; thus a topological invariant of the primitive
ideal space decides whether the inner derivations are norm closed
({prf:ref}`thm-klr-closed` and {prf:ref}`thm-somerset-orc`). The derivation length and
the automorphism length of LogicArtificialis
([](#sec-derivation-automorphism-length)) measure, on the scale
$\omega_1^{\mathrm{Ph}}$, how far the inner derivations and the inner
automorphisms are from being closed. The results of this section,
from a preprint of LogicArtificialis posted on Zenodo
{cite}`LupiniPrimitive2026`, show that the primitive ideal space determines both
lengths from one upwards, and that, for algebras whose irreducible
representations are finite-dimensional, the primitive ideal space together
with the dimensions of these representations determines both lengths. The
preprint has not
been refereed; its proofs are reproduced in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:remark}
:label: rem-la-low-lengths

Let $A$ be a separable unital C*-algebra. Then $\ell_{\operatorname{Aut}}(A)=0$
if and only if $A$ has continuous trace
({prf:ref}`thm-la-der-continuous-trace`), and
$\ell_{\operatorname{Aut}}(A)\leq\tfrac12$ if and only if every derivation of
$A$ is inner. Moreover $\ell_{\operatorname{aut}}(A)\leq1$ if and only if
$\operatorname{inn}(A)$ is norm closed in $\operatorname{aut}(A)$, if and only
if $\operatorname{Inn}(A)$ is closed in the uniform metric, if and only if
$\ell_{\operatorname{Aut}}(A)\leq1$ ({prf:ref}`thm-la-der-unital`). If
$\ell_{\operatorname{aut}}(A)>0$ then
$\ell_{\operatorname{Aut}}(A)=\ell_{\operatorname{aut}}(A)$, and if
$\ell_{\operatorname{aut}}(A)=0$ then $\ell_{\operatorname{Aut}}(A)\in\{0,\tfrac12\}$;
neither length is a nonzero limit ordinal ({prf:ref}`thm-la-der-equality`).
:::

The primitive ideal space $\operatorname{Prim}(A)$ and the connecting order
$\operatorname{Orc}(A)$ are as in [](#sec-primitive-ideal-space).

:::{prf:theorem} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: thm-la-prim-residuals

Let $A$ and $B$ be separable unital C*-algebras with homeomorphic primitive
ideal spaces. Then $\mathcal R(A)\cong\mathcal R(B)$ as Banach spaces with a
Polish cover and $\mathcal R_{\mathbb T}(A)\cong\mathcal R_{\mathbb T}(B)$ as
groups with a Polish cover: there are bijections, linear in the first case and
homomorphisms in the second, that have Borel lifts in both directions. The
residuals of $A$ and $B$ therefore have the same phantom lengths. No
hypothesis on the irreducible representations of $A$ and $B$ is needed.
:::

:::{prf:proof}
These are {prf:ref}`thm-pis-residual` and {prf:ref}`thm-pis-automorphism-residual`.
:::

*Proof summary.* Fix a countable base of $X=\operatorname{Prim}(A)$ and
let $F_X$ be the uniform closure of the real step functions on the Boolean
algebra it generates. By the Dauns–Hofmann theorem the bounded continuous
functions $C_b(X)$ act on $A$ as central elements, and the scalar fields in
$F_X$ approximate every self-adjoint element of $A$ up to a constant multiple
of the norm of its inner derivation, by Somerset's formula for that norm. This
identifies $\mathcal R(A)$ with a quotient $H_0(X)/N_X$ built from
$F_X/C_b(X)$ and the oscillation of step functions alone; circle-valued step
functions do the same for $\mathcal R_{\mathbb T}(A)$. A homeomorphism
$\operatorname{Prim}(A)\cong\operatorname{Prim}(B)$ carries one base, and
hence one model, to the other. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:theorem} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: thm-la-prim-derivation-length

Let $A$ and $B$ be separable unital C*-algebras with homeomorphic primitive
ideal spaces. Then

$$
\max\{1,\ell_{\operatorname{aut}}(A)\}=\max\{1,\ell_{\operatorname{aut}}(B)\}.
$$

In particular, if both derivation lengths are positive, they are equal. The
algebras need not be scattered, of type I, or with finite-dimensional
irreducible representations.
:::

*Proof summary.* By {prf:ref}`thm-la-prim-residuals` the residuals
$\mathcal R(A)$ and $\mathcal R(B)$ have the same phantom length $\xi$. A
positive derivation length is $1+\xi$ by definition, and when the derivation
length vanishes the residual is trivial, so that $\xi=0$; in both cases
$\max\{1,\ell_{\operatorname{aut}}\}=1+\xi$. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:theorem} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: thm-la-prim-automorphism-length

Let $A$ and $B$ be separable unital C*-algebras with homeomorphic primitive
ideal spaces. Then

$$
\max\{1,\ell_{\operatorname{Aut}}(A)\}=\max\{1,\ell_{\operatorname{Aut}}(B)\}.
$$

In particular, their automorphism lengths agree if both are at least one.
:::


*Proof summary.* The first assertion follows from
{prf:ref}`thm-la-prim-residuals` as for derivations: an automorphism length
at least one is one plus the phantom length of $\mathcal R_{\mathbb T}$, and an
automorphism length below one means that $\operatorname{Inn}$ is uniformly
closed, so that $\mathcal R_{\mathbb T}$ is trivial. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:example} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: ex-la-prim-automorphism-sharp

The equality of {prf:ref}`thm-la-prim-automorphism-length` fails for positive
automorphism lengths: let $X=\mathbb N\cup\{\infty\}$ be a convergent sequence with its
limit, $A=M_{2^\infty}\oplus C(X)$ the direct sum of the CAR algebra and $C(X)$, and $B$
the unitisation of $c_0(\mathbb N,M_2)$. Then
$\operatorname{Prim}(A)\cong\operatorname{Prim}(B)$, while
$\ell_{\operatorname{Aut}}(A)=\tfrac12$ and $\ell_{\operatorname{Aut}}(B)=1$.
:::

:::{prf:proof}
This is {prf:ref}`ex-pis-auto-counterexample`.
:::

*Proof summary.* Every derivation of $A$ is inner by Sakai's theorem for the simple
summand, but $A$ does not have continuous trace, so $\ell_{\operatorname{Aut}}(A)=\tfrac12$
by {prf:ref}`rem-la-low-lengths`. The algebra $B$ has an outer derivation,
coordinatewise commutation with $\operatorname{diag}(1,-1)$, while its residual is
trivial, like that of $C(X)$, by {prf:ref}`thm-la-prim-residuals`; hence
$\ell(B)=(1,1)$.

:::{prf:corollary} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: cor-la-prim-dynamical-length

If $A$ and $B$ are separable unital C*-algebras with homeomorphic primitive
ideal spaces and positive derivation lengths, then $\ell(A)=\ell(B)$.
:::


*Proof summary.* A positive derivation length forces automorphism length
at least one ({prf:ref}`rem-la-low-lengths`), so
{prf:ref}`thm-la-prim-derivation-length`
and {prf:ref}`thm-la-prim-automorphism-length` apply to both coordinates. The
proof is in [](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:example} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: ex-la-prim-positive-lengths

The hypothesis on the derivation lengths in {prf:ref}`cor-la-prim-dynamical-length`
cannot be dropped: with $X$ as in {prf:ref}`ex-la-prim-automorphism-sharp`, the
algebras $C(X)$ and the unitisation of $c_0(\mathbb N,M_2)$ have homeomorphic primitive
ideal spaces and dynamical lengths $(0,0)$ and $(1,1)$.
:::

:::{prf:proof}
This is {prf:ref}`ex-pis-weight`.
:::

A C*-algebra is *preliminary* (or FDI) if all its irreducible representations are
finite-dimensional. Then every primitive quotient of $A$ is a full matrix
algebra, and the *dimension weight* of $A$ is the function
$w_A\colon\operatorname{Prim}(A)\to\mathbb N$ with $A/x\cong M_{w_A(x)}$
(Lemma 9.1 of {cite}`LupiniPrimitive2026`).

:::{prf:theorem} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: thm-la-prim-fdi

Let $A$ and $B$ be separable unital preliminary C*-algebras.

1. $\ell_{\operatorname{aut}}(A)=0$ if and only if $w_A$ is locally
   constant, and then $\ell(A)=(0,0)$.
2. If $\operatorname{Prim}(A)$ and $\operatorname{Prim}(B)$ are
   homeomorphic and $w_A$ is locally constant if and only if $w_B$ is, then
   $\ell(A)=\ell(B)$.

In particular, the primitive ideal space with its dimension weight determines
the dynamical length of a separable unital preliminary C*-algebra, and the automorphism
length $\tfrac12$ does not occur for such algebras.
:::

:::{prf:proof}
The dimension weight is well defined by {prf:ref}`lem-pis-weight`, and the
equivalence in part (1) is {prf:ref}`prop-pis-zero`. The rest is proved in
[](#sec-pis-weight), whose proof also shows that the automorphism length
vanishes when the derivation length does, and that the automorphism length $1/2$
does not occur for separable unital preliminary $C^*$-algebras.
:::

*Proof summary.* If every derivation is inner, the algebra is a finite
direct sum of homogeneous algebras of finite degree and simple algebras, by
Akemann and Pedersen; in the preliminary case the simple summands are matrix
algebras, so the weight is locally constant. Conversely, if the weight is
locally constant, its finitely many clopen fibres give central projections by
the Dauns–Hofmann theorem, hence a decomposition into homogeneous summands,
each with only inner derivations by Sproston's theorem. Such sums have
continuous trace, so their automorphism length is zero. Part (2) then follows
from {prf:ref}`cor-la-prim-dynamical-length`. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:corollary} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: cor-la-prim-connecting-order

For every separable unital C*-algebra $A$,

$$
\ell_{\operatorname{aut}}(A)\leq1\iff\ell_{\operatorname{Aut}}(A)\leq1\iff
\operatorname{Orc}(\operatorname{Prim}(A))<\infty .
$$

:::

:::{prf:proof}
This is part of {prf:ref}`cor-pis-connecting-order`.
:::

*Proof summary.* By Somerset's theorem, the connecting order of
$\operatorname{Prim}(A)$ is finite exactly when $\operatorname{inn}(A)$ is
norm closed, and by {prf:ref}`rem-la-low-lengths` this means
$\ell_{\operatorname{aut}}(A)\leq1$, or equivalently
$\ell_{\operatorname{Aut}}(A)\leq1$. In the scalar model of
{prf:ref}`thm-la-prim-residuals`, the same bound says, by the open mapping
theorem, that the quotient norm of a step function modulo $C_b(X)$ is
controlled by its oscillation; the preprint characterises the higher ordinal
bounds by similar estimates along the canonical filtration of the model. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

(sec-proofs-lengths-primitive-ideal-space)=
## Proofs: dynamical lengths and the primitive ideal space

This subsection and the ten that follow reproduce, from the preprint of LogicArtificialis
{cite}`LupiniPrimitive2026` in its version of 15 November 2026, the proofs of the results
stated above. The text is that of the preprint, with British spelling: its sections appear
as subsections, its macros are expanded and its labels renamed, *preliminary*
replaces the preprint's FDI, and its introduction is reduced to the notation that its main
results use. The main results of the preprint are {prf:ref}`thm-la-prim-derivation-length`
and {prf:ref}`thm-la-prim-automorphism-length`, {prf:ref}`cor-la-prim-dynamical-length` and
part (2) of {prf:ref}`thm-la-prim-fdi`, and its dynamical length is that of
{prf:ref}`def-la-dynamical-length`; they are not stated again, and the proofs that the
preprint gives of the results are their proofs. The preprint has not been refereed. Each
result stated above is proved under its statement, from those of the preprint. As the
encyclopaedia requires every result to have a proof of its own, the joint proof of
{prf:ref}`cor-la-prim-dynamical-length` and {prf:ref}`thm-la-prim-fdi` is split in
two, and {prf:ref}`thm-pis-automorphism-residual` receives a proof of its own, marked as
added, from the joint proof of {prf:ref}`thm-pis-residual`
and {prf:ref}`thm-pis-automorphism-residual`. The remark that
{prf:ref}`thm-la-prim-automorphism-length` is sharp, which rests on a later example,
stands with the notation of the preprint instead of in the statement of the theorem.

(sec-pis-main-results)=
## Notation of the preprint

Write $\operatorname{aut}(A)$ for the real vector space of bounded $*$-derivations
and $\operatorname{inn}(A)$ for its subspace of inner $*$-derivations. For $a=a^*$
and $u\in U(A)$ we use $\operatorname{ad}(ia)(b)=i(ab-ba)$ and
$\operatorname{Ad}(u)(b)=ubu^*$, and we write
$\operatorname{Inn}(A)=\{\operatorname{Ad}(u):u\in U(A)\}$ and
$\operatorname{Out}(A)=\operatorname{Aut}(A)/\operatorname{Inn}(A)$.
Norms of these maps are operator norms; the uniform metric on
$\operatorname{Aut}(A)$ is $\|\alpha-\beta\|$, whereas its usual Polish topology
is pointwise norm convergence. Every bounded complex derivation is
of the form $\delta_1+i\delta_2$ with $\delta_1,\delta_2\in\operatorname{aut}(A)$,
so the assertion that all derivations are inner is equivalent to the
same assertion for bounded $*$-derivations.
We use $\mathbb N=\{1,2,\ldots\}$ and $\omega=\{0,1,2,\ldots\}$,
and reserve $\varepsilon$ for the formal fractional values in the
length scale, recalled in [](#sec-pis-cutoffs).

For a topological space $X$, the *connecting order*
$\operatorname{Orc}(X)$ is the supremum of the diameters of the
components of the graph on $X$ in which two points are adjacent when
they cannot be separated by disjoint open sets, with the convention
that a single point has diameter one.

A $C^*$-algebra is *preliminary* if every irreducible representation
is finite-dimensional.

We use the length conventions of {cite}`LupiniDerivationLength2026`, with the
corrected complexity classification of {cite}`LupiniCorrigendum2026`, and abbreviate
$d(A)=\ell_{\operatorname{aut}}(A)$ and $q(A)=\ell_{\operatorname{Aut}}(A)$. This agrees with
Section 2 of {cite}`LupiniCartanLength2026`: the pair $\ell(A)$ comprises the third
and fifth coordinates of the dynamical length $\ell(A,D)$ of a
Cartan pair. In particular,
Theorem 9.29 of {cite}`LupiniDerivationLength2026` gives

$$
 \ell_{\operatorname{aut}}(A)>0\ \Longrightarrow\
 \ell_{\operatorname{Aut}}(A)=\ell_{\operatorname{aut}}(A),\qquad
 \ell_{\operatorname{aut}}(A)=0\ \Longrightarrow\
 \ell_{\operatorname{Aut}}(A)\in\{0,1/2\}.
$$ (eq-pis-unital-comparison)

The only possible unequal pair is therefore $(0,1/2)$.

The analogue of {prf:ref}`thm-la-prim-automorphism-length` with “positive”
in place of “at least one” is false: {prf:ref}`ex-pis-auto-counterexample` has lengths
$1/2$ and $1$ on homeomorphic primitive ideal spaces.

For a preliminary algebra $A$, define its *dimension weight* by

$$
 w_A:\operatorname{Prim}(A)\longrightarrow\mathbb N,\qquad
 w_A(x)=n\quad\text{when }A/x\cong M_n.
$$

{prf:ref}`lem-pis-weight` proves that this is well defined.

The underlying endpoint characterization is

$$
 d(A)=0\quad\Longleftrightarrow\quad w_A\text{ is locally constant}
$$

for separable unital preliminary algebras ({prf:ref}`prop-pis-zero`).

(sec-pis-residual)=
## The norm-approximately inner residual

A *Banach space with a Polish cover* is a quotient $V/N$, where
$V$ and $N$ are separable Banach spaces and $N\to V$ is a continuous
injective linear map; the intrinsic topology of $N$ may be finer than
its inherited topology. It is *phantom* when $N$ is dense in $V$.
This is the terminology of Subsection 2.4 of {cite}`LupiniDerivationLength2026`.
For groups we retain the traditional
term *Polishable subgroup* for a subgroup with an intrinsic
Polish group topology making its inclusion continuous; this is a
“Polish subgroup” in Subsection 2.3 of {cite}`LupiniDerivationLength2026`.
For quotients with Banach or Polish covers, $\cong$ denotes a
basepoint-preserving bijection admitting Borel lifts in both directions,
in the sense of Subsection 2.5 of {cite}`LupiniDerivationLength2026`. In linear or group
contexts the bijection must also preserve the corresponding operations;
the lifts need not be linear or homomorphisms.
Preservation of intrinsic canonical
stages and denominator Borel classes is verified below for the
specific quotient maps used here.

For a phantom presentation $E_0/N$, write $E_\beta$ for its canonical
numerators. Its *phantom length* is specified by the following
bounds: the ordinal bound $\beta$ means $E_\beta=N$, the half-stage
bound $\beta+1/2$ means that $N$ is $F_\sigma$ in $E_\beta$, and the
upper fractional bound $\beta+1/2+\varepsilon$ means that $N$ is a
difference of two $G_\delta$ sets in $E_\beta$. At a successor $\beta$,
the lower fractional bound $\beta+1/2-\varepsilon$ instead means

$$
 N\in\boldsymbol\Pi^0_{1+\beta+1}(E_0)
       \cup\boldsymbol\Sigma^0_{1+\beta+1}(E_0).
$$

These are the conventions of Definition 2.2 and Subsection 2.2 of {cite}`LupiniDerivationLength2026`.
Stagewise classes use the intrinsic topology of $E_\beta$; the last
condition uses the original ambient topology. The ordered scale and
the full cutoff formulation are recalled in
[](#sec-pis-cutoffs), especially {prf:ref}`lem-pis-phantom-cutoffs`.

For a separable unital $C^*$-algebra $A$, put

$$
 N_A=\operatorname{inn}(A),\qquad
 P_A=\overline{\operatorname{inn}(A)}^{\,\|\cdot\|}\subseteq\operatorname{aut}(A),\qquad
 \mathcal R(A)=P_A/N_A.
$$

The denominator has its intrinsic Banach topology transported from
$A_\mathrm{sa}/Z(A)_\mathrm{sa}$ by $a\mapsto\operatorname{ad}(ia)$. Thus
$\mathcal R(A)$ is a Banach space with a Polish cover. By
Lemma 6.2 and Definition 6.3 of {cite}`LupiniDerivationLength2026`, the normalisation is

$$
 \ell_{\operatorname{aut}}(A)=
 \begin{cases}
 0,&\operatorname{aut}(A)=\operatorname{inn}(A),\\
 1+\ell_{\operatorname{Ph}}(\mathcal R(A)),&\operatorname{aut}(A)\ne\operatorname{inn}(A).
 \end{cases}
$$ (eq-pis-length)

The additions in this formula are on the left, with the formal
fractional conventions of [](#sec-pis-cutoffs). In particular,
the value $3/2-\varepsilon$ cannot be obtained by this shift, since
there is no value $1/2-\varepsilon$ in the residual scale.

:::{prf:theorem}
:label: thm-pis-residual

If $A$ and $B$ are separable unital $C^*$-algebras and
$\operatorname{Prim}(A)\cong\operatorname{Prim}(B)$, then

$$
 \mathcal R(A)\cong\mathcal R(B)
$$

as Banach spaces with Polish covers. In particular their canonical phantom
filtrations and phantom lengths agree. Neither a dimension weight nor
any restriction on irreducible representations is required.
:::

The countable-base scalar model in [](#sec-pis-base-models) proves
this theorem by expressing $\mathcal R(A)$ as a quotient constructed
from $\operatorname{Prim}(A)$.

(sec-pis-scalar-distance)=
## A scalar distance formula from the primitive topology

Let $A$ be a unital $C^*$-algebra and $X=\operatorname{Prim}(A)$. Represent $A$
faithfully in the bounded product

$$
 \mathcal M_A=\prod_{x\in X}^{\ell^\infty}A/x.
$$

Write $a_x=a+x$ and $\pi_x:A\to A/x$ for the quotient map.
We identify $\ell^\infty(X,\mathbb R)$ with the scalar self-adjoint fields
in this product. For a bounded real function $f$ on $X$, define

$$
 f^*(x)=\inf_{U\ni x}\sup_{y\in U}f(y),\qquad
 f_*(x)=\sup_{U\ni x}\inf_{y\in U}f(y),
$$

where $U$ ranges over open neighbourhoods. Then $f^*$ is upper
semicontinuous, $f_*$ is lower semicontinuous, and
$f_*\leq f\leq f^*$. Define the topological oscillation seminorm

$$
 o_X(f)=\frac12\sup_{x\in X}\bigl(f^*(x)-f_*(x)\bigr).
$$ (eq-pis-oscillation)

Its kernel is $C_b(X,\mathbb R)$: vanishing local oscillation is exactly
continuity. These definitions apply to all bounded functions, without
a measurability assumption. For an ideal $I\triangleleft A$, its
*primitive support* is the open set
$\operatorname{Prim}(A)\setminus\operatorname{hull}(I)$.

:::{prf:lemma} Positive partitions subordinate to ideals
:label: lem-pis-partition

If $U_1,\ldots,U_m$ is an open cover of $\operatorname{Prim}(A)$, there are
$e_i\in A_+$ such that $\sum_i e_i=1$ and
$\pi_x(e_i)=0$ for $x\notin U_i$.
:::

:::{prf:proof}

Let $I_i$ be the ideal with primitive support $U_i$. The finite sum
of these closed ideals is closed and has empty hull, hence equals
$A$. Choose $x_i\in I_i$ with $\sum_i x_i=1$, and put
$b=\sum_i x_i^*x_i$. The $C^*$-algebraic Cauchy–Schwarz inequality is

$$
 \Bigl(\sum_i x_i\Bigr)^*\Bigl(\sum_i x_i\Bigr)
 \leq m\sum_i x_i^*x_i;
$$

hence $b\geq m^{-1}1$, so $b$ is invertible. Set

$$
 e_i=b^{-1/2}x_i^*x_i b^{-1/2}.
$$

Then $e_i\in(I_i)_+$ and $\sum_i e_i=1$, as required.
:::

:::{prf:theorem} Scalar distance
:label: thm-pis-distance

For every bounded real scalar field $f$ on $X$,

$$
 \operatorname{dist}_{\mathcal M_A}(f1,A_\mathrm{sa})=o_X(f).
$$ (eq-pis-distance)

In particular this distance depends only on $X$.
:::

:::{prf:proof}

Suppose $a=a^*\in A$ and $\|a-f1\|\leq r$. The functions

$$
 m_a(x)=\min\sigma(\pi_x(a)),\qquad
 M_a(x)=\max\sigma(\pi_x(a))
$$

are respectively upper and lower semicontinuous
(Corollary 3.2(i) of {cite}`Somerset1993`). For example,
$\{x:M_a(x)>t\}$ is the primitive support of $(a-t)_+$; apply this
also to $-a$ for the minimum. The inequalities

$$
 f-r\leq m_a\leq M_a\leq f+r,
$$

together with the fact that $f^*$ is the least upper semicontinuous
majorant of $f$ and $f_*$ is the greatest lower semicontinuous
minorant, give after regularizing the outer bounds

$$
 f^*-r\leq m_a\leq M_a\leq f_*+r.
$$

Hence $o_X(f)\leq r$, proving the lower bound in
{eq}`eq-pis-distance`.

Conversely, fix $r>o_X(f)$ and put $u=f^*-r$ and $v=f_*+r$.
Then $u$ is upper semicontinuous, $v$ is lower semicontinuous, and
$u(x)<v(x)$ everywhere. For each $x$, choose a real $c_x$ strictly
between these two values. The open sets

$$
 U_x=\{y:u(y)<c_x<v(y)\}
$$

cover $X$. Since $A$ is unital, $X$ is quasi-compact, so retain
finitely many $U_{x_1},\ldots,U_{x_m}$. Apply
{prf:ref}`lem-pis-partition` and let $a=\sum_i c_{x_i}e_i$.
At every primitive quotient, terms with $y\notin U_{x_i}$ vanish,
while each remaining coefficient lies between $u(y)$ and $v(y)$.
The positive partition therefore gives

$$
 (f(y)-r)1\leq u(y)1\leq\pi_y(a)
 \leq v(y)1\leq(f(y)+r)1.
$$

Thus $\|a-f1\|\leq r$. Letting $r$ decrease proves the upper bound.
:::

:::{prf:remark}
:label: rem-pis-positive-partitions

The partition above is made of positive elements of ideals and need not
be central. Such partitions are available on non-Hausdorff primitive
ideal spaces, where ordinary scalar partitions of unity need not exist.
They permit the distance formula to retain non-Hausdorff gluing while
avoiding representation multiplicities. Somerset's
centre-distance formula instead passes through Glimm quotients and an
insertion theorem on the compact Hausdorff Glimm space
(Theorem 3.3 of {cite}`Somerset1993`); {prf:ref}`thm-pis-distance` is the dual
non-Hausdorff statement, measuring distance from a scalar field to
$A_\mathrm{sa}$. Together with {prf:ref}`lem-pis-circle-distance`, it also appears
as Lemma 9.18 of {cite}`LupiniDerivationLength2026`.
:::

(sec-pis-two-quotients)=
## Transport across closed quotients

The following transport principle, Lemma 4.5 of {cite}`LupiniDerivationLength2026`, is the
only comparison result needed for both the real and circle-valued
scalar models. We recall its proof from the quotient-transport results
of {cite}`LupiniCorrigendum2026`.

:::{prf:lemma}
:label: lem-pis-closed-normal

Let $N$ be a normal Polishable subgroup of a Polish group $G$, and let
$K\subseteq N$ be a closed normal subgroup of $G$. The natural
identification

$$
 G/N\cong(G/K)/(N/K)
$$

is Borel-definable in both directions and preserves every canonical
phantom stage, the additive, multiplicative, and difference Borel
classes of the denominator at every stage, the half-stage, and both
fractional values.
:::

:::{prf:proof}

Apply Corollary 9 of {cite}`LupiniCorrigendum2026` to the quotient homomorphism
$p:G\to G/K$. It carries each Solecki stage onto the corresponding
stage. Corollary 4 of the same paper, first for $p$ and then for its
restrictions to corresponding stages, preserves in both directions
every class $\boldsymbol\Sigma^0_\alpha$,
$\boldsymbol\Pi^0_\alpha$, and $D(\boldsymbol\Pi^0_\alpha)$.
This includes the intrinsic terminal tests and the ambient union of
pointclasses defining the lower fractional value. The induced quotient
isomorphism has Borel lifts in both directions by
Subsection 2.5 of {cite}`LupiniDerivationLength2026`.
:::

:::{prf:corollary}
:label: cor-pis-two-quotients

Let $E$ and $F$ be closed subspaces of a separable Banach space $W$,
with $E+F$ dense. Give $L=E+F$ its intrinsic quotient Banach topology
from $E\oplus_1F$. Then

$$
 \frac{W/F}{L/F}\cong\frac{W}{L}\cong\frac{W/E}{L/E}
$$

as Banach spaces with Polish covers, with all the preservation
properties of {prf:ref}`lem-pis-closed-normal`. The intrinsic denominators
on the left and right are respectively $E/(E\cap F)$ and
$F/(E\cap F)$.
:::

:::{prf:proof}

The sum map has closed kernel
$\{(c,-c):c\in E\cap F\}$, so it gives the stated Banach topology on
$L$. Apply {prf:ref}`lem-pis-closed-normal` to the abelian Polish group
$W$, first with $K=F$ and then with $K=E$. Linearity of the induced
bijections is automatic.
:::

(sec-pis-automorphisms)=
## Automorphisms: the residual comparison and its endpoint

Put

$$
 N_D^{\mathbb T}=\operatorname{Inn}(D),\qquad
 P_D^{\mathbb T}=\overline{\operatorname{Inn}(D)}^{\,\|\cdot\|},
 \qquad
 \mathcal R_{\mathbb T}(D)=P_D^{\mathbb T}/N_D^{\mathbb T}.
$$

The denominator has the intrinsic Polish topology from
$U(D)/U(Z(D))$. The numerator has the uniform norm topology.
For separable unital $D$, this is the first phantom quotient
$\mathrm{Ph}^1\mathrm{Out}(D)$, including its intrinsic numerator
topology, by Lemma 7.2(1)–(2) of {cite}`LupiniDerivationLength2026`.

:::{prf:theorem}
:label: thm-pis-automorphism-residual

For separable unital $C^*$-algebras $A$ and $B$ with homeomorphic
primitive ideal spaces,

$$
 \mathcal R_{\mathbb T}(A)\cong\mathcal R_{\mathbb T}(B)
$$

as groups with Polish covers. The comparison preserves every ordinal
phantom stage, the half-stage, and both fractional values.
:::

(sec-pis-circle-valued-oscillation)=
### Circle-valued oscillation

Write $\mathbb T^X$ for all circle-valued functions on $X$ with the
uniform metric, without any measurability assumption. Put

$$
 \Omega_X(f)=\sup_{x\in X}\inf_{U\ni x}
             \operatorname{diam}_{\mathbb C}f(U).
$$

This is a translation-invariant group seminorm: it is subadditive
under multiplication and invariant under inversion. Its kernel is
$C(X,\mathbb T)$. Multiplication by a continuous circle-valued
function leaves each local oscillation unchanged.

:::{prf:lemma}
:label: lem-pis-circle-distance

For a unital $C^*$-algebra $D$ with primitive ideal space $X$, and
$f\in\mathbb T^X$ viewed as a scalar unitary in $\mathcal M_D$,

$$
 \frac{\Omega_X(f)}{2\sqrt2}
 \leq\operatorname{dist}(f1,U(D))\leq2\Omega_X(f).
$$

:::

:::{prf:proof}

We give the estimate of Lemma 9.18 of {cite}`LupiniDerivationLength2026` explicitly.
If $v\in U(D)$ and $\|v-f1\|\leq r$, then
{prf:ref}`thm-pis-distance` gives
$o_X(\operatorname{Re}f),o_X(\operatorname{Im}f)\leq r$.
At each point, intersect neighbourhoods on which both real coordinate
diameters are at most $2r+\eta$. The complex diameter there is at
most $\sqrt2(2r+\eta)$. Letting $\eta$ tend to zero gives
$\Omega_X(f)\leq2\sqrt2r$, proving the lower bound.

For the upper bound, if $\Omega_X(f)\geq1$, the diameter bound
$\operatorname{dist}(f1,U(D))\leq2$ suffices. Otherwise choose
$\Omega_X(f)<r<1$. Quasi-compactness gives a finite open cover
$U_1,\ldots,U_m$ with $\operatorname{diam}f(U_i)<r$.
Choose $x_i\in U_i$ and an ideal-subordinate positive partition
$(e_i)$ from {prf:ref}`lem-pis-partition`, and put
$a=\sum_i f(x_i)e_i$. At each quotient $y$, the map
$(z_i)\mapsto\sum_i z_i\pi_y(e_i)$ is positive and unital, hence
contractive, from $\mathbb C^m$ into $D/y$. Discarding its zero
terms gives $\|a-f1\|\leq r$. Thus $a$ is invertible in
$\mathcal M_D$, hence in $D$ by spectral permanence. Its polar
unitary $v=a|a|^{-1}$ satisfies $\|v-a\|\leq r$, since
$(1-r)1\leq|a|\leq(1+r)1$. Consequently
$\|v-f1\|\leq2r$; let $r$ decrease to $\Omega_X(f)$.
:::

Together with {prf:ref}`thm-pis-distance`, this is the two-part scalar
distance statement of Lemma 9.18 of {cite}`LupiniDerivationLength2026`.

(sec-pis-base-models)=
## Topological scalar models and residual invariance

We now construct the scalar presentations from $X$ alone. This is the
construction used in Lemma 9.19 and Proposition 9.20 of {cite}`LupiniDerivationLength2026`;
here its functorial dependence on the primitive ideal space gives the
residual invariance theorems. Throughout this section,
$X$ is the primitive ideal space of a separable unital $C^*$-algebra. Choose
a countable base $\mathcal B$ and let $\mathcal E$ be the Boolean
algebra of subsets of $X$ generated by $\mathcal B$. Set

$$
 F_X=\overline{\operatorname{span}_{\mathbb R}
              \{1_E:E\in\mathcal E\}}^{\,\|\cdot\|_\infty},
 \qquad C_X=C_b(X,\mathbb R).
$$

The real space $F_X$ is separable and Banach. Moreover, $C_X\subseteq
F_X$: given $c\in C_X$ and a positive error, cover $X$ by open sets
on which $c$ has sufficiently small oscillation, pass to a finite
refinement $B_1,\ldots,B_m$ by members of $\mathcal B$, and use the
first-member Boolean partition
$P_i=B_i\setminus\bigcup_{j<i}B_j$. Quasi-compactness of $X$ is used here.
Define the separable Banach space

$$
 N_X=F_X/C_X,\qquad
 \|[f]\|_{N_X}=\inf_{c\in C_X}\|f-c\|_\infty.
$$

The oscillation norm $o_X$ from {eq}`eq-pis-oscillation` satisfies
$o_X([f])\leq\|[f]\|_{N_X}$. Denote the completion of $N_X$ for
$o_X$ by $H_0(X)$.

The Dauns–Hofmann multiplier action gives $C_X1\subseteq A_\mathrm{sa}$.
Conversely, a scalar field belonging to $A$ is central because it is
scalar in every primitive quotient, and its scalar coefficient is
continuous by the primitive-support test. Thus

$$
 A_\mathrm{sa}\cap F_X1=C_X1.
$$ (eq-pis-scalar-intersection)

For the circle-valued model, let

$$
 F_{\mathbb T}(X)=\overline{
 \{f:X\to\mathbb T:f\text{ is a finite }\mathcal E\text{-step map}\}
 }^{\,\|\cdot\|_\infty},\qquad C_{\mathbb T}(X)=C(X,\mathbb T).
$$

Taking common Boolean refinements shows that $F_{\mathbb T}(X)$ is a
group. Restricting the finitely many values to a countable dense
subgroup of $\mathbb T$ proves separability. It is complete in the
uniform metric, and the preceding finite-cover argument shows that
$C_{\mathbb T}(X)$ is a closed subgroup of it. By the same argument,

$$
 U(A)\cap F_{\mathbb T}(X)1=C_{\mathbb T}(X)1,
$$

and we put

$$
 M_X=F_{\mathbb T}(X)/C_{\mathbb T}(X),\qquad
 d_\infty([f],[g])=
 \inf_{c\in C_{\mathbb T}(X)}\|f-gc\|_\infty.
$$

This quotient metric is complete and defines the intrinsic Polish
topology of $M_X$. Let $G_0(X)$ be the completion of $M_X$ for the
invariant metric $\rho_X([f],[g])=\Omega_X(fg^{-1})$. This metric is
indeed weaker: if $\|f-gc\|_\infty\leq\eta$ for some
$c\in C_{\mathbb T}(X)$, then $f(gc)^{-1}$ takes values in the
$\eta$-ball around $1$, so
$\Omega_X(fg^{-1})=\Omega_X(f(gc)^{-1})\leq2\eta$; hence
$\rho_X\leq2d_\infty$.

:::{prf:lemma} Boolean scalar approximation
:label: lem-pis-boolean-approximation

Let $A$ be separable and unital with primitive ideal space $X$. For $a=a^*\in A$
and $u\in U(A)$, put $\kappa(a)=\|\operatorname{ad}(ia)\|$ and
$\kappa(u)=\|\operatorname{Ad}(u)-\mathrm{id}\|$. Then

$$
\begin{aligned}
\tfrac12\kappa(a)&\leq\operatorname{dist}(a,F_X1)\leq \kappa(a),
\end{aligned}
$$ (eq-pis-boolean-real)

$$
\begin{aligned}
\tfrac12\kappa(u)&\leq\operatorname{dist}(u,F_{\mathbb T}(X)1)\leq4\kappa(u).
\end{aligned}
$$ (eq-pis-boolean-circle)

:::

:::{prf:proof}

These are the estimates of Lemma 9.19 of {cite}`LupiniDerivationLength2026`.
The lower bounds follow from the commutator estimate, since scalar
fields commute with $A$; for the unitary case use
$\|\operatorname{ad}(u)\|=\|\operatorname{Ad}(u)-\mathrm{id}\|$.
For the real upper bound put $\kappa=\kappa(a)$ and use the
spectral endpoints $m_a,M_a$ from {prf:ref}`thm-pis-distance`.
Somerset's formula (Corollary 4.3 of {cite}`Somerset1993`) gives
$M_a(y)-m_a(y)\leq\kappa$ for every $y$.
Fix $\eta>0$ and choose $c_x\in[m_a(x),M_a(x)]$. Semicontinuity
makes

$$
 U_x=\{y:m_a(y)<c_x+\eta\}\cap\{y:M_a(y)>c_x-\eta\}
$$

an open neighbourhood of $x$. On $U_x$ the spectral diameter bound
gives $\|a_y-c_x1\|\leq\kappa+\eta$. Choose a finite base
refinement of this cover and its first-member Boolean partition.
Assigning the corresponding $c_x$ to each part gives a step
function $f\in F_X$ with $\|a-f1\|\leq\kappa+\eta$.
Let $\eta$ decrease to zero.

For a unitary $u$, the commutator norms of its real and imaginary
parts are at most $\kappa(u)$, since
$\|\operatorname{ad}(u^*)\|=\|\operatorname{ad}(u)\|=\kappa(u)$.
The preceding construction on a common Boolean partition gives a
complex step function $h$ with
$\|u-h1\|\leq2\kappa(u)+2\eta$. Replace each nonzero value of $h$
by its phase and each zero value by an arbitrary phase, obtaining
$z\in F_{\mathbb T}(X)$. For nonzero $h(x)$, the inequality
$|1-|h(x)||\leq\|u_x-h(x)1\|$ implies
$\|u_x-z(x)1\|\leq2\|u_x-h(x)1\|$; at zero use the diameter
bound. Letting $\eta$ decrease gives the constant $4$.
:::

:::{prf:theorem} Topological scalar models
:label: thm-pis-base-models

For every separable unital $C^*$-algebra $A$ with primitive ideal space $X$,

$$
 \mathcal R(A)\cong H_0(X)/N_X,\qquad
 \mathcal R_{\mathbb T}(A)\cong G_0(X)/M_X.
$$

The isomorphisms preserve all canonical phantom stages, the Borel
classes of the denominators at every stage, the half-stage, and both
fractional values. In particular,

$$
\begin{aligned}
\max\{1,\ell_{\operatorname{aut}}(A)\}
   &=1+\ell_{\operatorname{Ph}}(H_0(X)/N_X),
\end{aligned}
$$ (eq-pis-base-real-shift)

$$
\begin{aligned}
\max\{1,\ell_{\operatorname{Aut}}(A)\}
   &=1+\ell_{\operatorname{Ph}}(G_0(X)/M_X).
\end{aligned}
$$ (eq-pis-base-circle-shift)

The resulting length criteria are independent of the chosen base.
:::

:::{prf:proof}

For the real comparison use
$W=\overline{A_\mathrm{sa}+F_X1}$ and $L=A_\mathrm{sa}+F_X1$.
Inequality {eq}`eq-pis-boolean-real` identifies $W/F_X1$ with $P_A$,
up to an equivalent Banach norm, while {prf:ref}`thm-pis-distance`
identifies $W/A_\mathrm{sa}$ with $H_0(X)$. The intrinsic denominators are
$\operatorname{inn}(A)$ and $N_X$, respectively. {prf:ref}`cor-pis-two-quotients`
identifies the residuals, including their filtrations.

For the circle comparison use
$V=\overline{U(A)F_{\mathbb T}(X)1}$ and
$L^{\mathbb T}=U(A)F_{\mathbb T}(X)1$.
The two factors are closed normal subgroups of $V$ with intersection
$U(Z(A))=C_{\mathbb T}(X)1$ by the scalar-intersection argument above.
Here $F_{\mathbb T}(X)1$ is closed because $F_{\mathbb T}(X)$ is
complete in the uniform metric, and it is central in the ambient product
$\mathcal M_A$. The unitary group $U(A)$ is norm closed and normal in $V$:
normality holds on the dense product and passes to its closure.
Give $L^{\mathbb T}$ the quotient Polish topology from
$U(A)\times F_{\mathbb T}(X)$ by the closed diagonal subgroup
$\{(c1,c^{-1}):c\in C_{\mathbb T}(X)\}$.
Thus its two quotient presentations carry respectively the intrinsic
topologies of $\operatorname{Inn}(A)$ and $M_X$.
Inequality {eq}`eq-pis-boolean-circle` identifies the quotient by the
scalar factor with $P_A^{\mathbb T}$, up to equivalent invariant
metrics. {prf:ref}`lem-pis-circle-distance` identifies the quotient by
$U(A)$ with $G_0(X)$. Apply {prf:ref}`lem-pis-closed-normal` to both
factors. The shift formulas are {eq}`eq-pis-length` and
Lemma 9.6 of {cite}`LupiniDerivationLength2026`, including its change-of-topology assertion
for the lower fractional value. Every choice of base gives these same
residuals, proving the last assertion. This is the same scalar-presentation
argument as Proposition 9.20 of {cite}`LupiniDerivationLength2026`, now used as a model
depending only on $X$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-pis-residual` and
{prf:ref}`thm-pis-automorphism-residual`.* Let $h:\operatorname{Prim}(A)\to\operatorname{Prim}(B)$ be a homeomorphism. Choose a countable base
on $\operatorname{Prim}(A)$ and transport it by $h$ to one on $\operatorname{Prim}(B)$. Pullback by
$h$ is an isometry of the corresponding real and circle-valued step
spaces; it identifies $C_X$, $C_{\mathbb T}(X)$, the oscillation
seminorms, and hence the completed pairs

$$
 N_X\subseteq H_0(X),\qquad M_X\subseteq G_0(X).
$$

{prf:ref}`thm-pis-base-models` now identifies both residuals for $A$ and
$B$ with these same topological models. In the real case the ambient
identification is topological and linear; in the circle-valued case it
is a topological group isomorphism. {prf:ref}`lem-pis-closed-normal`
supplies all the asserted stage and pointclass preservation.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-pis-automorphism-residual`.* (Added for the encyclopaedia; compare the joint proof of
{prf:ref}`thm-pis-residual` and {prf:ref}`thm-pis-automorphism-residual`, whose
circle-valued half this sets out.) Let $h:\operatorname{Prim}(A)\to\operatorname{Prim}(B)$ be a
homeomorphism. Choose a countable base on $\operatorname{Prim}(A)$ and transport it
by $h$ to one on $\operatorname{Prim}(B)$. Pullback by $h$ is an isometry of the
corresponding circle-valued step spaces; it identifies $C_{\mathbb T}(X)$, the
oscillation seminorms, and hence the completed pairs $M_X\subseteq G_0(X)$.
{prf:ref}`thm-pis-base-models` identifies the circle-valued residuals of $A$ and $B$ with this same
topological model, by a topological group isomorphism, and {prf:ref}`lem-pis-closed-normal` supplies all
the asserted stage and pointclass preservation.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-la-prim-derivation-length`.* {prf:ref}`thm-pis-residual` gives a common residual phantom length $\xi$.
For $D=A,B$, if the derivation length of $D$ is positive,
{eq}`eq-pis-length` gives
$\ell_{\operatorname{aut}}(D)=1+\xi$. If it is zero, then $P_D=N_D$ and
$\xi=0$, so $\max\{1,\ell_{\operatorname{aut}}(D)\}=1=1+\xi$ in this case also.
Consequently the two maxima in the theorem are both $1+\xi$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-la-prim-automorphism-length`.* Let $\eta$ be the common phantom length of the residuals in
{prf:ref}`thm-pis-automorphism-residual`. For $D=A,B$, if
$\ell_{\operatorname{Aut}}(D)\geq1$,
the shift identity (Lemma 9.6 of {cite}`LupiniDerivationLength2026`) gives

$$
 \ell_{\operatorname{Aut}}(D)=1+\ell_{\operatorname{Ph}}(\mathrm{Ph}^1\mathrm{Out}(D))=1+\eta.
$$

If $\ell_{\operatorname{Aut}}(D)<1$, then $\operatorname{Inn}(D)$ is closed in the
uniform norm by Theorem 8.4 of {cite}`LupiniDerivationLength2026`. Its uniform closure is
$P_D^{\mathbb T}$ by definition, so
$\mathcal R_{\mathbb T}(D)=0$, $\eta=0$, and again
$\max\{1,\ell_{\operatorname{Aut}}(D)\}=1=1+\eta$.


:::

(sec-pis-filtrations)=
## Canonical filtrations and endpoint lemmas

We give explicit constructions for the scalar models. At every stage,
the denominator retains its original intrinsic topology. The canonical
numerator carries its own Polish topology, and the inclusions into
earlier stages are continuous. This topology can be strictly finer
than the topology inherited from an earlier stage. Closures at a
later stage always use its intrinsic topology.

(sec-pis-the-real-filtration)=
### The real filtration

Starting with $H_0(X)$, define, for $r>0$,

$$
 \begin{gathered}
 \mathcal D_\beta(r)=\overline{\{n\in N_X:\|n\|_{N_X}\leq r\}}^{\,H_\beta(X)},
 \\
 V_\beta=\bigcup_{m\geq1}\mathcal D_\beta(m),
 \qquad \mathfrak p_\beta(v)=\inf\{r>0:v\in \mathcal D_\beta(r)\}.
 \end{gathered}
$$ (eq-pis-real-balls)

Set

$$
 H_{\beta+1}(X)=\overline{N_X}^{\,\mathfrak p_\beta}\subseteq V_\beta.
$$ (eq-pis-real-successor)

At a nonzero countable limit $\lambda$ set

$$
 H_\lambda(X)=\bigcap_{\beta<\lambda}H_\beta(X)
$$

with the projective-limit topology, equivalently using any increasing
cofinal sequence of stages.

:::{prf:proposition}
:label: prop-pis-real-filtration

These spaces are the canonical phantom numerators of $H_0(X)/N_X$.
Every $H_\beta(X)$ is a separable Fréchet space, and every successor
stage is Banach. The inclusion $N_X\to H_\beta(X)$ is continuous with
dense image. As sets,

$$
 H_{\beta+1}(X)=\bigcap_{k\geq1}
                  \bigl(N_X+\mathcal D_\beta(2^{-k})\bigr).
$$ (eq-pis-real-successor-set)

:::

:::{prf:proof}

Suppose $H_\beta$ is Fréchet and $N_X\to H_\beta$ is continuous.
The set $\mathcal D_\beta(1)$ is a bounded closed absolutely convex disk in
$H_\beta$. Completeness of $H_\beta$ shows that its gauge makes
$V_\beta$ a Banach space: a gauge-Cauchy sequence converges in
$H_\beta$, and closedness of the disks gives convergence in the gauge.
The inclusion $V_\beta\to H_\beta$ is continuous, and
$\mathfrak p_\beta(n)\leq\|n\|_{N_X}$ on $N_X$. Thus the gauge closure of
$N_X$ is separable and Banach. The auxiliary space $V_\beta$ need
not be separable.

Gauge approximation gives {eq}`eq-pis-real-successor-set`, with identity
neighbourhoods $\mathcal D_\beta(r)\cap H_{\beta+1}$. This is the additive
Solecki successor construction (Theorem 2.1 and
Lemma 2.3 of {cite}`Solecki1999`); the gauge calculation is also
Lemma 31 of {cite}`LupiniCorrigendum2026`.
At a limit, the projective limit of the preceding spaces is a closed
subspace of their countable product and hence is separable and
Fréchet. The denominator remains dense: a basic neighbourhood imposes
only finitely many conditions, which can all be approximated at one
sufficiently late stage. This also identifies the canonical limit
topology and completes the induction.
:::

(sec-pis-the-circle-valued-filtration)=
### The circle-valued filtration

Choose the intrinsic identity neighbourhoods
$U_k=\{m\in M_X:d_\infty(m,1)<2^{-k}\}$, for $k\geq1$. Given
$G_\beta(X)$, put

$$
 K_{\beta,k}=\overline{U_k}^{\,G_\beta(X)},\qquad
 G_{\beta+1}(X)=\bigcap_{k\geq1}M_XK_{\beta,k}.
$$ (eq-pis-circle-stages)

Give the successor the group topology with identity-neighbourhood
basis $K_{\beta,k}\cap G_{\beta+1}(X)$. At a countable limit take
the intersection with the projective-limit topology.

:::{prf:proposition}
:label: prop-pis-circle-filtration

The groups $G_\beta(X)$ are the canonical phantom numerators of
$G_0(X)/M_X$. Each is separable and completely metrizable, and
$M_X$ maps continuously and densely into each stage. In particular,
the topology used for the tests in [](#sec-pis-cutoffs) is the
intrinsic topology of the corresponding canonical stage.
:::

:::{prf:proof}

The metric $d_\infty$ is two-sided invariant and complete on $M_X$.
Its balls $U_k$ satisfy $U_{k+1}^2\subseteq U_k$ and
$U_{k+1}^{-1}=U_{k+1}$ (with a harmless reindexing for the strict
inequalities). The two-sided invariant metric construction of
Section 4, Lemma 4.2 of {cite}`LupiniDerivationLength2026`, equivalently the abelian
Solecki successor construction (Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`),
identifies its successor set with
$\bigcap_kM_X\overline{U_k}^{\,G_\beta(X)}$ and gives precisely the
displayed neighbourhood topology. It also proves completeness and
density of $M_X$ at the successor. Separability follows from that
density and the separability of $M_X$. At a countable limit, the
compatible intersection is a closed subgroup of a countable product
of the preceding Polish groups; its projective-limit topology is
Polish. A basic neighbourhood refers to finitely many stages, so
density of $M_X$ at the latest of those stages proves density at the
limit. This completes the transfinite induction.

Finally, the scalar comparison of {prf:ref}`thm-pis-base-models`
identifies $G_0(X)/M_X$ with the automorphism residual as a
quotient with Polish cover. {prf:ref}`lem-pis-closed-normal`, using
Corollary 9 of {cite}`LupiniCorrigendum2026`, transports every canonical stage and
its intrinsic topology. Thus the stages above are the ones used
by the automorphism-length tests.
:::

(sec-pis-bounded-balls-and-small-neighbourhoods)=
### Bounded balls and small neighbourhoods

We write $D(\boldsymbol\Pi^0_2)$ for differences of two $G_\delta$
sets. Equivalently, these are intersections of an $F_\sigma$ set and
a $G_\delta$ set. All relative topologies in the following lemmas are
inherited from the indicated ambient space.

:::{prf:lemma} Banach endpoint tests
:label: lem-pis-banach-endpoints

Let $N\to H$ be a continuous injective linear map from a separable
Banach space to a separable Fréchet space. Identify $N$ with its
image and put
$\mathcal D=\overline{\{n:\|n\|_N\leq1\}}^{\,H}$ and
$V=\bigcup_{m\geq1}m\mathcal D$. Then

$$
\begin{aligned}
N\in\boldsymbol\Sigma^0_2(H)
 &\iff \mathcal D\subseteq N\iff V=N,
\end{aligned}
$$ (eq-pis-banach-half)

$$
\begin{aligned}
N\in D(\boldsymbol\Pi^0_2)(H)
 &\iff N\cap\mathcal D\text{ is }G_\delta\text{ in }\mathcal D
 \iff N\text{ is }G_\delta\text{ in }V.
\end{aligned}
$$ (eq-pis-banach-epsilon)

The middle condition in {eq}`eq-pis-banach-epsilon` also says that
$N\cap\mathcal D$ is completely metrizable in its inherited topology.
:::

:::{prf:proof}

The first equivalence is also Lemma 32 of {cite}`LupiniCorrigendum2026`; we include the
short argument together with the difference-class refinement.
If $N=\bigcup_jF_j$ with $F_j$ closed in $H$, Baire's theorem in
the intrinsic Banach topology of $N$ gives
$n_0+r\{n:\|n\|_N\leq1\}\subseteq F_j$ for some $r>0$.
Taking $H$-closures gives $n_0+r\mathcal D\subseteq F_j\subseteq N$.
Translation and scaling give $\mathcal D\subseteq N$. Conversely this inclusion
implies $N=V$, a countable union of closed sets.

For the forward implication in {eq}`eq-pis-banach-epsilon`, write
$N=(\bigcup_jF_j)\cap P$, with $F_j$ closed and $P$ a $G_\delta$.
Apply Baire's theorem to the closed cover $(F_j\cap N)_j$ of the
intrinsic Banach space. Again $n_0+r\mathcal D\subseteq F_j$ for some $j$,
and consequently

$$
 N\cap r\mathcal D=(P-n_0)\cap r\mathcal D.
$$

Scaling gives the asserted $G_\delta$ condition on $\mathcal D$.
Conversely, if $N\cap\mathcal D$ is relatively $G_\delta$, then each
$m\mathcal D\setminus N$ is $F_\sigma$ in $H$. Hence $V\setminus N$ is
$F_\sigma$ in $H$, and $N=V\setminus(V\setminus N)$ is in
$D(\boldsymbol\Pi^0_2)(H)$. The same formula shows that $N$ is
relatively $G_\delta$ in $V$; that condition in turn immediately
implies the relative condition on $\mathcal D$. Finally, $\mathcal D$ is closed in a
Polish space, so its $G_\delta$ subspaces are exactly its completely
metrizable subspaces.
:::

:::{prf:lemma} Group endpoint tests
:label: lem-pis-group-endpoints

Let $M\to G$ be a continuous injective homomorphism of Polish groups,
identify $M$ with its image, and fix an intrinsic identity-neighbourhood
base $(U_k)$ in $M$, with $U_{k+1}\subseteq U_k$. Put
$K_k=\overline{U_k}^{\,G}$. Then

$$
\begin{aligned}
M\in\boldsymbol\Sigma^0_2(G)
 &\iff (\exists k)\ K_k\subseteq M,
\end{aligned}
$$ (eq-pis-group-half)

$$
\begin{aligned}
M\in D(\boldsymbol\Pi^0_2)(G)
 &\iff (\exists k)\ M\cap K_k\text{ is }G_\delta\text{ in }K_k \\
&\iff (\forall^\infty k)\ M\cap K_k\text{ is }G_\delta\text{ in }K_k.
\end{aligned}
$$ (eq-pis-group-epsilon)

:::

:::{prf:proof}

The equivalence through the existential condition is
Proposition 11 of {cite}`LupiniCorrigendum2026`. We recall its Baire-category argument.
Write $M=(\bigcup_jF_j)\cap P$, with $F_j$ closed and $P$ a
$G_\delta$; take $P=G$ for the first assertion. Baire's theorem in
the intrinsic topology of $M$ gives $mU_k\subseteq F_j$ for some
$m\in M$, $k$, and $j$. Thus $mK_k\subseteq F_j$, and

$$
 M\cap K_k=(m^{-1}P)\cap K_k.
$$

This gives both necessary conditions. For sufficiency choose
countably many $m_i\in M$ such that $M=\bigcup_i m_iU_k$ and set
$V=\bigcup_i m_iK_k$. If $K_k\subseteq M$, then $M=V$ is
$F_\sigma$. If $M\cap K_k$ is relatively $G_\delta$, then both $V$
and $V\setminus M=\bigcup_i m_i(K_k\setminus M)$ are $F_\sigma$
in $G$. Their difference is $M$, proving the second assertion.
If the relative $G_\delta$ condition holds at $k$, then it holds at every
$\ell\geq k$, because $K_\ell\subseteq K_k$ is closed. This proves the
final equivalence.
:::

:::{prf:remark}
:label: rem-pis-topology-caution

In {prf:ref}`lem-pis-banach-endpoints`, the topology on $V$ is inherited
from $H$, not its stronger Banach gauge topology. In
{prf:ref}`lem-pis-group-endpoints`, the quantifier is “some intrinsic
neighbourhood.” Banach scaling justifies testing the original unit
ball in the real case; it does not justify fixing an arbitrary radius
in the group case. Also, $F_\sigma$ means a countable union of closed
sets and does not mean $\sigma$-compact.
:::

(sec-pis-cutoffs)=
## Length characterizations at and above one

Write $d(A)=\ell_{\operatorname{aut}}(A)$ and $q(A)=\ell_{\operatorname{Aut}}(A)$.
We use the scale $\omega_1^{\mathrm{Ph}}$ of
Section 2 of {cite}`LupiniDerivationLength2026`. For a zero or countable limit ordinal
$\lambda$ and a countable successor ordinal $\sigma$, its order is

$$
\begin{aligned}
 \lambda&<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,\\
 \sigma&<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12
          <\sigma+\tfrac12+\varepsilon<\sigma+1.
\end{aligned}
$$

Here $\varepsilon$ is a formal symbol, not a positive real parameter.
The lower fractional value is defined only at successors. Left addition is
extended by
$\gamma+(\alpha+1/2\pm\varepsilon)=(\gamma+\alpha)+1/2\pm\varepsilon$
whenever the symbols are defined.

For a countable ordinal $\alpha\geq1$ define

$$
 b(\alpha)=
 \begin{cases}
 \alpha-1,&1\leq\alpha<\omega,\\
 \alpha,&\alpha\geq\omega.
 \end{cases}
 \qquad 1+b(\alpha)=\alpha.
$$ (eq-pis-index-shift)

:::{prf:lemma} Phantom-presentation cutoff tests
:label: lem-pis-phantom-cutoffs

For a phantom presentation $E_0/N$, that is, one with $N$ dense in
$E_0$, and its canonical numerators
$E_\beta$, the ordinal, half-stage, and upper fractional bounds are

$$
\begin{aligned}
 \ell_{\operatorname{Ph}}(E_0/N)\leq\beta
   &\iff E_\beta=N,\\
 \ell_{\operatorname{Ph}}(E_0/N)\leq\beta+\tfrac12
   &\iff N\in\boldsymbol\Sigma^0_2(E_\beta),\\
 \ell_{\operatorname{Ph}}(E_0/N)\leq\beta+\tfrac12+\varepsilon
   &\iff N\in D(\boldsymbol\Pi^0_2)(E_\beta).
\end{aligned}
$$

For a successor residual index $\beta$ put $\rho_\beta=1+\beta+1$.
The additional bound is

$$
 \ell_{\operatorname{Ph}}(E_0/N)\leq\beta+\tfrac12-\varepsilon
 \iff
 N\in\boldsymbol\Pi^0_{\rho_\beta}(E_0)
       \cup\boldsymbol\Sigma^0_{\rho_\beta}(E_0).
$$ (eq-pis-phantom-lower)

This is a union of pointclasses: membership in either class suffices.
The multiplicative alternative already covers the ordinal bound at
$\beta$, so the family of tests is increasing along the scale; the new
exact lower value is the case in which the union holds and the ordinal
test fails.
Unlike the half-stage and upper fractional tests, this is a test in the
original
ambient presentation, rather than only at the terminal stage.
:::

:::{prf:proof}

The first three equivalences are the definition of phantom length in
Definition 2.2 of {cite}`LupiniDerivationLength2026`. The lower fractional equivalence is
also definitional: combine that definition with the pointclass
assignment in Subsection 2.2 of {cite}`LupiniDerivationLength2026`. The classification
of the possible exact classes is Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`.
:::

These conventions are Definition 2.2 of {cite}`LupiniDerivationLength2026`, based on
Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`. Borel classes at a canonical
stage are always computed in its intrinsic Polish topology. The
amended theorem assumes a nonopen denominator; in our phantom
presentations the open case is exactly $N=E_\beta$, when the three
stage tests hold directly. A terminal
$\boldsymbol\Sigma^0_2$ test alone does not distinguish the new
ambient case from the ordinary half-stage.

:::{prf:theorem} Derivation-length cutoffs
:label: thm-pis-derivation-cutoffs

Let $A$ be a separable unital $C^*$-algebra, $X=\operatorname{Prim}(A)$, and
$1\leq\alpha<\omega_1$. Put $\beta=b(\alpha)$. In the real
filtration of [](#sec-pis-filtrations),

$$
\begin{aligned}
d(A)\leq\alpha
 &\iff H_\beta(X)=N_X,
\end{aligned}
$$ (eq-pis-derivation-ordinal)

$$
\begin{aligned}
d(A)\leq\alpha+\tfrac12
 &\iff \mathcal D_\beta(1)\subseteq N_X
 \iff V_\beta=N_X,
\end{aligned}
$$ (eq-pis-derivation-half)

$$
\begin{aligned}
d(A)\leq\alpha+\tfrac12+\varepsilon
 &\iff N_X\cap \mathcal D_\beta(1)\text{ is }G_\delta\text{ in }\mathcal D_\beta(1).
\end{aligned}
$$ (eq-pis-derivation-epsilon)

The last condition is equivalent to $N_X$ being relatively $G_\delta$
in $V_\beta$ with the topology inherited from $H_\beta(X)$ (rather
than its gauge Banach topology), and to complete metrizability of $N_X\cap \mathcal D_\beta(1)$
in the topology inherited from $H_\beta(X)$.
:::

:::{prf:proof}

Equation {eq}`eq-pis-base-real-shift` and the left shift
{eq}`eq-pis-index-shift` translate the three bounds into termination,
$\boldsymbol\Sigma^0_2$, and $D(\boldsymbol\Pi^0_2)$ at $H_\beta$.
Apply {prf:ref}`lem-pis-banach-endpoints`. Since every bound in the
statement is at least one, replacing $d(A)$ by $\max\{1,d(A)\}$
does not change it, including when $d(A)=0$.
:::

:::{prf:remark} Bounded approximation
:label: rem-pis-bounded-approximation

The half-stage condition says that every sequence in $N_X$ that is
bounded in its original quotient norm and converges in $H_\beta(X)$
has its limit in $N_X$. Indeed, each $\mathcal D_\beta(r)$ consists exactly
of the $H_\beta$-limits of sequences from the source ball of radius
$r$. The upper fractional condition permits additional such limits, but
requires the part of the closed unit ball lying in $N_X$ to be
relatively $G_\delta$. The lower fractional test of
{prf:ref}`lem-pis-phantom-cutoffs` instead examines the ambient Borel
complexity; it is not another closed-ball condition at $H_\beta(X)$.
:::

:::{prf:corollary} Ordinal bounds and connecting order
:label: cor-pis-connecting-order

For every separable unital $C^*$-algebra $A$ with primitive ideal space $X$,

$$
\begin{aligned}
 d(A)\leq1
 &\iff q(A)\leq1\iff \operatorname{Orc}(X)<\infty\\
 &\iff (\exists C<\infty)(\forall n\in N_X)\quad
              \|n\|_{N_X}\leq C o_X(n).
\end{aligned}
$$

More generally, at a successor real stage,

$$
 H_{\gamma+1}(X)=N_X
 \iff (\exists C<\infty)(\forall n\in N_X)\quad
             \|n\|_{N_X}\leq C \mathfrak p_\gamma(n).
$$

If $H_\lambda(X)=N_X$ for a nonzero countable limit $\lambda$, then
$H_\gamma(X)=N_X$ for some $\gamma<\lambda$. Consequently neither
$d(A)$ nor $q(A)$ is a nonzero limit ordinal.
:::

:::{prf:proof}

Equality $H_0(X)=N_X$ is equivalent, by the Banach open mapping
theorem, to equivalence of the quotient norm and $o_X$. The same
argument with $\mathfrak p_\gamma$ proves the successor assertion.
Somerset's connecting order is the supremum of the diameters of
the components of the graph joining primitive ideals that cannot
be separated by disjoint open sets, with singleton diameter one.
His closedness theorem (Corollary 4.6 of {cite}`Somerset1993`) identifies
finiteness of this order with norm closedness of $\operatorname{inn}(A)$, hence
with $d(A)\leq1$. For separable $A$, equivalence with norm closedness
of $\operatorname{Inn}(A)$ is
Theorem 5.3, (i) and (iv) of {cite}`KadisonLanceRingrose1967`; in
the present normalisation this is also Theorem 8.4 of {cite}`LupiniDerivationLength2026`.

If $H_\lambda=N_X$, the Fréchet open mapping theorem applied to
$N_X\to H_\lambda$ shows that the source norm is controlled by
finitely many of the projective-limit seminorms. All these are
controlled by a continuous seminorm on one earlier stage
$H_\gamma$. Thus a sequence in $N_X$ that is Cauchy in $H_\gamma$
is Cauchy in the source norm. Completeness implies that $N_X$ is
closed in $H_\gamma$; density gives $H_\gamma=N_X$. If $d(A)$ were
a nonzero limit $\lambda$, {eq}`eq-pis-derivation-ordinal` would then
give $d(A)\leq1+\gamma<\lambda$, a contradiction. Finally,
Theorem 9.29 of {cite}`LupiniDerivationLength2026` shows that every automorphism
length at least one equals the derivation length. This proves the
automorphism assertion as well.
:::

:::{prf:theorem} Automorphism-length cutoffs
:label: thm-pis-automorphism-cutoffs

Let $A$ be a separable unital $C^*$-algebra, $X=\operatorname{Prim}(A)$, and
$1\leq\alpha<\omega_1$. Put $\beta=b(\alpha)$. In the circle-valued
filtration of [](#sec-pis-filtrations),

$$
\begin{aligned}
q(A)\leq\alpha
 &\iff G_\beta(X)=M_X,
\end{aligned}
$$ (eq-pis-automorphism-ordinal)

$$
\begin{aligned}
q(A)\leq\alpha+\tfrac12
 &\iff (\exists k)\ K_{\beta,k}\subseteq M_X,
\end{aligned}
$$ (eq-pis-automorphism-half)

$$
\begin{aligned}
q(A)\leq\alpha+\tfrac12+\varepsilon
 &\iff (\exists k)\ M_X\cap K_{\beta,k}
       \text{ is }G_\delta\text{ in }K_{\beta,k}.
\end{aligned}
$$ (eq-pis-automorphism-epsilon)

The relative topology in the last line is inherited from
$G_\beta(X)$. Its condition is equivalently complete metrizability
of $M_X\cap K_{\beta,k}$ in that topology for some, equivalently all
sufficiently large, $k$.
:::

:::{prf:proof}

Use {eq}`eq-pis-base-circle-shift` and {eq}`eq-pis-index-shift`, then
apply {prf:ref}`lem-pis-group-endpoints` at the intrinsic stage
$G_\beta(X)$. As in {prf:ref}`thm-pis-derivation-cutoffs`, the
normalised maximum also handles algebras whose length is below one.
:::

:::{prf:corollary} Lower fractional bounds
:label: cor-pis-lower-fractional

Let $L$ denote either $d$ or $q$. For every countable successor
$\alpha\geq1$,

$$
 L(A)\leq\alpha+\tfrac12-\varepsilon
 \quad\Longleftrightarrow\quad L(A)\leq\alpha.
$$

If $\alpha>1$, then $1+b(\alpha)+1=\alpha+1$, and the generic lower
test of {prf:ref}`lem-pis-phantom-cutoffs` specialises to

$$
\begin{aligned}
 N_X\in\boldsymbol\Pi^0_{\alpha+1}(H_0(X))
       \cup\boldsymbol\Sigma^0_{\alpha+1}(H_0(X))
 &\iff H_{b(\alpha)}(X)=N_X,\\
 M_X\in\boldsymbol\Pi^0_{\alpha+1}(G_0(X))
       \cup\boldsymbol\Sigma^0_{\alpha+1}(G_0(X))
 &\iff G_{b(\alpha)}(X)=M_X.
\end{aligned}
$$

At $\alpha=1$ the same bound is simply the ordinal bound at one.
:::

:::{prf:proof}

No separable unital $C^*$-algebra has derivation or automorphism length
$\alpha+1/2-\varepsilon$ at a successor $\alpha$, by
Theorem 5.1 of {cite}`LupiniCartanLength2026`. Hence the lower bound is equivalent to
the immediately preceding ordinal bound. The displayed pointclass
equivalences follow from {prf:ref}`lem-pis-phantom-cutoffs`, the left shift
{eq}`eq-pis-index-shift`, and {prf:ref}`thm-pis-derivation-cutoffs`
and {prf:ref}`thm-pis-automorphism-cutoffs`.
:::

:::{prf:corollary} Agreement of scalar cutoff tests
:label: cor-pis-shared-fractional

For every separable unital $A$, with $X=\operatorname{Prim}(A)$, and every
$\theta\in\omega_1^{\mathrm{Ph}}$ with $\theta\geq1$,

$$
 d(A)\leq\theta\quad\Longleftrightarrow\quad q(A)\leq\theta.
$$

Thus the real scalar model alone determines every automorphism-length
bound at least one, including ordinal termination and all fractional
values. More precisely, for every countable $\gamma$,

$$
 \ell_{\operatorname{Ph}}(H_\gamma(X)/N_X)
   =\ell_{\operatorname{Ph}}(G_\gamma(X)/M_X),
$$

and, for every $1\leq\eta<\omega_1$ and
$\Gamma\in\{\boldsymbol\Sigma^0_\eta,
\boldsymbol\Pi^0_\eta,
\boldsymbol\Pi^0_\eta\cup\boldsymbol\Sigma^0_\eta,
D(\boldsymbol\Pi^0_\eta)\}$,

$$
 N_X\in\Gamma(H_\gamma(X))
 \quad\Longleftrightarrow\quad M_X\in\Gamma(G_\gamma(X)).
$$

:::

:::{prf:proof}

If $d(A)>0$, the two absolute lengths agree by
Theorem 9.29 of {cite}`LupiniDerivationLength2026`. If $d(A)=0$, that theorem gives
$q(A)\in\{0,1/2\}$, so both satisfy every bound at least one.
The stagewise assertions follow from
Proposition 9.28 of {cite}`LupiniDerivationLength2026`, transported through the scalar
presentations of {prf:ref}`thm-pis-base-models`. Their quotient
comparisons preserve the denominator's Borel classes in each
intrinsic stage, as proved in {prf:ref}`cor-pis-two-quotients`
and {prf:ref}`lem-pis-closed-normal`.
:::

:::{prf:corollary} Exact values and the endpoint one
:label: cor-pis-exact-values

The tests above characterize every exact derivation or automorphism
length greater than one. More explicitly, let $L$ denote either $d$
or $q$, and let $1\leq\alpha<\omega_1$.

1. $L(A)=\alpha+1/2$ if and only if its half-stage test at
   $\alpha$ holds and its ordinal test at $\alpha$ fails; when
   $\alpha>1$ is a successor, its ambient lower-fractional test
   {eq}`eq-pis-phantom-lower` at $\beta=b(\alpha)$ must also fail.
2. $L(A)=\alpha+1/2+\varepsilon$ if and only if its upper fractional
   test at $\alpha$ holds and its half-stage test at $\alpha$ fails.
3. For $\alpha=\gamma+1>1$, $L(A)=\alpha$ if and only if its
   ordinal test at $\alpha$ holds and its upper fractional test at
   $\gamma$ fails.

Nonzero limit ordinals do not occur. At one,

$$
 d(A)=1\iff q(A)=1
 \iff \operatorname{Orc}(X)<\infty
       \text{ and }\operatorname{aut}(A)\ne\operatorname{inn}(A).
$$

In particular, all upper bounds at least one and all exact values
greater than one are determined by $X$. The exact value one needs
the additional endpoint condition unless the length is already known
to be at least one.
:::

:::{prf:proof}

The adjacent values in the scale are those displayed at the start of
this section. For successor $\alpha>1$, the extra ambient test in (i)
excludes the lower fractional value independently of the
successor-exclusion theorem. At $\alpha=1$, the value
$3/2-\varepsilon$ is excluded by {eq}`eq-pis-length` for derivation
length and by Corollary 8.5 of {cite}`LupiniDerivationLength2026` for automorphism length.
At limit $\alpha$ there is no lower fractional value.
Subtracting the
indicated cutoff conditions proves (i)–(iii).
Use {prf:ref}`cor-pis-connecting-order` for nonzero limits and the
bound at one. Formula {eq}`eq-pis-unital-comparison` gives
$d(A)=0\iff q(A)<1$ and equality of the positive lengths,
proving the assertion about one.
:::

:::{prf:remark} Ambient complexity and the intrinsic terminal topology
:label: rem-pis-ambient-complexity

The statements hold for all separable unital $C^*$-algebras, without
assuming they are preliminary or scattered. They characterize length
bounds and exact values; they do not assert that every formal value
is realised. For an arbitrary phantom presentation at a successor
residual index $\beta$, the ambient test
$\boldsymbol\Pi^0_{1+\beta+1}\cup\boldsymbol\Sigma^0_{1+\beta+1}$
distinguishes $\beta+1/2-\varepsilon$ from $\beta+1/2$. For absolute
$C^*$-algebra lengths this distinction collapses by
Theorem 5.1 of {cite}`LupiniCartanLength2026` and
{prf:ref}`cor-pis-lower-fractional`. The ambient difference class
$D(\boldsymbol\Pi^0_{1+\beta+1})$ corresponds to both
$\beta+1/2$ and $\beta+1/2+\varepsilon$ in the scale
(Amended Theorem 6.1 of {cite}`LupiniCorrigendum2026`). Distinguishing
these last two values requires their respective intrinsic-stage tests
$\boldsymbol\Sigma^0_2$ and
$D(\boldsymbol\Pi^0_2)\setminus\boldsymbol\Sigma^0_2$; see
Theorem 2.3 of {cite}`LupiniDerivationLength2026`.

At $\alpha=0$ the two available fractional derivation bounds mean
$d(A)=0$, and the corresponding automorphism bounds mean
$q(A)\leq1/2$. There is no lower fractional symbol at zero.
The values $1/2+\varepsilon$ and $3/2-\varepsilon$ are excluded
for both absolute lengths, by the derivation normalisation and
Corollary 8.5 of {cite}`LupiniDerivationLength2026`. These low endpoint conditions
cannot be read from the unweighted primitive ideal space alone; see
[](#sec-pis-endpoints).
:::

(sec-pis-weight)=
## The dimension weight and the zero endpoint

:::{prf:lemma} The dimension weight
:label: lem-pis-weight

Let $A$ be a preliminary $C^*$-algebra and let $x\in\operatorname{Prim}(A)$. Then
$A/x\cong M_n$ for a unique $n\in\mathbb N$, every irreducible
representation of $A$ with kernel $x$ has dimension $n$, and any two
such representations are unitarily equivalent. Consequently

$$
 w_A:\operatorname{Prim}(A)\to\mathbb N,\qquad
 w_A(x)=n\ \text{ where }\ A/x\cong M_n,
$$

is a well-defined finite weight, and every primitive ideal of $A$ is
maximal.
:::

:::{prf:proof}

Let $\pi$ be an irreducible representation of $A$ with kernel $x$,
acting on $H_\pi$ with $n=\dim H_\pi<\infty$. Then $\pi(A)$ is a
finite-dimensional $*$-subalgebra of $B(H_\pi)$, hence weakly closed,
and its commutant is $\mathbb C1$ by irreducibility. The double
commutant theorem gives $\pi(A)=B(H_\pi)\cong M_n$, so
$A/x\cong M_n$. In particular $x$ is a maximal ideal. Every
irreducible representation of $A$ with kernel $x$ factors through an
irreducible representation of $M_n$, and the latter is unique up to
unitary equivalence and has dimension $n$.
:::

:::{prf:proposition}
:label: prop-pis-zero

For a separable unital preliminary $C^*$-algebra $A$,

$$
 \ell_{\operatorname{aut}}(A)=0
 \quad\Longleftrightarrow\quad
 w_A:\operatorname{Prim}(A)\to\mathbb N\text{ is locally constant}.
$$

:::

:::{prf:proof}

For a separable unital algebra with only inner derivations,
Corollary 3.10 of {cite}`AkemannPedersen1979` gives a finite direct-sum
decomposition into homogeneous algebras of finite degree and simple
algebras. This refines Elliott's characterization
(Theorem in Section 3, p. 124 of {cite}`Elliott1977`). Conversely, each simple unital
summand has only inner derivations by Theorem, p. 205 of {cite}`Sakai1968`,
and each unital finite-degree homogeneous summand does by
Theorem 1 of {cite}`Sproston1976`. The resulting equivalence
is also explicitly recalled in p. 43 of {cite}`Sproston1981`.
A simple unital preliminary $C^*$-algebra is a full matrix
algebra, by {prf:ref}`lem-pis-weight` applied to its zero ideal.
Consequently, in the preliminary
case this classification reduces to finite direct sums of
finite-degree homogeneous algebras. Their dimension weight is
locally constant.

Conversely, suppose the weight is locally constant. Its fibres
$X_n=w_A^{-1}(n)$ are clopen and form an open cover of the
quasi-compact primitive ideal space, so only finitely many are nonempty.
By Dauns–Hofmann (Theorem 3 of {cite}`ElliottOlesen1974`), the clopen
decomposition gives central projections and hence a finite direct sum
of unital $n$-homogeneous ideals. Derivations annihilate central
projections (Theorem 2 of {cite}`Kadison1966`), so the summandwise inner
derivations combine to an inner derivation of $A$.
:::

:::{prf:corollary}
:label: cor-pis-weighted-derivation

Derivation length is an invariant of the weighted spectrum for
separable unital preliminary $C^*$-algebras, without a scatteredness
assumption. For arbitrary separable unital $C^*$-algebras with
homeomorphic unweighted primitive ideal spaces, the only possible
difference between their derivation lengths is $0$ versus $1$.
:::

:::{prf:proof}

{prf:ref}`thm-pis-residual` gives a common residual length $\xi$.
{prf:ref}`prop-pis-zero` and {eq}`eq-pis-length` give

$$
 \ell_{\operatorname{aut}}(D)=
 \begin{cases}
 0,&w_D\text{ is locally constant},\\
 1+\xi,&w_D\text{ is not locally constant},
 \end{cases}
 \qquad D=A,B.
$$

Equality of the weighted spectra preserves local constancy, so the
display gives the first assertion. The final assertion, without a preliminary
hypothesis, follows directly from {prf:ref}`thm-la-prim-derivation-length`: if one length
is zero, equality of the maxima forces the other to be zero or one.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-la-prim-dynamical-length`.* The low-length characterizations
(Theorem 8.4 and Corollary 8.5 of {cite}`LupiniDerivationLength2026`) give
$d(D)>0\Rightarrow q(D)\geq1$ for every separable unital $D$.
Thus, in {prf:ref}`cor-la-prim-dynamical-length`,
{prf:ref}`thm-la-prim-derivation-length` gives equality of the derivation lengths, and
{prf:ref}`thm-la-prim-automorphism-length` gives equality of the automorphism lengths.


:::

:::{prf:proof}

*Proof of {prf:ref}`thm-la-prim-fdi`.* The hypothesis and
{prf:ref}`prop-pis-zero` give $d(A)=0\iff d(B)=0$.
When both are positive, apply {prf:ref}`cor-la-prim-dynamical-length`.
When both vanish, the proof of
{prf:ref}`prop-pis-zero` shows that
each algebra is a finite direct sum of finite-degree homogeneous
algebras, hence has continuous trace. Its automorphism length is
therefore zero by Theorem 8.3 of {cite}`LupiniDerivationLength2026`. This also proves
that the automorphism length $1/2$ cannot occur for separable
unital preliminary $C^*$-algebras: Theorem 8.4 of {cite}`LupiniDerivationLength2026` would force
derivation length zero, and then automorphism length zero.
This preliminary exclusion is also recorded in
Remark 5.9 of {cite}`LupiniAFSpectra2026`.
:::

(sec-pis-endpoints)=
## Endpoint counterexamples

The dimension weight is needed to distinguish derivation lengths zero
and one. Even positivity of both automorphism lengths does not remove
the corresponding ambiguity for automorphisms.

(sec-pis-the-zero-endpoint-for-derivations)=
### The zero endpoint for derivations

:::{prf:example}
:label: ex-pis-weight

Let $X=\mathbb N\cup\{\infty\}$ be the convergent-sequence compactum,
and consider

$$
 A=C(X),\qquad B=\widetilde{c_0(\mathbb N,M_2)}.
$$

Both are separable unital scattered preliminary $C^*$-algebras, and their
primitive ideal spaces are homeomorphic to $X$. The weight of $A$ is
constantly one.
The weight of $B$ is two on $\mathbb N$ and one at $\infty$.
Thus {prf:ref}`prop-pis-zero` gives $\ell_{\operatorname{aut}}(A)=0$ and
$\ell_{\operatorname{aut}}(B)>0$. {prf:ref}`thm-pis-residual` gives
$\mathcal R(B)=0$, since $\mathcal R(A)=0$, so
$\ell_{\operatorname{aut}}(B)=1$. The low-length characterizations
(Theorem 8.4 and Corollary 8.5 of {cite}`LupiniDerivationLength2026`) then give
$\ell_{\operatorname{Aut}}(B)=1$ as well.
Consequently

$$
 \ell(A)=(0,0),\qquad
 \ell(B)=(1,1).
$$

Here $B$ consists of sequences $(b_n)$ converging in norm to a scalar
matrix; this is Sproston's example in Section 5, Example (1),
pp. 533–534 of {cite}`Sproston1976`; see also the sufficient condition
(Theorem 1, p. 49 of {cite}`Sproston1981`). Put
$h=\operatorname{diag}(1,-1)$. The coordinatewise formula
$\delta((b_n))=(i[h,b_n])$ defines a bounded $*$-derivation of $B$,
since $[h,b_n]\to0$. It is outer: any self-adjoint implementing
sequence would differ from $h$ by a scalar at every coordinate,
and hence could not converge to a scalar matrix.
This example explains exactly the endpoint information retained by
the dimension weight.

The same ambiguity occurs with no one-dimensional representations.
Indeed, put $A_2=C(X,M_2)$ and

$$
 B_2=\{(b_n)\in\ell^\infty(\mathbb N,M_4):
             b_n\longrightarrow c\oplus c\text{ for some }c\in M_2\}.
$$

Here $B_2\cong B\otimes M_2$. Evaluation at the finite coordinates
and at the limit gives both primitive ideal spaces homeomorphic to
$X$. Their weights are respectively constant $2$, and $4$ on
$\mathbb N$ with value $2$ at $\infty$.
{prf:ref}`thm-la-prim-fdi`, applied to $(A_2,A)$ and
$(B_2,B)$, therefore gives
$\ell(A_2)=(0,0)$ and $\ell(B_2)=(1,1)$, although both
one-dimensional loci are empty. Thus that locus alone does not
determine the zero endpoint for general preliminary algebras.
:::

(sec-pis-positive-automorphism-length-can-vary)=
### Positive automorphism length can vary

:::{prf:example}
:label: ex-pis-auto-counterexample

Let $S=M_{2^\infty}$ be the CAR algebra, let
$X=\mathbb N\cup\{\infty\}$ be the convergent-sequence compactum,
and put

$$
 A=S\oplus C(X),\qquad B=\widetilde{c_0(\mathbb N,M_2)}.
$$

These are separable unital $C^*$-algebras. Since $S$ is simple,

$$
 \operatorname{Prim}(A)\cong\{p\}\sqcup X\cong X\cong\operatorname{Prim}(B).
$$

The middle homeomorphism just absorbs one extra isolated point into
the countably infinite discrete part of a convergent sequence.
Nevertheless,

$$
 \ell_{\operatorname{Aut}}(A)=\tfrac12,\qquad \ell_{\operatorname{Aut}}(B)=1.
$$

Indeed, Sakai's theorem (Theorem, p. 205 of {cite}`Sakai1968`) says that every bounded
derivation on the simple unital algebra $S$ is inner, and every derivation
on $C(X)$ is zero. Derivations annihilate the centre
(Theorem 2 of {cite}`Kadison1966`), so they preserve the central summand
projections and every derivation on $A$ is inner. But $A$ does not
have continuous trace, because its summand $S$ is an
infinite-dimensional simple unital algebra. The low-length
characterizations in Theorems 8.3 and 8.4 of {cite}`LupiniDerivationLength2026` say that

$$
 \ell_{\operatorname{Aut}}(D)\leq\tfrac12
 \ \Longleftrightarrow\ \operatorname{aut}(D)=\operatorname{inn}(D),
 \qquad
 \ell_{\operatorname{Aut}}(D)=0
 \ \Longleftrightarrow\ D\text{ has continuous trace}.
$$

They therefore give $\ell_{\operatorname{Aut}}(A)=1/2$.
{prf:ref}`ex-pis-weight` gives $\ell(B)=(1,1)$.
:::

:::{prf:remark} Direct endpoint computation
:label: rem-pis-direct-endpoint-computation

For completeness, we verify the latter automorphism computation directly.
The primitive-fixing automorphisms of $B$ are the sequences in
$\mathrm{PU}(2)^{\mathbb N}$, with the product topology. The topology
is indeed the product one: for $b=(b_n)\in B$ and $\eta>0$,
all but finitely many $b_n$ lie within $\eta$ of a scalar
matrix, so all but finitely many coordinates of $\alpha(b)-\beta(b)$
have norm at most $2\eta$, uniformly in the two
primitive-fixing automorphisms $\alpha$ and $\beta$; the scalar parts
cancel under both. Write $K=\mathrm{PU}(2)^{\mathbb N}$ for this
subgroup. Its inner subgroup is exactly
$M=c_0(\mathbb N,\mathrm{PU}(2))$, the sequences converging to the
identity: an implementing unitary sequence converges to a scalar,
and conversely a projective unitary sequence tending to the identity
has representatives tending to $1$. The intrinsic topology of $M$
is the uniform topology.

The subgroup $K$ is closed in $\operatorname{Aut}(B)$. Indeed, both automorphisms
and their inverses converge pointwise, so a limit of automorphisms
fixing a primitive ideal maps that ideal onto itself. Finite-support
sequences belong to $M$ and are dense in $K$, whence
$K=\overline{\operatorname{Inn}(B)}^{\,\mathrm{pointwise}}$.
Thus $K/M$ is precisely the zeroth phantom quotient of
$\operatorname{Out}(B)$, and computing its canonical stages computes
the same stages as in $\operatorname{Aut}(B)$. For a closed ambient subgroup,
additive, multiplicative, and difference Borel classes at indices
at least two also agree with those in the full group. This assertion
does not extend to openness: $K$ is not open, since transposing
coordinates $n$ and $n+1$ gives automorphisms outside $K$ converging
pointwise to the identity.

Choose a compatible bi-invariant geodesic metric $d$ on $\mathrm{PU}(2)$.
Choose $r>0$ smaller than the injectivity radius, so that the intrinsic
uniform $r$-ball in $M$ is exactly the set of sequences satisfying
$\sup_n d(g_n,1)<r$. The closed $r$-ball in $\mathrm{PU}(2)$ is the
closure of its open ball; hence the product closure of this intrinsic
ball is

$$
 K_r=\{(g_n):d(g_n,1)\leq r\text{ for every }n\}.
$$

For every such sufficiently small $r$, the set $M\cap K_r$ is dense in the compact space
$K_r$ but meager:
it is contained in the union over $j$ of the closed nowhere dense
sets where $d(g_n,1)\leq r/2$ for every $n\geq j$.
It is therefore not $G_\delta$ in $K_r$. This is the compact-cube
density-and-category argument preceding Subsection 5.1 of
{cite}`LupiniCorrigendum2026`. Thus no sufficiently small
uniform ball satisfies the existential condition in
{prf:ref}`lem-pis-group-endpoints`, which gives
$M\notin D(\boldsymbol\Pi^0_2)(K)$. On the other hand,

$$
 \bigcap_{k\geq k_0}M K_{2^{-k}}=M
$$

for every sufficiently large $k_0$. Indeed, membership on the left forces
the distance of the coordinates from
$1$ to tend to zero. The Solecki successor construction therefore
terminates at stage one, while the upper fractional test at zero
fails. Hence $\ell_{\operatorname{Ph}}(K/M)=\ell_{\operatorname{Aut}}(B)=1$.
:::

In this counterexample, $\ell_{\operatorname{aut}}(A)=0$ whereas
$\ell_{\operatorname{aut}}(B)=1$. Thus the positivity hypothesis in
{prf:ref}`thm-la-prim-derivation-length` is essential even for compact Hausdorff
primitive ideal spaces.

Taken together, the results show that the unweighted primitive ideal space
controls all derivation- and automorphism-length bounds at least one and all
exact values above one. The endpoint examples locate precisely where this
fails, while for preliminary $C^*$-algebras the dimension weight recovers the
missing zero-endpoint information and determines the full dynamical length. In this
sense, Somerset's finite connecting-order criterion is the first stage of
the transfinite scalar filtrations developed here.
