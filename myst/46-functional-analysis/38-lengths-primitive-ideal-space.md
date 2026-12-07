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

:::{prf:proof}
This is {prf:ref}`thm-pis-main`.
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
This fails for positive automorphism lengths: let
$X=\mathbb N\cup\{\infty\}$ be a convergent sequence with its limit,
$A=M_{2^\infty}\oplus C(X)$ the direct sum of the CAR algebra and $C(X)$, and
$B$ the unitisation of $c_0(\mathbb N,M_2)$. Then
$\operatorname{Prim}(A)\cong\operatorname{Prim}(B)$, while
$\ell_{\operatorname{Aut}}(A)=\tfrac12$ and $\ell_{\operatorname{Aut}}(B)=1$.
:::

:::{prf:proof}
The first assertion is {prf:ref}`thm-pis-automorphism-main`, and
{prf:ref}`ex-pis-auto-counterexample` gives the algebras of the second.
:::

*Proof summary.* The first assertion follows from
{prf:ref}`thm-la-prim-residuals` as for derivations: an automorphism length
at least one is one plus the phantom length of $\mathcal R_{\mathbb T}$, and an
automorphism length below one means that $\operatorname{Inn}$ is uniformly
closed, so that $\mathcal R_{\mathbb T}$ is trivial. In the example, every
derivation of $A$ is inner by Sakai's theorem for the simple summand, but $A$
does not have continuous trace, so $\ell_{\operatorname{Aut}}(A)=\tfrac12$ by
{prf:ref}`rem-la-low-lengths`. The algebra $B$ has an outer derivation,
coordinatewise commutation with $\operatorname{diag}(1,-1)$, while its
residual is trivial, like that of $C(X)$, by
{prf:ref}`thm-la-prim-residuals`; hence $\ell(B)=(1,1)$. The proof is in
[](#sec-proofs-lengths-primitive-ideal-space).

:::{prf:corollary} LogicArtificialis {cite}`LupiniPrimitive2026`
:label: cor-la-prim-dynamical-length

If $A$ and $B$ are separable unital C*-algebras with homeomorphic primitive
ideal spaces and positive derivation lengths, then $\ell(A)=\ell(B)$. The
hypothesis on the derivation lengths cannot be dropped: with $X$ as in
{prf:ref}`thm-la-prim-automorphism-length`, the algebras $C(X)$ and the
unitisation of $c_0(\mathbb N,M_2)$ have homeomorphic primitive ideal spaces
and dynamical lengths $(0,0)$ and $(1,1)$.
:::

:::{prf:proof}
The first assertion is {prf:ref}`cor-pis-positive-dynamical`, and
{prf:ref}`ex-pis-weight` gives the algebras of the second.
:::

*Proof summary.* A positive derivation length forces automorphism length
at least one ({prf:ref}`rem-la-low-lengths`), so
{prf:ref}`thm-la-prim-derivation-length`
and {prf:ref}`thm-la-prim-automorphism-length` apply to both coordinates. The
proof is in [](#sec-proofs-lengths-primitive-ideal-space).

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
The dimension weight is well defined by {prf:ref}`lem-pis-weight`. The
equivalence in part (1) is {prf:ref}`prop-pis-zero`, and part (2) is
{prf:ref}`cor-pis-weighted-dynamical`. The proof of that corollary shows
that the automorphism length vanishes when the derivation length does, and
that the automorphism length $1/2$ does not occur for separable unital preliminary
$C^*$-algebras.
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
